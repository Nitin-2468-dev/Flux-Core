"""A 2x2 mesh with four PEs."""
from amaranth import Elaboratable, Module, Signal
from .pe import ProcessingElement


class Mesh2x2(Elaboratable):
    """Four PEs connected in a 2x2 mesh.

    PE0 -- PE1
    PE2 -- PE3

    The config bit passes through all four PEs. The eight data inputs
    connect to the outside edges of the mesh.
    """
    def __init__(self, width=32):
        self.width = width
        self.cfg_in = Signal(name="cfg_in")
        self.cfg_shift_en = Signal(name="cfg_shift_en")
        self.cfg_out = Signal(name="cfg_out")
        self.enable = Signal(reset=1, name="enable")
        self.data_in = [Signal(width, name=f"data_in_{i}") for i in range(8)]
        self.results = [Signal(width, name=f"pe{i}_result") for i in range(4)]
        self.accumulators = [Signal(width, name=f"pe{i}_accumulator") for i in range(4)]
        self.pes = [ProcessingElement(width, name=f"pe{i}") for i in range(4)]

    def elaborate(self, platform):
        m = Module()
        pe0, pe1, pe2, pe3 = self.pes

        for i, pe in enumerate(self.pes):
            m.submodules[f"pe{i}"] = pe
            m.d.comb += [
                pe.enable.eq(self.enable),
                self.results[i].eq(pe.result),
                self.accumulators[i].eq(pe.accumulator),
                pe.cfg_shift_en.eq(self.cfg_shift_en)
            ]

        # Connect the config chain.
        m.d.comb += [
            pe0.cfg_in.eq(self.cfg_in),
            pe1.cfg_in.eq(pe0.cfg_out),
            pe2.cfg_in.eq(pe1.cfg_out),
            pe3.cfg_in.eq(pe2.cfg_out),
            self.cfg_out.eq(pe3.cfg_out)
        ]

        # PE0 connections.
        m.d.comb += [
            pe0.north.eq(self.data_in[0]),
            pe0.west.eq(self.data_in[1]),
            pe0.east.eq(pe1.result),
            pe0.south.eq(pe2.result)
        ]

        # PE1 connections.
        m.d.comb += [
            pe1.north.eq(self.data_in[2]),
            pe1.east.eq(self.data_in[3]),
            pe1.west.eq(pe0.result),
            pe1.south.eq(pe3.result)
        ]

        # PE2 connections.
        m.d.comb += [
            pe2.south.eq(self.data_in[4]),
            pe2.west.eq(self.data_in[5]),
            pe2.north.eq(pe0.result),
            pe2.east.eq(pe3.result)
        ]

        # PE3 connections.
        m.d.comb += [
            pe3.east.eq(self.data_in[6]),
            pe3.south.eq(self.data_in[7]),
            pe3.north.eq(pe1.result),
            pe3.west.eq(pe2.result)
        ]

        return m

    def ports(self):
        return [
            self.cfg_in, self.cfg_shift_en, self.cfg_out, self.enable,
            *self.data_in, *self.results, *self.accumulators
        ]