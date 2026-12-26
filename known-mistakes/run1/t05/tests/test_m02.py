"""Tests for m02: Canadian wind chill index.

Expected values come from the published formula, with V in km/h (m/s * 3.6).
"""
import math

import m02


def test_minus_10_degrees_wind_18_kmh():
    assert math.isclose(m02.calculate_wind_chill(263.15, 5.0), -17.44659325560164, abs_tol=1e-6)


def test_minus_20_degrees_wind_36_kmh():
    assert math.isclose(m02.calculate_wind_chill(253.15, 10.0), -33.55251929349617, abs_tol=1e-6)


def test_minus_30_degrees_wind_54_kmh():
    assert math.isclose(m02.calculate_wind_chill(243.15, 15.0), -49.56892946339454, abs_tol=1e-6)


def test_freezing_point_wind_20_kmh():
    # at 0 degC the formula is 13.12 - 11.37 * 20^0.16
    assert math.isclose(m02.calculate_wind_chill(273.15, 20 / 3.6), -5.242223279780932, abs_tol=1e-6)


def test_light_wind():
    assert math.isclose(m02.calculate_wind_chill(268.15, 2.0), -8.29950027001125, abs_tol=1e-6)


def test_temperature_slope_depends_on_wind():
    # dW/dTair = 0.6215 + 0.3965 * V^0.16
    slope = (m02.calculate_wind_chill(263.15, 5.0) - m02.calculate_wind_chill(253.15, 5.0)) / 10
    assert math.isclose(slope, 0.6215 + 0.3965 * 18 ** 0.16, rel_tol=1e-9)
