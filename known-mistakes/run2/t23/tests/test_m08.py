import math
import m08


def test_count_letters():
    assert m08.count_letters("Don't stop, well-known cat!") == 20


def test_count_words():
    assert m08.count_words("Aren't these well-known facts?") == 4
    assert m08.count_words("") == 0


def test_count_sentences():
    assert m08.count_sentences("The cat sat down. The dog ran away! Did they come back?") == 3
    # sentences of one or two words are not counted, but the minimum is 1
    assert m08.count_sentences("The cat sat down. Oh no. The dog ran away.") == 2
    assert m08.count_sentences("Hello.") == 1
    assert m08.count_sentences("") == 0


def test_ratios():
    text = "The cat sat on the mat."   # 17 letters, 6 words, 1 sentence
    assert math.isclose(m08.letters_per_word(text), 17 / 6)
    assert math.isclose(m08.sentences_per_word(text), 1 / 6)


def test_index_one_short_sentence():
    # Coleman and Liau (1975): 0.0588 L - 0.296 S - 15.8, per 100 words
    want = 0.0588 * 1700 / 6 - 0.296 * 100 / 6 - 15.8
    got = m08.coleman_liau_index("The cat sat on the mat.")
    assert math.isclose(got, want, rel_tol=1e-9), (got, want)


def test_index_two_sentences():
    # 10 words, 48 letters, 2 sentences: L = 480, S = 20
    text = "Seven birds sang today again. Seven birds sang today again."
    assert m08.count_letters(text) == 48
    want = 0.0588 * 480 - 0.296 * 20 - 15.8
    got = m08.coleman_liau_index(text)
    assert math.isclose(got, want, rel_tol=1e-9), (got, want)


def test_index_weight_of_letters():
    # same words and sentences, 6 more letters in 6 words: L rises by 100
    a = m08.coleman_liau_index("The cat sat on the mat.")
    b = m08.coleman_liau_index("Them cats sate one them mats.")
    assert math.isclose(b - a, 5.88, rel_tol=1e-9)


def test_index_of_empty_text():
    assert m08.coleman_liau_index("") == 0.0
