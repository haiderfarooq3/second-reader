"""Tests for m03. Humidex = T + 0.5555 (e - 10), where the vapour pressure is
e = 6.11 exp(5417.7530 (1/273.16 - 1/Td)) and depends on the dew point only."""
import math

import m03


def test_published_value_30C_dewpoint_15C():
    # standard worked example of the Canadian humidex: 34
    assert round(m03.calculate_humidex(303.15, 288.15)) == 34


def test_hot_humid_value():
    e = 6.11 * math.exp(5417.7530 * (1 / 273.16 - 1 / 298.15))
    want = 30.0 + 0.5555 * (e - 10.0)     # about 42
    assert math.isclose(m03.calculate_humidex(303.15, 298.15), want, abs_tol=1e-6)


def test_dewpoint_at_triple_point():
    # e = 6.11 hPa, so humidex = 25 - 0.5555 * 3.89
    got = m03.calculate_humidex(298.15, 273.16)
    assert math.isclose(got, 25.0 - 0.5555 * 3.89, abs_tol=1e-6)


def test_air_and_dewpoint_at_triple_point():
    got = m03.calculate_humidex(273.16, 273.16)
    assert math.isclose(got, 0.01 - 0.5555 * 3.89, abs_tol=1e-6)


def test_higher_dewpoint_feels_hotter():
    a, b, c = (m03.calculate_humidex(303.15, td) for td in (283.15, 290.15, 297.15))
    assert a < b < c


def test_one_degree_warmer_air_adds_one_degree():
    # same dew point, same vapour pressure: only the T term changes
    a = m03.calculate_humidex(300.15, 293.15)
    b = m03.calculate_humidex(301.15, 293.15)
    assert math.isclose(b - a, 1.0, abs_tol=1e-6)
