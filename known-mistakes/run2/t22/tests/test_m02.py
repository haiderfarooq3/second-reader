import math
import m02

# Reference: Environment Canada / NWS 2001 index,
# 13.12 + 0.6215 T - 11.37 V^0.16 + 0.3965 T V^0.16  (T in degC, V in km/h)


def test_zero_celsius():
    # the terms in T vanish: 13.12 - 11.37 * 10**0.16
    got = m02.calculate_wind_chill(273.15, 10 / 3.6)
    assert math.isclose(got, -3.31465, abs_tol=1e-4)


def test_minus_10_at_20_kmh():
    got = m02.calculate_wind_chill(263.15, 20 / 3.6)
    assert math.isclose(got, -17.8606, abs_tol=1e-3)


def test_minus_20_at_30_kmh():
    # the published chart gives -33
    got = m02.calculate_wind_chill(253.15, 30 / 3.6)
    assert math.isclose(got, -32.5680, abs_tol=1e-3)
    assert round(got) == -33


def test_minus_40_at_60_kmh():
    # the published chart gives -64
    got = m02.calculate_wind_chill(233.15, 60 / 3.6)
    assert math.isclose(got, -64.1666, abs_tol=1e-3)


def test_temperature_slope():
    # at V = 1 km/h, one degree changes the index by 0.6215 + 0.3965
    v = 1 / 3.6
    slope = m02.calculate_wind_chill(264.15, v) - m02.calculate_wind_chill(263.15, v)
    assert math.isclose(slope, 1.018, abs_tol=1e-6)


def test_more_wind_feels_colder():
    values = [m02.calculate_wind_chill(258.15, v) for v in (2, 5, 10, 20)]
    assert values == sorted(values, reverse=True)
    assert len(set(values)) == 4
