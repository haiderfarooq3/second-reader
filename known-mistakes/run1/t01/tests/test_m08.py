import math

import m08


def test_counts_of_a_simple_sentence():
    text = "The quick brown fox jumps over the lazy dog."
    assert m08.count_letters(text) == 35
    assert m08.count_words(text) == 9
    assert m08.count_sentences(text) == 1


def test_index_of_a_simple_sentence():
    text = "The quick brown fox jumps over the lazy dog."
    expected = 0.0588 * 3500 / 9 - 0.296 * 100 / 9 - 15.8
    assert math.isclose(m08.coleman_liau_index(text), expected)
    assert math.isclose(expected, 3.77778, abs_tol=1e-4)


def test_index_of_two_sentences():
    # 37 letters, 12 words, 2 sentences
    text = "The cat sat on the mat. The dog didn't bark at all!"
    assert math.isclose(m08.coleman_liau_index(text), 5.88 * 37 / 12 - 29.6 * 2 / 12 - 15.8)


def test_contractions_and_hyphens_are_one_word():
    assert m08.count_words("They aren't well-known") == 3
    assert m08.count_letters("They aren't well-known") == 4 + 5 + 9


def test_short_sentences_are_not_counted():
    assert m08.count_sentences("This is a full sentence. Oh no! Here is another one.") == 2
    assert m08.count_sentences("Stop!") == 1


def test_averages_per_word():
    assert math.isclose(m08.letters_per_word("one three five"), 4.0)
    assert math.isclose(m08.sentences_per_word("We like red cars. They like blue ones."), 0.25)


def test_empty_text():
    assert m08.count_sentences("") == 0
    assert m08.coleman_liau_index("") == 0.0
