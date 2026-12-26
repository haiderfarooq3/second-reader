import math

import m10


def test_perturbation_values():
    out = m10.get_perturbation([1.0, 2.0, 6.0])
    assert len(out) == 3
    for got, want in zip(out, [-2.0, -1.0, 3.0]):
        assert math.isclose(got, want)


def test_tke_removes_the_mean():
    # variances 2/3, 8/3 and 0
    out = m10.tke([1.0, 2.0, 3.0], [2.0, 4.0, 6.0], [5.0, 5.0, 5.0])
    assert math.isclose(out, 5 / 3)


def test_tke_from_perturbations():
    # mean squares 1, 4 and 9
    out = m10.tke([1.0, -1.0], [2.0, -2.0], [3.0, -3.0], perturbation=True)
    assert math.isclose(out, 7.0)


def test_perturbation_flag_keeps_the_mean():
    u, zero = [1.0, 3.0], [0.0, 0.0]
    assert math.isclose(m10.tke(u, zero, zero, perturbation=True), 2.5)
    assert math.isclose(m10.tke(u, zero, zero), 0.5)


def test_each_component_counts_the_same():
    a, zero = [1.0, 4.0, 7.0], [0.0, 0.0, 0.0]
    for args in ((a, zero, zero), (zero, a, zero), (zero, zero, a)):
        assert math.isclose(m10.tke(*args), 3.0)


def test_steady_wind_has_no_tke():
    assert math.isclose(m10.tke([4.0] * 5, [2.0] * 5, [1.0] * 5), 0.0, abs_tol=1e-12)
