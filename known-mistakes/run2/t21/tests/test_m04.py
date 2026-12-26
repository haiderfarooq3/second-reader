import math
import m04


def test_documented_example():
    got = m04.mixing_power([0.258, 0.742], [0.1692, 0.1528], -2)
    assert math.isclose(got, 0.15657104706719646, rel_tol=1e-12)


def test_arithmetic_and_harmonic_mean():
    assert math.isclose(m04.mixing_power([0.25, 0.75], [2.0, 6.0], 1), 5.0)
    # 1 / (0.5/2 + 0.5/6) = 3
    assert math.isclose(m04.mixing_power([0.5, 0.5], [2.0, 6.0], -1), 3.0)


def test_half_powers():
    # sqrt of 4 and 16: mean 3 -> 9;  1/2 and 1/4: mean 3/8 -> 64/9
    assert math.isclose(m04.mixing_power([0.5, 0.5], [4.0, 16.0], 0.5), 9.0)
    assert math.isclose(m04.mixing_power([0.5, 0.5], [4.0, 16.0], -0.5), 64 / 9)


def test_three_halves_powers():
    # 4**1.5 = 8, 16**1.5 = 64: mean 36
    assert math.isclose(m04.mixing_power([0.5, 0.5], [4.0, 16.0], 1.5), 36 ** (2 / 3))
    # 1/8 and 1/64: mean 9/128
    assert math.isclose(m04.mixing_power([0.5, 0.5], [4.0, 16.0], -1.5), (128 / 9) ** (2 / 3))


def test_three_quarter_powers():
    # 16**0.75 = 8, 81**0.75 = 27: mean 17.5
    assert math.isclose(m04.mixing_power([0.5, 0.5], [16.0, 81.0], 0.75), 17.5 ** (4 / 3))
    # 1/8 and 1/27: mean 35/432
    assert math.isclose(m04.mixing_power([0.5, 0.5], [16.0, 81.0], -0.75), (432 / 35) ** (4 / 3))


def test_general_powers():
    # 0.5*9 + 0.5*16 = 12.5;  0.5*1 + 0.5*27 = 14
    assert math.isclose(m04.mixing_power([0.5, 0.5], [3.0, 4.0], 2), math.sqrt(12.5))
    assert math.isclose(m04.mixing_power([0.5, 0.5], [1.0, 3.0], 3), 14 ** (1 / 3))


def test_equal_properties_are_unchanged_for_every_power():
    for r in (-3, -2, -1.5, -1, -0.75, -0.5, 0.5, 0.75, 1, 1.5, 2, 3):
        assert math.isclose(m04.mixing_power([0.2, 0.3, 0.5], [7.0, 7.0, 7.0], r), 7.0), r


def test_power_mean_increases_with_r():
    v = [m04.mixing_power([0.4, 0.6], [1.0, 5.0], r)
         for r in (-3, -2, -1.5, -1, -0.75, -0.5, 0.5, 0.75, 1, 1.5, 2)]
    assert v == sorted(v)
