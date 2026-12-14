"""Unit tests. Run with:  python -m pytest"""
import math

import pytest

from crystal import analyse


def test_copper_fcc_matches_literature():
    r = analyse("FCC", 8960, 63.546e-3)
    assert r.lattice_parameter == pytest.approx(3.615e-10, rel=5e-3)
    assert r.atomic_radius == pytest.approx(1.278e-10, rel=5e-3)


def test_iron_bcc_matches_literature():
    r = analyse("bcc", 7870, 55.845e-3)
    assert r.lattice_parameter == pytest.approx(2.866e-10, rel=5e-3)
    assert r.atomic_radius == pytest.approx(1.241e-10, rel=5e-3)


def test_packing_factors():
    assert analyse("BCC", 7870, 55.845e-3).packing_factor == pytest.approx(math.pi * math.sqrt(3) / 8)
    assert analyse("FCC", 8960, 63.546e-3).packing_factor == pytest.approx(math.pi / (3 * math.sqrt(2)))


def test_concentration_is_consistent_with_unit_cell():
    r = analyse("FCC", 8960, 63.546e-3)
    assert r.atoms_per_cell / r.lattice_parameter**3 == pytest.approx(r.concentration_m3)


def test_mm3_conversion():
    r = analyse("FCC", 8960, 63.546e-3)
    assert r.concentration_mm3 == pytest.approx(r.concentration_m3 / 1e9)


@pytest.mark.parametrize("args", [("HCP", 1, 1), ("FCC", -1, 1), ("FCC", 1, 0)])
def test_invalid_input_raises(args):
    with pytest.raises(ValueError):
        analyse(*args)
