"""Tests for m11. One test for each row of the table in m11.md, then sums and limits."""
import math

import m11


def test_cold_day():
    assert m11.cooling_degree_days_approximation([15.0], [5.0], [10.0]) == 0


def test_mostly_cold_day():
    # (24 - 18) / 4
    assert math.isclose(m11.cooling_degree_days_approximation([24.0], [14.0], [17.0]), 1.5)


def test_mostly_warm_day():
    # (26 - 18)/2 - (18 - 12)/4
    assert math.isclose(m11.cooling_degree_days_approximation([26.0], [12.0], [20.0]), 2.5)


def test_warm_day():
    # 26 - 18
    assert math.isclose(m11.cooling_degree_days_approximation([30.0], [22.0], [26.0]), 8.0)


def test_sum_over_days():
    total = m11.cooling_degree_days_approximation(
        [15.0, 24.0, 26.0, 30.0], [5.0, 14.0, 12.0, 22.0], [10.0, 17.0, 20.0, 26.0])
    assert math.isclose(total, 12.0)


def test_other_base_temperature():
    # base 22: (24-22)/4 = 0.5; (30-22)/2 - (22-20)/4 = 3.5; 27-22 = 5
    total = m11.cooling_degree_days_approximation(
        [24.0, 30.0, 31.0], [14.0, 20.0, 23.0], [17.0, 25.0, 27.0], thresh=22.0)
    assert math.isclose(total, 9.0)


def test_days_exactly_on_a_limit():
    # Tmax = base: 0; Tmean = base: (24-18)/4 = 1.5; Tmin = base: Tmean - base = 3
    assert m11.cooling_degree_days_approximation([18.0], [10.0], [14.0]) == 0
    assert math.isclose(m11.cooling_degree_days_approximation([24.0], [12.0], [18.0]), 1.5)
    assert math.isclose(m11.cooling_degree_days_approximation([24.0], [18.0], [21.0]), 3.0)
