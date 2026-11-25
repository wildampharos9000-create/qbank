"""For each id in cand.txt, list other bank cards whose stem shares most words (twins)."""
import json, glob, os, re, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
cards = {}
for f in glob.glob(os.path.join(ROOT, 'bank', '*.json')):
    for c in json.load(open(f, encoding='utf-8')):
        cards[c['id']] = c
def toks(s): return set(re.findall(r'[a-z]{3,}|\d+(?:\.\d+)?', (s or '').lower()))
T = {i: toks(c['q']) for i, c in cards.items()}
ids = sys.argv[1:] or [l.strip() for l in open(os.path.join(os.path.dirname(__file__), 'cand.txt')) if l.strip()]
for i in ids:
    a = T[i]
    out = []
    for j, b in T.items():
        if j == i or not b: continue
        sim = len(a & b) / max(1, len(a | b))
        if sim >= 0.6: out.append((sim, j))
    out.sort(reverse=True)
    print('##', i, '| twins:', '; '.join('%s(%.2f,%s,%s)' % (j, s, cards[j]['answer'] or cards[j]['answerText'][:20], cards[j]['status'][:4]) for s, j in out[:6]) or '-')
