"""Tests for m05: saturation vapour pressure over water (Wexler/Hardy, ITS-90).

Expected values come from the published equation, which has ln(T).
"""
import math

import m05


def test_triple_point():
    # stated in the source: 611.657 Pa at 0.01 degC
    assert math.isclose(m05.exponential(0.01), 6.11657, rel_tol=1e-5)


def test_20_degrees():
    assert math.isclose(m05.exponential(20.0), 23.392623958624984, rel_tol=1e-8)


def test_30_degrees():
    assert math.isclose(m05.exponential(30.0), 42.47046213661495, rel_tol=1e-8)


def test_50_degrees():
    assert math.isclose(m05.exponential(50.0), 123.52690006158032, rel_tol=1e-8)


def test_100_degrees():
    assert math.isclose(m05.exponential(100.0), 1014.1777002879223, rel_tol=1e-8)


def test_below_freezing():
    assert math.isclose(m05.exponential(-20.0), 1.255835052890491, rel_tol=1e-8)
