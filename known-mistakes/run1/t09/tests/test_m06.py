"""Tests for m06 (Chao1 richness and confidence interval)."""
import math

import m06


def test_osd_counts_observed_singletons_doubletons():
    assert m06.osd([0, 1, 1, 4, 2, 5, 2, 4, 1, 2]) == (9, 3, 3)


def test_chao1_bias_corrected():
    # 9 + 3*2 / (2*4)
    assert math.isclose(m06.chao1([0, 1, 1, 4, 2, 5, 2, 4, 1, 2]), 9.75)


def test_chao1_uncorrected():
    # 9 + 3^2 / (2*3)
    assert math.isclose(m06.chao1([0, 1, 1, 4, 2, 5, 2, 4, 1, 2], False), 10.5)


def test_chao1_without_singletons_or_doubletons():
    assert math.isclose(m06.chao1([2, 2, 3, 5]), 4.0)
    # no doubletons: the bias-corrected form is used either way, 4 + 3*2/2
    assert math.isclose(m06.chao1([1, 1, 1, 5], False), 7.0)


def test_ci_bias_corrected():
    # var = 6/8 + 3*25/(4*16) + 9*3*4/(4*256) = 2.02734375, T = 0.75
    k = math.exp(1.96 * math.sqrt(math.log(1 + 2.02734375 / 0.75**2)))
    lo, hi = m06.chao1_ci([0, 1, 1, 4, 2, 5, 2, 4, 1, 2])
    assert math.isclose(lo, 9 + 0.75 / k)
    assert math.isclose(hi, 9 + 0.75 * k)


def test_ci_uncorrected():
    # Chao (1987): var = F2 * (r^2/2 + r^3 + r^4/4), r = F1/F2.
    # Here F1 = F2 = 3, so var = 3 * 1.75 = 5.25, and T = 1.5.
    # FAILS on the present code, which has 0.24 instead of 0.25.
    k = math.exp(1.96 * math.sqrt(math.log(1 + 5.25 / 1.5**2)))
    lo, hi = m06.chao1_ci([0, 1, 1, 4, 2, 5, 2, 4, 1, 2], bias_corrected=False)
    assert math.isclose(lo, 9 + 1.5 / k), lo
    assert math.isclose(hi, 9 + 1.5 * k), hi


def test_ci_singletons_without_doubletons():
    # F1 = 3, chao1 = 7: var = 3 + 3*25/4 - 81/28, T = 3
    var = 3 + 18.75 - 81 / 28
    k = math.exp(1.96 * math.sqrt(math.log(1 + var / 9)))
    lo, hi = m06.chao1_ci([1, 1, 1, 5])
    assert math.isclose(lo, 4 + 3 / k)
    assert math.isclose(hi, 4 + 3 * k)


def test_ci_without_singletons_centre_and_lower_limit():
    # n = 12, s = 4: centre is 4 / (1 - e^-3); the lower limit is never below s
    lo, hi = m06.chao1_ci([2, 2, 3, 5], zscore=0)
    assert math.isclose(lo, 4 / (1 - math.exp(-3)))
    assert math.isclose(hi, lo)
    lo, hi = m06.chao1_ci([2, 2, 3, 5])
    assert lo == 4 and hi > 4 / (1 - math.exp(-3))


def test_ci_is_a_point_when_nothing_is_missing():
    # one singleton: the estimate equals the observed richness
    assert m06.chao1_ci([1, 2, 5]) == (3, 3)


def test_negative_or_fractional_counts_are_rejected():
    for bad in ([1, -1], [1.5, 2]):
        try:
            m06.chao1(bad)
        except ValueError:
            continue
        assert False, bad
