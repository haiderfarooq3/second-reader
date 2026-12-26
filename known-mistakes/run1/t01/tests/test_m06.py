import math

import m06


def test_osd_counts():
    assert m06.osd([0, 1, 1, 2, 5, 0, 2, 1]) == (6, 3, 2)


def test_chao1_bias_corrected():
    # 7 observed, 4 singletons, 2 doubletons: 7 + 4 * 3 / (2 * 3)
    assert math.isclose(m06.chao1([1, 1, 1, 1, 2, 2, 5]), 9.0)


def test_chao1_uncorrected():
    # 7 + 4**2 / (2 * 2)
    assert math.isclose(m06.chao1([1, 1, 1, 1, 2, 2, 5], bias_corrected=False), 11.0)


def test_chao1_uncorrected_falls_back_without_doubletons():
    # 5 + 3 * 2 / 2
    assert math.isclose(m06.chao1([1, 1, 1, 5, 7], bias_corrected=False), 8.0)
    assert math.isclose(m06.chao1([3, 4, 5]), 3.0)


def test_ci_bias_corrected():
    # variance = 12/6 + 4*49/36 + 16*2*9/324, T = 2
    var = 2 + 196 / 36 + 288 / 324
    k = math.exp(1.96 * math.sqrt(math.log(1 + var / 4)))
    low, high = m06.chao1_ci([1, 1, 1, 1, 2, 2, 5])
    assert math.isclose(low, 7 + 2 / k)
    assert math.isclose(high, 7 + 2 * k)


def test_ci_uncorrected():
    # ratio F1/F2 = 2: variance = 2 * (2 + 8 + 4) = 28, T = 4
    k = math.exp(1.96 * math.sqrt(math.log(1 + 28 / 16)))
    low, high = m06.chao1_ci([1, 1, 1, 1, 2, 2, 5], bias_corrected=False)
    assert math.isclose(low, 7 + 4 / k)
    assert math.isclose(high, 7 + 4 * k)


def test_ci_without_doubletons():
    # F1 = 3, Chao1 = 8: variance = 3 + 75/4 - 81/32, T = 3
    var = 3 + 75 / 4 - 81 / 32
    k = math.exp(1.96 * math.sqrt(math.log(1 + var / 9)))
    low, high = m06.chao1_ci([1, 1, 1, 5, 7])
    assert math.isclose(low, 5 + 3 / k)
    assert math.isclose(high, 5 + 3 * k)


def test_ci_without_singletons_well_sampled():
    # 10 individuals per taxon: nothing is missing, lower bound is the observed 3
    low, high = m06.chao1_ci([10, 10, 10])
    assert low == 3
    assert math.isclose(high, 3.0230, abs_tol=1e-3)


def test_ci_is_a_point_for_one_singleton():
    assert m06.chao1_ci([1, 4, 6]) == (3, 3)


def test_invalid_counts_raise():
    for bad in ([1, -1], [1.5, 2]):
        try:
            m06.chao1(bad)
        except ValueError:
            continue
        assert False, bad
