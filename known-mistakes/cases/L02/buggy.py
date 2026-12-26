# Test copy, not for real use: a function of pyEQL (LGPL-3.0), changed on 24 December 2026, see ORIGIN.md. The original: https://github.com/KingsburyLab/pyEQL
"""Methods for chemical equilibrium calculations (acid/base)."""
import logging

logger = logging.getLogger(__name__)


def alpha(n, pH, pKa_list):
    r"""Returns the acid-base distribution coefficient (alpha) of an acid in the
        n-deprotonated form at a given pH.

    Parameters
    ----------
    n : int
        The number of protons that have been lost by the desired form of the
        acid. Also the subscript on the alpha value. E.g. for bicarbonate
        (HCO3-), n=1 because 1 proton has been lost from the fully-protonated
        carbonic acid (H2CO3) form.
    pH : float or int
            The pH of the solution.
    pKa_list : list of floats or ints
                The pKa values (negative log of equilibrium constants) for the acid
                of interest. There must be a minimum of n pKa values in the list.

    Returns
    -------
        float
            The fraction of total acid present in the specified form.

    Notes
    -----
        The acid-base coefficient is calculated as follows: [stm]_

        .. math::

            \alpha_n = \frac{term_n}{[H+]^n + k_{a1}[H+]^{n-1} + k_{a1}k_{a2}[H+]^{n-2} ... k_{a1}k_{a2}...k_{an} }

        Where :math: 'term_n' refers to the nth term in the denominator, starting from 0

    References
    ----------
        .. [stm] Stumm, Werner and Morgan, James J. Aquatic Chemistry, 3rd ed, pp 127-130. Wiley Interscience, 1996.

    Examples:
    --------
    >>> alpha(1,8,[4.7]) #doctest: +ELLIPSIS
    0.999...

    The sum of all alpha values should equal 1

    """
    # generate an error if no pKa values are specified
    if len(pKa_list) == 0:
        logger.error("No pKa values given. Cannot calculate distribution coeffiicent.")
        return None

    # generate an error if n > number of pKa values
    if len(pKa_list) < n:
        logger.error("Insufficient number of pKa values given. Cannot calculate distribution coeffiicent.")
        return None

    # convert pH to hydrogen ion concentration
    Hplus = 10**-pH

    # determine how many protons the acid has
    num_protons = len(pKa_list)

    # build a list of terms where the term subscript corresponds to the list index
    terms_list = []
    k_term = 1

    # the 'item' index counts from 0 to the number of protons, inclusive
    for item in range(num_protons + 1):
        # multiply the preceding k values together
        for i in range(len(pKa_list[:item])):
            k_term *= 10 ** -pKa_list[i]

        # add the term to the list
        terms_list.append(k_term * Hplus ** (num_protons - item))

    # build the expression
    numerator = terms_list[n]
    denominator = 0
    for item in terms_list:
        denominator += item

    # return the desired distribution factor
    alpha = numerator / denominator
    return alpha
