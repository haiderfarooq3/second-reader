# Wind chill index of the Canadian weather service

## Equation

    W = 13.12 + 0.6215 * Tair - 11.37 * V^0.16 + 0.3965 * Tair * V^0.16

## Symbols

| Symbol | Meaning | Unit |
| --- | --- | --- |
| W | wind chill index | on the Celsius scale |
| Tair | air temperature | degC |
| V | wind speed at 10 metres above the ground | km/h (1 m/s = 3.6 km/h) |

## Constants

13.12, 0.6215, 11.37, 0.3965 and the exponent 0.16, valid only for degC and km/h. In the USA the same index is written with other constants for degrees Fahrenheit and miles per hour.

## Range

Air temperature 0 degC or lower and wind of 5 km/h or more. For wind above 0 but below 5 km/h the weather service uses a different equation, not covered here.

## Source

Environment and Climate Change Canada, Historical Climate Data, Glossary, entry Wind Chill, equation 1.
https://climate.weather.gc.ca/glossary_e.html
