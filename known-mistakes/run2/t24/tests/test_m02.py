"""Tests for m02: wind chill, against the 2001 Canada/US index
13.12 + 0.6215 T - 11.37 V^0.16 + 0.3965 T V^0.16  (T in degC, V in km/h)."""
import math

import m02


def test_zero_celsius_10_kmh():
    assert math.isclose(m02.calculate_wind_chill(273.15, 10 / 3.6), -3.3147, abs_tol=1e-3)


def test_zero_celsius_40_kmh():
    assert math.isclose(m02.calculate_wind_chill(273.15, 40 / 3.6), -7.3959, abs_tol=1e-3)


def test_effect_of_wind_at_minus_20():
    # the terms without wind cancel: (-11.37 + 0.3965*(-20)) * (V2^0.16 - V1^0.16)
    diff = m02.calculate_wind_chill(253.15, 50 / 3.6) - m02.calculate_wind_chill(253.15, 20 / 3.6)
    assert math.isclose(diff, -19.3 * (50 ** 0.16 - 20 ** 0.16), rel_tol=1e-9)


def test_minus_10_celsius_30_kmh():
    # Fails while the module uses 0.6125 instead of 0.6215; the published chart says -20.
    result = m02.calculate_wind_chill(263.15, 30 / 3.6)
    assert math.isclose(result, -19.5205, abs_tol=1e-3), result


def test_temperature_slope():
    # Fails while the module uses 0.6125 instead of 0.6215.
    slope = m02.calculate_wind_chill(264.15, 5.0) - m02.calculate_wind_chill(263.15, 5.0)
    assert math.isclose(slope, 0.6215 + 0.3965 * 18 ** 0.16, rel_tol=1e-6), slope


def test_stronger_wind_feels_colder():
    values = [m02.calculate_wind_chill(258.15, v) for v in (2, 5, 10, 20)]
    assert values == sorted(values, reverse=True)
