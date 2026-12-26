import math
import m07


def _constrained_p2(x1, n1, x2, n2, diff):
    # maximise the binomial likelihood under p1 = p2 + diff: bisection on the score
    lo, hi = max(0.0, -diff), min(1.0, 1.0 - diff)

    def score(p):
        q = p + diff
        return x1 / q - (n1 - x1) / (1 - q) + x2 / p - (n2 - x2) / (1 - p)
    for _ in range(200):
        mid = (lo + hi) / 2
        if score(mid) > 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def test_equal_proportions_hypothesis():
    # 30/50 vs 20/50: pooled 0.5, variance 0.01 -> z = 0.2/0.1 = 2
    z, p = m07.score_test_proportions_2indep(30, 50, 20, 50, correction=False)
    assert math.isclose(z, 2.0)
    assert math.isclose(p, 0.04550026389635842, rel_tol=1e-9)


def test_small_sample_correction():
    r = m07.score_test_proportions_2indep(30, 50, 20, 50)
    assert math.isclose(r.variance, 0.01 * 100 / 99)
    assert math.isclose(r.statistic, 2.0 * math.sqrt(0.99))


def test_one_sided_alternatives():
    args = (30, 50, 20, 50)
    _, two = m07.score_test_proportions_2indep(*args)
    _, larger = m07.score_test_proportions_2indep(*args, alternative='larger')
    _, smaller = m07.score_test_proportions_2indep(*args, alternative='smaller')
    assert math.isclose(larger, two / 2)
    assert math.isclose(larger + smaller, 1.0)


def test_null_proportions_differ_by_value():
    r = m07.score_test_proportions_2indep(30, 50, 12, 40, value=0.1)
    assert math.isclose(r.prop1_null - r.prop2_null, 0.1, rel_tol=1e-9)


def test_null_proportions_are_the_constrained_maximum_likelihood():
    for x1, n1, x2, n2, d in ((30, 50, 12, 40, 0.1), (15, 60, 20, 45, -0.2)):
        r = m07.score_test_proportions_2indep(x1, n1, x2, n2, value=d)
        want = _constrained_p2(x1, n1, x2, n2, d)
        assert math.isclose(r.prop2_null, want, rel_tol=1e-8), (r.prop2_null, want)


def test_statistic_for_nonzero_value():
    r = m07.score_test_proportions_2indep(30, 50, 12, 40, value=0.1)
    p2 = _constrained_p2(30, 50, 12, 40, 0.1)
    p1 = p2 + 0.1
    var = (p1 * (1 - p1) / 50 + p2 * (1 - p2) / 40) * 90 / 89
    assert math.isclose(r.statistic, 0.2 / math.sqrt(var), rel_tol=1e-8), r.statistic


def test_statistic_is_zero_when_value_is_the_observed_difference():
    # then the constrained estimates are the observed proportions
    r = m07.score_test_proportions_2indep(30, 50, 16, 40, value=0.2)
    assert math.isclose(r.statistic, 0.0, abs_tol=1e-9)
    assert math.isclose(r.prop1_null, 0.6, rel_tol=1e-6), r.prop1_null
    assert math.isclose(r.prop2_null, 0.4, rel_tol=1e-6), r.prop2_null


def test_swapping_samples_changes_only_the_sign():
    a = m07.score_test_proportions_2indep(30, 50, 12, 40, value=0.1)
    b = m07.score_test_proportions_2indep(12, 40, 30, 50, value=-0.1)
    assert math.isclose(a.statistic, -b.statistic, rel_tol=1e-9), (a[0], b[0])


def test_tuple_result():
    r = m07.score_test_proportions_2indep(30, 50, 20, 50, return_results=False)
    assert type(r) is tuple and len(r) == 2
