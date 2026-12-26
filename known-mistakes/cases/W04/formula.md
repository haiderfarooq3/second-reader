# Saturation vapour pressure over water (Wexler equation, coefficients for the ITS-90 temperature scale)

## Equation

    ln(es) = g0*T^-2 + g1*T^-1 + g2 + g3*T + g4*T^2 + g5*T^3 + g6*T^4 + g7*ln(T)

ln is the natural logarithm.

## Symbols

| Symbol | Meaning | Unit |
| --- | --- | --- |
| es | saturation vapour pressure of pure water vapour over water | Pa (100 Pa = 1 hPa) |
| T | temperature, T = t + 273.15 for t in degC | K |

## Constants (ITS-90)

| Coefficient | Value |
| --- | --- |
| g0 | -2.8365744e3 |
| g1 | -6.028076559e3 |
| g2 | 1.954263612e1 |
| g3 | -2.737830188e-2 |
| g4 | 1.6261698e-5 |
| g5 | 7.0229056e-10 |
| g6 | -1.8680009e-13 |
| g7 | 2.7150305 |

Two sets of coefficients are in use. Wexler's original ones of 1976 belong to the older IPTS-68 temperature scale; the ones above belong to ITS-90. The two scales differ by at most 26 mK between -100 and +100 degC.

The coefficients are set so that the pressure at the triple point of water (T = 273.16 K, 0.01 degC) is 611.657 Pa.

## Range

Wexler's equation is defined for 0 to 100 degC. The coefficients above were fitted to values from -100 to +200 degC, so the equation is also used outside 0 to 100 degC. Over ice a different equation applies. The pressure of water vapour mixed with air is slightly higher (the enhancement factor); that isn't part of this equation.

## Source

B. Hardy: ITS-90 Formulations for Vapor Pressure, Frostpoint Temperature, Dewpoint Temperature, and Enhancement Factors in the Range -100 to +100 C. Proceedings of the Third International Symposium on Humidity & Moisture, Teddington, London, England, April 1998. Equation 2 and the coefficients on pages 2 and 3.
https://www.decatur.de/javascript/dew/resources/its90formulas.pdf

Based on A. Wexler: Vapor Pressure Formulation for Water in Range 0 to 100 degC. A Revision. Journal of Research of the National Bureau of Standards 80A (1976), 775-785.
