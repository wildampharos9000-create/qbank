"""Job 6 batch 1: candidate list. Prints unchecked cards in priority order, skipping ids used by Jobs 1 and 5."""
import json, glob, os, re, sys
R = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(R, '..', '..', '..', '..'))
cards = {}
for f in glob.glob(os.path.join(ROOT, 'bank', '*.json')):
    for c in json.load(open(f, encoding='utf-8')): cards[c['id']] = c
used = set()
for p in glob.glob(os.path.join(R, '..', '..', '*', 'ids.txt')) + glob.glob(os.path.join(R, '..', '*', '*', 'ids.txt')):
    used |= set(l.strip() for l in open(p) if l.strip())
for p in glob.glob(os.path.join(R, '..', '*', 'examined.txt')):
    used |= set(l.strip() for l in open(p) if l.strip())   # later batches skip cards already examined
unc = [c for c in cards.values() if c['status'] == 'unchecked' and c['id'] not in used]
AREAS = ('Machine Design 1', 'Machine Design 2', 'Power Plant Design with Renewable Energy', 'Industrial Plant Engineering')
P3 = re.compile(r'Weekly Exam|Refresher Set|PSE 22\.1|MDSP Screenshots|AERC Problem Sets|MD1 Mastery', re.I)
SKIP = re.compile(r"reviewer'?s? own table|book'?s? table|table not (online|available)|assumption|not online|needs the (book|source)", re.I)
def pri(c):
    if c['subjectArea'] in AREAS: return 2
    if P3.search((c.get('basis') or '') + (c.get('source') or '') + c['sheet']): return 3
    return 9
if __name__ == '__main__':
    sel = sorted([c for c in unc if pri(c) < 9], key=lambda c: (pri(c), c['id']))
    print(len(unc), 'unchecked not used;', len(sel), 'in priority 2 or 3;', sum(1 for c in sel if SKIP.search(c.get('basis') or '')), 'basis names a table or assumption')
