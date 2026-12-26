"""Tests for m05. Reference: saturation pressures over liquid water, hPa."""
import math

import m05


def test_triple_point():
    assert math.isclose(m05.exponential(0.01), 6.1166, rel_tol=2e-4)


def test_20C():
    assert math.isclose(m05.exponential(20.0), 23.39, rel_tol=1e-3)


def test_25C():
    assert math.isclose(m05.exponential(25.0), 31.70, rel_tol=1e-3)


def test_50C():
    assert math.isclose(m05.exponential(50.0), 123.5, rel_tol=1e-3)


def test_boiling_point_is_one_atmosphere():
    assert math.isclose(m05.exponential(99.974), 1013.25, rel_tol=1e-3)


def test_slope_follows_clausius_clapeyron():
    # d ln(e)/dT = L / (Rv T^2) with L = 2.453e6 J/kg at 20 C, Rv = 461.5 J/(kg K)
    slope = math.log(m05.exponential(20.5) / m05.exponential(19.5))
    assert math.isclose(slope, 2.453e6 / (461.5 * 293.15 ** 2), rel_tol=5e-3)


def test_supercooled_water_minus_20C():
    # over liquid water 1.254 hPa (over ice it would be 1.03)
    assert math.isclose(m05.exponential(-20.0), 1.254, rel_tol=5e-3)
