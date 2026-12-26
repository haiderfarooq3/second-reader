import math

import m09

# Yule's K = 10**4 * (sum of V_i * (i/N)**2  -  1/N)
# The value tests fail with the present module, see report.md.


def test_all_words_different_gives_zero():
    # no repetition at all: K = 10**4 * (4/16 - 1/4)
    assert math.isclose(m09.compute_lexdiv_dfm_stats([1, 1, 1, 1]), 0.0, abs_tol=1e-9)


def test_small_document():
    # N = 7, sum of squares = 15: 10**4 * (15 - 7) / 49
    assert math.isclose(m09.compute_lexdiv_dfm_stats([3, 2, 1, 1]), 80000 / 49)


def test_types_with_equal_counts():
    # N = 10, sum of squares = 20: 10**4 * (20 - 10) / 100
    assert math.isclose(m09.compute_lexdiv_dfm_stats([2, 2, 2, 2, 2]), 1000.0)


def test_one_word_repeated():
    # 10**4 * (1 - 1/5)
    assert math.isclose(m09.compute_lexdiv_dfm_stats([5]), 8000.0)


def test_absent_words_make_no_difference():
    a = m09.compute_lexdiv_dfm_stats([3, 0, 2, 0, 1])
    b = m09.compute_lexdiv_dfm_stats([3, 2, 1])
    assert math.isclose(a, b)


def test_unknown_measure_raises():
    try:
        m09.compute_lexdiv_dfm_stats([1, 2], measure="nope")
    except ValueError:
        return
    assert False
