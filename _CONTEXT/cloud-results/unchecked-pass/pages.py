"""Job 6 batches 4+: split the UNCHECKED cards not yet examined into batches of 100 and 40-ish-card pages.
Skips every id in any ids.txt / examined.txt under cloud-results, plus batch 3 (branch claude/project-thread-sbli5x, list copied to batch3-examined.txt).
Order: problem and direct-answer cards first (settle by computation), then theory, by subject area."""
import json, glob, os
R = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(R, '..', '..', '..'))
cards = {}
for f in glob.glob(os.path.join(ROOT, 'bank', '*.json')):
    for c in json.load(open(f, encoding='utf-8')): cards[c['id']] = c
used = set()
for p in glob.glob(os.path.join(ROOT, '_CONTEXT', 'cloud-results', '**', '*.txt'), recursive=True):
    if os.path.basename(p) in ('ids.txt', 'examined.txt', 'batch3-examined.txt') and 'batch-4' not in p and 'batch-5' not in p and 'batch-6' not in p and 'batch-7' not in p:
        used |= set(l.strip() for l in open(p, encoding='utf-8') if l.strip())
left = [c for c in cards.values() if c['status'] == 'unchecked' and c['id'] not in used]
kind = lambda c: 0 if c.get('type') in ('Problem solving', 'Direct answer') else 1
left.sort(key=lambda c: (kind(c), c['subjectArea'], c['sheet'], str(c['no'])))
KEEP = ('id', 'sheet', 'no', 'subjectArea', 'topic', 'type', 'q', 'choices', 'answer', 'answerText', 'source', 'origQ', 'correction', 'myNotes', 'basis')
sizes = [100, 100, 100, len(left) - 300]
start = 0
for b, n in enumerate(sizes, 4):
    chunk = left[start:start + n]; start += n
    d = os.path.join(R, f'batch-{b}'); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'examined.txt'), 'w').write('\n'.join(c['id'] for c in chunk) + '\n')
    npages = 3 if n > 90 else 2
    per = -(-n // npages)
    for p in range(npages):
        page = chunk[p * per:(p + 1) * per]
        pd = os.path.join(d, f'page-{p + 1}'); os.makedirs(pd, exist_ok=True)
        json.dump([{k: c.get(k) for k in KEEP} for c in page], open(os.path.join(pd, 'cards.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'batch-{b}: {len(chunk)} cards, {npages} pages, problem cards {sum(1 for c in chunk if kind(c) == 0)}')
