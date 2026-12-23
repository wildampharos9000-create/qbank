---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Industrial Plant Engineering
topic: "Steam distribution, piping & steam traps"
drill: ipe-energy-maintenance
board-subject: PIPE
tags:
  - industrial-plant-engineering
  - reviewer
  - energy-management
  - plant-maintenance
---

# Industrial Energy Management and Maintenance Engineering - Reviewer

> [!abstract] What this lesson asks for
> - Distinguish ASHRAE audit levels, RA 11285 tiers (CECO/CEM), and ISO 50001 metrics (SEU, EnB, EnPI).
> - Solve energy baselines (EUI, SEC, SPP), pipe warm-up condensate, flash steam recovery, and boiler blowdown recovery.
> - Classify WHR exchangers, size counterflow recuperators by effectiveness and LMTD, and check acid dew-point limits.
> - Match PM, PdM, RCM, and TPM strategies, apply the P-F rule, and compute OEE, MTBF, MTTR, and availability.

Full treatment, derivations and every worked step: [[Industrial Energy Management and Maintenance Engineering]].

## 1. Terms

- **Energy audit (ASHRAE Std 211 / RA 11285):** Survey of energy flows for ECMs. **Level 1** (Walk-Through, $\pm 20\text{--}30\%$): bills, low-cost fixes. **Level 2** (Energy Survey, $\pm 10\text{--}15\%$): end-use breakdown, spot checks, payback. **Level 3** (Investment-Grade, $\pm 5\%$): sub-metering, simulation, vendor bids.
- **RA 11285 Designated Establishments (DEs):** **Type 1** ($500{,}000\text{--}4{,}000{,}000\ \text{kWh}_{\text{eq}}/\text{yr}$): annual reports, audits, **CECO**. **Type 2** ($> 4{,}000{,}000\ \text{kWh}_{\text{eq}}/\text{yr}$): ISO 50001 EnMS, **CEM**.
- **ISO 50001 EnMS:** Plan-Do-Check-Act (PDCA) system tracking **Significant Energy Use (SEU)**, **Energy Baseline (EnB)**, and **Energy Performance Indicator (EnPI)**.

![[ipe-energy-01-audit-levels-iso50001.png|420]]
*ASHRAE Levels 1 to 3 energy audits and ISO 50001 PDCA cycle.*

- **Steam trap:** Valve discharging condensate and air while holding live steam. Failed open wastes steam; failed closed causes waterlogging and water hammer.
- **Flash steam:** Vapor formed when pressurized saturated condensate or blowdown throttles isenthalpically ($h_1 = h_2$) to $P_2 < P_1$.
- **Boiler blowdown:** Purging drum water to cap TDS against foaming, carryover, and scale. Bottom blowdown flushes sludge intermittently; continuous (surface) blowdown feeds a flash tank and makeup-water HX.

![[ipe-energy-02-flash-steam-condensate-loop.png|420]]
*Flash steam, LP condensate return, and continuous blowdown recovery loop.*

- **WHR grades and exchangers:** High ($> 650\ ^\circ\text{C}$), medium ($230\text{--}650\ ^\circ\text{C}$), low ($< 230\ ^\circ\text{C}$). **Recuperator**: static wall, no mixing. **Regenerator**: cyclic matrix or Ljungström wheel ($1\text{--}3\%$ carryover). **Heat pipe**: sealed wicked two-phase tube. **Economizer**: heats feedwater (~$1\%$ fuel saved per $20\ ^\circ\text{C}$ flue drop or $6\ ^\circ\text{C}$ feedwater rise).

![[ipe-energy-03-waste-heat-recovery.png|420]]
*Counterflow recuperator (A), rotating-matrix regenerator (B), and wick heat pipe (C).*

- **Maintenance strategies:** **Breakdown** runs non-critical items to failure; **Preventive (PM)** replaces wear-out parts ($\beta > 1$) on fixed intervals (first step: equipment inventory); **Predictive (PdM)** acts when condition monitoring detects degradation.
- **P-F interval:** Time from Point $P$ (onset) to Point $F$ (functional failure). Detection order: ultrasound ($20\text{--}100\ \text{kHz}$ bearings, leaks, traps), vibration FFT ($1\times$ unbalance, $2\times$ misalignment, ISO 20816-3) and oil analysis (wear metals, TAN), IR thermography (lugs, traps, refractory), then audible noise.

