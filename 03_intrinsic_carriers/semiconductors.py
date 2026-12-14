"""Intrinsic carrier concentration of Si, Ge and GaAs.

Model
-----
    E_g(T) = E_g(0) - alpha T^2 / (T + beta)            (Varshni)
    N_c(T) = 2 (2 pi m_e* k T / h^2)^(3/2)
    N_v(T) = 2 (2 pi m_h* k T / h^2)^(3/2)
    n_i    = sqrt(N_c N_v) exp(-E_g / (2 k T))
    E_i - (E_c+E_v)/2 = (3/4) k T ln(m_h*/m_e*)

Constant density-of-states effective masses are assumed. The model is
intended for roughly 200-700 K. Concentrations are returned in cm^-3.
"""
from __future__ import annotations

import math
from dataclasses import dataclass

KB_J = 1.380649e-23        # J/K
H = 6.62607015e-34         # J s
M0 = 9.1093837015e-31      # kg
Q = 1.602176634e-19        # C
KB_EV = KB_J / Q           # eV/K


@dataclass(frozen=True)
class Semiconductor:
    symbol: str
    name: str
    eg0: float        # eV, band gap at 0 K
    alpha: float      # eV/K, Varshni parameter
    beta: float       # K,    Varshni parameter
    m_e: float        # DOS electron effective mass / m0
    m_h: float        # DOS hole effective mass / m0
    ni_ref: float     # cm^-3 at 300 K (typical textbook value)


SEMICONDUCTORS = {
    "Si":   Semiconductor("Si",   "Silicon",           1.170, 4.73e-4, 636.0, 1.08,  0.81, 1.0e10),
    "Ge":   Semiconductor("Ge",   "Germanium",         0.7437, 4.774e-4, 235.0, 0.55, 0.37, 2.4e13),
    "GaAs": Semiconductor("GaAs", "Gallium arsenide",  1.519, 5.405e-4, 204.0, 0.067, 0.48, 1.8e6),
}


def _check_temperature(T: float) -> None:
    if T <= 0:
        raise ValueError("Temperature must be positive (kelvin).")


def bandgap(sc: Semiconductor, T: float) -> float:
    """Band gap in eV."""
    _check_temperature(T)
    return sc.eg0 - sc.alpha * T**2 / (T + sc.beta)


def effective_dos(m_rel: float, T: float) -> float:
    """Effective density of states N_c or N_v in cm^-3."""
    _check_temperature(T)
    return 2 * (2 * math.pi * m_rel * M0 * KB_J * T / H**2) ** 1.5 / 1e6


def ni(sc: Semiconductor, T: float) -> float:
    """Intrinsic carrier concentration in cm^-3."""
    nc, nv = effective_dos(sc.m_e, T), effective_dos(sc.m_h, T)
    return math.sqrt(nc * nv) * math.exp(-bandgap(sc, T) / (2 * KB_EV * T))


def ei_offset(sc: Semiconductor, T: float) -> float:
    """Intrinsic Fermi level relative to mid-gap, in eV."""
    _check_temperature(T)
    return 0.75 * KB_EV * T * math.log(sc.m_h / sc.m_e)


def intrinsic_temperature(sc: Semiconductor, doping: float,
                          t_lo: float = 200.0, t_hi: float = 1500.0) -> float:
    """Temperature (K) at which n_i equals a given doping level (cm^-3)."""
    if doping <= 0:
        raise ValueError("Doping must be positive.")
    if not ni(sc, t_lo) < doping < ni(sc, t_hi):
        raise ValueError("Doping level outside the solvable range for this model.")
    lo, hi = t_lo, t_hi
    for _ in range(80):                       # n_i(T) is monotonic -> bisection
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if ni(sc, mid) < doping else (lo, mid)
    return 0.5 * (lo + hi)


@dataclass(frozen=True)
class IntrinsicResult:
    symbol: str
    temperature: float
    eg: float          # eV
    nc: float          # cm^-3
    nv: float          # cm^-3
    ni: float          # cm^-3
    ei_offset: float   # eV from mid-gap


def analyse(sc: Semiconductor, T: float = 300.0) -> IntrinsicResult:
    return IntrinsicResult(sc.symbol, T, bandgap(sc, T), effective_dos(sc.m_e, T),
                           effective_dos(sc.m_h, T), ni(sc, T), ei_offset(sc, T))
