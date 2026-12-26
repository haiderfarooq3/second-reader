"""Unit tests for m10. Numbers are worked out from the source (m10.md), see expected/m10.json."""
import math

import m10


def test_three_components():
    # m10.md, Stull 18.28a: 1/2 [mean(u'^2) + mean(v'^2) + mean(w'^2)]
    assert math.isclose(m10.tke([3.0, 5.0, 4.0, 8.0], [1.0, -1.0, 2.0, 0.0], [0.2, -0.3, 0.1, 0.4]), 2.4075, rel_tol=0, abs_tol=2.4e-09)


def test_only_u():
    # m10.md, Stull 18.28a: 1/2 [mean(u'^2) + mean(v'^2) + mean(w'^2)]
    assert math.isclose(m10.tke([3.0, 5.0, 4.0, 8.0], [2.0, 2.0, 2.0, 2.0], [2.0, 2.0, 2.0, 2.0]), 1.75, rel_tol=0, abs_tol=1.8e-09)


def test_only_v():
    # m10.md, Stull 18.28a: 1/2 [mean(u'^2) + mean(v'^2) + mean(w'^2)]
    assert math.isclose(m10.tke([2.0, 2.0, 2.0, 2.0], [1.0, -1.0, 2.0, 0.0], [2.0, 2.0, 2.0, 2.0]), 0.625, rel_tol=0, abs_tol=6.3e-10)


def test_only_w():
    # m10.md, Stull 18.28a: 1/2 [mean(u'^2) + mean(v'^2) + mean(w'^2)]
    assert math.isclose(m10.tke([2.0, 2.0, 2.0, 2.0], [2.0, 2.0, 2.0, 2.0], [0.2, -0.3, 0.1, 0.4]), 0.03250000000000001, rel_tol=0, abs_tol=3.3e-11)


def test_five_samples():
    # m10.md, Stull 18.28a: 1/2 [mean(u'^2) + mean(v'^2) + mean(w'^2)]
    assert math.isclose(m10.tke([10.1, 9.4, 11.0, 10.6, 8.9], [-2.0, -1.1, -2.7, -1.8, -2.4], [0.5, -0.4, 0.0, 0.3, -0.9]), 0.5699999999999998, rel_tol=0, abs_tol=5.7e-10)


def test_given_perturbations():
    # m10.md, Stull 18.28a: 1/2 [mean(u'^2) + mean(v'^2) + mean(w'^2)]
    assert math.isclose(m10.tke([1.0, -1.0, 0.5, -0.5], [0.3, -0.2, 0.1, -0.2], [0.1, 0.1, -0.1, -0.1], perturbation=True), 0.34, rel_tol=0, abs_tol=3.4e-10)


def test_given_perturbations_kept_as_they_are():
    # m10.md, Stull 18.28a: 1/2 [mean(u'^2) + mean(v'^2) + mean(w'^2)], lists used without taking the mean off
    assert math.isclose(m10.tke([3.0, 5.0, 4.0, 8.0], [1.0, -1.0, 2.0, 0.0], [0.2, -0.3, 0.1, 0.4], perturbation=True), 15.0375, rel_tol=0, abs_tol=1.5e-08)


def test_steady_wind():
    # m10.md, Perturbations are 0, so TKE = 0
    assert math.isclose(m10.tke([5.0] * 3, [1.0] * 3, [0.0] * 3), 0.0, rel_tol=0, abs_tol=1e-12)


def test_perturbation():
    # m10.md, u' = u - mean(u), mean = 5
    assert math.isclose(m10.get_perturbation([3.0, 5.0, 4.0, 8.0])[0], -2.0, rel_tol=0, abs_tol=2e-09)
    assert math.isclose(m10.get_perturbation([3.0, 5.0, 4.0, 8.0])[1], 0.0, rel_tol=0, abs_tol=1e-12)
    assert math.isclose(m10.get_perturbation([3.0, 5.0, 4.0, 8.0])[2], -1.0, rel_tol=0, abs_tol=1e-09)
    assert math.isclose(m10.get_perturbation([3.0, 5.0, 4.0, 8.0])[3], 3.0, rel_tol=0, abs_tol=3e-09)
