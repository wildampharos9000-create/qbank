"""Job 7 calculations, one printed line per checked card (cards 0 to ...)."""
from math import *
def p(n, s): print(f'#{n}: {s}')
# 0 flywheel
w1, w2 = 200*2*pi/60, 180*2*pi/60
for dens in (7196.6,):
    D, b = .762, .2048
    # dKE = 0.5 m Rm^2 (w1^2-w2^2), m total = 1.1 * rim mass
    m = 2*2050/((D/2)**2*(w1**2-w2**2))
    t = m/1.1/(dens*pi*D*b); p(0, f'rim t = {t*100:.2f} cm')
# 1 bullet
p(1, f'drop = {0.5*9.81*(50/350)**2*100:.2f} cm')
# 2 gradient deposits at 25..30 (6), FV at 30 = 200000
i=.096; g=1.1
fv=sum(g**k*(1+i)**(5-k) for k in range(6)); p(2, f'initial deposit = {200000/fv:,.2f}')
# 3 diesel
P=1119; fuel=P*.23; Q=fuel*44099/3600  # kW input
ex=Q-P-0.30*Q-0.08*Q  # exhaust loss as remainder
rec=.35*ex
hfg=2234.9; # 136 kPa steam hf=?
# steam at 136 kPa: tsat ~108.3C, hg ~2689.5, hf ~454.6 ; feed 70C hf=293.0
hg,hf136,hfeed=2689.5,454.6,293.0
p(3, f'Q={Q:.0f} kW, exhaust={ex:.0f}, recovered={rec:.0f}; steam kg/h = {rec*3600/(hg-hfeed):.1f} (with 8% loss on exhaust only); alt {(.35*(Q-P-.3*Q-.08*Q))*3600/(hg-hfeed):.1f}')
# 4
p(4, f'{1-(1/4)**4:.6f} = {255/256:.6f}')
# 5 hoist: W=6000 down 8fps, counter 4000 up. KE of both, net PE drop over 10 ft
m=(6000+4000)/32.2; ke=.5*m*8**2*12  # in-lb
# distance 10 ft along load: net PE = (6000-4000)*10*12
pe=2000*10*12; E=ke+pe; theta=10/2  # r=2 ft, rad
p(5, f'KE={ke:.0f} PE={pe} E={E:.0f} in-lb; torque = {E/theta:,.0f} in-lb')
# 6
p(6, f'V = {500*10/760:.3f} m3')
# 8 rails
for a in (11.7e-6,11.6e-6,12e-6): p(8, f'alpha {a}: clearance = {a*10*16*1000:.3f} mm')
# 10 furnace
q=(1300-60)/(.35/1.557+.12/.346+.20/.692+.07/45); h=q/(60-27); p(10, f'q={q:.1f} W/m2, h={h:.2f}')
# 12 curvature of 3x^2+y^2=12 at (1,3)
# y'=-3x/y ; y''= -(3y - 3x y')/y^2 -> compute
x,y=1,3; yp=-3*x/y; ypp=-(3*y-3*x*yp)/y**2; k=abs(ypp)/(1+yp**2)**1.5; p(12, f'R = {1/k:.4f}; (3/2)sqrt2 = {1.5*sqrt(2):.4f}; (5/2)sqrt2={2.5*sqrt(2):.4f}')
# 14 discounted payback
P=50485.95; cum=0
for n in range(1,30):
    cum+=12000/1.17**n
    if cum>=P: p(14, f'discounted payback n = {n}, pv sum {cum:,.0f}'); break
else: p(14, f'never pays back: PV of perpetuity {12000/.17:,.0f}')
yrs=-log(1-P*.17/12000)/log(1.17) if P*.17<12000 else None; p(14, f'exact n = {yrs}')
# 20 capstan
p(20, f'eff = {6000*2/(60*2*pi*60)*100:.2f}%')
# 21 bearing life
p(21, f'L10h = {(31800/2968)**3*1e6/(60*1500):,.0f} h')
# 23 sphere/cone equal sections: sphere section r^2 = h(20-h); cone section radius r=10*(15-h)/15
def brentq(f,a,b):
    for _ in range(100):
        m=(a+b)/2
        if f(a)*f(m)<=0: b=m
        else: a=m
    return (a+b)/2
