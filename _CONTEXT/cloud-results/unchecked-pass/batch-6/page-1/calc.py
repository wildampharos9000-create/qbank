import math
# MD|MD Foundation 1|12 : bearing heating limit
print("MD|MD Foundation 1|12: NSK 120 C = %.0f F; Timken 250 F = %.1f C -> option B (250)" % (120*9/5+32, (250-32)*5/9))
# MD|MD Hard Terms 2|94 : sliding friction work ~ 0.5*mu*N*(w1+w2)*(a^2 + r^2), a + r = T fixed
T = 10.0
best = min(((a*a + (T-a)**2), a) for a in [i*T/1000 for i in range(1001)])
print("MD|MD Hard Terms 2|94: min of a^2+r^2 at approach a = %.2f of total %.1f (r = %.2f) -> arc approach = arc recess, option C" % (best[1], T, T-best[1]))
# MD|MD Elements 02|17 : capstan T1/T2 = exp(mu*theta); wider wrap raises capacity (less slip)
mu = 0.3
for deg in (150, 180, 210):
    print("MD|MD Elements 02|17: wrap %d deg -> T1/T2 = %.2f" % (deg, math.exp(mu*math.radians(deg))))
print("MD|MD Elements 02|17: larger wrap -> more capacity, less slip; idler adds wrap and tension -> option D")
# MD|MD Elements 02|14 : Gates B44 listing, LP vs LI
print("MD|MD Elements 02|14: Gates B44 17X1170LP/1120LI: LP - LI = %d mm (pitch length exceeds inside length) -> LP = pitch length, option B" % (1170-1120))
# MD|Pang Malakasang MD Elements 08|40 : Faires Table 1.1 ultimate-basis series
ult = {"steady": (3, 4), "repeated one direction": 6, "repeated reversed": 8}
print("MD|Pang Malakasang MD Elements 08|40: ultimate basis steady 3-4 (say 4), repeated 6, reversed 8 -> options 4,6,8 are this series; 2 is the yield figure (1.5-2) -> B")
# MD|AERC Problem Sets|31 : Martin No.40 table, first tooth count with max bore >= 2 in
rows = {17:1+5/16, 18:1.5, 19:1+11/16, 20:1.75, 21:1.75, 22:1+15/16, 23:2+1/16, 24:2.25, 25:2.25}
first = min(t for t, b in rows.items() if b >= 2)
print("MD|AERC Problem Sets|31: Martin No.40 catalog first teeth with max bore >= 2 in = %d (option D); printed key C=21 not supported by that table, single vendor, left UNCHECKED" % first)
