# Second reader: a pilot

Does the code still say what the paper says? In December 2026 AI agents compared formulas in research packages with the publications they come from. This folder holds the parts of that pilot that can be public already.

**How far this goes:** a few days of work by AI agents (Claude Opus 5.6) that Haider Farooq runs. The agents planned the pilot, did the reading, the searching and the counting, and wrote these pages. He hasn't checked the cases himself, and nobody from the fields has confirmed anything in here yet. Please read the numbers that way.

## What's in here

| Folder | What it is |
|---|---|
| `forty-fixes/` | 40 wrong numbers that the maintainers of 24 packages had found and fixed, and what each package's own tests had said until then. Also the 54 candidates that were left out, with the reason |
| `known-mistakes/` | 14 real mistakes and 14 made-up ones in small Python files, the tests that agents wrote for them without being warned, and the script that counts |
| `source-record/` | A plain table for "this formula, this paper, equation 11, compared on this day", a short script that notices when the code has changed since, and the instructions the agents work with |
| `LICENSES/` | Licences of the packages that the 14 functions come from |

## The numbers in short

**Forty fixes.** Before the fix, the tests looked at something else in 21 cases, demanded the wrong number in 14, didn't exist in 4, and were too loose in 1.

**Known mistakes.** Agents that were only asked to write tests noticed 28 of 28 real mistakes and 27 of 28 made-up ones. They accused a corrected function 3 times in 56. All three times it was the same function, and they were right: it had a second flaw, which the project repaired twelve days later.

Both folders have their own README with the rules, the weak points and the way to run it again.

## What isn't in here

The agents also read the current versions of ten packages. That list has open questions about code that people use today, and the maintainers haven't heard about them yet. They should hear first, and they decide whether their package gets named.

## Run it

Python 3.11 or newer, nothing to install (tried on 3.11 to 3.14):

```
python known-mistakes/score.py run1
python known-mistakes/score.py run2
python source-record/tests/test_source_record.py
```

## Licence

- Scripts and instructions: MIT (`LICENSE`).
- Lists and texts: CC BY 4.0 (`LICENSES/CC-BY-4.0.txt`).
- The 14 functions in `known-mistakes/cases` and `cases_twin` keep the licence of the package they come from. Which one that is: `known-mistakes/ORIGIN.md`.
- Short quotes and example sentences in the `formula.md` files and in the tests belong to their authors.

Something wrong in here? Please write to 1234haiderfarooq@gmail.com.
