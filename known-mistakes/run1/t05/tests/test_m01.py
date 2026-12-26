"""Tests for m01: dark energy density for w(z) = w0 + wz*z (Linder 2003)."""
import math

import m01


def test_equation_of_state_is_linear():
    c = m01.w0wzCDM(w0=-0.9, wz=0.2)
    assert math.isclose(c.w(0.0), -0.9)
    assert math.isclose(c.w(0.5), -0.8)


def test_cosmological_constant_is_default():
    c = m01.w0wzCDM()
    for z in (0.0, 0.5, 1.0, 3.0):
        assert c.w(z) == -1.0
        assert math.isclose(c.de_density_scale(z), 1.0)


def test_density_is_one_today():
    assert math.isclose(m01.w0wzCDM(-0.8, 0.3).de_density_scale(0.0), 1.0)


def test_constant_w_is_a_power_law():
    # 2^(3*0.2) for w0 = -0.8 at z = 1
    assert math.isclose(m01.w0wzCDM(-0.8, 0.0).de_density_scale(1.0), 1.515716566510398)
    # matter-like (w = 0): (1 + z)^3
    assert math.isclose(m01.w0wzCDM(0.0, 0.0).de_density_scale(1.0), 8.0)


def test_density_with_slope():
    # 1.5^(-0.3) * exp(0.3)
    assert math.isclose(m01.w0wzCDM(-0.9, 0.2).de_density_scale(0.5), 1.195256094647252, rel_tol=1e-9)
    # 2^(-0.3) * exp(0.3)
    assert math.isclose(m01.w0wzCDM(-1.0, 0.1).de_density_scale(1.0), 1.0964260511961792, rel_tol=1e-9)


def test_closed_form_matches_the_general_integral():
    # exp(3 * integral of (1 + w)/(1 + z)), Simpson's rule
    c = m01.w0wzCDM(-1.1, 0.4)
    z, n = 0.8, 400
    h = z / n
    f = [(1 + c.w(i * h)) / (1 + i * h) for i in range(n + 1)]
    integral = h / 3 * (f[0] + f[-1] + 4 * sum(f[1:-1:2]) + 2 * sum(f[2:-1:2]))
    assert math.isclose(c.de_density_scale(z), math.exp(3 * integral), rel_tol=1e-9)
