"""Job 6 batch 1: one printed line per settled card (recomputed from the stem's own data).
Run: python3 calc.py"""
from math import pi, log, radians, sqrt
def L(cid, txt): print('%-40s %s' % (cid, txt))
# Faires Machine Design Solutions 125: simple beam 30 in, 3000 lb at 10 in from left, 2400 lb at 10 in from right
def beam(P1, P2):
    Rl = P1 * 20 / 30 + P2 * 10 / 30; Rr = P1 * 10 / 30 + P2 * 20 / 30
    return Rl * 10, Rr * 10          # moment under P1 (x=10) and under P2 (x=20), in-lb
def soderberg_b(Mmax, Mmin, sy, sn, N=1.5):
    Mm, Ma = (Mmax + Mmin) / 2, (Mmax - Mmin) / 2        # in-lb
    return (N * 2 / 3 * (Mm / sy + Ma / sn)) ** (1 / 3)   # s = 2M/(3 b^3), h = 3b
mx1, mx2 = beam(3000, 2400); mn1, mn2 = beam(3000, -2400)
sn = .5 * 72000 * .52 * .85
L('Faires 125', 'M(max,min): 3000-lb sec %d,%d; 2400-lb sec %d,%d; b = %.3f (2400 sec), %.3f (3000 sec) -> D (1.062)' % (mx1, mn1, mx2, mn2, soderberg_b(mx2, mn2, 52000, sn), soderberg_b(mx1, mn1, 52000, sn)))
sn2 = .5 * 72000 * (1e6 / 1e5) ** .085 * .85 * .90
L('Faires 126', 'sn = %.0f psi; b = %.3f (2400 sec), %.3f (3000 sec) -> D (0.875)' % (sn2, soderberg_b(mx2, mn2, 52000, sn2), soderberg_b(mx1, mn1, 52000, sn2)))
kb = pi / 4 * 1.125 ** 2 * 30e6 / 30; kc = 2 * 15e6 / 30
L('Faires 163', 'kb = %.0f, kc = %.0f lb/in; Fi = %.0f lb -> C (17,804)' % (kb, kc, (1 / 28) / (1 / kb + 1 / kc)))
S = (37.5 / .075) ** 2 * (0.020 * 15 / (2000 / (.075 * .075)))
L('MD Hard Terms 2 127', 'S = (r/c)^2 mu N/p = %.3f -> D (0.21)' % S)
L('MD Exam 1 39', 'n = G d/(8 k C^3) = %.1f coils (G 11.5e6 psi, No. 5 W&M wire d = 0.207 in) -> C (56)' % (11.5e6 * .207 / (8 * 42.5 * 5 ** 3)))
L('Weekly Exam 8 10', 'P2 = 15 (0.25/0.1)^3 = %.2f kW (fan law, same fan) -> A (234.38)' % (15 * (0.25 / 0.1) ** 3))
L('MD Hard Terms 2 5', 'principal stresses 2s0, s0, 0 at the surface; tau_max = %.1f s0 -> C (sigma_0)' % ((2 - 0) / 2))
d = (640 * 2500 / (pi * 79.3e9 * radians(5))) ** (1 / 3) * 1000
L('Refresher Set 7 6', 'd = %.2f mm with G = 79.3 GPa (Shigley Table A-5, 11.5 Mpsi) -> B (41.92)' % d)
L('Refresher Set 9 45', 'sigma = E alpha dT = 207e9 * 11.7e-6 * 100 = %.0f kPa (Shigley: 30 Mpsi, 6.5e-6/F) -> D (242,000)' % (207e9 * 11.7e-6 * 100 / 1000))
