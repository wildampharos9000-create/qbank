"""Print cards of a group page: python3 show.py <group> <page 1-based> [size]"""
import json, glob, os, sys
R = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(R, '..', '..', '..'))
cards = {}
for f in glob.glob(os.path.join(ROOT, 'bank', '*.json')):
    for c in json.load(open(f, encoding='utf-8')): cards[c['id']] = c
g = json.load(open(os.path.join(R, 'groups.json')))
name, page = sys.argv[1], int(sys.argv[2]); size = int(sys.argv[3]) if len(sys.argv) > 3 else 40
for n, i in enumerate(g[name][(page-1)*size: page*size], (page-1)*size+1):
    c = cards[i]; ch = c.get('choices') or {}
    print('## %d %s [%s|%s|key %s]' % (n, i, c['status'], c['type'], c['answer']))
    print('Q:', c['q'].replace('\n', ' / '))
    for k in 'ABCD':
        if ch.get(k) is not None: print(' %s) %s' % (k, ch[k]))
    print(' basis:', (c.get('basis') or '')[:int(os.environ.get('BL','220'))].replace('\n', ' '))
