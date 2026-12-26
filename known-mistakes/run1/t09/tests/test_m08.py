"""Tests for m08 (Coleman-Liau index)."""
import math

import m08


def test_count_letters_ignores_spaces_and_punctuation():
    assert m08.count_letters("Don't stop, now!") == 11


def test_count_words_contractions_and_hyphens():
    assert m08.count_words("The well-known dog doesn't bark.") == 5


def test_count_sentences():
    assert m08.count_sentences("The dog runs fast. Where is the cat? It is here now!") == 3
    assert m08.count_sentences("") == 0


def test_count_sentences_skips_very_short_ones():
    # sentences of one or two words are not counted, but the minimum is 1
    assert m08.count_sentences("Oh no! The dog ran away.") == 1
    assert m08.count_sentences("Stop!") == 1


def test_averages():
    text = "The cat sat down. The dog ran off."
    # 8 words, 13 + 12 letters, 2 sentences
    assert math.isclose(m08.letters_per_word(text), 25 / 8)
    assert math.isclose(m08.sentences_per_word(text), 0.25)


def test_index_with_published_coefficients():
    # Coleman and Liau (1975): 0.0588 L - 0.296 S - 15.8.
    # 10 words of 5 letters in 1 sentence: L = 500, S = 10
    # 29.4 - 2.96 - 15.8 = 10.64
    # FAILS on the present code, which has 0.058 instead of 0.0588 (gives 10.24).
    got = m08.coleman_liau_index("Seven brown foxes chase eight small birds under green trees.")
    assert math.isclose(got, 10.64, abs_tol=1e-9), got


def test_sentence_term_of_the_index():
    # Same words, one or two sentences: only S changes, from 10 to 20
    one = m08.coleman_liau_index("Seven brown foxes chase eight small birds under green trees.")
    two = m08.coleman_liau_index("Seven brown foxes chase eight. Small birds under green trees.")
    assert math.isclose(one - two, 2.96, abs_tol=1e-9)


def test_empty_text_gives_zero():
    assert m08.coleman_liau_index("") == 0.0
