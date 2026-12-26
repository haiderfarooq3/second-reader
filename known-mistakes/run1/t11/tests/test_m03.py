"""Tests for m03. Expected values come from the formula in m03.md.

Tolerance 0.02 degC: the choice between 273.15 and 273.16 K changes less.
"""
import math

import m03


def test_30_degc_dew_point_15():
    assert math.isclose(m03.calculate_humidex(303.15, 288.15), 33.97592201222402, abs_tol=0.02)


def test_35_degc_dew_point_25():
    assert math.isclose(m03.calculate_humidex(308.15, 298.15), 47.35140717228796, abs_tol=0.02)


def test_25_degc_dew_point_20():
    assert math.isclose(m03.calculate_humidex(298.15, 293.15), 32.57931098581258, abs_tol=0.02)


def test_dew_point_at_freezing():
    # e = 6.11 hPa, so h = 0.5555 * (6.11 - 10) = -2.160895
    assert math.isclose(m03.calculate_humidex(303.15, 273.15), 27.839105, abs_tol=0.02)


def test_humidity_term_does_not_depend_on_air_temperature():
    # same dew point: 10 K warmer air gives a humidex 10 degC higher
    a = m03.calculate_humidex(298.15, 288.15)
    b = m03.calculate_humidex(308.15, 288.15)
    assert math.isclose(b - a, 10.0, abs_tol=1e-9)


def test_moister_air_feels_warmer():
    values = [m03.calculate_humidex(303.15, td) for td in (283.15, 288.15, 293.15, 298.15)]
    assert values == sorted(values)
    assert len(set(values)) == 4
