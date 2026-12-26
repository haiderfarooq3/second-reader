import math
from statistics import NormalDist
import m07


def _constrained_mle(c1, n1, c2, n2, diff):
    # p2 that maximises the likelihood under p1 = p2 + diff, by ternary search
    def loglik(p2):
        p1 = p2 + diff
        return (c1 * math.log(p1) + (n1 - c1) * math.log(1 - p1)
                + c2 * math.log(p2) + (n2 - c2) * math.log(1 - p2))
    lo, hi = max(0.0, -diff) + 1e-12, min(1.0, 1.0 - diff) - 1e-12
    for _ in range(200):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        if loglik(a) < loglik(b):
            lo = a
        else:
            hi = b
    return (lo + hi) / 2


def test_equal_proportions_null():
    # pooled p = 0.25, var = 0.25*0.75*(2/50) * 100/99
    r = m07.score_test_proportions_2indep(15, 50, 10, 50)
    z = 0.1 / math.sqrt(0.0075 * 100 / 99)
    assert math.isclose(r.statistic, z)
    assert math.isclose(r.pvalue, 2 * (1 - NormalDist().cdf(z)), rel_tol=1e-9)
    assert math.isclose(r.prop1_null, 0.25) and math.isclose(r.prop2_null, 0.25)


def test_without_correction():
    z, p = m07.score_test_proportions_2indep(15, 50, 10, 50, correction=False,
                                             return_results=False)
    assert math.isclose(z, 0.1 / math.sqrt(0.0075))
    assert math.isclose(p, 2 * (1 - NormalDist().cdf(z)), rel_tol=1e-9)


def test_one_sided_pvalues():
    z, p_up = m07.score_test_proportions_2indep(15, 50, 10, 50, alternative='larger',
                                                return_results=False)
    _, p_down = m07.score_test_proportions_2indep(15, 50, 10, 50, alternative='smaller',
                                                  return_results=False)
    assert math.isclose(p_up, 1 - NormalDist().cdf(z), rel_tol=1e-9)
    assert math.isclose(p_up + p_down, 1.0)
    assert p_up < 0.5


def test_swapping_samples_flips_the_sign():
    a = m07.score_test_proportions_2indep(15, 50, 10, 40)
    b = m07.score_test_proportions_2indep(10, 40, 15, 50)
    assert math.isclose(a.statistic, -b.statistic)
    assert math.isclose(a.pvalue, b.pvalue)


def test_null_difference_equal_to_observed_difference():
    # the observed proportions 0.5 and 0.3 already satisfy the null, so they are the estimate
    r = m07.score_test_proportions_2indep(25, 50, 15, 50, value=0.2)
    assert math.isclose(r.statistic, 0.0, abs_tol=1e-9)
    assert math.isclose(r.prop2_null, 0.3, rel_tol=1e-9), r.prop2_null
    assert math.isclose(r.prop1_null, 0.5, rel_tol=1e-9), r.prop1_null


def test_nonzero_null_uses_constrained_maximum_likelihood():
    for c1, n1, c2, n2, d in ((15, 50, 10, 50, 0.2), (30, 60, 12, 40, -0.1)):
        r = m07.score_test_proportions_2indep(c1, n1, c2, n2, value=d)
        p2 = _constrained_mle(c1, n1, c2, n2, d)
        p1 = p2 + d
        n = n1 + n2
        var = (p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2) * n / (n - 1)
        z = (c1 / n1 - c2 / n2 - d) / math.sqrt(var)
        assert math.isclose(r.prop2_null, p2, abs_tol=1e-6), (r.prop2_null, p2)
        assert math.isclose(r.statistic, z, rel_tol=1e-5), (r.statistic, z)


def test_invalid_alternative():
    try:
        m07.score_test_proportions_2indep(15, 50, 10, 50, alternative='other')
    except ValueError:
        return
    assert False, 'no ValueError'
