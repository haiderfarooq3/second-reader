"""Tests for m03: humidex of the Canadian weather service."""
import math

import m03


def test_warm_day():
    assert math.isclose(m03.calculate_humidex(303.15, 288.15), 33.97592201222402, abs_tol=1e-8)


def test_humid_day():
    assert math.isclose(m03.calculate_humidex(303.15, 298.15), 42.35140717228796, abs_tol=1e-8)


def test_hot_day():
    assert math.isclose(m03.calculate_humidex(308.15, 293.15), 42.57931098581258, abs_tol=1e-8)


def test_dew_point_at_freezing():
    # e = 6.11 hPa exactly, so humidex = 25 + 0.5555 * (6.11 - 10)
    assert math.isclose(m03.calculate_humidex(298.15, 273.15), 22.839105, abs_tol=1e-8)


def test_no_correction_at_ten_hpa():
    # dew point where e = 10 hPa, the correction h is zero
    td = 1 / (1 / 273.15 - math.log(10 / 6.11) / 5417.7530)
    assert math.isclose(m03.calculate_humidex(298.15, td), 25.0, abs_tol=1e-8)


def test_air_temperature_adds_one_to_one():
    diff = m03.calculate_humidex(308.15, 293.15) - m03.calculate_humidex(298.15, 293.15)
    assert math.isclose(diff, 10.0, abs_tol=1e-8)
