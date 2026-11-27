"""Build the Verilog files for both PE versions."""
import argparse
from pathlib import Path

from amaranth.back import verilog
from binary_weight_pe import BinaryWeightPE
from int8_mac_pe import Int8MACPE


def write_rtl(dut, name: str, output: Path):
    output.parent.mkdir(parents=True, exist_ok=True)
    rtl = verilog.convert(dut, name=name, ports=dut.ports())
    output.write_text(rtl, encoding="utf-8")
    print(f"Wrote {output}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--lanes", type=int, default=4)
    parser.add_argument("--activation-width", type=int, default=8)
    parser.add_argument("--weight-width", type=int, default=8)
    parser.add_argument("--accumulator-width", type=int, default=32)
    parser.add_argument("--output-dir", default="build")
    args = parser.parse_args()

    output_dir = Path(args.output_dir)

    binary = BinaryWeightPE(
        lanes=args.lanes,
        activation_width=args.activation_width,
        accumulator_width=args.accumulator_width
    )

    conventional = Int8MACPE(
        lanes=args.lanes,
        activation_width=args.activation_width,
        weight_width=args.weight_width,
        accumulator_width=args.accumulator_width
    )

    write_rtl(
        binary,
        "fluxcore_binary_weight_pe",
        output_dir / "fluxcore_binary_weight_pe.v"
    )

    write_rtl(
        conventional,
        "fluxcore_int8_mac_pe",
        output_dir / "fluxcore_int8_mac_pe.v"
    )

    print(
        f"Matched configuration: {args.lanes} lanes, "
        f"{args.activation_width}-bit activations, "
        f"{args.weight_width}-bit conventional weights, "
        f"{args.accumulator_width}-bit accumulator"
    )


if __name__ == "__main__":
    main()