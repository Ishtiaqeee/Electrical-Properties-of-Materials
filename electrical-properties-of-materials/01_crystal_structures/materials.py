"""Reference dataset of BCC and FCC elements (room temperature).

Density and molar mass are typical handbook values. The reference radius is
the standard textbook atomic radius (e.g. Callister, *Materials Science and
Engineering*), used only to validate the computed radii.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Material:
    name: str
    symbol: str
    structure: str
    density: float      # kg/m^3
    molar_mass: float   # kg/mol
    radius_ref: float   # m


MATERIALS = [
    # --- BCC ---
    Material("Chromium",   "Cr", "BCC",  7190, 51.996e-3, 0.1249e-9),
    Material("Vanadium",   "V",  "BCC",  6110, 50.942e-3, 0.1316e-9),
    Material("Iron",       "Fe", "BCC",  7870, 55.845e-3, 0.1241e-9),
    Material("Molybdenum", "Mo", "BCC", 10220, 95.95e-3,  0.1363e-9),
    Material("Tantalum",   "Ta", "BCC", 16650, 180.95e-3, 0.1430e-9),
    Material("Tungsten",   "W",  "BCC", 19250, 183.84e-3, 0.1371e-9),
    # --- FCC ---
    Material("Aluminium",  "Al", "FCC",  2700, 26.982e-3, 0.1431e-9),
    Material("Nickel",     "Ni", "FCC",  8908, 58.693e-3, 0.1246e-9),
    Material("Copper",     "Cu", "FCC",  8960, 63.546e-3, 0.1278e-9),
    Material("Silver",     "Ag", "FCC", 10490, 107.868e-3, 0.1445e-9),
    Material("Lead",       "Pb", "FCC", 11340, 207.2e-3,  0.1750e-9),
    Material("Gold",       "Au", "FCC", 19320, 196.967e-3, 0.1442e-9),
    Material("Platinum",   "Pt", "FCC", 21450, 195.084e-3, 0.1387e-9),
]
