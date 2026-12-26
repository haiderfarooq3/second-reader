import math
import m01


def _density_by_integration(w0, wz, z, n=2000):
    # definition: rho(z)/rho0 = exp(3 * integral_0^z (1 + w(x)) / (1 + x) dx), Simpson rule
    h = z / n
    total = 0.0
    for i in range(n + 1):
        x = i * h
        weight = 1 if i in (0, n) else (4 if i % 2 else 2)
        total += weight * (1 + w0 + wz * x) / (1 + x)
    return math.exp(3 * total * h / 3)


def test_w_is_linear_in_redshift():
    c = m01.w0wzCDM(w0=-0.9, wz=0.2)
    assert math.isclose(c.w(0), -0.9)
    assert math.isclose(c.w(0.5), -0.8)
    assert math.isclose(c.w(1.0), -0.7)


def test_defaults_are_a_cosmological_constant():
    c = m01.w0wzCDM()
    for z in (0.0, 0.5, 3.0):
        assert c.w(z) == -1.0
        assert math.isclose(c.de_density_scale(z), 1.0)


def test_density_scale_is_one_today():
    assert math.isclose(m01.w0wzCDM(-0.8, 0.3).de_density_scale(0.0), 1.0)


def test_density_scale_constant_w():
    # w = 0 dilutes like matter, w = 1/3 like radiation
    assert math.isclose(m01.w0wzCDM(0.0, 0.0).de_density_scale(1.0), 8.0)
    assert math.isclose(m01.w0wzCDM(1 / 3, 0.0).de_density_scale(1.0), 16.0)


def test_density_scale_worked_value_with_wz():
    # exponent 3(1 + w0 - wz): 2**(3 * (1 - 0.9 - 0.2)) * exp(0.6) = 2**-0.3 * exp(0.6)
    got = m01.w0wzCDM(-0.9, 0.2).de_density_scale(1.0)
    assert math.isclose(got, 1.4800106, rel_tol=1e-6), got


def test_density_scale_matches_integral_of_w():
    for w0, wz, z in ((-0.9, 0.2, 0.5), (-1.0, 0.1, 1.0), (-1.1, -0.3, 0.8)):
        got = m01.w0wzCDM(w0, wz).de_density_scale(z)
        want = _density_by_integration(w0, wz, z)
        assert math.isclose(got, want, rel_tol=1e-8), (w0, wz, z, got, want)
