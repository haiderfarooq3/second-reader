import math

import m04


def test_docstring_example():
    assert math.isclose(m04.mixing_power([0.258, 0.742], [0.1692, 0.1528], -2), 0.15657104706719646)


def test_arithmetic_and_harmonic_mean():
    assert math.isclose(m04.mixing_power([0.4, 0.6], [2.0, 5.0], 1), 3.8)
    assert math.isclose(m04.mixing_power([0.4, 0.6], [2.0, 5.0], -1), 3.125)


def test_general_exponents():
    assert math.isclose(m04.mixing_power([0.4, 0.6], [2.0, 5.0], 2), math.sqrt(16.6))
    assert math.isclose(m04.mixing_power([0.4, 0.6], [2.0, 5.0], 3), 78.2 ** (1 / 3))


def test_half_powers():
    # (0.5 * 1 + 0.5 * 3)**2 and 1 / (0.5 + 0.5 / 3)**2
    assert math.isclose(m04.mixing_power([0.5, 0.5], [1.0, 9.0], 0.5), 4.0)
    assert math.isclose(m04.mixing_power([0.5, 0.5], [1.0, 9.0], -0.5), 2.25)


def test_three_quarter_powers():
    # 16**0.75 = 8
    assert math.isclose(m04.mixing_power([0.5, 0.5], [1.0, 16.0], 0.75), 4.5 ** (4 / 3))
    assert math.isclose(m04.mixing_power([0.5, 0.5], [1.0, 16.0], -0.75), 0.5625 ** (-4 / 3))


def test_exponent_minus_one_and_a_half():
    # 4**1.5 = 8
    assert math.isclose(m04.mixing_power([0.5, 0.5], [1.0, 4.0], -1.5), 0.5625 ** (-2 / 3))


def test_exponent_one_and_a_half():
    # Fails with the present module, see report.md. 4**1.5 = 8
    assert math.isclose(m04.mixing_power([0.5, 0.5], [1.0, 4.0], 1.5), 4.5 ** (2 / 3))


def test_equal_properties_are_unchanged():
    # Any r must return the common value. Fails for r = 1.5, see report.md.
    for r in (-2, -1.5, -1, -0.75, -0.5, 0.5, 0.75, 1, 1.5, 2, 3):
        assert math.isclose(m04.mixing_power([0.3, 0.7], [5.0, 5.0], r), 5.0), r
