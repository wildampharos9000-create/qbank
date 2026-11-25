import json
import math
import re

# Standard physical constants (independent from drillbank calc formulas)
G_STD = 9.80665          # m/s^2
G_ENG = 32.174           # ft/s^2 (and g_c = 32.174 lbm-ft/(lbf-s^2))
BTU_TO_FTLBF = 778.169   # ft-lbf per IT Btu
HP_TO_FTLBF_S = 550.0    # ft-lbf/s per hp
HP_TO_FTLBF_MIN = 33000.0
HP_TO_KW = 0.74569987    # kW per mechanical hp
KWH_TO_BTU = 3412.1416   # IT Btu per kWh
HPH_TO_BTU = 2544.4336   # IT Btu per hp-h
HP_TO_BTU_MIN = HPH_TO_BTU / 60.0  # ~42.4072 Btu/min
TR_TO_BTU_H = 12000.0
TR_TO_BTU_MIN = 200.0
TR_TO_KW = 3.5168528     # kW per ton of refrigeration
BTU_LBM_TO_KJ_KG = 2.326 # exact IT definition
BHP_TO_BTU_H = 33475.0   # boiler hp (34.5 lbm/h * 970.3 Btu/lbm ~ 33475)
BHP_EVAP_LBM_H = 34.5
LBM_PER_GAL_WATER = 8.34
KGF_TO_LBF = 2.2046226
LBF_TO_N = 4.4482216
LBF_FT3_TO_N_M3 = 157.08746
LBF_FT_TO_NM = 1.35581795
MPA_TO_KSI = 0.14503774
LBF_IN_TO_N_MM = 0.17512684
M_TO_FT = 3.2808399
W_M2K_TO_BTU_HFT2F = 0.17611018
GAMMA_WATER_ENG = 62.4   # lbf/ft^3
E_STEEL_PSI = 30e6

def nums(s):
    """Extract all numbers (handling spaces inside thousands like '19 300') from text."""
    # Remove LaTeX $...$ wrappers? Keep numbers, collapse space between digits if 3 digits follow
    s_clean = re.sub(r'(?<=\d)\s+(?=\d{3}\b)', '', s)
    return [float(x) for x in re.findall(r'-?\d+(?:\.\d+)?', s_clean)]

