import math

import m01


def test_w_is_linear_in_redshift():
    c = m01.w0wzCDM(w0=-0.9, wz=0.2)
    assert math.isclose(c.w(0.0), -0.9)
    assert math.isclose(c.w(0.5), -0.8)
    assert math.isclose(c.w(1.0), -0.7)


def test_default_is_cosmological_constant():
    c = m01.w0wzCDM()
    for z in (0.0, 0.5, 2.0):
        assert c.w(z) == -1.0
        assert math.isclose(c.de_density_scale(z), 1.0)


def test_density_scale_is_one_today():
    assert math.isclose(m01.w0wzCDM(-0.7, 0.3).de_density_scale(0.0), 1.0)


def test_density_scale_constant_w():
    # (1 + z)**(3 (1 + w0)) = 2**0.6
    assert math.isclose(m01.w0wzCDM(-0.8, 0.0).de_density_scale(1.0), 1.515716566510398)
    # pressureless matter: (1 + z)**3
    assert math.isclose(m01.w0wzCDM(0.0, 0.0).de_density_scale(1.0), 8.0)


def test_density_scale_with_varying_w():
    # 1 + w0 - wz = 0, so only exp(3 wz z) = exp(0.3) is left
    assert math.isclose(m01.w0wzCDM(-0.9, 0.1).de_density_scale(1.0), 1.3498588075760032)


def test_density_scale_agrees_with_integral_of_w():
    # rho(z)/rho(0) = exp(3 * integral of (1 + w)/(1 + z)), midpoint rule
    w0, wz, z = -0.85, 0.25, 0.8
    n = 20000
    h = z / n
    total = 0.0
    for i in range(n):
        x = (i + 0.5) * h
        total += (1 + w0 + wz * x) / (1 + x) * h
    assert math.isclose(m01.w0wzCDM(w0, wz).de_density_scale(z), math.exp(3 * total), rel_tol=1e-7)
