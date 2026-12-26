import math
import m08


def test_counts_of_a_simple_sentence():
    text = "The quick brown fox jumps over the lazy dog."
    assert m08.count_letters(text) == 35
    assert m08.count_words(text) == 9
    assert m08.count_sentences(text) == 1


def test_contractions_and_hyphens_are_one_word():
    assert m08.count_words("They aren't well-known, we've heard") == 5
    assert m08.count_letters("aren't well-known") == 14


def test_remove_punctuation():
    assert m08.remove_punctuation("'Hi,' she said; don't!", False) == "Hi she said don't"
    assert m08.remove_punctuation("'Hi,' she said; don't!", True) == "Hi she said dont"


def test_sentences_of_two_words_or_less_are_ignored():
    assert m08.count_sentences("I like green apples. Yes. Do you like them too?") == 2
    assert m08.count_sentences("Yes.") == 1
    assert m08.count_sentences("") == 0


def test_ratios():
    text = "The quick brown fox jumps over the lazy dog."
    assert math.isclose(m08.letters_per_word(text), 35 / 9)
    assert math.isclose(m08.sentences_per_word(text), 1 / 9)


def test_index_one_sentence():
    # 0.0588 * 3500/9 - 0.296 * 100/9 - 15.8
    text = "The quick brown fox jumps over the lazy dog."
    assert math.isclose(m08.coleman_liau_index(text), 3.7777778, abs_tol=1e-6)


def test_index_two_sentences():
    # 59 letters, 8 words, 2 sentences: 0.0588 * 737.5 - 0.296 * 25 - 15.8
    text = "Researchers measured temperature carefully. Results were quite good."
    assert math.isclose(m08.coleman_liau_index(text), 20.165)


def test_empty_text_gives_zero():
    assert m08.coleman_liau_index("") == 0.0
    assert m08.letters_per_word("") == 0.0
