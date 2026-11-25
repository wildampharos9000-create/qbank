import json
import math
import re
from pathlib import Path

ITEMS_PATH = Path(__file__).parent / "items.json"


def nums(s):
    """Extract all floats/ints (including +/- signs when attached, or plain numbers) in order."""
    # Avoid catching exponents in LaTeX like 10^{-6} by handling 11.7 \times 10^{-6} if needed,
    # but here we mostly just parse clean decimals.
    return [float(x) for x in re.findall(r"(?<![A-Za-z_^{])-?\d+(?:\.\d+)?", s)]


def solve_item(key, stem):
    """Solve from stem text using first-principles formulas. Returns flat list of answer values matching parts->answers order."""
    # Special handling for scientific notation in stem if any
    s_clean = stem.replace("±", "")
    # Remove LaTeX $...$ wrappers for number extraction where needed, but keep digits
    if key == "md1-fasteners|e1":
        As, P_kN, sy = nums(stem)
        sig_t = (P_kN * 1000.0) / As
        return [sy / sig_t]

    if key == "md1-fasteners|e2":
        (Pi_kN,) = nums(stem)
        # Empirical rule for fluid-tight joint: Pi (N) = 2840 * d (mm)
        return [Pi_kN * 1000.0 / 2840.0]

    if key == "md1-fasteners|e3":
        # "A wrench torque of 320 N·m is applied to a lubricated M20 bolt."
        m = re.search(r"torque of (\d+(?:\.\d+)?)\s*N·m.*M(\d+)", stem)
        T, d = float(m.group(1)), float(m.group(2))
        # T = K * Fi * d, K = 0.15 for lubricated
        Fi_N = T / (0.15 * (d / 1000.0))
        return [Fi_N / 1000.0]

    if key == "md1-fasteners|e4":
        kb, km, P1, P2 = nums(stem)
        K = kb / (kb + km)
        return [P1 + K * P2]

    if key == "md1-fasteners|e5":
        dc, P_kN, n, b = nums(stem)
        return [(P_kN * 1000.0) / (math.pi * dc * b * n)]

    if key == "md1-fasteners|e6":
        st, tau, tau_allow = nums(stem)
        tau_max = math.sqrt((st / 2.0) ** 2 + tau ** 2)
        return [tau_allow / tau_max]

    if key == "md1-fasteners|d1":
        D, n, p, st = nums(stem)
        F_N = p * (math.pi / 4.0) * D ** 2
        return [F_N / (n * st)]

    if key == "md1-fasteners|d2":
        m = re.search(r"M(\d+).*?=\s*(\d+(?:\.\d+)?)\s*mm².*?load of (\d+(?:\.\d+)?)\s*kN.*?constant is (\d+(?:\.\d+)?)", stem)
        d, As, P2_kN, K = float(m.group(1)), float(m.group(2)), float(m.group(3)), float(m.group(4))
        P1_N = 2840.0 * d
        P_N = P1_N + K * (P2_kN * 1000.0)
        return [P_N / As]

    if key == "md1-fasteners|x1":
        m = re.search(
            r"(\d+(?:\.\d+)?)\s*mm bore is held by (\d+)\s*M(\d+)\s*studs \(stress area (\d+(?:\.\d+)?)\s*mm².*?pressure is (\d+(?:\.\d+)?)\s*MPa.*?constant of (\d+(?:\.\d+)?)",
            stem,
        )
        D, n, d, As, p, K = map(float, m.groups())
        P2_N = p * (math.pi / 4.0) * D ** 2 / n
        P1_N = 2840.0 * d
        P_N = P1_N + K * P2_N
        sig_t = P_N / As
        T_Nm = 0.20 * P1_N * (d / 1000.0)
        return [P2_N / 1000.0, P1_N / 1000.0, P_N / 1000.0, sig_t, T_Nm]

    if key == "md1-fasteners|FA1":
        As, s = nums(stem)
        return [s * As / 1000.0]

    if key == "md1-fasteners|FA2":
        (d,) = nums(stem)
        Pi = 2840.0 * d
        return [Pi, 0.20 * Pi * d / 1000.0, 0.15 * Pi * d / 1000.0]

    if key == "md1-fasteners|FA3":
        P_kN, s = nums(stem)
        return [P_kN * 1000.0 / s]

    if key == "md1-fasteners|FA4":
        T_Nm, n, R_mm, tau = nums(stem)
        F_N = (T_Nm * 1000.0) / (R_mm * n)
        d = math.sqrt(4.0 * F_N / (math.pi * tau))
        return [F_N, d]

    if key == "md1-fasteners|FA5":
        P1, ratio, P2 = nums(stem)
        K = 1.0 / (1.0 + ratio)
        return [K, P1 + K * P2]

    if key == "md1-fasteners|FA6":
        st, tau = nums(stem)
        tau_max = math.sqrt((st / 2.0) ** 2 + tau ** 2)
        sig_max = st / 2.0 + tau_max
        return [tau_max, sig_max]

    if key == "md1-fasteners|FA7":
        dv, p, r, s_allow = nums(stem)
        F = p * (math.pi / 4.0) * dv ** 2
        W = F / r
        P = F - W
        As = P / s_allow
        return [F, W, P, As]

    if key == "md1-intro|e1":
        F_kN, sy, n = nums(stem)
        sw = sy / n
        return [math.sqrt(4.0 * F_kN * 1000.0 / (math.pi * sw))]

    if key == "md1-intro|e2":
        L_m, d_mm, dl_mm, E_GPa = nums(stem)
        E_MPa = E_GPa * 1000.0
        F_N = dl_mm * (math.pi / 4.0 * d_mm ** 2) * E_MPa / (L_m * 1000.0)
        return [F_N / 1000.0]

    if key == "md1-intro|e3":
        d, t, sb = nums(stem)
        return [sb * d * t / 1000.0]

    if key == "md1-intro|e4":
        m = re.search(r"at (\d+(?:\.\d+)?)\s*°C.*?(\d+(?:\.\d+)?)\s*\$?\s*GPa.*?(\d+(?:\.\d+)?)\s*\\times 10\^\{-6\}.*?heated to (\d+(?:\.\d+)?)\s*°C", stem)
        t1, E_GPa, alpha_e6, t2 = map(float, m.groups())
        return [E_GPa * 1000.0 * (alpha_e6 * 1e-6) * (t2 - t1)]

    if key == "md1-intro|e5":
        d, tau = nums(stem)
        return [tau * math.pi * d ** 3 / 16.0 / 1000.0]

    if key == "md1-intro|e6":
        E, nu = nums(stem)
        G = E / (2.0 * (1.0 + nu))
        K = E / (3.0 * (1.0 - 2.0 * nu))
        return [G, K]

    if key == "md1-intro|e7":
        sy, E_GPa = nums(stem)
        # Ur = sy^2 / (2E); in MPa^2 / MPa = MJ/m^3 -> *1000 for kJ/m^3
        return [(sy ** 2 / (2.0 * E_GPa * 1000.0)) * 1000.0]

    if key == "md1-intro|d1":
        L_m, T_Nm, tau, th_deg, G_GPa = nums(stem)
        d1 = (16.0 * T_Nm * 1000.0 / (math.pi * tau)) ** (1.0 / 3.0)
        th_rad = math.radians(th_deg)
        d2 = (32.0 * T_Nm * 1000.0 * L_m * 1000.0 / (math.pi * G_GPa * 1000.0 * th_rad)) ** 0.25
        return [max(d1, d2)]

    if key == "md1-intro|d2":
        ds, Ls, da, La, P_kN, Es_GPa, Ea_GPa = nums(stem)
        P_N = P_kN * 1000.0
        As = math.pi / 4.0 * ds ** 2
        Aa = math.pi / 4.0 * da ** 2
        return [P_N * (Ls / (As * Es_GPa * 1000.0) + La / (Aa * Ea_GPa * 1000.0))]

    if key == "md1-intro|d3":
        t, tu, sc = nums(stem)
        return [4.0 * t * tu / sc]

    if key == "md1-intro|x1":
        L_m, P_kN, sy, n, tau, sb, E_GPa = nums(stem)
        sw = sy / n
        dr = math.sqrt(4.0 * P_kN * 1000.0 / (math.pi * sw))
        dp = math.sqrt(2.0 * P_kN * 1000.0 / (math.pi * tau))
        t = P_kN * 1000.0 / (sb * dp)
        e = sw * (L_m * 1000.0) / (E_GPa * 1000.0)
        return [sw, dr, dp, t, e]

    if key == "md1-intro|IN1":
        d, t, tau = nums(stem)
        F_N = tau * math.pi * d * t
        sc = F_N / (math.pi / 4.0 * d ** 2)
        return [F_N / 1000.0, sc]

    if key == "md1-intro|IN2":
        m = re.search(r"(\d+(?:\.\d+)?)\s*mm bar.*?gap of (\d+(?:\.\d+)?)\s*mm.*?(\d+(?:\.\d+)?)\s*\$?\s*GPa.*?(\d+(?:\.\d+)?)\s*\\times 10\^\{-6\}.*?rises by (\d+(?:\.\d+)?)", stem)
        L, gap, E_GPa, al_e6, dT = map(float, m.groups())
        df = (al_e6 * 1e-6) * L * dT
        bl = df - gap
        sig = (E_GPa * 1000.0) * bl / L
        return [df, sig]

    if key == "md1-intro|IN3":
        K, G = nums(stem)
        E = 9.0 * K * G / (3.0 * K + G)
        nu = E / (2.0 * G) - 1.0
        return [E, nu]

    if key == "md1-intro|IN4":
        ds, Gs, di, Do, Gb, T_Nm = nums(stem)
        Js = math.pi / 32.0 * ds ** 4
        Jb = math.pi / 32.0 * (Do ** 4 - di ** 4)
        ratio = (Js * Gs) / (Jb * Gb)
        Tb = T_Nm / (1.0 + ratio)
        tb = Tb * 1000.0 * (Do / 2.0) / Jb
        return [Tb, tb]

    if key == "md1-intro|IN5":
        sr, ss = nums(s_clean)
        smax = ss + sr
        smin = ss - sr
        sm = (smax + smin) / 2.0
        sa = (smax - smin) / 2.0
        return [smax, smin, sm, sa]

    if key == "md1-intro|IN6":
        W, h, L_m, Ar, E_GPa = nums(stem)
        sst = W / Ar
        dst = W * (L_m * 1000.0) / (Ar * E_GPa * 1000.0)
        f = 1.0 + math.sqrt(1.0 + 2.0 * h / dst)
        return [sst, dst, sst * f]

    if key == "md1-keys|e1":
        w, L, D, ss = nums(stem)
        return [ss * w * L * (D / 2.0) / 1000.0]

    if key == "md1-keys|e2":
        D, T_Nm, h, sc = nums(stem)
        return [4.0 * T_Nm * 1000.0 / (h * sc * D)]

    if key == "md1-keys|e3":
        D, P_kW, N = nums(stem)
        T_Nm = 60.0 * P_kW * 1000.0 / (2.0 * math.pi * N)
        F_N = 2.0 * T_Nm / (D / 1000.0)
        return [F_N / 1000.0]

    if key == "md1-keys|e4":
        n, d1, D1, tb = nums(stem)
        return [n * (math.pi / 4.0) * d1 ** 2 * tb * (D1 / 2.0) / 1000.0]

    if key == "md1-keys|e5":
        w, h, d = nums(stem)
        return [1.0 - 0.2 * (w / d) - 1.1 * (h / d)]

    if key == "md1-keys|d1":
        d, ts, tk = nums(stem)
        return [math.pi * d * ts / (2.0 * tk)]

    if key == "md1-keys|d2":
        P_kW, N, sf, n, D1, tb = nums(stem)
        T_Nm = sf * 60.0 * P_kW * 1000.0 / (2.0 * math.pi * N)
        d1 = math.sqrt(8.0 * T_Nm * 1000.0 / (n * math.pi * tb * D1))
        return [d1]

    if key == "md1-keys|x1":
        P_kW, N, sf, tau_allow, sc_allow, n = nums(stem)[:5] + [nums(stem)[-1]]
        # stem: "... 20 kW at 900 rpm; ... 1.25 times ... 40 MPa in shear, 80 MPa in crushing ... 2d ... 3d ... 0.5d ... d/4, and 3 bolts"
        m = re.search(r"transmitting (\d+(?:\.\d+)?)\s*kW at (\d+(?:\.\d+)?)\s*rpm.*?is (\d+(?:\.\d+)?)\s*times.*?(\d+(?:\.\d+)?)\s*MPa in shear, (\d+(?:\.\d+)?)\s*MPa in crushing.*?and (\d+)\s*bolts", stem)
        P_kW, N, sf, tau_allow, sc_allow, n = map(float, m.groups())
        T_Nm = sf * 60.0 * P_kW * 1000.0 / (2.0 * math.pi * N)
        d = (16.0 * T_Nm * 1000.0 / (math.pi * tau_allow)) ** (1.0 / 3.0)
        D_hub = 2.0 * d
        tau_c = 16.0 * T_Nm * 1000.0 * D_hub / (math.pi * (D_hub ** 4 - d ** 4))
        h = d / 4.0
        L_k = 4.0 * T_Nm * 1000.0 / (h * sc_allow * d)
        D1 = 3.0 * d
        db = math.sqrt(8.0 * T_Nm * 1000.0 / (n * math.pi * tau_allow * D1))
        tf = 0.5 * d
        tau_f = 2.0 * T_Nm * 1000.0 / (math.pi * D_hub ** 2 * tf)
        return [T_Nm, d, tau_c, L_k, db, tau_f]

    if key == "md1-keys|KE1":
        w, t, d, tk, sc, ts = nums(stem)
        T_Nmm = (math.pi / 16.0) * ts * d ** 3
        l_shear = T_Nmm / (w * tk * (d / 2.0))
        l_crush = T_Nmm / ((t / 2.0) * sc * (d / 2.0))
        return [T_Nmm, l_shear, l_crush]

    if key == "md1-keys|KE2":
        D, T_Nm, w, h, L = nums(stem)
        Ss = 2.0 * T_Nm * 1000.0 / (w * L * D)
        Sc = 4.0 * T_Nm * 1000.0 / (h * L * D)
        return [Ss, Sc]

    if key == "md1-keys|KE3":
        w, h, d, tau = nums(stem)
        e = 1.0 - 0.2 * (w / d) - 1.1 * (h / d)
        T_Nm = e * (math.pi / 16.0) * tau * d ** 3 / 1000.0
        return [e, T_Nm]

    if key == "md1-keys|KE4":
        T_Nm, n, D1, tb = nums(stem)
        return [math.sqrt(T_Nm * 1000.0 / (n * (math.pi / 4.0) * tb * (D1 / 2.0)))]

    if key == "md1-keys|KE5":
        D, tf, tc = nums(stem)
        return [math.pi * D ** 2 / 2.0 * tc * tf / 1000.0]

    if key == "md1-keys|KE6":
        P_kW, N, tau = nums(stem)
        T_Nm = 60.0 * P_kW * 1000.0 / (2.0 * math.pi * N)
        d = (16.0 * T_Nm * 1000.0 / (math.pi * tau)) ** (1.0 / 3.0)
        return [T_Nm, d]

    if key == "md1-power-screws|e1":
        n, d, p = nums(stem)
        dm = d - p / 2.0
        L = n * p
        return [math.degrees(math.atan(L / (math.pi * dm)))]

    if key == "md1-power-screws|e2":
        a_deg, mu = nums(stem)
        a = math.radians(a_deg)
        phi = math.atan(mu)
        return [math.tan(a) / math.tan(a + phi) * 100.0]

    if key == "md1-power-screws|e3":
        dm, W_kN, ta, mu = nums(stem)
        P_kN = W_kN * (ta + mu) / (1.0 - mu * ta)
        return [P_kN * (dm / 2.0)]  # kN * mm = N*m

    if key == "md1-power-screws|e4":
        Do, Di, W_kN, mc = nums(stem)
        Rc = (Do + Di) / 4.0
        return [mc * W_kN * Rc]  # kN * mm = N*m

    if key == "md1-power-screws|e5":
        dm, L = nums(stem)
        return [L / (math.pi * dm)]

    raise ValueError(f"Unhandled key: {key}")


