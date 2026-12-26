"""Unit tests for m09. Numbers are worked out from the source (m09.md), see expected/m09.json."""
import math

import m09


def test_all_words_different():
    # m09.md, Example: S2 = 10, S1 = 10, so K = 0
    assert math.isclose(m09.compute_lexdiv_dfm_stats([1] * 10), 0.0, rel_tol=0, abs_tol=1e-09)


def test_all_words_the_same():
    # m09.md, Example: S2 = 100, S1 = 10, so K = 10^4 * 90 / 100
    assert math.isclose(m09.compute_lexdiv_dfm_stats([10]), 9000.0, rel_tol=0, abs_tol=9e-06)


def test_typical_small_text():
    # m09.md, Equation K = C (S2 - S1) / S1^2, C = 10^4
    assert math.isclose(m09.compute_lexdiv_dfm_stats([5, 3, 2, 2, 1, 1, 1, 1]), 1171.875, rel_tol=0, abs_tol=1.2e-06)


def test_equal_frequencies():
    # m09.md, Equation K = C (S2 - S1) / S1^2, C = 10^4
    assert math.isclose(m09.compute_lexdiv_dfm_stats([3, 3, 3, 3]), 1666.6666666666667, rel_tol=0, abs_tol=1.7e-06)


def test_two_words():
    # m09.md, Equation K = C (S2 - S1) / S1^2, C = 10^4
    assert math.isclose(m09.compute_lexdiv_dfm_stats([2, 1]), 2222.222222222222, rel_tol=0, abs_tol=2.2e-06)


def test_zipf_like():
    # m09.md, Equation K = C (S2 - S1) / S1^2, C = 10^4
    assert math.isclose(m09.compute_lexdiv_dfm_stats([120, 60, 40, 30, 24, 20, 17, 15, 13, 12] + [2] * 40 + [1] * 200), 553.3439990355661, rel_tol=0, abs_tol=5.5e-07)


def test_explicit_measure():
    # m09.md, Equation K = C (S2 - S1) / S1^2, C = 10^4
    assert math.isclose(m09.compute_lexdiv_dfm_stats([7, 4, 4, 1, 1], measure='K'), 2283.7370242214533, rel_tol=0, abs_tol=2.3e-06)
