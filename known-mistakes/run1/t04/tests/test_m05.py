"""Tests for m05: saturation vapour pressure over water [hPa].

Expected values: the Hardy (1998, ITS-90) equation, whose coefficients the
module uses, with the term 2.7150305 ln(T), evaluated separately.
"""
import math

import m05


def test_triple_point():
    # the accepted value at 0.01 degC is 611.657 Pa
    got = m05.exponential(0.01)
    assert math.isclose(got, 6.11657, rel_tol=1e-4), got


def test_20_degrees():
    got = m05.exponential(20.0)
    assert math.isclose(got, 23.3926, rel_tol=1e-4), got


def test_25_degrees():
    got = m05.exponential(25.0)
    assert math.isclose(got, 31.6992, rel_tol=1e-4), got


def test_40_degrees():
    got = m05.exponential(40.0)
    assert math.isclose(got, 73.8530, rel_tol=1e-4), got


def test_100_degrees():
    got = m05.exponential(100.0)
    assert math.isclose(got, 1014.178, rel_tol=1e-4), got


def test_ratio_30_to_20_degrees():
    # shape of the curve, not sensitive to a constant factor
    got = m05.exponential(30.0) / m05.exponential(20.0)
    assert math.isclose(got, 1.81555, rel_tol=1e-3), got
