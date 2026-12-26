"""Tests for m07. Reference values: the restricted estimates were found by solving the
likelihood equation in m07.md by bisection, without the closed form."""
import math

import m07


def test_zero_difference_uses_pooled_proportion():
    r = m07.score_test_proportions_2indep(56, 70, 48, 80)
    p = 104 / 150
    var = 150 / 149 * p * (1 - p) * (1 / 70 + 1 / 80)
    assert math.isclose(r.prop1_null, p) and math.isclose(r.prop2_null, p)
    assert math.isclose(r.variance, var)
    assert math.isclose(r[0], 0.2 / math.sqrt(var))
    assert math.isclose(r[1], 0.008258287929380763, rel_tol=1e-9)


def test_correction_factor():
    a = m07.score_test_proportions_2indep(56, 70, 48, 80, value=0.1)
    b = m07.score_test_proportions_2indep(56, 70, 48, 80, value=0.1, correction=False)
    assert math.isclose(a.variance / b.variance, 150 / 149)


def test_one_sided_p_values():
    two = m07.score_test_proportions_2indep(56, 70, 48, 80)
    larger = m07.score_test_proportions_2indep(56, 70, 48, 80, alternative='larger')
    smaller = m07.score_test_proportions_2indep(56, 70, 48, 80, alternative='smaller')
    assert math.isclose(larger[1], two[1] / 2)
    assert math.isclose(larger[1] + smaller[1], 1.0)


def test_restricted_estimates_nonzero_difference():
    r = m07.score_test_proportions_2indep(56, 70, 48, 80, value=0.1)
    assert math.isclose(r.prop1_null - r.prop2_null, 0.1)
    assert math.isclose(r.prop1_null, 0.7515478868205747, rel_tol=1e-8)


def test_restricted_estimates_solve_likelihood_equation():
    r = m07.score_test_proportions_2indep(15, 50, 20, 40, value=-0.1)
    p1, p2 = r.prop1_null, r.prop2_null
    score = 15 / p1 - 35 / (1 - p1) + 20 / p2 - 20 / (1 - p2)
    assert math.isclose(p1 - p2, -0.1)
    assert abs(score) < 1e-6


def test_statistic_nonzero_difference():
    r = m07.score_test_proportions_2indep(56, 70, 48, 80, value=0.1)
    assert math.isclose(r.variance, 0.005542345309965882, rel_tol=1e-8)
    assert math.isclose(r[0], 1.343238743219786, rel_tol=1e-8)


def test_p_value_at_95_percent_limits():
    # 0.0528 and 0.3382 are the 95% score limits for 56/70 and 48/80 (to 4 decimals),
    # so the two-sided p-value there is 0.05
    for value in (0.0528, 0.3382):
        r = m07.score_test_proportions_2indep(56, 70, 48, 80, value=value)
        assert math.isclose(r[1], 0.05, abs_tol=1e-4)


def test_swapping_samples_changes_only_the_sign():
    a = m07.score_test_proportions_2indep(9, 10, 3, 10, value=0.3)
    b = m07.score_test_proportions_2indep(3, 10, 9, 10, value=-0.3)
    assert math.isclose(a[0], -b[0], rel_tol=1e-8)
    assert math.isclose(a[1], b[1], rel_tol=1e-8)
