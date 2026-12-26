import math
import m09


# Yule's K = 10**4 * (sum of squared counts - N) / N**2
def test_small_document():
    # counts 2, 1, 1: (6 - 4) / 16
    assert math.isclose(m09.compute_lexdiv_dfm_stats([2, 1, 1]), 1250.0)


def test_repeated_counts():
    # counts 3, 3, 2, 1, 1: N = 10, (24 - 10) / 100
    assert math.isclose(m09.compute_lexdiv_dfm_stats([3, 3, 2, 1, 1]), 1400.0)


def test_all_words_different():
    assert math.isclose(m09.compute_lexdiv_dfm_stats([1] * 20), 0.0, abs_tol=1e-9)


def test_one_word_repeated():
    # (100 - 10) / 100
    assert math.isclose(m09.compute_lexdiv_dfm_stats([10]), 9000.0)


def test_zeros_and_order_do_not_matter():
    a = m09.compute_lexdiv_dfm_stats([5, 2, 1])
    b = m09.compute_lexdiv_dfm_stats([0, 1, 0, 5, 2])
    assert math.isclose(a, b)
    assert math.isclose(a, 1e4 * (30 - 8) / 64)


def test_unknown_measure():
    try:
        m09.compute_lexdiv_dfm_stats([2, 1], measure="TTR")
    except ValueError:
        return
    assert False, 'no ValueError'
