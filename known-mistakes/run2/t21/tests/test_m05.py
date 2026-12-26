import math
import m05


# Expected values: saturation pressure of water from steam tables, in hPa.
def test_freezing_point():
    assert math.isclose(m05.exponential(0.0), 6.112, rel_tol=1e-3)


def test_room_temperature():
    assert math.isclose(m05.exponential(20.0), 23.39, rel_tol=1e-3)
    assert math.isclose(m05.exponential(25.0), 31.70, rel_tol=1e-3)


def test_hot_air():
    assert math.isclose(m05.exponential(30.0), 42.47, rel_tol=1e-3)
    assert math.isclose(m05.exponential(40.0), 73.85, rel_tol=1e-3)


def test_boiling_point():
    assert math.isclose(m05.exponential(100.0), 1014.2, rel_tol=1e-3)


def test_supercooled_water():
    # over water (2.86), not over ice (2.60)
    assert math.isclose(m05.exponential(-10.0), 2.86, rel_tol=5e-3)


def test_increases_with_temperature():
    values = [m05.exponential(t) for t in range(-40, 61, 5)]
    assert values == sorted(values)
    assert values[0] > 0
