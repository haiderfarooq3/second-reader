"""Tests for m03: humidex."""
import math

import m03


def test_published_table_30_15():
    assert round(m03.calculate_humidex(303.15, 288.15)) == 34


def test_published_table_30_25():
    assert round(m03.calculate_humidex(303.15, 298.15)) == 42


def test_dew_point_at_freezing():
    # vapour pressure is 6.11 hPa: 20 + 0.5555*(6.11 - 10)
    assert math.isclose(m03.calculate_humidex(293.15, 273.15), 17.839105, abs_tol=1e-6)


def test_equals_air_temperature_at_10_hpa():
    # dew point at which 6.11*exp(5417.753*(1/273.15 - 1/td)) is 10 hPa
    td = 1 / (1 / 273.15 - math.log(10 / 6.11) / 5417.7530)
    assert math.isclose(m03.calculate_humidex(298.15, td), 25.0, abs_tol=1e-9)


def test_air_temperature_adds_directly():
    diff = m03.calculate_humidex(308.15, 290.15) - m03.calculate_humidex(300.15, 290.15)
    assert math.isclose(diff, 8.0, abs_tol=1e-9)


def test_rises_with_dew_point():
    values = [m03.calculate_humidex(303.15, td) for td in (283.15, 288.15, 293.15, 298.15)]
    assert values == sorted(values)
    assert values[0] < values[-1]
