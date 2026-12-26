"""Tests for m11 (cooling degree days, Spinoni et al.)."""
import math

import m11


def test_cold_day_counts_nothing():
    assert m11.cooling_degree_days_approximation([15.0], [5.0], [10.0]) == 0


def test_hot_day_uses_the_mean():
    # all day above 18: 25 - 18
    assert math.isclose(m11.cooling_degree_days_approximation([30.0], [20.0], [25.0]), 7.0)


def test_mean_below_threshold_maximum_above():
    # (22 - 18) / 4
    assert math.isclose(m11.cooling_degree_days_approximation([22.0], [10.0], [16.0]), 1.0)


def test_mean_above_threshold_minimum_below():
    # (28 - 18)/2 - (18 - 14)/4
    assert math.isclose(m11.cooling_degree_days_approximation([28.0], [14.0], [21.0]), 4.0)


def test_days_are_summed():
    got = m11.cooling_degree_days_approximation(
        [15.0, 22.0, 28.0, 30.0], [5.0, 10.0, 14.0, 20.0], [10.0, 16.0, 21.0, 25.0])
    assert math.isclose(got, 12.0)


def test_other_threshold():
    # threshold 22: (28 - 22)/4 = 1.5
    got = m11.cooling_degree_days_approximation([28.0], [14.0], [21.0], thresh=22.0)
    assert math.isclose(got, 1.5)


def test_branches_join_without_a_jump():
    # tas = (tasmax + tasmin)/2; crossing tas = 18 and tasmin = 18
    f = m11.cooling_degree_days_approximation
    e = 1e-7
    assert math.isclose(f([24 - e], [12 - e], [18 - e]), f([24 + e], [12 + e], [18 + e]), abs_tol=1e-6)
    assert math.isclose(f([26 - e], [18 - e], [22 - e]), f([26 + e], [18 + e], [22 + e]), abs_tol=1e-6)
