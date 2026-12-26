"""Unit tests for m03. Numbers are worked out from the source (m03.md), see expected/m03.json."""
import math

import m03


def test_warm_humid():
    # m03.md, Equations humidex, h, e with Tair = 30.0 degC, Tdew = 20.0 degC
    assert math.isclose(m03.calculate_humidex(303.15, 293.15), 37.57931098581258, rel_tol=0, abs_tol=0.02)


def test_hot_humid():
    # m03.md, Equations humidex, h, e with Tair = 35.0 degC, Tdew = 25.0 degC
    assert math.isclose(m03.calculate_humidex(308.15, 298.15), 47.35140717228796, rel_tol=0, abs_tol=0.02)


def test_hot_dry():
    # m03.md, Equations humidex, h, e with Tair = 38.0 degC, Tdew = 10.0 degC
    assert math.isclose(m03.calculate_humidex(311.15, 283.15), 39.28323243140656, rel_tol=0, abs_tol=0.02)


def test_mild():
    # m03.md, Equations humidex, h, e with Tair = 22.0 degC, Tdew = 15.0 degC
    assert math.isclose(m03.calculate_humidex(295.15, 288.15), 25.975922012224018, rel_tol=0, abs_tol=0.02)


def test_saturated():
    # m03.md, Equations humidex, h, e with Tair = 27.0 degC, Tdew = 27.0 degC
    assert math.isclose(m03.calculate_humidex(300.15, 300.15), 41.65625447645061, rel_tol=0, abs_tol=0.02)


def test_dew_point_zero():
    # m03.md, Equations humidex, h, e with Tair = 20.0 degC, Tdew = 0.0 degC
    assert math.isclose(m03.calculate_humidex(293.15, 273.15), 17.839105, rel_tol=0, abs_tol=0.02)
