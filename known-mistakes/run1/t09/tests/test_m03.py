"""Tests for m03 (humidex). Inputs are K, output is degC.

Reference: e = 6.11 * exp(5417.7530 * (1/273.16 - 1/td)),
humidex = T + 0.5555 * (e - 10), with T in degC.
The tests marked FAILS fail on the present code, which has 1/t2m
where the vapour pressure formula has the constant 1/273.16.
"""
import math

import m03


def test_published_value_30C_dewpoint_15C():
    # Meteorological Service of Canada: humidex 34. FAILS.
    got = m03.calculate_humidex(303.15, 288.15)
    assert round(got) == 34, got


def test_full_formula_at_30C_dewpoint_25C():
    # FAILS.
    e = 6.11 * math.exp(5417.7530 * (1 / 273.16 - 1 / 298.15))
    got = m03.calculate_humidex(303.15, 298.15)
    assert math.isclose(got, 30 + 0.5555 * (e - 10), abs_tol=1e-6), got


def test_air_temperature_adds_one_to_one_at_fixed_dew_point():
    # vapour pressure depends on the dew point only. FAILS.
    d = m03.calculate_humidex(308.15, 293.15) - m03.calculate_humidex(303.15, 293.15)
    assert math.isclose(d, 5.0, abs_tol=1e-9), d


def test_air_at_the_triple_point():
    # With T = Td = 273.16 K, e is 6.11 hPa: 0.01 + 0.5555 * (6.11 - 10)
    got = m03.calculate_humidex(273.16, 273.16)
    assert math.isclose(got, -2.150895, abs_tol=1e-9)


def test_dew_point_effect_at_273_16_K():
    # t2m = 273.16 K, dew point 263.16 K
    e = 6.11 * math.exp(5417.7530 * (1 / 273.16 - 1 / 263.16))
    got = m03.calculate_humidex(273.16, 263.16)
    assert math.isclose(got, 0.01 + 0.5555 * (e - 10), abs_tol=1e-9)


def test_more_moisture_gives_higher_humidex():
    v = [m03.calculate_humidex(303.15, td) for td in (283.15, 288.15, 293.15, 298.15)]
    assert v[0] < v[1] < v[2] < v[3]
