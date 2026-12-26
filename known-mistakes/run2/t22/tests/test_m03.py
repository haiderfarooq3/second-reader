import math
import m03

# abs_tol 0.03 also accepts the usual constant 1/273.16 (the module has 1/273.15)


def test_30_degrees_dew_point_15():
    # published example value: 34
    got = m03.calculate_humidex(303.15, 288.15)
    assert math.isclose(got, 33.97, abs_tol=0.03)


def test_30_degrees_dew_point_25():
    # published example value: 42
    got = m03.calculate_humidex(303.15, 298.15)
    assert math.isclose(got, 42.34, abs_tol=0.03)


def test_25_degrees_dew_point_10():
    got = m03.calculate_humidex(298.15, 283.15)
    assert math.isclose(got, 26.28, abs_tol=0.03)


def test_dew_point_zero_celsius():
    # e = 6.11 hPa, so 20 + 0.5555 * (6.11 - 10)
    got = m03.calculate_humidex(293.15, 273.15)
    assert math.isclose(got, 17.8391, abs_tol=0.005)


def test_air_temperature_adds_one_to_one():
    a = m03.calculate_humidex(300.0, 290.0)
    b = m03.calculate_humidex(305.0, 290.0)
    assert math.isclose(b - a, 5.0, abs_tol=1e-9)


def test_rises_with_dew_point():
    values = [m03.calculate_humidex(303.15, td) for td in (280, 285, 290, 295)]
    assert values == sorted(values)
    assert len(set(values)) == 4
