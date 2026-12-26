# Dark energy density for an equation of state that is linear in redshift

Dark energy with pressure P and density rho has the equation of state w = P/rho (units with c = 1). When w depends on redshift, the density follows from energy conservation in an expanding universe.

## General equation

    rho(z) / rho(0) = exp( 3 * integral from 0 to z of [1 + w(z')] / (1 + z') dz' )

## Linear model

    w(z) = w0 + w' z

The integral then has a closed form:

    rho(z) / rho(0) = (1 + z)^( 3 (1 + w0 - w') ) * exp( 3 w' z )

Step by step: [1 + w0 + w' z'] / (1 + z') = w' + (1 + w0 - w') / (1 + z'). The integral from 0 to z is w' z + (1 + w0 - w') ln(1 + z). Multiply by 3 and take the exponential.

## Symbols

| symbol | meaning | unit |
|---|---|---|
| z | redshift | none |
| w0 | equation of state today (z = 0) | none |
| w' | slope dw/dz, constant in this model | none |
| rho(z)/rho(0) | dark energy density relative to today | none |

There are no numerical constants apart from the factors 3 and 1. A cosmological constant has w0 = -1 and w' = 0, and its density ratio is 1 at every redshift.

## Valid for

Low redshift. The linear form grows without limit, and Linder points out that it is not suited to high redshift; it is normally used for z up to about 1.

## Source

Linder E. V. (2003), Exploring the Expansion History of the Universe, Physical Review Letters 90, 091301. https://arxiv.org/abs/astro-ph/0208512
