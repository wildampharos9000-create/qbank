"""Job 7: draw 200 CONFIRMED cards, seed 20261125, skipping ids used by Jobs 1 to 6."""
import json, glob, os, random
R = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(R, '..', '..', '..'))
cards = {}
for f in sorted(glob.glob(os.path.join(ROOT, 'bank', '*.json'))):
    for c in json.load(open(f, encoding='utf-8')): cards[c['id']] = c
used = set()
for p in glob.glob(os.path.join(R, '..', 'ids.txt')) + glob.glob(os.path.join(R, '..', '*', 'ids.txt')) + glob.glob(os.path.join(R, '..', '*', '*', 'ids.txt')):
    if os.path.abspath(p).startswith(R): continue
    used |= set(l.strip() for l in open(p) if l.strip())
for p in glob.glob(os.path.join(R, '..', 'unchecked-pass', '*', 'examined.txt')):
    used |= set(l.strip() for l in open(p) if l.strip())
pool = sorted(i for i, c in cards.items() if c['status'] == 'confirmed' and i not in used)
random.seed(20261125)
pick = random.sample(pool, 200)
if __name__ == '__main__':
    open(os.path.join(R, 'sample-ids.txt'), 'w', encoding='utf-8').write('\n'.join(pick) + '\n')
    print(len(pool), 'in pool;', len(pick), 'drawn')
