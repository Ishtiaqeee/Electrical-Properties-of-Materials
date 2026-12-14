"""Unit tests. Run with:  python -m pytest"""
import math

import numpy as np
import pytest

from diamond import DIAMOND_BASIS, PRESETS, analyse, planar_density


@pytest.mark.parametrize("key", ["Si", "Ge", "C"])
def test_lattice_parameter_matches_literature(key):
    p = PRESETS[key]
    r = analyse(p["density"], p["molar_mass"])
    assert r.lattice_parameter == pytest.approx(p["a_ref"], rel=3e-3)


def test_silicon_derived_quantities():
    p = PRESETS["Si"]
    r = analyse(p["density"], p["molar_mass"])
    assert r.bond_length == pytest.approx(2.352e-10, rel=3e-3)
    assert r.atomic_density_cm3 == pytest.approx(5.0e22, rel=1e-2)
    assert r.packing_factor == pytest.approx(math.pi * math.sqrt(3) / 16)
    assert r.packing_factor == pytest.approx(0.340, abs=1e-3)


def test_planar_densities_silicon():
    p = PRESETS["Si"]
    pd = analyse(p["density"], p["molar_mass"]).planar_densities_cm2
    assert pd[(1, 0, 0)] == pytest.approx(6.78e14, rel=1e-2)
    assert pd[(1, 1, 0)] == pytest.approx(9.59e14, rel=1e-2)
    assert pd[(1, 1, 1)] == pytest.approx(7.83e14, rel=1e-2)


@pytest.mark.parametrize("hkl", [(1, 0, 0), (1, 1, 0), (1, 1, 1)])
def test_planar_density_formula_against_brute_force(hkl):
    """Count lattice points on a plane through the origin in a large disc."""
    n, radius = 22, 18.0
    cells = np.arange(-n, n + 1)
    i, j, k = np.meshgrid(cells, cells, cells, indexing="ij")
    origin = np.stack([i, j, k], axis=-1).reshape(-1, 3).astype(float)
    pts = np.concatenate([origin + np.array(b) for b in DIAMOND_BASIS])
    normal = np.array(hkl, float)
    on_plane = np.abs(pts @ normal) < 1e-9
    in_disc = np.linalg.norm(pts, axis=1) < radius
    density = np.count_nonzero(on_plane & in_disc) / (math.pi * radius**2)
    assert density == pytest.approx(planar_density(hkl, 1.0), rel=0.04)


def test_invalid_input_raises():
    with pytest.raises(ValueError):
        analyse(-1, 1)
    with pytest.raises(ValueError):
        planar_density((2, 1, 0), 1.0)
