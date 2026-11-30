import math
# Lever rule numbers used in the pack
def lever(c0,ca,cb): return (cb-c0)/(cb-ca)   # fraction of phase at ca side
print("CuNi 35 at 1250: WL,Wa", lever(35,31.5,42.5)*0+ (42.5-35)/(42.5-31.5), (35-31.5)/(42.5-31.5))
# Pb-Sn 40 Sn at 150C: alpha 11, beta 99
wa=(99-40)/(99-11); print("PbSn 150C Wa,Wb",wa,1-wa)
rho_pb,rho_sn=11.23,7.24
rho_a=100/(11/rho_sn+89/rho_pb); rho_b=100/(99/rho_sn+1/rho_pb)
Va=(wa/rho_a)/(wa/rho_a+(1-wa)/rho_b)
print("rho_a,rho_b",rho_a,rho_b,"Va",Va)
# eutectic 40 Sn just below 183
pro=(61.9-40)/(61.9-18.3); print("PbSn 40 Sn proeutectic alpha",pro,"eutectic",1-pro)
tot=(97.8-40)/(97.8-18.3); print("total alpha",tot,"beta",1-tot)
# eutectic microconstituent composition: alpha in eutectic
print("alpha within eutectic",(97.8-61.9)/(97.8-18.3))
# Fe-Fe3C
ca,cp,cm=0.022,0.76,6.70
def fe(c):
    return (cm-c)/(cm-ca),(c-ca)/(cm-ca)
print("pearlite alpha,Fe3C",fe(cp))
c=0.40
print("0.40 proeut a",(cp-c)/(cp-ca),"pearlite",(c-ca)/(cp-ca),"total a,Fe3C",fe(c))
c=1.0
print("1.0 proeut Fe3C",(c-cp)/(cm-cp),"pearlite",(cm-c)/(cm-cp),"total",fe(c))
c=0.2; print("0.20 proeut a",(cp-c)/(cp-ca),"pearlite",(c-ca)/(cp-ca))
c=0.60; print("0.60 proeut a",(cp-c)/(cp-ca),"pearlite",(c-ca)/(cp-ca))
c=1.2; print("1.2 proeut cem",(c-cp)/(cm-cp),"pearlite",(cm-c)/(cm-cp))
# micrograph: 25 % proeutectoid ferrite area
print("C from 25% proeut a", 0.76-0.25*(0.76-0.022))
# find C for 50% pearlite
print("C for 50% pearlite", ca+0.5*(cp-ca))
# cast iron 3.0 C
c=3.0; print("3.0 C primary gamma",(4.30-c)/(4.30-2.14),"eutectic",(c-2.14)/(4.30-2.14))
# ledeburite composition: gamma 2.14 and Fe3C 6.70 at 4.30
print("ledeburite gamma",(6.70-4.30)/(6.70-2.14),"Fe3C",(4.30-2.14)/(6.70-2.14))
# cementite wt%C
print("Fe3C wtC",12.011/(3*55.845+12.011)*100)
print("CuAl2 wt Cu",63.546/(63.546+2*26.982)*100)
# Al-4Cu: equilibrium theta at 25C (alpha~0 Cu)
print("theta eq frac 4Cu",4/54.1)
# Al-4Cu at 548: alpha 5.65, theta 54.1
# nucleation Cu
g=0.200; Tm=1356; dH=1.77e9; dT=236
r=2*g*Tm/(dH*dT); print("r*",r, "nm",r*1e9)
dG=16*math.pi*g**3*Tm**2/(3*dH**2*dT**2); print("dG*",dG,"J")
V=4/3*math.pi*r**3; a=0.3615e-9; print("atoms",V/(a**3/4))
k=1.380649e-23; print("dG*/kT at 1120K",dG/(k*(Tm-dT)))
# Avrami
n=2.0; t5=100.0
kk=-math.log(0.5)/t5**n; print("k",kk)
for t in (50,150,200): print(t,1-math.exp(-kk*t**n))
t90=(-math.log(0.1)/kk)**(1/n); print("t90",t90)
n=3; # y=0.2 at 50 s
kk=-math.log(0.8)/50**n; print("n=3,k",kk,"t half",(math.log(2)/kk)**(1/3),"t 99",(math.log(100)/kk)**(1/3))
# rate arrhenius: half time 1/rate; 500C 1000 s; 600C 100 s -> Q
R=8.314; T1,T2=773.15,873.15
Q=R*math.log(1000/100)/(1/T1-1/T2); print("Q kJ",Q/1e3)
# time at 550C
T3=823.15
t3=1000*math.exp(Q/R*(1/T3-1/T1)); print("t half 550C",t3)
# Ms Andrews
def Ms(C,Mn=0,Ni=0,Cr=0,Mo=0): return 539-423*C-30.4*Mn-17.7*Ni-12.1*Cr-7.5*Mo
print("Ms 0.8C",Ms(0.8),"4340",Ms(0.40,0.7,1.8,0.8,0.25),"1040",Ms(0.4,0.75))
# BCC->FCC vol/atom same R
b=(4/math.sqrt(3))**3/2; f=(2*math.sqrt(2))**3/4; print(b,f,f/b)
# induction depth
import math
mu0=4e-7*math.pi
def delta(rho,f,mur=1): return math.sqrt(rho/(math.pi*f*mur*mu0))
print("delta steel hot nonmag 1e-6 ohm m 10kHz",delta(1e-6*1.0,1e4)*1e3,"mm, 1 kHz",delta(1e-6,1e3)*1e3)
# f needed ratio
print("freq ratio for half depth",(1/0.5)**2)
