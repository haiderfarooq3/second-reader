"""Tests for m08: Coleman-Liau index and the counts behind it."""
import math

import m08


def test_index_one_sentence():
    # 35 letters, 9 words, 1 sentence: 5.88 * 35/9 - 29.6/9 - 15.8
    got = m08.coleman_liau_index("The quick brown fox jumps over the lazy dog.")
    assert math.isclose(got, 3.777778, abs_tol=1e-5)


def test_index_two_sentences_with_contractions():
    # 41 letters, 11 words, 2 sentences
    got = m08.coleman_liau_index(
        "I don't like green eggs. They aren't very tasty at all!")
    assert math.isclose(got, 0.734545, abs_tol=1e-5)


def test_word_count_contractions_and_hyphens():
    assert m08.count_words("They aren't well-known, 'really'.") == 4


def test_letter_count_skips_spaces_and_punctuation():
    # 4 + 4 + 3 + 4
    assert m08.count_letters("Don't stop, it's 'fine'!") == 15


def test_sentence_count_ignores_very_short_sentences():
    assert m08.count_sentences("The dog ran away. The cat sat down? It is late now!") == 3
    assert m08.count_sentences("Yes. The dog ran away.") == 1
    assert m08.count_sentences("Hello there.") == 1


def test_ratios_per_word():
    text = "The dog ran away. The cat sat down."
    assert math.isclose(m08.letters_per_word(text), 26 / 8)
    assert math.isclose(m08.sentences_per_word(text), 0.25)


def test_empty_text_gives_zero():
    assert m08.count_sentences("") == 0
    assert m08.coleman_liau_index("") == 0.0
