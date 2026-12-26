import math
import m02


def _kelvin(c):
    return c + 273.15


def test_minus_20_degrees_30_kmh():
    # published wind chill table: -33
    assert round(m02.calculate_wind_chill(_kelvin(-20), 30 / 3.6)) == -33


def test_other_published_table_values():
    for t, kmh, want in ((0, 20, -5), (-10, 20, -18), (-30, 50, -49), (-40, 10, -51)):
        assert round(m02.calculate_wind_chill(_kelvin(t), kmh / 3.6)) == want


def test_wind_of_one_kmh():
    # V**0.16 = 1, so the formula is (13.12 - 11.37) + (0.6215 + 0.3965) * T
    got = m02.calculate_wind_chill(_kelvin(-10), 1 / 3.6)
    assert math.isclose(got, 1.75 - 10.18, abs_tol=1e-9)


def test_zero_celsius_leaves_only_wind_terms():
    got = m02.calculate_wind_chill(273.15, 10.0)
    assert math.isclose(got, 13.12 - 11.37 * 36 ** 0.16, abs_tol=1e-9)


def test_more_wind_feels_colder():
    vals = [m02.calculate_wind_chill(_kelvin(-5), v) for v in (2, 5, 10, 20)]
    assert vals == sorted(vals, reverse=True)
    assert vals[0] < -5


def test_linear_in_temperature():
    a, b, c = (m02.calculate_wind_chill(_kelvin(t), 8.0) for t in (-20, -10, 0))
    assert math.isclose(b - a, c - b, rel_tol=1e-9)
    assert math.isclose((c - a) / 20, 0.6215 + 0.3965 * 28.8 ** 0.16, rel_tol=1e-9)
