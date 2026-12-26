# Chao1 estimate of the number of species, its variance and confidence interval

A sample of N individuals contains S_obs species. f1 is the number of species seen exactly once (singletons), f2 the number seen exactly twice (doubletons).

## Estimate

Classic form, needs f2 > 0:

    S = S_obs + f1^2 / (2 f2)

Bias-corrected form, always defined:

    S = S_obs + f1 (f1 - 1) / (2 (f2 + 1))

## Variance

Classic form, f1 > 0 and f2 > 0:

    var(S) = f2 * [ (1/2) (f1/f2)^2 + (f1/f2)^3 + (1/4) (f1/f2)^4 ]

Bias-corrected form, f1 > 0 and f2 > 0:

    var(S) = f1 (f1 - 1) / (2 (f2 + 1))
           + f1 (2 f1 - 1)^2 / (4 (f2 + 1)^2)
           + f1^2 f2 (f1 - 1)^2 / (4 (f2 + 1)^4)

No doubletons, f1 > 0 and f2 = 0:

    var(S) = f1 (f1 - 1) / 2 + f1 (2 f1 - 1)^2 / 4 - f1^4 / (4 S)

## Confidence interval

With singletons (log-normal interval of Chao 1987):

    T = S - S_obs
    K = exp( z * sqrt( ln( 1 + var(S) / T^2 ) ) )
    lower = S_obs + T / K
    upper = S_obs + T * K

Without singletons:

    P = exp(-N / S_obs)
    lower = max( S_obs, S_obs/(1 - P) - z * sqrt( S_obs P / (1 - P) ) )
    upper = S_obs/(1 - P) + z * sqrt( S_obs P / (1 - P) )

## Symbols

| symbol | meaning | unit |
|---|---|---|
| S_obs | species observed in the sample | count |
| f1, f2 | species observed once, twice | count |
| N | individuals in the sample | count |
| S | estimated number of species | count |
| z | quantile of the standard normal distribution, 1.96 for 95% | none |

ln is the natural logarithm.

## Valid for

Abundance counts of a random sample of individuals. S is a lower bound for the true number of species. Some authors multiply the f1 terms by (N - 1)/N; the forms above, without that factor, are the ones in the sources listed first.

## Sources

- Gotelli N. J., Colwell R. K. (2011), Estimating species richness, chapter 4 in Biological Diversity: Frontiers in Measurement and Assessment, Oxford University Press (both estimates, variance of the classic form): https://gwern.net/doc/statistics/order/capture/2011-gotelli.pdf
- StatsDirect help, Diversity of Classes (classic estimate, its variance, log-normal interval, and a worked example): https://www.statsdirect.com/help//nonparametric_methods/diversity.htm
- mothur manual, Chao (variance of the bias-corrected form, both intervals): https://mothur.org/wiki/chao
- Genstat manual, ECNPESTIMATE (variance without doubletons): https://genstat21.kb.vsni.co.uk/knowledge-base/ecnpesti
- With the factor (n - 1)/n: Pan H.-Y., Chao A., Foissner W. (2009), A nonparametric lower bound for the number of species shared by multiple communities, equations 2.5 and 2.6: https://pmc.ncbi.nlm.nih.gov/articles/PMC2899312
- Original papers named there: Chao A. (1984), Scandinavian Journal of Statistics 11, 265-270; Chao A. (1987), Biometrics 43, 783-791.
