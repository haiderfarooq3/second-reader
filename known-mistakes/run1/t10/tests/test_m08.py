"""Unit tests for m08. Numbers are worked out from the source (m08.md), see expected/m08.json."""
import math

import m08


def test_published_grade_9():
    # m08.md, Equation CLI with letters 72, words 16, sentences 1; published example, grade 9
    assert math.isclose(m08.coleman_liau_index('There are more things in Heaven and Earth, Horatio, than are dreamt of in your philosophy.'), 8.809999999999999, rel_tol=0, abs_tol=0.01)


def test_published_grade_2():
    # m08.md, Equation CLI with letters 80, words 21, sentences 3; published example, grade 2
    assert math.isclose(m08.coleman_liau_index('Would you like them here or there? I would not like them here or there. I would not like them anywhere.'), 2.3714285714285666, rel_tol=0, abs_tol=0.01)


def test_exclamation_and_question():
    # m08.md, Equation CLI with letters 78, words 17, sentences 3; sentences end with . ! or ?
    assert math.isclose(m08.coleman_liau_index('What a wonderful morning this is! Shall we walk along the river? The weather looks perfect today.'), 5.955294117647057, rel_tol=0, abs_tol=0.01)


def test_hyphen_and_apostrophe():
    # m08.md, Equation CLI with letters 80, words 12, sentences 2; a word with hyphen or apostrophe is one word, marks are no letters
    assert math.isclose(m08.coleman_liau_index("The well-known author didn't answer the reporter's question. Everybody waited patiently outside."), 18.466666666666672, rel_tol=0, abs_tol=0.01)


def test_short_sentence_not_counted():
    # m08.md, Equation CLI with letters 70, words 11, sentences 1; card: sentences of one or two words are not counted
    assert math.isclose(m08.coleman_liau_index('Stop there. The committee postponed the difficult decision until September. Really?'), 18.927272727272726, rel_tol=0, abs_tol=0.01)


def test_one_short_sentence():
    # m08.md, Equation CLI with letters 10, words 2, sentences 1; card: at least one sentence
    assert math.isclose(m08.coleman_liau_index('Hello world.'), -1.200000000000001, rel_tol=0, abs_tol=0.01)


def test_digits_are_no_letters():
    # m08.md, Equation CLI with letters 54, words 11, sentences 1; Valid for: letters without digits
    assert math.isclose(m08.coleman_liau_index('The laboratory measured 1250 samples during 2019 and published 37 articles.'), 10.374545454545455, rel_tol=0, abs_tol=0.01)


def test_longer_text():
    # m08.md, Equation CLI with letters 164, words 19, sentences 2; commas, semicolon and brackets are no letters
    assert math.isclose(m08.coleman_liau_index('Scientific publications require considerable preparation; independent reviewers examine every manuscript carefully, (sometimes repeatedly). Afterwards the editors decide about publication.'), 31.837894736842106, rel_tol=0, abs_tol=0.01)
