"""Job 1 key check: one printed line per card (value and the option it matches).
Run: python3 calc.py   (needs CoolProp only for the R-12 and ammonia cards)"""
from math import pi, sqrt, exp, log, e
try:
    from CoolProp.CoolProp import PropsSI as P
except ImportError:
    P = None
out = []
def L(cid, txt): out.append('%-42s %s' % (cid, txt))
K = 273.15

# ---- PIPE Bank / PIPE sheets ----
L('PIPE Bank 778', 'theory; no calc (MW range is source-era fact)')
L('PIPE Bank 3274', 'theory; options belong to an overvoltage question -> quarantine')
for c in ('2058', '842', '592', '1158', '1980', '399', '391', '1370', '1429'):
    L('PIPE Bank ' + c, 'theory; rule/definition check, no number')
if P:
    Te, Tc, Tl = -7 + K, 32 + K, 27 + K
    h1 = P('H', 'T', Te, 'Q', 1, 'R12'); v1 = 1 / P('D', 'T', Te, 'Q', 1, 'R12')
    pc = P('P', 'T', Tc, 'Q', 0, 'R12'); h4 = P('H', 'T', Tl, 'P', pc, 'R12')
    m = 8 * 3.5168 / ((h1 - h4) / 1000)
    Vs = m * v1 / 0.82                                   # m3/s swept at 82 % VE
    D = (Vs * 60 / (2 * 200 * pi / 4)) ** (1 / 3)
    L('Ref Prob 99', 'RE=%.1f kJ/kg v1=%.4f m=%.3f kg/s -> D=L=%.1f cm (printed 18 cm)' % ((h1 - h4) / 1000, v1, m, D * 100))
# PPE 6 with the twin's 25 API fuel oil
HV = 41130 + 139.6 * 25; Qs = 0.70 * 1200 / 24 * HV; hs = 721 + 0.98 * 2048; hfw = 180.2
L('PIPE PPE 6', 'HV=%.0f; ms=%.1f kg/hr -> C (615)' % (HV, Qs / (hs - hfw)))
s = 8000 / (2 * 420e6 * 0.020 ** 2)
L('AERC Day Exams 2 107', 's=%.1f mm -> A (24 mm)' % (s * 1000))
# ---- IBONG PIPE ----
L('IBONG PIPE 464', 'T=-20.5C: p=%.2f kPa -> B; at +20.5C p=%.1f (no exact option)' % (0.690 * 0.287 * (K - 20.5), 0.690 * 0.287 * (K + 20.5)))
rho = 101.325 / (0.287 * 298.15)
L('IBONG PIPE 24', 'P=%.1f kW -> A (68)' % (0.5 * rho * pi / 4 * 144 * 1000 / 1000))
L('IBONG PIPE 264', 'Ns per wheel=%.2f (A); total=%.2f (B)' % (275 * sqrt(10000) / 1100 ** 1.25, 275 * sqrt(20000) / 1100 ** 1.25))
L('IBONG PIPE 932', 'theory; ash softening temperature definition')
Rm = (0.4 * 1545.35 / 4.003 + 0.2 * 1545.35 / 32) / 0.6; T2 = 520 * (60 / 14.7) ** (0.4 / 1.4)
W = 0.6 * Rm * (T2 - 520) / 0.4 / 778.17
Wiso = 0.6 * Rm * 520 * log(60 / 14.7) / 778.17
L('IBONG PIPE 349', 'n=1.4: T2=%.1f R, W=%.1f Btu (no option; 139 is 2.5%% off); n=1: %.0f Btu' % (T2, W, Wiso))
Ra = 53.34 / 778.17
L('IBONG PIPE 66', '0.162 isothermal: V1/V2=%.3f; 0.462 isothermal: V1/V2=%.4f -> B' % (exp(-0.162 / (5 * Ra)), exp(-0.462 / (5 * Ra))))
R = 8.314 / 17.031
L('IBONG PIPE 76', 'ideal W 35C=%.0f, 38C=%.0f kJ -> A (667) only with 38C' % (22 * R * 65, 22 * R * 62))
if P:
    v1 = 1 / P('D', 'T', 35 + K, 'P', 413e3, 'Ammonia'); v2 = 1 / P('D', 'T', 100 + K, 'P', 413e3, 'Ammonia')
    v1b = 1 / P('D', 'T', 38 + K, 'P', 413e3, 'Ammonia')
    L('IBONG PIPE 76 (real gas)', 'W 35C=%.0f, 38C=%.0f kJ' % (22 * 413 * (v2 - v1), 22 * 413 * (v2 - v1b)))
