import sympy as sp
import math

x, y, t, a, b, c = sp.symbols('x y t a b c', real=True, positive=True)
xr, yr, tr = sp.symbols('x y t', real=True)

print("=== LECTURE & TAKE-HOME VERIFICATIONS ===")

# L1: y = x^a
print("L1:", sp.diff(x**a, x))

# L2: sqrt(2x^2 + 4x + 1)
f_L2 = sp.sqrt(2*xr**2 + 4*xr + 1)
print("L2:", sp.simplify(sp.diff(f_L2, xr)))

# L3: (x+5)/(x^2 - 1)
f_L3 = (xr + 5)/(xr**2 - 1)
print("L3:", sp.factor(sp.diff(f_L3, xr)))
# TH83 printed (x+5)/(x^2-1)^2:
f_TH83 = (xr + 5)/(xr**2 - 1)**2
print("TH83 actual:", sp.factor(sp.diff(f_TH83, xr)))

# L4 / TH3 / TH13: e^x * cos(x^2)
f_L4 = sp.exp(xr)*sp.cos(xr**2)
print("L4:", sp.factor(sp.diff(f_L4, xr)))

# L5 / TH50 / TH76: arctan(ln x) at x=2/e and x=1/e
f_L5 = sp.atan(sp.ln(x))
df_L5 = sp.diff(f_L5, x)
print("L5 expr:", df_L5)
val_2e = float(df_L5.subs(x, 2/sp.E).evalf())
val_1e = float(df_L5.subs(x, 1/sp.E).evalf())
print(f"L5 at 2/e: exact={sp.simplify(df_L5.subs(x, 2/sp.E))}, num={val_2e:.6f}")
print(f"TH50/76 at 1/e: exact={sp.simplify(df_L5.subs(x, 1/sp.E))}, num={val_1e:.6f}")

# L6 / TH69: (xy)^x = e -> x*(ln(x) + ln(y)) = 1
eq_L6 = xr*(sp.ln(xr) + sp.ln(yr)) - 1
dydx_L6 = sp.idiff(eq_L6, yr, xr)
print("L6 idiff:", sp.simplify(dydx_L6))
# Wait: since x*ln(xy) = 1, ln(xy) = 1/x, let's check both -y(1 + ln(xy))/x and -y(1 + 1/x)/x
# Wait: d/dx [x ln(xy)] = ln(xy) + x * (y + x y')/(xy) = ln(xy) + 1 + (x/y)y' = 0 -> y' = -y(1 + ln(xy))/x
print("L6 simplified check:", sp.simplify(-yr*(1 + sp.ln(xr*yr))/xr - dydx_L6))

# L10 / TH47: x^2*y - e^(2x) = sin(y)
eq_L10 = xr**2 * yr - sp.exp(2*xr) - sp.sin(yr)
print("L10:", sp.factor(sp.idiff(eq_L10, yr, xr)))

# L11: x = 2t^2 - t, y = t^3 - 2t + 1
xt_11 = 2*tr**2 - tr
yt_11 = tr**3 - 2*tr + 1
dydx_11 = sp.diff(yt_11, tr) / sp.diff(xt_11, tr)
d2ydx2_11 = sp.diff(dydx_11, tr) / sp.diff(xt_11, tr)
print("L11 dy/dx:", dydx_11)
print("L11 d2y/dx2:", sp.factor(d2ydx2_11))

# Topic brief parametric: x = 4 - t^2, y = t^2 + 4t
xt_tb = 4 - tr**2
yt_tb = tr**2 + 4*tr
dydx_tb = sp.simplify(sp.diff(yt_tb, tr) / sp.diff(xt_tb, tr))
d2ydx2_tb = sp.simplify(sp.diff(dydx_tb, tr) / sp.diff(xt_tb, tr))
print("TB param dy/dx:", dydx_tb, "d2y/dx2:", d2ydx2_tb)

# L12: y = x + x^(-2)
print("L12 y'':", sp.diff(x + x**(-2), x, 2))

# L13: y = x*sqrt(1 + x^2)
f_L13 = xr*sp.sqrt(1 + xr**2)
print("L13 y'':", sp.factor(sp.diff(f_L13, xr, 2)))

# L14 / TH48: y = x*cos(x) at x = 5 rad (and check degrees just in case)
f_L14 = xr*sp.cos(xr)
d2_L14 = sp.diff(f_L14, xr, 2)
print("L14 y'':", d2_L14)
print(f"L14 at x=5 rad: {float(d2_L14.subs(xr, 5).evalf()):.6f}")

