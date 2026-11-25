"""Cloud stand-in for apply_verdicts.py check mode (no workbook here). Checks a batch's verdicts.txt against its pages' cards.json.
usage: python3 vcheck.py batch-4"""
import json, glob, os, re, sys
R = os.path.dirname(os.path.abspath(__file__)); b = os.path.join(R, sys.argv[1])
cards = {}
for p in glob.glob(os.path.join(b, 'page-*', 'cards.json')):
    for c in json.load(open(p, encoding='utf-8')): cards[c['id']] = c
blocks, cur, probs = {}, None, []
for n, line in enumerate(open(os.path.join(b, 'verdicts.txt'), encoding='utf-8'), 1):
    line = line.rstrip('\n')
    if not line.strip() or line.startswith('#'): continue
    if line.startswith('@ '):
        cur = line[2:].strip()
        if cur in blocks: probs.append(f'{cur}: two blocks')
        blocks[cur] = {}
        continue
    m = re.match(r'(status|key|grade|basis|quarantine|set [A-Za-z ]+?):\s?(.*)$', line)
    if not m or cur is None: probs.append(f'line {n}: not understood'); continue
    blocks[cur][m.group(1)] = m.group(2)
for cid, d in blocks.items():
    c = cards.get(cid)
    if not c: probs.append(f'{cid}: not on any page'); continue
    if 'quarantine' in d: continue
    st = d.get('status', 'CONFIRMED')
    if st not in ('CONFIRMED', 'UNCHECKED', 'UNKNOWN'): probs.append(f'{cid}: status {st}')
    if len(d.get('basis', '')) < 25: probs.append(f'{cid}: basis missing or short')
    if '—' in d.get('basis', ''): probs.append(f'{cid}: em dash in basis')
    sets = [k for k in d if k.startswith('set ')]
    g = d.get('grade', 'checked')
    if sets and not re.search(r'corrected|rewritten|restored|completed|reworded|clarified', g): probs.append(f'{cid}: text change without matching grade')
    direct = c.get('type') == 'Direct answer' or not any((c.get('choices') or {}).values())
    if 'set Answer text' in d and not direct: probs.append(f'{cid}: set Answer text on a card with options')
    if 'key' in d:
        if direct: probs.append(f'{cid}: key on a direct-answer card')
        ch = dict(c.get('choices') or {})
        for k in sets:
            if k[4:] in 'ABCD' and len(k) == 5: ch[k[4:]] = d[k]
        for L in d['key'].replace(' ', '').split(','):
            if not ch.get(L): probs.append(f'{cid}: key {L} has no option')
    if st == 'UNCHECKED' and re.search(r'key is wrong|wrong key', d.get('basis', ''), re.I): probs.append(f'{cid}: UNCHECKED but basis says key wrong')
print(f'{len(blocks)} blocks;', 'clean' if not probs else '\n'.join(probs))
