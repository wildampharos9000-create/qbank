import math
from fractions import Fraction as F
NA=6.022e23
print("WE1 Cu isotopes", 0.6915*62.9296+0.3085*64.9278, "atoms in 10 g Cu", 10/63.546*NA)
print("Bohr n3->2", 13.6*(1/4-1/9), 1239.84/(13.6*(1/4-1/9)))
for n,(a,b) in {'NaCl':(0.9,3.0),'MgO':(1.2,3.5),'SiC':(1.8,2.5),'CaF2':(1.0,4.0),'Fe-Cu?':(1.8,1.9)}.items():
    print(n, 100*(1-math.exp(-0.25*(a-b)**2)))
A,B,n=1.436,7.32e-6,8
r0=(n*B/A)**(1/(n-1)); E0=-A/r0+B/r0**n
print("r0",r0,"E0",E0, "check", E0)
# stiffness: d2E/dr2 at r0 in eV/nm2
k=-2*A/r0**3+n*(n+1)*B/r0**(n+2)
print("k eV/nm2",k, "N/m", k*1.602e-19/1e-18)
# APF
R=1
apf={'SC':(1,2*R,1),'BCC':(2,4*R/math.sqrt(3),8),'FCC':(4,4*R/math.sqrt(2),12)}
for k_,(nat,a,cn) in apf.items(): print(k_,nat,a,cn,nat*4/3*math.pi*R**3/a**3)
print("HCP", 6*4/3*math.pi/(3*math.sqrt(3)/2*4*math.sqrt(8/3)*1), "c/a",math.sqrt(8/3))
print("a/R", 4/math.sqrt(3),4/math.sqrt(2))
def rho(n,A_,V): return n*A_/(V*NA)
nm3=1e-21 # cm3 per nm3 -> 1 nm3=1e-21 cm3
for nm,nat,A_,R_,s in [('Cu',4,63.55,0.128,'fcc'),('Al',4,26.98,0.143,'fcc'),('Fe',2,55.85,0.124,'bcc'),('W',2,183.84,0.137,'bcc')]:
    a=4*R_/math.sqrt(2) if s=='fcc' else 4*R_/math.sqrt(3)
    print(nm,a,rho(nat,A_,a**3*nm3))
a=4*0.125/math.sqrt(3); print("Cr",a,rho(2,52.00,a**3*nm3), 7.19*a**3*nm3*NA/52.00)
for nm,a,c,A_ in [('Mg',0.3209,0.5211,24.31),('Ti',0.2950,0.4686,47.87),('Zn',0.2665,0.4947,65.38)]:
    V=3*math.sqrt(3)/2*a*a*c; print(nm,V,rho(6,A_,V*nm3),c/a)
# NaCl
a=2*(0.102+0.181); print("NaCl a",a,4*(22.99+35.45)/((a*1e-7)**3*NA))
for nm,(rc,ra) in {'NaCl':(0.102,0.181),'MgO':(0.072,0.140),'CsCl':(0.170,0.181),'ZnS':(0.074,0.184)}.items(): print(nm,rc/ra)
# CsCl density: a = 2(rc+ra)/sqrt3
a=2*(0.170+0.181)/math.sqrt(3); print("CsCl a",a,(132.91+35.45)/((a*1e-7)**3*NA))
# interstitial
print("FCC oct",math.sqrt(2)-1,"tet",math.sqrt(3/2)-1)
print("BCC oct",2/math.sqrt(3)-1,"tet",math.sqrt(5)/math.sqrt(3)-1)
print("FCC Fe R=0.129 oct",0.414*0.129,"tet",0.225*0.129,"BCC R=0.124 tet",0.291*0.124,"oct",0.155*0.124)
# iron volume
Vb=(4/math.sqrt(3))**3/2; Vf=(4/math.sqrt(2))**3/4
print("Vbcc/atom,Vfcc/atom (R=1)",Vb,Vf,(Vb-Vf)/Vb*100,(Vf-Vb)/Vf*100)
Vb2=Vb*0.97**3; print("corrected",Vb2,(Vb2-Vf)/Vf*100)
# miller
def miller(ints):
    inv=[F(0) if i is None else 1/F(i) for i in ints]
    from math import lcm,gcd
    L=1
    for x in inv: L=lcm(L,x.denominator)
    v=[int(x*L) for x in inv]
    g=0
    for x in v: g=gcd(g,abs(x))
    return [x//g for x in v] if g else v
print(miller([F(1,2),1,None]),miller([F(1,3),F(2,3),1]),miller([1,None,None]),miller([1,1,1]),miller([F(-1),1,F(1,2)]))
# d spacings
for nm,a_ in [('Al',0.4050),('Fe',0.2866),('Cu',0.3615)]:
    print(nm,[ (h,round(a_/math.sqrt(h[0]**2+h[1]**2+h[2]**2),4)) for h in [(1,0,0),(1,1,0),(1,1,1),(2,0,0),(2,2,0),(3,1,1),(2,1,1)]])
# LD PD Cu
R=0.128;a=4*R/math.sqrt(2)
print("Cu a",a,"LD110",2/(a*math.sqrt(2)),1/(2*R),"PD111",4/(math.sqrt(3)*a*a),"PD100",2/a**2,"PD110",math.sqrt(2)/a**2)
# BCC Fe
R=0.124;a=4*R/math.sqrt(3);print("Fe a",a,"PD110",math.sqrt(2)/a**2,"PD100",1/a**2,"PD111 (nonclosed)", "LD111",2/(a*math.sqrt(3)), 1/(2*R))
# Bragg
lam=0.15406
for nm,a_,hk in [('Fe bcc',0.2866,[(1,1,0),(2,0,0),(2,1,1),(2,2,0)]),('Al fcc',0.4050,[(1,1,1),(2,0,0),(2,2,0),(3,1,1)]),('Cu fcc',0.3615,[(1,1,1),(2,0,0),(2,2,0)])]:
    for h in hk:
        d=a_/math.sqrt(sum(i*i for i in h)); s=lam/(2*d); th=math.degrees(math.asin(s)); print(nm,h,round(d,4),round(s,4),round(th,2),round(2*th,2),round(s*s,4))
# identification
tt=[38.47,44.72]
s=[math.sin(math.radians(t/2))**2 for t in tt]; print("ratio",s,s[0]/s[1])
th=[t/2 for t in tt]
d1=lam/(2*math.sin(math.radians(th[0])));print("d111",d1,"a",d1*math.sqrt(3), "d200",lam/(2*math.sin(math.radians(th[1]))), lam/(2*math.sin(math.radians(th[1])))*2)
# unknown cubic: 2theta 40.3,58.3,73.3 W bcc lam .15406
tt=[40.26,58.27,73.19]
print([math.sin(math.radians(t/2))**2 for t in tt], [math.sin(math.radians(t/2))**2/math.sin(math.radians(tt[0]/2))**2 for t in tt])
s0=math.sin(math.radians(tt[0]/2));d=lam/(2*s0);print("d110",d,"a",d*math.sqrt(2))
# ratio 2 theta 20.4, ... e-lambda  Mo Ka
print("lambda eV", 1239.84/ (1.0))
