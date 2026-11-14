"""Bucket A: propose a verbatim restoration and run a cleanliness gate over it.

The gate exists because of the 7 August failure, when 47 stems were restored from spliced
two-column text and all 47 had to be reverted. A proposal is REJECTED unless:
  - the stored stem's opening still appears in the proposal (it is the same question)
  - no 'Answer'/'Solution'/'Ans.' text leaked into the stem
  - no second question number appears inside it
  - the length grew by a believable amount, not a wild one
Rejected cards are reported, not written.
"""
import json, os, re, sys, difflib
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from srcmap import resolve
from reextract import best_item, norm
from parse_item import parse
from propose import xl_row

import openpyxl
XL=os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(HERE))),'MASTER Question Bank.xlsx')
_rows=list(openpyxl.load_workbook(XL,read_only=True).active.iter_rows(values_only=True))
_i={n:k for k,n in enumerate(_rows[0])}
FULL={r[_i['CardID']]: r for r in _rows[1:]}
D=json.load(open(os.path.join(HERE,'unknown_buckets.json')))['A']
# the bucket file truncates the stem for readability; always work from the workbook itself
D=[(c[0], c[1], str(FULL[c[0]][_i['Question']] or ''), c[3]) for c in D]
ok, bad = {}, []
for cid, src, q, basis in D:
    path,page=resolve(src); ext=(path or '').rsplit('.',1)[-1].lower()
    m=re.search(r'(?:row|slide)(\d+)',str(src)); idx=int(m.group(1)) if m else None
    prop=None; where=''
    if ext=='pdf' and page:
        sc,it,p=best_item(path,page,q,window=2)
        if it and sc>=0.55:
            prop=parse(it); where='%s p%s (match %.2f)'%(os.path.basename(path),p,sc)
    elif ext=='doc':
        from propose import doc_text
        t=doc_text(path); blocks=[b.strip() for b in re.split(r'\n\s*\n',t) if b.strip()]
        if blocks:
            b=max(blocks,key=lambda x: difflib.SequenceMatcher(None,norm(q)[:90],norm(x)[:90]).ratio())
            r=difflib.SequenceMatcher(None,norm(q)[:90],norm(b)[:90]).ratio()
            if r>=0.55:
                prop=parse(b); where='%s (match %.2f)'%(os.path.basename(path),r)
    elif ext=='xlsx' and idx:
        rowsets=xl_row(path,idx)
        best=None
        for sheet,row in rowsets:
            cells=[('' if c is None else str(c)) for c in row]
            j=max(range(len(cells)), key=lambda k: difflib.SequenceMatcher(None,norm(q)[:80],norm(cells[k])[:80]).ratio())
            r=difflib.SequenceMatcher(None,norm(q)[:80],norm(cells[j])[:80]).ratio()
            if best is None or r>best[0]: best=(r,sheet,cells,j)
        if best and best[0]>=0.55:
            r,sheet,cells,j=best
            opts=[c for c in cells[j+1:j+5]]
            prop=dict(stem=re.sub(r'\s+',' ',cells[j]).strip(),
                      options={L:re.sub(r'\s+',' ',o).strip() for L,o in zip('ABCD',opts) if o.strip()},
                      key=(cells[j+5].strip().upper()[:1] if len(cells)>j+5 else None), key_text=None,
                      layout='mcq' if any(o.strip() for o in opts) else 'direct')
            prop['key_text']=prop['options'].get(prop['key'])
            where='%s %s row %d (match %.2f)'%(os.path.basename(path),sheet,idx,r)
    if not prop or not prop['stem']:
        bad.append((cid,'no confident source item',where)); continue
    s_new, s_old = prop['stem'], re.sub(r'\s+',' ',q).strip()
    reasons=[]
    head=norm(s_old)[:34]
    if head and difflib.SequenceMatcher(None, head, norm(s_new)[:len(head)]).ratio() < 0.80:
        reasons.append('opening of the stored stem does not match the proposal')
    if re.search(r'(?i)\b(answer|solution)\b\s*[:.]', s_new): reasons.append('answer or solution text leaked in')
    if re.search(r'\s\d{1,3}\s*[.)]\s+[A-Z]', s_new): reasons.append('a second question number inside the stem')
    if len(s_new) > 4.0*max(len(s_old),40) and len(s_old) > 60:
        reasons.append('grew implausibly (%d -> %d chars)'%(len(s_old),len(s_new)))
    if reasons: bad.append((cid,'; '.join(reasons),where)); continue
    ok[cid]=dict(where=where, stem=s_new, old=s_old, opts=prop['options'],
                 key=prop['key'], key_text=prop['key_text'], layout=prop['layout'],
                 grew=len(s_new)-len(s_old))
json.dump(ok, open(os.path.join(HERE,'a_proposals.json'),'w'), indent=0)
json.dump(bad, open(os.path.join(HERE,'a_rejected.json'),'w'), indent=0)
print('accepted %d, rejected %d'%(len(ok),len(bad)))
for c in bad: print('  REJECT', c[0], '|', c[1], '|', c[2])
