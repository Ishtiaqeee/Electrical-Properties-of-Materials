"""Core calculations for cubic crystal structures (BCC and FCC).

All quantities are SI unless stated otherwise:
    density      rho  [kg/m^3]
    molar mass   M    [kg/mol]
    lattice      a    [m]
    radius       R    [m]
"""
from __future__ import annotations

import math
from dataclasses import dataclass

AVOGADRO = 6.02214076e23  # 1/mol (exact, SI 2019)
M3_TO_MM3 = 1e9           # 1 m^3 = 1e9 mm^3

# n  : atoms per conventional unit cell
# R/a: ratio of atomic radius to lattice parameter (hard-sphere contact)
STRUCTURES = {
    "BCC": {
        "atoms_per_cell": 2,
        "radius_factor": math.sqrt(3) / 4,   # body diagonal: sqrt(3) a = 4R
        "coordination": 8,
    },
    "FCC": {
        "atoms_per_cell": 4,
        "radius_factor": math.sqrt(2) / 4,   # face diagonal: sqrt(2) a = 4R
        "coordination": 12,
    },
}


@dataclass(frozen=True)
class CrystalResult:
    """Container for the outputs of :func:`analyse`."""

    structure: str
    density: float            # kg/m^3
    molar_mass: float         # kg/mol
    atoms_per_cell: int
    lattice_parameter: float  # m
    atomic_radius: float      # m
    concentration_m3: float   # atoms/m^3

    @property
    def concentration_mm3(self) -> float:
        """Atomic concentration in atoms/mm^3."""
        return self.concentration_m3 / M3_TO_MM3

    @property
    def packing_factor(self) -> float:
        """Atomic packing factor: volume of atoms / volume of unit cell."""
        atoms_volume = self.atoms_per_cell * (4 / 3) * math.pi * self.atomic_radius**3
        return atoms_volume / self.lattice_parameter**3


def analyse(structure: str, density: float, molar_mass: float,
            avogadro: float = AVOGADRO) -> CrystalResult:
    """Compute a, R and C for a BCC or FCC element.

    Parameters
    ----------
    structure  : "BCC" or "FCC" (case-insensitive)
    density    : kg/m^3
    molar_mass : kg/mol
    avogadro   : 1/mol
    """
    key = structure.strip().upper()
    if key not in STRUCTURES:
        raise ValueError(f"Unknown structure '{structure}'. Use 'BCC' or 'FCC'.")
    if min(density, molar_mass, avogadro) <= 0:
        raise ValueError("Density, molar mass and Avogadro's number must be positive.")

    props = STRUCTURES[key]
    n = props["atoms_per_cell"]

    # rho = n M / (a^3 N_A)  ->  a = (n M / (rho N_A))^(1/3)
    a = (n * molar_mass / (avogadro * density)) ** (1 / 3)
    radius = props["radius_factor"] * a
    concentration = density * avogadro / molar_mass  # atoms/m^3

    return CrystalResult(key, density, molar_mass, n, a, radius, concentration)
