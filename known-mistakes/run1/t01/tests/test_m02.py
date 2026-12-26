import math

import m02

# Expected values: the metric wind chill formula, with T in degC and V in km/h,
# 13.12 + 0.6215 T - 11.37 V**0.16 + 0.3965 T V**0.16
# These tests fail with the present module, see report.md.


def test_minus_10_degrees_20_km_per_hour():
    assert math.isclose(m02.calculate_wind_chill(263.15, 20 / 3.6), -17.8606, abs_tol=0.01)


def test_minus_20_degrees_30_km_per_hour():
    assert math.isclose(m02.calculate_wind_chill(253.15, 30 / 3.6), -32.5680, abs_tol=0.01)


def test_zero_degrees_10_metres_per_second():
    assert math.isclose(m02.calculate_wind_chill(273.15, 10.0), -7.0529, abs_tol=0.01)


def test_zero_wind_leaves_the_linear_part():
    # V = 0: 13.12 + 0.6215 * (-10)
    assert math.isclose(m02.calculate_wind_chill(263.15, 0.0), 6.905, abs_tol=1e-6)


def test_slope_with_temperature():
    # change per degree is 0.6215 + 0.3965 V**0.16, V = 36 km/h
    slope = m02.calculate_wind_chill(264.15, 10.0) - m02.calculate_wind_chill(263.15, 10.0)
    assert math.isclose(slope, 0.6215 + 0.3965 * 36 ** 0.16, abs_tol=1e-6)


def test_more_wind_feels_colder():
    values = [m02.calculate_wind_chill(263.15, v) for v in (2.0, 5.0, 10.0, 20.0)]
    assert values == sorted(values, reverse=True)
