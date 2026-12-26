"""Tests for m07: score test for p1 - p2 = delta (Miettinen-Nurminen, Farrington-Manning).

Reference values: restricted estimate found by bisection of the likelihood
equation, not with the closed form that the module uses.
"""
import math

import m07


def test_equal_proportions_use_the_pooled_estimate():
    r = m07.score_test_proportions_2indep(56, 70, 48, 80)
    p = 104 / 150
    var = p * (1 - p) * (1 / 70 + 1 / 80) * 150 / 149
    assert math.isclose(r.prop1_null, p) and math.isclose(r.prop2_null, p)
    assert math.isclose(r.variance, var)
    assert math.isclose(r[0], 0.2 / math.sqrt(var))
    assert math.isclose(r[1], 0.008258287929380763, rel_tol=1e-9)


def test_positive_difference():
    r = m07.score_test_proportions_2indep(56, 70, 48, 80, value=0.1)
    assert math.isclose(r.prop1_null, 0.7515478868205747, rel_tol=1e-9)
    assert math.isclose(r.prop2_null, 0.6515478868205747, rel_tol=1e-9)
    assert math.isclose(r.variance, 0.005542345309965882, rel_tol=1e-9)
    assert math.isclose(r[0], 1.343238743219786, rel_tol=1e-9)
    assert math.isclose(r[1], 0.17919468014929996, rel_tol=1e-9)


def test_negative_difference():
    r = m07.score_test_proportions_2indep(15, 50, 20, 60, value=-0.2)
    assert math.isclose(r.prop1_null, 0.22329902431241255, rel_tol=1e-9)
    assert math.isclose(r.prop2_null, 0.42329902431241256, rel_tol=1e-9)
    assert math.isclose(r[0], 1.910981089954531, rel_tol=1e-9)
    assert math.isclose(r[1], 0.05600701106124719, rel_tol=1e-9)


def test_without_correction():
    # Farrington-Manning, factor 1 instead of n/(n - 1)
    r = m07.score_test_proportions_2indep(7, 20, 1, 25, value=0.1, correction=False)
    assert math.isclose(r.variance, 0.012008075564370719, rel_tol=1e-9)
    assert math.isclose(r[0], 1.9163842312090473, rel_tol=1e-9)
    assert math.isclose(r[1], 0.05531620646471383, rel_tol=1e-9)


def test_one_sided_p_values():
    larger = m07.score_test_proportions_2indep(56, 70, 48, 80, value=0.1, alternative='larger')
    smaller = m07.score_test_proportions_2indep(56, 70, 48, 80, value=0.1, alternative='smaller')
    assert math.isclose(larger[1], 0.08959734007464998, rel_tol=1e-9)
    assert math.isclose(smaller[1], 1 - 0.08959734007464998, rel_tol=1e-9)


def test_restricted_estimates_solve_the_likelihood_equation():
    for x1, n1, x2, n2, d in ((12, 40, 9, 35, 0.2), (30, 45, 10, 50, 0.3), (5, 60, 14, 30, -0.4)):
        r = m07.score_test_proportions_2indep(x1, n1, x2, n2, value=d)
        p1, p2 = r.prop1_null, r.prop2_null
        assert 0 < p1 < 1 and 0 < p2 < 1
        assert math.isclose(p1 - p2, d, rel_tol=1e-9)
        score = x1 / p1 - (n1 - x1) / (1 - p1) + x2 / p2 - (n2 - x2) / (1 - p2)
        assert math.isclose(score, 0.0, abs_tol=1e-6)


def test_swapping_the_samples_flips_the_sign():
    a = m07.score_test_proportions_2indep(15, 50, 20, 60, value=-0.2)
    b = m07.score_test_proportions_2indep(20, 60, 15, 50, value=0.2)
    assert math.isclose(a[0], -b[0], rel_tol=1e-9)
    assert math.isclose(a[1], b[1], rel_tol=1e-9)


def test_symmetric_samples():
    # 2/14 against 12/14 with delta 0.5: by symmetry the restricted estimates
    # are 0.75 and 0.25
    r = m07.score_test_proportions_2indep(2, 14, 12, 14, value=0.5)
    var = 2 * 0.75 * 0.25 / 14 * 28 / 27
    assert math.isclose(r.prop1_null, 0.75, rel_tol=1e-9), r.prop1_null
    assert math.isclose(r[0], (-10 / 14 - 0.5) / math.sqrt(var), rel_tol=1e-9)
