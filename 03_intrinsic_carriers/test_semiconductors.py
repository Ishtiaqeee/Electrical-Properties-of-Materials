"""Unit tests. Run with:  python -m pytest"""
import math
from dataclasses import replace

import pytest

from semiconductors import (KB_EV, SEMICONDUCTORS, analyse, bandgap, effective_dos,
                            ei_offset, intrinsic_temperature, ni)

SI = SEMICONDUCTORS["Si"]


def test_thermal_voltage_at_300k():
    assert KB_EV * 300 == pytest.approx(0.025852, rel=1e-4)


@pytest.mark.parametrize("key, eg", [("Si", 1.12), ("Ge", 0.66), ("GaAs", 1.42)])
def test_bandgap_at_300k(key, eg):
    assert bandgap(SEMICONDUCTORS[key], 300) == pytest.approx(eg, abs=0.015)


def test_effective_dos_free_electron_mass():
    assert effective_dos(1.0, 300) == pytest.approx(2.51e19, rel=0.01)


@pytest.mark.parametrize("key", ["Si", "Ge", "GaAs"])
def test_ni_at_300k_within_30_percent_of_textbook(key):
    sc = SEMICONDUCTORS[key]
    assert ni(sc, 300) / sc.ni_ref == pytest.approx(1.0, abs=0.3)


def test_ni_increases_with_temperature():
    values = [ni(SI, T) for T in (250, 300, 400, 500, 600)]
    assert values == sorted(values)


def test_mass_action_law_form():
    r = analyse(SI, 300)
    assert r.ni**2 == pytest.approx(r.nc * r.nv * math.exp(-r.eg / (KB_EV * 300)), rel=1e-9)


def test_intrinsic_level_is_midgap_for_equal_masses():
    sc = replace(SI, m_h=SI.m_e)
    assert ei_offset(sc, 300) == pytest.approx(0.0, abs=1e-12)


def test_intrinsic_temperature_round_trip():
    t_i = intrinsic_temperature(SI, 1e16)
    assert ni(SI, t_i) == pytest.approx(1e16, rel=1e-6)
    assert 600 < t_i < 720


@pytest.mark.parametrize("bad", [0, -5])
def test_invalid_temperature_raises(bad):
    with pytest.raises(ValueError):
        bandgap(SI, bad)


def test_unsolvable_doping_raises():
    with pytest.raises(ValueError):
        intrinsic_temperature(SI, 1e30)
