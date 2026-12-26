---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Thermodynamics 2
topic: "Vapor power cycles"
drill: thermo2-vapor-and-combined-power-cycles
board-subject: PIPE
tags:
  - thermodynamics-2
  - reviewer
---

# Vapor and Combined Power Cycles - Reviewer

> [!abstract] What this lesson asks for
> - Fix steam states (subcooled, wet, superheated) and apply isentropic turbine and pump efficiencies.
> - Compute work, heat, $BWR$, $WR$, $SR$, $HR$, $e_{th}$, $e_e$, and $\eta_{II}$ for simple Rankine and reheat cycles.
> - Solve mass-fraction balances for OFWH, CFWH (cascaded backward and pumped forward), and reheat-regenerative Cases 1 to 4.
> - Evaluate binary vapor cycles, cogeneration utilization factor, and combined gas-vapor (Brayton-Rankine) cycles.

Full treatment, derivations, and every worked step: [[Vapor and Combined Power Cycles]].

## 1. Terms

- **Rankine cycle:** Ideal vapor power cycle of four steady-flow processes: isentropic turbine expansion (1 to 2), constant-pressure condensation (2 to 3), isentropic liquid pumping (3 to 4), and constant-pressure boiler heat addition (4 to 1).
- **Back work ratio (BWR) and work ratio (WR):** $BWR=W_P/W_T$ is the turbine work fraction consumed by the pump (typically 1 % to 2 %); $WR=W_{\text{net}}/W_T=1-BWR$.
- **Steam rate (SR) and heat rate (HR):** Steam mass per kWh of net work ($3600/W_{\text{net}}$ kg/kWh) and heat input per kWh of net output ($3600/e_{th}$ kJ/kWh).
- **Rankine engine efficiency ($e_e$):** Thermal efficiency of the ideal turbine alone with pump work omitted from chargeable heat ($W_T/(h_1-h_{f2})$). In prime-mover testing, "engine efficiency" instead means actual over isentropic work.
- **Supercritical Rankine cycle:** Cycle above the critical pressure of water (22.06 MPa) using a once-through boiler with no boiling plateau or drum.
- **Reheat cycle:** Partial HP turbine expansion followed by constant-pressure reheating and LP expansion to keep exhaust moisture below 10 % to 12 % ($x \ge 0.88$) and prevent blade erosion.[^1]
- **Regenerative cycle:** Extracts steam from intermediate turbine stages to preheat feedwater, lowering net work per kg but raising thermal efficiency.
- **Open feedwater heater (OFWH):** Direct-contact mixing chamber at one pressure leaving as saturated liquid; $n$ open heaters require $n+1$ pumps (a plant deaerator is an OFWH).
- **Closed feedwater heater (CFWH):** Shell-and-tube exchanger keeping steam and feedwater at different pressures. Drains are **cascaded backward** (throttled via steam trap, $h_{\text{in}}=h_{\text{out}}$) or **pumped forward** (drip pump to downstream feedwater). Real CFWHs have a **terminal temperature difference** ($T_{\text{fw,out}}=T_{\text{sat,shell}}-\text{TTD}$).
- **Binary vapor cycle:** Two coupled Rankine cycles with different fluids so heat enters at high temperature without extreme boiler pressure.
- **Cogeneration:** Simultaneous power and process heat from one fuel source (usually a back-pressure turbine), rated by **utilization factor** $\varepsilon_u$.
- **Combined gas-vapor cycle:** Brayton gas-turbine topping cycle exhausting into a heat recovery steam generator (HRSG) driving a Rankine bottoming cycle.

![[2.3-32-capote-rankine-plant-and-ts.png|420]]
*Rankine cycle plant and T-s diagram; shaded area is net work. Capote & Mandawe p. 371.*

## 2. Formulas

### Fixing states and pump work

