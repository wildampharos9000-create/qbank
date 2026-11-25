import json
import math
import re
from pathlib import Path

# Standard physical constants (first principles)
G_SI = 9.80665          # m/s^2
G_US = 32.174           # ft/s^2
J_BTU = 778.169         # ft*lbf / Btu
HP_FTLBF_S = 550.0      # ft*lbf / s per hp
HP_KW = 0.745699872     # kW per hp
BTU_H_PER_KW = 3412.141633  # Btu/h per kW
ATM_PA = 101325.0       # Pa
ATM_PSI = 14.6959488    # psi
PSI_PA = 6894.75729     # Pa per psi
INHG_PSI = ATM_PSI / 29.9212598  # psi per inHg (0 C)
GAL_PER_FT3 = 1728.0 / 231.0     # 7.48051948 US gal / ft^3
LBM_PER_KG = 1.0 / 0.45359237    # 2.20462262 lbm / kg
KG_PER_LBM = 0.45359237
M_PER_FT = 0.3048
MI_PER_KM = 1.0 / 1.609344
KM_PER_MI = 1.609344
L_PER_GAL = 3.785411784
R_BAR_US = 1545.349     # ft*lbf / (lbmol * R)
WATER_DENS_US = 62.4    # lbm/ft^3 (standard cold water textbook value)
INWC_PA = 249.08891     # Pa per in H2O (4 C)

