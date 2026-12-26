"""Unit tests for m07. Numbers are worked out from the source (m07.md), see expected/m07.json."""
import math

import m07


def test_positive_difference():
    r = m07.score_test_proportions_2indep(56, 70, 48, 80, value=0.1, alternative='two-sided', correction=True)
    # m07.md, Test statistic T(delta) with factor n/(n-1)
    assert math.isclose(r[0], 1.343238743219786, rel_tol=0, abs_tol=1.3e-07)
    # m07.md, Symbols: T compared with the standard normal distribution, two-sided
    assert math.isclose(r[1], 0.17919468014929996, rel_tol=0, abs_tol=1.8e-08)
    # m07.md, Var(delta) with factor n/(n-1)
    assert math.isclose(r.variance, 0.005542345309965883, rel_tol=0, abs_tol=5.5e-10)
    # m07.md, Restricted estimates, p1t
    assert math.isclose(r.prop1_null, 0.7515478868205745, rel_tol=0, abs_tol=7.5e-08)
    # m07.md, Restricted estimates, p2t = p1t - delta
    assert math.isclose(r.prop2_null, 0.6515478868205745, rel_tol=0, abs_tol=6.5e-08)


def test_negative_difference():
    r = m07.score_test_proportions_2indep(15, 50, 30, 60, value=-0.05, alternative='two-sided', correction=True)
    # m07.md, Test statistic T(delta) with factor n/(n-1)
    assert math.isclose(r[0], -1.591765577309432, rel_tol=0, abs_tol=1.6e-07)
    # m07.md, Symbols: T compared with the standard normal distribution, two-sided
    assert math.isclose(r[1], 0.11143738735589678, rel_tol=0, abs_tol=1.1e-08)
    # m07.md, Var(delta) with factor n/(n-1)
    assert math.isclose(r.variance, 0.008880231770263388, rel_tol=0, abs_tol=8.9e-10)
    # m07.md, Restricted estimates, p1t
    assert math.isclose(r.prop1_null, 0.380351437266257, rel_tol=0, abs_tol=3.8e-08)
    # m07.md, Restricted estimates, p2t = p1t - delta
    assert math.isclose(r.prop2_null, 0.43035143726625696, rel_tol=0, abs_tol=4.3e-08)


def test_no_correction():
    r = m07.score_test_proportions_2indep(56, 70, 48, 80, value=0.1, alternative='two-sided', correction=False)
    # m07.md, Test statistic T(delta) without the factor
    assert math.isclose(r[0], 1.3477387181134244, rel_tol=0, abs_tol=1.3e-07)
    # m07.md, Symbols: T compared with the standard normal distribution, two-sided
    assert math.isclose(r[1], 0.17774243434836726, rel_tol=0, abs_tol=1.8e-08)
    # m07.md, Var(delta) without the factor
    assert math.isclose(r.variance, 0.005505396341232777, rel_tol=0, abs_tol=5.5e-10)
    # m07.md, Restricted estimates, p1t
    assert math.isclose(r.prop1_null, 0.7515478868205745, rel_tol=0, abs_tol=7.5e-08)
    # m07.md, Restricted estimates, p2t = p1t - delta
    assert math.isclose(r.prop2_null, 0.6515478868205745, rel_tol=0, abs_tol=6.5e-08)


def test_zero_difference():
    r = m07.score_test_proportions_2indep(20, 60, 35, 75, value=0.0, alternative='two-sided', correction=True)
    # m07.md, Test statistic T(delta) with factor n/(n-1)
    assert math.isclose(r[0], -1.5608855295516189, rel_tol=0, abs_tol=1.6e-07)
    # m07.md, Symbols: T compared with the standard normal distribution, two-sided
    assert math.isclose(r[1], 0.11855076213841036, rel_tol=0, abs_tol=1.2e-08)
    # m07.md, Var(delta) with factor n/(n-1)
    assert math.isclose(r.variance, 0.0072968490878938625, rel_tol=0, abs_tol=7.3e-10)
    # m07.md, Restricted estimates, delta = 0: pooled proportion
    assert math.isclose(r.prop1_null, 0.4074074074074074, rel_tol=0, abs_tol=4.1e-08)
    # m07.md, Restricted estimates, p2t = p1t - delta
    assert math.isclose(r.prop2_null, 0.4074074074074074, rel_tol=0, abs_tol=4.1e-08)
    r = m07.score_test_proportions_2indep(20, 60, 35, 75, value=0, alternative='two-sided', correction=False)
    # m07.md, Test statistic T(delta) without the factor
    assert math.isclose(r[0], -1.566698903601281, rel_tol=0, abs_tol=1.6e-07)
    # m07.md, Symbols: T compared with the standard normal distribution, two-sided
    assert math.isclose(r[1], 0.11718508719813797, rel_tol=0, abs_tol=1.2e-08)
    # m07.md, Var(delta) without the factor
    assert math.isclose(r.variance, 0.007242798353909464, rel_tol=0, abs_tol=7.2e-10)
    # m07.md, Restricted estimates, delta = 0: pooled proportion
    assert math.isclose(r.prop1_null, 0.4074074074074074, rel_tol=0, abs_tol=4.1e-08)
    # m07.md, Restricted estimates, p2t = p1t - delta
    assert math.isclose(r.prop2_null, 0.4074074074074074, rel_tol=0, abs_tol=4.1e-08)


