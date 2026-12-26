"""Tests for m02. Expected values come from the formula in m02.md."""
import math

import m02


def test_minus_20_degc_20_kmh():
    assert math.isclose(m02.calculate_wind_chill(253.15, 20 / 3.6), -30.478945408950928, rel_tol=1e-9)


def test_minus_10_degc_30_kmh():
    assert math.isclose(m02.calculate_wind_chill(263.15, 30 / 3.6), -19.52049803338773, rel_tol=1e-9)


def test_wind_in_metres_per_second():
    # 10 m/s = 36 km/h, -5 degC
    assert math.isclose(m02.calculate_wind_chill(268.15, 10.0), -13.677823257326816, rel_tol=1e-9)


def test_edge_of_range_0_degc_5_kmh():
    assert math.isclose(m02.calculate_wind_chill(273.15, 5 / 3.6), -1.5894239550074207, rel_tol=1e-9)


def test_very_cold_and_windy():
    assert math.isclose(m02.calculate_wind_chill(233.15, 60 / 3.6), -64.16661785276833, rel_tol=1e-9)


def test_more_wind_feels_colder():
    values = [m02.calculate_wind_chill(258.15, v) for v in (2, 5, 10, 20)]
    assert values == sorted(values, reverse=True)
    assert len(set(values)) == 4