- **Wet mixture ($s \le s_g$):** $x=(s-s_f)/s_{fg}=(h-h_f)/h_{fg}$, $\phi=\phi_f+x\phi_{fg}$.
- **Linear interpolation:** $\psi=\psi_1+f(\psi_2-\psi_1)$, $f=(\phi-\phi_1)/(\phi_2-\phi_1)$.
- **Pump work ($v$ in $\text{m}^3/\text{kg}$, $P$ in kPa $\to$ kJ/kg):** $$W_{P,s} \approx v_{\text{in}}(P_{\text{out}}-P_{\text{in}}), \qquad h_{\text{out}}=h_{\text{in}}+W_P$$

### Simple ideal and actual Rankine cycle (states 1 to 4)

$$Q_A=h_1-h_4, \qquad Q_R=h_2-h_3, \qquad W_T=h_1-h_2, \qquad W_{\text{net}}=W_T-W_P=Q_A-Q_R, \qquad e_{th}=\frac{W_{\text{net}}}{Q_A}$$

- **Actual machines:** $W_{T,a}=e_t(h_1-h_{2s})$, $h_{2a}=h_1-W_{T,a}$, $W_{P,a}=W_{P,s}/e_p$, $h_{4a}=h_3+W_{P,a}$.
- **Metrics:** $e_e=W_T/(h_1-h_{f2})$, $SR=3600/W_{\text{net}}$ (kg/kWh), $HR=3600/e_{th}$ (kJ/kWh) or $3412/e_{th}$ (Btu/kWh), $\eta_C=1-T_L/T_H$ (K), $\eta_{II}=e_{th}/\eta_C$.
- **Conversions:** $1\ \text{kcal}=4.1868\ \text{kJ}$, $1\ \text{Btu/lbm}=2.326\ \text{kJ/kg}$, $1\ \text{Btu}=778.17\ \text{ft}\cdot\text{lbf}$, $1\ \text{kWh}=3600\ \text{kJ}=3412\ \text{Btu}$.

### Reheat cycle (1 HP in, 2 HP out, 3 reheat out, 4 LP out, 5 cond. out, 6 pump out)

$$W_T=(h_1-h_2)+(h_3-h_4), \qquad Q_{\text{total}}=(h_1-h_6)+(h_3-h_2), \qquad Q_R=h_4-h_5$$

![[2.3-33-capote-reheat-plant-and-ts.png|420]]
*Reheat cycle plant layout and T-s diagram. Capote & Mandawe p. 373.*

### Regenerative and reheat-regenerative cycles

- **General OFWH discharging mass fraction $G$:** $$y=\frac{G(h_{\text{out}}-h_{\text{liq,in}})}{h_{\text{bled}}-h_{\text{liq,in}}}$$
- **One OFWH ($G=1$, states 1 to 7):** $m=(h_6-h_5)/(h_2-h_5)$, $W_T=(h_1-h_2)+(1-m)(h_2-h_3)$, $W_P=(1-m)v_{f4}(P_5-P_4)+v_{f6}(P_7-P_6)$, $Q_A=h_1-h_7$, $Q_R=(1-m)(h_3-h_4)$.[^2]

![[2.3-34-capote-regenerative-plant-and-ts.png|420]]
*Regenerative cycle with one open feedwater heater and two pumps, and its T-s diagram. Capote & Mandawe p. 375.*

- **Two CFWHs cascaded backward ($h_{12}=h_{11}$):** $y_1=(h_8-h_7)/(h_2-h_{11})$, $y_2=[(h_7-h_6)-y_1(h_{11}-h_9)]/(h_3-h_9)$, $Q_A=h_1-h_8$, $W_P=h_6-h_5$.
- **Two CFWHs pumped forward:** $y_1=(h_9-h_8)/[(h_2-h_{11})+(h_9-h_8)]$, $y_2=(1-y_1)(h_7-h_6)/[(h_3-h_{13})+(h_7-h_6)]$; mixing junctions $(1-y_1)h_9+y_1h_{12}=h_{10}$, $(1-y_1-y_2)h_7+y_2h_{14}=(1-y_1)h_8$; $Q_A=h_1-h_{10}$.
- **Reheat-regenerative Cases 1 to 4:** Extraction before reheat gives reheater mass $(1-m_1)$ (Cases 1, 2, 4); extractions all after reheat give reheater mass $1$ (Case 3). Solve highest-pressure heater first and verify $Q_{\text{total}}-Q_R=W_T-W_P$.

