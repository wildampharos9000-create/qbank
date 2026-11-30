import re, os, glob, sys
R='/home/user/qbank'
out=open(os.path.join(R,'TOPIC OUTLINE.md'),encoding='utf-8').read().splitlines()
# parse outline
courses=[];cur=None;sem=None;topic=None;sub=None
for ln in out:
    m=re.match(r'^## (\d\w\w Year - \d\w\w Semester)',ln)
    if m: sem=m.group(1);continue
    m=re.match(r'^### (.+?)\s+\((\d+)\)\s*$',ln)
    if m:
        cur={'name':m.group(1),'cards':int(m.group(2)),'sem':sem,'topics':[]};courses.append(cur);continue
    if cur is None: continue
    m=re.match(r'^- \*\*(.+?)\*\* \((\d+)\)',ln)
    if m: topic={'name':m.group(1),'n':int(m.group(2)),'subs':[]};cur['topics'].append(topic);continue
    m=re.match(r'^    - (.+?) \((\d+)\)\s*$',ln)
    if m and topic is not None: sub={'name':m.group(1),'n':int(m.group(2)),'ss':[]};topic['subs'].append(sub);continue
    m=re.match(r'^        - (.+?) \((\d+)\)\s*$',ln)
    if m and sub is not None:
        nm=m.group(1)
        if '—' in nm: continue
        sub['ss'].append(nm)
# overviews
alias={'Advanced Engineering Mathematics':'Advanced Mathematics for ME','Materials Science and Engineering':'Materials Science and Engineering for ME',
 'Air Conditioning and Ventilation':'Air-conditioning and Ventilation Systems','Instrumentation and Control':'Control Engineering',
 'Power Plant Design with Renewable Energy':'Power Plant Design with Renewable Energy'}
code2name={};ov={}
for f in glob.glob(R+'/notes/*/*/*.0 Course Overview.md'):
    t=open(f,encoding='utf-8').read()
    code=os.path.basename(f).split(' ')[0][:-2]
    s=re.search(r'^subject:\s*"?(.+?)"?\s*$',t,re.M).group(1)
    s=alias.get(s,s); code2name[code]=s
    pre=re.search(r'^\| Prerequisites \| (.+?) \|\s*$',t,re.M).group(1)
    where={}
    for m in re.finditer(r'^\| \[\[(.+?)\]\] \| [\d,]+ \| (.+?) \|',t,re.M): where[m.group(1)]=m.group(2)
    packs=[]
    d=os.path.dirname(f)
    for p in sorted(glob.glob(d+'/*.md')):
        b=os.path.basename(p)[:-3]
        if re.match(r'^[A-Z]\d[A-Z]?\.\d+ ',b) and not re.match(r'^[A-Z]\d[A-Z]?\.0 ',b): packs.append(b)
    ov[s]={'pre_raw':pre,'where':where,'packs':packs,'folder':os.path.basename(d),'code':code}
for s,o in ov.items():
    codes=re.findall(r'\[\[(\w+)\.0 Course Overview',o['pre_raw'])
    o['pre']=[code2name[c] for c in codes]
    if 'Physics for Engineers 2' in o['pre_raw']: o['pre'].append('Physics for Engineers')
# cloud packs (merged on main, waiting to be filed on PC)
for d in glob.glob(R+'/_CONTEXT/cloud-results/packs-*/*/'):
    folder=os.path.basename(d.rstrip('/'))
    for s,o in ov.items():
        if o['folder']==folder:
            for p in sorted(glob.glob(d+'*.md')):
                b=os.path.basename(p)[:-3]
                if re.match(r'^[A-Z]\d[A-Z]?\.\d+ ',b) and b not in o['packs']: o.setdefault('cloud',[]).append(b)
names=[c['name'] for c in courses]
missing=[s for s in ov if s not in names]
print('unmatched overview',missing,file=sys.stderr)
targets=['Industrial Plant Engineering','Machine Design 2','Power Plant Design with Renewable Energy']
need=set()
def walk(n):
    if n in need: return
    need.add(n)
    for p in ov.get(n,{}).get('pre',[]): walk(p)
for t in targets: walk(t)
import json
json.dump({'courses':courses,'ov':ov,'need':sorted(need)},open('/tmp/claude-0/sr/data.json','w'),indent=1,ensure_ascii=False)
for c in courses: print(('*' if c['name'] in need else ' '),c['name'],'| pre:',ov.get(c['name'],{}).get('pre'),'| packs',len(ov.get(c['name'],{}).get('packs',[])),'+cloud',len(ov.get(c['name'],{}).get('cloud',[])),file=sys.stderr)
