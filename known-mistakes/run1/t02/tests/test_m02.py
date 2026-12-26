"""Tests for m02. Reference: the published Canadian/US wind chill chart (2001 index)."""
import math

import m02


def test_chart_minus_10_at_20_kmh():
    assert round(m02.calculate_wind_chill(263.15, 20 / 3.6)) == -18


def test_chart_minus_20_at_30_kmh():
    assert round(m02.calculate_wind_chill(253.15, 30 / 3.6)) == -33


def test_chart_minus_40_at_50_kmh():
    assert round(m02.calculate_wind_chill(233.15, 50 / 3.6)) == -63


def test_wind_of_one_kmh_makes_the_power_one():
    # 13.12 - 11.37 + (0.6215 + 0.3965) * (-10) = 1.75 - 10.18
    got = m02.calculate_wind_chill(263.15, 1 / 3.6)
    assert math.isclose(got, -8.43, abs_tol=1e-9)


def test_freezing_point_only_wind_term():
    # tc = 0, v = 32 km/h: 32^0.16 = 2^0.8
    got = m02.calculate_wind_chill(273.15, 32 / 3.6)
    assert math.isclose(got, 13.12 - 11.37 * 2 ** 0.8, abs_tol=1e-9)


def test_more_wind_feels_colder():
    a, b, c = (m02.calculate_wind_chill(258.15, v) for v in (3.0, 6.0, 12.0))
    assert a > b > c
