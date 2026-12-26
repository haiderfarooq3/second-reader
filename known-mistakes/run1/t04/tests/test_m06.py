"""Tests for m06: Chao1 richness, its variance and confidence interval."""
import math

import m06

# 8 observed species, 4 singletons, 2 doubletons
COUNTS = (5, 3, 2, 2, 1, 1, 1, 1)


def test_osd_counts_species_singletons_doubletons():
    assert m06.osd([0, 5, 1, 2, 0, 1, 2, 1]) == (6, 3, 2)


def test_chao1_bias_corrected():
    # 8 + 4*3 / (2*3)
    assert math.isclose(m06.chao1(COUNTS), 10.0)


def test_chao1_uncorrected():
    # 8 + 4^2 / (2*2)
    assert math.isclose(m06.chao1(COUNTS, bias_corrected=False), 12.0)


def test_chao1_uncorrected_without_doubletons_uses_corrected_form():
    # 4 + 3*2 / 2
    assert math.isclose(m06.chao1([4, 1, 1, 1], bias_corrected=False), 7.0)


def test_variances():
    # eq. 6: 12/6 + 4*49/36 + 16*2*9/324 = 25/3
    assert math.isclose(m06._chao1_var(COUNTS), 25 / 3)
    # eq. 5: r = 2, 2 * (2 + 8 + 4) = 28
    assert math.isclose(m06._chao1_var(COUNTS, bias_corrected=False), 28.0)
    # eq. 7: 3 + 3*25/4 - 81/28
    assert math.isclose(m06._chao1_var([4, 1, 1, 1]), 18.857142857142858)


def test_ci_bias_corrected():
    # T = 2, variance 25/3
    low, high = m06.chao1_ci(COUNTS)
    k = math.exp(1.96 * math.sqrt(math.log(1 + 25 / 12)))
    assert math.isclose(low, 8 + 2 / k, rel_tol=1e-9)
    assert math.isclose(high, 8 + 2 * k, rel_tol=1e-9)
    assert math.isclose(high, 24.006186, abs_tol=1e-5)


def test_ci_uncorrected():
    # T = 4, variance 28
    low, high = m06.chao1_ci(COUNTS, bias_corrected=False)
    k = math.exp(1.96 * math.sqrt(math.log(1 + 28 / 16)))
    assert math.isclose(low, 8 + 4 / k, rel_tol=1e-9)
    assert math.isclose(high, 8 + 4 * k, rel_tol=1e-9)


def test_ci_without_singletons():
    # n = 10, s = 3, P = exp(-10/3); the lower bound is cut off at s
    low, high = m06.chao1_ci([5, 3, 2])
    p = math.exp(-10 / 3)
    assert math.isclose(low, 3.0)
    assert math.isclose(high, 3 / (1 - p) + 1.96 * math.sqrt(3 * p / (1 - p)))


def test_ci_is_a_point_when_estimate_equals_observed():
    assert m06.chao1_ci([1, 5]) == (2, 2)


def test_negative_or_fractional_counts_raise():
    for bad in ([1, -1], [1.5, 2]):
        try:
            m06.chao1(bad)
        except ValueError:
            continue
        assert False, bad