def nums(s):
    return [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?(?:e[+-]?\d+)?", s, re.I)]

def check_tol(mine, app, tol=None):
    t = 0.01 if tol is None else tol
    if app == 0:
        return abs(mine - app) <= 1e-6
    return abs(mine - app) <= t * abs(app)

def solve_item(key, stem):
    n = nums(stem)
    if key == "units-machine-design|d3":
        # wire d in, mean coil D in, n active coils, carries F lbf, G = 11.5 x 10^6 psi
        d, D, nc, F = n[0], n[1], n[2], n[3]
        G = 11.5e6
        delta = 8 * F * (D ** 3) * nc / (G * (d ** 4))
        k = F / delta
        return [delta, k]
    elif key == "units-machine-design|x1":
        # hp, N rpm, D in pulley, r times, ss psi, w in, sk psi
        hp, N, D, r, ss, w, sk = n[0], n[1], n[2], n[3], n[4], n[5], n[6]
        T_in = hp * HP_FTLBF_S * 60.0 * 12.0 / (2.0 * math.pi * N)
        T_nm = T_in * 4.4482216152605 * 0.0254
        V = math.pi * D * N / 12.0
        Fe = hp * 33000.0 / V
        F2 = Fe / (r - 1.0)
        F1 = r * F2
        d = (16.0 * T_in / (math.pi * ss)) ** (1.0 / 3.0)
        L = 2.0 * T_in / (w * d * sk)
        return [T_in, T_nm, V, Fe, F1, F2, d, L]
    elif key == "units-pressure|e1":
        pg, b = n[0], n[1]
        return [pg + b * INHG_PSI]
    elif key == "units-pressure|e2":
        v, b = n[0], n[1]
        return [(b - v) * INHG_PSI]
    elif key == "units-pressure|e3":
        sg, h = n[0], n[1]
        return [sg * WATER_DENS_US * h / 144.0]
    elif key == "units-pressure|e4":
        pg_kgf, patm_kpa = n[0], n[1]
        p_kpa = pg_kgf * (G_SI * 10.0) + patm_kpa
        p_psia = p_kpa * 1000.0 / PSI_PA
        return [p_kpa, p_psia]
    elif key == "units-pressure|e5":
        dp = n[0]
        return [dp * 144.0 / WATER_DENS_US]
    elif key == "units-pressure|e6":
        h = n[0]
        psf = (h / 12.0) * WATER_DENS_US
        pa = h * INWC_PA
        return [psf, pa]
    elif key == "units-pressure|a1":
        sg, h = n[0], n[1]
        return [(sg - 1.0) * WATER_DENS_US * (h / 12.0) / 144.0]
    elif key == "units-pressure|a2":
        ps_vac, pd = n[0], n[1]
        dp = pd + ps_vac * INHG_PSI
        H = dp * 144.0 / WATER_DENS_US
        return [dp, H]
    elif key == "units-pressure|a3":
        pg_kpa, b_mm = n[0], n[1]
        patm_kpa = (b_mm / 760.0) * (ATM_PA / 1000.0)
        p_psia = (pg_kpa + patm_kpa) * 1000.0 / PSI_PA
        return [p_psia]
    elif key == "units-pressure|a4":
        h, sg = n[0], n[1]
        p_psia = ATM_PSI + WATER_DENS_US * sg * h / 144.0
        p_atm = p_psia / ATM_PSI
        return [p_psia, p_atm]
    elif key == "units-pressure|a5":
        Q, dp, eta = n[0], n[1], n[2]
        whp = Q * (231.0 / 1728.0) * (dp * 144.0) / 33000.0
        bhp = whp / (eta / 100.0)
        return [bhp]
    elif key == "units-pressure|d1":
        F, d1, d2 = n[0], n[1], n[2]
        p = F / (math.pi / 4.0 * d1 ** 2)
        W_tons = p * (math.pi / 4.0 * d2 ** 2) / 2000.0
        return [p, W_tons]
    elif key == "units-pressure|d2":
        b1, b2, rho = n[0], n[1], n[2]
        dp_psf = (b1 - b2) * INHG_PSI * 144.0
        z = dp_psf / rho
        return [z]
    elif key == "units-pressure|d3":
        sg_hg, sg_oil, h, y = n[0], n[1], n[2], n[3]
        p = (sg_hg * h - sg_oil * y) * WATER_DENS_US / (12.0 * 144.0)
        return [p]
    elif key == "units-pressure|x1":
        rho, vac, Q, pd, b, eta = n[0], n[1], n[2], n[3], n[4], n[5]
        p1 = (b - vac) * INHG_PSI
        p2 = pd + b * INHG_PSI
        dp = p2 - p1
        H = dp * 144.0 / rho
        whp = Q * (231.0 / 1728.0) * (dp * 144.0) / 33000.0
        bhp = whp / (eta / 100.0)
        kw = bhp * HP_KW
        return [p1, p2, dp, H, whp, bhp, kw]
    elif key == "units-temperature|e1":
        tc = n[0]
        return [(tc + 273.15) * 1.8]
    elif key == "units-temperature|e2":
        dc = n[0]
        return [1.8 * dc]
    elif key == "units-temperature|e3":
        tf = n[0]
        return [(tf + 459.67) / 1.8]
    elif key == "units-temperature|e4":
        k = n[0]
        tc = 32.0 / (k - 1.8)
        return [k * tc]
    elif key == "units-temperature|e5":
        tk = n[0]
        return [1.8 * tk - 459.67]
    elif key == "units-temperature|a1":
        t1, p1, t2, patm = n[0], n[1], n[2], n[3]
        p2 = (p1 + patm) * (t2 + 459.67) / (t1 + 459.67) - patm
        return [p2]
    elif key == "units-temperature|a2":
        th, tl = n[0], n[1]
        eta = (1.0 - (tl + 459.67) / (th + 459.67)) * 100.0
        return [eta]
    elif key == "units-temperature|a3":
        a, b = n[0], n[1]
        # ask has tf, so pass stem+ask? Let's handle in caller
        return None
    elif key == "units-temperature|a4":
        tl, th = n[0], n[1]
        cop = (tl + 459.67) / (th - tl)
        hp_ton = (12000.0 / 60.0) / ((BTU_H_PER_KW / 60.0 * HP_KW) * cop)
        return [cop, hp_ton]
    elif key == "units-temperature|d1":
        V1, p1, t1, p2, t2 = n[0], n[1], n[2], n[3], n[4]
        return [V1 * (p1 / p2) * (t2 + 459.67) / (t1 + 459.67)]
    elif key == "units-temperature|d2":
        p1, t1, t2, dv, patm = n[0], n[1], n[2], n[3], n[4]
        p2 = (p1 + patm) * ((t2 + 273.15) / (t1 + 273.15)) / (1.0 + dv / 100.0) - patm
        return [p2]
    elif key == "units-temperature|x1":
        m, cp, c1, c2, g1, g2 = n[0], n[1], n[2], n[3], n[4], n[5]
        t1 = 1.8 * c1 + 32.0
        t2 = 1.8 * c2 + 32.0
        Q_btumin = m * cp * (t2 - t1)
        Q_kw = Q_btumin * 60.0 / BTU_H_PER_KW
        dt1 = g1 - t2
        dt2 = g2 - t1
        lmtd_f = (dt1 - dt2) / math.log(dt1 / dt2)
        lmtd_k = lmtd_f / 1.8
        return [t1, t2, Q_btumin, Q_kw, lmtd_f, lmtd_k]
    elif key == "units-thermal|e1":
        p, t = n[0], n[1]
        R_air = R_BAR_US / 28.9647
        return [p * 144.0 / (R_air * (t + 459.67))]
    elif key == "units-thermal|e2":
        M = n[0]
        R = R_BAR_US / M
        R_btu = R / J_BTU
        return [R, R_btu]
    elif key == "units-thermal|e3":
        V, p, t, patm = n[0], n[1], n[2], n[3]
        R_air = R_BAR_US / 28.9647
        return [(p + patm) * 144.0 * V / (R_air * (t + 459.67))]
    elif key == "units-thermal|e4":
        k_in = n[0]
        # 1 Btu*in/(h*ft^2*F) = (1/12) Btu/(h*ft*F)
        # 1 Btu/(h*ft*F) = (1055.05585 / 3600) / (0.3048 * 5/9) W/(m*K) = 1.73073467 W/(m*K)
        conv = (1055.05585262 / 3600.0) / (M_PER_FT * (5.0 / 9.0))
        return [(k_in / 12.0) * conv]
    elif key == "units-thermal|e5":
        cp, R = n[0], n[1]
        cv = cp - R / J_BTU
        k = cp / cv
        return [cv, k]
    elif key == "units-thermal|a1":
        L_in, k, t1, t2, A = n[0], n[1], n[2], n[3], n[4]
        Q_btuh = k * A * (t1 - t2) / (L_in / 12.0)
        Q_kw = Q_btuh / BTU_H_PER_KW
        return [Q_btuh, Q_kw]
    elif key == "units-thermal|a2":
        m, p, t = n[0], n[1], n[2]
        R_air = R_BAR_US / 28.9647
        return [m * R_air * (t + 459.67) / (p * 144.0)]
    elif key == "units-thermal|a3":
        U_si, A_ft2, dt_f = n[0], n[1], n[2]
        # 1 Btu/(h*ft^2*F) = 5.67826334 W/(m^2*K)
        conv = (1055.05585262 / 3600.0) / ((M_PER_FT ** 2) * (5.0 / 9.0))
        U_us = U_si / conv
        return [U_us * A_ft2 * dt_f]
    elif key == "units-thermal|a4":
        cp_vis, sg = n[0], n[1]
        mu_pas = cp_vis * 1e-3
        rho_kgm3 = sg * 1000.0
        nu_m2s = mu_pas / rho_kgm3
        nu_ft2s = nu_m2s / (M_PER_FT ** 2)
        return [nu_ft2s * 1e4]
    elif key == "units-thermal|a5":
        V, M, p, t = n[0], n[1], n[2], n[3]
        n_mol = (p * 144.0 * V) / (R_BAR_US * (t + 459.67))
        m = M * n_mol
        return [m, n_mol]
    elif key == "units-thermal|d1":
        m, p1, t1, k, p2 = n[0], n[1], n[2], n[3], n[4]
        T1 = t1 + 459.67
        T2 = T1 * (p2 / p1) ** ((k - 1.0) / k)
        t2 = T2 - 459.67
        cp = 0.24
        P_hp = m * cp * (T2 - T1) * J_BTU / (HP_FTLBF_S * 60.0)
        return [t2, P_hp]
    elif key == "units-thermal|d2":
        # Water at 60 F (rho = 62.4, mu = 2.36e-5) flows at V ft/s in d in
        rho, V, d = n[1], n[5], n[6]
        mu = n[2] * (n[3] ** n[4])
        re = rho * V * (d / 12.0) / (mu * G_US)
        return [re / 1000.0]
    elif key == "units-thermal|d3":
        L1, k1, L2, k2, t1, t2 = n[0], n[1], n[2], n[3], n[4], n[5]
        R = (L1 / 12.0) / k1 + (L2 / 12.0) / k2
        q_us = (t1 - t2) / R
        conv = (1055.05585262 / 3600.0) / (M_PER_FT ** 2)
        q_si = q_us * conv
        return [q_us, q_si]
    elif key == "units-thermal|x1":
        V, p1, t1, p2, t2, patm = n[0], n[1], n[2], n[3], n[4], n[5]
        R_air = R_BAR_US / 28.9647
        m1 = (p1 + patm) * 144.0 * V / (R_air * (t1 + 459.67))
        m2 = (p2 + patm) * 144.0 * V / (R_air * (t2 + 459.67))
        dm = m2 - m1
        v_fa = dm * R_air * (68.0 + 459.67) / (patm * 144.0)
        cv = 0.1715
        Q = m2 * cv * (t2 - t1)
        p3 = (p2 + patm) * (t1 + 459.67) / (t2 + 459.67) - patm
        return [m1, m2, dm, v_fa, Q, p3]
    elif key == "units-volume-flow|e1":
        L, W, h = n[0], n[1], n[2]
        return [L * W * (h / 12.0) * GAL_PER_FT3]
    elif key == "units-volume-flow|e2":
        V_gal, sg = n[0], n[1]
        return [(V_gal / GAL_PER_FT3) * WATER_DENS_US * sg]
    elif key == "units-volume-flow|e3":
        a, b, Q = n[0], n[1], n[2]
        return [Q / (a * b / 144.0)]
    elif key == "units-volume-flow|e4":
        Q_gpm = n[0]
        q_ls = Q_gpm * L_PER_GAL / 60.0
        q_m3h = q_ls * 3.6
        return [q_ls, q_m3h]
    elif key == "units-volume-flow|e5":
        d, L_ft, w_in3 = n[0], n[1], n[2]
        vol = math.pi / 4.0 * (d ** 2) * (L_ft * 12.0)
        return [vol * w_in3 * KG_PER_LBM]
    elif key == "units-volume-flow|e6":
        api = n[0]
        sg = 141.5 / (api + 131.5)
        dens = sg * WATER_DENS_US / GAL_PER_FT3
        return [sg, dens]
    elif key == "units-volume-flow|a1":
        Q_gpm, d_in = n[0], n[1]
        Q_cfs = Q_gpm / (GAL_PER_FT3 * 60.0)
        A = math.pi / 4.0 * ((d_in / 12.0) ** 2)
        return [Q_cfs / A]
    elif key == "units-volume-flow|a2":
        tpd = n[0]
        return [tpd * 1000.0 * LBM_PER_KG / 24.0]
    elif key == "units-volume-flow|a3":
        Q_cfm, rho = n[0], n[1]
        return [Q_cfm * rho * KG_PER_LBM / 60.0]
    elif key == "units-volume-flow|a4":
        sg, V, d_in = n[0], n[1], n[2]
        A = math.pi / 4.0 * ((d_in / 12.0) ** 2)
        return [sg * WATER_DENS_US * A * V * 3600.0]
    elif key == "units-volume-flow|a5":
        D_in, N = n[0], n[1]
        V_fpm = math.pi * D_in * N / 12.0
        V_ms = V_fpm * M_PER_FT / 60.0
        return [V_fpm, V_ms]
    elif key == "units-volume-flow|d1":
        D, H, sg, Q_gpm = n[0], n[1], n[2], n[3]
        V_ft3 = math.pi / 4.0 * (D ** 2) * H
        t_h = (V_ft3 * GAL_PER_FT3) / (Q_gpm * 60.0)
        m_tons = V_ft3 * WATER_DENS_US * sg / 2000.0
        return [t_h, m_tons]
    elif key == "units-volume-flow|d2":
        mpg = n[0]
        kml = mpg * KM_PER_MI / L_PER_GAL
        l100 = 100.0 / kml
        return [kml, l100]
    elif key == "units-volume-flow|d3":
        Q_gpm, pc = n[0], n[1]
        q_makeup_gpm = Q_gpm * (pc / 100.0)
        m_lbm_day = (q_makeup_gpm / GAL_PER_FT3) * WATER_DENS_US * 1440.0
        m_t_day = m_lbm_day * KG_PER_LBM / 1000.0
        return [m_t_day]
    elif key == "units-volume-flow|x1":
        sg, bpd, d_in, Dt, Ht = n[0], n[1], n[2], n[3], n[4]
        gpm = bpd * 42.0 / 1440.0
        cfs = gpm / (GAL_PER_FT3 * 60.0)
        A = math.pi / 4.0 * ((d_in / 12.0) ** 2)
        V_fps = cfs / A
        V_ms = V_fps * M_PER_FT
        m_lbmh = cfs * 3600.0 * WATER_DENS_US * sg
        m_kgs = m_lbmh * KG_PER_LBM / 3600.0
        V_tank_bbl = math.pi / 4.0 * (Dt ** 2) * Ht * GAL_PER_FT3 / 42.0
        tf = V_tank_bbl / (bpd / 24.0)
        return [gpm, cfs, V_fps, V_ms, m_lbmh, m_kgs, tf]
    raise ValueError(f"Unknown key: {key}")

def main():
    p = Path(__file__).parent / "items.json"
    items = json.loads(p.read_text(encoding="utf-8"))
    ok_count = 0
    mismatch_count = 0
    for it in items:
        key = it["key"]
        all_ok = True
        mine_all = []
        app_all = []
        mismatches = []
        for j, d in enumerate(it["draws"]):
            if key == "units-temperature|a3":
                ns = nums(d["stem"])
                na = nums(d["parts"][0]["ask"])
                a, b, tf = ns[0], ns[1], na[0]
                mine = [a + (b - a) * (tf - 32.0) / 180.0]
            else:
                mine = solve_item(key, d["stem"])
            app_vals = []
            tols = []
            for part in d["parts"]:
                for ans in part["answers"]:
                    app_vals.append(ans["value"])
                    tols.append(ans.get("tol"))
            assert len(mine) == len(app_vals), f"{key} D{j}: len {len(mine)} != {len(app_vals)}"
            mine_all.append([round(x, 4) for x in mine])
            app_all.append(app_vals)
            for k_idx, (m_v, a_v, tol) in enumerate(zip(mine, app_vals, tols)):
                if not check_tol(m_v, a_v, tol):
                    all_ok = False
                    mismatches.append(f"D{j}[{k_idx}]: mine={m_v:.5g} app={a_v:.5g}")
        status = "OK" if all_ok else f"MISMATCH ({'; '.join(mismatches)})"
        if all_ok:
            ok_count += 1
        else:
            mismatch_count += 1
        print(f"{key}: mine={mine_all} | app={app_all} -> {status}")
    print(f"\nSUMMARY: total={len(items)}, OK={ok_count}, MISMATCH={mismatch_count}")

if __name__ == "__main__":
    main()
