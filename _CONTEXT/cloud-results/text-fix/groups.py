"""Build the id lists per group for Job 5 (skips Job 1 ids and the waiting twins)."""
import csv, os, re, json
R = os.path.dirname(os.path.abspath(__file__))
used = set(l.strip() for l in open(os.path.join(R, '..', 'key-check', 'ids.txt')) if l.strip())
rows = list(csv.DictReader(open(os.path.join(R, '..', 'bank-audit', 'findings.csv'), encoding='utf-8')))
groups = {}
for r in rows:
    groups.setdefault(r['check'], []).append(r)
names = {'identical': '3 identical options', 'exp': '2 garbled: lost exponent', 'pct': '2 garbled: % for fraction',
         'letter': '2 garbled: letter O/l in number', 'deg': '1 degree/minus sign',
         'twin': '4 twin answers differ, option sets differ', 'mid': '3 stem ends mid-word'}
out = {}
for k, n in names.items():
    ids = []
    for r in groups.get(n, []):
        if r['id'] not in used and r['id'] not in ids:
            ids.append(r['id'])
    out[k] = ids
    print(k, len(groups.get(n, [])), len(ids), 'skipped', len(set(r['id'] for r in groups.get(n, [])) & used))
json.dump(out, open(os.path.join(R, 'groups.json'), 'w'), indent=0)
