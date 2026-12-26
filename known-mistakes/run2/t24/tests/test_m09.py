"""Tests for m09: Yule's K = 10^4 * (-1/N + sum_i V_i (i/N)^2), N = number of tokens.

Three tests fail while the module uses 1/len(x) (number of types) instead of 1/N.
"""
import math

import m09


def test_mixed_counts():
    # N = 8: 10^4 * (-1/8 + (9 + 4 + 1 + 1 + 1)/64)
    result = m09.compute_lexdiv_dfm_stats([3, 2, 1, 1, 1])
    assert math.isclose(result, 1250.0), result


def test_one_word_repeated():
    # N = 4: 10^4 * (-1/4 + 1)
    result = m09.compute_lexdiv_dfm_stats([4])
    assert math.isclose(result, 7500.0), result


def test_absent_words_do_not_matter():
    # a row of a document-feature matrix has zeros for words of other documents
    result = m09.compute_lexdiv_dfm_stats([3, 0, 2, 1, 0, 1, 1, 0, 0, 0])
    assert math.isclose(result, 1250.0), result


def test_all_words_different():
    assert math.isclose(m09.compute_lexdiv_dfm_stats([1] * 5), 0.0, abs_tol=1e-9)
    assert math.isclose(m09.compute_lexdiv_dfm_stats([1] * 12), 0.0, abs_tol=1e-9)


def test_difference_between_documents_of_same_size():
    # same number of tokens (8) and types (4): 10^4 * (20 - 16)/64
    a = m09.compute_lexdiv_dfm_stats([3, 3, 1, 1])
    b = m09.compute_lexdiv_dfm_stats([2, 2, 2, 2])
    assert math.isclose(a - b, 625.0)


def test_order_does_not_matter():
    a = m09.compute_lexdiv_dfm_stats([5, 1, 2, 1])
    b = m09.compute_lexdiv_dfm_stats([1, 1, 2, 5])
    assert math.isclose(a, b)


def test_unknown_measure_raises():
    try:
        m09.compute_lexdiv_dfm_stats([1, 2], measure="X")
    except ValueError:
        return
    assert False