f=lambda h: h*(20-h)-(10*(15-h)/15)**2
p(23, f'h = {brentq(f,0.1,9):.3f} m')
# ---- cards 25 to 49
p(25, f'{25*30000/3412.14:.1f} kW')
t=sqrt(2*420/9.81); p(29, f'x = {350/3.6*t:.1f} m')
prof=lambda k:(20-k)*(20+2*k)-125
p(31, 'profit by empty seats: '+str({k:prof(k) for k in range(0,10)}))
d=15000/(((1.08**15)-1)/.08); fund=d*((1.08**10-1)/.08); p(33, f'BV10 = {20000-fund:,.2f}')
p(34, f'rho = {88/(88-55)*1000:.0f}')
p(38, f'time at 3.8: {8*304.8/3.8/60:.2f}, at 4: {8*304.8/4/60:.2f}, at 3.9: {8*304.8/3.9/60:.2f} min')
i=.12;n=3; ar=i*(1+i)**n/((1+i)**n-1); p(40, f'CR = {12000*ar+8000*i:,.1f}')
# 41 Faires spring: sm=Kc? compute with K=1.2525 on alternating, Kc=1.156 on mean
import math
d=.2437; C=6; D=C*d; Fm=175; Fa=25
tau0=lambda F: 8*F*D/(math.pi*d**3)
sas=1.2525*tau0(Fa)/1000; sms=1.156*tau0(Fm)/1000
invN=(sms-sas)/104.8+2*sas/60.56
p(41, f'sas={sas:.2f} sms={sms:.2f} ksi, N = {1/invN:.3f}')
# 47 beef
m=13000; Q1=m*2.8*(25+3); Q2=m*220; Q3=m*1.3*(-3+14); Q=(Q1+Q2+Q3)*1.18/(16*3600); p(47, f'TR = {Q/3.5167:.2f}')
mr=13*3.5167/(1439.94-312.87); p(49, f'P = {mr*(1657-1439.94):.2f} kW')
# ---- cards 50 to 74
p(41, 'recheck: with sms = (K/Kc) factor as the stem states, N = 1.528 (see card 41 line above for the other reading)')
p(50, f't = {38*log(5)/log(2):.2f} h')
p(54, f'PW = {1000/1.08**3+1000/1.08**5:.1f}')
p(55, f'N = {180/degrees(asin(.75/6)):.2f}')
p(57, f'slates = {8*6*12}')
p(61, f'F = {2*pi*20*10*(12-10):.1f} lb')
p(62, f'i = {10*(1-exp(-20*.02/1)):.3f} A')
p(63, f'Qr = {700/.6-700:.2f}')
p(70, f'v = {sqrt(2*9.65*2):.2f}')
p(74, f't = {200*2*pi/60/2:.2f}')
# ---- cards 75 to 99
p(78, f'a-b=3; 9b^2+27b+27=1647 -> b = {(-3+sqrt(9+720))/2:.0f}, a = {(-3+sqrt(9+720))/2+3:.0f}')
p(79, f'f = {sqrt(9.81/.05)/(2*pi):.3f} Hz')
rho=100/(.287*305.15); v=55/3.6; P=.5*rho*pi*15**2*v**3*.35/1000; p(80, f'P = {P:.1f} kW')
p(82, f'R = {45/(2*sin(pi/9)):.2f} cm')
p(83, f'mu = {0.0652*(68500/36)/((1600/60)*1e6)*1e6:.2f} microreyn')
p(84, f'Q = {1350*(4.19*25+334+2.09*10):,.0f} kJ (key 621,150: {621150/1350:.2f} kJ/kg)')
d=19/32; D=3+5/32; p(85, f'n = {10.5e6*d**4/(8*500*D**3):.2f}')
p(90, f'latus rectum = {2*1/2}')
p(94, f'n at 10%: {log(40/28)/log(1.1):.2f}; at 1.1*1.06: {log(40/28)/log(1.1*1.06):.2f}; real rate: {log(40/28)/log(1.1/1.06):.2f}')
p(95, f'P(rings) = {.9/.98:.3f}')
p(97, f'P = {4*8.3*50*200**2/6/4000/1000:.3f} kN')
p(98, f'Pb = {1000*(3000-400)/3600*.2:.2f} kW; full power {1000*2600/3600:.1f} kW')
# ---- cards 100 to 124
T=1253.15; p(101, f'E = {5.670374e-8*T**4*2e-4*3600/1000:.1f} kJ')
p(103, f'no steam table library here; ideal-gas ds = R ln2 = {0.4615*log(2):.3f}; key 0.31 is the real-gas size, others far off')
k=1.4; r=8; rc=2.6; eta=1-(1/r**(k-1))*(rc**k-1)/(k*(rc-1)); p(104, f'eta={eta:.4f}, QR={1525*(1-eta):.1f}')
p(109, f'P = {59e6*pi*.0508**3/16*480*2*pi/60/1000:.1f} kW')
p(113, f'Q = {45*(3.32*(6+2.8)+247+1.77*(-2.8+18))+2.5*1.4*24:,.1f} kJ')
Wb=3*42.4357; COP=2500/Wb; TH=529.67; p(115, f'TL = {TH-TH/COP-459.67:.2f} F')
p(118, '10-yr MACRS (10,18,14.4,11.52,9.22 %): BV5 = '+f'{50000*(1-(.10+.18+.144+.1152+.0922)):,.0f}')
p(119, f'F={10500/1:.0f} lb, sc={10500/(3*.25):.0f} psi, N = {60000/(10500/(3*.25)):.2f}')
p(121, f'PW = {120*(1-1.12**-12)/.12+1200/1.12**10:.2f}')
p(124, f'adult = {(280-40)/8}')
# ---- cards 125 to 149
p(125, f'D = {sqrt(4*600/pi):.2f} m')
p(126, f'W = {14*12*18/1728*640:.0f} lb')
p(128, f'd = {abs(4*7+3*1+9)/5:.1f} km')
p(132, f'T = {2*pi*sqrt(50/(2000*1000/3000)):.2f} s')
# 133 Lame: radial interference 0.0008 in; bushing a=.375,b=.625 ; cylinder b=.625,c=1.25
a,b,c=.375,.625,1.25; Ei,Ni,Eo,No=16e6,.36,30e6,.27
fo=(b/Eo)*((c*c+b*b)/(c*c-b*b)+No); fi=(b/Ei)*((b*b+a*a)/(b*b-a*a)-Ni)
p(133, f'p = {0.0008/(fo+fi)/1000:.2f} ksi')
p(136, f'eta = {150/(150*.26*45000/3600)*100:.2f}% (key 30.86)')
R=8.314/17.03; p(137, f'W = {22*R*62:.0f} kJ')
p(138, f'Pb = {4*20*18*210:,} N')
F=200e3**2*3*(2/30e6)/(.35*(1/1.03+1/3.42)); p(139, f'F = {F/1000:.2f} kips')
th=245*pi/180; e=exp(.4*th); fr=.4*50*(4*9*th); F1=fr*e/(e-1); p(141, f'F1-F2={fr:.0f}, F1 = {F1:.0f} lb')
# ---- cards 150 to 174
p(150, f'sum 7/12, product 1/12 -> 12x^2 - 7x + 1')
N=353/.35; p(152, f'W = {(N*9.375-353*4.6875)/32.5:.1f} lb')
p(153, f'eta = {(1-11**(-.4/1.4))*100:.2f}%')
sg=141.5/(131.5+25); hhv=41130+139.6*25; q=50*hhv*.7; hs=721+.98*2048; ms=q/(hs-180.0)
p(155, f'SG={sg:.4f} HHV={hhv:.0f}; steam {ms:.0f} kg/h; boiler hp = {q/3600/9.8095:.1f}')
p(160, f'eta_h = {500/(650-65)*100:.2f}%')
p(162, f'W = {62.4*pi*(100*50-2500)/2000:.0f} ft-tons')
p(163, f'V = {500*(1/10)*(305.37/273.15):.1f} L')
bp=153.5*2*pi*2000/60/1000; bp1=123*2*pi*2000/60/1000; p(164, f'ip = {6*(bp-bp1):.1f} kW')
for TH,TL in ((299,288),(296,291),(299-1.5,288+1.5)):
    eta=1-TL/TH; Qin=10000/eta; Qout=Qin-10000; m=Qout/(4.187*3); p(169, f'TH={TH} TL={TL}: eta={eta:.4f}, m={m:.0f} kg/s, pump = {m*7/1000:.1f} kW')
