import math, itertools
from math import pi,sqrt,log,log10,exp,cos,sin,radians,degrees,acos
R=8.314
def p(*a): print(*a)
p("== Ex1 eng->true, elastic recovery")
d0=12.8; A0=pi/4*d0**2; F=76e3; L0=50.0; L=53.0
s=F/A0; e=(L-L0)/L0; sT=s*(1+e); eT=log(1+e)
p("A0",A0,"s",s,"e",e,"sT",sT,"eT",eT, "check area", F/(A0*L0/L))
E=207e3; p("elastic recov strain at 590.6", s/E)
p("== Ex2 necking")
K=900; n=0.22
p("true UTS",K*n**n,"eng e at neck",exp(n)-1,"eng UTS",K*n**n/exp(n))
p("true stress at eT=0.15",K*0.15**n)
p("== Ex3 ductility")
d0=12.8; df=8.2; L0=50.8; Lf=65.0
p("EL",(Lf-L0)/L0*100,"RA",(d0**2-df**2)/d0**2*100,"eTf",log(d0**2/df**2))
p("== Ex4 Brinell")
D=10;P=3000
for d in (4.20,):
    HB=2*P/(pi*D*(D-sqrt(D*D-d*d))); p("HB",HB,"UTS MPa",3.45*HB,"psi",500*HB,"d/D",d/D)
# inverse: HB 250 on D=10,P=3000 -> d
HB=250; 
# solve d: D-sqrt(D^2-d^2)=2P/(pi D HB)
x=2*P/(pi*D*HB); dd=sqrt(D*D-(D-x)**2); p("d for HB250",dd)
p("== Ex5 Vickers etc")
p("HV",1.854*30/0.40**2); p("HK",14.229*0.5/0.150**2)
p("HRC t=0.080",100-0.080/0.002,"HRB t=0.100",130-0.100/0.002)
p("Vickers diagonal for HV 300 at 10 kgf",sqrt(1.854*10/300))
p("== Ex6 Charpy")
m=25;g=9.81;Lr=0.80
E1=m*g*Lr*(cos(radians(100))-cos(radians(140))); p("Charpy E",E1)
# DBTT
T=[-80,-60,-40,-20,0,20,40]; E=[8,10,18,42,74,110,120]
mid=(8+120)/2; 
def interp(y):
    for i in range(len(E)-1):
        if E[i]<=y<=E[i+1]: f=(y-E[i])/(E[i+1]-E[i]); return T[i]+f*(T[i+1]-T[i]),f
p("mid",mid,interp(mid)); p("27J",interp(27))
p("== Ex7 fracture")
def ac(K,Y,s): return (K/(Y*s))**2/pi
p("4340 ac mm",ac(50,1,820)*1e3,"7075 ac mm",ac(24,1,247.5)*1e3)
p("7075 sc a=2mm Y=1.1",24/(1.1*sqrt(pi*0.002)))
p("4340 sc a=2mm Y=1.1",50/(1.1*sqrt(pi*0.002)))
p("Griffith glass",sqrt(2*70e9*0.3/(pi*1e-6))/1e6, "a=10um", sqrt(2*70e9*0.3/(pi*10e-6))/1e6)
p("Kt",2*sqrt(0.5/0.005), 1+2*sqrt(0.5/0.005))
# elliptical hole: ratio
p("== Ex8 fatigue")
smax,smin=210,-70
p("sm",(smax+smin)/2,"sa",(smax-smin)/2,"range",smax-smin,"R",smin/smax)
b=log(280/480)/log(1e6/1e4); p("b",b); 
N=1e4*(350/480)**(1/b); p("N at 350",N)
sig_f=480/(2e4)**b; p("sigma_f' (2N form)",sig_f, "check",sig_f*(2e6)**b)
Sut=800; Se=0.5*Sut; p("Se'",Se)
Se=300; sm=200; p("goodman sa",Se*(1-sm/Sut), "gerber",Se*(1-(sm/Sut)**2),"soderberg(Sy=600)",Se*(1-sm/600))
# n for given sa
sa=150; p("goodman n",1/(sa/Se+sm/Sut))
p("== Paris law")
A=1e-11;m_=3;ds=200;Y=1.0;a0=0.5e-3;KIc=50
af=ac(KIc,Y,ds+0)  # max stress=ds assumed range with R=0
p("af mm",af*1e3)
Nf=(af**(1-m_/2)-a0**(1-m_/2))/((1-m_/2)*A*(Y*ds*sqrt(pi))**m_); p("N",Nf)
p("== Ex9 creep")
Qc=R*log(25)/(1/800-1/900); p("Qc kJ/mol",Qc/1e3)
nexp=log(1e-7/2e-8)/log(100/70); p("n",nexp)
p("time to 1%",0.01/2.5e-5)
LMP=900*(20+log10(100)); p("LMP",LMP,"t at 800K",10**(LMP/800-20),"yrs",10**(LMP/800-20)/8760)
p("T for 10000 h",LMP/(20+4))
p("== Ex10 Schmid")
import numpy as np
cz=cos(radians(60))*cos(radians(35)); p("Zn m",cz,"sy",0.18/cz)
def fcc_systems():
    planes=[(1,1,1),(-1,1,1),(1,-1,1),(1,1,-1)]
    sysl=[]
    for pl in planes:
        for dv in itertools.product((-1,0,1),repeat=3):
            if dv==(0,0,0): continue
            if sum(x*y for x,y in zip(pl,dv))==0 and sorted(abs(x) for x in dv)==[0,1,1]:
                # avoid sign duplicates
                if tuple(-x for x in dv) in [s[1] for s in sysl if s[0]==pl]: continue
                sysl.append((pl,dv))
    return sysl
