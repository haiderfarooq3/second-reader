"""Unit tests for m14. Numbers are worked out from the source (m14.md), see expected/m14.json."""
import math

import m14


def test_diprotic_pH_6():
    # m14.md, Diprotic, f(H2A) = [H+]^2/D
    assert math.isclose(m14.alpha(0, 6.0, [5.0, 8.0]), 0.09009009009009007, rel_tol=0, abs_tol=9e-11)
    # m14.md, Diprotic, f(HA-) = Ka1[H+]/D
    assert math.isclose(m14.alpha(1, 6.0, [5.0, 8.0]), 0.9009009009009009, rel_tol=0, abs_tol=9e-10)
    # m14.md, Diprotic, f(A2-) = Ka1 Ka2/D
    assert math.isclose(m14.alpha(2, 6.0, [5.0, 8.0]), 0.009009009009009009, rel_tol=0, abs_tol=9e-12)


def test_monoprotic():
    # m14.md, Any number of protons, a_j = (k_j/x^j) a_0, N = 1
    assert math.isclose(m14.alpha(0, 4.0, [4.76]), 0.8519483458525737, rel_tol=0, abs_tol=8.5e-10)
    assert math.isclose(m14.alpha(1, 4.0, [4.76]), 0.14805165414742627, rel_tol=0, abs_tol=1.5e-10)


def test_triprotic_pH_7_4():
    # m14.md, Any number of protons, a_j = (k_j/x^j) a_0, N = 3, j = 0
    assert math.isclose(m14.alpha(0, 7.4, [2.15, 7.2, 12.35]), 2.1754718333273104e-06, rel_tol=0, abs_tol=2.2e-15)
    # m14.md, Any number of protons, a_j = (k_j/x^j) a_0, N = 3, j = 1
    assert math.isclose(m14.alpha(1, 7.4, [2.15, 7.2, 12.35]), 0.3868596768325588, rel_tol=0, abs_tol=3.9e-10)
    # m14.md, Any number of protons, a_j = (k_j/x^j) a_0, N = 3, j = 2
    assert math.isclose(m14.alpha(2, 7.4, [2.15, 7.2, 12.35]), 0.6131312682496289, rel_tol=0, abs_tol=6.1e-10)
    # m14.md, Any number of protons, a_j = (k_j/x^j) a_0, N = 3, j = 3
    assert math.isclose(m14.alpha(3, 7.4, [2.15, 7.2, 12.35]), 6.879445978856524e-06, rel_tol=0, abs_tol=6.9e-15)


def test_tetraprotic_pH_5():
    # m14.md, Any number of protons, a_j = (k_j/x^j) a_0, N = 4, j = 0
    assert math.isclose(m14.alpha(0, 5.0, [2.0, 2.7, 6.2, 10.3]), 4.692268179314932e-06, rel_tol=0, abs_tol=4.7e-15)
    # m14.md, Any number of protons, a_j = (k_j/x^j) a_0, N = 4, j = 1
    assert math.isclose(m14.alpha(1, 5.0, [2.0, 2.7, 6.2, 10.3]), 0.004692268179314931, rel_tol=0, abs_tol=4.7e-12)
    # m14.md, Any number of protons, a_j = (k_j/x^j) a_0, N = 4, j = 2
    assert math.isclose(m14.alpha(2, 5.0, [2.0, 2.7, 6.2, 10.3]), 0.9362305869914717, rel_tol=0, abs_tol=9.4e-10)
    # m14.md, Any number of protons, a_j = (k_j/x^j) a_0, N = 4, j = 3
    assert math.isclose(m14.alpha(3, 5.0, [2.0, 2.7, 6.2, 10.3]), 0.059072156498927116, rel_tol=0, abs_tol=5.9e-11)
    # m14.md, Any number of protons, a_j = (k_j/x^j) a_0, N = 4, j = 4
    assert math.isclose(m14.alpha(4, 5.0, [2.0, 2.7, 6.2, 10.3]), 2.960621070009452e-07, rel_tol=0, abs_tol=1e-15)


def test_triprotic_strong_base():
    # m14.md, Any number of protons, a_j = (k_j/x^j) a_0, N = 3, j = 3
    assert math.isclose(m14.alpha(3, 13.0, [2.15, 7.2, 12.35]), 0.8170785973203012, rel_tol=0, abs_tol=8.2e-10)
    # m14.md, Any number of protons, a_j = (k_j/x^j) a_0, N = 3, j = 2
    assert math.isclose(m14.alpha(2, 13.0, [2.15, 7.2, 12.35]), 0.1829211127692725, rel_tol=0, abs_tol=1.8e-10)


def test_strong_acid():
    # m14.md, Any number of protons, a_j = (k_j/x^j) a_0, N = 3, j = 0
    assert math.isclose(m14.alpha(0, 0.0, [2.15, 7.2, 12.35]), 0.9929703081199353, rel_tol=0, abs_tol=9.9e-10)
    # m14.md, Any number of protons, a_j = (k_j/x^j) a_0, N = 3, j = 1
    assert math.isclose(m14.alpha(1, 0.0, [2.15, 7.2, 12.35]), 0.007029691436521268, rel_tol=0, abs_tol=7e-12)


def test_curves_cross_at_pKa():
    # m14.md, Example: neighbouring species cross at pH 5 and pH 8
    assert math.isclose(m14.alpha(0, 5.0, [5.0, 8.0]) / m14.alpha(1, 5.0, [5.0, 8.0]), 1.0, rel_tol=0, abs_tol=1e-09)
    assert math.isclose(m14.alpha(1, 8.0, [5.0, 8.0]) / m14.alpha(2, 8.0, [5.0, 8.0]), 1.0, rel_tol=0, abs_tol=1e-09)


def test_fractions_add_up_to_1():
    # m14.md, The fractions of all species add up to 1
    assert math.isclose(sum(m14.alpha(j, 6.7, [2.15, 7.2, 12.35]) for j in range(4)), 1.0, rel_tol=0, abs_tol=1e-09)
