# Yule's K, a measure of vocabulary richness

Yule's K (1944) says how often words repeat in a text. The larger K is, the less rich the vocabulary.

## Equation

    K = C * (S2 - S1) / S1^2

    S1 = N = sum over m of  m * V(m, N)
    S2     = sum over m of  m^2 * V(m, N)

Written with the relative frequencies this is the same as

    K = C * [ -1/N + sum over m = 1 ... mmax of  V(m, N) * (m/N)^2 ]

    C = 10^4

## Symbols

| symbol | meaning | unit |
|---|---|---|
| N | total number of words (tokens) in the text | count |
| V(m, N) | number of different words (types) that occur exactly m times | count |
| mmax | the largest frequency of any word | count |
| C | constant that enlarges the value, set by Yule to 10^4 | none |
| K | Yule's K | none |

## Example given in the source

A text of 10 words. If all 10 words are different, S2 = 1 x 1 x 10 = 10. If all 10 words are the same, S2 = 10 x 10 x 1 = 100.

## Valid for

Any text with N >= 1. Measured values depend on how words are counted (upper and lower case, hyphens, numbers), so published values for a book can differ slightly between authors.

## Source

Tanaka-Ishii K., Aihara S. (2015), Computational Constancy Measures of Texts: Yule's K and Renyi's Entropy, Computational Linguistics 41(3), section 2.1.1, equation (1). https://aclanthology.org/J15-3004.pdf

The paper cites Yule G. U. (1944), The Statistical Study of Literary Vocabulary, Cambridge University Press, for the original definition.