![[2.3-35-capote-reheat-regenerative-plant-and-ts.png|420]]
*Reheat-regenerative plant with one open heater (extraction before reheat) and its T-s diagram. Capote & Mandawe p. 377.*

### Cogeneration and combined gas-vapor cycle

$$\varepsilon_u=\frac{\dot W_{\text{net}}+\dot Q_p}{\dot Q_{\text{in}}}, \qquad \dot m_g c_p(T_{g,\text{in}}-T_{\text{stack}})=\dot m_s(h_{\text{steam}}-h_{\text{feed}}), \qquad \eta_{CC}=\frac{\dot W_G+\dot W_S}{\dot Q_{\text{in},G}}\le \eta_G+\eta_S-\eta_G\eta_S$$

![[2.3-38-combined-brayton-rankine.png|420]]
*Combined Brayton-Rankine power plant with HRSG (left) and coupled T-s diagram (right).*

> [!tip] Quick fact Combined-cycle efficiency must exceed both $\eta_G$ and $\eta_S$ individually; modern utility plants reach 55 % to 60 %.

## 3. Worked answers

### 3.1 Simple ideal and actual Rankine cycle

**Given:** $P_1=10\ \text{MPa}$, $T_1=600\ ^\circ\text{C}$, $P_2=0.2\ \text{MPa}$. Find ideal $W_{\text{net}},e_c,e_e,\eta_{II}$; repeat with $e_t=0.85,e_p=0.80$.

- State 1: $h_1=3625.8\ \text{kJ/kg}$, $s_1=6.9045\ \text{kJ/kg}\cdot\text{K}$. Sat. at 200 kPa: $T_{\text{sat}}=120.21\ ^\circ\text{C}$, $v_f=0.001061\ \text{m}^3/\text{kg}$, $h_f=504.68$, $h_{fg}=2201.56$, $s_f=1.5301$, $s_{fg}=5.5968$, $s_g=7.1269$.
- State 2 (wet, $s_1<s_g$): $x_2=(6.9045-1.5301)/5.5968=0.9603$; $h_2=504.68+(0.9603)(2201.56)=2618.8\ \text{kJ/kg}$.
- Pump & boiler: $W_P=(0.001061)(10000-200)=10.40\ \text{kJ/kg}$; $h_4=504.68+10.40=515.08\ \text{kJ/kg}$.
- Ideal: $W_T=3625.8-2618.8=1007.0\ \text{kJ/kg}$; $W_{\text{net}}=1007.0-10.40=996.6\ \text{kJ/kg}$; $Q_A=3625.8-515.08=3110.7\ \text{kJ/kg}$.
- $e_c=996.6/3110.7=32.04\ \%$; $e_e=1007.0/(3625.8-504.68)=32.27\ \%$; $\eta_C=1-393.36/873.15=0.5495$; $\eta_{II}=0.3204/0.5495=58.31\ \%$.
- Actual: $W_{T,a}=0.85(1007.0)=856.0\ \text{kJ/kg}$; $h_{2a}=2769.8\ \text{kJ/kg}$ ($>h_g=2706.24$, superheated); $W_{P,a}=10.40/0.80=13.00\ \text{kJ/kg}$; $h_{4a}=517.68\ \text{kJ/kg}$.
- $W_{\text{net},a}=856.0-13.00=843.0\ \text{kJ/kg}$; $Q_{A,a}=3625.8-517.68=3108.1\ \text{kJ/kg}$; $e_{th,a}=843.0/3108.1=27.12\ \%$.
- $\boxed{\text{Ideal: }W_{\text{net}}=996.6\ \text{kJ/kg},\ e_c=32.04\ \%,\ e_e=32.27\ \%,\ \eta_{II}=58.31\ \%;\ \text{Actual: }W_{\text{net},a}=843.0\ \text{kJ/kg},\ e_{th,a}=27.12\ \%}$

