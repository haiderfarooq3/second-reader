"""Tests for m11. Single days in each branch of Spinoni et al.; default base 18 C."""
import math

import m11


def test_cold_day_is_zero():
    assert m11.cooling_degree_days_approximation([17.0], [5.0], [11.0]) == 0


def test_hot_day_uses_mean():
    got = m11.cooling_degree_days_approximation([32.0], [20.0], [26.0])
    assert math.isclose(got, 8.0)


def test_mean_below_base():
    # (22 - 18) / 4
    got = m11.cooling_degree_days_approximation([22.0], [10.0], [16.0])
    assert math.isclose(got, 1.0)


def test_mean_above_base():
    # (28 - 18)/2 - (18 - 14)/4
    got = m11.cooling_degree_days_approximation([28.0], [14.0], [21.0])
    assert math.isclose(got, 4.0)


def test_days_are_summed():
    got = m11.cooling_degree_days_approximation(
        [17.0, 32.0, 22.0, 28.0], [5.0, 20.0, 10.0, 14.0], [11.0, 26.0, 16.0, 21.0])
    assert math.isclose(got, 13.0)


def test_other_threshold():
    # base 22: (28 - 22)/4, then 26 - 22
    got = m11.cooling_degree_days_approximation([28.0, 30.0], [14.0, 22.0], [21.0, 26.0], thresh=22.0)
    assert math.isclose(got, 5.5)


def test_branches_meet():
    # tasmin at the base: both formulas give 5; mean at the base: both give 1.5
    f = m11.cooling_degree_days_approximation
    assert math.isclose(f([28.0], [18.0], [23.0]), f([28.0], [18.0 - 1e-9], [23.0]), abs_tol=1e-6)
    assert math.isclose(f([24.0], [12.0], [18.0]), f([24.0], [12.0], [18.0 + 1e-9]), abs_tol=1e-6)
