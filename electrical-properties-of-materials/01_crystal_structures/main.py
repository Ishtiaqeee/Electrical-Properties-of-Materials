"""Command-line interface for the BCC/FCC crystal-structure calculator.

Examples
--------
    python main.py                                   # interactive prompts
    python main.py -s FCC -d 8960 -m 63.546e-3 --plot
    python main.py --survey                          # multi-material figure
"""
from __future__ import annotations

import argparse
import sys

from crystal import AVOGADRO, CrystalResult, analyse


def parse_args(argv=None):
    p = argparse.ArgumentParser(
        description="Lattice parameter, atomic radius and atomic concentration "
                    "of a BCC or FCC element.")
    p.add_argument("-s", "--structure", type=str.upper, choices=["BCC", "FCC"])
    p.add_argument("-d", "--density", type=float, help="density in kg/m^3")
    p.add_argument("-m", "--molar-mass", type=float, help="atomic mass in kg/mol (e.g. 63.546e-3 for Cu)")
    p.add_argument("--avogadro", type=float, default=AVOGADRO, help="Avogadro's number (default: SI value)")
    p.add_argument("--plot", nargs="?", const="auto", metavar="PATH",
                   help="save the result figure (default: figures/result_<structure>.png)")
    p.add_argument("--survey", nargs="?", const="figures/survey.png", metavar="PATH",
                   help="save the multi-material comparison figure")
    p.add_argument("--show", action="store_true", help="also open figures in a window")
    return p.parse_args(argv)


def prompt_structure() -> str:
    while True:
        value = input("Crystal structure (BCC/FCC): ").strip().upper()
        if value in ("BCC", "FCC"):
            return value
        print("Invalid type. Enter BCC or FCC.")


def prompt_positive(message: str) -> float:
    while True:
        try:
            value = float(input(message))
            if value > 0:
                return value
        except ValueError:
            pass
        print("Enter a positive number.")


def print_report(r: CrystalResult) -> None:
    print(f"\n{r.structure} crystal structure")
    print("-" * 44)
    print(f"Atoms per unit cell, n      : {r.atoms_per_cell}")
    print(f"Lattice parameter, a        : {r.lattice_parameter:.4e} m  ({r.lattice_parameter * 1e10:.3f} A)")
    print(f"Atomic radius, R            : {r.atomic_radius:.4e} m  ({r.atomic_radius * 1e10:.3f} A)")
    print(f"Atomic concentration, C     : {r.concentration_mm3:.4e} atoms/mm^3")
    print(f"Atomic packing factor       : {r.packing_factor:.4f}")


def main(argv=None) -> int:
    args = parse_args(argv)
    given = (args.structure, args.density, args.molar_mass)

    if args.survey and all(v is None for v in given):
        from plots import plot_survey
        print(f"Saved {plot_survey(args.survey, args.show)}")
        return 0

    interactive = any(v is None for v in given)
    structure = args.structure or prompt_structure()
    density = args.density or prompt_positive("Density (kg/m^3): ")
    molar_mass = args.molar_mass or prompt_positive("Atomic mass (kg/mol, e.g. 63.546e-3): ")

    try:
        result = analyse(structure, density, molar_mass, args.avogadro)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    print_report(result)

    plot_path = args.plot
    if plot_path is None and interactive:
        if input("\nGenerate visualisation? [y/N]: ").strip().lower() == "y":
            plot_path = "auto"
    if plot_path:
        from plots import plot_result
        if plot_path == "auto":
            plot_path = f"figures/result_{result.structure.lower()}.png"
        print(f"Saved {plot_result(result, plot_path, args.show)}")

    if args.survey:
        from plots import plot_survey
        print(f"Saved {plot_survey(args.survey, args.show)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
