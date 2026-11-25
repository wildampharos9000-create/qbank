import math, itertools
from iapws import IAPWS97 as W
g=9.81
def p(i,s): print(f"[{i}] {s}")

# 0: max rectangle in parabola y^2=16x cut at x=h
for h in (4,1.75):
    P=4*h/3+16*math.sqrt(h/3); p(0,f"cut x={h}: perimeter {P:.2f}")
# solve h for P=14.57
lo,hi=0.1,10
for _ in range(60):
    m=(lo+hi)/2
    if 4*m/3+16*math.sqrt(m/3)<14.57: lo=m
    else: hi=m
p(0,f"h for 14.57 = {lo:.3f}")

# 1: shadow on wall, light at 8 m height, 8 m from wall, man 1.8, x = distance light-man
x=5; dh=49.6/x**2*0.6; p(1,f"tip height on wall at x=5: {8-49.6/x:.2f} (negative: shadow off the wall); rate if it did {dh:.3f}")

# 2: Orsat
CO2,O2,CO,N2=12.8,3.5,0.2,83.5
C=CO2+CO; fuel=C/12; H2O=fuel*13; th=fuel*18.5
O2sup=N2/3.76
p(2,f"fuel {fuel:.4f}, theor O2 {th:.3f}, O2 from N2 {O2sup:.3f}, EA carbon/N2 balance {100*(O2sup/th-1):.2f}%")
oc=CO2+CO/2+O2+H2O/2; p(2,f"O2 from products {oc:.3f} vs from N2 {O2sup:.3f}")
net=O2-0.5*CO; p(2,f"free-O2 method {100*net/(0.264*N2-net):.2f}%  (0.2640={0.21/0.79:.4f})")
for k in (3.76,79/21):
    for lbl,val in (("N2/k",N2/k),):
        p(2,f"k={k:.4f}: EA={100*(val/th-1):.2f}%")
for lbl,tho in (("th from O2 consumed",CO2+CO/2+H2O/2),):
    p(2,f"{lbl}={tho:.3f}; EA={100*(O2sup/tho-1):.2f}%, excess via O2 in flue {100*(net)/tho:.2f}%")
p(2,f"O2/theoretical (no CO adj) {100*3.5/th:.2f}% ; (O2+0.1)... {100*(3.5)/(th-0):.2f}")
# with carbon basis using dry products total incl CO
p(2,f"3.5/(100-3.5-.. )? {100*3.5/(20.04):.2f}")

# 3: Otto bmep
Vd=math.pi/4*0.3**2*0.32; P=2*math.pi*300/60*1200/1000
p(3,f"Vd {Vd:.5f} m3, BP {P:.2f} kW; bmep 2-stroke {P/(Vd*5):.1f} kPa; 4-stroke {P/(Vd*2.5):.1f} kPa; imep 800 -> mech eff 2-stroke {P/(800*Vd*5):.3f} 4-stroke {P/(800*Vd*2.5):.3f}")

# 5: fuel oil
mC,mH,mS,mN=85.3,14.1,0.5,0.1
nC,nH2,nS,nN=mC/12.011,mH/2.016,mS/32.06,mN/28.013
for MC,MH in ((12,2),(12.011,2.016)):
    nC=mC/MC; nH2=mH/MH
    O2th=nC+nH2/2+nS
    N2air=3.76*O2th*1.25
    tot=nC*0+nS*0+nC+nH2+nS+nN+N2air+0.25*O2th + 0  # CO2+H2O+SO2+N2fuel+N2air+excess O2
    # products: CO2 nC, H2O nH2, SO2 nS, N2 nN+N2air, O2 0.25*O2th
    pw=nH2/tot*170
    p(5,f"M_C={MC}: O2th {O2th:.3f}, products {tot:.2f} kmol, pH2O {pw:.2f} kPa (C=17.93)")
tot=nC+nH2+nS+nN+3.76*O2th*1.25+0.25*O2th
p(5,f"79/21 air: {nH2/(nC+nH2+nS+nN+(79/21)*O2th*1.25+0.25*O2th)*170:.2f}")

