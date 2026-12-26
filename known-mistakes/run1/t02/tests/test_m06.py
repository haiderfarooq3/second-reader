"""Tests for m06. Expected values worked out by hand from Chao's formulas."""
import math

import m06


def test_osd():
    assert m06.osd([0, 1, 1, 2, 5, 0, 2, 1]) == (6, 3, 2)


def test_chao1_bias_corrected():
    # Sobs 6, F1 3, F2 2: 6 + 3*2 / (2*3) = 7
    assert math.isclose(m06.chao1([0, 1, 1, 2, 5, 0, 2, 1]), 7.0)


def test_chao1_uncorrected():
    # 6 + 9 / 4
    assert math.isclose(m06.chao1([0, 1, 1, 2, 5, 0, 2, 1], bias_corrected=False), 8.25)


def test_chao1_without_doubletons_uses_corrected_form():
    # Sobs 4, F1 3, F2 0: 4 + 3*2/2 = 7 in both modes
    assert math.isclose(m06.chao1([1, 1, 1, 6]), 7.0)
    assert math.isclose(m06.chao1([1, 1, 1, 6], bias_corrected=False), 7.0)


def test_ci_bias_corrected():
    # T = 1, var = 6/6 + 3*25/36 + 9*2*4/(4*81) = 1 + 25/12 + 2/9
    lo, hi = m06.chao1_ci([1, 1, 1, 2, 2, 5])
    k = math.exp(1.96 * math.sqrt(math.log(1 + 1 + 25 / 12 + 2 / 9)))
    assert math.isclose(lo, 6 + 1 / k)
    assert math.isclose(hi, 6 + k)


def test_ci_uncorrected():
    # F1 = 4, F2 = 2, r = 2: var = F2 (r^2/2 + r^3 + r^4/4) = 2 * (2 + 8 + 4) = 28
    # Sobs = 7, T = 16/4 = 4
    lo, hi = m06.chao1_ci([1, 1, 1, 1, 2, 2, 5], bias_corrected=False)
    k = math.exp(1.96 * math.sqrt(math.log(1 + 28 / 16)))
    assert math.isclose(lo, 7 + 4 / k)
    assert math.isclose(hi, 7 + 4 * k)


def test_ci_without_doubletons():
    # Sobs 4, F1 3, chao 7, T 3: var = 3 + 3*25/4 - 81/28
    lo, hi = m06.chao1_ci([1, 1, 1, 6])
    k = math.exp(1.96 * math.sqrt(math.log(1 + (3 + 75 / 4 - 81 / 28) / 9)))
    assert math.isclose(lo, 4 + 3 / k)
    assert math.isclose(hi, 4 + 3 * k)


def test_ci_without_singletons_is_centred_on_estimate():
    # 40 taxa seen twice: P = exp(-2), centre 40 / (1 - P).
    # The width is not pinned here, see report.md.
    lo, hi = m06.chao1_ci([2] * 40)
    assert math.isclose((lo + hi) / 2, 40 / (1 - math.exp(-2)))
    assert 40 < lo < hi


def test_ci_without_singletons_not_below_observed():
    lo, hi = m06.chao1_ci([2, 3, 4])
    assert lo == 3
    assert hi > 3


def test_negative_counts_are_rejected():
    try:
        m06.chao1([1, -2, 3])
    except ValueError:
        return
    assert False, "ValueError expected"
