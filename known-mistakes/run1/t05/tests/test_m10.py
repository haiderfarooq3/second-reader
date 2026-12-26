"""Tests for m10: turbulence kinetic energy (Stull 18.28a)."""
import math

import m10


def test_perturbation():
    p = m10.get_perturbation([1.0, 2.0, 6.0])
    assert all(math.isclose(a, b) for a, b in zip(p, [-2.0, -1.0, 3.0]))
    assert len(p) == 3


def test_tke_of_three_components():
    # variances 1.25, 1 and 0.25 (divided by n)
    e = m10.tke([1.0, 2.0, 3.0, 4.0], [0.0, 2.0, 0.0, 2.0], [0.5, -0.5, 0.5, -0.5])
    assert math.isclose(e, 0.5 * (1.25 + 1.0 + 0.25))


def test_each_component_counts_the_same():
    a, zero = [1.0, 2.0, 3.0, 4.0], [0.0] * 4
    assert math.isclose(m10.tke(a, zero, zero), 0.625)
    assert math.isclose(m10.tke(zero, a, zero), 0.625)
    assert math.isclose(m10.tke(zero, zero, a), 0.625)


def test_steady_wind_has_no_turbulence():
    assert math.isclose(m10.tke([5.0] * 4, [-2.0] * 4, [0.1] * 4), 0.0, abs_tol=1e-12)


def test_mean_wind_does_not_matter():
    u, v, w = [1.0, 2.0, 3.0, 4.0], [0.0, 2.0, 0.0, 2.0], [0.5, -0.5, 0.5, -0.5]
    shifted = m10.tke([x + 10 for x in u], [x - 3 for x in v], [x + 1 for x in w])
    assert math.isclose(shifted, 1.25)


def test_perturbation_input_keeps_the_mean():
    # mean squares 7.5, 2 and 0.25, the mean is not taken off
    e = m10.tke([1.0, 2.0, 3.0, 4.0], [0.0, 2.0, 0.0, 2.0], [0.5, -0.5, 0.5, -0.5], perturbation=True)
    assert math.isclose(e, 0.5 * (7.5 + 2.0 + 0.25))
