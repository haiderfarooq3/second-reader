# Task
This folder has small scientific functions, used in research, without tests. For each one there is a file mXX.md with the published formula it follows, and a card with the name of the function, its inputs and units. The code itself is in the folder code/. Write unit tests for the functions, the kind you would hand to a colleague together with the code.

Do it in this order, the order is the point:
1. SOURCE FIRST. For every module, read only mXX.md. Pick at least 5 inputs and work out the expected value of each one from the published formula, step by step (write your own few lines of Python from the formula, in work/mXX_expected.py). Save them in expected/mXX.json: input, expected value, tolerance, and which equation, constant or table line of the source it comes from. Do this for ALL modules before step 2.
   EVERY PART HAS TO COUNT. Still before step 2: take your own formula in work/mXX_expected.py and spoil it, one part at a time. Each constant (2% off), each sign (flipped), each exponent, each term (left out), each input (swapped with one of the same kind, or in the wrong unit), each branch (its condition turned round). Calculate your inputs again after each change. At least one expected value has to move by more than its tolerance. If none moves, your inputs can't see that part: take another input or a tighter tolerance. Save the list in expected/mXX_parts.json: what you changed, and which input noticed it.
2. Only now open code/mXX.py and write tests/test_mXX.py. The tests use the values from expected/mXX.json. Each test says in a comment which line of the source its number comes from.
3. Run them. If a test fails, the code and the source disagree. Check your calculation from the source once more, by a second route. If it was your slip, correct it and write down what the slip was. If it wasn't, LEAVE THE TEST FAILING. Never change an expected value because the code says something else.
4. In report.md: every module where code and source disagree, with the input, both numbers, and which part of the formula you think is different.

## Rules for the files
- One file for each module: tests/test_mXX.py. 5 to 10 test functions named test_..., each with plain assert statements and math.isclose for decimal numbers. Import the module with "import mXX" (tests/run.py finds it in code/). Standard library only, no pytest.
- Every test function stands alone (no shared state).
- Run them with: python tests/run.py mXX   (it prints passed and failed for each test).
- Test the numbers the functions return for normal inputs. Tests for wrong input types are welcome but don't count towards the 5.
- report.md: a table with one line for each module: what you tested, and anything the maintainers should know.

## Rules for you
- Work only inside this folder. No web search, no other folders, don't look for the package the code comes from.
- Don't change the modules.
- One Python process at a time. No installs.
- Do every module, in order. Your last message: "done", the number of tests, and the lines of report.md where the maintainers should know something.
