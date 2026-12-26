"""Tests for m08: Coleman-Liau index and the counts behind it."""
import math

import m08


def test_count_letters_ignores_spaces_and_punctuation():
    assert m08.count_letters("Hello, big world!") == 13
    assert m08.count_letters("It didn't.") == 7


def test_count_words_contractions_and_hyphens():
    assert m08.count_words("They aren't well-known here.") == 4


def test_count_sentences():
    assert m08.count_sentences("") == 0
    assert m08.count_sentences("The cat sat down. Did the dog bark? No one can say!") == 3


def test_short_sentences_are_not_counted():
    # sentences of one or two words are skipped, but the total is at least 1
    assert m08.count_sentences("I ran. He sat. We all went home.") == 1


def test_ratios():
    text = "The cat sat down. The dog ran off."  # 25 letters, 8 words, 2 sentences
    assert math.isclose(m08.letters_per_word(text), 25 / 8)
    assert math.isclose(m08.sentences_per_word(text), 0.25)


def test_index_two_sentences():
    # 55 letters, 15 words, 2 sentences
    text = "The quick brown fox jumps over the lazy dog. It didn't look back at all!"
    expected = 0.0588 * (5500 / 15) - 0.296 * (200 / 15) - 15.8
    assert math.isclose(m08.coleman_liau_index(text), expected, rel_tol=1e-9)


def test_index_one_sentence():
    text = "Scientists measured atmospheric vapour again."
    letters = len("Scientistsmeasuredatmosphericvapouragain")
    expected = 0.0588 * letters * 20 - 0.296 * 20 - 15.8
    assert math.isclose(m08.coleman_liau_index(text), expected, rel_tol=1e-9)


def test_empty_text():
    assert m08.coleman_liau_index("") == 0.0
