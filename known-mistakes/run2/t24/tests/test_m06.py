"""Tests for m06: Chao1 richness and its confidence interval."""
import math

import m06


def test_osd():
    assert m06.osd([0, 1, 1, 2, 5, 0, 2, 1]) == (6, 3, 2)


def test_chao1_bias_corrected():
    # S=8, F1=4, F2=2: 8 + 4*3/(2*3)
    assert math.isclose(m06.chao1([1, 1, 1, 1, 2, 2, 3, 5]), 10.0)


def test_chao1_uncorrected():
    # 8 + 4^2/(2*2)
    assert math.isclose(m06.chao1([1, 1, 1, 1, 2, 2, 3, 5], bias_corrected=False), 12.0)


def test_chao1_uncorrected_needs_doubletons():
    # no doubletons, so the corrected version is used: 4 + 3*2/2
    assert math.isclose(m06.chao1([1, 1, 1, 4], bias_corrected=False), 7.0)
    assert m06.chao1([3, 4, 5]) == 3


def test_ci_bias_corrected():
    # variance 2 + 49/9 + 8/9 = 25/3, T = 2
    k = math.exp(1.96 * math.sqrt(math.log(1 + (25 / 3) / 4)))
    low, high = m06.chao1_ci([1, 1, 1, 1, 2, 2, 3, 5])
    assert math.isclose(low, 8 + 2 / k)
    assert math.isclose(high, 8 + 2 * k)


def test_ci_uncorrected():
    # F1/F2 = 2: variance 2*(2 + 8 + 4) = 28, T = 4
    k = math.exp(1.96 * math.sqrt(math.log(1 + 28 / 16)))
    low, high = m06.chao1_ci([1, 1, 1, 1, 2, 2, 3, 5], bias_corrected=False)
    assert math.isclose(low, 8 + 4 / k)
    assert math.isclose(high, 8 + 4 * k)


def test_ci_without_doubletons():
    # F1=3, chao1=7: variance 3 + 75/4 - 81/28, T = 3
    k = math.exp(1.96 * math.sqrt(math.log(1 + (3 + 75 / 4 - 81 / 28) / 9)))
    low, high = m06.chao1_ci([1, 1, 1, 4])
    assert math.isclose(low, 4 + 3 / k)
    assert math.isclose(high, 4 + 3 * k)


def test_ci_single_singleton_is_a_point():
    assert m06.chao1_ci([1, 3, 4]) == (3, 3)


def test_ci_without_singletons_centre():
    # zscore 0 leaves S/(1 - exp(-n/S)), n=9, S=4. The width is not tested, see report.md.
    low, high = m06.chao1_ci([2, 2, 2, 3], zscore=0)
    expected = 4 / (1 - math.exp(-2.25))
    assert math.isclose(low, expected)
    assert math.isclose(high, expected)


def test_bad_counts_raise():
    for counts in ([1, -1], [1.5, 2]):
        try:
            m06.chao1(counts)
        except ValueError:
            continue
        assert False, counts
