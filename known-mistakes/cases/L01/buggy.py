# Test copy, not for real use: a function of textstat (MIT), changed on 24 December 2026, see ORIGIN.md. The original: https://github.com/textstat/textstat
"""Grade level of an English text from its letters, words and sentences."""
import re

RE_CONTRACTION_ENDINGS = r"[tsd]|ve|ll|re"
RE_NONCONTRACTION_APOSTROPHE = r"\'(?!" + RE_CONTRACTION_ENDINGS + ")"


def remove_punctuation(text, rm_apostrophe):
    """Get a copy of the text with punctuation removed.

    If the parameter `rm_apostrophe` is set to True, all punctuation is removed,
    including apostrophes.
    If the parameter `rm_apostrophe` is set to False, punctuation is removed with
    the exception of apostrophes in common English contractions.
    Hyphens are always removed.
    """
    if rm_apostrophe:
        # remove all punctuation
        punctuation_regex = r"[^\w\s]"
    else:
        # remove non-apostrophe single quotation marks
        text = re.sub(RE_NONCONTRACTION_APOSTROPHE, "", text)
        # remove all punctuation except apostrophes
        punctuation_regex = r"[^\w\s\']"

    return re.sub(punctuation_regex, "", text)


def count_words(text):
    """Count the number of words in a text.

    English contractions (e.g. "aren't") and hyphenated words are counted
    as one word.
    """
    return len(remove_punctuation(text, rm_apostrophe=False).split())


def count_letters(text):
    """Count letters in a text. Spaces are ignored."""
    # Ignore spaces
    text = re.sub(r"\s", "", text)
    return len(remove_punctuation(text, rm_apostrophe=True))


def count_sentences(text):
    """Count the sentences of the text.

    Returns 0 for an empty string, otherwise >= 1.
    """
    if len(text) == 0:
        return 0

    ignore_count = 0
    sentences = re.findall(r"\b[^.!?]+[.!?]*", text, re.UNICODE)
    for sentence in sentences:
        if count_words(sentence) <= 2:
            ignore_count += 1
    return max(1, len(sentences) - ignore_count)


def letters_per_word(text):
    """Calculate the average word length in letters."""
    try:
        return count_letters(text) / count_words(text)
    except ZeroDivisionError:
        return 0.0


def sentences_per_word(text):
    """Get the number of sentences per word."""
    try:
        return count_sentences(text) / count_words(text)
    except ZeroDivisionError:
        return 0.0


def coleman_liau_index(text):
    r"""Calculate the Coleman-Liaux index.

    Parameters
    ----------
    text : str
        A text string.

    Returns
    -------
    float
        The Coleman-Liaux index for `text`.

    Notes
    -----
    The Coleman-Liaux index is calculated as:

    .. math::

        (0.058*n\ letters/n\ words)-(0.296*n\ sentences/n\ words)-15.8

    """
    letters = letters_per_word(text) * 100
    sentences = sentences_per_word(text) * 100

    if letters == 0 or sentences == 0:
        return 0.0

    return (0.058 * letters) - (0.296 * sentences) - 15.8
