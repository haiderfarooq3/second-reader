"""Tests for m11: cooling degree days, UK Met Office method."""
import math

import m11


def test_cold_day():
    assert m11.cooling_degree_days_approximation([15.0], [5.0], [10.0]) == 0.0


def test_mostly_cold_day():
    # (22 - 18) / 4
    assert math.isclose(m11.cooling_degree_days_approximation([22.0], [10.0], [16.0]), 1.0)


def test_mostly_warm_day():
    # (26 - 18)/2 - (18 - 14)/4
    assert math.isclose(m11.cooling_degree_days_approximation([26.0], [14.0], [20.0]), 3.0)


def test_warm_day():
    # 25 - 18
    assert math.isclose(m11.cooling_degree_days_approximation([30.0], [20.0], [25.0]), 7.0)


def test_maximum_equal_to_base():
    # Tmax <= Tbase is a cold day
    assert math.isclose(m11.cooling_degree_days_approximation([18.0], [10.0], [14.0]), 0.0, abs_tol=1e-12)


def test_mean_equal_to_base():
    # belongs to the mostly cold day: (24 - 18) / 4
    assert math.isclose(m11.cooling_degree_days_approximation([24.0], [12.0], [18.0]), 1.5)


def test_minimum_equal_to_base():
    # warm day: 21 - 18
    assert math.isclose(m11.cooling_degree_days_approximation([24.0], [18.0], [21.0]), 3.0)


def test_other_base_temperature():
    # base 22: warm 25 - 22 = 3, mostly warm (28 - 22)/2 - (22 - 20)/4 = 2.5
    got = m11.cooling_degree_days_approximation([28.0, 28.0], [22.0, 20.0], [25.0, 24.0], thresh=22.0)
    assert math.isclose(got, 5.5)


def test_sum_over_days():
    # cold 0 + mostly warm 3 + warm 7
    got = m11.cooling_degree_days_approximation([15.0, 26.0, 30.0], [5.0, 14.0, 20.0], [10.0, 20.0, 25.0])
    assert math.isclose(got, 10.0)
