"""Tests for m10. TKE per unit mass: e = 0.5 (mean u'^2 + mean v'^2 + mean w'^2)."""
import math

import m10


def test_perturbation():
    got = m10.get_perturbation([1.0, 2.0, 6.0])
    assert len(got) == 3
    assert all(math.isclose(a, b) for a, b in zip(got, [-2.0, -1.0, 3.0]))


def test_steady_wind_has_no_tke():
    assert math.isclose(m10.tke([5.0] * 4, [2.0] * 4, [0.0] * 4), 0.0, abs_tol=1e-12)


def test_tke_from_perturbations():
    # mean squares 1, 4, 9: 0.5 * 14 = 7
    got = m10.tke([1.0, -1.0], [2.0, -2.0], [3.0, -3.0], perturbation=True)
    assert math.isclose(got, 7.0)


def test_tke_from_wind_components():
    # same perturbations as above, on top of a mean wind
    got = m10.tke([11.0, 9.0], [2.0, -2.0], [4.0, -2.0])
    assert math.isclose(got, 7.0)


def test_mean_wind_does_not_matter():
    a = m10.tke([1.0, 3.0, 5.0], [0.0, 1.0, 2.0], [0.1, 0.2, 0.0])
    b = m10.tke([21.0, 23.0, 25.0], [-9.0, -8.0, -7.0], [0.1, 0.2, 0.0])
    assert math.isclose(a, b, rel_tol=1e-9)


def test_doubling_the_fluctuations_gives_four_times_the_energy():
    a = m10.tke([1.0, -1.0], [0.5, -0.5], [0.2, -0.2], perturbation=True)
    b = m10.tke([2.0, -2.0], [1.0, -1.0], [0.4, -0.4], perturbation=True)
    assert math.isclose(b, 4 * a)


def test_perturbation_flag_keeps_the_mean():
    # treated as perturbations, a constant 1 m/s in u has mean square 1
    assert math.isclose(m10.tke([1.0, 1.0], [0.0, 0.0], [0.0, 0.0], perturbation=True), 0.5)
