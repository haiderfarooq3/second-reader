"""Tests for m06. Sample used most: 9 species, f1 = 4, f2 = 2 (formulas in m06.md)."""
import math

import m06


def test_estimate_bias_corrected():
    # 9 + 4*3/(2*3) = 11
    assert math.isclose(m06.chao1([1, 1, 1, 1, 2, 2, 3, 5, 10]), 11.0)


def test_estimate_classic():
    # 9 + 16/4 = 13
    assert math.isclose(m06.chao1([1, 1, 1, 1, 2, 2, 3, 5, 10], bias_corrected=False), 13.0)


def test_classic_falls_back_without_doubletons():
    # 5 + 3*2/2 = 8 in both cases; zeros are not species
    assert math.isclose(m06.chao1([1, 1, 1, 4, 5, 0], bias_corrected=False), 8.0)
    assert math.isclose(m06.chao1([1, 1, 1, 4, 5, 0]), 8.0)


def test_variance_bias_corrected():
    # 12/6 + 4*49/36 + 16*2*9/(4*81) = 25/3
    assert math.isclose(m06._chao1_var([1, 1, 1, 1, 2, 2, 3, 5, 10]), 25 / 3)


def test_variance_classic():
    # f1/f2 = 2: 2 * (4/2 + 8 + 16/4) = 28
    assert math.isclose(m06._chao1_var([1, 1, 1, 1, 2, 2, 3, 5, 10], bias_corrected=False), 28.0)


def test_variance_without_doubletons():
    # 3*2/2 + 3*25/4 - 81/(4*8) = 19.21875
    assert math.isclose(m06._chao1_var([1, 1, 1, 4, 5]), 19.21875)


def test_interval_bias_corrected():
    lo, hi = m06.chao1_ci([1, 1, 1, 1, 2, 2, 3, 5, 10])
    assert math.isclose(lo, 9.249903382590167, rel_tol=1e-9)
    assert math.isclose(hi, 25.00618590489368, rel_tol=1e-9)


def test_interval_classic():
    lo, hi = m06.chao1_ci([1, 1, 1, 1, 2, 2, 3, 5, 10], bias_corrected=False)
    assert math.isclose(lo, 9.557082603227055, rel_tol=1e-9)
    assert math.isclose(hi, 37.72105484413907, rel_tol=1e-9)


def test_interval_without_doubletons():
    lo, hi = m06.chao1_ci([1, 1, 1, 4, 5])
    assert math.isclose(lo, 5.369121767830802, rel_tol=1e-9)
    assert math.isclose(hi, 29.38219792045809, rel_tol=1e-9)


def test_interval_without_singletons():
    # S_obs = 4, N = 11; the lower limit is cut off at S_obs
    p = math.exp(-11 / 4)
    lo, hi = m06.chao1_ci([2, 2, 3, 4])
    assert lo == 4
    assert math.isclose(hi, 4 / (1 - p) + 1.96 * math.sqrt(4 * p / (1 - p)))
