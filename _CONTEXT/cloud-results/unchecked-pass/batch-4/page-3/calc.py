# Page calc.py, batch-4 page-3. Run with a python that has iapws installed (IF97 steam properties): python3 calc.py
import math
from iapws import IAPWS97 as W

def hdr(t): print('\n--', t)

# ---- PIPE|PIPE ALCO Book|58 : iron + water, entropy change
hdr('PIPE ALCO Book 58')
mi, ci, Ti = 30, 0.4, 493.0
for Ti in (493.0, 493.15):
    mw, cw, Tw = 14.33, 4.187, 283.15
    Tf = (mi*ci*Ti + mw*cw*Tw)/(mi*ci + mw*cw)
    dS = mi*ci*math.log(Tf/Ti) + mw*cw*math.log(Tf/Tw)
    print(f'Ti={Ti} Tf={Tf:.2f} K = {Tf-273.15:.2f} C; dS iron={mi*ci*math.log(Tf/Ti):.2f} water={mw*cw*math.log(Tf/Tw):.2f} total={dS:.3f} kJ/K -> option B (+1.73)')
print('book key -6.6 = iron-only Q/T3? Q=', mi*ci*(493-318.15), ' Q/T3=', mi*ci*(493-318.15)/318.15, ' Q/Tf-ish -6.6?')

# ---- Reviewer Days 2 : stair power
hdr('Reviewer Days 2')
m, h, t = 102, 2.29, 1.32
Wk = m*9.81*h
print(f'work {Wk:.1f} J, P = {Wk/t:.1f} W (g=9.81); g=9.80665: {m*9.80665*h/t:.1f} W')

# ---- PtPx 2 #17 : polytropic air compression power
hdr('PtPx 2 17')
P1, T1, P2, n, md, R = 123, 313, 1276, 1.4, 2, 0.287
T2 = T1*(P2/P1)**((n-1)/n)
print(f'T2={T2:.2f} K')
print(f'closed-system m R dT/(n-1) = {md*R*(T2-T1)/(n-1):.1f} kW')
print(f'steady-flow n/(n-1) m R dT = {md*n/(n-1)*R*(T2-T1):.1f} kW')
cp = 1.005
print(f'adiabatic (n=k) steady flow m cp dT = {md*cp*(T2-T1):.1f} kW; m cv dT = {md*0.718*(T2-T1):.1f} kW')

# ---- ALCO Day Samples 5 : Diesel, variable specific heats
hdr('ALCO Day Samples 5 (Diesel, variable cp, NASA/GRI-Mech polynomials for N2/O2/Ar)')
Ru = 8.314462
def coeffs(sp):
    if sp == 'N2':
        lo = [3.298677, 1.4082404e-3, -3.963222e-6, 5.641515e-9, -2.444854e-12, -1020.8999, 3.950372]
        hi = [2.92664, 1.4879768e-3, -5.68476e-7, 1.0097038e-10, -6.753351e-15, -922.7977, 5.980528]
    elif sp == 'O2':
        lo = [3.78245636, -2.99673416e-3, 9.84730201e-6, -9.68129509e-9, 3.24372837e-12, -1063.94356, 3.65767573]
        hi = [3.28253784, 1.48308754e-3, -7.57966669e-7, 2.09470555e-10, -2.16717794e-14, -1088.45772, 5.45323129]
    else:
        lo = hi = [2.5, 0, 0, 0, 0, -745.375, 4.37967491]
    return lo, hi
