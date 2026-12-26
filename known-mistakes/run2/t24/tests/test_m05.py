"""Tests for m05: saturation vapour pressure over water [hPa].

Reference values are from steam tables (IAPWS), rounded.
The three tests of absolute values fail while the T^2 coefficient in the module is
1.6216698e-5; the published one (Hardy 1998, ITS-90) is 1.6261698e-5.
"""
import math

import m05


def test_triple_point():
    result = m05.exponential(0.01)
    assert math.isclose(result, 6.1166, rel_tol=5e-4), result


def test_20_degrees():
    result = m05.exponential(20.0)
    assert math.isclose(result, 23.39, rel_tol=5e-4), result


def test_100_degrees():
    result = m05.exponential(100.0)
    assert math.isclose(result, 1014.2, rel_tol=5e-4), result


def test_ratio_30_to_20_degrees():
    assert math.isclose(m05.exponential(30.0) / m05.exponential(20.0), 42.47 / 23.39, rel_tol=1e-3)


def test_relative_slope_at_25_degrees():
    # Clausius-Clapeyron: L / (Rv T^2) = 2.442e6 / (461.5 * 298.15^2) = 0.0595 per K
    slope = (math.log(m05.exponential(25.5)) - math.log(m05.exponential(24.5)))
    assert math.isclose(slope, 0.0595, rel_tol=0.01)


def test_rises_with_temperature():
    values = [m05.exponential(t) for t in range(-20, 51, 5)]
    assert all(a < b for a, b in zip(values, values[1:]))
