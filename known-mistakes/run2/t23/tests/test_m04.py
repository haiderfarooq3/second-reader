import math
import m04


def test_docstring_example():
    got = m04.mixing_power([0.258, 0.742], [0.1692, 0.1528], -2)
    assert math.isclose(got, 0.15657104706719646, rel_tol=1e-12)


def test_arithmetic_mean():
    assert math.isclose(m04.mixing_power([0.25, 0.75], [10.0, 20.0], 1), 17.5)


def test_harmonic_mean():
    # 1 / (0.5/2 + 0.5/6) = 3
    assert math.isclose(m04.mixing_power([0.5, 0.5], [2.0, 6.0], -1), 3.0)


def test_square_and_cube():
    assert math.isclose(m04.mixing_power([0.5, 0.5], [1.0, 7.0], 2), 5.0)
    assert math.isclose(m04.mixing_power([0.5, 0.5], [1.0, 3.0], 3), 14 ** (1 / 3))


def test_half_powers():
    # sqrt(1)=1, sqrt(9)=3
    assert math.isclose(m04.mixing_power([0.5, 0.5], [1.0, 9.0], 0.5), 4.0)
    assert math.isclose(m04.mixing_power([0.5, 0.5], [1.0, 9.0], -0.5), 2.25)


def test_every_shortcut_agrees_with_the_general_formula():
    z, p = [0.2, 0.3, 0.5], [1.7, 4.2, 9.1]
    for r in (-2, -1.5, -1, -0.75, -0.5, 0.5, 0.75, 1.5):
        want = sum(a * b ** r for a, b in zip(z, p)) ** (1 / r)
        assert math.isclose(m04.mixing_power(z, p, r), want, rel_tol=1e-12), r


def test_equal_components_give_the_same_property():
    for r in (-3, -2, -1.5, -1, -0.75, -0.5, 0.5, 0.75, 1, 1.5, 2):
        assert math.isclose(m04.mixing_power([0.3, 0.7], [5.0, 5.0], r), 5.0), r


def test_result_increases_with_r():
    vals = [m04.mixing_power([0.4, 0.6], [1.0, 8.0], r)
            for r in (-3, -2, -1.5, -1, -0.75, -0.5, 0.5, 0.75, 1, 1.5, 2)]
    assert vals == sorted(vals)
    assert 1.0 < vals[0] and vals[-1] < 8.0
