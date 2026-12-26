"""Tests for m09. K = 10^4 (S2 - N) / N^2 (m09.md)."""
import math

import m09


def test_all_words_different():
    # S2 = N = 10
    assert math.isclose(m09.compute_lexdiv_dfm_stats([1] * 10), 0.0, abs_tol=1e-9)


def test_all_words_the_same():
    # S2 = 100, N = 10
    assert math.isclose(m09.compute_lexdiv_dfm_stats([10]), 9000.0)


def test_mixed_counts():
    # N = 8, S2 = 9 + 4 + 3 = 16
    assert math.isclose(m09.compute_lexdiv_dfm_stats([3, 2, 1, 1, 1]), 1250.0)


def test_repeated_frequencies_and_zero():
    # N = 12, S2 = 16 + 9 + 9 + 4 = 38; a count of 0 changes nothing
    assert math.isclose(m09.compute_lexdiv_dfm_stats([4, 3, 3, 0, 2]), 1e4 * 26 / 144)


def test_order_does_not_matter():
    a = m09.compute_lexdiv_dfm_stats([5, 1, 2, 2, 7])
    b = m09.compute_lexdiv_dfm_stats([2, 7, 1, 5, 2])
    # N = 17, S2 = 83
    assert math.isclose(a, 1e4 * 66 / 289)
    assert math.isclose(a, b)


def test_unknown_measure_raises():
    try:
        m09.compute_lexdiv_dfm_stats([1, 2], measure="X")
    except ValueError:
        return
    assert False, "ValueError expected"
