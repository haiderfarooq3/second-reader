# Weighted power mean (power-law mixing rule)

## Equation

The weighted mean M(r) of n numbers a1, ..., an with weights p1, ..., pn (DLMF equation 1.2.21):

    M(r) = ( p1*a1^r + p2*a2^r + ... + pn*an^r )^(1/r)

As a mixing rule, the a_j are the property of each component, the p_j are the fractions of the components in the mixture, and M(r) is the property of the mixture.

## Symbols

| Symbol | Meaning | Unit |
| --- | --- | --- |
| a_j | property of component j, nonnegative | any unit |
| p_j | fraction (weight) of component j, positive; all p_j add up to 1 | - |
| r | exponent, any real number except 0 | - |
| M(r) | weighted mean, property of the mixture | same unit as a_j |

## Constants

None.

## Range

All a_j >= 0 and r not 0. If r is negative and one of the a_j is 0, then M(r) = 0 (equation 1.2.22). For equal weights, M(1) is the arithmetic mean and M(-1) the harmonic mean (equation 1.2.25). As r grows without limit, M(r) approaches the largest a_j; as r falls without limit, the smallest (equations 1.2.23 and 1.2.24).

## Source

NIST Digital Library of Mathematical Functions, section 1.2(iv) Means, equations 1.2.20 to 1.2.25.
https://dlmf.nist.gov/1.2#iv
