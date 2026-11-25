import json
import math
import re

with open(r'c:\Users\mqrkd\Desktop\ME REVIEW\QBANK\_CONTEXT\cloud-results\drill-recheck\page-4\items.json', encoding='utf-8') as f:
    ITEMS = json.load(f)


def check_tol(calc_val, app_val, tol=None):
    if tol is not None:
        return abs(calc_val - app_val) <= tol
    if app_val == 0:
        return abs(calc_val) <= 1e-9
    return abs(calc_val - app_val) / abs(app_val) <= 0.01


def solve_item(key, stem):
    s = stem
    if key == 'md1-power-screws|e6':
        m = re.search(r'(\d+)-start screw of (\d+(?:\.\d+)?) mm pitch turns at (\d+(?:\.\d+)?) rpm', s)
        n, p, N = float(m.group(1)), float(m.group(2)), float(m.group(3))
        L = n * p
        V = L * N / 60.0
        return [V]

    elif key == 'md1-power-screws|d1':
        m = re.search(r'(\d+(?:\.\d+)?) mm major diameter and (\d+(?:\.\d+)?) mm pitch raises (\d+(?:\.\d+)?) kN\. \$\\mu = (\d+(?:\.\d+)?)\$.*collar of (\d+(?:\.\d+)?) mm mean diameter with \$\\mu_c = (\d+(?:\.\d+)?)\$.*handle (\d+(?:\.\d+)?) mm', s)
        d, p, W, mu, Dc, mc, Lh = map(float, m.groups())
        dm = d - p / 2.0
        ta = p / (math.pi * dm)
        T1 = W * 1000.0 * (dm / 2000.0) * (ta + mu) / (1.0 - mu * ta)
        T2 = mc * W * 1000.0 * (Dc / 2000.0)
        F = (T1 + T2) / (Lh / 1000.0)
        return [F]

    elif key == 'md1-power-screws|d2':
        m = re.search(r'lead angle of (\d+(?:\.\d+)?)° and \$\\mu = (\d+(?:\.\d+)?)\$ drives a press ram against (\d+(?:\.\d+)?) kN at (\d+(?:\.\d+)?) m/min', s)
        a_deg, mu, W, v = map(float, m.groups())
        a = math.radians(a_deg)
        phi = math.atan(mu)
        eta = math.tan(a) / math.tan(a + phi)
        P = W * (v / 60.0) / eta
        return [P]

    elif key == 'md1-power-screws|x1':
        m = re.search(r'(\d+(?:\.\d+)?) mm major diameter and (\d+(?:\.\d+)?) mm pitch carries an axial load of (\d+(?:\.\d+)?) kN\. \$\\mu = (\d+(?:\.\d+)?)\$', s)
        d, p, W, mu = map(float, m.groups())
        dm = d - p / 2.0
        dc = d - p
        ta = p / (math.pi * dm)
        alpha = math.degrees(math.atan(ta))
        Tr = W * 1000.0 * (dm / 2000.0) * (ta + mu) / (1.0 - mu * ta)
        Tl = W * 1000.0 * (dm / 2000.0) * (mu - ta) / (1.0 + mu * ta)
        eta = ta * (1.0 - mu * ta) / (ta + mu) * 100.0
        sc = (W * 1000.0) / (math.pi / 4.0 * dc**2)
        tau = 16.0 * (Tr * 1000.0) / (math.pi * dc**3)
        tmax = math.hypot(sc / 2.0, tau)
        return [dm, alpha, Tr, Tl, eta, sc, tau, tmax]

    elif key == 'md1-power-screws|PS1':
        m = re.search(r'(\d+(?:\.\d+)?) mm mean diameter and (\d+(?:\.\d+)?) mm pitch and raises (\d+(?:\.\d+)?) kN\. The thrust collar has a mean radius of (\d+(?:\.\d+)?) mm\. \$\\mu = (\d+(?:\.\d+)?)\$ for the threads and (\d+(?:\.\d+)?) for the collar', s)
        dm, p, W, Rc, mu, muc = map(float, m.groups())
        ta = p / (math.pi * dm)
        Pe = W * 1000.0 * (ta + mu) / (1.0 - mu * ta)
        Tt = Pe * (dm / 2000.0)
        Tc = muc * (W * 1000.0) * (Rc / 1000.0)
        Tot = Tt + Tc
        eta = (W * 1000.0) * (p / 1000.0) / (2.0 * math.pi * Tot) * 100.0
        return [ta, Pe, Tt, Tc, Tot, eta]

    elif key == 'md1-power-screws|PS2':
        m = re.search(r'against (\d+(?:\.\d+)?) kN at (\d+(?:\.\d+)?) mm/min\. Single square thread, (\d+(?:\.\d+)?) mm pitch, (\d+(?:\.\d+)?) mm major diameter, \$\\mu = (\d+(?:\.\d+)?)\$', s)
        W, v, p, dout, mu = map(float, m.groups())
        dm = dout - p / 2.0
        ta = p / (math.pi * dm)
        Pe = W * 1000.0 * (ta + mu) / (1.0 - mu * ta)
        T = Pe * (dm / 2000.0)
        N = v / p
        Pw = T * 2.0 * math.pi * N / 60.0
        return [dm, T, N, Pw]

    elif key == 'md1-power-screws|PS3':
        m = re.search(r'(\d+(?:\.\d+)?) mm mean diameter and (\d+(?:\.\d+)?) mm lead holds a load of (\d+(?:\.\d+)?) kN\. \$\\mu = (\d+(?:\.\d+)?)\$', s)
        dm, L, W, mu = map(float, m.groups())
        ta = L / (math.pi * dm)
        Tl = W * 1000.0 * (dm / 2000.0) * (mu - ta) / (1.0 + mu * ta)
        Tr = W * 1000.0 * (dm / 2000.0) * (ta + mu) / (1.0 - mu * ta)
        eta = ta / ((ta + mu) / (1.0 - mu * ta)) * 100.0
        return [Tl, Tr, eta]

    elif key == 'md1-power-screws|PS4':
        m = re.search(r'Acme screw \(29° thread\) has a mean diameter of (\d+(?:\.\d+)?) mm and a lead of (\d+(?:\.\d+)?) mm, with \$\\mu = (\d+(?:\.\d+)?)\$\. It raises (\d+(?:\.\d+)?) kN', s)
        dm, L, mu, W = map(float, m.groups())
        ta = L / (math.pi * dm)
        me = mu / math.cos(math.radians(14.5))
        T = W * 1000.0 * (dm / 2000.0) * (ta + me) / (1.0 - me * ta)
        eta = ta / ((ta + me) / (1.0 - me * ta)) * 100.0
        return [me, T, eta]

    elif key == 'md1-power-screws|PS5':
        m = re.search(r'carries (\d+(?:\.\d+)?) N on a flat face of (\d+(?:\.\d+)?) mm inside and (\d+(?:\.\d+)?) mm outside diameter, \$\\mu_c = (\d+(?:\.\d+)?)\$\. The screw has (\d+(?:\.\d+)?) mm pitch and turns so that the nut advances at (\d+(?:\.\d+)?) m/min', s)
        W, Di, Do, muc, p, v = map(float, m.groups())
        Rc = (Di + Do) / 4.0
        Tc = muc * W * (Rc / 1000.0)
        N = v * 1000.0 / p
        return [Rc, Tc, N]

    elif key == 'md1-shafts|e1':
        m = re.search(r'solid shaft (\d+(?:\.\d+)?) mm in diameter turns at (\d+(?:\.\d+)?) rpm\. Its allowable shear stress is (\d+(?:\.\d+)?) MPa', s)
        d, N, tau = map(float, m.groups())
        T = tau * math.pi * d**3 / 16.0 / 1000.0
        P = T * 2.0 * math.pi * N / 60.0 / 1000.0
        return [P]

    elif key == 'md1-shafts|e2':
        m = re.search(r'takes (\d+(?:\.\d+)?) kW through a shaft that carries a torque of (\d+(?:\.\d+)?) N', s)
        P, T = map(float, m.groups())
        N = P * 1000.0 * 60.0 / (2.0 * math.pi * T)
        return [N]

    elif key == 'md1-shafts|e3':
        m = re.search(r'transmit (\d+(?:\.\d+)?) hp at (\d+(?:\.\d+)?) rpm', s)
        hp, N = map(float, m.groups())
        D = (53.5 * hp / N) ** (1.0 / 3.0)
        return [D]

    elif key == 'md1-shafts|e4':
        m = re.search(r'bending moment of (\d+(?:\.\d+)?) N·m and no torque\. The allowable tensile stress is (\d+(?:\.\d+)?) MPa', s)
        M, st = map(float, m.groups())
        D = (32.0 * M * 1000.0 / (math.pi * st)) ** (1.0 / 3.0)
        return [D]

    elif key == 'md1-shafts|e5':
        m = re.search(r'shaft (\d+(?:\.\d+)?) mm in diameter and (\d+(?:\.\d+)?) m long twists (\d+(?:\.\d+)?)° under load\. \$G = (\d+(?:\.\d+)?)\$ GPa', s)
        d, L, th, G = map(float, m.groups())
        J = math.pi * d**4 / 32.0
        T = math.radians(th) * J * (G * 1000.0) / (L * 1000.0) / 1000.0
        return [T]

    elif key == 'md1-shafts|e6':
        m = re.search(r'D_i/D_o = (\d+(?:\.\d+)?)', s)
        k = float(m.group(1))
        return [k**2 * 100.0, k**4 * 100.0]

    elif key == 'md1-shafts|d1':
        m = re.search(r'solid shaft (\d+(?:\.\d+)?) mm in diameter.*bore (\d+(?:\.\d+)?) of the outside diameter', s)
        d, k = map(float, m.groups())
        Do = d / (1.0 - k**4) ** (1.0 / 3.0)
        sv = (1.0 - (Do**2 * (1.0 - k**2)) / d**2) * 100.0
        return [Do, sv]

    elif key == 'md1-shafts|d2':
        m = re.search(r'transmits (\d+(?:\.\d+)?) kW at (\d+(?:\.\d+)?) rpm and carries a central load of (\d+(?:\.\d+)?) kN between bearings (\d+(?:\.\d+)?) mm apart\. The allowable shear stress is (\d+(?:\.\d+)?) MPa', s)
        P, N, W, L, tau = map(float, m.groups())
        T = P * 1000.0 * 60.0 / (2.0 * math.pi * N)
        M = W * L / 4.0
        Te = math.hypot(M, T)
        D = (16.0 * Te * 1000.0 / (math.pi * tau)) ** (1.0 / 3.0)
        return [D]

    elif key == 'md1-shafts|x1':
        m = re.search(r'bearings (\d+(?:\.\d+)?) mm apart carries a (\d+(?:\.\d+)?) mm pulley weighing (\d+(?:\.\d+)?) N at mid-span\..*has (\d+(?:\.\d+)?) times the tension.*delivers (\d+(?:\.\d+)?) kW at (\d+(?:\.\d+)?) rpm\..*k_m = (\d+(?:\.\d+)?)\$, \$k_t = (\d+(?:\.\d+)?)\$\. The allowable shear stress is (\d+(?:\.\d+)?) MPa and \$G = (\d+(?:\.\d+)?)\$ GPa', s)
        L, Dp, Wp, r, P, N, km, kt, tau, G = map(float, m.groups())
        T = P * 1000.0 * 60.0 / (2.0 * math.pi * N)
        F2 = T / (Dp / 2000.0) / (r - 1.0)
        F1 = r * F2
        W = F1 + F2 + Wp
        M = W * (L / 1000.0) / 4.0
        Te = math.hypot(km * M, kt * T)
        D = (16.0 * Te * 1000.0 / (math.pi * tau)) ** (1.0 / 3.0)
        J = math.pi * D**4 / 32.0
        th = math.degrees(T * 1000.0 * 1000.0 / (J * G * 1000.0))
        return [T, F1, F2, M, Te, D, th]

    elif key == 'md1-shafts|SH1':
        m = re.search(r'rotating at (\d+(?:\.\d+)?) rpm transmits (\d+(?:\.\d+)?) kW\. The allowable shear stress is (\d+(?:\.\d+)?) MPa', s)
        N, P, tau = map(float, m.groups())
        T = 60.0 * P * 1000.0 / (2.0 * math.pi * N)
        D = (16.0 * T * 1000.0 / (math.pi * tau)) ** (1.0 / 3.0)
        return [T, D]

    elif key == 'md1-shafts|SH2':
        m = re.search(r'k = D_i/D_o = (\d+(?:\.\d+)?)\$ transmits (\d+(?:\.\d+)?) kW at (\d+(?:\.\d+)?) rpm\. The allowable shear stress is (\d+(?:\.\d+)?) MPa', s)
        k, P, N, tau = map(float, m.groups())
        T = 60.0 * P * 1000.0 / (2.0 * math.pi * N)
        Do = (16.0 * T * 1000.0 / (math.pi * tau * (1.0 - k**4))) ** (1.0 / 3.0)
        Di = k * Do
        return [Do, Di]

    elif key == 'md1-shafts|SH3':
        m = re.search(r'bending moment of (\d+(?:\.\d+)?) N·m and a torque of (\d+(?:\.\d+)?) N·m\. Allowable stresses: (\d+(?:\.\d+)?) MPa in shear, (\d+(?:\.\d+)?) MPa in tension', s)
        M, T, Ss, St = map(float, m.groups())
        Te = math.hypot(M, T)
        D1 = (16.0 * Te * 1000.0 / (math.pi * Ss)) ** (1.0 / 3.0)
        Me = 0.5 * (M + Te)
        D2 = (32.0 * Me * 1000.0 / (math.pi * St)) ** (1.0 / 3.0)
        return [Te, D1, Me, D2, max(D1, D2)]

    elif key == 'md1-shafts|SH4':
        m = re.search(r'overhung (\d+(?:\.\d+)?) mm from the bearing\. The belt tensions are (\d+(?:\.\d+)?) N and (\d+(?:\.\d+)?) N.*pulley diameter is (\d+(?:\.\d+)?) m\. The allowable shear stress is (\d+(?:\.\d+)?) MPa', s)
        a, T1, T2, Dp, tau = map(float, m.groups())
        M = (T1 + T2) * (a / 1000.0)
        T = (T1 - T2) * (Dp / 2.0)
        Te = math.hypot(M, T)
        D = (16.0 * Te * 1000.0 / (math.pi * tau)) ** (1.0 / 3.0)
        return [M, T, D]

    elif key == 'md1-shafts|SH5':
        m = re.search(r'central load of (\d+(?:\.\d+)?) N between bearings (\d+(?:\.\d+)?) m apart and a torque of (\d+(?:\.\d+)?) N·m\..*k_m = (\d+(?:\.\d+)?)\$, \$k_t = (\d+(?:\.\d+)?)\$\. Allowable stresses: (\d+(?:\.\d+)?) MPa in shear, (\d+(?:\.\d+)?) MPa in tension', s)
        W, L, T, km, kt, Ss, St = map(float, m.groups())
        M = W * L / 4.0
        Te = math.hypot(km * M, kt * T)
        D1 = (16.0 * Te * 1000.0 / (math.pi * Ss)) ** (1.0 / 3.0)
        Me = 0.5 * (km * M + Te)
        D2 = (32.0 * Me * 1000.0 / (math.pi * St)) ** (1.0 / 3.0)
        return [M, Te, D1, D2]

    elif key == 'md1-shafts|SH6':
        m = re.search(r'transmits (\d+(?:\.\d+)?) kW at (\d+(?:\.\d+)?) rpm\. The twist must not exceed (\d+(?:\.\d+)?)° per metre\. \$G = (\d+(?:\.\d+)?)\$ GPa', s)
        P, N, th, G = map(float, m.groups())
        T = 60.0 * P * 1000.0 / (2.0 * math.pi * N)
        rad = math.radians(th)
        D = (32.0 * T * 1000.0 * 1000.0 / (math.pi * (G * 1000.0) * rad)) ** 0.25
        tau = 16.0 * T * 1000.0 / (math.pi * D**3)
        return [D, tau]

    elif key == 'md1-springs|e1':
        m = re.search(r'(\d+(?:\.\d+)?) mm wire on a (\d+(?:\.\d+)?) mm mean coil diameter must have a rate of (\d+(?:\.\d+)?) N/mm\. \$G = (\d+(?:\.\d+)?)\$ GPa', s)
        d, D, k, G = map(float, m.groups())
        n = (G * 1000.0) * d**4 / (8.0 * D**3 * k)
        return [n]

    elif key == 'md1-springs|e2':
        m = re.search(r'wire diameter of (\d+(?:\.\d+)?) mm and a spring index of (\d+(?:\.\d+)?)\. The shear stress must not exceed (\d+(?:\.\d+)?) MPa', s)
        d, C, tau = map(float, m.groups())
        Kw = (4.0 * C - 1.0) / (4.0 * C - 4.0) + 0.615 / C
        W = tau * math.pi * d**2 / (8.0 * Kw * C)
        return [W]

    elif key == 'md1-springs|e3':
        m = re.search(r'rate of (\d+(?:\.\d+)?) N/mm is compressed (\d+(?:\.\d+)?) mm', s)
        k, x = map(float, m.groups())
        U = 0.5 * k * x**2 / 1000.0
        return [U]

    elif key == 'md1-springs|e4':
        m = re.search(r'rates of (\d+(?:\.\d+)?) N/mm and (\d+(?:\.\d+)?) N/mm are placed end to end and carry (\d+(?:\.\d+)?) N', s)
        k1, k2, W = map(float, m.groups())
        y = W * (1.0 / k1 + 1.0 / k2)
        return [y]

    elif key == 'md1-springs|e5':
        m = re.search(r'spring of (\d+(?:\.\d+)?) mm wire, (\d+(?:\.\d+)?) mm mean coil diameter and (\d+(?:\.\d+)?) active coils deflects (\d+(?:\.\d+)?) mm under (\d+(?:\.\d+)?) N', s)
        d, D, n, y, W = map(float, m.groups())
        G = 8.0 * W * D**3 * n / (y * d**4) / 1000.0
        return [G]

    elif key == 'md1-springs|e6':
        m = re.search(r'free length of (\d+(?:\.\d+)?) mm, a wire diameter of (\d+(?:\.\d+)?) mm and (\d+(?:\.\d+)?) active coils', s)
        Lf, d, n = map(float, m.groups())
        p = (Lf - 2.0 * d) / n
        Ls = (n + 2.0) * d
        return [p, Ls]

    elif key == 'md1-springs|d1':
        m = re.search(r'safety valve (\d+(?:\.\d+)?) mm in diameter blows off at (\d+(?:\.\d+)?) MPa\. The spring has an index of (\d+(?:\.\d+)?), a permissible shear stress of (\d+(?:\.\d+)?) MPa and an initial compression of (\d+(?:\.\d+)?) mm\. \$G = (\d+(?:\.\d+)?)\$ GPa', s)
        Dv, p, C, tau, y, G = map(float, m.groups())
        W = p * math.pi / 4.0 * Dv**2
        Kw = (4.0 * C - 1.0) / (4.0 * C - 4.0) + 0.615 / C
        d = math.sqrt(Kw * 8.0 * W * C / (math.pi * tau))
        n = (G * 1000.0) * d * y / (8.0 * W * C**3)
        return [d, n]

    elif key == 'md1-springs|d2':
        m = re.search(r'(\d+(?:\.\d+)?) kg wagon moving at (\d+(?:\.\d+)?) m/s is brought to rest by two identical buffer springs, which compress (\d+(?:\.\d+)?) mm', s)
        m_kg, v, x = map(float, m.groups())
        k_N_mm = m_kg * v**2 / (2.0 * (x / 1000.0)**2) / 1000.0
        return [k_N_mm]

    elif key == 'md1-springs|x1':
        m = re.search(r'varies from (\d+(?:\.\d+)?) N to (\d+(?:\.\d+)?) N while its length changes by (\d+(?:\.\d+)?) mm\. The spring index is (\d+(?:\.\d+)?), the permissible shear stress is (\d+(?:\.\d+)?) MPa and \$G = (\d+(?:\.\d+)?)\$ GPa', s)
        W1, W2, h, C, tau, G = map(float, m.groups())
        k = (W2 - W1) / h
        Kw = (4.0 * C - 1.0) / (4.0 * C - 4.0) + 0.615 / C
        d = math.sqrt(Kw * 8.0 * W2 * C / (math.pi * tau))
        D = C * d
        n = (G * 1000.0) * d / (8.0 * C**3 * k)
        ym = W2 / k
        Ls = (n + 2.0) * d
        Lf = Ls + 1.15 * ym
        return [k, Kw, d, D, n, ym, Ls, Lf]

    elif key == 'md1-springs|SP1':
        m = re.search(r'carries (\d+(?:\.\d+)?) N with a spring index of (\d+(?:\.\d+)?)\. The permissible shear stress is (\d+(?:\.\d+)?) MPa', s)
        W, C, tau = map(float, m.groups())
        Kw = (4.0 * C - 1.0) / (4.0 * C - 4.0) + 0.615 / C
        d = math.sqrt(Kw * 8.0 * W * C / (math.pi * tau))
        D = C * d
        return [Kw, d, D]

    elif key == 'md1-springs|SP2':
        m = re.search(r'wire diameter (\d+(?:\.\d+)?) mm, mean coil diameter (\d+(?:\.\d+)?) mm and (\d+(?:\.\d+)?) active coils\. \$G = (\d+(?:\.\d+)?)\$ GPa\. It carries (\d+(?:\.\d+)?) N', s)
        d, D, n, G, W = map(float, m.groups())
        k = (G * 1000.0) * d**4 / (8.0 * D**3 * n)
        delta = W / k
        C = D / d
        Kw = (4.0 * C - 1.0) / (4.0 * C - 4.0) + 0.615 / C
        tau = Kw * 8.0 * W * D / (math.pi * d**3)
        return [k, delta, tau]

    elif key == 'md1-springs|SP3':
        m = re.search(r'exert (\d+(?:\.\d+)?) N installed and (\d+(?:\.\d+)?) N in operation over a stroke of (\d+(?:\.\d+)?) mm\. Trial: \$d = (\d+(?:\.\d+)?)\$ mm, \$D = (\d+(?:\.\d+)?)\$ mm, \$G = (\d+(?:\.\d+)?)\$ GPa', s)
        Fi, Fo, dL, d, D, G = map(float, m.groups())
        k = (Fo - Fi) / dL
        C = D / d
        Kw = (4.0 * C - 1.0) / (4.0 * C - 4.0) + 0.615 / C
        tau_o = Kw * 8.0 * Fo * D / (math.pi * d**3)
        n = (G * 1000.0) * d**4 / (8.0 * D**3 * k)
        return [k, tau_o, n]

    elif key == 'md1-springs|SP4':
        m = re.search(r'has (\d+(?:\.\d+)?) active coils of (\d+(?:\.\d+)?) mm wire and a maximum deflection of (\d+(?:\.\d+)?) mm', s)
        n, d, delta = map(float, m.groups())
        nt = n + 2.0
        Ls = nt * d
        Lf = Ls + 1.15 * delta
        p = (Lf - 2.0 * d) / n
        return [nt, Ls, Lf, p]

    elif key == 'md1-springs|SP5':
        m = re.search(r'central load of (\d+(?:\.\d+)?) kN over an eye-to-eye span of (\d+(?:\.\d+)?) mm, with a (\d+(?:\.\d+)?) mm clamp band\. It has (\d+(?:\.\d+)?) full-length and (\d+(?:\.\d+)?) graduated leaves, (\d+(?:\.\d+)?) mm wide\. Permissible stress (\d+(?:\.\d+)?) MPa; \$E = (\d+(?:\.\d+)?)\$ GPa', s)
        W2, sp, l, nF, nG, b, sig, E = map(float, m.groups())
        W = W2 * 1000.0 / 2.0
        L = (sp - l) / 2.0
        q = 2.0 * nG + 3.0 * nF
        t = math.sqrt(18.0 * W * L / (b * sig * q))
        delta = 12.0 * W * L**3 / ((E * 1000.0) * b * t**3 * q)
        C = 2.0 * W * L**3 / ((nF + nG) * (E * 1000.0) * b * t**3)
        Wb = 2.0 * nF * nG * W / ((nF + nG) * q)
        return [t, delta, C, Wb]

    elif key == 'md1-springs|SP6':
        m = re.search(r'rates of (\d+(?:\.\d+)?) N/mm and (\d+(?:\.\d+)?) N/mm', s)
        k1, k2 = map(float, m.groups())
        return [k1 + k2, 1.0 / (1.0 / k1 + 1.0 / k2)]

    elif key == 'md1-tolerances|e1':
        m = re.search(r'basic size of (\d+(?:\.\d+)?) mm, a hole tolerance of (\d+(?:\.\d+)?) mm, a shaft tolerance of (\d+(?:\.\d+)?) mm and an allowance of (\d+(?:\.\d+)?) mm', s)
        B, th, ts, al = map(float, m.groups())
        return [B - al, B - al - ts]

    elif key == 'md1-tolerances|e2':
        m = re.search(r'hole tolerance of (\d+(?:\.\d+)?) mm, a shaft tolerance of (\d+(?:\.\d+)?) mm and an allowance of (\d+(?:\.\d+)?) mm', s)
        th, ts, al = map(float, m.groups())
        return [th + ts + al]

    elif key == 'md1-tolerances|e3':
        m = re.search(r'limits (\d+(?:\.\d+)?) and \$\d+(?:\.\d+)? \+ (\d+(?:\.\d+)?)\$ mm\. The shaft must give a minimum interference of (\d+(?:\.\d+)?) mm with a shaft tolerance of (\d+(?:\.\d+)?) mm', s)
        B, th, mi, ts = map(float, m.groups())
        sl = B + th + mi
        su = sl + ts
        im = su - B
        return [sl, su, im]

    elif key == 'md1-tolerances|e4':
        m = re.search(r'interference of (\d+(?:\.\d+)?) mm at a fit diameter of (\d+(?:\.\d+)?) mm\. In service both run (\d+(?:\.\d+)?) °C hotter', s)
        i, d, dT = map(float, m.groups())
        return [i + (18.0 - 11.7) * 1e-6 * d * dT]

    elif key == 'md1-tolerances|d1':
        m = re.search(r'onto a (\d+(?:\.\d+)?) mm shaft\. The bore is machined (\d+(?:\.\d+)?) mm smaller than the shaft\. \$\\alpha = (\d+(?:\.\d+)?) \\times 10\^\{-6\}\$ /°C and the shop is at (\d+(?:\.\d+)?) °C', s)
        B, i, alpha_e6, T0 = map(float, m.groups())
        return (B, i, alpha_e6 * 1e-6, T0)

    elif key == 'md1-tolerances|d2':
        m = re.search(r'thicknesses \$(\d+(?:\.\d+)?) \\pm (\d+(?:\.\d+)?)\$, \$(\d+(?:\.\d+)?) \\pm (\d+(?:\.\d+)?)\$ and \$(\d+(?:\.\d+)?) \\pm (\d+(?:\.\d+)?)\$ mm are stacked in a slot machined to \$(\d+(?:\.\d+)?) \\pm (\d+(?:\.\d+)?)\$ mm', s)
        a, ta, b, tb, c, tc, slot, ts = map(float, m.groups())
        g = slot - (a + b + c)
        tol = ts + ta + tb + tc
        return [g + tol, g - tol]

    elif key == 'md1-tolerances|x1':
        m = re.search(r'basic size of (\d+(?:\.\d+)?) mm: the hole tolerance is (\d+(?:\.\d+)?) mm, the upper deviation of the shaft is \$-(\d+(?:\.\d+)?)\$ mm and the shaft tolerance is (\d+(?:\.\d+)?) mm', s)
        B, th, es, ts = map(float, m.groups())
        return (B, th, es, ts)

    elif key == 'md1-tolerances|TO1':
        m = re.search(r'Hole: (\d+(?:\.\d+)?) to (\d+(?:\.\d+)?) mm\. Shaft: (\d+(?:\.\d+)?) to (\d+(?:\.\d+)?) mm', s)
        HL, HU, SL, SU = map(float, m.groups())
        return [HU - SL, HL - SU]

    elif key == 'md1-tolerances|TO2':
        m = re.search(r'Hole: (\d+(?:\.\d+)?) to (\d+(?:\.\d+)?) mm\. Shaft: (\d+(?:\.\d+)?) to (\d+(?:\.\d+)?) mm', s)
        HL, HU, SL, SU = map(float, m.groups())
        return [SU - HL, SL - HU]

    elif key == 'md1-tolerances|TO3':
        m = re.search(r'Hole: (\d+(?:\.\d+)?) to (\d+(?:\.\d+)?) mm\. Shaft: (\d+(?:\.\d+)?) to (\d+(?:\.\d+)?) mm', s)
        HL, HU, SL, SU = map(float, m.groups())
        return [HU - SL, SU - HL]

    elif key == 'md1-tolerances|TO4':
        m = re.search(r'(\d+) plates, each \$(\d+(?:\.\d+)?) \\pm (\d+(?:\.\d+)?)\$ mm thick', s)
        n, t, tol = map(float, m.groups())
        return [n * (t + tol), n * (t - tol)]

    elif key == 'md1-tolerances|TO5':
        m = re.search(r'fit diameter of (\d+(?:\.\d+)?) mm\..*warms from (\d+(?:\.\d+)?) °C to (\d+(?:\.\d+)?) °C', s)
        d, T0, Top = map(float, m.groups())
        return [(23.0 - 12.0) * 1e-6 * d * (Top - T0)]

    raise ValueError(f'Unhandled key {key}')


