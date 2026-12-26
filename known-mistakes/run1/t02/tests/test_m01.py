"""Tests for m01. Expected densities follow from the continuity equation:
I(z) = exp(3 * integral_0^z (1 + w(x)) / (1 + x) dx), with w(x) = w0 + wz x."""
import math

import m01


def test_w_is_linear_in_redshift():
    c = m01.w0wzCDM(w0=-0.9, wz=0.2)
    assert math.isclose(c.w(0.0), -0.9)
    assert math.isclose(c.w(0.5), -0.8)
    assert math.isclose(c.w(1.0), -0.7)


def test_default_is_cosmological_constant():
    c = m01.w0wzCDM()
    for z in (0.0, 0.5, 3.0):
        assert math.isclose(c.w(z), -1.0)
        assert math.isclose(c.de_density_scale(z), 1.0)


def test_density_scale_is_one_today():
    assert math.isclose(m01.w0wzCDM(-0.8, 0.3).de_density_scale(0.0), 1.0)


def test_constant_w_gives_power_law():
    # w = -0.5: (1 + z)^1.5, at z = 3 this is 8
    assert math.isclose(m01.w0wzCDM(-0.5, 0.0).de_density_scale(3.0), 8.0)
    # w = 0 behaves like matter: (1 + z)^3
    assert math.isclose(m01.w0wzCDM(0.0, 0.0).de_density_scale(1.0), 8.0)


def test_varying_w_closed_form():
    # w0 = -1, wz = 0.2, z = 1: 2^(-0.6) * exp(+0.6)
    got = m01.w0wzCDM(-1.0, 0.2).de_density_scale(1.0)
    assert math.isclose(got, 2 ** -0.6 * math.exp(0.6), rel_tol=1e-12)


def test_varying_w_matches_numerical_integral():
    w0, wz, z, n = -0.9, 0.3, 0.8, 1000
    h = z / n
    xs = [(i + 0.5) * h for i in range(n)]
    integral = h * sum((1 + w0 + wz * x) / (1 + x) for x in xs)
    got = m01.w0wzCDM(w0, wz).de_density_scale(z)
    assert math.isclose(got, math.exp(3 * integral), rel_tol=1e-6)


def test_density_grows_with_z_when_w_above_minus_one():
    # w(z) = -1 + 0.2 z > -1 for z > 0, so the density must rise with z
    c = m01.w0wzCDM(-1.0, 0.2)
    assert 1.0 < c.de_density_scale(0.5) < c.de_density_scale(1.0)
