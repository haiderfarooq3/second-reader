"""Unit tests for m11. Numbers are worked out from the source (m11.md), see expected/m11.json."""
import math

import m11


def test_cold_day():
    # m11.md, Table, cold day: 0
    assert math.isclose(m11.cooling_degree_days_approximation([15.0], [5.0], [10.0]), 0.0, rel_tol=0, abs_tol=1e-12)


def test_mostly_cold_day():
    # m11.md, Table, mostly cold day: (Tmax - Tbase)/4
    assert math.isclose(m11.cooling_degree_days_approximation([22.0], [8.0], [14.0]), 1.0, rel_tol=0, abs_tol=1e-09)


def test_mostly_warm_day():
    # m11.md, Table, mostly warm day: (Tmax - Tbase)/2 - (Tbase - Tmin)/4
    assert math.isclose(m11.cooling_degree_days_approximation([27.0], [14.0], [21.5]), 3.5, rel_tol=0, abs_tol=3.5e-09)


def test_warm_day():
    # m11.md, Table, warm day: Tmean - Tbase
    assert math.isclose(m11.cooling_degree_days_approximation([31.0], [20.0], [24.5]), 6.5, rel_tol=0, abs_tol=6.5e-09)


def test_mean_equal_to_base():
    # m11.md, Table, mostly cold day: (Tmax - Tbase)/4
    assert math.isclose(m11.cooling_degree_days_approximation([25.0], [12.0], [18.0]), 1.75, rel_tol=0, abs_tol=1.8e-09)


def test_minimum_equal_to_base():
    # m11.md, Table, warm day: Tmean - Tbase
    assert math.isclose(m11.cooling_degree_days_approximation([28.0], [18.0], [22.0]), 4.0, rel_tol=0, abs_tol=4e-09)


def test_maximum_equal_to_base():
    # m11.md, Table, cold day: 0
    assert math.isclose(m11.cooling_degree_days_approximation([18.0], [9.0], [13.0]), 0.0, rel_tol=0, abs_tol=1e-12)


def test_sum_of_days():
    # m11.md, Table, sum over days: cold day: 0; mostly cold day: (Tmax - Tbase)/4; mostly warm day: (Tmax - Tbase)/2 - (Tbase - Tmin)/4; warm day: Tmean - Tbase
    assert math.isclose(m11.cooling_degree_days_approximation([15.0, 22.0, 27.0, 31.0], [5.0, 8.0, 14.0, 20.0], [10.0, 14.0, 21.5, 24.5]), 11.0, rel_tol=0, abs_tol=1.1e-08)


def test_base_22():
    # m11.md, Table, sum over days: cold day: 0; mostly cold day: (Tmax - Tbase)/4; mostly warm day: (Tmax - Tbase)/2 - (Tbase - Tmin)/4; warm day: Tmean - Tbase
    assert math.isclose(m11.cooling_degree_days_approximation([21.0, 24.0, 29.0, 35.0], [12.0, 15.0, 19.0, 23.0], [17.0, 19.5, 24.5, 29.0], thresh=22.0), 10.25, rel_tol=0, abs_tol=1e-08)
