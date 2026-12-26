"""Tests for m07 (score test for two independent proportions)."""
import math

import m07


def test_equality_without_correction():
    # 60/100 vs 40/100: pooled 0.5, var = 0.25 * 2/100 = 0.005
    stat, p = m07.score_test_proportions_2indep(60, 100, 40, 100, correction=False)
    assert math.isclose(stat, 0.2 / math.sqrt(0.005))
    assert math.isclose(p, 0.004677734981047266, rel_tol=1e-9)


def test_equality_with_small_sample_correction():
    r = m07.score_test_proportions_2indep(60, 100, 40, 100)
    assert math.isclose(r.variance, 0.005 * 200 / 199)
    assert math.isclose(r.statistic, 0.2 / math.sqrt(0.005 * 200 / 199))


def test_equality_with_unequal_sizes():
    # 15/50 vs 10/100: pooled 25/150 = 1/6
    r = m07.score_test_proportions_2indep(15, 50, 10, 100, correction=False)
    assert math.isclose(r.prop1_null, 1 / 6) and math.isclose(r.prop2_null, 1 / 6)
    assert math.isclose(r.statistic, 0.2 / math.sqrt(5 / 36 * (1 / 50 + 1 / 100)))


def test_one_sided_pvalues():
    args = (15, 50, 10, 100)
    two = m07.score_test_proportions_2indep(*args).pvalue
    larger = m07.score_test_proportions_2indep(*args, alternative='larger').pvalue
    smaller = m07.score_test_proportions_2indep(*args, alternative='smaller').pvalue
    assert math.isclose(larger, two / 2)
    assert math.isclose(larger + smaller, 1.0)


def test_swapping_samples_changes_only_the_sign():
    a = m07.score_test_proportions_2indep(15, 50, 10, 100)
    b = m07.score_test_proportions_2indep(10, 100, 15, 50)
    assert math.isclose(a.statistic, -b.statistic)
    assert math.isclose(a.pvalue, b.pvalue)


def test_null_proportions_are_the_constrained_mle():
    # Under H0 p1 = p2 + 0.1, p2 maximises the likelihood, so the score is 0.
    # The score falls monotonically in p2: solve by bisection.
    # FAILS on the present code: tmp1 uses count0*diff, should be nobs0*diff.
    c1, n1, c2, n2, d = 15, 50, 10, 100, 0.1

    def score(p):
        return (c1 / (p + d) - (n1 - c1) / (1 - p - d) + c2 / p - (n2 - c2) / (1 - p))

    lo, hi = 1e-9, 1 - d - 1e-9
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if score(mid) > 0 else (lo, mid)
    r = m07.score_test_proportions_2indep(c1, n1, c2, n2, value=d, correction=False)
    assert math.isclose(r.prop2_null, lo, rel_tol=1e-8), (r.prop2_null, lo)
    var = (lo + d) * (1 - lo - d) / n1 + lo * (1 - lo) / n2
    assert math.isclose(r.statistic, 0.1 / math.sqrt(var), rel_tol=1e-8), r.statistic


def test_null_equal_to_the_observed_difference():
    # If H0 is exactly the observed difference, the constrained estimates are
    # the sample proportions, the statistic is 0 and the p-value is 1.
    # FAILS on the present code (prop2_null), same cause as above.
    r = m07.score_test_proportions_2indep(30, 100, 20, 200, value=0.2)
    assert math.isclose(r.statistic, 0.0, abs_tol=1e-9)
    assert math.isclose(r.pvalue, 1.0, abs_tol=1e-9)
    assert math.isclose(r.prop2_null, 0.1, rel_tol=1e-8), r.prop2_null
