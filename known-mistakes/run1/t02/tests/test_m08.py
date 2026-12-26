"""Tests for m08. Coleman-Liau: 0.0588 L - 0.296 S - 15.8, with L letters and
S sentences per 100 words (Coleman and Liau 1975)."""
import math

import m08


def test_counts_of_simple_sentence():
    text = "The quick brown fox jumps over the lazy dog."
    assert m08.count_letters(text) == 35
    assert m08.count_words(text) == 9
    assert m08.count_sentences(text) == 1


def test_contractions_and_hyphens_are_one_word():
    assert m08.count_words("They aren't well-known here.") == 4
    assert m08.count_letters("aren't") == 5


def test_two_sentences_and_ratios():
    text = "The cat sat on the mat. The dog ran to the park."
    assert m08.count_sentences(text) == 2
    assert math.isclose(m08.sentences_per_word(text), 2 / 12)
    assert math.isclose(m08.letters_per_word(text), 35 / 12)


def test_very_short_sentences_are_ignored():
    assert m08.count_sentences("Oh no! The cat sat on the mat.") == 1


def test_index_of_simple_sentence():
    # L = 3500/9, S = 100/9
    got = m08.coleman_liau_index("The quick brown fox jumps over the lazy dog.")
    want = 0.0588 * 3500 / 9 - 0.296 * 100 / 9 - 15.8     # 3.78
    assert math.isclose(got, want, abs_tol=1e-9)


def test_index_of_long_words():
    # 48 letters, 4 words, 1 sentence: L = 1200, S = 25
    text = "Architecture architecture architecture architecture."
    want = 0.0588 * 1200 - 0.296 * 25 - 15.8              # 47.36
    assert math.isclose(m08.coleman_liau_index(text), want, abs_tol=1e-9)


def test_sentence_term():
    # same letters and words, one against two sentences: S differs by 100/12
    one = m08.coleman_liau_index("The cat sat on the mat the dog ran to the park.")
    two = m08.coleman_liau_index("The cat sat on the mat. The dog ran to the park.")
    assert math.isclose(one - two, 0.296 * 100 / 12, abs_tol=1e-9)


def test_empty_text():
    assert m08.coleman_liau_index("") == 0.0