comp = {'N2': 0.7808, 'O2': 0.2095, 'Ar': 0.0097}
MW = {'N2': 28.0134, 'O2': 31.9988, 'Ar': 39.948}
Mair = sum(comp[k]*MW[k] for k in comp)
def cp_o_R(a, T): return a[0]+a[1]*T+a[2]*T**2+a[3]*T**3+a[4]*T**4
def h_RT(a, T): return a[0]+a[1]*T/2+a[2]*T**2/3+a[3]*T**3/4+a[4]*T**4/5+a[5]/T
def s_R(a, T): return a[0]*math.log(T)+a[1]*T+a[2]*T**2/2+a[3]*T**3/3+a[4]*T**4/4+a[6]
def prop(T):
    h = s = cp = 0
    for k, x in comp.items():
        lo, hi = coeffs(k); a = lo if T < 1000 else hi
        h += x*h_RT(a, T)*T*Ru; s += x*s_R(a, T)*Ru; cp += x*cp_o_R(a, T)*Ru
    return h/Mair, s/Mair, cp/Mair   # kJ/kg, kJ/kgK (s0 at 1 bar), cp
Rair = Ru/Mair
def bis(f, lo, hi):
    for _ in range(200):
        mid = (lo+hi)/2
        if f(lo)*f(mid) <= 0: hi = mid
        else: lo = mid
    return (lo+hi)/2
def diesel(T1K, r, rc, variable=True):
    if not variable:
        k = 1.4; T2 = T1K*r**(k-1); T3 = rc*T2; T4 = T3*(rc/r)**(k-1)*r**(k-1)*0+T3*(rc/r)**(k-1)
        return T2, T3, T4
    s1 = prop(T1K)[1]
    # isentropic compression: s0(T2)-s0(T1) = R ln(P2/P1), P2/P1 = r*T2/T1
    T2 = bis(lambda T: prop(T)[1]-s1-Rair*math.log(r*T/T1K), T1K, 3000)
    T3 = rc*T2
    s3 = prop(T3)[1]
    # isentropic expansion to v4 = v1: v4/v3 = r/rc ; P4/P3 = (T4/T3)/(r/rc)
    T4 = bis(lambda T: prop(T)[1]-s3-Rair*math.log((T/T3)/(r/rc)), 300, T3)
    return T2, T3, T4
T1K = (82+459.67)/1.8
for var in (False, True):
    T2, T3, T4 = diesel(T1K, 15, 2.1, var)
    print(f'variable={var}: T2={T2*1.8:.0f} R T3={T3*1.8:.0f} R T4={T4*1.8:.1f} R (T1 = {T1K*1.8:.1f} R)')
# constant-cp check with k = 1.4 and cp = 0.24 Btu/lbm R (air standard)
k = 1.4; r = 15; rc = 2.1; T1R = 541.67
T4c = T1R*rc**k
print(f'constant k=1.4: T4 = T1 rc^k = {T4c:.2f} R (option C 1531.26)')
for kk in (1.4, 1.395, 1.39, 1.38, 1.3):
    print(' k=', kk, ' T4 =', round(T1R*rc**kk, 1))

# ---- PIPE ALCO Book 69 : back pressure turbine incremental heat rate
hdr('ALCO Book 69')
h1, h2, hf = 3306.8, 2700.8, 276.23
eb = 0.8
wt = h1 - h2
Qb = (h1 - hf)/eb
print(f'wt={wt:.1f} kJ/kg, boiler heat={Qb:.1f}; total heat rate = {Qb*3600/wt:.0f} kJ/kWh (option B 22,504)')
Qproc = (h2 - hf)/eb
print(f'incremental fuel = total - process-equivalent boiler heat = {(Qb-Qproc):.1f}; per kWh = {(Qb-Qproc)*3600/wt:.0f} kJ/kWh')
print(f'Q_process = {h2-hf:.1f} kJ/kg ; ratio of work to fuel: {wt/Qb:.4f}')

