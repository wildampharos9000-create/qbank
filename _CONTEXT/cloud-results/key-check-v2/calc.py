"""Job 8 recheck: one printed line per card. python3 calc.py"""
from math import pi, sqrt, exp
out=[]
def L(c,t): out.append('%-34s %s'%(c,t))
# condenser family: full compressor work counts as condenser heat
for tr,dt,lab in ((100,10,'ALCO Book 258'),(150,10,'IBONG 284/308, Ref Prob 132'),(150,12,'ALCO Refresher 46')):
    q=tr*3.5168; w=q/5.86
    L(lab,'full W: %.2f kg/s; 0.65W: %.2f kg/s'%((q+w)/(4.187*dt),(q+.65*w)/(4.187*dt)))
# 1030 Soderberg, n=2.5, D/2=750 mm, Sy 480, Se 205
def t(pmax): pm,pa=(pmax+750)/2,(pmax-750)/2; return 2.5*750*(pm/480e3+pa/205e3)
L('MDSP IBONG 1030','pmax 3350: %.2f mm; 3550: %.2f mm (A 21.2)'%(t(3350),t(3550)))
lo=min(range(3000,4000),key=lambda p:abs(t(p)-21.2)); L('1030 back-solve','pmax giving 21.20 mm = %d kPa; 21.15..21.25 mm = %d..%d'%(lo,*[p for p in (min(range(3000,4000),key=lambda p:abs(t(p)-21.15)),min(range(3000,4000),key=lambda p:abs(t(p)-21.25)))]))
# stainless density range
w=174.5/0.45359237
for d in (7.70,7.75,7.80): L('MDSP IBONG 1072/1218/1329','rho %.2f: %.1f lb'%(d,w*d/7.85))
L('1072 options','A 305.79, B 426.70, C 347.96, D 382.3: nearest to 377-382 is D (gap to C >= %.0f lb)'%(377.4-347.96))
# specific speed, double-overhung, 20000 hp, 275 rpm
for H in (900,1100):
    L('Ns H=%d'%H,'per wheel %.3f; total %.3f'%(275*sqrt(10000)/H**1.25,275*sqrt(20000)/H**1.25))
# oxy cutting
for v in (8,9): L('oxy cut 48 in at %d ipm'%v,'%.0f s'%(48/v*60))
L('305','clockwise 45 deg: y^2-x^2=2 (D)')
L('ALCO PS 22','by volume h=%.3f m'%(10/(9.81*.92)))
print('\n'.join(out))
