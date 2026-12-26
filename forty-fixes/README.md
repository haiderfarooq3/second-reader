# Forty wrong numbers, and what the tests had said

**Question:** maintainers of a research package fix a function that returned a wrong number without an error. What had the package's own tests said until then?

## Result

| Before the fix, the tests | Fixes |
|---|---|
| looked at something else (another branch, another input, only shape or type) | 21 |
| demanded the wrong number, so the fix had to change an expected value | 14 |
| didn't exist for this function | 4 |
| compared the right thing, but so loosely that both numbers passed | 1 |

Where had the 14 wrong expected values come from? In 7 cases nobody says. In 4 it was output of the package itself. In 2 it came from another program with the same mistake. In 1 the numbers were from the paper's authors and correct, but the column had the wrong name.

This doesn't make tests bad. What a test catches never gets into such a list. It says something smaller: where a wrong number survives for years, more tests of the same kind probably won't find it.

## What counts as a case

Written down before the search started. All five had to be true:

1. An open source package for research, in any field.
2. A merged change by the maintainers, or accepted by them, with a public diff.
3. Before it, valid input gave a wrong number. No crash, not only "not a number", no question of speed, display or taste.
4. The reason was in the calculation: constant, sign, exponent, unit, index, table entry, missing or doubled term, wrong branch.
5. The diff was read, including the test files.

## How they were found

Search on GitHub for merged changes with words like "wrong formula", "sign error", "wrong constant" or "factor of 2", also changelogs and old issues, in the order in which they came up. At most three per package. Everything that was opened and not taken is in `left-out.csv` with the reason, 54 entries.

AI agents (Claude Opus 5.6) did the search, read the diffs and chose the answers on 24 December 2026, one agent for P01 to P20 and one for P2-01 to P2-20. Nobody has gone through the 40 a second time, and no person has checked them yet.

## Weak points

- The packages are large, well tested and mostly Python. 20 of the 40 fixes are from 2026.
- The two searches weren't blind for their purpose: the agents knew the question. The rules and the list of what was left out are there so that you can check.
- Five of the second twenty were left over from the search for `known-mistakes`, among them both "didn't exist" cases of that half.
- "Too loose" is easy to miss. A fix rarely touches such a test, and nothing was run for this list.
- 11 of the 40 answers are marked `medium` and not `high` in the column `sure`.

## Columns of `fixes.csv`

| Column | Meaning |
|---|---|
| `id`, `field`, `package`, `link`, `year_fixed` | the case and the change that fixed it |
| `what_was_wrong` | in one line |
| `answer` | LOOKED ELSEWHERE, DEFENDED (demanded the wrong number), NO TEST, TOO LOOSE |
| `evidence` | the line of the test, or the old and the new expected value |
| `source_of_old_value` | where the old expected value came from, if anybody says so |
| `year_introduced` | when the wrong line came in, `?` if that wasn't easy to see |
| `sure` | how sure the agent was: high or medium |
| `where` | test file, docstring example or stored reference file. Only filled in for the second twenty |

Licence: CC BY 4.0. If one of the answers is wrong, please write to 1234haiderfarooq@gmail.com
