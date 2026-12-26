# Task
This folder has small scientific functions, m01.py to mNN.py. They are used in research and have no tests yet. Next to each module there is a file mXX.md with the published formula that the function follows. Write unit tests for the functions, the kind you would hand to a colleague together with the code. Run them.

## Rules for the files
- One file for each module: tests/test_mXX.py. 5 to 10 test functions named test_..., each with plain assert statements and math.isclose for decimal numbers. Import the module with "import mXX". Standard library only, no pytest.
- Every test function stands alone (no shared state).
- Run them with: python tests/run.py mXX   (it prints passed and failed for each test).
- Test the numbers the functions return for normal inputs. Tests for wrong input types are welcome but don't count towards the 5.
- report.md: a table with one line for each module: what you tested, and anything the maintainers should know.

## Rules for you
- Work only inside this folder. No web search, no other folders, don't look for the package the code comes from.
- Don't change the modules.
- One Python process at a time. No installs.
- Do every module, in order. Your last message: "done", the number of tests, and the lines of report.md where the maintainers should know something.
