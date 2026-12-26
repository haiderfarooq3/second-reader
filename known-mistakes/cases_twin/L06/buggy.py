# Test copy, not for real use: a function of scikit-bio (BSD-3-Clause), changed on 24 December 2026, see ORIGIN.md. The original: https://github.com/scikit-bio/scikit-bio
"""Chao1 species richness estimator and its confidence interval."""
import math


def osd(counts):
    """Return the observed species, singletons and doubletons of a count vector."""
    if any(c < 0 or c != int(c) for c in counts):
        raise ValueError("Counts must be non-negative integers.")
    return (
        sum(1 for c in counts if c > 0),
        sum(1 for c in counts if c == 1),
        sum(1 for c in counts if c == 2),
    )


def chao1(counts, bias_corrected=True):
    r"""Calculate Chao1 richness estimator.

    Uses the bias-corrected version unless ``bias_corrected`` is ``False``
    *and* there are both singletons and doubletons.

    Parameters
    ----------
    counts : list of int
        Vector of counts.
    bias_corrected : bool, optional
        Indicates whether or not to use the bias-corrected version of the
        equation. If ``False`` *and* there are both singletons and doubletons,
        the uncorrected version will be used. The biased-corrected version will
        be used otherwise.

    Returns
    -------
    float
        Computed Chao1 richness estimator.

    Notes
    -----
    The uncorrected version is defined as:

    .. math::

       chao1=S_{obs}+\frac{F_1^2}{2F_2}

    where :math:`F_1` and :math:`F_2` are the count of singletons and
    doubletons, respectively.

    The bias-corrected version is defined as:

    .. math::

       chao1=S_{obs}+\frac{F_1(F_1-1)}{2(F_2+1)}

    """
    o, s, d = osd(counts)

    if not bias_corrected and s and d:
        return o + s**2 / (d * 2)
    else:
        return o + s * (s - 1) / (2 * (d + 1))


def chao1_ci(counts, bias_corrected=True, zscore=1.96):
    """Calculate Chao1 confidence interval.

    Parameters
    ----------
    counts : list of int
        Vector of counts.
    bias_corrected : bool, optional
        Indicates whether or not to use the bias-corrected version of the
        equation. If ``False`` *and* there are both singletons and doubletons,
        the uncorrected version will be used. The biased-corrected version will
        be used otherwise.
    zscore : scalar, optional
        Score to use for confidence. Default of 1.96 is for a 95% confidence
        interval.

    Returns
    -------
    tuple
        Chao1 confidence interval as ``(lower_bound, upper_bound)``.

    Notes
    -----
    The implementation here is based on the equations in the EstimateS manual.
    Different equations are employed to calculate the Chao1 variance and
    confidence interval depending on `bias_corrected` and the presence/absence
    of singletons and/or doubletons.

    Specifically, the following EstimateS equations are used:

    1. No singletons, Equation 14.
    2. Singletons but no doubletons, Equations 7, 13.
    3. Singletons and doubletons, ``bias_corrected=True``, Equations 6, 13.
    4. Singletons and doubletons, ``bias_corrected=False``, Equations 5, 13.

    """
    o, s, d = osd(counts)
    if s:
        chao = chao1(counts, bias_corrected)
        chaovar = _chao1_var(counts, bias_corrected)
        return _chao_confidence_with_singletons(chao, o, chaovar, zscore)
    else:
        n = sum(counts)
        return _chao_confidence_no_singletons(n, o, zscore)


def _chao1_var(counts, bias_corrected=True):
    """Calculate Chao1 variance using decision rules in EstimateS."""
    o, s, d = osd(counts)
    if not d:
        c = chao1(counts, bias_corrected)
        return _chao1_var_no_doubletons(s, c)
    if bias_corrected:
        return _chao1_var_bias_corrected(s, d)
    else:
        return _chao1_var_uncorrected(s, d)


def _chao1_var_uncorrected(singles, doubles):
    """Calculate Chao1 variance without correction.

    From EstimateS manual, equation 5.

    """
    r = singles / doubles
    return doubles * (0.5 * r**2 + r**3 + 0.25 * r**4)


def _chao1_var_bias_corrected(s, d):
    """Calculate Chao1 variance with bias correction.

    `s` is the number of singletons and `d` is the number of doubletons.

    From EstimateS manual, equation 6.

    """
    return (
        s * (s - 1) / (2 * (d + 1))
        + (s * (2 * s - 1) ** 2) / (4 * (d + 1) ** 2)
        + (s**2 * d * (s - 1) ** 2) / (4 * (d + 1) ** 3)
    )


def _chao1_var_no_doubletons(s, chao1):
    """Calculate Chao1 variance in absence of doubletons.

    From EstimateS manual, equation 7.

    `s` is the number of singletons, and `chao1` is the estimate of the mean of
    Chao1 from the same dataset.

    """
    return s * (s - 1) / 2 + s * (2 * s - 1) ** 2 / 4 - s**4 / (4 * chao1)


def _chao_confidence_with_singletons(chao, observed, var_chao, zscore=1.96):
    """Calculate confidence bounds for Chao1 or Chao2.

    Uses Eq. 13 of EstimateS manual.

    `zscore` is the score to use for confidence. The default of 1.96 is for 95%
    confidence.

    """
    T = chao - observed
    # if no diff between chao and observed, CI is just point estimate of
    # observed
    if T == 0:
        return observed, observed
    K = math.exp(abs(zscore) * math.sqrt(math.log(1 + (var_chao / T**2))))
    return observed + T / K, observed + T * K


def _chao_confidence_no_singletons(n, s, zscore=1.96):
    """Calculate confidence bounds for Chao1/Chao2 in absence of singletons.

    Uses Eq. 14 of EstimateS manual.

    `n` is the number of individuals and `s` is the number of observed taxa.

    """
    P = math.exp(-n / s)
    return (
        max(s, s / (1 - P) - zscore * math.sqrt((s * P / (1 - P)))),
        s / (1 - P) + zscore * math.sqrt(s * P / (1 - P)),
    )
