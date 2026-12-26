"""Unit tests for m02. Numbers are worked out from the source (m02.md), see expected/m02.json."""
import math

import m02


def test_cold_moderate_wind():
    # m02.md, Equation W, Tair = -10.0 degC, V = 3.6 * 5.0 km/h
    assert math.isclose(m02.calculate_wind_chill(263.15, 5.0), -17.44659325560164, rel_tol=0, abs_tol=1e-06)


def test_cold_strong_wind():
    # m02.md, Equation W, Tair = -20.0 degC, V = 3.6 * 10.0 km/h
    assert math.isclose(m02.calculate_wind_chill(253.15, 10.0), -33.55251929349617, rel_tol=0, abs_tol=1e-06)


def test_freezing_point():
    # m02.md, Equation W, Tair = 0.0 degC, V = 3.6 * 8.0 km/h
    assert math.isclose(m02.calculate_wind_chill(273.15, 8.0), -6.345396868976527, rel_tol=0, abs_tol=1e-06)


def test_very_cold_storm():
    # m02.md, Equation W, Tair = -35.0 degC, V = 3.6 * 20.0 km/h
    assert math.isclose(m02.calculate_wind_chill(238.15, 20.0), -58.68105929144178, rel_tol=0, abs_tol=1e-06)


def test_light_wind():
    # m02.md, Equation W, Tair = -5.0 degC, V = 3.6 * 1.5 km/h
    assert math.isclose(m02.calculate_wind_chill(268.15, 1.5), -7.475719202416093, rel_tol=0, abs_tol=1e-06)


def test_mild_frost():
    # m02.md, Equation W, Tair = -2.5 degC, V = 3.6 * 3.0 km/h
    assert math.isclose(m02.calculate_wind_chill(270.65, 3.0), -6.522568067964549, rel_tol=0, abs_tol=1e-06)
