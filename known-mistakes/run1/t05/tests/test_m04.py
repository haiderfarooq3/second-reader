"""Tests for m04: weighted power mean, DLMF 1.2.21."""
import math

import m04


def test_example_of_the_docstring():
    assert math.isclose(m04.mixing_power([0.258, 0.742], [0.1692, 0.1528], -2), 0.15657104706719646)


def test_arithmetic_and_harmonic_mean():
    assert math.isclose(m04.mixing_power([0.2, 0.3, 0.5], [1.0, 4.0, 9.0], 1), 5.9)
    # 1 / (0.2 + 0.3/4 + 0.5/9)
    assert math.isclose(m04.mixing_power([0.2, 0.3, 0.5], [1.0, 4.0, 9.0], -1), 3.0252100840336134)


def test_general_branch():
    assert math.isclose(m04.mixing_power([0.2, 0.3, 0.5], [1.0, 4.0, 9.0], 2), math.sqrt(45.5))
    assert math.isclose(m04.mixing_power([0.2, 0.3, 0.5], [1.0, 4.0, 9.0], 3), 7.267851371900843)
    assert math.isclose(m04.mixing_power([0.2, 0.3, 0.5], [1.0, 4.0, 9.0], -3), 1.6949307390352604)


def test_exponents_plus_minus_one_half():
    # (0.2*1 + 0.3*2 + 0.5*3)^2
    assert math.isclose(m04.mixing_power([0.2, 0.3, 0.5], [1.0, 4.0, 9.0], 0.5), 5.29)
    assert math.isclose(m04.mixing_power([0.2, 0.3, 0.5], [1.0, 4.0, 9.0], -0.5), 3.7460978147762756)


def test_exponents_plus_minus_three_quarters():
    assert math.isclose(m04.mixing_power([0.2, 0.3, 0.5], [1.0, 4.0, 9.0], 0.75), 5.612868411933757)
    assert math.isclose(m04.mixing_power([0.2, 0.3, 0.5], [1.0, 4.0, 9.0], -0.75), 3.3672819970847656)


def test_exponent_one_and_a_half():
    # (0.2*1 + 0.3*8 + 0.5*27)^(2/3)
    assert math.isclose(m04.mixing_power([0.2, 0.3, 0.5], [1.0, 4.0, 9.0], 1.5), 16.1 ** (2 / 3))


def test_exponent_minus_one_and_a_half():
    # (0.2 + 0.3/8 + 0.5/27)^(-2/3)
    assert math.isclose(m04.mixing_power([0.2, 0.3, 0.5], [1.0, 4.0, 9.0], -1.5), 2.480194536995261)


def test_equal_components_give_the_same_property():
    for r in (-3, -2, -1.5, -1, -0.75, -0.5, 0.5, 0.75, 1, 1.5, 2, 3):
        assert math.isclose(m04.mixing_power([0.4, 0.6], [2.5, 2.5], r), 2.5), r


def test_mean_grows_with_the_exponent():
    # power means never decrease with r and stay between min and max
    rs = (-3, -2, -1.5, -1, -0.75, -0.5, 0.5, 0.75, 1, 1.5, 2, 3)
    m = [m04.mixing_power([0.2, 0.3, 0.5], [1.0, 4.0, 9.0], r) for r in rs]
    assert all(a < b for a, b in zip(m, m[1:]))
    assert 1.0 < m[0] and m[-1] < 9.0


def test_zero_property_with_negative_exponent():
    # DLMF 1.2.22: M(r) = 0 when r < 0 and one property is 0
    for r in (-1, -3):
        assert m04.mixing_power([0.5, 0.5], [0.0, 2.0], r) == 0.0
