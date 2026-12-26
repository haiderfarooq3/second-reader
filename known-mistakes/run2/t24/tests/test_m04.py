"""Tests for m04: power law mixing rule, prop = (sum z_i * prop_i^r)^(1/r)."""
import math

import m04


def test_docstring_example():
    assert math.isclose(m04.mixing_power([0.258, 0.742], [0.1692, 0.1528], -2), 0.15657104706719646)


def test_arithmetic_and_harmonic_mean():
    assert math.isclose(m04.mixing_power([0.25, 0.75], [2.0, 6.0], 1), 5.0)
    assert math.isclose(m04.mixing_power([0.5, 0.5], [2.0, 6.0], -1), 3.0)


def test_general_exponent():
    assert math.isclose(m04.mixing_power([0.5, 0.5], [1.0, 7.0], 2), 5.0)
    assert math.isclose(m04.mixing_power([0.5, 0.5], [1.0, 3.0], 3), 14 ** (1 / 3))


def test_half_powers():
    # sqrt: (0.5*2 + 0.5*4)^2 = 9;  1/sqrt: (0.5/2 + 0.5/4)^-2 = 64/9
    assert math.isclose(m04.mixing_power([0.5, 0.5], [4.0, 16.0], 0.5), 9.0)
    assert math.isclose(m04.mixing_power([0.5, 0.5], [4.0, 16.0], -0.5), 64 / 9)


def test_three_halves_powers():
    # 4^1.5 = 8, 16^1.5 = 64
    assert math.isclose(m04.mixing_power([0.5, 0.5], [4.0, 16.0], 1.5), 36 ** (2 / 3))
    assert math.isclose(m04.mixing_power([0.5, 0.5], [4.0, 16.0], -1.5), (9 / 128) ** (-2 / 3))


def test_minus_three_quarters():
    # 16^0.75 = 8, 81^0.75 = 27
    expected = (0.5 / 8 + 0.5 / 27) ** (-4 / 3)
    assert math.isclose(m04.mixing_power([0.5, 0.5], [16.0, 81.0], -0.75), expected)


def test_three_quarters():
    # Fails while the module ends with prop**(3/4) instead of prop**(4/3).
    result = m04.mixing_power([0.5, 0.5], [16.0, 81.0], 0.75)
    assert math.isclose(result, 17.5 ** (4 / 3)), result


def test_equal_components_give_that_value():
    # Any mean of equal values is that value. Fails for r = 0.75 only (see above).
    for r in (-2, -1.5, -1, -0.75, -0.5, 0.5, 0.75, 1, 1.5, 2, 3):
        result = m04.mixing_power([0.3, 0.7], [16.0, 16.0], r)
        assert math.isclose(result, 16.0), (r, result)