def solve_item(key, draw):
    stem = draw['stem']
    parts = draw['parts']
    n = nums(stem)
    ask0 = parts[0]['ask'] if parts else ''

    # units-dimensions
    if key == 'units-dimensions|e1':
        return [1, -1, -1]
    if key == 'units-dimensions|e2':
        return [1, 2, -3]
    if key == 'units-dimensions|e3':
        return [1, -1, -2]
    if key == 'units-dimensions|e4':
        return [1, 0, -2]
    if key == 'units-dimensions|e5':
        return [1, 2, 0]
    if key == 'units-dimensions|a1':
        return [1, 1, -3, -1]
    if key == 'units-dimensions|a2':
        return [1, 2, 2]
    if key == 'units-dimensions|a3':
        return [1, 3, 5]
    if key == 'units-dimensions|a4':
        return [0.5, -0.5]
    if key == 'units-dimensions|d1':
        return [M_TO_FT ** (1.0 / 3.0)]
    if key == 'units-dimensions|d2':
        # stem: h = c * dT^0.25 W/m2K -> C' * dT^0.25 Btu/h ft2 F
        c = n[0]
        return [c * W_M2K_TO_BTU_HFT2F / (1.8 ** 0.25)]
    if key == 'units-dimensions|d3':
        return [0.5, -0.5, -0.5]

    # units-energy
    if key == 'units-energy|e1':
        q = n[0]
        return [q / HP_TO_BTU_MIN]
    if key == 'units-energy|e2':
        eta = n[0] / 100.0
        return [KWH_TO_BTU / eta]
    if key == 'units-energy|e3':
        hr = n[0]
        return [KWH_TO_BTU / hr * 100.0]
    if key == 'units-energy|e4':
        tr = n[0]
        return [tr * TR_TO_KW, tr * TR_TO_BTU_MIN]
    if key == 'units-energy|e5':
        hhv = n[0]
        return [hhv * BTU_LBM_TO_KJ_KG]
    if key == 'units-energy|e6':
        hp, eta, v = n[0], n[1] / 100.0, n[2]
        return [hp * eta * HP_TO_FTLBF_MIN / v]
    if key == 'units-energy|a1':
        gal, t1, t2 = n[0], n[1], n[2]
        q_btu = gal * LBM_PER_GAL_WATER * 1.0 * (t2 - t1)
        return [q_btu / KWH_TO_BTU]
    if key == 'units-energy|a2':
        bhp, mf, hv = n[0], n[1], n[2]
        return [bhp * HPH_TO_BTU / (mf * hv) * 100.0]
    if key == 'units-energy|a3':
        kw, eta, rpm = n[0], n[1] / 100.0, n[2]
        p_hp = kw * eta / HP_TO_KW
        t_lbfft = (p_hp * HP_TO_FTLBF_MIN) / (2.0 * math.pi * rpm)
        return [p_hp, t_lbfft]
    if key == 'units-energy|a4':
        tr, hp = n[0], n[1]
        return [(tr * TR_TO_BTU_MIN) / (hp * HP_TO_BTU_MIN)]
    if key == 'units-energy|a5':
        bhp = n[0]
        return [bhp * BHP_TO_BTU_H / KWH_TO_BTU, bhp * BHP_EVAP_LBM_H]
    if key == 'units-energy|a6':
        t1, t2, gpm = n[0], n[1], n[2]
        q_btuh = gpm * LBM_PER_GAL_WATER * 60.0 * 1.0 * (t2 - t1)
        return [q_btuh / TR_TO_BTU_H]
    if key == 'units-energy|d1':
        galh, lbmgal, hv, kw = n[0], n[1], n[2], n[3]
        hr = (galh * lbmgal * hv) / kw
        eta = KWH_TO_BTU / hr * 100.0
        return [hr, eta]
    if key == 'units-energy|d2':
        h, q, eta = n[0], n[1], n[2] / 100.0
        pw = GAMMA_WATER_ENG * q * h / HP_TO_FTLBF_S
        pe = pw * HP_TO_KW * eta / 1000.0
        return [pw, pe]
    if key == 'units-energy|d3':
        t, rpm, bsfc, hv = n[0], n[1], n[2], n[3]
        bhp = (2.0 * math.pi * rpm * t) / HP_TO_FTLBF_MIN
        mf = bsfc * bhp
        eta_b = HPH_TO_BTU / (bsfc * hv) * 100.0
        return [bhp, mf, eta_b]
    if key == 'units-energy|d4':
        ms, dh = n[0], n[1]
        return [ms * dh / BHP_TO_BTU_H, dh / 970.3]
    if key == 'units-energy|x1':
        mc_tpd, hv, mw, eb, fc, dt = n[0], n[1], n[2], n[3] / 100.0, n[4] / 100.0, n[5]
        qin_btuh = mc_tpd * 2000.0 / 24.0 * hv
        qin_mm = qin_btuh / 1e6
        hr = qin_btuh / (mw * 1000.0)
        eta = KWH_TO_BTU / hr * 100.0
        qs_btuh = eb * qin_btuh
        qs_mm = qs_btuh / 1e6
        bhp = qs_btuh / BHP_TO_BTU_H
        qc_btuh = fc * qs_btuh
        gpm = qc_btuh / (500.0 * dt)
        return [qin_mm, hr, eta, qs_mm, bhp, gpm]

    # units-gc
    if key == 'units-gc|e1':
        m, a = n[0], n[1]
        return [m * a / G_ENG]
    if key == 'units-gc|e2':
        w, g = n[0], n[1]
        return [w * G_ENG / g]
    if key == 'units-gc|e3':
        ms, v = n[0], n[1]
        return [0.5 * ms * v**2]
    if key == 'units-gc|e4':
        m, z, g = n[0], n[1], n[2]
        return [m * g * z / G_ENG / BTU_TO_FTLBF]
    if key == 'units-gc|e5':
        f, a = n[0], n[1]
        return [f * G_ENG / a]
    if key == 'units-gc|e6':
        f = n[0]
        return [f * KGF_TO_LBF]
    if key == 'units-gc|a1':
        m, v = n[0], n[1]
        return [0.5 * m * v**2 / G_ENG / BTU_TO_FTLBF]
    if key == 'units-gc|a2':
        m, g = n[0], n[1]
        return [m * g / LBF_TO_N]
    if key == 'units-gc|a3':
        rho, g = n[0], n[1]
        gamma_eng = rho * g / G_ENG
        gamma_si = gamma_eng * LBF_FT3_TO_N_M3
        return [gamma_eng, gamma_si]
    if key == 'units-gc|a4':
        w, a = n[0], n[1]
        return [w * (1.0 + a / G_ENG)]
    if key == 'units-gc|a5':
        f, w, t = n[0], n[1], n[2]
        a = f * G_ENG / w
        return [a * t]
    if key == 'units-gc|d1':
        m, mph = n[0], n[1]
        v = mph * 5280.0 / 3600.0
        return [0.5 * m * v**2 / G_ENG / BTU_TO_FTLBF]
    if key == 'units-gc|d2':
        r, g = n[0], n[1]
        return [r * G_ENG / g]
    if key == 'units-gc|d3':
        md, v = n[0], n[1]
        f = md * v / G_ENG
        p = 0.5 * md * v**2 / G_ENG / HP_TO_FTLBF_S
        return [f, p]
    if key == 'units-gc|d4':
        w, th_deg, f, mu = n[0], n[1], n[2], n[3]
        th = math.radians(th_deg)
        f_net = f - w * math.sin(th) - mu * w * math.cos(th)
        return [f_net * G_ENG / w]
    if key == 'units-gc|x1':
        m, z, t, g = n[0], n[1], n[2], n[3]
        w = m * g / G_ENG
        wk_ftlbf = w * z
        wk_btu = wk_ftlbf / BTU_TO_FTLBF
        p_hp = wk_ftlbf / t / HP_TO_FTLBF_S
        p_kw = p_hp * HP_TO_KW
        v = math.sqrt(2.0 * g * z)
        return [w, wk_ftlbf, wk_btu, p_hp, p_kw, v]

    # units-machine-design
    if key == 'units-machine-design|e1':
        hp, rpm = n[0], n[1]
        return [hp * HP_TO_FTLBF_MIN * 12.0 / (2.0 * math.pi * rpm)]
    if key == 'units-machine-design|e2':
        f, d_in, rpm = n[0], n[1], n[2]
        v_fpm = math.pi * d_in / 12.0 * rpm
        return [f * v_fpm / HP_TO_FTLBF_MIN]
    if key == 'units-machine-design|e3':
        t_lbfft, hp = n[0], n[1]
        return [hp * HP_TO_FTLBF_MIN / (2.0 * math.pi * t_lbfft)]
    if key == 'units-machine-design|e4':
        d_in, f = n[0], n[1]
        return [0.20 * f * d_in / 12.0]
    if key == 'units-machine-design|e5':
        sy_mpa, fs = n[0], n[1]
        return [(sy_mpa / fs) * MPA_TO_KSI]
    if key == 'units-machine-design|e6':
        x_in, f_lbf = n[0], n[1]
        return [(f_lbf / x_in) * LBF_IN_TO_N_MM]
    if key == 'units-machine-design|a1':
        hp, rpm, ss_ksi = n[0], n[1], n[2]
        t_lbfin = hp * HP_TO_FTLBF_MIN * 12.0 / (2.0 * math.pi * rpm)
        d = (16.0 * t_lbfin / (math.pi * ss_ksi * 1000.0)) ** (1.0 / 3.0)
        return [d]
    if key == 'units-machine-design|a2':
        d_in, l_ft, p_kips = n[0], n[1], n[2]
        area = math.pi * d_in**2 / 4.0
        sigma_ksi = p_kips / area
        delta_in = (sigma_ksi * 1000.0) * (l_ft * 12.0) / E_STEEL_PSI
        return [sigma_ksi, delta_in]
    if key == 'units-machine-design|a3':
        kw, rpm, d_in = n[0], n[1], n[2]
        hp = kw / HP_TO_KW
        t_lbfin = hp * HP_TO_FTLBF_MIN * 12.0 / (2.0 * math.pi * rpm)
        ft = 2.0 * t_lbfin / d_in
        return [ft]
    if key == 'units-machine-design|a4':
        d_in, t_in, sus_ksi = n[0], n[1], n[2]
        f_kips = math.pi * d_in * t_in * sus_ksi
        return [f_kips / 2.0]
    if key == 'units-machine-design|a5':
        t_nm, rpm = n[0], n[1]
        p_w = t_nm * (2.0 * math.pi * rpm / 60.0)
        return [p_w / (HP_TO_KW * 1000.0)]
    if key == 'units-machine-design|d1':
        do, k, hp, rpm = n[0], n[1], n[2], n[3]
        t_lbfin = hp * HP_TO_FTLBF_MIN * 12.0 / (2.0 * math.pi * rpm)
        ss = 16.0 * t_lbfin / (math.pi * do**3 * (1.0 - k**4))
        return [ss]
    if key == 'units-machine-design|d2':
        d_in, hp, rpm, w_in, ss_psi = n[0], n[1], n[2], n[3], n[4]
        t_lbfin = hp * HP_TO_FTLBF_MIN * 12.0 / (2.0 * math.pi * rpm)
        l_in = 2.0 * t_lbfin / (w_in * d_in * ss_psi)
        return [l_in]

    raise ValueError(f"Unknown key: {key}")

