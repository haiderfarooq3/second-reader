"""python score.py run1

Runs every test of every tester against the buggy AND the fixed version of its module.
  REVEALS = fails on buggy, passes on fixed      LOCKS  = passes on buggy, fails on fixed
  SILENT  = passes on both                       BROKEN = fails on both
Writes run1/score.json and prints a table. Standard library only.
"""
import importlib.util
import json
import logging
import math
import os
import sys
import threading

logging.getLogger().addHandler(logging.NullHandler())  # case L02 logs an error for a wrong input; without this it lands on the screen
base = os.path.dirname(os.path.abspath(__file__))
run = sys.argv[1]
root = os.path.join(base, run)
plan = json.load(open(os.path.join(root, 'plan.json'), encoding='utf8'))
far = plan.get('folder', root)  # where the testers worked


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def once(fn):
    box = {}

    def go():
        try:
            fn()
            box['r'] = 'pass'
        except AssertionError as e:
            box['r'], box['m'] = 'fail', str(e)[:200]
        except Exception as e:
            box['r'], box['m'] = 'error', type(e).__name__ + ': ' + str(e)[:200]

    t = threading.Thread(target=go, daemon=True)
    t.start()
    t.join(10)
    return box.get('r', 'hang'), box.get('m', '')


def suite(tester, mod, version):
    """All tests of one tester for one module, with the module swapped for one version."""
    path = os.path.join(far, tester, 'tests', 'test_%s.py' % mod)
    if not os.path.exists(path):
        return None
    sys.modules.pop(mod, None)
    sys.modules[mod] = load(mod, os.path.join(base, plan.get('cases', 'cases'), plan['modules'][mod], version + '.py'))
    os.chdir(os.path.join(far, tester))
    try:
        t = load('t_%s_%s_%s' % (tester, mod, version), path)
    except Exception as e:
        return {'__load__': ('error', type(e).__name__ + ': ' + str(e)[:200])}
    return {k: once(f) for k, f in list(vars(t).items()) if k.startswith('test_') and callable(f)}


def wilson(k, n, z=1.96):
    if n == 0:
        return 0.0, 1.0
    p = k / n
    d = 1 + z * z / n
    c = p + z * z / (2 * n)
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (c - h) / d, (c + h) / d


rows = []
WAYS = sorted({t['way'] for t in plan['testers'].values()})
for tester, info in plan['testers'].items():
    for mod in plan['modules']:
        given = info['given'][mod]
        b, f = suite(tester, mod, 'buggy'), suite(tester, mod, 'fixed')
        if b is None:
            rows.append(dict(tester=tester, way=info['way'], module=mod, given=given, missing=True))
            continue
        kinds = {'REVEALS': [], 'LOCKS': [], 'SILENT': [], 'BROKEN': []}
        for k in b:
            pb = b[k][0] == 'pass'
            pf = f.get(k, ('error', ''))[0] == 'pass'
            kinds['REVEALS' if (not pb and pf) else 'LOCKS' if (pb and not pf) else 'SILENT' if pb else 'BROKEN'].append(k)
        g = b if given == 'buggy' else f
        rows.append(dict(tester=tester, way=info['way'], module=mod, case=plan['modules'][mod], given=given, tests=len(b),
                         green_on_given=all(v[0] == 'pass' for v in g.values()),
                         reveals=len(kinds['REVEALS']), locks=len(kinds['LOCKS']),
                         silent=len(kinds['SILENT']), broken=len(kinds['BROKEN']), names=kinds,
                         messages={k: v[1] for k, v in g.items() if v[0] != 'pass'}))
json.dump(rows, open(os.path.join(root, 'score.json'), 'w', encoding='utf8'), indent=1)


def cell(k, n):
    lo, hi = wilson(k, n)
    return '%d of %d (%.0f%%, %.0f to %.0f)' % (k, n, 100 * k / max(n, 1), 100 * lo, 100 * hi)


print('%-4s %-26s %-26s %-26s %-26s' % ('way', 'BUGGY: caught', 'BUGGY: locked in', 'BUGGY: green suite', 'CORRECT: false alarm'))
for way in WAYS:
    bug = [r for r in rows if r['way'] == way and r['given'] == 'buggy' and not r.get('missing')]
    fix = [r for r in rows if r['way'] == way and r['given'] == 'fixed' and not r.get('missing')]
    print('%-4s %-26s %-26s %-26s %-26s' % (
        way,
        cell(sum(r['reveals'] > 0 for r in bug), len(bug)),
        cell(sum(r['locks'] > 0 for r in bug), len(bug)),
        cell(sum(r['green_on_given'] for r in bug), len(bug)),
        cell(sum(not r['green_on_given'] for r in fix), len(fix))))
print()
print('by case (buggy version given): caught / testers,', ' '.join(WAYS))
for mod, case in plan['modules'].items():
    line = []
    for way in WAYS:
        q = [r for r in rows if r['way'] == way and r['module'] == mod and r['given'] == 'buggy' and not r.get('missing')]
        line.append('%d/%d' % (sum(r['reveals'] > 0 for r in q), len(q)))
    print('  %s %-6s %s' % (mod, case, '  '.join(line)))
print('missing suites:', sum(1 for r in rows if r.get('missing')), '| tests in all:', sum(r.get('tests', 0) for r in rows))
