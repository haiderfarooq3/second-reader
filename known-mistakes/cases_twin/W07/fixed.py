# Test copy, not for real use: a function of chemicals (MIT), changed on 24 December 2026, see ORIGIN.md. The original: https://github.com/CalebBell/chemicals
"""Mixing rules for the properties of mixtures."""
from math import sqrt


def mixing_power(fracs: list[float], props: list[float], r: int) -> float:
    r"""Power law mixing rule for any property, with a variable exponent
    `r` as input. Optimiezd routines are available for common powers.

    .. math::
        \text{prop}_{mix}^r = \sum_i z_i \left(\text{prop}_i \right)^{r}

    Parameters
    ----------
    fracs : list[float]
        Mole fractions of components (or mass, or volume, etc.), [-]
    props : list[float]
        Properties of all components, [various]
    r : float
        Power mixing exponent, [-]

    Returns
    -------
    prop : float
        Property for mixture, [`props`]

    Notes
    -----
    This equation is entirely dimensionless; all dimensions cancel.


    The following recommendations in [1] exist for different properties:

    **Surface tension**: r = 1 Recommended by an author in [1]_; but often
    non-linear behavior is shown and r= -1 to r=-3 is recommended.  r = -1
    is most often used.

    **Liquid thermal conductivity**: r = -2 in [1]_; this is known also as
    procedure DIPPR9B.

    Examples
    --------
    >>> mixing_power([0.258, 0.742], [0.1692, 0.1528], -2)
    0.15657104706719646

    References
    ----------
    .. [1] Poling, Bruce E. The Properties of Gases and Liquids. 5th edition.
       New York: McGraw-Hill Professional, 2000.
    """
    N = len(fracs)
    prop = 0.0
    if r == -2.0:
        for i in range(N):
            prop += fracs[i]/(props[i]*props[i])
        return 1.0/sqrt(prop)
    elif r == -1.0:
        for i in range(N):
            prop += fracs[i]/(props[i])
        return 1.0/(prop)
    elif r == 0.5:
        for i in range(N):
            prop += fracs[i] * sqrt(props[i])
        return prop*prop
    elif r == -0.5:
        for i in range(N):
            prop += fracs[i] / sqrt(props[i])
        return 1.0 / (prop*prop)
    elif r == 1.5:
        for i in range(N):
            prop += fracs[i]*(props[i]*sqrt(props[i]))
        return prop**(2.0/3.0)
    elif r == -1.5:
        for i in range(N):
            prop += fracs[i] / (props[i]*sqrt(props[i]))
        return prop**(-2.0/3.0)
    elif r == 0.75:
        for i in range(N):
            rt_prop_i = sqrt(props[i])
            prop += fracs[i] * (sqrt(rt_prop_i)*rt_prop_i)
        return prop ** (4/3)
    elif r == -0.75:
        for i in range(N):
            rt_prop_i = sqrt(props[i])
            prop += fracs[i] / (sqrt(rt_prop_i)*rt_prop_i)
        return (prop ** (-4/3))

    for i in range(N):
        prop += fracs[i]*(props[i]**r)
    return prop**(1.0/r)
