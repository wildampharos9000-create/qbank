---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Power Plant Design with Renewable Energy
topic: "Steam engines & turbines"
drill: ppe-steam-prime-movers-alco
board-subject: PIPE
tags:
  - power-plant-engineering
  - steam-engines-and-turbines
  - reviewer
---

# Steam Prime Movers (Nozzles, Turbines and Engines) - Reviewer

> [!abstract] What this lesson asks for
> - Classify steam prime movers, nozzles, turbines, compounding types, and steam engines.
> - Pick nozzle geometry from the critical pressure ratio and compute throat or exit quality, specific volume, velocity, and diameter.
> - Solve impulse blade velocity triangles for exit velocity, blade power, and blade efficiency.
> - Compute turbine actual exhaust state, steady-flow power, extraction balances, thermal and engine efficiencies, and Willans-line steam flow.
> - Compute steam engine displacement, IHP, BHP, and the four thermal and engine efficiencies.

Full treatment, derivations and every worked step: [[Steam Prime Movers (Nozzles, Turbines and Engines)]].

## 1. Terms

- **Steam prime mover:** Machine converting steam thermal energy to shaft work: **steam turbine** (continuous rotation, 3000 or 3600 rpm for 50/60 Hz generators) or **steam engine** (low-speed reciprocating piston).
- **Steam nozzle:** Smoothly varying stationary duct converting steam enthalpy into kinetic energy ahead of moving blades.
- **Nozzle types:** **Convergent** (narrows; $P_2/P_1 \ge P^*/P_1$, exit at most sonic), **divergent** (widens; accelerates supersonic flow, acts as diffuser for subsonic flow),[^1] and **convergent-divergent (de Laval)** (narrows to sonic throat then widens; $P_2/P_1 < P^*/P_1$).

![[9.4-03-nozzle-types.webp|420]]
*Convergent, divergent, and convergent-divergent nozzle profiles with subsonic, sonic throat, and supersonic regions. Agulan L2.2, slide 11.*

- **Critical pressure ratio ($P^*/P_1$):** Throat-to-inlet pressure ratio where throat flow reaches Mach 1 and mass flow per unit area peaks (choked flow).
- **Impulse vs. reaction turbine:** **Impulse** drops pressure only in fixed nozzles and uses symmetrical bucket-shaped moving blades ($R=0$). **Reaction** uses airfoil-shaped fixed and moving blades where pressure drops across both rows (Parsons stage: $R=0.5$).

![[9.4-08-impulse-vs-reaction-pressure-velocity.webp|420]]
*Pressure and velocity through fixed and moving blades in impulse and reaction stages. Agulan L2.2, slide 15.*

- **Compounding:** Dividing pressure or velocity drops across rows to keep rotor speed practical: **de Laval** (single-stage impulse), **Curtis** (velocity-compounded), **Rateau** (pressure-compounded), **Curtis-Rateau** (pressure-velocity), and **Parsons** (multistage 50 % reaction).
- **Turbine governing:** **Throttle** (throttles pressure at stop valve), **nozzle** (opens or closes nozzle groups), and **by-pass** (admits steam to a later stage at overload).
- **Willans line:** Linear plot of steam flow against load for a throttle-governed turbine, with a positive zero-load intercept for fixed losses.
- **Steam engine terms:** **Single-acting** (1 working stroke/rev) vs. **double-acting** (2 strokes/rev). **Indicator** traces the $P$-$V$ diagram; **planimeter** measures its area for MEP; **dynamometer** measures brake torque; **tachometer** measures speed. **Throttle governing** varies supply pressure; **automatic cut-off** varies admission period at full supply pressure.[^2]

## 2. Formulas

### Steam nozzles

