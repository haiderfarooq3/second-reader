import math
import m10


def test_perturbation():
    got = m10.get_perturbation([1.0, 2.0, 6.0])
    assert all(math.isclose(a, b) for a, b in zip(got, [-2.0, -1.0, 3.0]))
    assert len(got) == 3


def test_tke_three_different_components():
    # variances 1, 4 and 9 -> 7
    got = m10.tke([1, 3], [2, 6], [5, 11])
    assert math.isclose(got, 7.0), got


def test_tke_only_u():
    assert math.isclose(m10.tke([1, 3], [5, 5], [2, 2]), 0.5)


def test_tke_only_v():
    got = m10.tke([5, 5], [1, 3], [2, 2])
    assert math.isclose(got, 0.5), got


def test_tke_only_w():
    got = m10.tke([5, 5], [2, 2], [1, 3])
    assert math.isclose(got, 0.5), got


def test_tke_isotropic():
    # equal variances of 4: 0.5 * 12
    assert math.isclose(m10.tke([0, 4], [1, 5], [2, 6]), 6.0)


def test_tke_from_perturbations():
    # the mean is not removed: mean squares are 5, 5, 5
    s = [1.0, 3.0]
    assert math.isclose(m10.tke(s, s, s, perturbation=True), 7.5)
    assert math.isclose(m10.tke(s, s, s), 1.5)


def test_tke_does_not_depend_on_mean_wind():
    u, v, w = [1.0, 2.0, 4.0], [0.0, 1.0, -1.0], [0.1, -0.1, 0.3]
    a = m10.tke(u, v, w)
    b = m10.tke([x + 10 for x in u], [x - 3 for x in v], [x + 1 for x in w])
    assert math.isclose(a, b, rel_tol=1e-9)
