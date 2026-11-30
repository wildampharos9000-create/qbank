import json,re
D=json.load(open('/tmp/claude-0/sr/data.json'))
courses=D['courses'];ov=D['ov'];need=set(D['need'])
disp=lambda n:{'Power Plant Design with Renewable Energy':'Power Plant Engineering'}.get(n,n)
semname=lambda s:s.replace(' - ',', ').replace('Semester','semester')
skip_sub=re.compile(r'RA 11058|HIRAC')
L=[]
L.append('# Study Roadmap: Foundations up to Industrial Plant Engineering and Machine Design 2\n')
L.append('Made 2026-11-30 from the QBank topic outline (`TOPIC OUTLINE.md`), the curriculum order (`_CONTEXT/WRITING-LADDER.md`) and the course overviews in the vault. Card counts are how many bank questions sit under each topic, which may be a rough guide to how often a topic shows up on the board exam.\n')
L.append('## How to read this list\n')
L.append('- Courses run in curriculum order, 1st Year 1st semester first.')
L.append('- **Core** marks a course on the official prerequisite chain that leads to Industrial Plant Engineering, Power Plant Engineering or Machine Design 2. **Supporting** marks a board course outside that chain. Some supporting courses (General Mathematics, Differential Equations, Dynamics of Rigid Bodies, Heat Transfer) still seem worth doing early, since the later courses lean on them even though they are not listed as formal prerequisites.')
L.append('- Under each course: topics in bold, subtopics as tick boxes, and the smaller pieces of a subtopic after the colon. Ticking boxes in Obsidian should work for tracking a weekly routine.')
L.append('- "Pack" tells you which reading pack already covers a topic. "No pack yet" means there is no reading for it so far, so you would need another source for now.')
L.append('- Power Plant Engineering is the vault name for the course the curriculum calls Power Plant Design with Renewable Energy. It is included in full here.\n')
# prerequisite map
L.append('## Prerequisite chain\n')
L.append('Each line reads "course: what it needs first".\n')
for c in courses:
    n=c['name']
    if n in need:
        pre=ov[n]['pre']
        L.append(f'- {disp(n)}: '+(', '.join(disp(p) for p in pre) if pre else 'nothing'))
L.append('')
# summary table
L.append('## All courses at a glance\n')
L.append('| # | Semester | Course | Role | Bank cards | Reading packs |')
L.append('|---|---|---|---|---|---|')
for i,c in enumerate(courses,1):
    n=c['name'];o=ov[n];k=len(o['packs'])+len(o.get('cloud',[]))
    L.append(f"| {i} | {semname(c['sem'])} | {disp(n)} | {'Core' if n in need else 'Supporting'} | {c['cards']} | {k if k else 'none yet'} |")
L.append('')
sem=None
for i,c in enumerate(courses,1):
    n=c['name'];o=ov[n]
    if c['sem']!=sem:
        sem=c['sem'];L.append(f'## {semname(sem)}\n')
    L.append(f"### {i}. {disp(n)} ({'Core' if n in need else 'Supporting'})\n")
    pre=o['pre']
    L.append(f"Needs first: {', '.join(disp(p) for p in pre) if pre else 'nothing'}. Bank cards: {c['cards']}.\n")
    if o['packs']:
        L.append('Reading packs in the vault: '+'; '.join(o['packs'])+'.\n')
    if o.get('cloud'):
        L.append('Reading packs written in the cloud and waiting to be filed into the vault on the PC: '+'; '.join(o['cloud'])+'.\n')
    if n=='Materials Science and Engineering for ME':
        L.append('Reading packs: first ones (D3D.1, D3D.2) are drafted but paused, not filed yet.\n')
    if not o['packs'] and not o.get('cloud') and n!='Materials Science and Engineering for ME':
        L.append('Reading packs: none yet.\n')
    for t in c['topics']:
        w=o['where'].get(t['name']) or o['where'].get(t['name'].replace(':','-'))
        if t['name'].startswith('Plant load') and n.startswith('Power Plant'): w='P4C.7'
        if t['name'].startswith('Levers, crankshafts') and n=='Machine Design 2': w='D6.4 and D6.14'
        MAN={('Fluid Mechanics','Fluid properties'):'P2B.2',('Fluid Mechanics','Fluid statics & pressure'):'P2B.3',('Fluid Mechanics','Fluid flow & energy equations'):'P2B.4',('Fluid Mechanics','Pipe flow & losses'):'P2B.6',('Fluid Mechanics','Flow measurement'):'P2B.8',
 ('Mechanics of Deformable Bodies','Simple stress & strain'):'D3B.2, D3B.3',('Mechanics of Deformable Bodies','Torsion'):'D3B.4',('Mechanics of Deformable Bodies','Beams & bending'):'D3B.5, D3B.6, D3B.9',('Mechanics of Deformable Bodies','Columns & combined loading'):'D3B.1, D3B.7, D3B.8',
 ('Engineering Economics','Interest & time value of money'):'M5B.1',('Engineering Economics','Annuities, depreciation & valuation'):'M5B.1, M5B.3, M5B.5',('Engineering Economics','Engineering economy: costs & decisions'):'M5B.2, M5B.4',
 ('Engineering Management','Management & organization'):'M6.1 to M6.5',('Fluid Machineries','Hydraulic turbines'):'P3C.5',
 ('Machine Elements','Mechanisms & kinematics of machinery'):'D4A.1 to D4A.4',('Machine Elements','Machine element fundamentals'):'D4A.1, D4A.5'}
        if (n,t['name']) in MAN: w=MAN[(n,t['name'])]
        ow=w if (w and w!='no pack yet') else None
        if not ow:
            norm=lambda x:re.sub(r'[^a-z ]','',x.lower().replace('&','and')).split()
            tw=set(norm(t['name']))-{'and','of','the','level'}
            best=None
            for p in o['packs']+o.get('cloud',[]):
                pw=set(norm(p.split(' ',1)[1]))
                sc=len(tw&pw)/max(1,len(tw))
                if sc>=0.6 and (best is None or sc>best[0]): best=(sc,p.split(' ')[0])
            if best: w=best[1]
            elif ow: w=ow
        tag=''
        if w and w!='no pack yet': tag=f' (Pack: {w})'
        elif o.get('cloud'): tag=''
        elif o['packs'] or w=='no pack yet': tag=' (No pack yet)'
        L.append(f"- **{t['name']}** ({t['n']} cards){tag}")
        for s in t['subs']:
            if skip_sub.search(s['name']) and n!='Basic Occupational Safety and Health': continue
            extra=[(x.split(' (')[0] if ('(' in x and ')' not in x) else x) for x in s['ss'] if x.lower()!=s['name'].lower()]
            line=f"    - [ ] {s['name']}"
            if extra: line+=': '+'; '.join(extra)
            L.append(line)
    L.append('')
txt='\n'.join(L).replace('—',',').replace(' – ',', ')
open('/tmp/claude-0/sr/STUDY-ROADMAP.md','w',encoding='utf-8').write(txt)
print(len(txt.splitlines()),len(txt))