![[ipe-energy-04-pf-interval-pdm-pm.png|420]]
*P-F interval curve showing PdM detection windows versus calendar PM.*

- **RCM:** Seven-question method linking functions, failure modes, consequences, proactive tasks, and default actions. Hidden protective failures (relief valves, standby trips) require scheduled **failure-finding tests**.
- **TPM and Six Big Losses:** Autonomous operator maintenance targeting zero breakdowns, defects, and accidents. Losses: **Availability** (breakdowns, setup), **Performance** (minor stops, reduced speed), **Quality** (startup scrap, defects).
- **CMMS:** Tracks assets, work orders, backlog ($2\text{--}4\ \text{weeks}$), schedule compliance ($> 90\%$), planned ratio ($> 80\%$), and spares: **ABC** (value), **VED** (Vital/Essential/Desirable), **FSN** (Fast/Slow/Non-moving).

![[ipe-energy-05-oee-waterfall.png|420]]
*OEE waterfall across Availability, Performance, and Quality losses.*

## 2. Formulas

### Audits and economics

$$1\ \text{kWh} = 3{,}600\ \text{kJ} = 0.0036\ \text{GJ}, \qquad 1\ \text{toe} = 41.868\ \text{GJ}$$ $$\text{EUI} = \frac{E_{\text{annual}}}{A_{\text{floor}}}, \qquad \text{SEC} = \frac{E_{\text{annual}}}{\text{Production}}, \qquad \text{SPP} = \frac{\text{CAPEX}}{\text{Annual Net Savings}}$$

### Steam warm-up, flash steam, and blowdown

$$m_{\text{cond}} = \frac{m_{\text{pipe}},c_{p,\text{pipe}},(T_{\text{sat}} - T_{\text{init}})}{h_{fg}}, \qquad m_{\text{pipe}} = w_{\text{pipe}} L, \qquad \dot m_{\text{wu}} = \frac{m_{\text{cond}}}{t_{\text{wu}}}$$ $$x = \frac{h_{f1} - h_{f2}}{h_{fg2}}, \qquad \dot m_f = x,\dot m_c, \qquad \dot m_{c2} = (1 - x),\dot m_c$$ $$\dot Q_{\text{flash}} = \dot m_f,(h_{g2} - h_{\text{mu}}), \qquad \dot Q_{\text{cond}} = \dot m_{c2},(h_{f2} - h_{\text{mu}}), \qquad \dot m_{\text{fuel,saved}} = \frac{\dot Q_{\text{flash}}}{\eta_b,\text{HHV}}$$ $$\frac{\dot m_{bd}}{\dot m_{fw}} = \frac{C_{fw}}{C_{\text{max}}}, \qquad \frac{\dot m_{bd}}{\dot m_s} = \frac{C_{fw}}{C_{\text{max}} - C_{fw}}, \qquad \eta_{\text{rec}} = \frac{\dot Q_{\text{flash}} + \dot Q_{\text{HX}}}{\dot m_{bd},(h_{f1} - h_{\text{mu}})}$$ Units: $w_{\text{pipe}}$ ($\text{kg/m}$), $c_{p,\text{pipe}}$ ($\text{kJ/kg}\cdot{}^\circ\text{C}$; handbooks $0.49$, boards often $0.6$), $h$ ($\text{kJ/kg}$ at abs $P$), $C$ ($\text{ppm}$), $\dot Q_{\text{HX}} = (1-x)\dot m_{bd}(h_{f2} - h_{\text{drain}})$. LP coil latent duty: $\dot m_f h_{fg2}$.

### Waste heat recovery

$$\dot Q = \varepsilon,C_{\min},(T_{h,\text{in}} - T_{c,\text{in}}) = C_h,(T_{h,\text{in}} - T_{h,\text{out}}) = C_c,(T_{c,\text{out}} - T_{c,\text{in}}) = U,A,\Delta T_{\text{lm}}$$ $$\Delta T_{\text{lm}} = \frac{\Delta T_1 - \Delta T_2}{\ln(\Delta T_1 / \Delta T_2)}, \qquad \Delta T_1 = T_{h,\text{in}} - T_{c,\text{out}}, \qquad \Delta T_2 = T_{h,\text{out}} - T_{c,\text{in}}$$ Here $C = \dot m c_p$ ($\text{kW/K}$), $C_{\min} = \min(C_h, C_c)$, and $T_{h,\text{out}} > 135\text{--}160\ ^\circ\text{C}$ for oil or coal flue gas.