# 7-9 screws
def screw(pitch, eff=0.85, dm_mode=True, Wt=60000, D=2.75):
    dm=D-pitch/2
    lam=math.atan(pitch/(math.pi*dm)); f=0.14; fc=0.03; rc=2.0
    T=Wt*(dm/2)*(math.tan(lam)+f)/(1-f*math.tan(lam))+Wt*fc*rc   # lb-in, square thread
    n=24/pitch; hp=2*math.pi*n*T/12/33000
    return dm,T,n,hp,hp/eff
for pi_ in (0.5,0.4,1/3):
    dm,T,n,hp,hpm=screw(pi_)
    p(7,f"pitch {pi_:.3f}: dm {dm:.3f} T {T:.0f} lb-in/screw, {n:.1f} rpm, {hp:.2f} hp/screw, both screws {2*hp:.2f}; /0.85 -> {2*hp/0.85:.2f} hp ; one screw/0.85 {hpm:.2f}")

# 10-12
p(10,f"exactly one orange {0.3*0.6+0.7*0.4:.2f}; at least one {1-0.7*0.6:.2f}")
p(11,f"99/190={99/190:.4f}; 101/190={101/190:.4f}")
M,H,Wc=7,5,3; MH,MW,HW,MHW=3,2,2,1
Monly=M-MH-MW+MHW; Honly=H-MH-HW+MHW; Wonly=Wc-MW-HW+MHW
MHo=MH-MHW; MWo=MW-MHW; HWo=HW-MHW
p(12,f"M only {Monly}, H only {Honly}, W only {Wonly}, MH only {MHo}, MW only {MWo}, HW only {HWo}, all {MHW}, none {10-(Monly+Honly+Wonly+MHo+MWo+HWo+MHW)}; M or H not W = {Monly+Honly+MHo}")

# 13
hp=25*8.33*245/33000; p(13,f"water power {hp:.3f} hp; motor {hp/0.64:.3f} hp (D 2.42)")
# 14
V=math.sqrt(2*g*15); p(14,f"D = {V/(math.pi*25)*1000:.2f} mm for tip speed = sqrt(2gH); ratios of other options {[round(x/218.43,3) for x in (300.75,345.75,276.45)]}")
# 15
for lbl,Pv in (("steam table 115C",W(T=388.15,x=0).P*1000),("book 172",172.0)):
    for lbl2,rho in (("rho(115C)",1/W(T=388.15,x=0).v),("SG 0.948 x 1000",948.0)):
        head=(100+101.325-Pv)/(rho*g/1000)
        S=5.8+0.6-head
        p(15,f"Pv {Pv:.2f} ({lbl}), {lbl2}: pressure head {head:.3f} m, S = {S:.3f} m")
# 16
for w in (8.33,62.4*0.133681):
    hp=1000*w*200/60/33000; kw=hp*0.7457/(0.8*0.875); p(16,f"{w:.3f} lb/gal: {hp:.4f} hp water, input {kw:.4f} kW, cost {kw*1.5:.4f} cents/h")
m=1000*3.78541e-3/3600*1000; Pw=m*g*200*0.3048; p(16,f"SI: {Pw/ (0.8*0.875)/1000*1.5:.4f} cents/h")
# 17
for pm in (720,729):
    rho=pm*101.325/760/(0.287*368.15); 
    for rs in (1.2,1.204,101.325/(0.287*293.15)):
        p(17,f"{pm} mmHg, rho_std {rs:.3f}: rho2 {rho:.4f}, h = {350*rho/rs:.1f} mm WG")
