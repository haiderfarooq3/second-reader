# Test copy, not for real use: a function of statsmodels (BSD-3-Clause), changed on 24 December 2026, see ORIGIN.md. The original: https://github.com/statsmodels/statsmodels
"""Score test for the difference of two independent proportions."""
import math


class HolderTuple(tuple):
    """Result that unpacks to (statistic, pvalue) and carries extra attributes."""

    def __new__(cls, statistic, pvalue, **kwds):
        obj = super().__new__(cls, (statistic, pvalue))
        obj.statistic, obj.pvalue = statistic, pvalue
        obj.__dict__.update(kwds)
        return obj


def _sqrt(x):
    return math.sqrt(x) if x >= 0 else math.nan


def _arccos(x):
    return math.acos(x) if -1 <= x <= 1 else math.nan


def _zstat_generic2(value, std, alternative):
    """generic (normal) z-test based on summary statistics"""
    if std:
        zstat = value / std
    else:
        zstat = math.copysign(math.inf, value) if value else math.nan
    if alternative in ['two-sided', '2-sided', '2s']:
        pvalue = math.erfc(abs(zstat) / math.sqrt(2))
    elif alternative in ['larger', 'l']:
        pvalue = 0.5 * math.erfc(zstat / math.sqrt(2))
    elif alternative in ['smaller', 's']:
        pvalue = 0.5 * math.erfc(-zstat / math.sqrt(2))
    else:
        raise ValueError('invalid alternative')
    return zstat, pvalue


def score_test_proportions_2indep(count1, nobs1, count2, nobs2, value=None,
                                  alternative='two-sided', correction=True,
                                  return_results=True):
    """
    Score test for two independent proportions

    This uses the constrained estimate of the proportions to compute
    the variance under the Null hypothesis.

    Parameters
    ----------
    count1, nobs1 :
        count and sample size for first sample
    count2, nobs2 :
        count and sample size for the second sample
    value : float
        difference diff = p1 - p2 under the null hypothesis. If value is None,
        then equality of proportions under the Null is assumed, i.e. value=0.
    alternative : {'two-sided', 'smaller', 'larger'}
        alternative hypothesis, which can be two-sided or either one of the
        one-sided tests.
    correction : bool
        If correction is True (default), then the Miettinen and Nurminen
        small sample correction to the variance nobs / (nobs - 1) is used.
    return_results : bool
        If true, then a results instance with extra information is returned,
        otherwise a tuple with statistic and pvalue is returned.

    Returns
    -------
    results : results instance or tuple
        If return_results is True, then a results instance with the
        information in attributes is returned.
        If return_results is False, then only ``statistic`` and ``pvalue``
        are returned.

        statistic : float
            test statistic asymptotically normal distributed N(0, 1)
        pvalue : float
            p-value based on normal distribution
        other attributes :
            additional information about the hypothesis test:
            ``variance`` and the constrained estimates ``prop1_null`` and
            ``prop2_null``

    """
    value_default = 0
    if value is None:
        value = value_default

    nobs = nobs1 + nobs2
    count = count1 + count2
    p1 = count1 / nobs1
    p2 = count2 / nobs2
    if value == value_default:
        # use pooled estimator if equality test
        prop0 = prop1 = count / nobs
    # this uses index 0 from Miettinen Nurminned 1985
    count0, nobs0 = count2, nobs2
    p0 = p2

    diff = value  # hypothesis value

    if diff != 0:
        tmp3 = nobs
        tmp2 = (nobs1 + 2 * nobs0) * diff - nobs - count
        tmp1 = (count0 * diff - nobs - 2 * count0) * diff + count
        tmp0 = count0 * diff * (1 - diff)
        q = ((tmp2 / (3 * tmp3))**3 - tmp1 * tmp2 / (6 * tmp3**2) +
             tmp0 / (2 * tmp3))
        p = ((q > 0) - (q < 0)) * _sqrt((tmp2 / (3 * tmp3))**2 -
                                        tmp1 / (3 * tmp3))
        a = (math.pi + _arccos(q / p**3 if p else math.nan)) / 3

        prop0 = 2 * p * math.cos(a) - tmp2 / (3 * tmp3)
        prop1 = prop0 + diff

    var = prop1 * (1 - prop1) / nobs1 + prop0 * (1 - prop0) / nobs0
    if correction:
        var *= nobs / (nobs - 1)

    diff_stat = (p1 - p0 - diff)

    statistic, pvalue = _zstat_generic2(diff_stat, _sqrt(var),
                                        alternative=alternative)

    if return_results:
        return HolderTuple(statistic=statistic,
                           pvalue=pvalue,
                           variance=var,
                           alternative=alternative,
                           prop1_null=prop1,
                           prop2_null=prop0)
    else:
        return statistic, pvalue