### 3.2 Ideal reheat Rankine cycle

**Given:** $6.30\ \text{MPa},450\ ^\circ\text{C}\to 0.84\ \text{MPa}\to 480\ ^\circ\text{C}\to 20\ \text{kPa}$. Find $Q_{\text{total}},W_{\text{net}},e_c,\eta_{II}$.

- State 1: $h_1=3298.4\ \text{kJ/kg}$, $s_1=6.6957\ \text{kJ/kg}\cdot\text{K}$. State 2 ($0.84\ \text{MPa},s_2>s_g=6.6449$, superheated): $h_2=2792.8\ \text{kJ/kg}$.
- State 3 ($0.84\ \text{MPa},480\ ^\circ\text{C}$): $h_3=3438.0\ \text{kJ/kg}$, $s_3=7.7888\ \text{kJ/kg}\cdot\text{K}$.
- State 4 (20 kPa, $T_{\text{sat}}=60.06\ ^\circ\text{C}$): $x_4=(7.7888-0.8320)/7.0753=0.9833$; $h_4=251.40+(0.9833)(2357.55)=2569.5\ \text{kJ/kg}$.
- Pump: $W_P=(0.001017)(6300-20)=6.39\ \text{kJ/kg}$; $h_6=251.40+6.39=257.79\ \text{kJ/kg}$.
- $Q_{\text{total}}=(3298.4-257.79)+(3438.0-2792.8)=3685.8\ \text{kJ/kg}$; $W_T=(3298.4-2792.8)+(3438.0-2569.5)=1374.1\ \text{kJ/kg}$.
- $W_{\text{net}}=1374.1-6.39=1367.7\ \text{kJ/kg}$; $e_c=1367.7/3685.8=37.11\ \%$; $\eta_C=1-333.21/753.15=0.5576$; $\eta_{II}=0.3711/0.5576=66.55\ \%$.
- $\boxed{Q_{\text{total}}=3685.8\ \text{kJ/kg},\ W_{\text{net}}=1367.7\ \text{kJ/kg},\ e_c=37.11\ \%,\ \eta_{II}=66.55\ \%}$[^3]

### 3.3 Regenerative cycle with one open feedwater heater

**Given:** $15\ \text{MPa},600\ ^\circ\text{C}$; bleed at $1.2\ \text{MPa}$ to one OFWH; condenser $10\ \text{kPa}$. Find $m,W_{\text{net}},WR,e_t$.

- States 1 to 3: $h_1=3583.3\ \text{kJ/kg}$, $s_1=6.6797$; bleed at 1.2 MPa (superheated): $h_2=2860.3\ \text{kJ/kg}$; exhaust at 10 kPa: $x_3=(6.6797-0.6492)/7.4997=0.8041$, $h_3=2115.3\ \text{kJ/kg}$.
- Feedwater: $h_4=191.81\ \text{kJ/kg}$; $W_{P1}=(0.001010)(1200-10)=1.20\ \text{kJ/kg}$; $h_5=193.01\ \text{kJ/kg}$; $h_6=798.50\ \text{kJ/kg}$; $W_{P2}=(0.001139)(15000-1200)=15.72\ \text{kJ/kg}$; $h_7=814.22\ \text{kJ/kg}$.
- $m=(798.50-193.01)/(2860.3-193.01)=0.2270\ \text{kg/kg}$.
- $W_T=(3583.3-2860.3)+(0.7730)(2860.3-2115.3)=1298.9\ \text{kJ/kg}$; $W_P=(0.7730)(1.20)+15.72=16.65\ \text{kJ/kg}$.
- $W_{\text{net}}=1298.9-16.65=1282.3\ \text{kJ/kg}$; $Q_A=3583.3-814.22=2769.1\ \text{kJ/kg}$; $WR=1282.3/1298.9=0.987$; $e_t=1282.3/2769.1=46.31\ \%$.
- $\boxed{m=0.2270\ \text{kg/kg},\ W_{\text{net}}=1282.3\ \text{kJ/kg},\ WR=0.987,\ e_t=46.31\ \%}$[^4]