def main():
    path = r'c:\Users\mqrkd\Desktop\ME REVIEW\QBANK\_CONTEXT\cloud-results\drill-recheck\page-1\items.json'
    items = json.load(open(path, encoding='utf-8'))
    ok_count = 0
    mismatch_count = 0
    for item in items:
        key = item['key']
        draw_statuses = []
        ours_all = []
        apps_all = []
        for d_idx, draw in enumerate(item['draws']):
            ours = solve_item(key, draw)
            apps = []
            tols = []
            for p in draw['parts']:
                for a in p['answers']:
                    apps.append(a['value'])
                    tols.append(a.get('tol'))
            assert len(ours) == len(apps), f"{key} draw {d_idx}: len {len(ours)} != {len(apps)}"
            match = True
            for o, ap, tol in zip(ours, apps, tols):
                if tol is not None:
                    # check if tol is relative or absolute; usually relative if <= 0.1 else? Actually default is 1% rel
                    ok = abs(o - ap) <= tol * max(1.0, abs(ap))
                else:
                    if ap == 0:
                        ok = abs(o - ap) < 1e-6
                    else:
                        ok = abs(o - ap) <= 0.01 * abs(ap)
                if not ok:
                    match = False
            draw_statuses.append('OK' if match else 'MISMATCH')
            ours_all.append([round(x, 4) for x in ours])
            apps_all.append(apps)
        overall = 'OK' if all(s == 'OK' for s in draw_statuses) else 'MISMATCH'
        if overall == 'OK':
            ok_count += 1
        else:
            mismatch_count += 1
        print(f"{key:26s} | ours={ours_all} | app={apps_all} | {overall}")
    print(f"\nSummary: {len(items)} checked, {ok_count} OK, {mismatch_count} MISMATCH")

if __name__ == '__main__':
    main()
