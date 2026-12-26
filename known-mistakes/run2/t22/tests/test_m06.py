import math
import m06

# The vector [0, 1, 1, 4, 2, 5, 2, 4, 1, 2] has 9 observed species,
# 3 singletons and 3 doubletons.


def test_osd():
    assert m06.osd([0, 1, 1, 4, 2, 5, 2, 4, 1, 2]) == (9, 3, 3)


def test_chao1_bias_corrected():
    # 9 + 3*2 / (2*4)
    assert math.isclose(m06.chao1([0, 1, 1, 4, 2, 5, 2, 4, 1, 2]), 9.75)


def test_chao1_uncorrected():
    # 9 + 3**2 / (2*3)
    got = m06.chao1([0, 1, 1, 4, 2, 5, 2, 4, 1, 2], bias_corrected=False)
    assert math.isclose(got, 10.5)


def test_chao1_without_doubletons_or_singletons():
    # no doubletons: corrected form is used in both cases, 5 + 3*2/2
    assert math.isclose(m06.chao1([1, 1, 1, 5, 4]), 8.0)
    assert math.isclose(m06.chao1([1, 1, 1, 5, 4], bias_corrected=False), 8.0)
    assert math.isclose(m06.chao1([2, 2, 3, 4]), 4.0)


def test_ci_bias_corrected():
    # var = 6/8 + 3*25/64 + 9*3*4/1024 = 2.02734375, T = 0.75
    k = math.exp(1.96 * math.sqrt(math.log(1 + 2.02734375 / 0.75 ** 2)))
    lo, hi = m06.chao1_ci([0, 1, 1, 4, 2, 5, 2, 4, 1, 2])
    assert math.isclose(lo, 9 + 0.75 / k)
    assert math.isclose(hi, 9 + 0.75 * k)
    assert math.isclose(hi, 17.4511, abs_tol=1e-3)


def test_ci_uncorrected():
    # var = 3*(0.5 + 1 + 0.25) = 5.25, T = 1.5
    k = math.exp(1.96 * math.sqrt(math.log(1 + 5.25 / 1.5 ** 2)))
    lo, hi = m06.chao1_ci([0, 1, 1, 4, 2, 5, 2, 4, 1, 2], bias_corrected=False)
    assert math.isclose(lo, 9 + 1.5 / k)
    assert math.isclose(hi, 9 + 1.5 * k)


def test_ci_without_doubletons():
    # var = 3 + 3*25/4 - 81/(4*8) = 19.21875, T = 3
    k = math.exp(1.96 * math.sqrt(math.log(1 + 19.21875 / 9)))
    lo, hi = m06.chao1_ci([1, 1, 1, 5, 4])
    assert math.isclose(lo, 5 + 3 / k)
    assert math.isclose(hi, 5 + 3 * k)


def test_ci_without_singletons():
    # n = 11 individuals, 4 species; pins the formula as it is in the code
    p = math.exp(-11 / 4)
    lo, hi = m06.chao1_ci([2, 2, 3, 4])
    assert lo == 4
    assert math.isclose(hi, 4 / (1 - p) + 1.96 * math.sqrt(4 * p / (1 - p)))


def test_ci_zscore_zero_is_the_estimate():
    lo, hi = m06.chao1_ci([0, 1, 1, 4, 2, 5, 2, 4, 1, 2], zscore=0)
    assert math.isclose(lo, 9.75)
    assert math.isclose(hi, 9.75)


def test_bad_counts_raise():
    for bad in ([1, -1], [1.5, 2]):
        try:
            m06.chao1(bad)
        except ValueError:
            continue
        assert False, bad
