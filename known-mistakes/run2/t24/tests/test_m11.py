"""Tests for m11: cooling degree days (Spinoni approximation)."""
import math

import m11

cdd = m11.cooling_degree_days_approximation


def test_cold_day():
    assert cdd([15.0], [5.0], [10.0]) == 0


def test_day_fully_above_threshold():
    assert math.isclose(cdd([30.0], [20.0], [24.5]), 6.5)


def test_mean_below_threshold():
    # (22 - 18)/4
    assert math.isclose(cdd([22.0], [10.0], [16.0]), 1.0)


def test_mean_above_threshold():
    # (28 - 18)/2 - (18 - 14)/2
    assert math.isclose(cdd([28.0], [14.0], [21.0]), 3.0)


def test_days_are_summed():
    total = cdd([15.0, 30.0, 22.0, 28.0], [5.0, 20.0, 10.0, 14.0], [10.0, 24.5, 16.0, 21.0])
    assert math.isclose(total, 0 + 6.5 + 1.0 + 3.0)


def test_other_threshold():
    # (28 - 22)/4 and 25 - 22
    assert math.isclose(cdd([28.0], [14.0], [21.0], thresh=22.0), 1.5)
    assert math.isclose(cdd([28.0], [22.0], [25.0], thresh=22.0), 3.0)


def test_mean_equal_to_threshold():
    # tas == thresh belongs to the (tasmax - thresh)/4 branch
    assert math.isclose(cdd([24.0], [12.0], [18.0]), 1.5)
