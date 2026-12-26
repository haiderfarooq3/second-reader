"""Tests for m02: wind chill.

Expected values: the standard (2001 North American) index, T in degC, V in km/h,
    13.12 + 0.6215 T - 11.37 V^0.16 + 0.3965 T V^0.16
evaluated separately from the module.
"""
import math

import m02


def test_minus_10_degrees_36_kmh():
    got = m02.calculate_wind_chill(263.15, 10.0)
    assert math.isclose(got, -20.3027, abs_tol=0.01), got


def test_freezing_point_18_kmh():
    # at 0 degC only 13.12 - 11.37 * 18^0.16 is left
    got = m02.calculate_wind_chill(273.15, 5.0)
    assert math.isclose(got, -4.9353, abs_tol=0.01), got


def test_minus_20_degrees_54_kmh():
    got = m02.calculate_wind_chill(253.15, 15.0)
    assert math.isclose(got, -35.8476, abs_tol=0.01), got


def test_minus_30_degrees_36_kmh():
    got = m02.calculate_wind_chill(243.15, 10.0)
    assert math.isclose(got, -46.8023, abs_tol=0.01), got


def test_plus_5_degrees_28_8_kmh():
    got = m02.calculate_wind_chill(278.15, 8.0)
    assert math.isclose(got, 0.1561, abs_tol=0.01), got


def test_more_wind_feels_colder():
    calm = m02.calculate_wind_chill(263.15, 3.0)
    windy = m02.calculate_wind_chill(263.15, 15.0)
    assert windy < calm
