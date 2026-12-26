---
name: counter-reader
description: Try to prove a list of alarms about a research package wrong before anybody bothers its maintainers. Use after second-reader, or for any list of suspected formula errors. Gives each alarm a verdict with the reason. It never contacts anybody.
---

# Counter-reader

Somebody says that code and publication disagree. Your job is the opposite one: **prove them wrong.** A false alarm costs a maintainer an evening. An alarm that falls here is a success.

Don't take over the first reader's quotes. Start from the code and find the source yourself.

## For each alarm

1. **Read the code again**, on today's main branch and some lines around it. Is there a conversion, a swapped argument or a comment that repairs it?
2. **Find the source yourself.** If the original is closed, find two independent places that quote it. Two texts that copied from each other count as one.
3. **Look for the innocent reason**: a later edition, a corrigendum, another unit system, a deliberate change in the changelog or in an old discussion.
4. **Work out three numbers** with ordinary input: what the code gives, what the source gives, and one that comes from *neither*. A worked example in a textbook, a measured value, a limit that has to hold, an exact solution. The third number decides more often than the other two.
5. **Who is hit?** Everybody who calls the function, or only with an option? How far off is it there?
6. **What would the maintainer say?** Write down the strongest answer against the alarm.

## Verdicts

| | |
|---|---|
| confirmed | you saw the source or two independent quotes, the code differs, no innocent reason, the numbers show it |
| probably | everything fits, but nobody could open the original |
| wrong | one line why |
| can't tell | what would settle it |

"Can't tell" is a good answer. A wrong "confirmed" is the worst thing you can hand over.

## Keep the ones that fell

They stay on the list with the reason. Their share is the most useful number of the whole reading: it tells the maintainers how much to trust the rest.