# ---- PIPE ALCO Book 75 : cogeneration efficiency
hdr('ALCO Book 75')
m = 30; me = 7.6; mc = m - me
h1 = 3410.3; s1 = 6.7976
hf6, hfg6, sf6, sfg6 = 670.56, 2086.3, 1.9312, 4.8288
hf10, hfg10, sf10, sfg10 = 191.83, 2392.8, 0.6493, 7.5009
hg6 = hf6 + hfg6
print(f'sg at 600 kPa from stem = {sf6+sfg6:.4f} < s1 = {s1} -> isentropic state at 600 kPa is slightly superheated, not wet')
x10 = (s1 - sf10)/sfg10; h10 = hf10 + x10*hfg10
print(f'x10={x10:.4f}, h10s={h10:.2f}')
st = W(P=0.6, s=s1); print(f'IF97 isentropic h at 0.6 MPa, s1: {st.h:.1f} (T={st.T-273.15:.1f} C)')
Wt_a = m*(h1-hg6) + mc*(hg6-h10)
print(f'W (saturated-vapour extraction state as the earlier pass) = {Wt_a:.0f} kW')
Wt_b = m*(h1-st.h) + mc*(st.h-h10)
print(f'W (true isentropic extraction state) = {Wt_b:.0f} kW')
Qproc_sat = me*(hg6-hf6)
Qproc_10 = me*(hg6-hf10)
for lab, Wt in (('sat-vapour', Wt_a), ('isentropic', Wt_b)):
    # (i) all feed at 191.83: Q_in = 30(h1-hf10)
    Qa = m*(h1-hf10)
    # (ii) process condensate returns as saturated liquid at 600 kPa and mixes (pumps neglected)
    Qb2 = m*h1 - mc*hf10 - me*hf6
    print(f'[{lab}] W={Wt:.0f}: (i) feed all at 191.83: Qin={Qa:.0f}, eta=(W+Qproc_sat)/Qin={(Wt+Qproc_sat)/Qa*100:.2f}%, with Qproc to 191.83 {(Wt+Qproc_10)/Qa*100:.2f}%')
    print(f'    (ii) condensate back at 670.56: Qin={Qb2:.0f}, eta=(W+Qproc)/Qin = {(Wt+Qproc_sat)/Qb2*100:.2f}%')
print('electric only eta (W/Qin) =', Wt_a/(m*(h1-hf10))*100)
print('book 79.81% (adds condenser heat) -> for reference (W+Qcond)/Qin =', (Wt_a + mc*(h10-hf10))/(m*(h1-hf10))*100)

# ---- PIPE ALCO Book 87 : supercritical exit quality
hdr('ALCO Book 87')
for T in (560, 580):
    a = W(P=25, T=T+273.15)
    s = a.s
    f = W(P=0.007, x=0); g = W(P=0.007, x=1)
    x = (s-f.s)/(g.s-f.s)
    print(f'T={T} C: h={a.h:.1f} s={s:.4f} ; 7 kPa sf={f.s:.4f} sfg={g.s-f.s:.4f}; x={x*100:.2f}%')

# ---- PIPE Problems 3 #24 : overall efficiency
hdr('PIPE Problems 3 24')
eb, ec, em = 0.92, 0.44, 0.93
print('product eb*ec*em =', eb*ec*em)
print('x 30/32 =', eb*ec*em*30/32)
for name, val in (('eb*ec', eb*ec), ('ec*em', ec*em), ('eb*em', eb*em)):
    print(name, val)
import itertools
tg = 0.3688
vals = {'eb': eb, 'ec': ec, 'em': em, '30/32': 30/32, '32/30': 32/30}
for r in range(1, 6):
    for c in itertools.combinations(vals, r):
        p = 1
        for k in c: p *= vals[k]
        if abs(p-tg) < 0.003: print('match', c, p)