$$V_2 = \sqrt{2000(h_1-h_2')+V_1^2}, \qquad \eta_n = \frac{h_1-h_2'}{h_1-h_2}, \qquad \dot m = \frac{AV}{v}$$

- From rest: $V_2 = 44.72\sqrt{h_1-h_2'}$ ($h$ in kJ/kg, $V$ in m/s, $\dot m$ in kg/s, $A$ in $\text{m}^2$, $v$ in $\text{m}^3/\text{kg}$).
- Critical ratio: $P^*/P_1=[2/(n+1)]^{n/(n-1)}$, giving $0.577$ for dry saturated steam ($n=1.135$) and $0.546$ for superheated steam ($n=1.3$).

### Turbine blading

$$w_b = U\Delta V_w, \qquad \eta_b = \frac{2U\Delta V_w}{V_1^2}, \qquad R = \frac{\Delta h_{\text{moving}}}{\Delta h_{\text{moving}}+\Delta h_{\text{fixed}}}$$

- Units: velocities in m/s, $w_b$ in J/kg ($\div 1000$ for kJ/kg), $P_b = \dot m w_b$.
- Symmetrical frictionless impulse blade ($\rho=U/V_1$): $\Delta V_w=2(V_1\cos\alpha_1-U)$, $\eta_b=4\rho(\cos\alpha_1-\rho)$, peaking at $\eta_{b,\max}=\cos^2\alpha_1$ when $\rho=\tfrac{1}{2}\cos\alpha_1$.

![[9.4-10-velocity-triangles.webp|420]]
*Inlet and exit velocity triangles for a symmetrical impulse blade (Worked Answer 2).*

### Turbine performance and Willans line

![[9.4-12-hs-ideal-actual-expansion.webp|420]]
*Isentropic (1 to 2) and actual (1 to 2a) expansion on the h-s diagram. Capote & Mandawe, p. 455.*

| Quantity | Formula |
| :---- | :---- |
| Ideal / actual work | $W_{ti}=\dot m_s(h_1-h_2)$; $W_{ta}=\dot m_s(h_1-h_{2a})=\dot m_s(h_1-h_2)e_s$[^3] |
| Steady-flow power | $\dot W=\dot m[(h_1-h_2)+(V_1^2-V_2^2)/2000]-\dot Q_{\text{loss}}$ |
| Extraction + condenser | $\dot m_1 h_1=\dot m_{\text{ext}}h_{\text{ext}}+\dot m_{\text{cond}}h_{f,\text{cond}}+\dot Q_{\text{cond}}+\dot Q_{\text{casing}}+\dot W$ |
| Outputs | $P_t=\dot m_s(h_1-h_2)e_t$; $P_g=e_g P_t$ |
| Rankine efficiency | $e_r=(h_1-h_2)/(h_1-h_{f2})$ |
| Thermal efficiencies | $e_{tb}=P_t/[\dot m_s(h_1-h_{f2})]$; $e_{tc}=P_g/[\dot m_s(h_1-h_{f2})]=e_r e_t e_g$ |
| Engine efficiencies | $e_{eb}=P_t/[\dot m_s(h_1-h_2)]$; $e_{ec}=P_g/[\dot m_s(h_1-h_2)]$ |
| Willans line / steam rate | $\dot m_s=aP+b$ ($\dot m_s$ in kg/h, $P$ in kW); $\text{SR}=\dot m_s/P=a+b/P$ |

### Steam engines

![[9.4-18-capote-steam-engine.webp|420]]
*Steam engine test arrangement showing bore D, piston-rod diameter d, condenser exit h_f2, and flywheel brake. Capote & Mandawe, p. 454.*

$$V_D = 2\left(\frac{\pi D^2}{4}\right)LN \text{ (rod neglected)}, \qquad V_D = 2\left(\frac{\pi D^2}{4}\right)LN - \frac{\pi d^2}{4}LN \text{ (rod considered)}$$

- Drop factor $2$ for single-acting ($N$ in rev/s gives $\text{m}^3/\text{s}$; multiply by $n_c$ for multiple cylinders).
- Power: $P_{\text{ind}}=P_{mi}V_D$ (kW for kPa and $\text{m}^3/\text{s}$); $P_b=P_{mb}V_D=2\pi TN/60$; $P_f=P_{\text{ind}}-P_b$; $e_m=P_b/P_{\text{ind}}$.
- English units: $\text{IHP}=p(144)V_D/33{,}000$ ($p$ in psi, $V_D$ in $\text{ft}^3/\text{min}$).
- Four efficiencies: $e_{ti}=P_{\text{ind}}/[\dot m_s(h_1-h_{f2})]$, $e_{tb}=P_b/[\dot m_s(h_1-h_{f2})]$, $e_{ei}=P_{\text{ind}}/[\dot m_s(h_1-h_2)]$, $e_{eb}=P_b/[\dot m_s(h_1-h_2)]$, with $e_{ti}=e_{ei}e_{rc}$, $e_{tb}=e_{eb}e_{rc}$, $e_{eb}=e_m e_{ei}$.
- Constants: $1\ \text{hp}=0.7457\ \text{kW}$ ($0.746$ ALCO), $1\ \text{PS}=0.7355\ \text{kW}$, $1\ \text{hp}\cdot\text{h}=2544.4\ \text{Btu}$, $1\ \text{kgf/cm}^2=98.0665\ \text{kPa}$, $760\ \text{mmHg}=101.325\ \text{kPa}$.

## 3. Worked answers

**1. Ideal steam nozzle (Sample Problem 5).** $\dot m=7256/3600=2.0156\ \text{kg/s}$, $P_1=2700\ \text{kPa}$ ($x_1=1$, $h_1=2802.42\ \text{kJ/kg}$, $s_1=6.2277\ \text{kJ/kg}\cdot\text{K}$), $P_t=1239.3\ \text{kPa}$, $P_2=10.159\ \text{kPa}$, $V_1=0$. Throat ($h_f=804.72$, $h_{fg}=1980.09$, $s_f=2.2296$, $s_{fg}=4.2810$, $v_f=0.001140$, $v_g=0.15852$): $x_t=(6.2277-2.2296)/4.2810=\boxed{0.9339}$; $v_t=0.001140+0.9339(0.15738)=\boxed{0.14812\ \text{m}^3/\text{kg}}$ $h_t=804.72+0.9339(1980.09)=2653.96\ \text{kJ/kg}$; $V_t=\sqrt{2000(2802.42-2653.96)}=\boxed{544.9\ \text{m/s}}$ $D_t=\sqrt{4(2.0156)(0.14812)/(\pi\cdot 544.9)}=\boxed{26.4\ \text{mm}}$ Exit ($h_f=192.90$, $h_{fg}=2391.47$, $s_f=0.6526$, $s_{fg}=7.4917$, $v_f=0.001010$, $v_g=14.522$): $x_2=(6.2277-0.6526)/7.4917=\boxed{0.7442}$; $v_2=\boxed{10.807\ \text{m}^3/\text{kg}}$; $h_2=1972.56\ \text{kJ/kg}$ $V_2=\sqrt{2000(2802.42-1972.56)}=\boxed{1288.3\ \text{m/s}}$; $D_2=\sqrt{4(2.0156)(10.807)/(\pi\cdot 1288.3)}=\boxed{146.7\ \text{mm}}$

**2. Impulse blade (Sample Problem 9).** $V_1=1250\ \text{m/s}$, $\alpha_1=20^\circ$, $U=244\ \text{m/s}$, $\dot m=13{,}065/3600=3.6292\ \text{kg/s}$, symmetrical, frictionless. $V_{w1}=1250\cos 20^\circ=1174.62\ \text{m/s}$; $V_{f1}=V_{f2}=1250\sin 20^\circ=427.53\ \text{m/s}$ $V_{w2}=(1174.62-244)-244=686.62\ \text{m/s}$ (backward); $V_2=\sqrt{686.62^2+427.53^2}=\boxed{808.8\ \text{m/s}}$ $\Delta V_w=1174.62+686.62=1861.23\ \text{m/s}$ $P_b=(3.6292\ \text{kg/s})(244\ \text{m/s})(1861.23\ \text{m/s})/1000=\boxed{1648.2\ \text{kW}}$ $\eta_b=2(244)(1861.23)/1250^2=\boxed{58.13\ \%}$

**3. Turbine stage efficiency and generator output (Sample Problem 6).** $7\ \text{MPa}$, $550\ ^\circ\text{C}$ ($h_1=3531.6$, $s_1=6.9507$) to $20\ \text{kPa}$ ($h_f=251.42$, $h_{fg}=2357.5$, $s_f=0.8320$, $s_{fg}=7.0752$), $e_s=0.90$, $\dot m_s=10\ \text{kg/s}$, $e_g=0.96$. $x_2=(6.9507-0.8320)/7.0752=0.8648$; $h_2=251.42+0.8648(2357.5)=2290.21\ \text{kJ/kg}$ $w_{ta}=0.90(3531.6-2290.21)=\boxed{1117.25\ \text{kJ/kg}}$[^4]; $h_{2a}=3531.6-1117.25=\boxed{2414.35\ \text{kJ/kg}}$ $x_{2a}=(2414.35-251.42)/2357.5=\boxed{91.75\ \%}$; $P_g=0.96(10)(1117.25)=\boxed{10{,}725.6\ \text{kW}}$ $e_{tc}=10{,}725.6/[10(3531.6-251.42)]=\boxed{32.70\ \%}$; $e_{ec}=10{,}725.6/[10(1241.39)]=\boxed{86.40\ \%}$

**4. Extraction turbine and condenser (ALCO Steam Turbine No. 2).** $h_1=3165.9\ \text{kJ/kg}$, $\dot m_2=1.5\ \text{kg/s}$ ($h_2=2763.5$), $\dot m_3=0.8\ \text{kg/s}$ ($h_3=109.84$), $\dot Q_{\text{cond}}=1400\ \text{kW}$, $\dot Q_{\text{casing}}=10\ \text{kW}$, $e_{me}=0.95$. $\dot m_1=1.5+0.8=2.3\ \text{kg/s}$ $\dot W=2.3(3165.9)-1.5(2763.5)-0.8(109.84)-1400-10=1638.45\ \text{kW}$ $P_g=0.95(1638.45\ \text{kW})=\boxed{1556.5\ \text{kW}}$

**5. Willans line (Sample Problem 8).** $P_{FL}=5000\ \text{kW}$, full-load rate $6.0\ \text{kg/kWh}$, no-load $10\ \%$. $\dot m_{FL}=5000(6.0)=30{,}000\ \text{kg/h}$; $b=0.10(30{,}000)=3000\ \text{kg/h}$ $a=(30{,}000-3000)/5000=5.4\ \text{kg/kWh}$; $\boxed{\dot m_s=5.4P+3000\ \text{kg/h}}$ At $60\ \%$ load ($P=3000\ \text{kW}$): $\dot m_s=5.4(3000)+3000=\boxed{19{,}200\ \text{kg/h}}$

**6. Steam engine four efficiencies (Sample Problem 11).** $350\ \text{mm}\times 450\ \text{mm}$ double-acting, $260\ \text{rpm}$, $P_{mi}=600\ \text{kPa}$, $e_m=0.88$, $\dot m_s=2000/3600=0.55556\ \text{kg/s}$, inlet $2\ \text{MPa}$, $230\ ^\circ\text{C}$ ($h_1=2849.54$, $s_1=6.4423$), exhaust $0.1\ \text{MPa}$ ($h_f=417.51$, $h_{fg}=2257.5$, $s_f=1.3028$, $s_{fg}=6.0562$). $x_2=(6.4423-1.3028)/6.0562=0.8486$; $h_2=417.51+0.8486(2257.5)=2333.30\ \text{kJ/kg}$ $V_D=2[\pi(0.35\ \text{m})^2/4](0.45\ \text{m})(260/60\ \text{s}^{-1})=0.37522\ \text{m}^3/\text{s}$ $P_{\text{ind}}=(600\ \text{kPa})(0.37522\ \text{m}^3/\text{s})=225.13\ \text{kW}$; $P_b=0.88(225.13)=198.12\ \text{kW}$ $e_{ti}=225.13/[0.55556(2849.54-417.51)]=\boxed{16.66\ \%}$; $e_{tb}=0.88(16.66\ \%)=\boxed{14.66\ \%}$ $e_{ei}=225.13/[0.55556(2849.54-2333.30)]=\boxed{78.50\ \%}$; $e_{eb}=0.88(78.50\ \%)=\boxed{69.08\ \%}$

## 4. Traps

- **Thermal vs. engine denominators:** Thermal efficiencies divide by $h_1-h_{f2}$; engine efficiencies divide by $h_1-h_2$ and run 4 to 5 times higher.
- **Efficiency applies to the isentropic drop:** Compute $w_{ta}=e_s(h_1-h_2)$, never $e_s(h_1-h_{2a})$. Friction reheats the exhaust, so $h_{2a}>h_2$ and $x_{2a}>x_2$.
- **The 2000 factor in nozzle velocity:** Enthalpy in kJ/kg requires $V_2=\sqrt{2000\Delta h+V_1^2}$ to yield m/s.
- **Critical pressure ratio:** $P^*/P_1=0.577$ (dry saturated) or $0.546$ (superheated). Below critical requires a convergent-divergent nozzle; above critical uses a convergent nozzle.
- **Willans line load input:** Substitute load $P$ in kW, never a percentage. Part-load steam rate is always higher than full-load steam rate.
- **Double-acting default and piston rod:** Unspecified board stems assume double-acting (factor 2 in $V_D$). Subtract $\tfrac{\pi}{4}d^2LN$ only when rod diameter $d$ is given.
- **Bhp rating vs. indicated power:** A Bhp rating is brake power; obtain indicated power from $P_{\text{ind}}=P_b/e_m$.
- **Extraction turbine boundary:** When cooling-water heat rejection is given without exhaust enthalpy, enclose turbine plus condenser so $\dot Q_{\text{cond}}$ and condensate $h_f$ enter the balance.

[^1]: Agulan L2.2, slide 10, assigns a divergent nozzle to back pressures below the critical ratio. A purely divergent passage decelerates subsonic flow; expansion below critical requires a convergent-divergent nozzle.

[^2]: Agulan L2.2, slide 25, states that automatic cut-off governing controls steam pressure. Throttle governing varies pressure; cut-off governing varies the admission period at full supply pressure.

[^3]: Capote & Mandawe, p. 453, prints $W_{ta}=\dot m_s(h_1-h_{2a})e_s$, which counts losses twice. The efficiency multiplies the isentropic drop $(h_1-h_2)$.

[^4]: ALCO Steam Turbine No. 3 prints $3530.9-2413.89=117.01\ \text{kJ/kg}$ (missing a leading digit; the difference is $1117.01\ \text{kJ/kg}$).