def test_unequal_sizes():
    r = m07.score_test_proportions_2indep(9, 20, 40, 160, value=0.3, alternative='two-sided', correction=True)
    # m07.md, Test statistic T(delta) with factor n/(n-1)
    assert math.isclose(r[0], -0.8564090986519596, rel_tol=0, abs_tol=8.6e-08)
    # m07.md, Symbols: T compared with the standard normal distribution, two-sided
    assert math.isclose(r[1], 0.391771533681288, rel_tol=0, abs_tol=3.9e-08)
    # m07.md, Var(delta) with factor n/(n-1)
    assert math.isclose(r.variance, 0.013634444695107436, rel_tol=0, abs_tol=1.4e-09)
    # m07.md, Restricted estimates, p1t
    assert math.isclose(r.prop1_null, 0.5415549523848979, rel_tol=0, abs_tol=5.4e-08)
    # m07.md, Restricted estimates, p2t = p1t - delta
    assert math.isclose(r.prop2_null, 0.24155495238489794, rel_tol=0, abs_tol=2.4e-08)


def test_larger():
    r = m07.score_test_proportions_2indep(56, 70, 48, 80, value=0.1, alternative='larger', correction=True)
    # m07.md, Test statistic T(delta) with factor n/(n-1)
    assert math.isclose(r[0], 1.343238743219786, rel_tol=0, abs_tol=1.3e-07)
    # m07.md, Symbols: T compared with the standard normal distribution, larger
    assert math.isclose(r[1], 0.08959734007464998, rel_tol=0, abs_tol=9e-09)


def test_smaller():
    r = m07.score_test_proportions_2indep(56, 70, 48, 80, value=0.1, alternative='smaller', correction=True)
    # m07.md, Test statistic T(delta) with factor n/(n-1)
    assert math.isclose(r[0], 1.343238743219786, rel_tol=0, abs_tol=1.3e-07)
    # m07.md, Symbols: T compared with the standard normal distribution, smaller
    assert math.isclose(r[1], 0.91040265992535, rel_tol=0, abs_tol=9.1e-08)
    r = m07.score_test_proportions_2indep(15, 50, 30, 60, value=-0.05, alternative='smaller', correction=True)
    assert math.isclose(r[1], 0.05571869367794839, rel_tol=0, abs_tol=5.6e-09)


def test_small_samples():
    r = m07.score_test_proportions_2indep(7, 10, 2, 9, value=0.2, alternative='two-sided', correction=True)
    # m07.md, Test statistic T(delta) with factor n/(n-1)
    assert math.isclose(r[0], 1.205303588052186, rel_tol=0, abs_tol=1.2e-07)
    # m07.md, Symbols: T compared with the standard normal distribution, two-sided
    assert math.isclose(r[1], 0.22808612497774805, rel_tol=0, abs_tol=2.3e-08)
    # m07.md, Var(delta) with factor n/(n-1)
    assert math.isclose(r.variance, 0.05311315496670383, rel_tol=0, abs_tol=5.3e-09)
    # m07.md, Restricted estimates, p1t
    assert math.isclose(r.prop1_null, 0.5642682945606821, rel_tol=0, abs_tol=5.6e-08)
    # m07.md, Restricted estimates, p2t = p1t - delta
    assert math.isclose(r.prop2_null, 0.36426829456068205, rel_tol=0, abs_tol=3.6e-08)


def test_default_value():
    r = m07.score_test_proportions_2indep(20, 60, 35, 75)
    # m07.md, Test statistic, delta = 0 (None means 0), factor n/(n-1)
    assert math.isclose(r[0], -1.5608855295516189, rel_tol=0, abs_tol=1e-09)
    # m07.md, Two-sided p-value, standard normal
    assert math.isclose(r[1], 0.11855076213841036, rel_tol=0, abs_tol=1e-09)
