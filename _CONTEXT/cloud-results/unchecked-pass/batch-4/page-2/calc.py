import math
from iapws import IAPWS97
print("== CM 42 ==")
Q=2000/7200; k=Q*0.5/(1.0*10); print("k=%.4f kW/m-K -> A (0.014)"%k)

print("== 4HT-ICE-COMB 6 ==")
Vd=3.0e-3/5; B=(4*Vd/(math.pi*1.08))**(1/3); S=1.08*B; U=2*S*3000/60
for P in (101.325,105.7):
    rho=P/(0.287*(1145+273.15)); Re=rho*U*B/5.21e-5
    for c2 in (0.8,):
        Nu=0.035*Re**c2; h=Nu*0.090/B; q=h*(2100-190)/1000
        print("P=%.1f kPa B=%.4f U=%.2f rho=%.4f Re=%.0f h=%.2f q=%.2f kW/m2"%(P,B,U,rho,Re,h,q))
print("Needed rho for 54.32:")
for rho in [0.249+i*0.0005 for i in range(0,40)]:
    Re=rho*U*B/5.21e-5; q=0.035*Re**0.8*0.09/B*(1910)/1000
    if abs(q-54.32)<0.05: print(" rho=%.4f -> P=%.1f kPa at 1418 K, q=%.2f"%(rho,rho*0.287*1418.15,q))

print("== MD Problems 2 13 ==")
print("depth only:",5/(0.001*100),"min; depth+cone:",(5+0.75)/(0.001*100),"min")

print("== tool cycle ==")
print("12/10=",12/10,"12/11=",12/11, "12/(4*60)=",12/240)

print("== milling 915/1277 ==")
f=0.03*9*120; mrr=60*4*f; print("feed=%.1f mm/min MRR=%.0f mm3/min = %.1f mm3/s"%(f,mrr,mrr/60))
for u in (2,3,4,14.7): print(" unit energy %.1f J/mm3 -> %.3f kW"%(u,u*mrr/60/1000))
print(" energy implied by 1.9 kW: %.2f J/mm3"%(1900/(mrr/60)))
print(" with tooth load 0.3: implied %.2f J/mm3"%(1900/(mrr*10/60)))
# unit power hp/(in3/min) = 1.0 for mild steel? 
mrr_in3=mrr/16387.064; print(" MRR in3/min=%.3f; at 1 hp/(in3/min)= %.3f kW; 2 hp-> %.3f kW"%(mrr_in3,mrr_in3*0.7457,mrr_in3*2*0.7457))

print("== Faires 78 ==")
A1=0.5;L1=96;E1=10600;L2=144;E2=30000
R1=A1*47/2; R2=40-2*R1
d1=R1*L1/(A1*E1); d2=d1/2
A2=R2*L2/(E2*d2); print("R1=%.3f R2=%.3f d1=%.4f d2=%.4f A2=%.4f in2 steel stress=%.2f ksi (limit 29.5)"%(R1,R2,d1,d2,A2,R2/A2))
# steel at limit
R1s=2*(29.5)*L2/E2/(L1/(A1*E1)); print(" steel-at-limit would need R1=%.2f > %.2f (Al limit)"%(R1s,R1))
print(" book style R2/29.5=%.3f"%(R2/29.5))
print(" 0.37 / 1.49 are half / double of 0.744: %.3f %.3f"%(A2/2,A2*2))

print("== Hard Terms 3 61 ==")
for nu in (0.125,0.25,0.3,0.5,1.0): print(" nu=%.3f t=%.0f mm"%(nu,1/(nu*0.01)))

print("== AERC 67 ==")
T1=308.15;T2=773.15
for n in (1.3,1.35,1.4,1.5,1.6):
    print(" n=%.2f V ratio=%.2f P ratio=%.2f"%(n,(T2/T1)**(1/(n-1)),(T2/T1)**(n/(n-1))))

print("== AERC 71 ==")
cp=1.0062;cv=0.7175
print(" m cv dT=%.1f  m cp dT=%.1f"%(20*cv*270,20*cp*270))
for o in (2346.89,1856.7,4634.96): print("  option",o,"cp equiv",o/20/270)

print("== ALCO 28 ==")
print(" m ufg=",20*2262.6)
w=IAPWS97(T=313.15,x=0); print(" v at 40C sat liq=%.6f, vg=%.4f; critical v=0.003155 -> cannot fully vaporize at const volume"%(w.v,IAPWS97(T=313.15,x=1).v))

