# Score test for a difference of two proportions with a non-zero null value

Two independent binomial samples: x1 successes out of n1, x2 successes out of n2. The null hypothesis is p1 - p2 = delta. The variance in the test statistic uses the maximum likelihood estimates of p1 and p2 under the restriction that their difference is delta.

## Test statistic

    T(delta) = (d_hat - delta) / sqrt(Var(delta))

    d_hat = p1_hat - p2_hat,   p1_hat = x1/n1,   p2_hat = x2/n2

    Var(delta) = [n / (n - 1)] * [ p1t (1 - p1t) / n1  +  p2t (1 - p2t) / n2 ]

The factor n/(n - 1) is the bias correction of Miettinen and Nurminen. The version without it (factor 1) is also in use (Farrington-Manning test, Mee's interval), so a result has to say which one was used.

## Restricted estimates p1t and p2t

They maximise the likelihood under p1t - p2t = delta. That means p1t is the root in the allowed range of

    x1/p1t - (n1 - x1)/(1 - p1t) + x2/p2t - (n2 - x2)/(1 - p2t) = 0,   p2t = p1t - delta

Multiplied out this is a cubic a p^3 + b p^2 + c p + d = 0 in p = p1t with the closed-form solution

    p1t = 2 u cos(w) - b/(3a)
    p2t = p1t - delta

    w = (pi + arccos(v / u^3)) / 3
    v = b^3/(3a)^3 - b c/(6a^2) + d/(2a)
    u = sign(v) * sqrt( b^2/(3a)^2 - c/(3a) )

    a = 1 + theta
    b = -( 1 + theta + p1_hat + theta p2_hat + delta (theta + 2) )
    c = delta^2 + delta (2 p1_hat + theta + 1) + p1_hat + theta p2_hat
    d = -p1_hat delta (1 + delta)
    theta = n2/n1

For delta = 0 both restricted estimates are the pooled proportion (x1 + x2)/(n1 + n2).

## Symbols

| symbol | meaning | unit |
|---|---|---|
| x1, x2 | number of successes | count |
| n1, n2, n = n1 + n2 | sample sizes | count |
| p1_hat, p2_hat | observed proportions | none, 0 to 1 |
| delta | difference p1 - p2 under the null hypothesis | none, -1 to 1 |
| p1t, p2t | restricted maximum likelihood estimates | none, 0 to 1 |
| T | test statistic, compared with the standard normal distribution | none |

## Confidence limits

The 100(1 - alpha)% score limits are the two values of delta where |T(delta)| = z(alpha/2). For 95% limits z = 1.959964.

## Valid for

Two independent binomial samples, -1 < delta < 1. The normal distribution of T is a large-sample approximation.

## Sources

- SAS/STAT User's Guide, The FREQ Procedure, sections "Miettinen-Nurminen (Score) Confidence Limits" and "Farrington-Manning (Score) Test" (statistic, variance and the closed form above): https://documentation.sas.com/api/collections/pgmsascdc/v_074/docsets/statug/content/freq.pdf?locale=en
- The manual cites: Miettinen O., Nurminen M. (1985), Comparative analysis of two rates, Statistics in Medicine 4, 213-226 (pp. 215-216); Farrington C. P., Manning G. (1990), Test statistics and sample size formulae for comparative binomial trials with null hypothesis of non-zero risk difference or non-unity relative risk, Statistics in Medicine 9, 1447-1454 (p. 1453).
- Published limits: Newcombe R. G. (1998), Interval estimation for the difference between independent proportions: comparison of eleven methods, Statistics in Medicine 17, 873-890, Table II.
