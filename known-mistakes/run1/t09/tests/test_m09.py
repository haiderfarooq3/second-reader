"""Tests for m09 (Yule's K from word counts)."""
import math

import m09


def test_small_document_by_hand():
    # counts 3, 2, 1, 1: N = 7, sum of squares 15: 1e4 * (15 - 7) / 49
    assert math.isclose(m09.compute_lexdiv_dfm_stats([3, 2, 1, 1]), 1e4 * 8 / 49)


def test_all_words_different_gives_zero():
    assert math.isclose(m09.compute_lexdiv_dfm_stats([1] * 10), 0.0, abs_tol=1e-9)


def test_one_repeated_word():
    # N = 4: 1e4 * (1 - 1/4)
    assert math.isclose(m09.compute_lexdiv_dfm_stats([4]), 7500.0)


def test_equal_counts():
    # five types, twice each: 1e4 * (20 - 10) / 100
    assert math.isclose(m09.compute_lexdiv_dfm_stats([2] * 5), 1000.0)


def test_zero_counts_and_order_do_not_matter():
    a = m09.compute_lexdiv_dfm_stats([3, 2, 1, 1])
    b = m09.compute_lexdiv_dfm_stats([0, 1, 3, 0, 1, 2])
    assert math.isclose(a, b)


def test_agrees_with_the_classical_form():
    # K = 1e4 * (sum of n_i^2 - N) / N^2
    x = [17, 9, 9, 4, 3, 2, 2, 2, 1, 1, 1, 1, 1]
    n = sum(x)
    expected = 1e4 * (sum(c * c for c in x) - n) / n**2
    assert math.isclose(m09.compute_lexdiv_dfm_stats(x), expected, rel_tol=1e-12)


def test_unknown_measure_is_rejected():
    try:
        m09.compute_lexdiv_dfm_stats([1, 2], measure="nope")
    except ValueError:
        return
    assert False
