import math
import m01


def _density_by_integration(w0, wz, z, n=2000):
    # rho/rho0 = exp(3 * integral_0^z (1 + w(x)) / (1 + x) dx), Simpson's rule
    def f(x):
        return (1 + w0 + wz * x) / (1 + x)
    h = z / n
    s = f(0) + f(z) + sum((4 if i % 2 else 2) * f(i * h) for i in range(1, n))
    return math.exp(3 * s * h / 3)


def test_w_is_linear_in_redshift():
    c = m01.w0wzCDM(w0=-0.9, wz=0.2)
    assert math.isclose(c.w(0), -0.9)
    assert math.isclose(c.w(0.5), -0.8)
    assert math.isclose(c.w(1.0), -0.7)


def test_defaults_are_a_cosmological_constant():
    c = m01.w0wzCDM()
    for z in (0, 0.5, 3.0):
        assert c.w(z) == -1.0
        assert math.isclose(c.de_density_scale(z), 1.0)


def test_density_scale_is_one_today():
    assert math.isclose(m01.w0wzCDM(-0.8, 0.3).de_density_scale(0), 1.0)


def test_density_scale_constant_w():
    # wz = 0: (1+z)^(3(1+w0))
    assert math.isclose(m01.w0wzCDM(-0.5, 0).de_density_scale(3.0), 8.0)
    assert math.isclose(m01.w0wzCDM(0.0, 0).de_density_scale(1.0), 8.0)


def test_density_scale_closed_form_with_wz():
    # exponent is 3(1 + w0 - wz): with w0=-1, wz=0.5, z=1 -> 2^-1.5 * e^1.5
    got = m01.w0wzCDM(-1.0, 0.5).de_density_scale(1.0)
    assert math.isclose(got, 2 ** -1.5 * math.exp(1.5), rel_tol=1e-12), got


def test_density_scale_matches_integral_of_w():
    for w0, wz, z in ((-0.9, 0.2, 0.5), (-1.1, -0.3, 1.0)):
        got = m01.w0wzCDM(w0, wz).de_density_scale(z)
        want = _density_by_integration(w0, wz, z)
        assert math.isclose(got, want, rel_tol=1e-9), (got, want)
