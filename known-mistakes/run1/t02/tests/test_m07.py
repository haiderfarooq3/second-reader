"""Tests for m07. The null estimates are checked against a direct maximisation
of the constrained binomial likelihood."""
import math

import m07


def test_equality_without_correction():
    # 15/50 against 5/50: pooled 0.2, var 0.16*2/50 = 0.0064, z = 0.2/0.08 = 2.5
    r = m07.score_test_proportions_2indep(15, 50, 5, 50, correction=False)
    assert math.isclose(r.statistic, 2.5)
    assert math.isclose(r.pvalue, 0.0124193307, rel_tol=1e-7)
    assert math.isclose(r.variance, 0.0064)


def test_equality_with_correction():
    # variance times 100/99
    r = m07.score_test_proportions_2indep(15, 50, 5, 50)
    assert math.isclose(r.statistic, 2.5 * math.sqrt(0.99))
    assert math.isclose(r.prop1_null, 0.2)
    assert math.isclose(r.prop2_null, 0.2)


def test_one_sided_pvalues():
    f = m07.score_test_proportions_2indep
    larger = f(15, 50, 5, 50, alternative='larger', correction=False)
    smaller = f(15, 50, 5, 50, alternative='smaller', correction=False)
    assert math.isclose(larger.pvalue, 0.00620966533, rel_tol=1e-7)
    assert math.isclose(smaller.pvalue, 1 - 0.00620966533, rel_tol=1e-9)


def test_nonzero_difference_matches_maximum_likelihood():
    for c1, n1, c2, n2, d in ((15, 50, 5, 40, 0.1), (7, 25, 12, 30, 0.2), (30, 60, 28, 45, -0.3)):
        def slope(p2):
            # derivative of the log-likelihood in p2, falls from + to -
            p1 = p2 + d
            return (c1 - n1 * p1) / (p1 * (1 - p1)) + (c2 - n2 * p2) / (p2 * (1 - p2))
        lo, hi = max(0.0, -d) + 1e-12, min(1.0, 1 - d) - 1e-12
        for _ in range(100):
            mid = (lo + hi) / 2
            if slope(mid) > 0:
                lo = mid
            else:
                hi = mid
        p2 = (lo + hi) / 2
        p1 = p2 + d
        var = (p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2) * (n1 + n2) / (n1 + n2 - 1)
        r = m07.score_test_proportions_2indep(c1, n1, c2, n2, value=d)
        assert math.isclose(r.prop2_null, p2, abs_tol=1e-9)
        assert math.isclose(r.prop1_null, p1, abs_tol=1e-9)
        assert math.isclose(r.statistic, (c1 / n1 - c2 / n2 - d) / math.sqrt(var), rel_tol=1e-7)


def test_true_difference_gives_zero_statistic():
    # observed difference 0.2 equals the null value, so the null estimates are 0.4 and 0.2
    r = m07.score_test_proportions_2indep(20, 50, 8, 40, value=0.2)
    assert math.isclose(r.statistic, 0.0, abs_tol=1e-9)
    assert math.isclose(r.prop1_null, 0.4, abs_tol=1e-9)
    assert math.isclose(r.prop2_null, 0.2, abs_tol=1e-9)


def test_swapping_samples_flips_the_sign():
    a = m07.score_test_proportions_2indep(15, 50, 5, 40, value=0.1)
    b = m07.score_test_proportions_2indep(5, 40, 15, 50, value=-0.1)
    assert math.isclose(a.statistic, -b.statistic, rel_tol=1e-9)
    assert math.isclose(a.pvalue, b.pvalue, rel_tol=1e-9)


def test_small_count_gives_a_finite_result():
    # 1/50 against 14/50, difference -0.26, null value -0.2
    r = m07.score_test_proportions_2indep(1, 50, 14, 50, value=-0.2)
    assert math.isfinite(r.statistic) and r.statistic < 0
    assert 0 < r.prop1_null < r.prop2_null < 1


def test_plain_tuple_result():
    r = m07.score_test_proportions_2indep(15, 50, 5, 50, correction=False, return_results=False)
    assert type(r) is tuple and len(r) == 2
    assert math.isclose(r[0], 2.5)
