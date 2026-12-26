"""Tests for m08. Letters, words and sentences are counted by hand;
CLI = 0.0588 L - 0.296 S - 15.8 (m08.md)."""
import math

import m08


def test_counts():
    text = "The well-known scientist didn't publish her surprising results. Nobody understood the reasons."
    assert m08.count_words(text) == 12
    assert m08.count_letters(text) == 79
    assert m08.count_sentences(text) == 2


def test_short_sentence_is_not_counted():
    text = "Stop now! The committee considered several important alternatives."
    assert m08.count_sentences(text) == 1
    assert m08.count_sentences("Stop now!") == 1


def test_published_example_grade_9():
    text = "There are more things in Heaven and Earth, Horatio, than are dreamt of in your philosophy."
    assert round(m08.coleman_liau_index(text)) == 9


def test_published_example_grade_2():
    text = ("Would you like them here or there? I would not like them here or there. "
            "I would not like them anywhere.")
    assert round(m08.coleman_liau_index(text)) == 2


def test_index_one_sentence():
    # 72 letters, 16 words, 1 sentence: L = 450, S = 6.25
    text = "There are more things in Heaven and Earth, Horatio, than are dreamt of in your philosophy."
    assert math.isclose(m08.coleman_liau_index(text), 8.81, rel_tol=1e-9)


def test_index_two_sentences():
    # 79 letters, 12 words, 2 sentences
    text = "The well-known scientist didn't publish her surprising results. Nobody understood the reasons."
    assert math.isclose(m08.coleman_liau_index(text), (5.88 * 79 - 29.6 * 2) / 12 - 15.8, rel_tol=1e-9)


def test_empty_text():
    assert m08.coleman_liau_index("") == 0.0
