import math
import m04


def power_mean(z, x, r):
    return sum(a * b ** r for a, b in zip(z, x)) ** (1.0 / r)


def test_docstring_example():
    got = m04.mixing_power([0.258, 0.742], [0.1692, 0.1528], -2)
    assert math.isclose(got, 0.15657104706719646, rel_tol=1e-12)


def test_arithmetic_and_harmonic_mean():
    assert math.isclose(m04.mixing_power([0.5, 0.5], [2.0, 6.0], 1), 4.0)
    assert math.isclose(m04.mixing_power([0.5, 0.5], [2.0, 6.0], -1), 3.0)


def test_general_exponents():
    assert math.isclose(m04.mixing_power([0.5, 0.5], [1.0, 7.0], 2), 5.0)
    assert math.isclose(m04.mixing_power([0.3, 0.7], [2.0, 5.0], 3), 89.9 ** (1 / 3))


def test_half_exponents():
    assert math.isclose(m04.mixing_power([0.5, 0.5], [1.0, 9.0], 0.5), 4.0)
    assert math.isclose(m04.mixing_power([0.5, 0.5], [1.0, 9.0], -0.5), 2.25)


def test_three_halves_exponents():
    for r in (1.5, -1.5):
        got = m04.mixing_power([0.3, 0.7], [2.0, 5.0], r)
        assert math.isclose(got, power_mean([0.3, 0.7], [2.0, 5.0], r))


def test_minus_three_quarters_exponent():
    got = m04.mixing_power([0.3, 0.7], [2.0, 5.0], -0.75)
    assert math.isclose(got, 3.536939361435459)


def test_three_quarters_exponent():
    # (0.3 * 2**0.75 + 0.7 * 5**0.75) ** (4/3)
    got = m04.mixing_power([0.3, 0.7], [2.0, 5.0], 0.75)
    assert math.isclose(got, 4.031524154539802)


def test_equal_properties_give_that_property():
    for r in (-2, -1.5, -1, -0.75, -0.5, 0.5, 0.75, 1, 1.5, 2, 3):
        got = m04.mixing_power([0.4, 0.6], [7.0, 7.0], r)
        assert math.isclose(got, 7.0), 'r = %s gives %s' % (r, got)
