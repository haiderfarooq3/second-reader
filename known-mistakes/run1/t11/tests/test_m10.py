"""Tests for m10. TKE = 0.5 * (mean u'^2 + mean v'^2 + mean w'^2) (m10.md)."""
import math

import m10


def test_get_perturbation():
    assert m10.get_perturbation([1.0, 2.0, 6.0]) == [-2.0, -1.0, 3.0]


def test_constant_wind_has_no_turbulence():
    assert m10.tke([5.0] * 4, [2.0] * 4, [0.0] * 4) == 0.0


def test_three_components():
    # variances 1, 4, 1
    assert math.isclose(m10.tke([1, 3], [2, 6], [0, 2]), 3.0)


def test_one_component():
    # variance of u = 4
    assert math.isclose(m10.tke([3, 7], [1, 1], [0, 0]), 2.0)


def test_perturbation_input():
    # mean squares 1, 4, 9
    assert math.isclose(m10.tke([1, -1], [2, -2], [3, -3], perturbation=True), 7.0)


def test_perturbation_flag_keeps_the_mean():
    # lists taken as they are: 0.5 * (9 + 0 + 0)
    assert math.isclose(m10.tke([3, 3], [0, 0], [0, 0], perturbation=True), 4.5)
    assert m10.tke([3, 3], [0, 0], [0, 0]) == 0.0


def test_doubled_fluctuations_give_four_times_the_energy():
    a = m10.tke([1, 2, 4], [0, 1, 3], [0.1, 0.2, 0.6])
    b = m10.tke([2, 4, 8], [0, 2, 6], [0.2, 0.4, 1.2])
    assert math.isclose(b / a, 4.0)
