"""Diamond-cubic crystal calculations (Si, Ge, C).

SI units internally: density [kg/m^3], molar mass [kg/mol], lengths [m].
"""
from __future__ import annotations

import math
from dataclasses import dataclass

AVOGADRO = 6.02214076e23  # 1/mol
ATOMS_PER_CELL = 8        # 8 x 1/8 (corners) + 6 x 1/2 (faces) + 4 (interior)
COORDINATION = 4

PRESETS = {
    "Si": {"name": "Silicon",          "density": 2329.0, "molar_mass": 28.0855e-3, "a_ref": 5.431e-10},
    "Ge": {"name": "Germanium",        "density": 5323.0, "molar_mass": 72.630e-3,  "a_ref": 5.658e-10},
    "C":  {"name": "Diamond (carbon)", "density": 3515.0, "molar_mass": 12.011e-3,  "a_ref": 3.567e-10},
}

# Atomic packing factors of the cubic lattices (hard spheres)
PACKING_FACTORS = {
    "Diamond": math.pi * math.sqrt(3) / 16,
    "SC": math.pi / 6,
    "BCC": math.pi * math.sqrt(3) / 8,
    "FCC": math.pi / (3 * math.sqrt(2)),
}

# Fractional coordinates in the conventional cell
FCC_BASIS = [(0, 0, 0), (0.5, 0.5, 0), (0.5, 0, 0.5), (0, 0.5, 0.5)]
DIAMOND_BASIS = FCC_BASIS + [(x + .25, y + .25, z + .25) for x, y, z in FCC_BASIS]

# Atoms per unit area of a lattice plane, in units of 1/a^2
_PLANAR_COEFF = {
    (1, 0, 0): 2.0,
    (1, 1, 0): 2.0 * math.sqrt(2),
    (1, 1, 1): 4.0 / math.sqrt(3),
}


def planar_density(hkl: tuple[int, int, int], a: float) -> float:
    """Atoms per m^2 on a (100), (110) or (111) plane of a diamond lattice."""
    try:
        return _PLANAR_COEFF[tuple(hkl)] / a**2
    except KeyError:
        raise ValueError("Supported planes: (1,0,0), (1,1,0), (1,1,1).") from None


@dataclass(frozen=True)
class DiamondResult:
    density: float
    molar_mass: float
    lattice_parameter: float  # m

    @property
    def bond_length(self) -> float:
        """Nearest-neighbour distance d = sqrt(3) a / 4."""
        return math.sqrt(3) * self.lattice_parameter / 4

    @property
    def atomic_radius(self) -> float:
        """Hard-sphere radius R = d / 2 = sqrt(3) a / 8."""
        return self.bond_length / 2

    @property
    def atomic_density_m3(self) -> float:
        return ATOMS_PER_CELL / self.lattice_parameter**3

    @property
    def atomic_density_cm3(self) -> float:
        return self.atomic_density_m3 / 1e6

    @property
    def packing_factor(self) -> float:
        v_atoms = ATOMS_PER_CELL * (4 / 3) * math.pi * self.atomic_radius**3
        return v_atoms / self.lattice_parameter**3

    @property
    def planar_densities_cm2(self) -> dict:
        """Planar densities in atoms/cm^2 for (100), (110), (111)."""
        return {k: planar_density(k, self.lattice_parameter) / 1e4 for k in _PLANAR_COEFF}


def analyse(density: float, molar_mass: float, avogadro: float = AVOGADRO) -> DiamondResult:
    """a = (8 M / (rho N_A))^(1/3)."""
    if min(density, molar_mass, avogadro) <= 0:
        raise ValueError("Density, molar mass and Avogadro's number must be positive.")
    a = (ATOMS_PER_CELL * molar_mass / (avogadro * density)) ** (1 / 3)
    return DiamondResult(density, molar_mass, a)
