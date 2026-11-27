"""Binary-weight dot-product PE for the FluxCore experiments.

Each cycle takes a group of signed activations and binary weight signs.
A weight bit of 0 means +1, and a weight bit of 1 means -1.
This is the same mapping used by SamsungLabs/LittleBit's binary_packer.

This is the hardware mapping being tested here. It is not a full
LittleBit-2 implementation. Joint-ITQ is done offline, and scaling
and residual paths are not part of this PE version.
"""
from amaranth import Elaboratable, Module, Signal, Mux, signed


class BinaryWeightPE(Elaboratable):
    """Binary-weight PE with an accumulator.

    Default settings:
      * 4 lanes
      * 8-bit signed activation per lane
      * 4 weight sign bits per cycle
      * 32-bit signed accumulator and result

    A 32-element dot product takes 8 accepted cycles.
    ``last`` marks the final chunk. ``result_valid`` goes high for one
    cycle when the result is ready.

    ``acc_clear`` has priority over ``in_valid``. Clear the accumulator
    in a separate cycle before starting the next dot product.
    """

    def __init__(self, lanes: int = 4, activation_width: int = 8,
                 accumulator_width: int = 32, name: str = "bpe"):
        if lanes < 1 or lanes & (lanes - 1):
            raise ValueError("lanes must be a positive power of two")
        if activation_width < 2:
            raise ValueError("activation_width must be at least 2")
        if accumulator_width < activation_width + (lanes.bit_length() - 1) + 1:
            raise ValueError("accumulator_width is too small for one chunk")

        self.lanes = lanes
        self.activation_width = activation_width
        self.accumulator_width = accumulator_width
        self.name = name

        self.activations = Signal(
            lanes * activation_width,
            name=f"{name}_activations"
        )
        self.weight_signs = Signal(lanes, name=f"{name}_weight_signs")
        self.in_valid = Signal(name=f"{name}_in_valid")
        self.last = Signal(name=f"{name}_last")
        self.acc_clear = Signal(name=f"{name}_acc_clear")

        self.chunk_sum_width = activation_width + (lanes.bit_length() - 1) + 1
        self.chunk_sum = Signal(
            signed(self.chunk_sum_width),
            name=f"{name}_chunk_sum"
        )
        self.accumulator = Signal(
            signed(accumulator_width),
            name=f"{name}_accumulator"
        )
        self.result = Signal(
            signed(accumulator_width),
            name=f"{name}_result"
        )
        self.result_valid = Signal(name=f"{name}_result_valid")

    def elaborate(self, platform):
        m = Module()
        act_ext_width = self.activation_width + 1

        # Extend the activation before applying the sign.
        # This is needed to handle the most negative value, like -128.
        terms = []

        for lane in range(self.lanes):
            act_bits = self.activations[
                lane * self.activation_width:(lane + 1) * self.activation_width
            ].as_signed()

            act_ext = Signal(
                signed(act_ext_width),
                name=f"{self.name}_act{lane}_ext"
            )
            term = Signal(
                signed(act_ext_width),
                name=f"{self.name}_term{lane}"
            )

            m.d.comb += act_ext.eq(act_bits)

            # 0 means +1 and 1 means -1.
            m.d.comb += term.eq(
                Mux(self.weight_signs[lane], -act_ext, act_ext)
            )

            terms.append(term)

        # Add all lane values together.
        nodes = terms
        node_width = act_ext_width
        level = 0

        while len(nodes) > 1:
            next_nodes = []

            for pair_index in range(0, len(nodes), 2):
                left = nodes[pair_index]
                right = nodes[pair_index + 1]
                wide_width = node_width + 1

                left_wide = Signal(
                    signed(wide_width),
                    name=f"{self.name}_l{level}_{pair_index}_a"
                )
                right_wide = Signal(
                    signed(wide_width),
                    name=f"{self.name}_l{level}_{pair_index}_b"
                )
                total = Signal(
                    signed(wide_width),
                    name=f"{self.name}_l{level}_{pair_index}_sum"
                )

                m.d.comb += [
                    left_wide.eq(left),
                    right_wide.eq(right),
                    total.eq(left_wide + right_wide)
                ]

                next_nodes.append(total)

            nodes = next_nodes
            node_width += 1
            level += 1

        m.d.comb += self.chunk_sum.eq(nodes[0])

        acc_next = Signal(
            signed(self.accumulator_width),
            name=f"{self.name}_acc_next"
        )

        m.d.comb += acc_next.eq(self.accumulator + self.chunk_sum)

        # Update the accumulator when a valid chunk arrives.
        m.d.sync += self.result_valid.eq(0)

        with m.If(self.acc_clear):
            m.d.sync += [
                self.accumulator.eq(0),
                self.result.eq(0)
            ]

        with m.Elif(self.in_valid):
            m.d.sync += self.accumulator.eq(acc_next)

            with m.If(self.last):
                m.d.sync += [
                    self.result.eq(acc_next),
                    self.result_valid.eq(1)
                ]

        return m

    def ports(self):
        return [
            self.activations, self.weight_signs, self.in_valid, self.last,
            self.acc_clear, self.chunk_sum, self.accumulator, self.result,
            self.result_valid
        ]