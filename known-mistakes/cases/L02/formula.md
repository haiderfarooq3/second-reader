# Fractions of the species of a polyprotic acid

An acid with N protons, HnA with n = N, exists in water as N + 1 species. Species j has lost j protons (j = 0 is the fully protonated acid, j = N the fully deprotonated anion). At a given pH the fraction of each species depends only on the acidity constants.

## Diprotic acid H2A

    D = [H+]^2 + Ka1 [H+] + Ka1 Ka2

    f(H2A)  = [H+]^2      / D
    f(HA-)  = Ka1 [H+]    / D
    f(A2-)  = Ka1 Ka2     / D

## Any number of protons

    a_j = (k_j / x^j) * a_0
    a_0 = 1 / ( 1 + k_1/x + k_2/x^2 + ... + k_N/x^N )

with x = [H+] and the cumulative constants (products of the acidity constants)

    k_0 = 1
    k_1 = K1
    k_2 = K1 * K2
    k_3 = K1 * K2 * K3
    ...
    k_N = K1 * K2 * ... * KN

For N = 2 this is the diprotic form above with numerator and denominator divided by [H+]^2. The fractions of all species add up to 1.

## Symbols

| symbol | meaning | unit |
|---|---|---|
| [H+], x | hydrogen ion concentration, 10^(-pH) | mol/L |
| Ka1, Ka2, K1 ... KN | stepwise acidity constants, 10^(-pKa), in the order in which the protons leave (K1 is the largest) | mol/L |
| k_j | cumulative constant of step j | (mol/L)^j |
| f, a_j | fraction of the total acid present as species j | none, 0 to 1 |

## Example given in the first source

Ka1 = 10^-5, Ka2 = 10^-8: the curves of neighbouring species cross exactly at the pKa values, pH 5 and pH 8.

## Valid for

Equilibrium in dilute solution, with concentrations in place of activities. There are no other constants.

## Sources

- McCord P., University of Texas at Austin, Fraction of Species: http://mccord.cm.utexas.edu/courses/acidbase/trainer/fraction-of-species.pdf
- Aqion, Acid-Base Systems, a Mathematical Toolkit, equations (4) and (5), general N: https://aqion.de/en/site/38
- Evans J., University of Massachusetts Boston, Chapter 9 notes, Polyprotic Acids and Bases, derivation from the mass balance: https://alpha.chem.umb.edu/chemistry/ch311/evans/Ch%209%20notes.pdf
