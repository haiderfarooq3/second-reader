"""Tests for m03: humidex.

Expected values: T + 0.5555 (e - 10), e = 6.11 exp(5417.7530 (1/273.16 - 1/Td)).
The module has 273.15 instead of 273.16, which moves the result by less than
0.02 degC here, hence the tolerance.
"""
import math

import m03


def humidex_c(t, td):
    return m03.calculate_humidex(t + 273.15, td + 273.15)


def test_air_30_dew_point_15():
    assert math.isclose(humidex_c(30, 15), 33.969, abs_tol=0.02)


def test_air_35_dew_point_25():
    assert math.isclose(humidex_c(35, 25), 47.338, abs_tol=0.02)


def test_air_25_dew_point_10():
    assert math.isclose(humidex_c(25, 10), 26.278, abs_tol=0.02)


def test_dry_air_is_below_air_temperature():
    # Td = 0 degC: e is about 6.11 hPa, so 20 + 0.5555 * (6.11 - 10)
    assert math.isclose(humidex_c(20, 0), 17.837, abs_tol=0.02)


def test_very_humid_air():
    assert math.isclose(humidex_c(40, 28), 55.889, abs_tol=0.02)


def test_one_degree_warmer_air_adds_one():
    assert math.isclose(humidex_c(31, 15) - humidex_c(30, 15), 1.0, abs_tol=1e-9)
