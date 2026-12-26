"""Unit tests for m05. Numbers are worked out from the source (m05.md), see expected/m05.json."""
import math

import m05


def test_triple_point():
    # m05.md, Constants, last line: 611.657 Pa at 0.01 degC
    assert math.isclose(m05.exponential(0.01), 6.11657, rel_tol=0, abs_tol=1e-05)


def test_freezing():
    # m05.md, Equation ln(es) with the ITS-90 constants, T = 0.0 + 273.15, Pa / 100
    assert math.isclose(m05.exponential(0.0), 6.112129106975886, rel_tol=0, abs_tol=6.1e-08)


def test_room():
    # m05.md, Equation ln(es) with the ITS-90 constants, T = 20.0 + 273.15, Pa / 100
    assert math.isclose(m05.exponential(20.0), 23.392623958624984, rel_tol=0, abs_tol=2.3e-07)


def test_hot():
    # m05.md, Equation ln(es) with the ITS-90 constants, T = 50.0 + 273.15, Pa / 100
    assert math.isclose(m05.exponential(50.0), 123.52690006158032, rel_tol=0, abs_tol=1.2e-06)


def test_boiling():
    # m05.md, Equation ln(es) with the ITS-90 constants, T = 100.0 + 273.15, Pa / 100
    assert math.isclose(m05.exponential(100.0), 1014.1777002879223, rel_tol=0, abs_tol=1e-05)


def test_supercooled():
    # m05.md, Equation ln(es) with the ITS-90 constants, T = -20.0 + 273.15, Pa / 100
    assert math.isclose(m05.exponential(-20.0), 1.255835052890491, rel_tol=0, abs_tol=1.3e-08)


def test_very_cold():
    # m05.md, Equation ln(es) with the ITS-90 constants, T = -60.0 + 273.15, Pa / 100
    assert math.isclose(m05.exponential(-60.0), 0.019480305924312786, rel_tol=0, abs_tol=1.9e-10)


def test_above_boiling():
    # m05.md, Equation ln(es) with the ITS-90 constants, T = 150.0 + 273.15, Pa / 100
    assert math.isclose(m05.exponential(150.0), 4767.193216822411, rel_tol=0, abs_tol=4.8e-05)