print("== steam rigid cooling ==")
v1=0.11144; u1=2679.6
from scipy.optimize import brentq
def state(p,x):
    return IAPWS97(P=p,x=x)
for xq,lab,key in ((0.5,"ALCO 29",-926.26),(0.4,"ALCO 174",-1095.64)):
    f=lambda p: (1-xq)*IAPWS97(P=p,x=0).v+xq*IAPWS97(P=p,x=1).v - v1
    p=brentq(f,0.05,1.9)
    s=IAPWS97(P=p,x=xq); 
    uf=IAPWS97(P=p,x=0).u; ug=IAPWS97(P=p,x=1).u
    u2=(1-xq)*uf+xq*ug
    print(" %s final p=%.3f MPa T=%.1f C u2=%.1f -> Q=u2-u1=%.1f kJ/kg (key %.2f); with given u1 stated"%(lab,p,s.T-273.15,u2,u2-u1,key))
    # check initial from tables
    i=IAPWS97(P=2,T=523.15); print("   initial table v=%.5f u=%.1f"%(i.v,i.u))
    print("   key reproduces with given 2MPa sat data:", 906.44+xq*1693.8-2679.6)
    # Q using iapws u1
    print("   Q with iapws u1: %.1f"%(u2-i.u))

print("== ATM 53 ==")
w=IAPWS97(P=1200*0.00689476,T=(275-32)/1.8+273.15)
h=w.h/2.326; print(" h(1200 psia,275F) = %.2f Btu/lb"%h)
ws=IAPWS97(T=(275-32)/1.8+273.15,x=0); print(" hf(275F)=%.2f Btu/lb  psat=%.2f psia"%(ws.h/2.326,ws.P/0.00689476))
print(" hf + v(p-psat): %.2f"%(ws.h/2.326+ws.v*(1200-ws.P/0.00689476)*0.00689476*1000/2.326))
print(" ASME-1967-style hf(275F) ~ 243.5-244; options: 248.9, 246.45")

print("== MESL nozzle ==")
cp=1.005
T2=480-(190**2-121**2)/(2*cp*1000); print(" T2=%.2f K"%T2)
for cp in (1.0,1.004,1.005,1.0035,1.0062): print("  cp",cp,"T2=%.2f"%(480-(190**2-121**2)/(2*cp*1000)))
ds=cp*math.log(T2/480)-0.287*math.log(1000/300); print(" ds=%.4f kJ/kg-K (<0: impossible, adiabatic)"%ds)
print(" V1 needed for 464K: %.1f m/s"%math.sqrt(190**2-16*2*1005))
print(" V2 needed for 464 with V1=121: %.1f"%math.sqrt(121**2+16*2*1005))

print("== Feb 2022 PIPE 28 ==")
x2=0.9933; h=721+2048*x2; x1=(h-859)/2023; print(" h=%.1f x1=%.4f"%(h,x1))

print("== IBONG 445 ==")
n=1.23; R=0.287
for cv in (0.7186,0.718):
    kk=1+R/cv
    for pr in (0.5,):
        T1=305.15;T2=T1*pr**((n-1)/n); Q=cv*(n-kk)/(n-1)*(T2-T1)*-1*-1
        W=R*(T1-T2)/(n-1); dU=cv*(T2-T1); print(" cv=%.4f k=%.4f pr=%.2f T2=%.2f dU=%.2f W=%.2f Q=%.2f"%(cv,kk,pr,T2,dU,W,dU+W))
cv=0.7186;kk=1+R/cv;Q=17.02
dT=Q/(cv*(n-kk)/(n-1))*-1; 
print(" back-solve Q=17.02: dT=%.2f T2=%.1f P2/P1=%.3f"%(dT,305.15+dT,((305.15+dT)/305.15)**(n/(n-1))))
Q=7.05; dT=Q/(cv*(n-kk)/(n-1))*-1; print(" back-solve Q=7.05: dT=%.2f P2/P1=%.3f"%(dT,((305.15+dT)/305.15)**(n/(n-1))))

print("== ALCO Book 41 ==")
Rr=53.34
for lab,off in (("psia",0),("psig",14.7)):
    P1=350+off;P2=200+off;T2=529.67;V=80
    m=P2*144*V/(Rr*T2); T1=T2*P1/P2
    for cv in (0.171,0.1714,0.1715):
        print(" %s cv=%.4f m=%.2f lb T1=%.1f R dU=%.1f Btu"%(lab,cv,m,T1,m*cv*(T2-T1)))
