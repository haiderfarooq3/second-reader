"""Tests for m05 (saturation vapour pressure over water, hPa).

Reference values: standard steam table values on the ITS-90 scale.
"""
import math

import m05


def test_triple_point():
    assert math.isclose(m05.exponential(0.01), 6.11657, rel_tol=2e-4)


def test_20_degrees():
    assert math.isclose(m05.exponential(20.0), 23.393, rel_tol=5e-4)


def test_25_degrees():
    assert math.isclose(m05.exponential(25.0), 31.699, rel_tol=5e-4)


def test_boiling_point():
    assert math.isclose(m05.exponential(100.0), 1014.2, rel_tol=5e-4)


def test_increases_with_temperature():
    v = [m05.exponential(t) for t in range(-20, 61, 5)]
    assert all(a < b for a, b in zip(v, v[1:]))


def test_slope_follows_clausius_clapeyron():
    # d ln(es)/dT = L / (Rv T^2), L = 2.442e6 J/kg at 25 degC, Rv = 461.5
    slope = (math.log(m05.exponential(25.5)) - math.log(m05.exponential(24.5)))
    assert math.isclose(slope, 2.442e6 / (461.5 * 298.15**2), rel_tol=5e-3)
