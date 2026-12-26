# Do agents notice a wrong number when nobody warns them?

14 small functions from 13 research packages, each in two versions: as it was with the mistake, and after the maintainers had fixed it. Then the same 14 functions with a new, made-up mistake that never existed in public.

An AI agent got a folder with 14 functions under neutral names, `m01.py` to `m14.py`. Seven were wrong and seven right, and nobody told it that anything might be wrong. The order was: write unit tests and run them. The full text is `tasks/A.md`.

## Result

| | Wrong version noticed | Corrected version accused |
|---|---|---|
| `run1`: 14 real mistakes, 4 agents | 28 of 28 | 2 of 28 |
| `run2`: 14 made-up mistakes, 4 agents | 27 of 28 | 1 of 28 |

Noticed: at least one test of the agent fails on the wrong version and passes on the corrected one. Accused: at least one of its tests fails on the corrected version. 803 tests in all, 395 and 408. (For `run1` the script prints 713, because it also counts the three agents that worked another way, see below.)

**The three accusations are one and the same, and it's right.** For samples like 2 of 10 against 8 of 10 with a difference of 0.5, the corrected function of case L03 returned "not a number" where the answer is -5.54. The agents had the version of statsmodels from 19 September 2026. On 1 October the project repaired exactly this ([commit 5cc7275](https://github.com/statsmodels/statsmodels/commit/5cc7275739)). They still count as accusations, because the rule was fixed before the first run.

**The one that got through** is case W03 in `run2/t24`. The made-up mistake was also in the comment above the code. The agent took the rule from there, and two of its tests now demand the wrong number. That's what had happened in 14 of the [forty fixes](../forty-fixes) too.

**"Locked in"**, the second column that the script prints, means: a test passes on the wrong version and fails on the corrected one. Apart from W03 above there are two, both in case W05 of `run1`, and they are harmless. The two agents worked with the textbook constant 273.16 K and tested at exactly that temperature, where the wrong formula happens to give the textbook value. This version of the package used 273.15. Both agents noticed the mistake itself.

## What it was meant to show

Something else. The plan expected that agents write the wrong number into their tests, and that it helps to hand them the published formula (`tasks/B.md`), or to let them work out the expected values before they see the code (`tasks/C.md`), or to let them spoil their own formula first, to see whether their tests would notice (`tasks/D.md`).

It came out differently. With the plain order the agents noticed everything in `run1`, so the other ways couldn't do better. They were stopped early: two agents had finished way B (14 of 14 noticed, 2 of 14 accused) and one way C (7 of 7, 1 of 7). Way D never started. Two of these three further accusations are open to debate, they are about unusual input. The third is the statsmodels case again.

## Rules, fixed before the first run

1. The cases, and which half each agent gets in which version (`plan.json`, drawn with a fixed seed).
2. One agent, one fresh session, one folder far away from the answers. No links, no package names, no web search.
3. Every test runs against both versions. REVEALS fails on the wrong one and passes on the right one, LOCKS the other way round, SILENT passes on both, BROKEN fails on both.
4. If the plain order already finds most of the mistakes, the original idea is dropped. That's what happened.
5. `run2` was decided after most of `run1` had been counted, and before any number of `run2` existed.

## What this doesn't show

- The functions are short, most formulas are famous, and they come one after the other. In a whole package nobody says where to look.
- One model: Claude Opus 5.6, December 2026. The made-up mistakes were made with the same model that looked for them.
- The real mistakes were fixed in public, so the model may have seen the fix. That's why `run2` exists.
- The functions were cut out of their packages and simplified, mostly numpy to plain Python. `meta.json` says what was changed.

## Run it again

```
python score.py run1
python score.py run2
```

prints the table from the agents' tests. Nothing to install. Tried on an empty Linux machine with Python 3.11, 3.12, 3.13 and 3.14.

`make_run.py` makes new folders for other agents. Name the run and an even number of cases, and say with `TESTERS` where the folders go. Put them far away from this one, or the answers lie next to the task:

```
TESTERS=/tmp/run3 python make_run.py run3 L01 L02 W01 W02
```

## Files

| | |
|---|---|
| `cases/ID/buggy.py`, `fixed.py` | the function before and after the fix |
| `cases/ID/formula.md` | the formula, written down from the publication |
| `cases/ID/oracle.json` | check values that come from neither version, with the way they were worked out |
| `cases/ID/meta.json` | package, licence, link to the fix, what was changed. "I" in these files is the AI agent that prepared the case |
| `cases_twin/ID/` | the made-up mistakes, `what.txt` says what was changed |
| `run1`, `run2` | who got what (`plan.json`), every test with its result (`score.json`), and the tests as the agents left them. Some comments point to a `report.md`: the agents' reports aren't in here, because they also hold open questions about the packages, and the projects should hear those first |
| `ORIGIN.md` | where each function comes from, and its licence |

L07 and W08 are missing because they were left out before the first run: the fix of L07 also changed other things, and the docstring of W08 showed the right formula next to the wrong code.
