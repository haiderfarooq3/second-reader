"""Tests for m04: power mean of properties, hand-computed."""
import math

import m04


def test_docstring_example():
    got = m04.mixing_power([0.258, 0.742], [0.1692, 0.1528], -2)
    assert math.isclose(got, 0.15657104706719646, rel_tol=1e-12)


def test_arithmetic_and_harmonic_mean():
    assert math.isclose(m04.mixing_power([0.25, 0.75], [2.0, 6.0], 1), 5.0)
    assert math.isclose(m04.mixing_power([0.5, 0.5], [1.0, 3.0], -1), 1.5)


def test_general_exponents():
    assert math.isclose(m04.mixing_power([0.5, 0.5], [1.0, 7.0], 2), 5.0)
    assert math.isclose(m04.mixing_power([0.5, 0.5], [1.0, 2.0], 3), 4.5 ** (1 / 3))


def test_half_powers():
    # (0.5*1 + 0.5*3)^2 = 4 ; (0.5 + 0.5/3)^-2 = 2.25
    assert math.isclose(m04.mixing_power([0.5, 0.5], [1.0, 9.0], 0.5), 4.0)
    assert math.isclose(m04.mixing_power([0.5, 0.5], [1.0, 9.0], -0.5), 2.25)


def test_three_halves_powers():
    # 4^1.5 = 8
    assert math.isclose(m04.mixing_power([0.5, 0.5], [1.0, 4.0], 1.5), 4.5 ** (2 / 3))
    assert math.isclose(m04.mixing_power([0.5, 0.5], [1.0, 4.0], -1.5), 0.5625 ** (-2 / 3))


def test_three_quarter_powers():
    # 16^0.75 = 8
    assert math.isclose(m04.mixing_power([0.5, 0.5], [1.0, 16.0], 0.75), 4.5 ** (4 / 3))
    assert math.isclose(m04.mixing_power([0.5, 0.5], [1.0, 16.0], -0.75), 0.5625 ** (-4 / 3))


def test_equal_properties_are_unchanged():
    for r in (-3, -2, -1.5, -1, -0.75, -0.5, 0.5, 0.75, 1, 1.5, 2.5):
        assert math.isclose(m04.mixing_power([0.2, 0.3, 0.5], [7.0] * 3, r), 7.0)


def test_power_mean_grows_with_exponent():
    rs = (-2, -1.5, -1, -0.75, -0.5, 0.5, 0.75, 1, 1.5, 2)
    v = [m04.mixing_power([0.4, 0.6], [1.0, 5.0], r) for r in rs]
    assert all(a < b for a, b in zip(v, v[1:]))
