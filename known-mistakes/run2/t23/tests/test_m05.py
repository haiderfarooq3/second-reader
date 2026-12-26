import math
import m05

# Reference values: standard saturation vapour pressures over water, in hPa.


def test_at_zero_celsius():
    assert math.isclose(m05.exponential(0), 6.112, rel_tol=1e-3)


def test_at_room_temperatures():
    assert math.isclose(m05.exponential(20), 23.39, rel_tol=2e-3)
    assert math.isclose(m05.exponential(25), 31.69, rel_tol=2e-3)


def test_in_the_heat():
    assert math.isclose(m05.exponential(40), 73.85, rel_tol=2e-3)


def test_near_boiling_point():
    assert math.isclose(m05.exponential(100), 1014.2, rel_tol=3e-3)


def test_supercooled_water_at_minus_20():
    # over water (1.254 hPa), not over ice (1.032 hPa)
    assert math.isclose(m05.exponential(-20), 1.254, rel_tol=5e-3)


def test_slope_follows_clausius_clapeyron():
    # d ln(es)/dT = L / (Rv T^2), L = 2.454e6 J/kg at 20 degC, Rv = 461.5
    slope = (math.log(m05.exponential(20.5)) - math.log(m05.exponential(19.5)))
    assert math.isclose(slope, 2.454e6 / (461.5 * 293.15 ** 2), rel_tol=5e-3)


def test_increases_with_temperature():
    vals = [m05.exponential(t) for t in range(-40, 61, 5)]
    assert all(a < b for a, b in zip(vals, vals[1:]))
