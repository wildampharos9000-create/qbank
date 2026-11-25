import sys, sample
a,b=int(sys.argv[1]),int(sys.argv[2])
for n,i in enumerate(sample.pick[a:b],a):
    c=sample.cards[i]
    ch=' | '.join(f"{k}:{v}" for k,v in (c['choices'] or {}).items())
    print(f"#{n} {i} [{c['type']}]\n Q: {c['q']}\n {ch}\n KEY: {c['answer']} {c.get('answerText') or ''}\n")
