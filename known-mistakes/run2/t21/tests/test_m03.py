import math
import m03


# Definition (Meteorological Service of Canada):
#   humidex = T + 0.5555 * (e - 10),  e = 6.11 * exp(5417.7530 * (1/273.16 - 1/Td))
# Tolerance 0.05 degC, so 273.15 or 273.16 in e makes no difference here.
def test_30_degrees_dew_point_15():
    # published table value: 34
    got = m03.calculate_humidex(303.15, 288.15)
    assert math.isclose(got, 33.97, abs_tol=0.05), got


def test_30_degrees_dew_point_25():
    # published table value: 42
    got = m03.calculate_humidex(303.15, 298.15)
    assert math.isclose(got, 42.34, abs_tol=0.05), got


def test_equals_air_temperature_when_vapour_pressure_is_10_hpa():
    # the humidity term vanishes at e = 10 hPa
    td = 1 / (1 / 273.16 - math.log(10 / 6.11) / 5417.7530)
    got = m03.calculate_humidex(298.15, td)
    assert math.isclose(got, 25.0, abs_tol=0.05), got


def test_one_degree_warmer_air_adds_one_degree():
    a = m03.calculate_humidex(300.15, 290.15)
    b = m03.calculate_humidex(301.15, 290.15)
    assert math.isclose(b - a, 1.0, abs_tol=1e-9)


def test_effect_of_dew_point_at_fixed_temperature():
    # difference = 0.5555 * (e(20 degC) - e(10 degC)), any constant offset cancels
    def e(td):
        return 6.11 * math.exp(5417.7530 * (1 / 273.16 - 1 / td))
    got = m03.calculate_humidex(303.15, 293.15) - m03.calculate_humidex(303.15, 283.15)
    assert math.isclose(got, 0.5555 * (e(293.15) - e(283.15)), abs_tol=0.02)
