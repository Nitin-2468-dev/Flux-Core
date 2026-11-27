"""Configurable processing element for the first CGRA prototype."""
from enum import IntEnum
from amaranth import Elaboratable, Module, Signal, Cat


class Operation(IntEnum):
    ADD = 0
    SUB = 1
    MUL = 2
    MAC = 3
    AND = 4
    OR = 5
    XOR = 6
    NOT = 7
    SHL = 8
    SHR = 9
    PASS_A = 10
    PASS_B = 11
    ACC_CLEAR = 12


class ProcessingElement(Elaboratable):
    """A PE with an 8-bit configuration word.

    Config [3:0] = operation
    Config [5:4] = A input
    Config [7:6] = B input

    Input selection:
    0 = north, 1 = east, 2 = south, 3 = west.

    Arithmetic is unsigned and wraps around at the selected width.
    """
    CONFIG_WIDTH = 8

    def __init__(self, width=32, name="pe"):
        if width < 8:
            raise ValueError("width must be at least 8 bits")

        self.width = width
        self.name = name
        self.north = Signal(width, name=f"{name}_north")
        self.east = Signal(width, name=f"{name}_east")
        self.south = Signal(width, name=f"{name}_south")
        self.west = Signal(width, name=f"{name}_west")
        self.cfg_in = Signal(name=f"{name}_cfg_in")
        self.cfg_shift_en = Signal(name=f"{name}_cfg_shift_en")
        self.cfg_out = Signal(name=f"{name}_cfg_out")
        self.enable = Signal(reset=1, name=f"{name}_enable")
        self.result = Signal(width, name=f"{name}_result")
        self.accumulator = Signal(width, name=f"{name}_accumulator")
        self.config = Signal(self.CONFIG_WIDTH, name=f"{name}_config")

    def elaborate(self, platform):
        m = Module()

        # Shift the new config bit in from bit 0.
        with m.If(self.cfg_shift_en):
            m.d.sync += self.config.eq(Cat(self.cfg_in, self.config[:7]))

        m.d.comb += self.cfg_out.eq(self.config[7])

        op = self.config[:4]
        sel_a = self.config[4:6]
        sel_b = self.config[6:8]

        sources = [self.north, self.east, self.south, self.west]

        a = Signal(self.width, name=f"{self.name}_operand_a")
        b = Signal(self.width, name=f"{self.name}_operand_b")

        m.d.comb += [a.eq(self.north), b.eq(self.north)]

        for index, source in enumerate(sources):
            with m.If(sel_a == index):
                m.d.comb += a.eq(source)
            with m.If(sel_b == index):
                m.d.comb += b.eq(source)

        product = Signal(self.width * 2, name=f"{self.name}_product")
        alu_result = Signal(self.width, name=f"{self.name}_alu_result")
        shift_amount_width = max(1, (self.width - 1).bit_length())

        m.d.comb += [product.eq(a * b), alu_result.eq(0)]

        with m.Switch(op):
            with m.Case(Operation.ADD):
                m.d.comb += alu_result.eq(a + b)
            with m.Case(Operation.SUB):
                m.d.comb += alu_result.eq(a - b)
            with m.Case(Operation.MUL):
                m.d.comb += alu_result.eq(product[:self.width])
            with m.Case(Operation.MAC):
                m.d.comb += alu_result.eq(self.accumulator + product[:self.width])
            with m.Case(Operation.AND):
                m.d.comb += alu_result.eq(a & b)
            with m.Case(Operation.OR):
                m.d.comb += alu_result.eq(a | b)
            with m.Case(Operation.XOR):
                m.d.comb += alu_result.eq(a ^ b)
            with m.Case(Operation.NOT):
                m.d.comb += alu_result.eq(~a)
            with m.Case(Operation.SHL):
                m.d.comb += alu_result.eq(a << b[:shift_amount_width])
            with m.Case(Operation.SHR):
                m.d.comb += alu_result.eq(a >> b[:shift_amount_width])
            with m.Case(Operation.PASS_A):
                m.d.comb += alu_result.eq(a)
            with m.Case(Operation.PASS_B):
                m.d.comb += alu_result.eq(b)
            with m.Case(Operation.ACC_CLEAR):
                m.d.comb += alu_result.eq(0)

        with m.If(self.enable):
            m.d.sync += self.result.eq(alu_result)

            with m.If(op == Operation.MAC):
                m.d.sync += self.accumulator.eq(alu_result)
            with m.Elif(op == Operation.ACC_CLEAR):
                m.d.sync += self.accumulator.eq(0)

        return m

    def ports(self):
        return [
            self.north, self.east, self.south, self.west,
            self.cfg_in, self.cfg_shift_en, self.cfg_out, self.enable,
            self.result, self.accumulator, self.config
        ]