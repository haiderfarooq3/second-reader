import math
import m03

# Definition: humidex = T + 0.5555 * (e - 10), e in hPa from the dew point.


def _td_for_vapour_pressure(e):
    return 1 / (1 / 273.15 - math.log(e / 6.11) / 5417.7530)


def test_published_value_30_degrees_dewpoint_15():
    got = m03.calculate_humidex(303.15, 288.15)
    assert round(got) == 34, got


def test_published_value_35_degrees_dewpoint_25():
    got = m03.calculate_humidex(308.15, 298.15)
    assert round(got) == 47, got


def test_equals_air_temperature_at_10_hpa():
    got = m03.calculate_humidex(298.15, _td_for_vapour_pressure(10.0))
    assert math.isclose(got, 25.0, abs_tol=1e-6), got


def test_dewpoint_at_freezing():
    # e = 6.11 hPa exactly
    got = m03.calculate_humidex(293.15, 273.15)
    assert math.isclose(got, 20 + 0.5555 * (6.11 - 10), abs_tol=1e-9), got


def test_one_kelvin_of_air_temperature_adds_one():
    a = m03.calculate_humidex(300.0, 290.0)
    b = m03.calculate_humidex(301.0, 290.0)
    assert math.isclose(b - a, 1.0, abs_tol=1e-9)


def test_moisture_part_scales_with_vapour_pressure():
    # difference between 20 and 10 hPa is 0.5555 * 10, whatever the offset
    a = m03.calculate_humidex(303.15, _td_for_vapour_pressure(10.0))
    b = m03.calculate_humidex(303.15, _td_for_vapour_pressure(20.0))
    assert math.isclose(b - a, 5.555, abs_tol=1e-6)
