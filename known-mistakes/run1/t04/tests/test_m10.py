"""Tests for m10: perturbations and turbulence kinetic energy."""
import math

import m10


def test_perturbation_from_mean():
    got = m10.get_perturbation([1.0, 2.0, 6.0])
    assert len(got) == 3
    assert all(math.isclose(a, b) for a, b in zip(got, [-2.0, -1.0, 3.0]))


def test_tke_from_wind_series():
    # variances 1, 0 and 4
    assert math.isclose(m10.tke([1, 3], [5, 5], [0, 4]), 2.5)


def test_tke_from_perturbations():
    # mean squares 1, 4 and 9
    got = m10.tke([-1, 1], [2, -2], [3, -3], perturbation=True)
    assert math.isclose(got, 7.0)


def test_perturbation_flag_keeps_the_mean():
    # mean squares 5, 25 and 8
    got = m10.tke([1, 3], [5, 5], [0, 4], perturbation=True)
    assert math.isclose(got, 19.0)


def test_steady_wind_has_no_tke():
    assert math.isclose(m10.tke([4.0] * 5, [-2.0] * 5, [0.5] * 5), 0.0, abs_tol=1e-12)


def test_mean_wind_does_not_matter():
    # population variances 14/9, 2/9 and 1/6
    expected = 0.5 * (14 / 9 + 2 / 9 + 1 / 6)
    assert math.isclose(m10.tke([1, 2, 4], [0, 1, 0], [0.5, -0.5, 0]), expected)
    assert math.isclose(m10.tke([11, 12, 14], [-5, -4, -5], [0.5, -0.5, 0]), expected)