# ---- Reviewer Days 55 : reheat-regenerative with closed FWH
hdr('Reviewer Days 55')
def isen(P, s): return W(P=P, s=s)
etaT = etaP = 0.88
mdot = 24
s1_ = W(P=12.5, T=823.15); h1_ = s1_.h
h2s = isen(5, s1_.s).h; h2 = h1_ - etaT*(h1_-h2s)
st3 = W(P=5, T=823.15); h3 = st3.h
h4s = isen(1, st3.s).h; h4 = h3 - etaT*(h3-h4s); st4 = W(P=1, h=h4)
# from state 4, continue LP expansion to 20 kPa: isentropic from 3 to 20 kPa then efficiency
h5s = isen(0.02, st3.s).h; h5 = h3 - etaT*(h3-h5s)
st4_T = st4.T - 273.15
print(f'(a) T4 = {st4_T:.1f} C (x/h4={h4:.1f}); h5={h5:.1f}')
f20 = W(P=0.02, x=0); wp1 = f20.v*(12500-20)/etaP
hp1 = f20.h + wp1
f1 = W(P=1, x=0); wp2 = f1.v*(12500-1000)/etaP
hp2 = f1.h + wp2
Tsat1 = f1.T
fw_out = W(P=12.5, T=Tsat1).h
# FWH energy balance: y (h4 - hf1) = (1-y)(fw_out - hp1)
y = (fw_out - hp1)/((h4 - f1.h) + (fw_out - hp1))
print(f'(b) y = {y:.4f}; m_ext = {y*mdot:.2f} kg/s')
hmix = (1-y)*fw_out + y*hp2
# work
Wturb = mdot*(h1_-h2) + mdot*(h3 - h4) + (1-y)*mdot*(h4-h5)
Wpump = (1-y)*mdot*wp1 + y*mdot*wp2
Wnet = Wturb - Wpump
Qin = mdot*(h1_-hmix) + mdot*(h3-h2)
print(f'(c) Wnet = {Wnet/1000:.2f} MW ; (d) eta = {Wnet/Qin*100:.2f}%')

# variants of Days 55: feedwater leaves closed heater as saturated liquid at 1 MPa temperature (h = hf at 1 MPa, Cengel style)
hdr('Reviewer Days 55, variant: feedwater leaves heater with h = hf(1 MPa) (table-style approximation)')
for lab, fo in (('h at 12.5 MPa, Tsat(1 MPa)', fw_out), ('hf at 1 MPa', f1.h)):
    y2 = (fo - hp1)/((h4 - f1.h) + (fo - hp1))
    hm = (1-y2)*fo + y2*hp2
    Wt2 = mdot*(h1_-h2) + mdot*(h3 - h4) + (1-y2)*mdot*(h4-h5)
    Wp2 = (1-y2)*mdot*wp1 + y2*mdot*wp2
    Q2 = mdot*(h1_-hm) + mdot*(h3-h2)
    print(f'{lab}: fw_out={fo:.1f} y={y2:.4f} m_ext={y2*mdot:.2f} kg/s Wnet={(Wt2-Wp2)/1000:.2f} MW eta={(Wt2-Wp2)/Q2*100:.2f}%')

# cross-check of Diesel with Cengel A-2c cp(T) polynomial (kJ/kmol K), T in K
hdr('ALCO Day Samples 5 cross-check, Cengel A-2c cubic cp for air')
def cpm(T): return 28.11 + 0.1967e-2*T + 0.4802e-5*T**2 - 1.966e-9*T**3
def s0m(T):  # integral cp/T dT from 300
    a,b,c,d = 28.11, 0.1967e-2, 0.4802e-5, -1.966e-9
    return a*math.log(T/300) + b*(T-300) + c*(T**2-300**2)/2 + d*(T**3-300**3)/3
Rm = 8.314
T1c = T1K
T2c = bis(lambda T: s0m(T)-s0m(T1c)-Rm*math.log(15*T/T1c), T1c, 2500)
T3c = 2.1*T2c
T4c2 = bis(lambda T: s0m(T)-s0m(T3c)-Rm*math.log((T/T3c)/(15/2.1)), 300, T3c)
print(f'T2={T2c*1.8:.0f} R T3={T3c*1.8:.0f} R T4={T4c2*1.8:.1f} R (cubic fit used beyond its 1800 K range at T3)')
