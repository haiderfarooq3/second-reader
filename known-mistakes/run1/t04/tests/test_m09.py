"""Tests for m09: Yule's K = 10^4 * (sum_i V_i (i/N)^2 - 1/N)."""
import math

import m09


def test_small_document():
    # N = 7, squares 9+4+1+1 = 15: 10^4 * (15 - 7) / 49
    got = m09.compute_lexdiv_dfm_stats([3, 2, 1, 1])
    assert math.isclose(got, 1632.6530612, rel_tol=1e-9), got


def test_all_words_different_gives_zero():
    got = m09.compute_lexdiv_dfm_stats([1] * 10)
    assert math.isclose(got, 0.0, abs_tol=1e-9), got


def test_one_word_repeated():
    # 10^4 * (25 - 5) / 25
    got = m09.compute_lexdiv_dfm_stats([5])
    assert math.isclose(got, 8000.0, rel_tol=1e-9), got


def test_hundred_tokens():
    # 10^4 * (2500 + 900 + 400 - 100) / 10^4
    got = m09.compute_lexdiv_dfm_stats([50, 30, 20])
    assert math.isclose(got, 3700.0, rel_tol=1e-9), got


def test_absent_words_and_order_do_not_matter():
    a = m09.compute_lexdiv_dfm_stats([3, 2, 1, 1])
    b = m09.compute_lexdiv_dfm_stats([1, 0, 2, 0, 1, 3])
    assert math.isclose(a, b, rel_tol=1e-12)


def test_unknown_measure_raises():
    try:
        m09.compute_lexdiv_dfm_stats([1, 2], measure="X")
    except ValueError:
        return
    assert False, "no ValueError"
