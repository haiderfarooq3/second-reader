import math
import m09

# Yule's K = 10^4 * (sum(i^2 V_i) - N) / N^2


def test_small_document():
    # N = 6, sum of squares = 14
    assert math.isclose(m09.compute_lexdiv_dfm_stats([3, 2, 1]), 1e4 * 8 / 36)


def test_types_with_the_same_count():
    # N = 8, sum of squares = 4+4+4+1+1 = 14
    assert math.isclose(m09.compute_lexdiv_dfm_stats([2, 2, 2, 1, 1]), 1e4 * 6 / 64)


def test_all_words_different_gives_zero():
    assert math.isclose(m09.compute_lexdiv_dfm_stats([1] * 20), 0.0, abs_tol=1e-9)


def test_one_word_repeated():
    # 10^4 * (1 - 1/N)
    assert math.isclose(m09.compute_lexdiv_dfm_stats([5]), 8000.0)


def test_zero_counts_and_order_do_not_matter():
    a = m09.compute_lexdiv_dfm_stats([4, 1, 2, 1])
    b = m09.compute_lexdiv_dfm_stats([0, 1, 0, 1, 2, 4, 0])
    assert math.isclose(a, b)


def test_more_repetition_gives_larger_k():
    assert (m09.compute_lexdiv_dfm_stats([7, 1, 1, 1])
            > m09.compute_lexdiv_dfm_stats([3, 3, 2, 2]))


def test_unknown_measure_raises():
    try:
        m09.compute_lexdiv_dfm_stats([1, 2], measure="X")
    except ValueError:
        return
    assert False, "no ValueError"