mismatches = 0
for idx, item in enumerate(ITEMS):
    key = item['key']
    d300 = item.get('distinct300')
    draw_statuses = []
    my_vals_all = []
    app_vals_all = []
    for d_idx, draw in enumerate(item['draws']):
        stem = draw['stem']
        parts = draw['parts']
        app_ans = [a for p in parts for a in p['answers']]
        if key == 'md1-tolerances|d1':
            B, i, alpha, T0 = solve_item(key, stem)
            mc = re.search(r'with (\d+(?:\.\d+)?) mm of clearance', parts[0]['ask'])
            c = float(mc.group(1))
            my_vals = [T0 + (i + c) / (alpha * B)]
        elif key == 'md1-tolerances|x1':
            B, th, es, ts = solve_item(key, stem)
            mdT = re.search(r'warms by (\d+(?:\.\d+)?) °C', parts[3]['ask'])
            dT = float(mdT.group(1))
            hu = B + th
            su = B - es
            sl = su - ts
            cmax = hu - sl
            cmin = B - su
            cmin_warm = cmin + (23.0 - 11.7) * 1e-6 * B * dT
            my_vals = [B, hu, su, sl, cmax, cmin, cmin_warm]
        else:
            my_vals = solve_item(key, stem)

        assert len(my_vals) == len(app_ans), f'{key} draw {d_idx}: len {len(my_vals)} vs {len(app_ans)}'
        ok_draw = True
        for mv, aa in zip(my_vals, app_ans):
            if not check_tol(mv, aa['value'], aa.get('tol')):
                ok_draw = False
        draw_statuses.append(ok_draw)
        my_vals_all.append([round(x, 4) for x in my_vals])
        app_vals_all.append([aa['value'] for aa in app_ans])

    all_ok = all(draw_statuses)
    if not all_ok:
        mismatches += 1
    status = 'OK' if all_ok else 'MISMATCH'
    flag = f' [distinct300={d300}]' if d300 is not None and d300 < 10 else ''
    print(f'[{idx:02d}] {key}: my={my_vals_all} | app={app_vals_all} | {status}{flag}')

print(f'\nTotal checked: {len(ITEMS)}, Arithmetic mismatches: {mismatches}')
