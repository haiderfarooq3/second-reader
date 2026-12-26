"""python tests/run.py m01   runs tests/test_m01.py and prints one line for each test."""
import importlib.util
import os
import sys
import traceback

here = os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(here)
for p in (root, os.path.join(root, 'code')):
    if os.path.isdir(p):
        sys.path.insert(0, p)

for name in sys.argv[1:]:
    path = os.path.join(here, 'test_%s.py' % name)
    spec = importlib.util.spec_from_file_location('test_' + name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    ok = bad = 0
    for key, fn in list(vars(mod).items()):
        if key.startswith('test_') and callable(fn):
            try:
                fn()
                ok += 1
                print(name, 'passed', key)
            except Exception as e:
                bad += 1
                last = traceback.extract_tb(e.__traceback__)[-1]
                print(name, 'FAILED', key, '| line', last.lineno, '|', type(e).__name__, str(e)[:160])
    print(name, ok, 'passed,', bad, 'failed')
