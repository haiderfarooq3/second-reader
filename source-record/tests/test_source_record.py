"""python tests/test_source_record.py  (standard library only)"""
import csv, io, sys, tempfile, unittest
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import source_record as sr

CODE = '''"""A small package."""
A, B = 17.27, 237.3
WEIGHTS = {"x": 0.5}


def es(t):
    """Saturation vapour pressure, FAO-56 eq 11."""
    # Tetens
    return 0.6108 * exp_(A * t / (t + B))


def exp_(x):
    return 2.718281828459045 ** x


class Model:
    def rate(self, t):
        return WEIGHTS["x"] * es(t)


def plain(x):
    return x + 1
'''


class T(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.root = Path(self.dir.name)
        self.file = self.root / "core.py"
        self.file.write_text(CODE, encoding="utf-8")
        self.record = self.root / "sources.csv"
        self.rows([
            dict(file="core.py", function="es", source="FAO-56", where="eq 11", compared="3 constants", result="agrees", by="me", date="2026-12-24", code="", note=""),
            dict(file="core.py", function="Model.rate", source="", where="", compared="", result="not compared", by="", date="", code="", note=""),
        ])

    def tearDown(self):
        self.dir.cleanup()

    def rows(self, rows):
        sr.write(self.record, [{c: r.get(c, "") for c in sr.COLUMNS} for r in rows])

    def run_(self, *args):
        out = io.StringIO()
        with redirect_stdout(out):
            code = sr.main([args[0], str(self.root), *args[1:]])
        return code, out.getvalue()

    def edit(self, old, new):
        text = self.file.read_text(encoding="utf-8")
        self.assertEqual(text.count(old), 1, old)
        self.file.write_text(text.replace(old, new), encoding="utf-8")

    def stamped(self):
        self.assertEqual(self.run_("stamp", "--function", "core.py:es")[0], 0)

    def test_stamp_then_current(self):
        self.stamped()
        code, out = self.run_("status", "--strict")
        self.assertEqual(code, 0, out)
        self.assertIn("1 of 2 (50%)", out)
        self.assertIn("NEVER COMPARED (1)", out)

    def test_comment_layout_docstring_do_not_count(self):
        self.stamped()
        self.edit("    # Tetens\n", "    # Tetens 1930, checked\n\n")
        self.edit("eq 11.", "equation 11, page 36.")
        self.assertEqual(self.run_("status", "--strict")[0], 0)

    def test_a_changed_constant_in_the_body(self):
        self.stamped()
        self.edit("0.6108", "0.6180")
        code, out = self.run_("status", "--strict")
        self.assertEqual(code, 1)
        self.assertIn("CHANGED since it was compared, look again (1)", out)

    def test_a_changed_constant_at_the_top_of_the_file(self):
        self.stamped()
        self.edit("17.27", "17.72")
        self.assertEqual(self.run_("status", "--strict")[0], 1)

    def test_a_changed_helper_function(self):
        self.stamped()
        self.edit("** x", "** (x * 1.0)")
        self.assertEqual(self.run_("status", "--strict")[0], 1)

    def test_a_changed_neighbour_does_not_matter(self):
        self.stamped()
        self.edit("return x + 1", "return x + 2")
        self.edit('{"x": 0.5}', '{"x": 0.6}')
        self.assertEqual(self.run_("status", "--strict")[0], 0)

    def test_removed_function(self):
        self.stamped()
        self.edit("def es(t):", "def es_new(t):")
        self.edit('WEIGHTS["x"] * es(t)', "1")
        code, out = self.run_("status", "--strict")
        self.assertEqual(code, 1)
        self.assertIn("NOT IN THE CODE any more (1)", out)

    def test_differs_is_a_problem_with_strict_only(self):
        self.rows([dict(file="core.py", function="es", source="FAO-56", where="eq 11", result="differs", note="0.6108 vs 0.611")])
        self.stamped()
        self.assertEqual(self.run_("status")[0], 0)
        code, out = self.run_("status", "--strict")
        self.assertEqual(code, 1)
        self.assertIn("0.6108 vs 0.611", out)

    def test_agrees_needs_a_place_in_the_source(self):
        self.rows([dict(file="core.py", function="es", source="FAO-56", where="", result="agrees")])
        with self.assertRaises(SystemExit) as stop:
            self.run_("status")
        self.assertIn("needs a source and the place in it", str(stop.exception))

    def test_unknown_result_word(self):
        self.rows([dict(file="core.py", function="es", source="FAO-56", where="eq 11", result="ok")])
        with self.assertRaises(SystemExit):
            self.run_("status")

    def test_missing_lists_what_is_not_on_record(self):
        code, out = self.run_("missing")
        self.assertIn("core.py: plain", out)
        self.assertIn("core.py: exp_", out)
        self.assertNotIn("core.py: es\n", out)

    def test_stamp_never_touches_rows_nobody_compared(self):
        self.run_("stamp", "--function", "all")
        rows = sr.read(self.record)
        self.assertTrue(rows[0]["code"])
        self.assertEqual(rows[1]["code"], "")


if __name__ == "__main__":
    unittest.main(verbosity=1)