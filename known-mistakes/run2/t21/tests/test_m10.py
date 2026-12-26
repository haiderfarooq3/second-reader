import math
import m10


def test_perturbation():
    assert m10.get_perturbation([1.0, 2.0, 6.0]) == [-2.0, -1.0, 3.0]


def test_tke_all_components():
    # variances 1, 4 and 9: 0.5 * 14
    got = m10.tke([1.0, 3.0], [0.0, 4.0], [-3.0, 3.0])
    assert math.isclose(got, 7.0), got


def test_tke_only_u():
    assert math.isclose(m10.tke([-2.0, 2.0], [0.0, 0.0], [0.0, 0.0]), 2.0)


def test_tke_only_v():
    got = m10.tke([0.0, 0.0], [-2.0, 2.0], [0.0, 0.0])
    assert math.isclose(got, 2.0), got


def test_tke_only_w():
    got = m10.tke([0.0, 0.0], [0.0, 0.0], [-2.0, 2.0])
    assert math.isclose(got, 2.0), got


def test_tke_isotropic():
    s = [4.0, 6.0]
    assert math.isclose(m10.tke(s, s, s), 1.5)


def test_steady_wind_has_no_tke():
    assert math.isclose(m10.tke([5.0] * 4, [2.0] * 4, [1.0] * 4), 0.0, abs_tol=1e-12)


def test_perturbation_flag_keeps_the_mean():
    # means are not removed: 0.5 * 3 * mean(1, 9)
    s = [1.0, 3.0]
    assert math.isclose(m10.tke(s, s, s, perturbation=True), 7.5)
