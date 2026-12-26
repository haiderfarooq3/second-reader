import math
import m01


def test_defaults_are_a_cosmological_constant():
    c = m01.w0wzCDM()
    for z in (0.0, 0.5, 3.0):
        assert c.w(z) == -1.0
        assert math.isclose(c.de_density_scale(z), 1.0)


def test_w_is_linear_in_z():
    c = m01.w0wzCDM(w0=-0.9, wz=0.2)
    assert math.isclose(c.w(0), -0.9)
    assert math.isclose(c.w(0.5), -0.8)
    assert math.isclose(c.w(1.0), -0.7)


def test_density_scale_is_one_today():
    assert m01.w0wzCDM(w0=-0.7, wz=0.4).de_density_scale(0) == 1.0


def test_density_scale_constant_w():
    # w = 0 behaves like matter (1+z)^3, w = -0.5 like (1+z)^1.5
    assert math.isclose(m01.w0wzCDM(w0=0.0).de_density_scale(1.0), 8.0)
    assert math.isclose(m01.w0wzCDM(w0=-0.5).de_density_scale(3.0), 8.0)


def test_density_scale_with_evolution():
    # exponent 3*(1-0.9-0.2) = -0.3, so 2**-0.3 * exp(0.6)
    c = m01.w0wzCDM(w0=-0.9, wz=0.2)
    assert math.isclose(c.de_density_scale(1.0), 2 ** -0.3 * math.exp(0.6))


def test_density_scale_matches_integral_of_w():
    # I(z) = exp(3 * integral of (1 + w(x)) / (1 + x) dx from 0 to z)
    w0, wz, z, n = -1.1, 0.3, 0.8, 2000
    h = z / n
    integral = sum((1 + w0 + wz * (i + 0.5) * h) / (1 + (i + 0.5) * h) for i in range(n)) * h
    got = m01.w0wzCDM(w0, wz).de_density_scale(z)
    assert math.isclose(got, math.exp(3 * integral), rel_tol=1e-6)
