import math
import m07


def test_equal_proportions_null():
    # pooled p = 8/68, variance p(1-p)(2/34) * 68/67
    p = 8 / 68
    var = p * (1 - p) * (2 / 34) * 68 / 67
    r = m07.score_test_proportions_2indep(7, 34, 1, 34)
    assert math.isclose(r.variance, var)
    assert math.isclose(r.statistic, (6 / 34) / math.sqrt(var))
    assert math.isclose(r.pvalue, 0.0249839, abs_tol=1e-6)
    assert math.isclose(r.prop1_null, p) and math.isclose(r.prop2_null, p)


def test_without_correction_is_the_pooled_z_test():
    # squared statistic is the Pearson chi-square of the 2x2 table
    z, _ = m07.score_test_proportions_2indep(7, 34, 1, 34, correction=False, return_results=False)
    chi2 = 68 * (7 * 33 - 27 * 1) ** 2 / (34 * 34 * 8 * 60)
    assert math.isclose(z ** 2, chi2)


def test_constrained_estimate_maximises_the_likelihood():
    r = m07.score_test_proportions_2indep(7, 34, 1, 34, value=0.1)
    p0, p1 = r.prop2_null, r.prop1_null
    assert math.isclose(p1 - p0, 0.1)
    # the derivative of the log likelihood is zero there
    score = 7 / p1 - 27 / (1 - p1) + 1 / p0 - 33 / (1 - p0)
    assert math.isclose(score, 0.0, abs_tol=1e-8)
    assert math.isclose(p0, 0.0502109, abs_tol=1e-6)


def test_nonzero_difference_statistic():
    # p0 was checked with a direct numerical maximisation of the likelihood
    r = m07.score_test_proportions_2indep(7, 34, 1, 34, value=0.1)
    p0 = 0.05021089381838417
    p1 = p0 + 0.1
    var = (p1 * (1 - p1) / 34 + p0 * (1 - p0) / 34) * 68 / 67
    z = (6 / 34 - 0.1) / math.sqrt(var)
    assert math.isclose(r.statistic, z, rel_tol=1e-9)
    assert math.isclose(r.pvalue, math.erfc(z / math.sqrt(2)), rel_tol=1e-9)


def test_null_equal_to_the_observed_difference():
    # 0.8 - 0.6 = 0.2
    r = m07.score_test_proportions_2indep(56, 70, 48, 80, value=0.2)
    assert math.isclose(r.statistic, 0.0, abs_tol=1e-9)
    assert math.isclose(r.pvalue, 1.0)
    assert math.isclose(r.prop1_null, 0.8) and math.isclose(r.prop2_null, 0.6)


def test_one_sided_p_values():
    larger = m07.score_test_proportions_2indep(7, 34, 1, 34, alternative='larger').pvalue
    smaller = m07.score_test_proportions_2indep(7, 34, 1, 34, alternative='smaller').pvalue
    both = m07.score_test_proportions_2indep(7, 34, 1, 34).pvalue
    assert math.isclose(larger, both / 2)
    assert math.isclose(larger + smaller, 1.0)


def test_swapping_samples_flips_the_sign():
    a = m07.score_test_proportions_2indep(15, 50, 25, 60, value=-0.05)
    b = m07.score_test_proportions_2indep(25, 60, 15, 50, value=0.05)
    assert math.isclose(a.statistic, -b.statistic)
    assert math.isclose(a.pvalue, b.pvalue)


def test_invalid_alternative_raises():
    try:
        m07.score_test_proportions_2indep(7, 34, 1, 34, alternative='other')
    except ValueError:
        return
    assert False
