"""Rebuild every Solutions: pointer from a SHEET-QUALIFIED coverage map.
Clears all pointers first, then writes only the ones that are true.
Run after editing any solutions file."""
import openpyxl, re, glob, os
from openpyxl.styles import Alignment
wrap=Alignment(wrap_text=True, vertical='top')
OWNER={'SOLUTIONS 2026-08-07 - ALCO Problem Sets.md':'ALCO Problem Sets',
       'SOLUTIONS 2026-08-07b - IBONG PIPE.md':'IBONG PIPE',
       'SOLUTIONS 2026-08-07c - MDSP IBONG (continued).md':'MDSP IBONG',
       'SOLUTIONS 2026-07-31 - MDSP IBONG.md':'MDSP IBONG',
       'SOLUTIONS 2026-08-07d - More Practice Solving.md':'More Practice Solving',
       'SOLUTIONS 2026-08-08 - PIPE Bank.md':'PIPE Bank 1-2399',
       'SOLUTIONS 2026-08-08c - Ref Prob.md':'Ref Prob',
       'SOLUTIONS 2026-08-08d - Bluebook.md':'Bluebook'}
cov={}
for f in sorted(glob.glob("QBank App/verification/solutions/*.md")):
    base=os.path.basename(f); t=open(f,encoding='utf-8',errors='ignore').read(); sheet=OWNER.get(base)
    for h in re.findall(r'^### .*$', t, re.M):
        head=h.split('—')[0]
        for m in re.finditer(r'`([A-Z]+\|([^`|]+)\|(\d+))`', head):
            cov[(m.group(2), int(m.group(3)))]=base
        if sheet:
            for n in re.findall(r'(?<![\d.])\d{1,4}(?![\d.])', head): cov.setdefault((sheet,int(n)), base)
    # body-level CardIDs written in backticks anywhere in the file (the 29 July file uses these)
    for m in re.finditer(r'`([A-Z]+\|([^`|]+)\|(\d+))`', t):
        cov.setdefault((m.group(2), int(m.group(3))), base)
    if sheet:
        for m in re.finditer(r'^\|\s*([\d,\s]+?)\s*\|', t, re.M):
            for n in re.findall(r'\d+', m.group(1)): cov.setdefault((sheet,int(n)), base)
wb=openpyxl.load_workbook('MASTER Question Bank.xlsx'); ws=wb['Questions']
i={n:k+1 for k,n in enumerate(c.value for c in ws[1])}
setn=0
for r in range(2, ws.max_row+1):
    b=str(ws.cell(r,i['Basis']).value or '')
    b2=re.sub(r'\s*((Solutions|Worked solution):\s*)?verification/solutions/[^\n]*?\.md\s*\.?$','',b).rstrip()
    key=(ws.cell(r,i['Sheet']).value, int(str(ws.cell(r,i['CardID']).value).split('|')[-1]))
    if ws.cell(r,i['Status']).value=='CONFIRMED' and '[recomputed' in b2 and key in cov:
        b2=b2.rstrip('.')+'. Solutions: verification/solutions/'+cov[key]; setn+=1
    ws.cell(r,i['Basis']).value=b2; ws.cell(r,i['Basis']).alignment=wrap
wb.save('MASTER Question Bank.xlsx')
print('coverage entries %d | pointers written %d' % (len(cov), setn))