### 3.4 Combined gas-vapor cycle

**Given:** $\dot W_G=30\ \text{MW}$ at $\eta_G=0.32$; $\dot m_g=100\ \text{kg/s}$ ($c_p=1.005\ \text{kJ/kg}\cdot\text{K}$) cools from $520\ ^\circ\text{C}$ to $140\ ^\circ\text{C}$ in HRSG; steam cycle $8\ \text{MPa},450\ ^\circ\text{C}$ to $10\ \text{kPa}$. Find $\dot m_s,\dot W_S,\eta_{CC}$.

- Steam states: $h_{\text{steam}}=3273.2\ \text{kJ/kg}$, $s=6.5577$; $W_P=(0.001010)(8000-10)=8.07\ \text{kJ/kg}$; $h_{\text{feed}}=191.81+8.07=199.88\ \text{kJ/kg}$.
- HRSG: $\dot Q_{\text{HRSG}}=(100)(1.005)(520-140)=38190\ \text{kW}$; $\dot m_s=38190/(3273.2-199.88)=12.43\ \text{kg/s}$.
- Steam exhaust: $x=(6.5577-0.6492)/7.4997=0.7878$; $h_{\text{exh}}=2076.4\ \text{kJ/kg}$; $W_{\text{net},s}=(3273.2-2076.4)-8.07=1188.7\ \text{kJ/kg}$.
- Output: $\dot W_S=(12.43)(1188.7)=14776\ \text{kW}=14.8\ \text{MW}$; $\dot Q_{\text{in},G}=30000/0.32=93750\ \text{kW}$; $\eta_{CC}=(30000+14776)/93750=47.8\ \%$.
- $\boxed{\dot m_s=12.4\ \text{kg/s},\ \dot W_S=14.8\ \text{MW},\ \eta_{CC}=47.8\ \%}$

## 4. Traps

1. **Quality formula on superheated steam:** Test $s$ against $s_g$ first; $s>s_g$ means superheated, not $x>1$.
2. **Misplaced mass fractions:** Weight every component by its actual flow and verify $Q_{\text{total}}-Q_R=W_T-W_P$.
3. **Wrong reheater coefficient:** Upstream extraction gives $(1-m_1)$ through the reheater; downstream extraction gives $1$.
4. **Wrong heater order:** Solve multi-heater balances from highest pressure to lowest.
5. **Omitting reheater heat in $Q_A$:** Reheat efficiency divides $W_{\text{net}}$ by boiler plus reheater heat.
6. **Inverted efficiencies:** Turbine uses $W_{\text{actual}}/W_{\text{ideal}}$; pump uses $W_{\text{ideal}}/W_{\text{actual}}$.
7. **CFWH drain slips:** Pumped-forward boiler inlet is post-mixing $h_{10}$ (not $h_9$); cascaded-backward LP balance must subtract $y_1(h_{11}-h_9)$.
8. **Gauge vacuum or compressed-liquid tables:** Convert vacuum to absolute pressure first; use $v_f\Delta P$ for pump work.
9. **Wrong $T_H$ for Carnot:** Use the highest cycle temperature, which can be the reheat exit ($480\ ^\circ\text{C}$ in Problem 3.2).
10. **Restarting entropy at an extraction:** All points along one uninterrupted isentropic expansion share $s_1$.

[^1]: Capote & Mandawe (pp. 373, 377) write "corrosion"; droplet impact wear on turbine blades is **erosion**.

[^2]: Capote & Mandawe (p. 376) print $m$ on the approximate condensate-pump term; the condensate pump carries $(m-m_1)$.

[^3]: Lecture deck values give $W_{\text{net}}=1363.7\ \text{kJ/kg}$, $e_c=36.90\ \%$, $\eta_{II}=66.18\ \%$ (Mallare Deck 1, slide 122).

[^4]: Lecture deck $h_2=2844.8\ \text{kJ/kg}$ gives $m=0.2283$, $W_{\text{net}}=1284.7\ \text{kJ/kg}$, $e_t=46.39\ \%$ (Mallare Deck 1, slide 126).
