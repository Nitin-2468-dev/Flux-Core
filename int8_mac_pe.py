"""Four-lane signed INT8 MAC baseline for area comparison."""
from amaranth import Elaboratable, Module, Signal, signed


class Int8MACPE(Elaboratable):
    """Conventional INT8 MAC using the same interface as BinaryWeightPE.

    Each lane multiplies a signed activation by a signed weight.
    The products are added together using a balanced adder tree.
    """

    def __init__(self, lanes: int = 4, activation_width: int = 8,
                 weight_width: int = 8, accumulator_width: int = 32,
                 name: str = "int8mac"):
        if lanes < 1 or lanes & (lanes - 1):
            raise ValueError("lanes must be a positive power of two")
        if activation_width < 2 or weight_width < 2:
            raise ValueError("activation_width and weight_width must be at least 2")

        min_acc_width = activation_width + weight_width + lanes.bit_length() - 1
        if accumulator_width < min_acc_width:
            raise ValueError("accumulator_width is too small for one chunk")

        self.lanes = lanes
        self.activation_width = activation_width
        self.weight_width = weight_width
        self.accumulator_width = accumulator_width
        self.name = name

        self.activations = Signal(
            lanes * activation_width,
            name=f"{name}_activations"
        )
        self.weights = Signal(
            lanes * weight_width,
            name=f"{name}_weights"
        )
        self.in_valid = Signal(name=f"{name}_in_valid")
        self.last = Signal(name=f"{name}_last")
        self.acc_clear = Signal(name=f"{name}_acc_clear")

        self.chunk_sum_width = min_acc_width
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
        product_width = self.activation_width + self.weight_width

        products = []

        for lane in range(self.lanes):
            a_bits = self.activations[
                lane * self.activation_width:(lane + 1) * self.activation_width
            ].as_signed()

            b_bits = self.weights[
                lane * self.weight_width:(lane + 1) * self.weight_width
            ].as_signed()

            product = Signal(
                signed(product_width),
                name=f"{self.name}_product{lane}"
            )

            m.d.comb += product.eq(a_bits * b_bits)
            products.append(product)

        # Add the lane products together.
        nodes = products
        node_width = product_width
        level = 0

        while len(nodes) > 1:
            next_nodes = []

            for pair_index in range(0, len(nodes), 2):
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
                    left_wide.eq(nodes[pair_index]),
                    right_wide.eq(nodes[pair_index + 1]),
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
            self.activations, self.weights, self.in_valid, self.last,
            self.acc_clear, self.chunk_sum, self.accumulator, self.result,
            self.result_valid
        ]