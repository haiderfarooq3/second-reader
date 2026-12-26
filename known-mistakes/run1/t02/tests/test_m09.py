"""Tests for m09. Yule's K = 10^4 (sum_i i^2 V_i - N) / N^2."""
import math

import m09


def test_all_words_different_gives_zero():
    assert math.isclose(m09.compute_lexdiv_dfm_stats([1] * 10), 0.0, abs_tol=1e-9)


def test_hand_example():
    # N = 6, sum of squares 9 + 4 + 1 = 14: 1e4 * 8/36
    assert math.isclose(m09.compute_lexdiv_dfm_stats([3, 2, 1]), 1e4 * 8 / 36)


def test_repeated_frequencies():
    # N = 10, sum of squares 4*3 + 1*4 = 16: 1e4 * 6/100 = 600
    assert math.isclose(m09.compute_lexdiv_dfm_stats([2, 2, 2, 1, 1, 1, 1]), 600.0)


def test_single_word_repeated():
    # N = 5: 1e4 * (25 - 5)/25 = 8000
    assert math.isclose(m09.compute_lexdiv_dfm_stats([5]), 8000.0)


def test_zero_counts_and_order_do_not_matter():
    a = m09.compute_lexdiv_dfm_stats([4, 1, 2])
    b = m09.compute_lexdiv_dfm_stats([0, 2, 0, 4, 1, 0])
    assert math.isclose(a, b)
    assert math.isclose(a, 1e4 * 14 / 49)


def test_unknown_measure():
    try:
        m09.compute_lexdiv_dfm_stats([1, 2], measure="XX")
    except ValueError:
        return
    assert False, "ValueError expected"
