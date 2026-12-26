"""Tests for m02 (wind chill). Inputs are K and m/s, output is degC."""
import math

import m02


def test_published_chart_minus10_20kmh():
    # Environment Canada chart, rounded to whole degrees
    assert round(m02.calculate_wind_chill(263.15, 20 / 3.6)) == -18


def test_published_chart_minus20_50kmh():
    assert round(m02.calculate_wind_chill(253.15, 50 / 3.6)) == -35


def test_zero_celsius_leaves_only_the_wind_terms():
    # tc = 0: 13.12 - 11.37 * 36^0.16 at 10 m/s = 36 km/h
    expected = 13.12 - 11.37 * math.exp(0.16 * math.log(36.0))
    assert math.isclose(m02.calculate_wind_chill(273.15, 10.0), expected, abs_tol=1e-9)


def test_one_kmh_makes_the_power_equal_one():
    # 13.12 + 0.6215*(-10) - 11.37 + 0.3965*(-10) = -8.43
    assert math.isclose(m02.calculate_wind_chill(263.15, 1 / 3.6), -8.43, abs_tol=1e-9)


def test_stronger_wind_feels_colder():
    v = [m02.calculate_wind_chill(263.15, s) for s in (2.0, 5.0, 10.0, 20.0)]
    assert v[0] > v[1] > v[2] > v[3]


def test_linear_in_temperature():
    a, b, c = (m02.calculate_wind_chill(t, 8.0) for t in (253.15, 258.15, 263.15))
    assert math.isclose(b - a, c - b, rel_tol=1e-9)