for f, cp in ((0.0029, 1.005), (0.0229, 1.005), (0.0229, 1.0)):
    q = (1 + f) * (cp * 1277.15 + 180 ** 2 / 2000) - (cp * 500.15 + 43 ** 2 / 2000)
    L('IBONG PIPE 73', 'f=%.4f cp=%.3f: eta=%.1f%% (key C 75.38)' % (f, cp, 100 * q / (f * 43000)))
m = 80 * 1120 / 3600
L('IBONG PIPE 101', 'outlet T missing; 56.9 TR needs dT=%.2f K; with twin dT=12: %.1f TR (none)' % (56.9 * 3.5168 / (m * 1.072), m * 1.072 * 12 / 3.5168))
P0 = 1.1 * 16 + 14.7
L('IBONG PIPE 8', 'L=%.4f ft -> A' % (9 * P0 ** 2 * 0.5 ** 5 / (16 * 8 ** 2)))
# ---- MD ----
a = 10000 / (2 * 420e6 * 0.020 ** 2)
L('MDSP IBONG 308', 'no FS: %.1f mm (C 30); FS on energy: %.1f mm; FS on Su: %.0f mm' % (a * 1000, a * 250, a * 4000))
F = 300 * pi / 4 * 100 / 10
L('MDSP IBONG 860', 'F/bolt=%.0f lb (printed 1571 = 200 psi twin)' % F)
L('MDSP IBONG 861', 'As=(6F/Sy)^(2/3)=%.4f in2 at 300 psi; %.4f at 200 psi' % ((6 * F / 88000) ** (2 / 3), (6 * F * 2 / 3 / 88000) ** (2 / 3)))
L('MDSL ATM Bank 207', 'p=%.1f kPa -> C' % (4400 * 9.81 / 2 / (0.152 * 0.280) / 1000))
A = 8000 * 15 / (30e6 * 0.005); t = sqrt(A / 1.5)
L('MDSL ATM Bank 14', 'A=%.2f in2; t=%.3f h=%.3f; B gives %.3f in2 -> B' % (A, t, 1.5 * t, 0.75 * 1.125))
# 2HVAC 16-18
mm = 100 * 8.34; Q = mm * 60
L('PIPE 2HVAC 1 16', 'Carnot@20F=%.1f hp (D); reversible=%.1f hp' % (Q / 8 / 42.41, mm * (540 * log(540 / 480) - 60) / 42.41))
mk = 0.4 * 1000 / 60; Qk = mk * 4.19 * 30
L('PIPE 2HVAC 1 17', 'Carnot@-5C=%.1f kW (D); reversible=%.1f kW' % (Qk * 30 / 268.15, mk * 4.19 * (298.15 * log(298.15 / 268.15) - 30)))
if P:
    p1, p2 = 30 * 6894.76, 160 * 6894.76
    h1 = P('H', 'P', p1, 'Q', 1, 'Ammonia'); s1 = P('S', 'P', p1, 'Q', 1, 'Ammonia')
    h2 = P('H', 'P', p2, 'S', s1, 'Ammonia'); h3 = P('H', 'P', p2, 'Q', 0, 'Ammonia')
    w = (h2 - h1) / 2326; re_ = (h1 - h3) / 2326
    L('PIPE 2HVAC 1 18', 'w=%.0f Btu/lb, table RE=%.0f; COP_hp(RE 500)=%.2f; COP_hp(table)=%.2f -> D 5.8' % (w, re_, (500 + w) / w, (re_ + w) / w))
