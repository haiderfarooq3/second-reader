"""Tests for m04: power law mixing rule."""
import math

import m04

FRACS = (0.3, 0.7)
PROPS = (4.0, 9.0)


def test_docstring_example():
    got = m04.mixing_power([0.258, 0.742], [0.1692, 0.1528], -2)
    assert math.isclose(got, 0.15657104706719646, rel_tol=1e-12)


def test_arithmetic_and_harmonic_mean():
    assert math.isclose(m04.mixing_power(FRACS, PROPS, 1), 7.5)
    # 1 / (0.3/4 + 0.7/9)
    assert math.isclose(m04.mixing_power(FRACS, PROPS, -1), 6.545454545454546)


def test_half_powers():
    # (0.3*2 + 0.7*3)^2 and (0.3/2 + 0.7/3)^-2
    assert math.isclose(m04.mixing_power(FRACS, PROPS, 0.5), 7.29)
    assert math.isclose(m04.mixing_power(FRACS, PROPS, -0.5), 6.805293005671078)


def test_three_quarter_powers():
    assert math.isclose(m04.mixing_power(FRACS, PROPS, 0.75), 7.398171113870303)
    assert math.isclose(m04.mixing_power(FRACS, PROPS, -0.75), 6.67580315667477)


def test_power_1_5():
    # 4^1.5 = 8, 9^1.5 = 27: (0.3*8 + 0.7*27)^(2/3) = 21.3^(2/3)
    got = m04.mixing_power(FRACS, PROPS, 1.5)
    assert math.isclose(got, 7.683983122655096, rel_tol=1e-9), got


def test_power_minus_1_5():
    # (0.3/8 + 0.7/27)^(-2/3)
    assert math.isclose(m04.mixing_power(FRACS, PROPS, -1.5), 6.287656232530873)


def test_general_powers():
    # sqrt(0.3*16 + 0.7*81) and (0.3*64 + 0.7*729)^(1/3)
    assert math.isclose(m04.mixing_power(FRACS, PROPS, 2), 7.84219357067906)
    assert math.isclose(m04.mixing_power(FRACS, PROPS, 3), 8.090126668360572)
