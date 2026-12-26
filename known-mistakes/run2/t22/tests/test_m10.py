import math
import m10


def test_perturbation():
    assert m10.get_perturbation([1.0, 2.0, 6.0]) == [-2.0, -1.0, 3.0]


def test_perturbation_sums_to_zero():
    assert math.isclose(sum(m10.get_perturbation([0.3, 1.7, 2.2, 9.1])), 0.0, abs_tol=1e-12)


def test_tke_from_wind_components():
    # variances 1, 4 and 0.25
    got = m10.tke([1.0, 3.0], [2.0, 6.0], [0.0, 1.0])
    assert math.isclose(got, 0.5 * (1 + 4 + 0.25))


def test_tke_from_perturbations():
    # no mean is removed: 0.5 * (5 + 1 + 4)
    got = m10.tke([1.0, 3.0], [1.0, 1.0], [2.0, 2.0], perturbation=True)
    assert math.isclose(got, 5.0)


def test_steady_wind_has_no_tke():
    assert m10.tke([5.0] * 4, [-2.0] * 4, [0.5] * 4) == 0.0


def test_mean_wind_does_not_matter():
    a = m10.tke([1.0, 2.0, 4.0], [0.0, 1.0, 0.0], [0.1, 0.2, 0.3])
    b = m10.tke([11.0, 12.0, 14.0], [-5.0, -4.0, -5.0], [0.1, 0.2, 0.3])
    assert math.isclose(a, b)


def test_doubling_perturbations_gives_four_times_the_tke():
    a = m10.tke([1.0, -1.0], [2.0, -2.0], [0.5, -0.5], perturbation=True)
    b = m10.tke([2.0, -2.0], [4.0, -4.0], [1.0, -1.0], perturbation=True)
    assert math.isclose(a, 2.625)
    assert math.isclose(b, 4 * a)