# L22: x^2 + y^2 = 25 at (3,4)
eq_L22 = xr**2 + yr**2 - 25
print("L22:", sp.idiff(eq_L22, yr, xr).subs({xr: 3, yr: 4}))

# TH1 / TH51: y = (t^2 + 2)^2, t = sqrt(x)
f_TH1 = (t**2 + 2)**2
print("TH1:", sp.expand(sp.diff(f_TH1.subs(t, sp.sqrt(x)), x)))

# TH2 / TH65: sqrt(2 - 3x^2)
print("TH2:", sp.simplify(sp.diff(sp.sqrt(2 - 3*xr**2), xr)))

# TH4 / TH18: x ln x - x
print("TH4:", sp.simplify(sp.diff(x*sp.ln(x) - x, x)))

# TH9: x^2/2 + x + ln(x-1)
print("TH9:", sp.factor(sp.diff(xr**2/2 + xr + sp.ln(xr - 1), xr)))

# TH10: x^2/2 - 1/2 ln(x^2 + 1)
print("TH10:", sp.factor(sp.diff(xr**2/2 - sp.Rational(1,2)*sp.ln(xr**2 + 1), xr)))

# TH11: 2*cos^2(x^2 + 2)
print("TH11:", sp.factor(sp.diff(2*sp.cos(xr**2 + 2)**2, xr)))

# TH14 / TH25: sec(x^2 + 2)
print("TH14:", sp.simplify(sp.diff(sp.sec(xr**2 + 2), xr)))

# TH16: (2/3)*(x-1)^(1/2)*(x+2)
f_TH16 = sp.Rational(2,3)*sp.sqrt(xr - 1)*(xr + 2)
print("TH16:", sp.factor(sp.diff(f_TH16, xr)))

# TH19 / TH87: x^2/(x+1)
print("TH19:", sp.factor(sp.diff(xr**2/(xr + 1), xr)))

# TH20: (1/7)*sin^7(x) - (1/9)*sin^9(x)
f_TH20 = sp.Rational(1,7)*sp.sin(xr)**7 - sp.Rational(1,9)*sp.sin(xr)**9
print("TH20:", sp.factor(sp.trigsimp(sp.diff(f_TH20, xr))))

# TH26: (2x)^x
print("TH26:", sp.simplify(sp.diff((2*x)**x, x)))

# TH36 / TH85: ln(cos x)
print("TH36:", sp.trigsimp(sp.diff(sp.ln(sp.cos(xr)), xr)))

# TH37 / TH86: arccos(4x)
print("TH37:", sp.diff(sp.acos(4*xr), xr))

# TH38: (x+1)^3 / x
print("TH38:", sp.diff((xr+1)**3 / xr, xr))

# TH41 / TH91: cos x = -tan(x)*cos(x) check
print("TH41 diff:", sp.trigsimp(sp.diff(sp.cos(xr), xr) - (-sp.tan(xr)*sp.cos(xr))))

# TH44: sin(x)/(1 - 2*cos(x))
print("TH44:", sp.factor(sp.trigsimp(sp.diff(sp.sin(xr)/(1 - 2*sp.cos(xr)), xr))))

# TH49: x*sqrt(1 + x^3) at x = 2
f_TH49 = xr*sp.sqrt(1 + xr**3)
print("TH49 expr:", sp.factor(sp.diff(f_TH49, xr)), "at x=2:", sp.diff(f_TH49, xr).subs(xr, 2))

# TH52: 1/2 sin(2x) - 1/2 sin^3(2x) + 3/10 sin^5(2x) - 1/14 sin^7(2x)
f_TH52 = sp.Rational(1,2)*sp.sin(2*xr) - sp.Rational(1,2)*sp.sin(2*xr)**3 + sp.Rational(3,10)*sp.sin(2*xr)**5 - sp.Rational(1,14)*sp.sin(2*xr)**7
print("TH52:", sp.factor(sp.trigsimp(sp.diff(f_TH52, xr))))

# TH53: 2/5 sin^(5/2)(x) - 2/9 sin^(9/2)(x)
s = sp.sin(xr)
f_TH53 = sp.Rational(2,5)*s**sp.Rational(5,2) - sp.Rational(2,9)*s**sp.Rational(9,2)
print("TH53:", sp.factor(sp.diff(f_TH53, xr)))