def main():
    with open(ITEMS_PATH, encoding="utf-8") as f:
        items = json.load(f)

    ok_count = 0
    mismatch_count = 0
    for item in items:
        key = item["key"]
        item_ok = True
        our_all = []
        app_all = []
        for d in item["draws"]:
            text = d["stem"]
            if key == "md1-intro|e4":
                text = text + " " + d["parts"][0]["ask"]
            ours = solve_item(key, text)
            apps = []
            for p in d["parts"]:
                for a in p["answers"]:
                    apps.append((a["value"], a.get("tol", None)))
            if len(ours) != len(apps):
                item_ok = False
                print(f"{key}: LENGTH MISMATCH {len(ours)} vs {len(apps)}")
                continue
            for ov, (av, tol) in zip(ours, apps):
                rel_tol = tol if tol is not None else 0.01
                denom = abs(av) if abs(av) > 1e-12 else 1.0
                if abs(ov - av) / denom > rel_tol:
                    item_ok = False
                our_all.append(round(ov, 4))
                app_all.append(av)
        status = "OK" if item_ok else "MISMATCH"
        if item_ok:
            ok_count += 1
        else:
            mismatch_count += 1
        print(f"{key}: ours={our_all} | app={app_all} -> {status}")
    print(f"Summary: {len(items)} checked, {ok_count} OK, {mismatch_count} MISMATCH")


if __name__ == "__main__":
    main()
