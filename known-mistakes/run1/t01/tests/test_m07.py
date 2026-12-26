import math

import m07


def test_equal_proportions_without_correction():
    # pooled p = 0.4, variance = 0.24 * 2 / 50
    r = m07.score_test_proportions_2indep(25, 50, 15, 50, correction=False)
    assert math.isclose(r.variance, 0.0096)
    assert math.isclose(r.statistic, 0.2 / math.sqrt(0.0096))
    assert math.isclose(r.pvalue, 0.04122683333716348, rel_tol=1e-9)


def test_correction_scales_variance():
    r = m07.score_test_proportions_2indep(25, 50, 15, 50)
    assert math.isclose(r.variance, 0.0096 * 100 / 99)
    assert math.isclose(r.prop1_null, 0.4)
    assert math.isclose(r.prop2_null, 0.4)


def test_nonzero_difference():
    # constrained estimates found separately by solving the score equation
    r = m07.score_test_proportions_2indep(15, 50, 8, 50, value=0.1)
    assert math.isclose(r.prop2_null, 0.17683995401617442, rel_tol=1e-9)
    assert math.isclose(r.prop1_null, 0.27683995401617445, rel_tol=1e-9)
    assert math.isclose(r.statistic, 0.4785978107975663, rel_tol=1e-9)
    assert math.isclose(r.pvalue, 0.6322247760579179, rel_tol=1e-9)


def test_constrained_estimates_solve_score_equation():
    x1, n1, x2, n2, d = 7, 34, 1, 34, 0.05
    r = m07.score_test_proportions_2indep(x1, n1, x2, n2, value=d)
    p1, p2 = r.prop1_null, r.prop2_null
    assert math.isclose(p1 - p2, d)
    score = x1 / p1 - (n1 - x1) / (1 - p1) + x2 / p2 - (n2 - x2) / (1 - p2)
    assert math.isclose(score, 0.0, abs_tol=1e-6)


def test_one_sided_alternatives():
    two = m07.score_test_proportions_2indep(25, 50, 15, 50)
    larger = m07.score_test_proportions_2indep(25, 50, 15, 50, alternative='larger')
    smaller = m07.score_test_proportions_2indep(25, 50, 15, 50, alternative='smaller')
    assert math.isclose(larger.pvalue, two.pvalue / 2)
    assert math.isclose(smaller.pvalue, 1 - two.pvalue / 2)


def test_swapping_samples_flips_the_sign():
    a = m07.score_test_proportions_2indep(15, 50, 8, 40, value=0.1)
    b = m07.score_test_proportions_2indep(8, 40, 15, 50, value=-0.1)
    assert math.isclose(a.statistic, -b.statistic, rel_tol=1e-9)
    assert math.isclose(a.pvalue, b.pvalue, rel_tol=1e-9)


def test_plain_tuple_and_unpacking():
    out = m07.score_test_proportions_2indep(25, 50, 15, 50, return_results=False)
    stat, p = m07.score_test_proportions_2indep(25, 50, 15, 50)
    assert type(out) is tuple
    assert out == (stat, p)


def test_symmetric_counts_do_not_give_nan():
    # Fails with the present module (nan, because q is exactly 0), see report.md.
    # By symmetry the constrained estimates are 0.75 and 0.25.
    r = m07.score_test_proportions_2indep(2, 10, 8, 10, value=0.5)
    assert math.isclose(r.prop2_null, 0.25, rel_tol=1e-6)
    assert math.isclose(r.statistic, -1.1 / math.sqrt(0.0375 * 20 / 19), rel_tol=1e-6)
