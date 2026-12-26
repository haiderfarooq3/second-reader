import math
import m08


def test_count_words():
    assert m08.count_words("I can't find the well-known book.") == 6


def test_count_letters():
    # punctuation, apostrophes and spaces are left out
    assert m08.count_letters("I can't go, now!") == 10


def test_count_sentences():
    assert m08.count_sentences("The cat sat down. Did the dog see it? It ran away!") == 3
    assert m08.count_sentences("") == 0


def test_very_short_sentences_are_not_counted():
    # sentences of one or two words are ignored, but the result is at least 1
    assert m08.count_sentences("Oh no. The cat sat down.") == 1
    assert m08.count_sentences("Stop.") == 1


def test_ratios():
    text = "The cat sat down. The dog ran off."
    assert math.isclose(m08.letters_per_word(text), 25 / 8)
    assert math.isclose(m08.sentences_per_word(text), 2 / 8)


def test_index_one_sentence():
    # 35 letters, 9 words, 1 sentence. Coleman & Liau (1975): 0.0588 L - 0.296 S - 15.8
    got = m08.coleman_liau_index("The quick brown fox jumps over the lazy dog.")
    assert math.isclose(got, 0.0588 * 3500 / 9 - 0.296 * 100 / 9 - 15.8, rel_tol=1e-9), got


def test_index_two_sentences():
    # L = 312.5, S = 25: 18.375 - 7.4 - 15.8
    got = m08.coleman_liau_index("The cat sat down. The dog ran off.")
    assert math.isclose(got, -4.825, rel_tol=1e-9), got


def test_index_of_empty_text():
    assert m08.coleman_liau_index("") == 0.0
