"""Tests for m10 (perturbations and turbulence kinetic energy).

TKE per unit mass is e = 0.5 * (mean u'^2 + mean v'^2 + mean w'^2), in m2/s2.
The tests marked FAILS fail on the present code, which takes a square root
of the sum of the variances.
"""
import math

import m10


def test_perturbation_values():
    got = m10.get_perturbation([1.0, 2.0, 6.0])
    assert all(math.isclose(a, b) for a, b in zip(got, [-2.0, -1.0, 3.0]))
    assert len(got) == 3


def test_perturbation_sums_to_zero():
    assert math.isclose(sum(m10.get_perturbation([3.1, 4.7, 5.2, 9.9])), 0.0, abs_tol=1e-12)


def test_tke_by_hand():
    # variances 4, 1 and 4: e = 4.5. FAILS (gives 1.5).
    got = m10.tke([3.0, 7.0], [1.0, 3.0], [-2.0, 2.0])
    assert math.isclose(got, 4.5), got


def test_doubling_the_fluctuations_gives_four_times_the_energy():
    # FAILS (gives 2).
    a = m10.tke([1.0, 3.0], [0.0, 1.0], [0.0, 0.5])
    b = m10.tke([2.0, 6.0], [0.0, 2.0], [0.0, 1.0])
    assert math.isclose(b / a, 4.0), b / a


def test_steady_wind_has_no_tke():
    assert math.isclose(m10.tke([5.0] * 4, [2.0] * 4, [0.0] * 4), 0.0, abs_tol=1e-12)


def test_mean_wind_does_not_matter():
    a = m10.tke([1.0, 2.0, 4.0], [0.0, 1.0, 0.0], [0.1, 0.2, 0.3])
    b = m10.tke([11.0, 12.0, 14.0], [5.0, 6.0, 5.0], [0.1, 0.2, 0.3])
    assert math.isclose(a, b, rel_tol=1e-9)


def test_perturbation_flag():
    # Zero-mean input: the flag makes no difference. A non-zero mean is kept.
    u, v, w = [-1.0, 1.0], [-2.0, 2.0], [-0.5, 0.5]
    assert math.isclose(m10.tke(u, v, w), m10.tke(u, v, w, perturbation=True))
    assert m10.tke([1.0, 3.0], v, w, perturbation=True) > m10.tke([1.0, 3.0], v, w)
