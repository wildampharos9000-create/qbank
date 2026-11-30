import json,re
d=json.load(open('/home/user/qbank/bank/Materials Science and Engineering for ME.json'))
kw=re.compile(r'hardness|brinell|rockwell|vickers|knoop|charpy|izod|impact|ductil|brittle|fatigue|endurance|creep|fractur|toughness|slip|twin|schmid|hall|cold work|recrystal|annealing temp|strain harden|work harden|dislocation|yield|tensile|elastic|poisson|modulus|resilience|stress-strain|necking|ductility|elongation|reduction of area|true stress|proof|offset|S-N|stress concentration|griffith|solid solution|grain|recovery|bauschinger|mohs|shore|peening|stiffness|malleab|plastic',re.I)
out=[]
for c in d:
    t=c['q']+' '+' '.join(c['choices'].values())
    if kw.search(c['q']) and c['topic'] in('Material properties & testing',) or (kw.search(c['q']) and 'ardness' in c['q']):
        out.append(c)
print(len(out))
for c in out:
    print(c['id'],'|',c['q'][:230].replace('\n',' '),'|',{k:v[:50] for k,v in c['choices'].items()},'=>',c['answer'],'|',c['status'],c['flag'][:30])