### Maintenance, OEE, and reliability

$$\Delta t_{\text{inspect}} \le \frac{1}{2},(\text{P-F}), \qquad \text{OEE} = A \times P \times Q = \frac{t_{\text{ideal}},N_{\text{good}}}{\text{PPT}}$$ $$A = \frac{t_{\text{op}}}{\text{PPT}}, \qquad P = \frac{t_{\text{ideal}},N_{\text{total}}}{t_{\text{op}}}, \qquad Q = \frac{N_{\text{good}}}{N_{\text{total}}}$$ $$\text{MTBF} = \frac{T_{\text{op}}}{N_f}, \qquad \text{MTTR} = \frac{T_{\text{rep}}}{N_f}, \qquad \lambda = \frac{1}{\text{MTBF}}, \qquad A_i = \frac{\text{MTBF}}{\text{MTBF} + \text{MTTR}}$$ Here $\text{PPT} = \text{Shift} - \text{Planned Stops}$, $t_{\text{op}} = \text{PPT} - (\text{Breakdowns} + \text{Setup})$, world-class OEE $\approx 85\%$, and $A_o = \text{Uptime}/(\text{Uptime} + \text{Total Downtime})$.

## 3. Worked answers

**1. Baseline, RA 11285, payback.** $4{,}500\ \text{m}^2$, $18{,}000\ \text{t/yr}$; $3.2\times 10^6\ \text{kWh}$ at $\text{PHP } 8.50/\text{kWh}$; $420{,}000\ \text{L}$ oil ($\rho = 0.96\ \text{kg/L}$, $\text{HHV} = 41{,}800\ \text{kJ/kg}$) at $\text{PHP } 48/\text{L}$; CAPEX $\text{PHP } 4.2\times 10^6$ saves $12\%$ elec, $8\%$ fuel.

- $E_{\text{elec}} = (3.2\times 10^6\ \text{kWh})(0.0036\ \text{GJ/kWh}) = 11{,}520.0\ \text{GJ}$
- $E_{\text{fuel}} = (420{,}000\ \text{L})(0.96\ \text{kg/L})(41{,}800\ \text{kJ/kg})/10^6 = 16{,}853.76\ \text{GJ}$
- $E_{\text{total}} = 11{,}520.0 + 16{,}853.76 = \boxed{28{,}373.8\ \text{GJ/yr}}$; $E_{\text{kWh,eq}} = 28{,}373.76/0.0036 = \boxed{7{,}881{,}600\ \text{kWh}_{\text{eq}}/\text{yr}}$
- $\text{EUI} = 7{,}881{,}600/4{,}500 = \boxed{1{,}751.5\ \text{kWh}_{\text{eq}}/\text{m}^2\cdot\text{yr}}$; $\text{SEC} = 28{,}373.76/18{,}000 = \boxed{1.576\ \text{GJ/t}}$
- $7{,}881{,}600 > 4{,}000{,}000\ \text{kWh/yr} \implies \boxed{\text{Type 2 DE (CEM + EnMS)}}$
- $\text{Savings} = 0.12(3.2\times 10^6)(8.50) + 0.08(420{,}000)(48) = \boxed{\text{PHP } 4{,}876{,}800/\text{yr}}$; $\text{SPP} = 4.2\times 10^6/4{,}876{,}800 = \boxed{0.86\ \text{yr}}$

**2. Pipe warm-up.** $L = 160\ \text{m}$, $w = 28.3\ \text{kg/m}$, $c_p = 0.49\ \text{kJ/kg}\cdot{}^\circ\text{C}$, $T_{\text{init}} = 25\ ^\circ\text{C}$, $0.80\ \text{MPa}$ abs ($T_{\text{sat}} = 170.41\ ^\circ\text{C}$, $h_{fg} = 2{,}047.28\ \text{kJ/kg}$), $t_{\text{wu}} = 15\ \text{min}$.

