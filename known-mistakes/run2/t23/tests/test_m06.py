import math
import m06

# COUNTS: 7 observed species, 4 singletons, 2 doubletons


def test_osd():
    assert m06.osd([1, 1, 1, 1, 2, 2, 5, 0]) == (7, 4, 2)


def test_chao1_both_versions():
    counts = [1, 1, 1, 1, 2, 2, 5, 0]
    assert math.isclose(m06.chao1(counts), 9.0)                         # 7 + 4*3/(2*3)
    assert math.isclose(m06.chao1(counts, bias_corrected=False), 11.0)  # 7 + 16/4


def test_chao1_without_doubletons_or_singletons():
    assert math.isclose(m06.chao1([1, 1, 1, 4], bias_corrected=False), 7.0)
    assert math.isclose(m06.chao1([2, 2, 3]), 3.0)


def test_variance_uncorrected():
    # equation 5, F1/F2 = 2: 2 * (2 + 8 + 4)
    got = m06._chao1_var([1, 1, 1, 1, 2, 2, 5, 0], bias_corrected=False)
    assert math.isclose(got, 28.0)


def test_variance_bias_corrected():
    # Delta method on F1(F1-1)/(2(F2+1)): the last term is
    # F2 * (d/dF2)^2 = F1^2 F2 (F1-1)^2 / (4 (F2+1)^4).
    # F1=4, F2=2: 12/6 + 4*49/36 + 288/324 = 25/3
    got = m06._chao1_var([1, 1, 1, 1, 2, 2, 5, 0])
    assert math.isclose(got, 25 / 3), got


def test_ci_bias_corrected():
    lo, hi = m06.chao1_ci([1, 1, 1, 1, 2, 2, 5, 0])
    k = math.exp(1.96 * math.sqrt(math.log(1 + (25 / 3) / 4)))
    assert math.isclose(lo, 7 + 2 / k), (lo, hi)
    assert math.isclose(hi, 7 + 2 * k), (lo, hi)


def test_ci_uncorrected():
    # T = 4, variance = 28
    lo, hi = m06.chao1_ci([1, 1, 1, 1, 2, 2, 5, 0], bias_corrected=False)
    k = math.exp(1.96 * math.sqrt(math.log(1 + 28 / 16)))
    assert math.isclose(lo, 7 + 4 / k)
    assert math.isclose(hi, 7 + 4 * k)


def test_ci_without_doubletons():
    # equation 7: 3 + 3*25/4 - 81/(4*7), T = 3
    lo, hi = m06.chao1_ci([1, 1, 1, 4])
    var = 3 + 18.75 - 81 / 28
    k = math.exp(1.96 * math.sqrt(math.log(1 + var / 9)))
    assert math.isclose(lo, 4 + 3 / k)
    assert math.isclose(hi, 4 + 3 * k)


def test_ci_without_singletons():
    # centred on S/(1-exp(-n/S)); the lower bound never drops below S
    lo, hi = m06.chao1_ci([2] * 50)
    assert math.isclose((lo + hi) / 2, 50 / (1 - math.exp(-2)))
    assert 50 < lo < hi
    lo, hi = m06.chao1_ci([3, 4, 5])
    assert lo == 3 and hi > 3


def test_ci_collapses_when_estimate_equals_observed():
    assert m06.chao1_ci([1, 2, 3]) == (3, 3)
