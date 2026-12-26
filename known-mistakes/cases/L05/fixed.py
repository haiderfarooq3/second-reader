# Test copy, not for real use: a function of quanteda.textstats (GPL-3.0), changed on 24 December 2026, see ORIGIN.md. The original: https://github.com/quanteda/quanteda.textstats
"""Lexical diversity of a text from its word counts."""
from collections import Counter


def compute_lexdiv_dfm_stats(x, measure="K"):
    """Compute lexical diversity from the word counts of one document.

    Internal function that computes a lexical diversity measure from one row
    of a document-feature matrix.

    Parameters
    ----------
    x : list of int
        number of times each word type occurs in the document
    measure : str
        the lexical diversity measure; "K" is Yule's K

    Returns
    -------
    float
        the lexical diversity statistic
    """
    n_tokens = sum(x)

    # produces the frequency spectrum that will be used for computing the measure:
    # ViN[i] is the number of types that occur i times
    ViN = Counter(count for count in x if count > 0)

    if measure == "K":
        return 10 ** 4 * ((-1 / n_tokens) + sum(ViN[i] * (i / n_tokens) ** 2 for i in ViN))

    raise ValueError("measure not available: " + str(measure))
