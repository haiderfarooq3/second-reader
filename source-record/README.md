# source_record

Which formulas in your package has somebody compared with the paper?

Tests say whether the code still does what it did yesterday. Coverage says which lines ran. Neither says whether anybody has ever put a formula next to the publication it came from. This is a small table for that, and a script that keeps it honest.

*First version, December 2026, written by AI agents for a pilot. Nobody else has used it yet, and the format can still change.*

## The table

`sources.csv`, next to your code, one row per formula:

| Column | What goes in | Example |
|---|---|---|
| `file` | path inside the package | `radiation.py` |
| `function` | name, methods as `Class.name` | `turc` |
| `source` | the publication | `Turc (1961), Ann. Agron. 12` |
| `where` | equation, page or table | `eq. 3, page 18` |
| `compared` | what somebody looked at | `4 constants, both humidity branches` |
| `result` | `agrees`, `differs`, `unclear`, `not compared` | `agrees` |
| `by` | a person, or an agent and the person who checked it | `J. Doe` |
| `date` | when | `2026-12-24` |
| `code` | fingerprint of the function, written by the script | `3f9a1c07be` |
| `note` | anything the next reader should know | `second edition, the first has a misprint` |

Two rules:

- **`agrees` and `differs` need a source and a place in it.** "I know this formula" isn't a comparison.
- **`agrees` doesn't mean "correct".** The paper can be wrong, or the formula can be the wrong one for your data. It means that these two were next to each other on that day.

## The script

One file, Python 3.10 or newer, nothing to install.

```
python source_record.py missing PACKAGE_FOLDER     # public functions that aren't in the table
python source_record.py stamp   PACKAGE_FOLDER --function radiation.py:turc
python source_record.py status  PACKAGE_FOLDER --strict
```

`status` prints the source coverage and what needs another look:

```
2 formulas on record
Source coverage: 1 of 2 (50%) compared with the publication, code unchanged since

NEVER COMPARED (1)
  core.py: Model.rate
```

With `--strict` it ends with an error when code has changed since somebody compared it, or when a row says `differs`. That's the line for your pull requests.

The fingerprint covers the body of the function, the constants it reads at the top of the file, and the functions of the same file that it calls. Comments, layout and docstrings don't count, so tidying up doesn't make you compare everything again.

## What it can't see

- Constants or functions that come from another file. If `coefficients.py` changes, the row for the function that uses it stays current. That's the biggest hole.
- Values in data files.
- Anything that isn't Python.
- Whether the person really looked. It keeps names and dates, not proof.

## Tests

```
python tests/test_source_record.py
```

12 tests. They change a constant in the body, one at the top of the file and one in a helper, and look whether the script notices. They also check that comments and neighbours don't set it off.

MIT licence.
