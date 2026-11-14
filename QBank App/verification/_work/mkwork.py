import pickle, re, openpyxl, os, glob
W=os.path.dirname(os.path.abspath(__file__))
pk=W+'/mdsp_src.pkl'
if not os.path.exists(pk):
    import pdfplumber
    store={}
    for p in glob.glob('DONE/MD Reviewer/MDSP/*.pdf'):
        with pdfplumber.open(p) as d:
            store[os.path.basename(p)]='\n'.join((pg.extract_text() or '') for pg in d.pages)
        print('read', os.path.basename(p))
    pickle.dump(store, open(pk,'wb'))
store=pickle.load(open(pk,'rb'))
flat={fn:re.sub(r'\s+',' ',t) for fn,t in store.items()}
low={fn:t.lower() for fn,t in flat.items()}
wb=openpyxl.load_workbook('MASTER Question Bank.xlsx',read_only=True); ws=wb.active
rows=list(ws.iter_rows(values_only=True)); i={n:k for k,n in enumerate(rows[0])}
u=[r for r in rows[1:] if r[i['Status']]=='UNKNOWN' and r[i['Sheet']]=='MDSP IBONG']
out=[]
for r in u:
    cid=r[i['CardID']]; n=cid.split('|')[-1]
    q=' '.join(str(r[i['Question']] or '').split())
    key=q[:55].lower(); src=str(r[i['Source']]).split(' p')[0].strip(); frag=None
    for fn in [src]+[f for f in low if f!=src]:
        p=low[fn].find(key)
        if p>=0 and key: frag=flat[fn][p:p+900]; break
    opts=' | '.join(f"{L}) {' '.join(str(r[i[L]] or '').split())}" for L in 'ABCD' if r[i[L]])
    out.append(f"### {n}\nQ: {q}\nO: {opts}\nKEY: {r[i['Answer']] or '?'} = {' '.join(str(r[i['Answer text']] or '').split())}\nSRC: {frag or '-'}\n")
open(W+'/mdsp_work.txt','w').write('\n'.join(out))
print('remaining MDSP unresolved:', len(u))
