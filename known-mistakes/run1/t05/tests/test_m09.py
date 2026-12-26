"""Tests for m09: Yule's K = 10^4 * (S2 - S1) / S1^2."""
import math

import m09


def test_all_words_different():
    # S1 = S2 = 10
    assert math.isclose(m09.compute_lexdiv_dfm_stats([1] * 10), 0.0, abs_tol=1e-9)


def test_all_words_the_same():
    # S1 = 10, S2 = 100
    assert math.isclose(m09.compute_lexdiv_dfm_stats([10]), 9000.0)


def test_mixed_counts():
    # S1 = 10, S2 = 1 + 4 + 9 + 16 = 30
    assert math.isclose(m09.compute_lexdiv_dfm_stats([1, 2, 3, 4]), 2000.0)


def test_repeated_frequencies():
    # S1 = 10, S2 = 25 + 9 + 1 + 1 = 36
    assert math.isclose(m09.compute_lexdiv_dfm_stats([5, 3, 1, 1]), 2600.0)


def test_longer_text():
    # S1 = 100, S2 = 400 + 2*225 + 5*36 + 20 = 1050
    assert math.isclose(m09.compute_lexdiv_dfm_stats([20, 15, 15] + [6] * 5 + [1] * 20), 950.0)


def test_zero_counts_change_nothing():
    a = m09.compute_lexdiv_dfm_stats([5, 3, 1, 1])
    b = m09.compute_lexdiv_dfm_stats([5, 0, 3, 1, 0, 1])
    assert math.isclose(a, b)


def test_unknown_measure_is_refused():
    try:
        m09.compute_lexdiv_dfm_stats([1, 2], measure="nope")
    except ValueError:
        return
    assert False, "no ValueError"
