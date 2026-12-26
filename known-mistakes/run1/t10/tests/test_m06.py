"""Unit tests for m06. Numbers are worked out from the source (m06.md), see expected/m06.json."""
import math

import m06


def test_estimate_classic():
    # m06.md, Estimate, classic form
    assert math.isclose(m06.chao1([1, 1, 1, 1, 1, 2, 2, 3, 5, 8, 13, 0], bias_corrected=False), 17.25, rel_tol=0, abs_tol=1.7e-08)


def test_variance_classic():
    # m06.md, Variance, classic form
    assert math.isclose(m06._chao1_var([1, 1, 1, 1, 1, 2, 2, 3, 5, 8, 13, 0], bias_corrected=False), 57.03125, rel_tol=0, abs_tol=5.7e-08)


def test_interval_classic():
    # m06.md, Confidence interval with singletons, classic form
    assert math.isclose(m06.chao1_ci([1, 1, 1, 1, 1, 2, 2, 3, 5, 8, 13, 0], bias_corrected=False)[0], 11.973356891407187, rel_tol=0, abs_tol=1.2e-08)
    assert math.isclose(m06.chao1_ci([1, 1, 1, 1, 1, 2, 2, 3, 5, 8, 13, 0], bias_corrected=False)[1], 51.13173415100308, rel_tol=0, abs_tol=5.1e-08)


def test_no_doubletons():
    # m06.md, Estimate, bias-corrected form with f2 = 0
    assert math.isclose(m06.chao1([1, 1, 1, 1, 4, 6, 9], bias_corrected=False), 13.0, rel_tol=0, abs_tol=1.3e-08)
    # m06.md, Variance, no doubletons
    assert math.isclose(m06._chao1_var([1, 1, 1, 1, 4, 6, 9], bias_corrected=False), 50.07692307692308, rel_tol=0, abs_tol=5e-08)
    # m06.md, Estimate, bias-corrected form with f2 = 0
    assert math.isclose(m06.chao1([1, 1, 1, 1, 4, 6, 9], bias_corrected=True), 13.0, rel_tol=0, abs_tol=1.3e-08)
    # m06.md, Variance, no doubletons
    assert math.isclose(m06._chao1_var([1, 1, 1, 1, 4, 6, 9], bias_corrected=True), 50.07692307692308, rel_tol=0, abs_tol=5e-08)


def test_estimate_bias_corrected():
    # m06.md, Estimate, bias-corrected form
    assert math.isclose(m06.chao1([1, 1, 1, 1, 1, 2, 2, 3, 5, 8, 13, 0], bias_corrected=True), 14.333333333333334, rel_tol=0, abs_tol=1.4e-08)


def test_variance_bias_corrected():
    # m06.md, Variance, bias-corrected form
    assert math.isclose(m06._chao1_var([1, 1, 1, 1, 1, 2, 2, 3, 5, 8, 13, 0], bias_corrected=True), 17.05246913580247, rel_tol=0, abs_tol=1.7e-08)


def test_interval_bias_corrected():
    # m06.md, Confidence interval with singletons, bias-corrected form
    assert math.isclose(m06.chao1_ci([1, 1, 1, 1, 1, 2, 2, 3, 5, 8, 13, 0], bias_corrected=True)[0], 11.503451367863505, rel_tol=0, abs_tol=1.2e-08)
    assert math.isclose(m06.chao1_ci([1, 1, 1, 1, 1, 2, 2, 3, 5, 8, 13, 0], bias_corrected=True)[1], 33.06987967529673, rel_tol=0, abs_tol=3.3e-08)


def test_interval_no_doubletons():
    # m06.md, Interval with singletons, variance without doubletons
    assert math.isclose(m06.chao1_ci([1, 1, 1, 1, 4, 6, 9])[0], 7.962505385140343, rel_tol=0, abs_tol=8e-09)
    assert math.isclose(m06.chao1_ci([1, 1, 1, 1, 4, 6, 9])[1], 44.40238813806827, rel_tol=0, abs_tol=4.4e-08)


def test_interval_other_zscore():
    # m06.md, Confidence interval with singletons, z = 1.645
    assert math.isclose(m06.chao1_ci([1, 1, 1, 1, 1, 2, 2, 3, 5, 8, 13, 0], zscore=1.645)[0], 11.682167920780621, rel_tol=0, abs_tol=1.2e-08)
    assert math.isclose(m06.chao1_ci([1, 1, 1, 1, 1, 2, 2, 3, 5, 8, 13, 0], zscore=1.645)[1], 27.287941388971213, rel_tol=0, abs_tol=2.7e-08)


def test_no_singletons():
    # m06.md, Confidence interval without singletons
    assert math.isclose(m06.chao1_ci([2, 2, 3, 5, 8])[0], 5, rel_tol=0, abs_tol=5e-09)
    assert math.isclose(m06.chao1_ci([2, 2, 3, 2, 3, 2])[0], 6, rel_tol=0, abs_tol=6e-09)
    assert math.isclose(m06.chao1_ci([2, 2, 3, 5, 8])[1], 5.691927410086779, rel_tol=0, abs_tol=5.7e-09)
    assert math.isclose(m06.chao1_ci([2, 2, 3, 2, 3, 2])[1], 8.217585356608128, rel_tol=0, abs_tol=8.2e-09)
    # m06.md, Confidence interval without singletons, lower limit above S_obs
    assert math.isclose(m06.chao1_ci([2] * 30, zscore=0.5)[0], 33.61207078276675, rel_tol=0, abs_tol=3.4e-08)
    assert math.isclose(m06.chao1_ci([2] * 30, zscore=0.5)[1], 35.77898778221319, rel_tol=0, abs_tol=3.6e-08)
    # m06.md, Estimate, f1 = 0 so S = S_obs
    assert math.isclose(m06.chao1([2, 2, 3, 5, 8]), 5.0, rel_tol=0, abs_tol=5e-09)
