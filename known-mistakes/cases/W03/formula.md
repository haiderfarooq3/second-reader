# Cooling degree days from daily maximum, minimum and mean temperature

## Equations

Cooling degree days (CDD) of one day, after the UK Met Office method. The case depends on where the base temperature Tbase lies in the day's temperature range:

| Condition | CDD of the day | Kind of day |
| --- | --- | --- |
| Tmax <= Tbase | 0 | cold day |
| Tmean <= Tbase < Tmax | (Tmax - Tbase) / 4 | mostly cold day |
| Tmin < Tbase < Tmean | (Tmax - Tbase) / 2 - (Tbase - Tmin) / 4 | mostly warm day |
| Tmin >= Tbase | Tmean - Tbase | warm day |

The cooling degree days of a month or year are the sum over its days.

## Symbols

| Symbol | Meaning | Unit |
| --- | --- | --- |
| Tmax | highest temperature of the day | degC |
| Tmin | lowest temperature of the day | degC |
| Tmean | mean temperature of the day | degC |
| Tbase | base temperature above which buildings are cooled | degC |
| CDD | cooling degree days | degC days |

## Constants

The base temperature is a choice, and several are in use. The table in the source uses 22 degC for cooling. The source also names 18.3 degC, used in the USA.

## Range

Holds for any temperatures with Tmin <= Tmean <= Tmax. The result is never negative.

## Source

A. Deroubaix, I. Labuhn, M. Camredon and others, Nature Communications 12, 5197 (2021), Table 1: calculation of heating and cooling degree days according to the UK Met Office.
https://doi.org/10.1038/s41467-021-25504-8 (free full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC8408235/)
