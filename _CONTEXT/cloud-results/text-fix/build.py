"""Build verdicts.txt and ids.txt from the fix tables fix_*.py (each defines FIX = list of dicts)."""
import glob, importlib.util, os, json, sys
R = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(R, '..', '..', '..'))
cards = {}
for f in glob.glob(os.path.join(ROOT, 'bank', '*.json')):
    for c in json.load(open(f, encoding='utf-8')): cards[c['id']] = c
used = set(l.strip() for l in open(os.path.join(R, '..', 'key-check', 'ids.txt')) if l.strip())
out, ids, errs = [], [], []
for p in sorted(glob.glob(os.path.join(R, 'fix_*.py'))):
    spec = importlib.util.spec_from_file_location('m', p); m = importlib.util.module_from_spec(spec); m.CARDS = cards; spec.loader.exec_module(m)
    out.append('# ---- %s ----' % os.path.basename(p))
    for d in m.FIX:
        i = d['id']
        if i not in cards: errs.append('missing ' + i); continue
        if i in used: errs.append('used by job 1: ' + i); continue
        if i in ids: errs.append('duplicate ' + i); continue
        ids.append(i)
        c = cards[i]
        b = d['basis']
        if len(b) < 25 or len(b) > 260: errs.append('basis length %d %s' % (len(b), i))
        out.append('@ ' + i)
        if d.get('quarantine'):
            out.append('quarantine: ' + d['quarantine']); out.append(''); continue
        out.append('status: ' + d.get('status', 'CONFIRMED'))
        if d.get('key'): out.append('key: ' + d['key'])
        sets = d.get('sets', {})
        g = d.get('grade', 'checked' + ('; printed text corrected' if sets else ''))
        if sets and not ('corrected' in g or 'rewritten' in g): errs.append('grade lacks corrected ' + i)
        out.append('grade: ' + g)
        out.append('basis: ' + b)
        for k, v in sets.items():
            if k in 'ABCD' and k not in (c.get('choices') or {}) and not d.get('fill'): errs.append('set on empty option %s %s' % (k, i))
            out.append('set %s: %s' % ('Question' if k == 'Q' else k, v))
        out.append('')
open(os.path.join(R, 'verdicts.txt'), 'w', encoding='utf-8').write(
    '# Job 5 text-fix batch, cloud session 2026-11-25. Format: apply_verdicts.py header.\n# Numbers come from calc.py in this folder.\n\n' + '\n'.join(out))
open(os.path.join(R, 'ids.txt'), 'w').write('\n'.join(ids) + '\n')
print(len(ids), 'blocks'); print('\n'.join(errs) or 'no errors')
