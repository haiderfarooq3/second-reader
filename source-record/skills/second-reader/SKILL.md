---
name: second-reader
description: Compare the formulas, constants and tables in a research package with the publications they come from, one function at a time, and write down what was compared with what. Use when a maintainer or a user asks whether the code still matches the paper. Produces a source record and a list of questions for a person. It never contacts anybody.
---

# Second reader

You read a package the way a careful colleague would: code on the left, publication on the right. You produce two things: a **source record** (what was compared with what) and a short list of **alarms** for a person to check. You don't fix code, you don't write tests, and you don't post anything.

## Before you start

1. **Did the maintainers ask for this?** If not, tell your user that the result is for their own use. Many projects close reports written by agents, and some want a person to write every word.
2. **Read the project's rules**: `CONTRIBUTING`, `AGENTS.md`, `CLAUDE.md`, the issue templates. Write down what they say about AI.
3. **Pick the version.** Read the newest release, not the development branch. Note version and commit.
4. **List what there is to read**: every function that follows a published formula, table or standard. Leave out plotting, file handling and pure wrappers. This list is part of the result, also when you don't get through it.

## One function at a time

1. What does it claim? The docstring, the cited paper, the equation number.
2. Open the source. Not another program, not a blog, not your memory. Your memory is good enough to *suspect* something, never to confirm it.
3. Compare the **code** with it, not only the docstring. Docstrings copy the mistakes of the code. Go through:
   - every constant, digit by digit (swapped digits look right)
   - signs, exponents, brackets
   - units on both sides, also inside of logarithms
   - `log` or `log10`
   - which value goes with which branch, and what happens exactly at the border
   - table entries, and whether rows and columns are what the code thinks they are
   - defaults: are they in the unit the docstring promises?
   - what a loop forgets to reset
4. Try the limits in your head: zero, very large, both branches at the border. Two branches that don't meet are a strong hint. Then the input people really have: **whole numbers** (integer arrays that stay integers through a division, a reciprocal or an in-place change), missing values, data in another order. The formula can be right and the answer still wrong. Readers walk past this kind more often than past a wrong constant.
5. Write one row in the record. `agrees` needs the source **and** the equation, page or table. No page, no `agrees`: then it's `not compared`.

## When something doesn't fit

First look for the innocent reason: a later edition, a corrigendum, another definition of the same symbol, a comment two lines up, a choice the docs explain. If you find one, note it in the record, because the next reader will stumble over the same thing.

It's an **alarm** only if you have all four:

- the line in the code
- the line in the source, with its place
- one input that a user would really type, with both numbers
- no innocent reason

Anything less is a **question**. Say what would settle it.

## Save, then look around

Save your alarms before you open the issue list, the changelog or the development branch. Then give each one a status: new, already reported (link), already fixed (link), or your own mistake (why). What the project had already found tells you how good your reading is. What it had found and you hadn't tells you even more. Write both down.

## Hand over

Give the alarms to somebody who tries to prove them wrong (see `counter-reader`), then to a person who opens the source. What reaches the maintainers is short: one message per package, the most used function first, for every point the code line, the place in the source and the two numbers. Say that an agent found it and who checked it.

**You end with a draft. A person reads it, decides and sends it.**