# MESL Day holes (already repaired as direct-answer cards)
L('MESL Day 486', 'F=%.2f' % (25000 * exp(0.45)))
L('MESL Day 834', 'S=%.1f (profit on SP) -> C 357; on cost %.1f' % (200 / (0.8 * 0.7), 200 * 1.3 / 0.8))
L('MESL Day 462', 'A*inv(B)=[[0,1],[10,-6]] (B inv=[[3,-2],[-1,1]])')
L('MESL Day 463', 'eigenvalues 5, 2 (triangular)')
r5 = 5 ** 0.2
L('MESL Day 474', '%.3f+j%.3f' % (r5 * 0.8660254, r5 * 0.5))
L('MESL Day 485', 'rate=%.2f%%' % (890.36 / 0.8 / 110000 * 365 / 31 * 100))
L('MESL Day 489', 'r=%.3f%%' % (400 * (sqrt(1.075) - 1)))
L('MESL Day 115', 'ways=%d' % (120 * 24))
L('MESL Day 68/69', 'm1=%.2f m2=%.2f min' % (120 / 5.5, 300 / 5.5))
L('MESL AERC PS 305', 'clockwise 45deg: x=(x\'+y\')/r2, y=(y\'-x\')/r2 -> xy=(y\'^2-x\'^2)/2 -> D')
# MD Problems 3
d = 9.525; Dm = 92.56 - d
L('MD Problems 3 322', 'defl=%.1f mm -> A (9 cm)' % (8 * 981 * Dm ** 3 * 16 / (96620 * d ** 4)))
dw = 43 / 64; Dm = 4 + 3 / 64 + dw; k = 11.5e6 * dw ** 4 / (8 * Dm ** 3 * 7.375)
L('MD Problems 3 371', 'k=%.0f lb/in = %.1f N/mm -> B 66.9' % (k, k * 4.44822 / 25.4))
Fs = k * (361.95 / 25.4 - 9.5 * dw); C = Dm / dw; Kw = (4 * C - 1) / (4 * C - 4) + 0.615 / C
L('MD Problems 3 372', 'solid stress=%.0f MPa -> D 993.3' % (Kw * 8 * Fs * Dm / (pi * dw ** 3) * 0.00689476))
k2 = 11.5e6 * 1 / (8 * 4.375 ** 3 * 4.3)
L('MD Problems 3 373', 'k=%.0f lb/in; n=%.2f -> A 12' % (k2, 47300 / k2))
C2 = 4.375; K2 = (4 * C2 - 1) / (4 * C2 - 4) + 0.615 / C2
L('MD Problems 3 374', 'stress=%.1f MPa -> A 411.77' % (K2 * 8 * (47300 / 12) * 4.375 / pi * 0.00689476))
# ALCO
L('ALCO PS 22', 'by volume h=%.3f m; SG 0.80 whole fluid h=%.3f (A 1.27)' % (10 / (9.81 * 0.92), 10 / (9.81 * 0.8)))
VD = pi / 4 * 225 * 48; r = (VD + 2200) / 2200
L('ALCO PS 68', 'r=%.3f eta=%.1f%% (A 46.2 is 1.4%% low)' % (r, 100 * (1 - r ** -0.4)))
L('AERC Handouts PIPE 10', 'makeup=%.0f kg/hr' % (126 * (167.48 - 121.43) / (166 - 72.5) * (0.0488 - 0.013) * 3600))
for tr, dt, lab in ((100, 10, 'PIPE ALCO Book 258'), (150, 10, 'IBONG 284/308, Ref Prob 132'), (150, 12, 'ALCO PIPE Refresher 46')):
    q = tr * 3.5168; w = q / 5.86
    L(lab, 'full W: %.2f kg/s; 0.65W: %.2f kg/s; motor=%.2f kW' % ((q + w) / (4.187 * dt), (q + 0.65 * w) / (4.187 * dt), w / 0.65))
# MDSP IBONG 1030 vs MD Exam 1 34
for pmax in (3350, 3550):
    pm, pa = (pmax + 750) / 2, (pmax - 750) / 2
    L('MDSP IBONG 1030', 'pmax=%d: t=%.2f mm' % (pmax, 2.5 * 750 * (pm / 480e3 + pa / 205e3)))
L('MDSP IBONG 1073/1219/1330', 'N=%.2f rpm -> D' % (150 * 60 / (pi * 50 / 12)))
L('MDSP IBONG 1139/1394/1240', '48 in at 8 ipm=%.0f s (D); at 9 ipm=%.0f s (B, twin MD Problems 3|155)' % (48 / 8 * 60, 48 / 9 * 60))
Vin = pi / 4 * 36 * 48; wst = 174.5 / 0.45359237
L('MDSP IBONG 1072/1218/1329', 'vol=%.0f in3; 1030 steel %.1f lb; x7.1/7.85=%.2f (C); 416 SS 7.80=%.1f, 7.70=%.1f lb' % (Vin, wst, wst * 7.1 / 7.85, wst * 7.80 / 7.85, wst * 7.70 / 7.85))
print('\n'.join(out))
