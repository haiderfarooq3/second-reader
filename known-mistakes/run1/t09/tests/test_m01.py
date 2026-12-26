"""Tests for m01 (w(z) = w0 + wz*z dark energy)."""
import math

import m01


def test_w_is_linear_in_redshift():
    c = m01.w0wzCDM(w0=-0.9, wz=0.2)
    assert math.isclose(c.w(0.0), -0.9)
    assert math.isclose(c.w(0.5), -0.8)
    assert math.isclose(c.w(1.0), -0.7)


def test_defaults_are_a_cosmological_constant():
    c = m01.w0wzCDM()
    for z in (0.0, 0.5, 3.0):
        assert math.isclose(c.w(z), -1.0)
        assert math.isclose(c.de_density_scale(z), 1.0)


def test_density_scale_is_one_today():
    assert math.isclose(m01.w0wzCDM(-0.8, 0.3).de_density_scale(0.0), 1.0)


def test_constant_w_gives_a_power_law():
    # w0 = -0.5, wz = 0: (1+z)^1.5, at z = 3 that is 4^1.5 = 8
    assert math.isclose(m01.w0wzCDM(-0.5, 0.0).de_density_scale(3.0), 8.0)
    # w0 = 0 behaves like matter: (1+z)^3
    assert math.isclose(m01.w0wzCDM(0.0, 0.0).de_density_scale(1.0), 8.0)


def test_density_scale_matches_integral_of_w():
    # Definition: I(z) = exp(3 * integral_0^z (1 + w(x)) / (1 + x) dx),
    # integrated here with Simpson's rule.
    # FAILS on the present code: the sign in exp(-3 wz z) should be +.
    w0, wz, z, n = -0.9, 0.2, 0.5, 200
    h = z / n
    f = [(1 + w0 + wz * i * h) / (1 + i * h) for i in range(n + 1)]
    integral = h / 3 * (f[0] + f[-1] + 4 * sum(f[1:-1:2]) + 2 * sum(f[2:-1:2]))
    got = m01.w0wzCDM(w0, wz).de_density_scale(z)
    assert math.isclose(got, math.exp(3 * integral), rel_tol=1e-8), got


def test_density_slope_today_depends_only_on_w0():
    # d ln(rho)/dz at z=0 is 3(1+w0), whatever wz is.
    # FAILS on the present code, same cause as the integral test.
    c, h = m01.w0wzCDM(-0.9, 0.2), 1e-5
    slope = (math.log(c.de_density_scale(h)) - math.log(c.de_density_scale(-h))) / (2 * h)
    assert math.isclose(slope, 0.3, rel_tol=1e-6), slope
