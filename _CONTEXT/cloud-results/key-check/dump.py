"""Print compact worksheet lines for the given ids (argv or stdin)."""
import json, glob, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
cards = {}
for f in glob.glob(os.path.join(ROOT, 'bank', '*.json')):
    for c in json.load(open(f, encoding='utf-8')):
        cards[c['id']] = c
ids = sys.argv[1:] or [l.strip() for l in sys.stdin if l.strip()]
for i in ids:
    c = cards.get(i)
    if not c: print('## MISSING', i); continue
    ch = c.get('choices') or {}
    print('## %s [%s|%s|key %s] %s' % (i, c['status'], c['type'], c['answer'], c.get('topic','')))
    print('Q:', c['q'])
    for k in 'ABCD':
        if ch.get(k): print(' %s) %s' % (k, ch[k]))
    if not ch and c.get('answerText'): print(' ANS:', c['answerText'])
    print(' basis:', (c.get('basis') or '')[:300])
    if c.get('flag'): print(' flag:', c['flag'][:200])
