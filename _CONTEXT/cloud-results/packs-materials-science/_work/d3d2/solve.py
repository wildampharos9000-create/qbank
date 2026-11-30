import math
from scipy.special import erf, erfinv
R=8.314; k=8.617e-5; NA=6.022e23
print("== WE1 vacancies Cu 1000C")
rho=8.4; A=63.5; Qv=0.90; T=1273
N=NA*rho/A
Nv=N*math.exp(-Qv/(k*T))
print("N per cm3",N,"N per m3",N*1e6,"frac",math.exp(-Qv/(k*T)),"Nv cm3",Nv, "Nv m3",Nv*1e6)
for T in (300,500,800,1000,1273,1356):
    print(T, math.exp(-Qv/(k*T)))
# ratio 1000C vs 500C
print("ratio",math.exp(-Qv/k*(1/1273-1/773)))
print("== WE2 wt to at")
def at(w1,A1,w2,A2): return 100*(w1/A1)/(w1/A1+w2/A2)
print("Fe-0.8C at% C",at(0.8,12.011,99.2,55.845))
print("Al 3Cu at% Cu",at(3,63.546,97,26.982))
# at to wt: Cu-Zn brass 70Cu30Zn wt -> at
print("70/30 brass at% Zn",at(30,65.38,70,63.546))
# at -> wt: Fe 5 at% Cr? 
a1=10; wt=100*a1*51.996/(a1*51.996+(100-a1)*55.845); print("10 at% Cr in Fe wt%",wt)
print("== interstitial holes")
RFe_bcc=0.1241; a_g=0.3646 ; R_g=a_g*math.sqrt(2)/4
print("R gamma",R_g)
print("FCC oct",0.414*R_g,"FCC tet",0.225*R_g)
print("BCC oct",0.155*RFe_bcc,"BCC tet",0.291*RFe_bcc)
print("C radius 0.071 ratio fcc oct",0.071/R_g)
print("== Burgers, Cu")
a=0.3615; print("b fcc",a/math.sqrt(2)); 
aFe=0.2866; print("b bcc Fe",aFe*math.sqrt(3)/2)
G=48e9; b=a/math.sqrt(2)*1e-9
print("line energy 0.5Gb2 J/m",0.5*G*b*b," in eV per b length", 0.5*G*b*b*b/1.602e-19)
print("line energy Gb2",G*b*b)
# dislocation density: total line length in 1 cm3 at 1e10 /cm2 etc
print("rho 1e14 /m2 spacing",1/math.sqrt(1e14))
print("== ASTM")
n=6.49
print("n for 45 grains/in2 @100x", 1+math.log2(45))
for n in range(1,9):
    N=2**(n-1)
    per_mm2=N*15.5 # at 1x
    print(n,N,"per in2@100x", "per mm2 at 1x",N*10000/645.16, "d mm approx",1/math.sqrt(N*10000/645.16))
# 85x: 
Nm=50; M=85; N100=Nm*(M/100)**2; print("50 grains/in2 at 85x -> at 100x",N100,"n",1+math.log2(N100))
# mean intercept
print("== steady diffusion")
D=1.7e-8*1.0
# Fe plate carbon: BCC steel sheet 5 mm thick, 
D0=6.2e-7;Q=80e3
T=773; D=D0*math.exp(-Q/(R*T)); print("D C in a-Fe 500C",D)
C1=1.2; C2=0.8; dx=0.005
J=-D*(C2-C1)/dx; print("J kg/m2s",J) 
# H through Pd
Dp=1.7e-8; J=Dp*(2.0-0.4)/0.006 ; print("H Pd J",J,"per hour per m2 kg",J*3600)
# mass through area 0.2 m2
print("== carburizing")
D0=2.3e-5;Q=148e3;T=950+273.15
D=D0*math.exp(-Q/(R*T)); print("D 950",D)
Cs,C0,Cx=1.20,0.25,0.80
ratio=(Cs-Cx)/(Cs-C0); z=erfinv(ratio); print("ratio",ratio,"z",z,"z^2",z*z)
x=0.5e-3
t=x*x/(4*D*z*z); print("t s",t,"h",t/3600)
for TC in (900,925,950,975,1000):
    TT=TC+273.15; DD=D0*math.exp(-Q/(R*TT)); tt=x*x/(4*DD*z*z); print(TC,DD,tt/3600)
# depth at 0.45 wt% after 8 h at 925
TT=925+273.15; DD=D0*math.exp(-Q/(R*TT)); t=8*3600
ratio=(Cs-0.45)/(Cs-C0); z2=erfinv(ratio); print("depth 0.45 @925 8h mm",2*z2*math.sqrt(DD*t)*1e3, DD, z2)
# surface 1.0? 
print("== Arrhenius two temps")
# Q from two D values: D(1073)=... use C in gamma Fe D at 900 and 1000
D1=D0*math.exp(-Q/(R*1173.15)); D2=D0*math.exp(-Q/(R*1273.15)); print(D1,D2)
Qe=R*math.log(D2/D1)/(1/1173.15-1/1273.15); print("Q recovered",Qe)
D0r=D1/math.exp(-Qe/(R*1173.15)); print("D0 recovered",D0r)
# Board-ish: given D at 1000K and 1200K
Da=2.0e-17; Db=6.0e-15 ; Ta=1000; Tb=1200
Qb=R*math.log(Db/Da)/(1/Ta-1/Tb); print("Q",Qb/1000,"kJ/mol; eV",Qb/96485)
D0b=Da/math.exp(-Qb/(R*Ta)); print("D0",D0b)
print("D at 1100",D0b*math.exp(-Qb/(R*1100)))
print("== time equivalence")
# same Dt: 10 h at 900C -> time at 950
D900=D0*math.exp(-Q/(R*1173.15)); D950=D0*math.exp(-Q/(R*1223.15)); print("t950",10*D900/D950, D950/D900)
# case depth ratio sqrt
print("ratio of depth for 4x time",2)
print("== C in a-Fe vs g-Fe at 900C")
for nm,(d0,q) in {"C in aFe":(6.2e-7,80e3),"C in gFe":(2.3e-5,148e3),"Fe in aFe":(2.8e-4,251e3),"Fe in gFe":(5.0e-5,284e3),"Cu in Cu":(7.8e-5,211e3),"Zn in Cu":(2.4e-5,189e3),"Al in Al":(2.3e-4,144e3),"Cu in Al":(6.5e-5,136e3)}.items():
    print(nm, d0*math.exp(-q/(R*1173.15)), d0*math.exp(-q/(R*573.15)))
print("ratio C aFe vs Fe aFe at 900C", 6.2e-7*math.exp(-80e3/(R*1173.15))/(2.8e-4*math.exp(-251e3/(R*1173.15))))
print("== Hume-Rothery Cu")
rCu=0.128
for nm,r in dict(Ag=0.144,Al=0.143,Co=0.125,Cr=0.125,Fe=0.124,Ni=0.125,Pd=0.138,Pt=0.139,Zn=0.133).items():
    print(nm, round(100*(r-rCu)/rCu,1))
print("== sqrt(Dt) diffusion distance 1 h at 500C Fe? ")
print(math.sqrt(D*3600))