S=fcc_systems(); p("n systems",len(S))
def schmid(axis,pl,dv):
    a=np.array(axis,float);n_=np.array(pl,float);d_=np.array(dv,float)
    return abs(a@n_)/(np.linalg.norm(a)*np.linalg.norm(n_))*abs(a@d_)/(np.linalg.norm(a)*np.linalg.norm(d_))
for ax in [(1,0,0),(1,1,0),(1,1,1),(1,2,3)]:
    ms=sorted([(round(schmid(ax,*s_),4),s_) for s_ in S],reverse=True)
    p(ax,ms[0], "max",ms[0][0])
p("m [001] cu sy",0.48/0.4082)
phi=acos(1/sqrt(3)); lam=acos(1/sqrt(2)); p("phi lam",degrees(phi),degrees(lam))
p("== Taylor")
G=48e9;b=0.256e-9
for rho in (1e10,1e15): p(rho,0.5*G*b*sqrt(rho)/1e6)
p("== Ex11 Hall-Petch")
s0=70;ky=0.74
sig=lambda d_m: s0+ky/sqrt(d_m)
d1=50e-6;d2=10e-6
p("s1",sig(d1),"s2",sig(d2))
kk=(sig(d2)-sig(d1))/(d2**-.5-d1**-.5); p("ky back",kk, "s0 back",sig(d1)-kk*d1**-.5)
for G_ in (8,10,12):
    area=(25.4/100)**2/2**(G_-1); d=sqrt(area); p("ASTM",G_,"d mm",d,"sy",sig(d*1e-3))
# brass
p("brass 50um",25+0.18/sqrt(50e-6))
p("== Ex13 cold work")
p("CW",(1-(12.2/15.2)**2)*100,"CW sheet",(4.0-2.8)/4.0*100)
K=700;n=0.5
for cw in (0,10,20,30,40,50): 
    et=log(1/(1-cw/100)); p(cw,round(et,3),round(K*et**n,1) if cw else "-")
et=(400/K)**(1/n); cw=1-exp(-et); p("CW for 400",et,cw*100)
p("df for 25%CW from 11.3",11.3*sqrt(0.75))
p("df for 27.9", 11.3*sqrt(1-cw))
# thickness  reduction multi
p("== Ex14 recryst")
for nm,Tm in (("Cu",1357.8),("Al",933.5),("Pb",600.6),("Fe",1811),("W",3695),("Sn",505.1)):
    p(nm,[round(f*Tm-273.15) for f in (0.3,0.4,0.5)])
d0=0.010;d=0.050;t=40
K_=(d**2-d0**2)/t; p("K",K_,"t for 0.1",(0.1**2-d0**2)/K_)
p("ratio",exp(130000/R*(1/873-1/923)))
p("d after 120 min",sqrt(d0**2+K_*120))
p("== resilience")
p("Ur",350**2/(2*207e3),"Ur2",1200**2/(2*207e3))