- $m_{\text{pipe}} = (160\ \text{m})(28.3\ \text{kg/m}) = 4{,}528.0\ \text{kg}$
- $Q_{\text{wu}} = (4{,}528.0\ \text{kg})(0.49\ \text{kJ/kg}\cdot{}^\circ\text{C})(170.41 - 25)\ ^\circ\text{C} = 322{,}624.1\ \text{kJ}$
- $m_{\text{cond}} = 322{,}624.1/2{,}047.28 = \boxed{157.6\ \text{kg}}$; $\dot m_{\text{wu}} = 157.59/(15/60\ \text{h}) = \boxed{630.4\ \text{kg/h}}$

**3. Flash steam.** $\dot m_c = 2.5\ \text{kg/s}$ at $1.0\ \text{MPa}$ abs ($h_{f1} = 762.68$) to $0.15\ \text{MPa}$ abs ($h_{f2} = 467.08$, $h_{g2} = 2{,}693.11$, $h_{fg2} = 2{,}226.03\ \text{kJ/kg}$); $h_{\text{mu}} = 104.93\ \text{kJ/kg}$; $7{,}200\ \text{h/yr}$, $\eta_b = 0.85$, $\text{HHV} = 42{,}000\ \text{kJ/kg}$.

- $x = (762.68 - 467.08)/2{,}226.03 = \boxed{13.28\%}$; $\dot m_f = 0.13279(2.5) = \boxed{0.332\ \text{kg/s}}$; $\dot m_{c2} = 2.168\ \text{kg/s}$
- $\dot Q_{\text{latent}} = 0.3320(2{,}226.03) = \boxed{739.0\ \text{kW}}$; $\dot Q_{\text{flash}} = 0.3320(2{,}693.11 - 104.93) = \boxed{859.2\ \text{kW}}$
- $\dot Q_{\text{cond}} = 2.1680(467.08 - 104.93) = \boxed{785.2\ \text{kW}}$
- $m_{\text{fuel,yr}} = [859.23/(0.85 \times 42{,}000)] \times 3{,}600 \times 7{,}200/1{,}000 = \boxed{623.8\ \text{t/yr}}$

**4. Blowdown recovery.** $\dot m_{bd} = 0.50\ \text{kg/s}$ at $2.0\ \text{MPa}$ abs ($h_{f1} = 908.62$) to $0.20\ \text{MPa}$ abs ($h_{f2} = 504.68$, $h_{g2} = 2{,}706.24$, $h_{fg2} = 2{,}201.56\ \text{kJ/kg}$); brine cooled to $40\ ^\circ\text{C}$ ($h_{\text{drain}} = 167.62$) against $2.0\ \text{kg/s}$ makeup at $25\ ^\circ\text{C}$ ($h_{\text{mu}} = 104.93$, $c_p = 4.184\ \text{kJ/kg}\cdot\text{K}$).

- $x = (908.62 - 504.68)/2{,}201.56 = 0.18348$; $\dot m_f = \boxed{0.0917\ \text{kg/s}}$; $\dot m_{\text{brine}} = \boxed{0.4083\ \text{kg/s}}$
- $\dot Q_{\text{flash}} = 0.09174(2{,}706.24 - 104.93) = \boxed{238.6\ \text{kW}}$; $\dot Q_{\text{HX}} = 0.40826(504.68 - 167.62) = \boxed{137.6\ \text{kW}}$
- $\eta_{\text{rec}} = (238.64 + 137.61)/[0.50(908.62 - 104.93)] = \boxed{93.6\%}$
- $T_{\text{mu,out}} = 25 + 137.61/[2.0(4.184)] = \boxed{41.4\ ^\circ\text{C}}$

**5. Recuperator sizing.** Gas $6.0\ \text{kg/s}$ ($c_{p,g} = 1.08\ \text{kJ/kg}\cdot\text{K}$, $520\ ^\circ\text{C}$); air $5.5\ \text{kg/s}$ ($c_{p,a} = 1.01\ \text{kJ/kg}\cdot\text{K}$, $30\ ^\circ\text{C}$); $\varepsilon = 0.65$; prior fuel $8{,}500\ \text{kW}$; acid dew point $150\ ^\circ\text{C}$.