# 19
s1=W(P=4,T=453.15); h1=s1.h; v1=s1.v; hs=W(P=4,T=453.15).h
wid=g*900/1000
p(19,f"h1 {h1:.2f} v {v1:.6f}; gH {wid:.3f}; h2 ideal-only {h1+wid:.2f}; h2 with 60% eff {h1+wid/0.6:.2f}; v*dP check (dP=rho g H, rho=1/v) {v1*(g*900/v1/1000):.3f}")
# 20
v110=W(T=383.15,x=0).v; p(20,f"v(110C) {v110:.6f}; P = {8*v110*880:.3f} kW; with v=0.001: {8*0.001*880:.3f}")
# 21
p(21,f"H with eff 0.74: {0.74*70/(g*0.08):.2f} m; eff 0.7 {0.7*70/(g*0.08):.2f}; eff implied by options: {[round(h*g*0.08/70,3) for h in (66,60,62,64)]}")
# 22/23
Hn=194-60-6.5; Hf=Hn/0.3048; P=g*5*Hn*0.9/0.7457
for poles in (6,8,10,12):
    N=120*60/poles; Ns=N*math.sqrt(P)/Hf**1.25; p(22,f"net head {Hn} m = {Hf:.1f} ft, {P:.0f} hp, poles {poles}: N {N:.0f} rpm, Ns {Ns:.1f}")
Hn=144; Hf=Hn/0.3048; P=20000/0.96/0.746
for N in (300,500,400,600):
    p(23,f"N {N}: Ns {N*math.sqrt(P)/Hf**1.25:.1f}; poles {120*60/N:.1f}; runaway ratio {750/N:.2f}")
# 24
p(24,f"same-head speed {1800*305/254:.0f} rpm; 1800*254/305 = {1800*254/305:.0f}; head at 1800 trimmed {61*(254/305)**2:.1f}")
# 25
V=4005*math.sqrt(0.8); p(25,f"4005*sqrt(0.8) = {V:.0f} fpm; reviewer 3586")
# 26
p(26,f"11.34*0.61*0.98 = {11.34*0.61*0.98:.2f}; 11.34*0.61={11.34*0.61:.2f}; 11.34*0.98={11.34*0.98:.2f}")
# 27
p(27,f"oil side alone {0.8*9.81*4.2**2/2*9.6/1000:.4f} MN (kN->MN: /1000 gives MN)")
# 28
a,b,c,d=12,14,18,16; s=(a+b+c+d)/2; A=math.sqrt((s-a)*(s-b)*(s-c)*(s-d))
p(28,f"tangential order 12,14,18,16: opp sums {a+c},{b+d}, s={s:.0f}; cyclic (Brahmagupta) area {A:.2f}; r=A/s={A/s:.3f}; d={2*A/s:.3f} (C 14.66)")
# 29
p(29,"a^(n+m)=1e5, a^(n-m)=10 -> a free: a=10 needs n=3,m=2; a=12: n+m=%.3f,n-m=%.3f"%(math.log(1e5,12),math.log(10,12)))
# 30
sig=5.670e-8
# 31
RT=math.log(13.75/10.75)/(2*math.pi*0.05)+math.log(17.75/13.75)/(2*math.pi*0.039)
p(31,f"RT {RT:.4f}; 600/RT {600/RT:.2f}; 590/RT {590/RT:.2f}")
# 33
for Tc in (200,300):
    q=0.6*sig*(Tc+273.15)**4/1e4; p(33,f"{Tc} C: {q:.4f} W/cm2")

# 32
import math
def steam(ro_pipe, r_ins_in, r_ins_out, L=120, k=0.0745, h=12, Ts=142, Ta=25, hfg=2139.4):
    bare=h*2*math.pi*ro_pipe*L*(Ts-Ta)
    R=math.log(r_ins_out/r_ins_in)/(2*math.pi*k*L)+1/(h*2*math.pi*r_ins_out*L)
    ins=(Ts-Ta)/R
    sav=(bare-ins)/1000/hfg*8760*3600
    return bare/1000,ins/1000,sav*0.65/1000
p(32,"book geometry (bare d 8 cm; cover r 2.5 cm to r 4 cm): bare %.2f kW, insulated %.2f kW, $%.0f/yr"%steam(0.04,0.025,0.04))
p(32,"stem as printed (8 cm pipe, 5 cm cover -> r 4 cm to 9 cm): bare %.2f kW, insulated %.2f kW, $%.0f/yr"%steam(0.04,0.04,0.09))
