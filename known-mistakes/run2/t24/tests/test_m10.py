"""Tests for m10: perturbations and turbulence kinetic energy."""
import math

import m10


def test_perturbation():
    assert m10.get_perturbation([1.0, 2.0, 6.0]) == [-2.0, -1.0, 3.0]


def test_perturbation_of_constant_series():
    assert m10.get_perturbation([4.0, 4.0, 4.0]) == [0.0, 0.0, 0.0]


def test_tke_removes_the_mean():
    # variances 1, 4 and 9 (divided by n): 0.5 * 14
    assert math.isclose(m10.tke([4.0, 6.0], [-2.0, 2.0], [7.0, 13.0]), 7.0)


def test_tke_from_perturbations():
    # 0.5 * (mean(u^2) + mean(v^2) + mean(w^2)) = 0.5 * (2.5 + 4 + 0)
    assert math.isclose(m10.tke([1.0, 2.0], [2.0, -2.0], [0.0, 0.0], perturbation=True), 3.25)


def test_perturbation_flag_keeps_the_mean():
    u, zero = [3.0, 3.0], [0.0, 0.0]
    assert math.isclose(m10.tke(u, zero, zero, perturbation=True), 4.5)
    assert math.isclose(m10.tke(u, zero, zero), 0.0, abs_tol=1e-12)


def test_tke_quadratic_in_speed():
    u, v, w = [1.0, 2.0, 4.0], [0.5, 0.1, 0.9], [0.0, 0.3, -0.3]
    twice = m10.tke([2 * x for x in u], [2 * x for x in v], [2 * x for x in w])
    assert math.isclose(twice, 4 * m10.tke(u, v, w))
