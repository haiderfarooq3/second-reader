# Test copy, not for real use: a function of thermofeel (Apache-2.0), changed on 24 December 2026, see ORIGIN.md. The original: https://github.com/ecmwf/thermofeel
"""Wind chill index."""


def calculate_wind_chill(t2m, va):
    """
    Wind Chill
    :param t2m: 2m Temperature [K]
    :param va: wind speed at 10 meters [m/s]
    returns wind chill [°C]
     http://www.ec.gc.ca/meteo-weather/default.asp?lang=n&n=5FBF816A-1#wc6
    """
    tc = t2m - 273.15  # kelvin_to_celsius(tk)
    va = va * 3.6  # convert to kilometers per hour
    windchill = 13.12 + 0.6215 * tc - 11.37 * va**0.16 + 0.3965 * tc * va**0.16
    return windchill
