import openpyxl, importlib.util, glob, os
from openpyxl.styles import Alignment
W=os.path.dirname(os.path.abspath(__file__))
wrap=Alignment(wrap_text=True, vertical='top')
V={}
for f in sorted(glob.glob(W+'/v_*.py')):
    n=os.path.basename(f)[:-3]
    s=importlib.util.spec_from_file_location(n,f); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
    V.update(m.V)
wb=openpyxl.load_workbook('MASTER Question Bank.xlsx'); ws=wb.active
h=[c.value for c in ws[1]]; i={n:k+1 for k,n in enumerate(h)}
n=0; miss=set(V)
for r in range(2, ws.max_row+1):
    cid=ws.cell(r,i['CardID']).value
    if cid in V:
        v=V[cid]
        ws.cell(r,i['Status']).value=v[0]; ws.cell(r,i['Status']).alignment=wrap
        ws.cell(r,i['Basis']).value=v[1];  ws.cell(r,i['Basis']).alignment=wrap
        if len(v)==4:
            ws.cell(r,i['Answer']).value=v[2]; ws.cell(r,i['Answer']).alignment=wrap
            ws.cell(r,i['Answer text']).value=v[3]; ws.cell(r,i['Answer text']).alignment=wrap
        n+=1; miss.discard(cid)
print('applied',n,'of',len(V),'| not found:',miss)
wb.save('MASTER Question Bank.xlsx')