- $C_h = 6.480\ \text{kW/K}$; $C_c = 5.555\ \text{kW/K} = C_{\min}$; $\dot Q = 0.65(5.555)(520 - 30) = \boxed{1{,}769.3\ \text{kW}}$
- $T_{c,\text{out}} = 30 + 1{,}769.27/5.555 = \boxed{348.5\ ^\circ\text{C}}$; $T_{h,\text{out}} = 520 - 1{,}769.27/6.480 = \boxed{247.0\ ^\circ\text{C}}$ ($> 150\ ^\circ\text{C}$)
- $\Delta T_{\text{lm}} = (171.50 - 216.96)/\ln(171.50/216.96) = \boxed{193.3\ ^\circ\text{C}}$; $UA = 1{,}769.27/193.34 = \boxed{9.15\ \text{kW/K}}$
- $\text{Fuel saving} = 1{,}769.27/8{,}500 = \boxed{20.8\%}$

**6. OEE and reliability.** $480\ \text{min}$ shift, $30\ \text{min}$ planned stop, $28\ \text{min}$ breakdowns, $17\ \text{min}$ setup, $t_{\text{ideal}} = 0.40\ \text{min/unit}$, $N_{\text{total}} = 860$ ($18$ startup, $25$ defects). Log: $T_{\text{op}} = 680\ \text{h}$, $N_f = 14$, $T_{\text{rep}} = 35\ \text{h}$.

- $\text{PPT} = 450.0\ \text{min}$; $t_{\text{op}} = 405.0\ \text{min}$; $A = 405.0/450.0 = \boxed{90.00\%}$
- $P = 0.40(860)/405.0 = \boxed{84.94\%}$; $Q = 817/860 = \boxed{95.00\%}$; $\text{OEE} = A \times P \times Q = \boxed{72.62\%}$
- $\text{MTBF} = 680/14 = \boxed{48.57\ \text{h}}$; $\text{MTTR} = 35/14 = \boxed{2.50\ \text{h}}$; $\lambda = \boxed{0.0206\ \text{h}^{-1}}$; $A_i = \boxed{95.10\%}$

## 4. Traps

1. **Gauge vs. absolute pressure:** Add $101.325\ \text{kPa}$ (or $14.7\ \text{psi}$) to gauge pressure before reading steam tables.
2. **Pipe unit-mass misprint:** Older reprints print `28 g/m` for NPS 6 Sch 40 steel pipe instead of $28.3\ \text{kg/m}$.[^1]
3. **Steel specific heat:** Handbooks give $0.46\text{--}0.50\ \text{kJ/kg}\cdot{}^\circ\text{C}$, while local boards often state $0.6$; follow the stem.
4. **Flash denominator:** Divide $h_{f1} - h_{f2}$ by $h_{fg2}$ at $P_2$, never $h_{fg1}$ (typical $x$ is $8\text{--}22\%$).
5. **OEE double-counting:** Use $N_{\text{total}}$ in $P$, never $N_{\text{good}}$, so rejects count once in $Q$.
6. **Planned stops in OEE:** Subtract scheduled breaks and planned PM before PPT; only breakdowns and setup cut $A$.
7. **Inherent vs. operational availability:** $A_i$ counts corrective repair only; $A_o$ adds PM and waiting delays ($A_o \le A_i$).
8. **Capacity rate in $\varepsilon$-NTU:** Always use $C_{\min} = \min(C_h, C_c)$, never $C_{\max}$.
9. **Acid dew-point floor:** Cooling oil/coal flue gas below $135\text{--}160\ ^\circ\text{C}$ condenses sulfuric acid and corrodes tubes.
10. **Blowdown in boiler efficiency:** ASME PTC 4 treats unrecovered blowdown as a heat loss; some local problems credit $\dot m_{bd}(h_{f,\text{drum}} - h_{fw})$ as absorbed heat.
11. **RA 11285 officers:** Type 1 ($500{,}000\text{--}4{,}000{,}000\ \text{kWh/yr}$) needs a CECO; Type 2 ($> 4{,}000{,}000\ \text{kWh/yr}$) needs a CEM and EnMS.
12. **Steam table tolerance:** Keenan-Keyes differs from IAPWS-IF97 (Cengel 8e) by $0.1\text{--}0.3\%$ in enthalpy.

[^1]: Older reprints print `28 g/m` instead of `28 kg/m` (NPS 6 Sch 40 steel is $28.26\ \text{kg/m}$).
