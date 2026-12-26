import math

import m03

# Expected values use the usual reference temperature 273.16 K. The module has
# 273.15 K, a difference below 0.02 degC here, hence the tolerance.


def test_30_degrees_dew_point_15():
    assert math.isclose(m03.calculate_humidex(303.15, 288.15), 33.969, abs_tol=0.02)


def test_35_degrees_dew_point_25():
    assert math.isclose(m03.calculate_humidex(308.15, 298.15), 47.338, abs_tol=0.02)


def test_20_degrees_dew_point_0():
    # e = 6.11 hPa, so 20 + 0.5555 * (6.11 - 10)
    assert math.isclose(m03.calculate_humidex(293.15, 273.15), 17.839, abs_tol=0.02)


def test_air_temperature_adds_one_to_one():
    a = m03.calculate_humidex(298.15, 288.15)
    b = m03.calculate_humidex(303.15, 288.15)
    assert math.isclose(b - a, 5.0, abs_tol=1e-9)


def test_rises_with_dew_point():
    values = [m03.calculate_humidex(303.15, td) for td in (278.15, 288.15, 298.15)]
    assert values == sorted(values)
    assert values[0] < values[-1]
