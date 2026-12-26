import math
import m02


# Expected whole degrees: the published Environment Canada wind chill table.
def test_minus_20_at_20_kmh():
    assert round(m02.calculate_wind_chill(253.15, 20 / 3.6)) == -30


def test_minus_10_at_30_kmh():
    assert round(m02.calculate_wind_chill(263.15, 30 / 3.6)) == -20


def test_zero_at_10_kmh():
    got = m02.calculate_wind_chill(273.15, 10 / 3.6)
    assert math.isclose(got, 13.12 - 11.37 * 10 ** 0.16, abs_tol=1e-9)
    assert round(got) == -3


def test_minus_40_at_60_kmh():
    assert round(m02.calculate_wind_chill(233.15, 60 / 3.6)) == -64


def test_one_kmh_gives_sum_of_coefficients():
    # v**0.16 = 1: 13.12 - 11.37 + (0.6215 + 0.3965) * tc
    got = m02.calculate_wind_chill(263.15, 1 / 3.6)
    assert math.isclose(got, 1.75 - 10.18, abs_tol=1e-9)


def test_stronger_wind_feels_colder():
    values = [m02.calculate_wind_chill(263.15, v) for v in (2, 5, 10, 20)]
    assert values == sorted(values, reverse=True)
