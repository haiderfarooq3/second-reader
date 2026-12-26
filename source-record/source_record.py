"""source_record: which formulas of a package has anybody compared with the publication?

A package keeps one plain table, sources.csv, next to its code. One row per formula:

    file, function, source, where, compared, result, by, date, code, note

    source    the publication (DOI, standard, manual, table)
    where     equation number, page or table in it
    compared  what was compared: "all 9 constants, both branches"
    result    agrees | differs | unclear | not compared
    by        a person, or an agent and the person who checked it
    code      fingerprint of the function when it was compared (this tool writes it)

Commands (Python 3.10 or newer, nothing to install):

    python source_record.py status  PACKAGE_FOLDER [--record sources.csv] [--strict]
    python source_record.py stamp   PACKAGE_FOLDER --function FILE:NAME
    python source_record.py missing PACKAGE_FOLDER

status prints the source coverage and every entry whose code changed since it was compared.
--strict ends with 1 when something is out of date or differs, so a pull request can't pass quietly.
The tool never says that a formula is right. It says who compared it with what, and whether that still holds for today's code.
"""
import argparse, ast, csv, hashlib, sys
from pathlib import Path

COLUMNS = ["file", "function", "source", "where", "compared", "result", "by", "date", "code", "note"]
RESULTS = {"agrees", "differs", "unclear", "not compared"}


def functions(path):
    """Every function in a file by its full name, methods as Class.name."""
    tree = ast.parse(Path(path).read_text(encoding="utf-8-sig"))
    found = {}

    def walk(node, prefix):
        for child in ast.iter_child_nodes(node):
            if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):
                found[prefix + child.name] = child
                walk(child, prefix + child.name + ".")
            elif isinstance(child, ast.ClassDef):
                walk(child, prefix + child.name + ".")
            elif not isinstance(child, ast.expr):
                walk(child, prefix)

    walk(tree, "")
    return tree, found


def constants_of(tree):
    """Names that a file sets at the top level: tables and coefficients live there."""
    table = {}
    for node in tree.body:
        targets = node.targets if isinstance(node, ast.Assign) else [node.target] if isinstance(node, ast.AnnAssign) and node.value else []
        for target in targets:
            for name in ast.walk(target):
                if isinstance(name, ast.Name):
                    table.setdefault(name.id, []).append(ast.dump(node.value))
    return table


def fingerprint(path, name, _seen=None):
    """Changes when the calculation changes: the body without its docstring, every table it reads
    and every function of the same file it calls. Comments, layout and the docstring don't count."""
    tree, found = functions(path)
    if name not in found:
        return None
    tables, parts, todo, seen = constants_of(tree), [], [name], set()
    while todo:
        current = todo.pop()
        if current in seen:
            continue
        seen.add(current)
        node = found[current]
        body = node.body
        if body and isinstance(body[0], ast.Expr) and isinstance(getattr(body[0], "value", None), ast.Constant) and isinstance(body[0].value.value, str):
            body = body[1:]
        parts.append(current + "|" + ast.dump(node.args) + "|" + "|".join(ast.dump(b) for b in body))
        for used in sorted({n.id for b in body for n in ast.walk(b) if isinstance(n, ast.Name)}):
            if used in tables:
                parts.append(used + "=" + "|".join(tables[used]))
            if used in found:
                todo.append(used)
    return hashlib.sha256("\n".join(sorted(parts)).encode()).hexdigest()[:10]


def read(record):
    with open(record, newline="", encoding="utf-8-sig") as handle:
        rows = list(csv.DictReader(handle))
    wrong = [c for c in COLUMNS if rows and c not in rows[0]]
    if wrong:
        raise SystemExit(f"{record}: missing columns {', '.join(wrong)}")
    for number, row in enumerate(rows, 2):
        if row["result"] not in RESULTS:
            raise SystemExit(f"{record}, line {number}: result is '{row['result']}', allowed: {', '.join(sorted(RESULTS))}")
        if row["result"] in ("agrees", "differs") and not (row["source"].strip() and row["where"].strip()):
            raise SystemExit(f"{record}, line {number}: '{row['result']}' needs a source and the place in it")
    return rows


def state(root, row):
    path = Path(root) / row["file"]
    if not path.exists():
        return "gone", None
    now = fingerprint(path, row["function"])
    if now is None:
        return "gone", None
    if row["result"] == "not compared":
        return "open", now
    if not row["code"]:
        return "no fingerprint", now
    return ("current" if row["code"] == now else "changed"), now


def status(root, record, out=print):
    rows = read(record)
    states = [(row, *state(root, row)) for row in rows]
    good = [r for r, s, _ in states if s == "current" and r["result"] == "agrees"]
    out(f"{len(rows)} formulas on record")
    share = 100 * len(good) / len(rows) if rows else 0
    out(f"Source coverage: {len(good)} of {len(rows)} ({share:.0f}%) compared with the publication, code unchanged since")
    problems = 0
    for title, test in (
        ("CHANGED since it was compared, look again", lambda r, s: s in ("changed", "no fingerprint")),
        ("DIFFERS from the publication", lambda r, s: r["result"] == "differs" and s == "current"),
        ("UNCLEAR", lambda r, s: r["result"] == "unclear" and s == "current"),
        ("NOT IN THE CODE any more", lambda r, s: s == "gone"),
        ("NEVER COMPARED", lambda r, s: s == "open"),
    ):
        hits = [r for r, s, _ in states if test(r, s)]
        if hits:
            out(f"\n{title} ({len(hits)})")
            for r in hits:
                tail = f" | {r['source']}, {r['where']}" if r["source"] else ""
                out(f"  {r['file']}: {r['function']}{tail}" + (f" | {r['note']}" if r["note"] else ""))
            if title.startswith(("CHANGED", "DIFFERS", "NOT IN")):
                problems += len(hits)
    return problems


def write(record, rows):
    with open(record, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, COLUMNS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Which formulas of a package were compared with the publication?")
    parser.add_argument("command", choices=["status", "stamp", "missing"])
    parser.add_argument("folder")
    parser.add_argument("--record", default=None)
    parser.add_argument("--function", default=None, help="FILE:NAME, or all")
    parser.add_argument("--strict", action="store_true")
    a = parser.parse_args(argv)
    record = Path(a.record) if a.record else Path(a.folder) / "sources.csv"
    if a.command == "status":
        problems = status(a.folder, record)
        return 1 if a.strict and problems else 0
    rows = read(record)
    if a.command == "stamp":
        done = 0
        for row in rows:
            if row["result"] != "not compared" and a.function in ("all", f"{row['file']}:{row['function']}"):
                kind, now = state(a.folder, row)
                if now:
                    row["code"], done = now, done + 1
        write(record, rows)
        print(f"{done} rows stamped with today's code")
        return 0 if done else 1
    known = {(r["file"], r["function"]) for r in rows}
    for path in sorted(Path(a.folder).rglob("*.py")):
        name = path.relative_to(a.folder).as_posix()
        for function in functions(path)[1]:
            if (name, function) not in known and not function.split(".")[-1].startswith("_"):
                print(f"{name}: {function}")
    return 0


if __name__ == "__main__":
    sys.exit(main())