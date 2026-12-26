"""Tests for m04. Weights 1/4 and 3/4 with properties 1 and 16 give exact numbers."""
import math

import m04


def test_docstring_example():
    assert math.isclose(m04.mixing_power([0.258, 0.742], [0.1692, 0.1528], -2), 0.15657104706719646)


def test_arithmetic_and_harmonic_mean():
    assert math.isclose(m04.mixing_power([0.25, 0.75], [1.0, 16.0], 1), 12.25)
    assert math.isclose(m04.mixing_power([0.25, 0.75], [1.0, 16.0], -1), 64 / 19)


def test_exponents_plus_minus_half():
    # (0.25 + 0.75*4)^2 and (0.25 + 0.75/4)^-2
    assert math.isclose(m04.mixing_power([0.25, 0.75], [1.0, 16.0], 0.5), 10.5625)
    assert math.isclose(m04.mixing_power([0.25, 0.75], [1.0, 16.0], -0.5), 256 / 49)


def test_exponents_plus_minus_one_and_a_half():
    # 16^1.5 = 64
    assert math.isclose(m04.mixing_power([0.25, 0.75], [1.0, 16.0], 1.5), 48.25 ** (2 / 3))
    assert math.isclose(m04.mixing_power([0.25, 0.75], [1.0, 16.0], -1.5), (0.25 + 0.75 / 64) ** (-2 / 3))


def test_exponents_plus_minus_three_quarters():
    # 16^0.75 = 8
    assert math.isclose(m04.mixing_power([0.25, 0.75], [1.0, 16.0], 0.75), 6.25 ** (4 / 3))
    assert math.isclose(m04.mixing_power([0.25, 0.75], [1.0, 16.0], -0.75), (0.25 + 0.75 / 8) ** (-4 / 3))


def test_general_branch():
    # r = 2: sqrt(0.25*9 + 0.75*25) = sqrt(21); r = 3: cube root of 0.5*1 + 0.5*27
    assert math.isclose(m04.mixing_power([0.25, 0.75], [3.0, 5.0], 2), math.sqrt(21))
    assert math.isclose(m04.mixing_power([0.5, 0.5], [1.0, 3.0], 3), 14 ** (1 / 3))
    assert math.isclose(m04.mixing_power([0.25, 0.75], [1.0, 2.0], -3), (0.25 + 0.75 / 8) ** (-1 / 3))


def test_equal_properties_give_that_property():
    for r in (-3, -2, -1.5, -1, -0.75, -0.5, 0.3, 0.5, 0.75, 1, 1.5, 2):
        assert math.isclose(m04.mixing_power([0.2, 0.3, 0.5], [7.0, 7.0, 7.0], r), 7.0)


def test_mean_increases_with_exponent():
    rs = (-3, -2, -1.5, -1, -0.75, -0.5, 0.3, 0.5, 0.75, 1, 1.5, 2)
    values = [m04.mixing_power([0.2, 0.3, 0.5], [2.0, 5.0, 9.0], r) for r in rs]
    assert all(a < b for a, b in zip(values, values[1:]))
    assert 2.0 < values[0] and values[-1] < 9.0
