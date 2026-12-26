import math
import m09

# Yule's K = 10^4 * (-1/N + sum of V_i * (i/N)^2), N = number of tokens


def test_small_document():
    # N = 7: 10^4 * (-1/7 + 15/49) = 10^4 * 8/49
    assert math.isclose(m09.compute_lexdiv_dfm_stats([3, 2, 1, 1]), 1632.6530612, rel_tol=1e-9)


def test_all_words_different_gives_zero():
    assert math.isclose(m09.compute_lexdiv_dfm_stats([1, 1, 1, 1, 1]), 0.0, abs_tol=1e-9)


def test_one_word_repeated():
    # 10^4 * (1 - 1/4)
    assert math.isclose(m09.compute_lexdiv_dfm_stats([4]), 7500.0)


def test_equal_counts():
    # N = 10: 10^4 * (-1/10 + 5 * 0.04)
    assert math.isclose(m09.compute_lexdiv_dfm_stats([2, 2, 2, 2, 2]), 1000.0)


def test_absent_words_do_not_matter():
    a = m09.compute_lexdiv_dfm_stats([3, 2, 1, 1])
    b = m09.compute_lexdiv_dfm_stats([3, 0, 2, 1, 0, 1, 0])
    assert math.isclose(a, b)


def test_matches_the_other_form_of_the_formula():
    # K = 10^4 * (sum of x^2 - N) / N^2
    x = [12, 7, 7, 3, 2, 2, 1, 1, 1, 1]
    n = sum(x)
    expected = 1e4 * (sum(c * c for c in x) - n) / n ** 2
    assert math.isclose(m09.compute_lexdiv_dfm_stats(x), expected)


def test_unknown_measure_raises():
    try:
        m09.compute_lexdiv_dfm_stats([1, 2], measure="nope")
    except ValueError:
        return
    assert False
