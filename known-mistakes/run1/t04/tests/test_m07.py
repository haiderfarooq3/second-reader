"""Tests for m07: score test for the difference of two proportions.

For a null difference other than 0 the expected values come from a separate
bisection for the constrained maximum likelihood estimate.
"""
import math

import m07


def test_equal_proportions_null():
    # pooled p = 104/150, variance p(1-p)(1/70 + 1/80) * 150/149
    r = m07.score_test_proportions_2indep(56, 70, 48, 80)
    p = 104 / 150
    var = p * (1 - p) * (1 / 70 + 1 / 80) * 150 / 149
    assert math.isclose(r.prop1_null, p)
    assert math.isclose(r.prop2_null, p)
    assert math.isclose(r.variance, var)
    assert math.isclose(r.statistic, 2.6413232722941, rel_tol=1e-9)
    assert math.isclose(r.pvalue, 0.0082582879294, rel_tol=1e-8)


def test_without_small_sample_correction():
    z, _ = m07.score_test_proportions_2indep(
        56, 70, 48, 80, correction=False, return_results=False)
    p = 104 / 150
    assert math.isclose(z, 0.2 / math.sqrt(p * (1 - p) * (1 / 70 + 1 / 80)))


def test_nonzero_positive_difference():
    r = m07.score_test_proportions_2indep(56, 70, 48, 80, value=0.1)
    assert math.isclose(r.prop2_null, 0.6515478868, rel_tol=1e-8)
    assert math.isclose(r.prop1_null, 0.7515478868, rel_tol=1e-8)
    assert math.isclose(r.statistic, 1.3432387432, rel_tol=1e-8)
    assert math.isclose(r.pvalue, 0.1791946801, rel_tol=1e-8)


def test_nonzero_negative_difference():
    r = m07.score_test_proportions_2indep(20, 50, 30, 60, value=-0.2)
    assert math.isclose(r.prop2_null, 0.5476515044, rel_tol=1e-8)
    assert math.isclose(r.statistic, 1.0694047828, rel_tol=1e-8)
    assert math.isclose(r.pvalue, 0.2848873131, rel_tol=1e-8)


def test_one_sided_p_values():
    # half of the two-sided value, and the rest
    larger = m07.score_test_proportions_2indep(56, 70, 48, 80, alternative='larger')
    smaller = m07.score_test_proportions_2indep(56, 70, 48, 80, alternative='smaller')
    assert math.isclose(larger.pvalue, 0.0041291439647, rel_tol=1e-8)
    assert math.isclose(smaller.pvalue, 0.9958708560353, rel_tol=1e-8)


def test_swapping_samples_changes_the_sign():
    a = m07.score_test_proportions_2indep(56, 70, 48, 80, value=0.1)
    b = m07.score_test_proportions_2indep(48, 80, 56, 70, value=-0.1)
    assert math.isclose(a.statistic, -b.statistic, rel_tol=1e-9)
    assert math.isclose(a.pvalue, b.pvalue, rel_tol=1e-9)


def test_symmetric_small_samples_give_a_number():
    # 1/5 against 4/5: by symmetry the null estimates are 0.65 and 0.35
    r = m07.score_test_proportions_2indep(1, 5, 4, 5, value=0.3)
    expected = -0.9 / math.sqrt(2 * 0.65 * 0.35 / 5 * 10 / 9)
    assert math.isclose(r.statistic, expected, rel_tol=1e-6), r.statistic


def test_unknown_alternative_raises():
    try:
        m07.score_test_proportions_2indep(5, 10, 4, 10, alternative='other')
    except ValueError:
        return
    assert False, 'no ValueError'
