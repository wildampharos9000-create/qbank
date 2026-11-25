"""Test of the filler warning in pack_lint.py on made-up text and on the real notes/ folder.
Run from the repository root:  python3 _CONTEXT/cloud-results/code-fixes/test_pack_lint.py [OLD_pack_lint.py]
The optional old copy of pack_lint.py is used to show that errors are unchanged."""
import collections, glob, importlib.util, os, re, sys, tempfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
new = load(os.path.join(ROOT, 'QBank App/skills/reading-pack-builder/scripts/pack_lint.py'), 'pl_new')
old = load(sys.argv[1], 'pl_old') if len(sys.argv) > 1 else None
FILLER = ('[filler]', '[chatbot]', '[self-grading]', '[throat-clearing]', '[humility]')
fails = []
def check(n, c):
    print(('ok   ' if c else 'FAIL ') + n)
    if not c: fails.append(n)

# 1. made-up file
text = """---
type: reading-pack
area: x
subject: y
topic: z
status: draft
board-subject: w
---
# Test
> [!abstract] Overview
Great question. In order to find the power, it is worth noting that P = T w. Slides 1-2.
```
in order to (inside code, ignored)
```
"""
p = os.path.join(tempfile.mkdtemp(), 'fake.md'); open(p, 'w').write(text)
e, w, n = new.lint(p, set(), set())
fw = [x for x in w if any(t in x for t in FILLER)]
check('made-up file gets filler warnings', len(fw) >= 3)
check('code block line is skipped', not any('L13' in x for x in fw))
check('filler never adds an error', not any('filler' in x for x in e))

# 2. real notes: no new errors, only extra warnings
files = sorted(glob.glob(os.path.join(ROOT, 'notes', '**', '*.md'), recursive=True))
tot, cats, ex, files_with, newerr = 0, collections.Counter(), [], 0, 0
for f in files:
    try:
        e1, w1, _ = new.lint(f, set(), set())
    except Exception as x:
        print('lint crashed on', f, x); fails.append('crash'); continue
    if old:
        e0, w0, _ = old.lint(f, set(), set())
        if e0 != e1: newerr += 1
    fw = [x for x in w1 if any(t in x for t in FILLER)]
    if fw: files_with += 1
    tot += len(fw)
    for x in fw:
        cats[re.search(r'\[([a-z-]+)\]', x).group(1)] += 1
        if len(ex) < 5: ex.append((os.path.relpath(f, ROOT), x))
check('errors identical to the old pack_lint on every note (%d notes)' % len(files), newerr == 0)
print('\nnotes scanned: %d, notes with a filler warning: %d, filler warnings in all: %d' % (len(files), files_with, tot))
print('by category:', dict(cats))
print('5 examples:')
for f, x in ex: print('  %s\n    %s' % (f, x))
sys.exit(1 if fails else 0)
