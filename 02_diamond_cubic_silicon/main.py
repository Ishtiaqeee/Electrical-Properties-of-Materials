"""Command-line interface for the diamond-cubic calculator.

Examples
--------
    python main.py                                  # silicon, report only
    python main.py --material Ge --plot --planes
    python main.py -d 2329 -m 28.0855e-3 --plot
"""
from __future__ import annotations

import argparse
import sys

from diamond import AVOGADRO, PRESETS, DiamondResult, analyse


def parse_args(argv=None):
    p = argparse.ArgumentParser(description="Diamond-cubic lattice parameter, bond length, "
                                            "atomic density, packing factor and planar densities.")
    p.add_argument("--material", choices=list(PRESETS), default="Si", help="preset (default: Si)")
    p.add_argument("-d", "--density", type=float, help="density in kg/m^3 (overrides preset)")
    p.add_argument("-m", "--molar-mass", type=float, help="atomic mass in kg/mol (overrides preset)")
    p.add_argument("--avogadro", type=float, default=AVOGADRO)
    p.add_argument("--plot", nargs="?", const="auto", metavar="PATH",
                   help="save result figure (default: figures/result_<material>.png)")
    p.add_argument("--planes", nargs="?", const="auto", metavar="PATH",
                   help="save planar-density figure (default: figures/planes_<material>.png)")
    p.add_argument("--show", action="store_true", help="also open figures in a window")
    return p.parse_args(argv)


def print_report(label: str, r: DiamondResult) -> None:
    pd = r.planar_densities_cm2
    print(f"\n{label}: diamond-cubic structure")
    print("-" * 52)
    print(f"Atoms per unit cell, n      : 8 (coordination 4)")
    print(f"Lattice parameter, a        : {r.lattice_parameter:.4e} m  ({r.lattice_parameter * 1e10:.3f} A)")
    print(f"Bond length, d = sqrt(3)a/4 : {r.bond_length * 1e10:.3f} A")
    print(f"Atomic radius, R = d/2      : {r.atomic_radius * 1e10:.3f} A")
    print(f"Atomic density              : {r.atomic_density_cm3:.4e} atoms/cm^3")
    print(f"Atomic packing factor       : {r.packing_factor:.4f}")
    print(f"Planar density (100)        : {pd[(1, 0, 0)]:.3e} atoms/cm^2")
    print(f"Planar density (110)        : {pd[(1, 1, 0)]:.3e} atoms/cm^2")
    print(f"Planar density (111)        : {pd[(1, 1, 1)]:.3e} atoms/cm^2")


def main(argv=None) -> int:
    args = parse_args(argv)
    preset = PRESETS[args.material]
    density = args.density or preset["density"]
    molar_mass = args.molar_mass or preset["molar_mass"]
    custom = args.density or args.molar_mass
    label = "Custom material" if custom else preset["name"]
    tag = "custom" if custom else args.material.lower()

    try:
        result = analyse(density, molar_mass, args.avogadro)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    print_report(label, result)

    if args.plot:
        from plots import plot_result
        path = f"figures/result_{tag}.png" if args.plot == "auto" else args.plot
        print(f"Saved {plot_result(result, label, path, args.show)}")
    if args.planes:
        from plots import plot_planes
        path = f"figures/planes_{tag}.png" if args.planes == "auto" else args.planes
        print(f"Saved {plot_planes(result, label, path, args.show)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
