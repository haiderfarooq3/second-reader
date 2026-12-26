"""Tests for m01: dark energy with w(z) = w0 + wz*z."""
import math

import m01


def test_defaults_are_a_cosmological_constant():
    c = m01.w0wzCDM()
    assert c.w(0.7) == -1.0
    assert math.isclose(c.de_density_scale(0.7), 1.0)


def test_w_is_linear_in_z():
    c = m01.w0wzCDM(w0=-0.9, wz=0.2)
    assert math.isclose(c.w(0.0), -0.9)
    assert math.isclose(c.w(0.5), -0.8)
    assert math.isclose(c.w(1.0), -0.7)


def test_density_scale_is_one_today():
    assert math.isclose(m01.w0wzCDM(-0.8, 0.3).de_density_scale(0.0), 1.0)


def test_density_scale_constant_w():
    # w = 0 dilutes like matter, w = 1/3 like radiation
    assert math.isclose(m01.w0wzCDM(0.0, 0.0).de_density_scale(1.0), 8.0)
    assert math.isclose(m01.w0wzCDM(1 / 3, 0.0).de_density_scale(1.0), 16.0)


def test_density_scale_with_evolution_by_hand():
    # exponent 3*(1 - 0.9 - 0.1) = 0, only exp(3*0.1*0.5) is left
    assert math.isclose(m01.w0wzCDM(-0.9, 0.1).de_density_scale(0.5), 1.1618342427282831)


def test_density_scale_matches_integral_of_w():
    # definition: ln I = 3 * integral_0^z (1 + w(x)) / (1 + x) dx, by Simpson's rule
    w0, wz, z, n = -0.85, 0.25, 0.8, 200
    h = z / n
    total = 0.0
    for i in range(n + 1):
        x = i * h
        weight = 1 if i in (0, n) else (4 if i % 2 else 2)
        total += weight * (1 + w0 + wz * x) / (1 + x)
    expected = math.exp(3 * total * h / 3)
    assert math.isclose(m01.w0wzCDM(w0, wz).de_density_scale(z), expected, rel_tol=1e-9)
