"""Tests for m04 (power law mixing rule)."""
import math

import m04


def test_docstring_example():
    got = m04.mixing_power([0.258, 0.742], [0.1692, 0.1528], -2)
    assert math.isclose(got, 0.15657104706719646, rel_tol=1e-12)


def test_r_1_is_the_weighted_mean():
    assert math.isclose(m04.mixing_power([0.25, 0.75], [2.0, 6.0], 1), 5.0)


def test_r_minus_1_is_the_harmonic_mean():
    # 1 / (0.5/2 + 0.5/6) = 3
    assert math.isclose(m04.mixing_power([0.5, 0.5], [2.0, 6.0], -1), 3.0)


def test_half_powers_by_hand():
    # r = 0.5: (0.5*1 + 0.5*3)^2 = 4;  r = -0.5: (0.5*1 + 0.5/3)^-2 = 2.25
    assert math.isclose(m04.mixing_power([0.5, 0.5], [1.0, 9.0], 0.5), 4.0)
    assert math.isclose(m04.mixing_power([0.5, 0.5], [1.0, 9.0], -0.5), 2.25)


def test_every_shortcut_agrees_with_the_definition():
    z, p = [0.2, 0.3, 0.5], [1.7, 4.2, 9.9]
    for r in (-2.0, -1.5, -1.0, -0.75, -0.5, 0.5, 0.75, 1.5):
        expected = sum(a * b**r for a, b in zip(z, p)) ** (1 / r)
        assert math.isclose(m04.mixing_power(z, p, r), expected, rel_tol=1e-12), r


def test_general_exponents():
    # r = 2: sqrt(0.5*1 + 0.5*49) = 5;  r = 3: (0.5*8 + 0.5*64)^(1/3)
    assert math.isclose(m04.mixing_power([0.5, 0.5], [1.0, 7.0], 2), 5.0)
    assert math.isclose(m04.mixing_power([0.5, 0.5], [2.0, 4.0], 3) ** 3, 36.0)


def test_equal_properties_are_unchanged():
    for r in (-3, -2, -1.5, -1, -0.75, -0.5, 0.5, 0.75, 1, 1.5, 2):
        assert math.isclose(m04.mixing_power([0.3, 0.7], [4.2, 4.2], r), 4.2), r


def test_mixture_value_rises_with_r():
    v = [m04.mixing_power([0.4, 0.6], [1.0, 5.0], r) for r in (-2, -1, -0.5, 0.5, 1, 1.5, 2)]
    assert v == sorted(v) and v[0] > 1.0 and v[-1] < 5.0