p(170, f'increase = {(0.1386-.98*.09957)/(.98*.09957)*100:.2f}%')
p(171, f'p = {1.03*62.4*160/144:.1f} psi')
p(172, f'v = {(2400-2200)/950:.4f}')
# ---- cards 175 to 199
p(176, f'{(13+12-3)/52*100:.2f}%')
p(181, f'p = {100*12**(1/10):.2f} kPa')
def Fd(Ft, V, bC=1.5*1660): return Ft+0.05*V*(bC+Ft)/(0.05*V+sqrt(bC+Ft))
V1=pi*3.125*1140/12; Ft1=33000*75/V1; target=Fd(Ft1,V1)
V2=pi*3.125*1750/12; lo,hi=1,Ft1
for _ in range(200):
    m=(lo+hi)/2
    if Fd(m,V2)>target: hi=m
    else: lo=m
p(184, f'V1={V1:.0f} fpm Ft1={Ft1:.0f} Fd={target:.0f}; at 1750 rpm Ft={lo:.0f}, hp = {lo*V2/33000:.1f}')
p(187, f'eta_gen = {750/(.34*9e6/3600)*100:.2f}%')
p(191, f'due = {10000*(1+.3*180/360):,.0f}')
p(194, f'V = {pi*4**2*3/3/pi:.0f} pi')
p(195, f'L = {60*1800*18250/1e6:.0f} mr')
P1V1=6516*.113; P2V2=17237*.057; k=log(17237/6516)/log(.113/.057)
p(196, f'k from data = {k:.4f}; W = {(P1V1-P2V2)/(k-1):.1f} kJ; with k=1.4: {(P1V1-P2V2)/.4:.1f} kJ')
p(199, f'v = {5/sqrt(2*4/32.2):.2f} fps')
