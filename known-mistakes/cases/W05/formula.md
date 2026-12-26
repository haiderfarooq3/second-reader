# Humidex, the heat index of the Canadian weather service

## Equations

    humidex = Tair + h
    h = 0.5555 * (e - 10.0)
    e = 6.11 * exp[ 5417.7530 * ( 1/273.15 - 1/Tdew ) ]

exp is the exponential function (exp(1) = 2.71828).

## Symbols

| Symbol | Meaning | Unit |
| --- | --- | --- |
| humidex | perceived temperature | degC |
| Tair | air temperature | degC |
| h | correction for humidity | degC |
| e | vapour pressure of the air | hPa (= mbar) |
| Tdew | dew point temperature, in degC + 273.15 | K |

## Constants

| Constant | Meaning |
| --- | --- |
| 0.5555 degC/hPa | close to 5/9 |
| 6.11 hPa | vapour pressure at the freezing point |
| 5417.7530 K | rounded constant from the molecular weight of water, the latent heat of evaporation and the gas constant |
| 273.15 K | 0 degC |

Some versions of the formula use 273.16 K, the triple point of water, instead of 273.15 K. That changes the humidex by less than 0.02 degC.

## Range

The weather service reports humidex when the air is at 20 degC or warmer and the humidex is at least 1 degree above the air temperature.

## Source

Environment and Climate Change Canada, Historical Climate Data, Glossary, entry Humidex.
https://climate.weather.gc.ca/glossary_e.html
