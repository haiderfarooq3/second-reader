"""Tests for m05. Expected values come from the ITS-90 equation in m05.md, in hPa."""
import math

import m05


def test_triple_point():
    # published: 611.657 Pa at 0.01 degC
    assert math.isclose(m05.exponential(0.01), 6.11657, rel_tol=1e-6)


def test_freezing_point():
    assert math.isclose(m05.exponential(0.0), 6.112129106975886, rel_tol=1e-9)


def test_room_temperature():
    assert math.isclose(m05.exponential(20.0), 23.392623958624945, rel_tol=1e-9)
    assert math.isclose(m05.exponential(25.0), 31.699201897293, rel_tol=1e-9)


def test_hot_air():
    assert math.isclose(m05.exponential(40.0), 73.85299073472369, rel_tol=1e-9)


def test_boiling_point():
    # close to one atmosphere (1013.25 hPa), and exactly the value of the equation
    assert math.isclose(m05.exponential(100.0), 1013.25, rel_tol=2e-3)
    assert math.isclose(m05.exponential(100.0), 1014.1777002879223, rel_tol=1e-9)


def test_supercooled_water():
    assert math.isclose(m05.exponential(-20.0), 1.255835052890491, rel_tol=1e-9)
