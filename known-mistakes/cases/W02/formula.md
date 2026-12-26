# Turbulence kinetic energy from wind measurements

## Equations

Each wind component is split into its mean over the averaging period and the turbulent part (the perturbation):

    u' = u - mean(u)
    v' = v - mean(v)
    w' = w - mean(w)

Turbulence kinetic energy per unit mass (Stull, equation 18.28a):

    TKE/m = 1/2 * [ mean(u'^2) + mean(v'^2) + mean(w'^2) ]

The mean squares of the perturbations are the variances of the wind components, so the same quantity can be written with the standard deviations sigma:

    TKE/m = 1/2 * [ sigma_u^2 + sigma_v^2 + sigma_w^2 ]

## Symbols

| Symbol | Meaning | Unit |
| --- | --- | --- |
| u, v, w | wind components along x, y and z | m/s |
| u', v', w' | perturbations about the mean | m/s |
| mean( ) | average over the averaging period | |
| sigma | standard deviation of a wind component (divided by the number of samples, not by the number minus one) | m/s |
| TKE/m | turbulence kinetic energy per unit mass | m2/s2 (= J/kg) |

## Constants

Only the factor 1/2.

## Range

Holds for any wind record. The value depends on the averaging period, because the mean defines what counts as turbulence.

## Source

R. Stull: Practical Meteorology: An Algebra-based Survey of Atmospheric Science, version 1.02b. University of British Columbia, 2017. Chapter 18, The Atmospheric Boundary Layer, equation 18.28a.
https://www.eoas.ubc.ca/books/Practical_Meteorology/
