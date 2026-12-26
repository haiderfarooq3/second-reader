# Coleman-Liau index

The index gives the U.S. school grade that is needed to understand an English text. It uses letters instead of syllables.

## Equation

    CLI = 0.0588 * L - 0.296 * S - 15.8

## Symbols

| symbol | meaning | unit |
|---|---|---|
| L | average number of letters per 100 words: letters / words * 100 | letters per 100 words |
| S | average number of sentences per 100 words: sentences / words * 100 | sentences per 100 words |
| CLI | grade level | U.S. school grade |

Constants: 0.0588, 0.296 and 15.8.

## Published examples (grade rounded to the nearest whole number)

| text | grade |
|---|---|
| There are more things in Heaven and Earth, Horatio, than are dreamt of in your philosophy. | 9 |
| Would you like them here or there? I would not like them here or there. I would not like them anywhere. | 2 |

## Valid for

English prose. Letters are the letters of the alphabet, without spaces, digits and punctuation. The index is a linear fit, so very short or very simple texts can give a value below 1, and the counts depend on how a program splits words and sentences (hyphens, abbreviations, very short sentences). The source of the examples counts every ".", "!" or "?" as the end of a sentence.

## Sources

- Harvard CS50, problem set "Readability" (equation, definitions of L and S, examples): https://cs50.harvard.edu/x/2024/psets/2/readability/
- Original paper: Coleman M., Liau T. L. (1975), A computer readability formula designed for machine scoring, Journal of Applied Psychology 60(2), 283-284. https://doi.org/10.1037/h0076540
