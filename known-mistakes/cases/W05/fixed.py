# Test copy, not for real use: a function of thermofeel (Apache-2.0), changed on 24 December 2026, see ORIGIN.md. The original: https://github.com/ecmwf/thermofeel
"""Heat index humidex."""
import math


def calculate_humidex(t2m, td):
    """
    humidex - heat index used by the Canadian Meteorological Service
    :param t2m: 2m temperature [K]
    :param td: dew point temperature [K]
    returns humidex [°C]
    http://www.csgnetwork.com/canhumidexcalc.html
    """
    e = 6.11 * math.exp(5417.7530 * ((1 / 273.15) - (1 / td)))
    h = 0.5555 * (e - 10.0)
    humidex = (t2m + h) - 273.15
    return humidex
