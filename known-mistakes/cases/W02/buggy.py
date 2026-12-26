# Test copy, not for real use: a function of MetPy (BSD-3-Clause), changed on 24 December 2026, see ORIGIN.md. The original: https://github.com/Unidata/MetPy
r"""Calculations related to turbulence and time series perturbations."""
import math


def get_perturbation(ts):
    r"""Compute the perturbation from the mean of a time series.

    Parameters
    ----------
    ts : sequence of float
         The time series from which you wish to find the perturbation
         time series (perturbation from the mean).

    Returns
    -------
    list of float
        The perturbation time series.

    Notes
    -----
    The perturbation time series produced by this function is defined as
    the perturbations about the mean:

    .. math:: x(t)^{\prime} = x(t) - \overline{x(t)}

    """
    mean = sum(ts) / len(ts)
    return [x - mean for x in ts]


def tke(u, v, w, perturbation=False):
    r"""Compute turbulence kinetic energy.

    Compute the turbulence kinetic energy (e) from the time series of the
    velocity components.

    Parameters
    ----------
    u : sequence of float
        The wind component along the x-axis
    v : sequence of float
        The wind component along the y-axis
    w : sequence of float
        The wind component along the z-axis
    perturbation : bool, optional
                   True if the `u`, `v`, and `w` components of wind speed
                   supplied to the function are perturbation velocities.
                   If False, perturbation velocities will be calculated by
                   removing the mean value from each component.

    Returns
    -------
    float
        The corresponding turbulence kinetic energy value

    See Also
    --------
    get_perturbation : Used to compute perturbations if `perturbation`
                       is False.

    Notes
    -----
    Turbulence Kinetic Energy is computed as:

    .. math:: e = 0.5 \sqrt{\overline{u^{\prime2}} +
                            \overline{v^{\prime2}} +
                            \overline{w^{\prime2}}},

    where the velocity components

    .. math:: u^{\prime}, v^{\prime}, u^{\prime}

    are perturbation velocities. For more information on the subject, please
    see Garratt (1994).

    """
    if not perturbation:
        u = get_perturbation(u)
        v = get_perturbation(v)
        w = get_perturbation(w)

    u_cont = sum(x**2 for x in u) / len(u)
    v_cont = sum(x**2 for x in v) / len(v)
    w_cont = sum(x**2 for x in w) / len(w)

    return 0.5 * math.sqrt(u_cont + v_cont + w_cont)
