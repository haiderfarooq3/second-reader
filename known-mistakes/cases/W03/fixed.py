# Test copy, not for real use: a function of xclim (Apache-2.0), changed on 24 December 2026, see ORIGIN.md. The original: https://github.com/Ouranosinc/xclim
"""Degree-day indices from daily temperatures."""


def cooling_degree_days_approximation(tasmax, tasmin, tas, thresh=18.0):
    """
    Cooling degree days approximation.

    A more robust approximation of cooling degree days as a function of the daily cycle of temperature.

    Parameters
    ----------
    tasmax : sequence of float
        Maximum daily temperature [degC].
    tasmin : sequence of float
        Minimum daily temperature [degC].
    tas : sequence of float
        Mean daily temperature [degC].
    thresh : float
        Temperature threshold above which air is cooled [degC].

    Returns
    -------
    float
        Approximation of cooling degree days, summed over all days [degC days].

    References
    ----------
    Spinoni et al. (2018)
    """
    # Where tasmax < thresh; CDD = 0
    # Where tas <= thresh <= tasmax; CDD = (tasmax - tasmin)/4
    # Where tasmin < thresh <= tas; CDD = [(tasmax - thresh)/2 - (thresh - tasmin)/4]
    # Where tasmin >= thresh; CDD = tas - thresh
    cdd = 0.0
    for tx, tn, tg in zip(tasmax, tasmin, tas):
        if tx < thresh:
            day = 0
        elif tn < thresh:
            if tg <= thresh:
                day = (tx - thresh) / 4
            else:
                day = (tx - thresh) / 2 - (thresh - tn) / 4
        else:
            day = tg - thresh
        cdd += day
    return cdd
