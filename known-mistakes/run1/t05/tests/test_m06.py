"""Tests for m06: Chao1 estimate, variance and confidence interval."""
import math

import m06


def test_bias_corrected_estimate():
    # S_obs 8, f1 4, f2 2: 8 + 4*3/(2*3)
    assert math.isclose(m06.chao1([1, 1, 1, 1, 2, 2, 5, 10]), 10.0)
    # species with count 0 are not observed
    assert math.isclose(m06.chao1([0, 1, 1, 1, 1, 2, 2, 5, 10, 0]), 10.0)


def test_classic_estimate():
    # 8 + 4^2/(2*2)
    assert math.isclose(m06.chao1([1, 1, 1, 1, 2, 2, 5, 10], bias_corrected=False), 12.0)


def test_classic_falls_back_without_doubletons_or_singletons():
    # f1 3, f2 0: 5 + 3*2/2
    assert math.isclose(m06.chao1([1, 1, 1, 4, 6], bias_corrected=False), 8.0)
    assert math.isclose(m06.chao1([2, 3, 5], bias_corrected=False), 3.0)


def test_variance_bias_corrected():
    # 4*3/6 + 4*49/36 + 16*2*9/324
    assert math.isclose(m06._chao1_var([1, 1, 1, 1, 2, 2, 5, 10]), 2 + 49 / 9 + 8 / 9)


def test_variance_classic():
    # f1/f2 = 2: 2 * (2 + 8 + 4)
    assert math.isclose(m06._chao1_var([1, 1, 1, 1, 2, 2, 5, 10], bias_corrected=False), 28.0)


def test_variance_without_doubletons():
    # 3*2/2 + 3*25/4 - 81/(4*8)
    assert math.isclose(m06._chao1_var([1, 1, 1, 4, 6]), 19.21875)


def test_interval_with_singletons():
    # bias corrected: T = 2, var = 25/3
    k = math.exp(1.96 * math.sqrt(math.log(1 + 25 / 3 / 4)))
    low, high = m06.chao1_ci([1, 1, 1, 1, 2, 2, 5, 10])
    assert math.isclose(low, 8 + 2 / k)
    assert math.isclose(high, 8 + 2 * k)
    # classic: T = 4, var = 28
    k = math.exp(1.96 * math.sqrt(math.log(1 + 28 / 16)))
    low, high = m06.chao1_ci([1, 1, 1, 1, 2, 2, 5, 10], bias_corrected=False)
    assert math.isclose(low, 8 + 4 / k)
    assert math.isclose(high, 8 + 4 * k)


def test_interval_without_singletons():
    # N 10, S_obs 3: the lower limit is cut at S_obs
    p = math.exp(-10 / 3)
    low, high = m06.chao1_ci([2, 3, 5])
    assert low == 3
    assert math.isclose(high, 3 / (1 - p) + 1.96 * math.sqrt(3 * p / (1 - p)))


def test_interval_with_other_zscore():
    k = math.exp(1.645 * math.sqrt(math.log(1 + 25 / 3 / 4)))
    low, high = m06.chao1_ci([1, 1, 1, 1, 2, 2, 5, 10], zscore=1.645)
    assert math.isclose(low, 8 + 2 / k)
    assert math.isclose(high, 8 + 2 * k)


def test_negative_or_fractional_counts_are_refused():
    for bad in ([1, -1], [1.5, 2]):
        try:
            m06.chao1(bad)
        except ValueError:
            continue
        assert False, bad
