"""Compact bucket-A proposal: stored stem against the source item, one card per block."""
import json, os, re, sys, difflib
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from srcmap import resolve
from reextract import best_item, norm
from propose import xl_row, ppt_slide, doc_text
D=json.load(open(os.path.join(HERE,'unknown_buckets.json')))['A']
lo=int(sys.argv[1]) if len(sys.argv)>1 else 0
hi=int(sys.argv[2]) if len(sys.argv)>2 else 10**6
for cid, src, q, basis in D[lo:hi]:
    path,page=resolve(src); ext=(path or '').rsplit('.',1)[-1].lower()
    m=re.search(r'(?:row|slide)(\d+)',str(src)); idx=int(m.group(1)) if m else None
    print('='*90); print(cid,'<-',src); print(' NOW :',q[:130])
    if ext=='pdf' and page:
        sc,it,p=best_item(path,page,q,window=2)
        print(' SRC %.2f p%s:'%(sc,p), ' / '.join(l.strip() for l in (it or '').split('\n'))[:600])
    elif ext=='xlsx' and idx:
        for sheet,row in xl_row(path,idx):
            cells=[str(c).replace('\n',' ') for c in row if c is not None and str(c).strip()]
            if cells: print(' SRC [%s]:'%sheet, ' | '.join(cells)[:600])
    elif ext=='pptx' and idx:
        print(' SRC [slide %d]:'%idx, ' / '.join((ppt_slide(path,idx) or '').split('\n'))[:600])
    elif ext=='doc':
        t=doc_text(path); blocks=[b.strip() for b in re.split(r'\n\s*\n',t) if b.strip()]
        best=max(blocks,key=lambda b: difflib.SequenceMatcher(None,norm(q)[:90],norm(b)[:90]).ratio(),default='')
        print(' SRC %.2f:'%difflib.SequenceMatcher(None,norm(q)[:90],norm(best)[:90]).ratio(),
              ' / '.join(best.split('\n'))[:600])
