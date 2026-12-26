"""Tests for m07: score test for two independent proportions."""
import math

import m07


def test_equal_proportions_null_by_hand():
    # pooled p = 0.5, variance 0.25*(1/50 + 1/50) = 0.01, z = 0.2/0.1
    stat, p = m07.score_test_proportions_2indep(30, 50, 20, 50, correction=False, return_results=False)
    assert math.isclose(stat, 2.0)
    assert math.isclose(p, 0.0455002638963584, rel_tol=1e-9)


def test_small_sample_correction():
    r = m07.score_test_proportions_2indep(30, 50, 20, 50)
    assert math.isclose(r.variance, 0.01 * 100 / 99)
    assert math.isclose(r.statistic, 2.0 * math.sqrt(0.99))


def test_one_sided_pvalues():
    larger = m07.score_test_proportions_2indep(30, 50, 20, 50, alternative='larger', correction=False)
    smaller = m07.score_test_proportions_2indep(30, 50, 20, 50, alternative='smaller', correction=False)
    assert math.isclose(larger.pvalue, 0.0227501319481792, rel_tol=1e-9)
    assert math.isclose(smaller.pvalue, 0.9772498680518208, rel_tol=1e-9)


def test_null_difference_symmetric_case():
    # 14/20 and 6/20 with p1 - p2 = 0.2: by symmetry the constrained estimates are 0.6 and 0.4
    r = m07.score_test_proportions_2indep(14, 20, 6, 20, value=0.2, correction=False)
    assert math.isclose(r.prop1_null, 0.6, rel_tol=1e-9)
    assert math.isclose(r.prop2_null, 0.4, rel_tol=1e-9)
    assert math.isclose(r.statistic, 0.2 / math.sqrt(2 * 0.24 / 20), rel_tol=1e-9)


def test_null_estimates_maximise_the_likelihood():
    # the score of the constrained likelihood must be zero at the estimate
    x1, n1, x2, n2, d = 15, 40, 22, 45, 0.2
    r = m07.score_test_proportions_2indep(x1, n1, x2, n2, value=d)
    p1, p2 = r.prop1_null, r.prop2_null
    score = x1 / p1 - (n1 - x1) / (1 - p1) + x2 / p2 - (n2 - x2) / (1 - p2)
    assert math.isclose(p1 - p2, d)
    assert abs(score) < 1e-8
    var = (p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2) * 85 / 84
    assert math.isclose(r.statistic, (15 / 40 - 22 / 45 - d) / math.sqrt(var))


def test_swapping_samples_flips_the_sign():
    a = m07.score_test_proportions_2indep(7, 34, 1, 34, value=0.1)
    b = m07.score_test_proportions_2indep(1, 34, 7, 34, value=-0.1)
    assert math.isclose(a.statistic, -b.statistic, rel_tol=1e-9)
    assert math.isclose(a.pvalue, b.pvalue, rel_tol=1e-9)


def test_symmetric_small_samples_are_not_nan():
    # 4/5 and 1/5 with p1 - p2 = 0.5: constrained estimates 0.75 and 0.25.
    # Fails: rounding pushes the arccos argument just past 1 and the result is NaN.
    r = m07.score_test_proportions_2indep(4, 5, 1, 5, value=0.5, correction=False)
    assert math.isclose(r.statistic, 0.1 / math.sqrt(2 * 0.1875 / 5), rel_tol=1e-6), r.statistic


def test_invalid_alternative_raises():
    try:
        m07.score_test_proportions_2indep(3, 10, 5, 10, alternative='other')
    except ValueError:
        return
    assert False
