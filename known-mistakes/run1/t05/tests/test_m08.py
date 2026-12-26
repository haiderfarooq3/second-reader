"""Tests for m08: Coleman-Liau index, 0.0588 L - 0.296 S - 15.8."""
import math

import m08


def test_published_example_grade_9():
    text = "There are more things in Heaven and Earth, Horatio, than are dreamt of in your philosophy."
    # 72 letters, 16 words, 1 sentence
    assert math.isclose(m08.coleman_liau_index(text), 0.0588 * 450 - 0.296 * 6.25 - 15.8)
    assert round(m08.coleman_liau_index(text)) == 9


def test_published_example_grade_2():
    text = ("Would you like them here or there? I would not like them here or there. "
            "I would not like them anywhere.")
    # 80 letters, 21 words, 3 sentences
    assert math.isclose(m08.coleman_liau_index(text), 0.0588 * 8000 / 21 - 0.296 * 300 / 21 - 15.8)
    assert round(m08.coleman_liau_index(text)) == 2


def test_hyphen_and_apostrophe_make_one_word():
    # 59 letters, 11 words, 2 sentences
    text = "The well-known author doesn't write long books. She writes short stories!"
    assert math.isclose(m08.coleman_liau_index(text), 0.0588 * 5900 / 11 - 0.296 * 200 / 11 - 15.8)


def test_very_short_sentence_is_not_counted():
    # 36 letters, 10 words; "Stop now!" does not count as a sentence
    text = "Stop now! The old dog slept near the warm fire."
    assert math.isclose(m08.coleman_liau_index(text), 0.0588 * 360 - 0.296 * 10 - 15.8)


def test_at_least_one_sentence():
    # 9 letters, 2 words, 1 sentence
    assert math.isclose(m08.coleman_liau_index("Good night."), 0.0588 * 450 - 0.296 * 50 - 15.8)


def test_digits_are_not_letters():
    # 18 letters of the alphabet, 7 words, 1 sentence
    text = "In 1984 the city had 25000 people."
    assert math.isclose(m08.coleman_liau_index(text), 0.0588 * 1800 / 7 - 0.296 * 100 / 7 - 15.8)


def test_empty_text():
    assert m08.coleman_liau_index("") == 0.0
