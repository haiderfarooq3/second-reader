"""Tests for m11: cooling degree days, Spinoni et al. approximation.

For tas <= thresh <= tasmax the published case is (tasmax - thresh) / 4.
"""
import math

import m11


def cdd(tx, tn, tg, **kw):
    return m11.cooling_degree_days_approximation([tx], [tn], [tg], **kw)


def test_day_below_threshold():
    assert cdd(15.0, 5.0, 10.0) == 0


def test_day_above_threshold():
    assert math.isclose(cdd(30.0, 20.0, 25.0), 7.0)


def test_mean_above_threshold_minimum_below():
    # (26 - 18)/2 - (18 - 14)/4
    assert math.isclose(cdd(26.0, 14.0, 20.0), 3.0)


def test_mean_below_threshold_maximum_above():
    # (22 - 18)/4
    got = cdd(22.0, 10.0, 16.0)
    assert math.isclose(got, 1.0), got


def test_no_jump_when_maximum_reaches_threshold():
    # a maximum of just 18 needs no cooling
    got = cdd(18.0, 8.0, 13.0)
    assert math.isclose(got, 0.0, abs_tol=1e-9), got


def test_sum_over_days():
    # 0 + 7 + 3
    got = m11.cooling_degree_days_approximation(
        [15.0, 30.0, 26.0], [5.0, 20.0, 14.0], [10.0, 25.0, 20.0])
    assert math.isclose(got, 10.0)


def test_other_threshold():
    assert math.isclose(cdd(30.0, 24.0, 27.0, thresh=22.0), 5.0)
