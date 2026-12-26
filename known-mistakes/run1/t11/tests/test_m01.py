"""Tests for m01. Expected values come from the formula in m01.md."""
import math

import m01


def test_w_is_linear_in_redshift():
    c = m01.w0wzCDM(w0=-0.9, wz=0.2)
    assert math.isclose(c.w(0), -0.9)
    assert math.isclose(c.w(0.5), -0.8)
    assert math.isclose(c.w(1.0), -0.7)


def test_default_is_cosmological_constant():
    c = m01.w0wzCDM()
    for z in (0, 0.5, 1.0):
        assert c.w(z) == -1.0
        assert math.isclose(c.de_density_scale(z), 1.0)


def test_density_ratio_is_one_today():
    assert math.isclose(m01.w0wzCDM(-0.8, 0.3).de_density_scale(0), 1.0)


def test_constant_w_gives_power_law():
    # w0 = -0.9, wz = 0: (1 + z)^0.3; w0 = 0 (matter): (1 + z)^3
    assert math.isclose(m01.w0wzCDM(-0.9, 0).de_density_scale(0.5), 1.1293469354568555)
    assert math.isclose(m01.w0wzCDM(0, 0).de_density_scale(1.0), 8.0)


def test_density_with_slope_known_values():
    # (1 + z)^(3(1 + w0 - wz)) * exp(+3 wz z)
    assert math.isclose(m01.w0wzCDM(-0.9, 0.2).de_density_scale(1.0), 1.4800203620629402)
    assert math.isclose(m01.w0wzCDM(-1.0, 0.5).de_density_scale(0.5), 1.1523488502587922)


def test_density_with_slope_matches_energy_conservation():
    # exp(3 * integral of (1 + w)/(1 + z)), midpoint rule, uses only w(z)
    c = m01.w0wzCDM(-0.9, 0.2)
    n, z = 2000, 0.8
    h = z / n
    total = sum((1 + c.w((i + 0.5) * h)) / (1 + (i + 0.5) * h) for i in range(n)) * h
    assert math.isclose(c.de_density_scale(z), math.exp(3 * total), rel_tol=1e-6)
