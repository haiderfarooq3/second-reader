"""python make_run.py run1 CASE1 CASE2 ...   (an even number of cases)

Shuffles the cases into m01.. (fixed seed), splits them into two halves, and writes one folder for each of the 12 testers:
three ways (A, B, C) x two sets x two repeats. Set 1 gets the first half buggy and the second half fixed, set 2 the other way round.
cards.json (written by hand) holds for each case: name of the function, inputs with units, what it returns.
plan.json says who got what. It stays outside of the tester folders.
"""
import json
import os
import random
import re
import shutil
import sys

base = os.path.dirname(os.path.abspath(__file__))
run, cases = sys.argv[1], sys.argv[2:]
assert cases and len(cases) % 2 == 0, 'an even number of cases, please'
root = os.path.join(base, run)
assert not os.path.exists(root), root + ' exists already'
# The testers' folders lie far away from the cases and the plan, so nobody trips over the answers.
far = os.environ.get('TESTERS', os.path.join(os.path.expanduser('~'), 'Work', 'small-functions', run))
assert not os.path.exists(far), far + ' exists already'
os.makedirs(root)

rng = random.Random(20261224)
order = cases[:]
rng.shuffle(order)
mods = {'m%02d' % (i + 1): c for i, c in enumerate(order)}
names = list(mods)
flip = names[:]
rng.shuffle(flip)
half = set(flip[:len(flip) // 2])
cards = json.load(open(os.path.join(base, 'cards.json'), encoding='utf8'))
WAYS = os.environ.get('WAYS', 'ABC')
CASES = os.environ.get('CASES', 'cases')  # cases_twin = new mistakes that never existed in public
FIRST = int(os.environ.get('FIRST', '1'))

ids = ['t%02d' % (i + FIRST) for i in range(4 * len(WAYS))]
rng.shuffle(ids)
slots = [(w, s, r) for w in WAYS for s in (1, 2) for r in (1, 2)]
testers = {}
for tid, (way, s, r) in zip(ids, slots):
    given = {m: ('buggy' if (m in half) == (s == 1) else 'fixed') for m in names}
    testers[tid] = dict(way=way, set=s, rep=r, given=given)
    d = os.path.join(far, tid)
    os.makedirs(os.path.join(d, 'tests'))
    with open(os.path.join(base, 'tasks', way + '.md'), encoding='utf8') as fh:
        task = fh.read().replace('mNN', names[-1])
    with open(os.path.join(d, 'TASK.md'), 'w', encoding='utf8') as fh:
        fh.write(task)
    shutil.copy(os.path.join(base, 'tasks', 'run.py'), os.path.join(d, 'tests', 'run.py'))
    code = os.path.join(d, 'code') if way == 'C' else d
    os.makedirs(code, exist_ok=True)
    if way == 'C':
        for x in ('expected', 'work'):
            os.makedirs(os.path.join(d, x))
    for m, c in mods.items():
        with open(os.path.join(base, CASES, c, given[m] + '.py'), encoding='utf8') as fh:
            lines = [x for x in fh.read().split('\n') if 'http' not in x]  # a web link in a comment goes, the code stays
        with open(os.path.join(code, m + '.py'), 'w', encoding='utf8') as fh:
            fh.write('\n'.join(lines))
        if way in 'BC':
            with open(os.path.join(base, 'cases', c, 'formula.md'), encoding='utf8') as fh:
                text = fh.read()
            text = re.sub(r'\s*\(?(free full text: )?https?://[^\s)]+\)?', '', text)  # no links in what the testers see
            assert 'http' not in text
            with open(os.path.join(d, m + '.md'), 'w', encoding='utf8') as fh:
                fh.write('## The function in this module\n' + cards[c] + '\n\n' + text)

with open(os.path.join(root, 'plan.json'), 'w', encoding='utf8') as fh:
    json.dump(dict(modules=mods, testers=testers, folder=far, cases=CASES), fh, indent=1)
print(run, '|', len(mods), 'modules |', len(testers), 'testers |', os.path.join(root, 'plan.json'))
