"""Command-line interface for the intrinsic-carrier calculator.

Examples
--------
    python main.py                                   # Si at 300 K
    python main.py --material GaAs -T 400 --plot
    python main.py --material Si --doping 1e16 --plot
    python main.py --survey
"""
from __future__ import annotations

import argparse
import sys

from semiconductors import SEMICONDUCTORS, analyse, intrinsic_temperature


def parse_args(argv=None):
    p = argparse.ArgumentParser(description="Band gap, effective DOS, n_i and E_i of Si, Ge, GaAs.")
    p.add_argument("--material", choices=list(SEMICONDUCTORS), default="Si")
    p.add_argument("-T", "--temperature", type=float, default=300.0, help="kelvin (default 300)")
    p.add_argument("--doping", type=float, help="doping level in cm^-3; also reports the intrinsic temperature")
    p.add_argument("--plot", nargs="?", const="auto", metavar="PATH",
                   help="save result figure (default: figures/result_<material>.png)")
    p.add_argument("--survey", nargs="?", const="figures/survey.png", metavar="PATH",
                   help="save the three-material comparison figure")
    p.add_argument("--show", action="store_true", help="also open figures in a window")
    return p.parse_args(argv)


def main(argv=None) -> int:
    args = parse_args(argv)
    sc = SEMICONDUCTORS[args.material]
    try:
        res = analyse(sc, args.temperature)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(f"\n{sc.name} at {res.temperature:.0f} K")
    print("-" * 44)
    print(f"Band gap, Eg           : {res.eg:.4f} eV")
    print(f"Nc                     : {res.nc:.3e} cm^-3")
    print(f"Nv                     : {res.nv:.3e} cm^-3")
    print(f"Intrinsic conc., ni    : {res.ni:.3e} cm^-3")
    print(f"Ei - midgap            : {res.ei_offset * 1e3:+.2f} meV")
    if args.doping:
        try:
            print(f"Intrinsic temperature  : {intrinsic_temperature(sc, args.doping):.1f} K "
                  f"(ni = {args.doping:.1e} cm^-3)")
        except ValueError as exc:
            print(f"Intrinsic temperature  : not available ({exc})")

    if args.plot:
        from plots import plot_result
        path = f"figures/result_{args.material.lower()}.png" if args.plot == "auto" else args.plot
        print(f"Saved {plot_result(sc, res, args.doping, path, args.show)}")
    if args.survey:
        from plots import plot_survey
        print(f"Saved {plot_survey(args.survey, args.show)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
