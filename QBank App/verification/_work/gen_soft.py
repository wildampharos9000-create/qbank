"""Rescan every stem that starts mid-sentence against its own source.

Two outcomes only, and the source decides which:
  MATCH    the reviewer prints the stem exactly as the card has it - the truncation is
           the source's, nothing was lost in extraction
  RESTORE  the source prints more, and the missing opening is copied in verbatim

Anything the gate rejects is reported, never written. Same gate as the bucket-A pass:
the stored stem must still be recognisable in the proposal, no answer or solution text
may have leaked in, no second question number may appear, and the growth must be
believable.
"""
import json, os, re, sys, difflib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import openpyxl
from srcmap import resolve
from reextract import best_item, norm
from parse_item import parse
from propose import xl_row, ppt_slide, doc_text

XL = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(HERE))), 'MASTER Question Bank.xlsx')
rows = list(openpyxl.load_workbook(XL, read_only=True)['Questions'].iter_rows(values_only=True))
I = {n: k for k, n in enumerate(rows[0])}
BY = {r[I['CardID']]: r for r in rows[1:]}
TODO = json.load(open(os.path.join(HERE, 'soft_todo.json')))

ok, bad = {}, []
for n, cid in enumerate(TODO):
    r = BY.get(cid)
    if r is None:
        bad.append((cid, 'not in the workbook', '')); continue
    q = str(r[I['Question']] or '')
    src = str(r[I['Source']] or '')
    path, page = resolve(src)
    ext = (path or '').rsplit('.', 1)[-1].lower()
    m = re.search(r'(?:row|slide)(\d+)', src); idx = int(m.group(1)) if m else None
    prop = None; where = ''
    try:
        if ext == 'pdf' and page:
            sc, it, p = best_item(path, page, q, window=2)
            if it and sc >= 0.55:
                prop = parse(it); where = '%s p%s (%.2f)' % (os.path.basename(path), p, sc)
        elif ext == 'xlsx' and idx:
            best = None
            for sheet, row in xl_row(path, idx):
                cells = ['' if c is None else str(c) for c in row]
                if not cells: continue
                j = max(range(len(cells)), key=lambda k: difflib.SequenceMatcher(
                    None, norm(q)[:80], norm(cells[k])[:80]).ratio())
                rr = difflib.SequenceMatcher(None, norm(q)[:80], norm(cells[j])[:80]).ratio()
                if best is None or rr > best[0]: best = (rr, sheet, cells, j)
            if best and best[0] >= 0.55:
                rr, sheet, cells, j = best
                prop = dict(stem=re.sub(r'\s+', ' ', cells[j]).strip(), options={}, key=None,
                            key_text=None, layout='')
                where = '%s %s row %d (%.2f)' % (os.path.basename(path), sheet, idx, rr)
        elif ext == 'pptx' and idx:
            t = ppt_slide(path, idx) or ''
            blocks = [b.strip() for b in t.split('\n') if b.strip()]
            if blocks:
                b = max(blocks, key=lambda x: difflib.SequenceMatcher(None, norm(q)[:80], norm(x)[:80]).ratio())
                rr = difflib.SequenceMatcher(None, norm(q)[:80], norm(b)[:80]).ratio()
                if rr >= 0.55:
                    prop = dict(stem=b, options={}, key=None, key_text=None, layout='')
                    where = '%s slide %d (%.2f)' % (os.path.basename(path), idx, rr)
        elif ext == 'doc':
            t = doc_text(path)
            blocks = [b.strip() for b in re.split(r'\n\s*\n', t) if b.strip()]
            if blocks:
                b = max(blocks, key=lambda x: difflib.SequenceMatcher(None, norm(q)[:90], norm(x)[:90]).ratio())
                rr = difflib.SequenceMatcher(None, norm(q)[:90], norm(b)[:90]).ratio()
                if rr >= 0.55:
                    prop = parse(b); where = '%s (%.2f)' % (os.path.basename(path), rr)
    except Exception as e:
        bad.append((cid, 'source read failed: %s' % e, src)); continue

    if not prop or not prop['stem']:
        bad.append((cid, 'no confident source item', where or src)); continue
    s_new = prop['stem']; s_old = re.sub(r'\s+', ' ', q).strip()
    head = norm(s_old)[:34]
    reasons = []
    if head and difflib.SequenceMatcher(None, head, norm(s_new)[-len(head):] if norm(s_new).endswith(head) else norm(s_new)[:len(head)]).ratio() < 0.80 \
       and head not in norm(s_new):
        reasons.append('stored stem not recognisable in the proposal')
    if re.search(r'(?i)\b(answer|solution)\b\s*[:.]', s_new): reasons.append('answer or solution text leaked in')
    if re.search(r'\s\d{1,3}\s*[.)]\s+[A-Z]', s_new): reasons.append('a second question number inside the stem')
    if len(s_new) > 4.0 * max(len(s_old), 40): reasons.append('grew implausibly (%d -> %d)' % (len(s_old), len(s_new)))
    if reasons:
        bad.append((cid, '; '.join(reasons), where)); continue
    ok[cid] = dict(where=where, old=s_old, stem=s_new,
                   same=difflib.SequenceMatcher(None, s_old, s_new).ratio() > 0.985)

json.dump(ok, open(os.path.join(HERE, 'soft_proposals.json'), 'w'), indent=0)
json.dump(bad, open(os.path.join(HERE, 'soft_rejected.json'), 'w'), indent=0)
same = sum(1 for v in ok.values() if v['same'])
print('read %d | source prints it the same: %d | source prints more: %d | could not read: %d'
      % (len(TODO), same, len(ok) - same, len(bad)))