# TH59: cos^3(5x)
print("TH59:", sp.diff(sp.cos(5*xr)**3, xr))

# TH63: x = 4t + 6, y = t - 1
print("TH63:", sp.diff(tr - 1, tr) / sp.diff(4*tr + 6, tr))

# TH66: arcsin(cos(x))
print("TH66 at x=0.5:", sp.diff(sp.asin(sp.cos(xr)), xr).subs(xr, 0.5).evalf())
print("TH66 at x=4.0:", sp.diff(sp.asin(sp.cos(xr)), xr).subs(xr, 4.0).evalf())

# TH70 / TH78: x ln x, y''
print("TH70 y'':", sp.diff(x*sp.ln(x), x, 2))

# TH71: x^2 y = 8 at (2,2)
print("TH71:", sp.idiff(xr**2 * yr - 8, yr, xr).subs({xr: 2, yr: 2}))

# TH72: log10((x^2 + 1)^2)
print("TH72:", sp.simplify(sp.diff(sp.log((xr**2 + 1)**2, 10), xr)))

# TH73: (e^(ln x))^2
print("TH73:", sp.simplify(sp.diff((sp.exp(sp.ln(x)))**2, x)))

# TH75 / TH90: x^(-2) at x=2
print("TH75:", sp.diff(x**(-2), x, 2).subs(x, 2), float(sp.diff(x**(-2), x, 2).subs(x, 2)))

# TH88: 4x^2 + 8y^2 = 36 -> d2y/dx2
eq_TH88 = 4*xr**2 + 8*yr**2 - 36
dy_88 = sp.idiff(eq_TH88, yr, xr)
d2y_88 = sp.simplify(sp.diff(dy_88, xr) + sp.diff(dy_88, yr)*dy_88)
# Substitute 4x^2 + 8y^2 = 36 -> x^2 + 2y^2 = 9
d2y_88_sub = sp.simplify(d2y_88.subs(xr**2, 9 - 2*yr**2))
print("TH88 dy/dx:", dy_88, "d2y/dx2:", d2y_88_sub)

# TH92: [x^3 - (x-1)^3]^3
f_TH92 = (xr**3 - (xr - 1)**3)**3
print("TH92:", sp.factor(sp.diff(f_TH92, xr)))
print("TH92 alt check:", sp.simplify(sp.diff(f_TH92, xr) - 9*(xr**3 - (xr-1)**3)**2 * (xr**2 - (xr-1)**2)))

# TH93: x^2 ln(2x)
print("TH93:", sp.factor(sp.diff(x**2 * sp.ln(2*x), x)))

# TH101: (x+1)^3 - x^3
print("TH101:", sp.expand(sp.diff((xr+1)**3 - xr**3, xr)))

# Day 11 L15 / TH85 / TH96: s(t) = t^2
print("D11 L15 avg(1..4):", (4**2 - 1**2)/(4 - 1), "inst(3):", sp.diff(tr**2, tr).subs(tr, 3))

# Day 11 TH36: Q(t) = t^3 - 2t^2 + 5t + 2, avg 0..2
Q = tr**3 - 2*tr**2 + 5*tr + 2
print("D11 TH36 avg(0..2):", (Q.subs(tr, 2) - Q.subs(tr, 0))/2, "inst(2):", sp.diff(Q, tr).subs(tr, 2))

# Day 11 TH89 / TH98:
print("D11 TH89:", sp.diff(18*tr + 9*tr**2, tr).subs(tr, 2))
print("D11 TH98:", sp.diff(16*tr + 8*tr**2, tr).subs(tr, 3))

# Leibniz example: 10th derivative of x^2 * e^(3x)
f_leib = xr**2 * sp.exp(3*xr)
d10_direct = sp.simplify(sp.diff(f_leib, xr, 10))
d10_leib = sp.simplify(3**10 * xr**2 + 10 * 3**9 * 2 * xr + 45 * 3**8 * 2) * sp.exp(3*xr)
print("Leibniz check diff:", sp.simplify(d10_direct - d10_leib))
print("Leibniz coeff:", sp.factor(d10_leib))

# 7th derivative of sin(2x) at x=0
print("7th deriv sin(2x) at 0:", sp.diff(sp.sin(2*xr), xr, 7).subs(xr, 0), 2**7 * sp.sin(7*sp.pi/2))
