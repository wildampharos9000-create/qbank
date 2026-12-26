---
type: reviewer
area: "Power and Industrial Plant Engineering"
subject: Refrigeration Systems
topic: "Vapor-compression cycle"
drill: ref-thermodynamic-bridge-to
board-subject: PIPE
tags:
  - pipe
  - refrigeration-systems
  - reviewer
  - vapor-compression-cycle
  - ph-diagram
  - subcooling-superheating
---

# Thermodynamic Bridge to Refrigeration - Refrigerant Tables, p-h Charts, and Subcooling-Superheating - Reviewer

> [!abstract] What this lesson asks for
> - Read $\log P$-$h$ chart isolines and reconcile IIR versus ASHRAE reference datums without mixing tables.
> - Compute flash-gas quality ($x_4$), useful liquid fraction ($1-x_4$), and throttling entropy generation.
> - Solve ideal and actual vapor-compression cycles ($\eta_c$, $\dot m$, $\dot V_1$, $\dot W$, $\dot Q_H$, $\text{COP}_R$, $\text{kW/TR}$, $\text{hp/TR}$).
> - Quantify liquid subcooling, useful versus parasitic suction superheating, and liquid-suction heat exchanger (LSHX) balances.
> - Compare how lowering $T_e$ versus raising $T_c$ affects pressure ratio, COP, and fixed-displacement compressor capacity.

Full treatment, derivations, and self-checks: [[Thermodynamic Bridge to Refrigeration - Refrigerant Tables, p-h Charts, and Subcooling-Superheating]].

## 1. Terms

- **$\log P$-$h$ chart:** Plots absolute pressure on a logarithmic vertical axis against specific enthalpy horizontally, turning $q_L$, $w_c$, and $q_H$ into horizontal lengths and equal pressure ratios into equal vertical heights.
- **Isoline geometry:** Isobars ($P=\text{const}$) are horizontal; isenthalps ($h=\text{const}$) are vertical; isotherms ($T=\text{const}$) are nearly vertical in subcooled liquid, horizontal in the dome, and curve down-right in vapor; isentropes ($s=\text{const}$) slope up-right with $(\partial P/\partial h)_s = 1/v$ and flatten at higher $T$; isochores ($v=\text{const}$) slope up-right flatter than isentropes.
- **Reference-state datums:** Only $\Delta h$ and $\Delta s$ enter cycle balances, so any single-datum table gives the same cycle results; mixing datums injects a fixed offset error ($148.14,\text{kJ/kg}$ for R-134a).

| Convention | Reference State | $h_f$ | $s_f$ | Typical Sources |
| :---- | :---- | :---- | :---- | :---- |
| **IIR** | Sat. liquid at $0^\circ\text{C}$ | $200.00,\text{kJ/kg}$ | $1.0000,\text{kJ/(kg}\cdot\text{K)}$ | Arora App. B, ASHRAE SI, SI $p$-$h$ charts |
| **ASHRAE / Cengel** | Sat. liquid at $-40^\circ\text{C}$ | $0.00,\text{kJ/kg}$ | $0.0000,\text{kJ/(kg}\cdot\text{K)}$ | Cengel Tables A-11 to A-13, US tables |

![[ref-bridge-02-ph-chart-isolines.webp|420]]
*R-134a $\log P$-$h$ isolines with dual IIR (bottom) and ASHRAE (top) enthalpy scales shifted by $148.14,\text{kJ/kg}$ (Arora Tables B.9.1 and B.9.2).*

- **Compressed-liquid approximation:** Subcooled liquid enthalpy is taken as $h(T,P)\approx h_f(T)$; the omitted $v_f(P-P_{\text{sat}})$ term is under $0.2,\text{kJ/kg}$ ($<0.1\%$).
- **Double interpolation:** When $P_2$ lies between tabulated superheated pressure blocks, interpolate $h$ at $s_1$ inside each bracketing block first, then interpolate linearly in pressure.
- **Isenthalpic throttling and flash gas:** Adiabatic, zero-work expansion holds $h_4=h_3$. Vapor boiled off to cool the remaining liquid to $T_e$ is **flash gas** ($x_4$); it provides zero cooling while adding coil volume and compressor flow. Expansion valves replace turbines because liquid $v_f$ is tiny and two-phase turbines suffer erosion and cost (used only in specialized transcritical $\text{CO}_2$ plants).

![[ref-bridge-03-throttling-flash-gas.webp|420]]
*Isenthalpic throttling ($3\to 4$) lever-rule split for R-134a and flash-gas comparison with R-717 (Arora Tables B.7.1 and B.9.1).*

- **Liquid subcooling:** Cooling liquid below $T_c$ to $T_{3'}=T_c-\Delta T_{\text{sub}}$ stops liquid-line flashing, lowers $x_4$, raises $q_L$, leaves $w_c$ and $v_1$ unchanged, and strictly raises COP for every refrigerant. Practical condensers achieve $3$ to $8^\circ\text{C}$ subcooling in flooded bottom tubes rather than a series subcooler that warms condenser cooling water.
- **Suction superheating:** Maintaining $4$ to $10^\circ\text{C}$ superheat prevents liquid slugging and gives a TXV bulb its control signal. Flatter isentropes mean superheating always raises $w_c$, $v_1$, and $T_2$.

| Superheating Type | Heat Source | $q_L$ | $w_c, v_1, T_2$ | Net Effect on COP |
| :---- | :---- | :---- | :---- | :---- |
| **Useful** | Inside evaporator / cooled space | Increases | All increase | Fluid-dependent: slight rise for R-134a (R-12); drop for R-717, R-22 |
| **Parasitic (non-useful)** | Uninsulated suction line outside space | Unchanged | All increase | Strictly decreases for every refrigerant |

![[ref-bridge-06-superheating-comparison.webp|420]]
*Flatter superheated isentrope on R-134a and percent COP change for useful versus parasitic superheating on R-134a and R-717 (Arora Sec. 3.5.3).*

- **Liquid-suction heat exchanger (LSHX):** Countercurrent exchanger where warm liquid subcools ($3\to 3'$) while cold suction vapor superheats ($1\to 1'$). Keeps the evaporator full of boiling two-phase refrigerant while stopping flashing and slugging. Helpful on halocarbons (R-134a, R-404A), but avoided on R-717 because ammonia already discharges above $110^\circ\text{C}$ and loses COP with superheat.

>
> [!tip] Quick fact On a fixed-displacement compressor, lowering $T_e$ by $10^\circ\text{C}$ cuts capacity roughly three times as much as raising $T_c$ by $10^\circ\text{C}$ ($-35.5\%$ vs. $-11.2\%$ on R-134a), because $v_1$ jumps exponentially as $P_e$ falls.

## 2. Formulas

Symbols: $P$ = absolute pressure ($\text{kPa}$ or $\text{bar}$); $T$ = absolute temperature ($\text{K}$); $h$ = enthalpy ($\text{kJ/kg}$); $s$ = entropy ($\text{kJ/(kg}\cdot\text{K)}$); $v$ = specific volume ($\text{m}^3/\text{kg}$); $x$ = quality; $\dot m$ = mass flow ($\text{kg/s}$); $\dot V_1$ = suction volume flow ($\text{m}^3/\text{s}$); $\dot Q_L, \dot Q_H$ = cooling capacity and condenser load ($\text{kW}$); $\eta_c$ = compressor isentropic efficiency.

### Chart slopes, throttling, and cycle metrics

$$\frac{dP_{\text{sat}}}{dT}=\frac{h_{fg}}{T,v_{fg}}, \qquad \left(\frac{\partial P}{\partial h}\right)_s=\frac{1}{v}, \qquad h(T,P)\approx h_f(T)+v_f,[P-P_{\text{sat}}(T)]\approx h_f(T)$$

$$h_4=h_3, \qquad x_4=\frac{h_3-h_{f4}}{h_{g4}-h_{f4}}, \qquad s_{\text{gen},3\text{-}4}=s_4-s_3, \qquad q_L=h_1-h_4=(1-x_4),h_{fg4}$$

$$w_{c,s}=h_{2s}-h_1, \qquad w_{c,a}=\frac{h_{2s}-h_1}{\eta_c}, \qquad q_H=h_2-h_3=q_L+w_c, \qquad \text{COP}_R=\frac{q_L}{w_c}$$

$$\dot m=\frac{\dot Q_L}{q_L}, \qquad \dot V_1=\dot m,v_1, \qquad \frac{\dot m}{\text{TR}}=\frac{3.516}{q_L},\text{kg/(s}\cdot\text{TR)}=\frac{211}{q_L},\text{kg/(min}\cdot\text{TR)}$$

PRC board constants ($1,\text{TR}=3.516,\text{kW}=211,\text{kJ/min}=12{,}000,\text{Btu/h}$; ASHRAE uses $3.517,\text{kW}$): $\text{kW/TR}=3.516/\text{COP}_R$, $\text{hp/TR}=4.715/\text{COP}_R\approx 4.71/\text{COP}_R$.

### Subcooling, superheating, LSHX, and operating shifts

![[ref-bridge-05-subcooling-ph-ts.webp|420]]
*Liquid subcooling ($6^\circ\text{C}$) on R-134a: $q_L$ grows by $h_3-h_{3'}$ while states 1 and 2 stay fixed (Arora Sec. 3.5.4).*

$$\Delta q_L=h_3-h_{3'}\approx c_{p,f}(T_c-T_{3'}), \qquad \text{COP}_{\text{sub}}=\text{COP}_{\text{base}}\left(1+\frac{h_3-h_{3'}}{h_1-h_4}\right)$$

Useful superheat raises COP if and only if $\Delta q_L/q_L > \Delta w_c/w_c$.

![[ref-bridge-07-lshx-ph.webp|420]]
*R-134a LSHX ($2.0/10.0,\text{bar}$): equal $8.50,\text{kJ/kg}$ bars give $5.76,\text{K}$ subcooling and $10.07,\text{K}$ superheating (Arora p. 110).*

$$h_3-h_{3'}=h_{1'}-h_1 ;\Longrightarrow; \Delta T_{\text{sub}}=\frac{c_{p,v}}{c_{p,f}},\Delta T_{\text{sup}}<\Delta T_{\text{sup}}, \qquad \frac{\dot Q_L'}{\dot Q_L}=\frac{q_L'}{q_L}\cdot\frac{v_1}{v_1'}$$

For an LSHX, $q_L=h_1-h_{4'}=h_{1'}-h_3$ and $w_c=h_{2'}-h_{1'}$.

![[ref-bridge-08-temp-shift-sensitivity.webp|420]]
*Fixed-displacement R-134a sensitivity to $-10^\circ\text{C}$ in $T_e$ versus $+10^\circ\text{C}$ in $T_c$ (Arora Tables B.9.1 and B.9.2).*

## 3. Worked answers

### Problem 1. IIR vs. ASHRAE datum and double interpolation (R-134a, $-10^\circ\text{C}/40^\circ\text{C}$)

Given (Arora Tables B.9.1, B.9.2, IIR): $P_1=2.006,\text{bar}$, $h_1=392.66,\text{kJ/kg}$, $s_1=1.7334,\text{kJ/(kg}\cdot\text{K)}$, $P_2=10.166,\text{bar}$, $h_3=256.41,\text{kJ/kg}$, $h_f(-40^\circ\text{C})=148.14,\text{kJ/kg}$.

- At $10.0,\text{bar}$ ($40^\circ\text{C}$: $419.99, 1.7139$; $50^\circ\text{C}$: $430.91, 1.7482$): $f_{10}=(1.7334-1.7139)/(1.7482-1.7139)=0.5685$, $h_{10}=426.20,\text{kJ/kg}$
- At $12.0,\text{bar}$ ($50^\circ\text{C}$: $426.51, 1.7226$; $60^\circ\text{C}$: $437.83, 1.7571$): $f_{12}=(1.7334-1.7226)/(1.7571-1.7226)=0.3130$, $h_{12}=430.05,\text{kJ/kg}$
- At $10.166,\text{bar}$ ($f_P=0.0830$): $h_2=426.20+0.0830(430.05-426.20)=\boxed{426.52,\text{kJ/kg}}$
- $q_L=392.66-256.41=\boxed{136.25,\text{kJ/kg}}$, $w_c=426.52-392.66=\boxed{33.86,\text{kJ/kg}}$, $\text{COP}_R=136.25/33.86=\boxed{4.024}$
- Mixing IIR $h_1$ with ASHRAE $h_3=108.27,\text{kJ/kg}$ gives $q_L=284.39,\text{kJ/kg}$ ($\boxed{+148.14,\text{kJ/kg},\ +108.7\%}$ error)

### Problem 2. Flash-gas quality and throttling irreversibility ($40^\circ\text{C}\to -10^\circ\text{C}$)

Given: R-134a $h_3=256.41$, $s_3=1.1905$, $h_{f4}=186.70$, $h_{g4}=392.66,\text{kJ/kg}$, $s_{f4}=0.9506$, $s_{g4}=1.7334,\text{kJ/(kg}\cdot\text{K)}$; R-717 $h_3=390.6$, $s_3=1.6437$, $h_{f4}=154.2$, $h_{g4}=1450.2,\text{kJ/kg}$, $s_{f4}=0.8296$, $s_{g4}=5.7550,\text{kJ/(kg}\cdot\text{K)}$.

- R-134a: $x_4=(256.41-186.70)/(392.66-186.70)=\boxed{33.85\%}$ flash gas ($66.15\%$ liquid)
- $s_4=0.9506+0.3385(1.7334-0.9506)=1.2155,\text{kJ/(kg}\cdot\text{K)}$, $s_{\text{gen}}=1.2155-1.1905=\boxed{0.0250,\text{kJ/(kg}\cdot\text{K)}}$
- R-717: $x_4=(390.6-154.2)/(1450.2-154.2)=\boxed{18.24\%}$ flash gas ($81.76\%$ liquid)
- $s_4=0.8296+0.1824(5.7550-0.8296)=1.7280,\text{kJ/(kg}\cdot\text{K)}$, $s_{\text{gen}}=1.7280-1.6437=\boxed{0.0843,\text{kJ/(kg}\cdot\text{K)}}$

### Problem 3. Ideal vs. actual 15 TR R-134a cycle ($\eta_c=0.80$)

Given: $15,\text{TR}$, $q_L=136.25,\text{kJ/kg}$, $w_{c,s}=33.86,\text{kJ/kg}$, $h_1=392.66,\text{kJ/kg}$, $v_1=0.09959,\text{m}^3/\text{kg}$, $\eta_c=0.80$.

- $\dot Q_L=15\times 3.516=52.74,\text{kW}$, $\dot m=52.74/136.25=\boxed{0.3871,\text{kg/s}}$
- $\dot V_1=0.3871\times 0.09959=0.03855,\text{m}^3/\text{s}=\boxed{2.313,\text{m}^3/\text{min}}$
- Ideal: $\dot W_s=0.3871\times 33.86=\boxed{13.11,\text{kW}}$, $\dot Q_{H,s}=\boxed{65.85,\text{kW}}$, $\text{COP}_s=\boxed{4.024}$, $\text{kW/TR}=\boxed{0.874}$
- Actual: $w_{c,a}=33.86/0.80=42.325,\text{kJ/kg}$, $\dot W_a=0.3871\times 42.325=\boxed{16.38,\text{kW}}$, $\dot Q_{H,a}=\boxed{69.12,\text{kW}}$
- $\text{COP}_a=136.25/42.325=\boxed{3.219}$, $\text{kW/TR}=16.38/15=\boxed{1.092}$

### Problem 4. Liquid subcooling by $6^\circ\text{C}$ ($40^\circ\text{C}\to 34^\circ\text{C}$)

Given: R-134a $h_1=392.66$, $w_c=33.86$, $h_{3'}=h_f(34^\circ\text{C})=247.54,\text{kJ/kg}$; R-717 $h_1=1450.2$, $w_c=249.7$, $h_{3'}=361.2,\text{kJ/kg}$.

- R-134a: $q_L'=392.66-247.54=145.12,\text{kJ/kg}$ ($+6.51\%$), $x_{4'}=(247.54-186.70)/205.96=\boxed{29.54\%}$
- $\text{COP}'=145.12/33.86=\boxed{4.286\ (+6.51\%)}$
- R-717: $q_L'=1450.2-361.2=1089.0,\text{kJ/kg}$ ($+2.77\%$), $x_{4'}=(361.2-154.2)/1296.0=\boxed{15.97\%}$
- $\text{COP}'=1089.0/249.7=\boxed{4.361\ (+2.77\%)}$

### Problem 5. Suction superheating and LSHX balance (R-134a, $2.0/10.0,\text{bar}$)

Given: $t_{\text{sat},e}=-10.07^\circ\text{C}$, $t_{\text{sat},c}=39.39^\circ\text{C}$, $h_1=392.71$, $h_{1'}(0^\circ\text{C})=401.21$, $h_3=255.50$, $h_{f4}=186.61$, $h_{fg4}=206.10$, $h_{2'}=436.55,\text{kJ/kg}$; base $\text{COP}=4.086$; $h_f(32^\circ\text{C})=244.62$, $h_f(34^\circ\text{C})=247.54,\text{kJ/kg}$.

- $w_c'=436.55-401.21=35.34,\text{kJ/kg}$; parasitic $\text{COP}_{\text{par}}=(392.71-255.50)/35.34=\boxed{3.883\ (-4.97\%)}$
- LSHX: $q_{\text{hx}}=401.21-392.71=8.50,\text{kJ/kg}$, $h_{3'}=255.50-8.50=247.00,\text{kJ/kg}$
- $T_{3'}=32+[(247.00-244.62)/(247.54-244.62)](http://2)=\boxed{33.63^\circ\text{C}}$ ($5.76,\text{K}$ subcool vs. $10.07,\text{K}$ superheat)
- $x_{4'}=(247.00-186.61)/206.10=\boxed{29.30\%}$, $\text{COP}_{\text{LSHX}}=(392.71-247.00)/35.34=\boxed{4.123\ (+0.92\%)}$

### Problem 6. Evaporator drop ($-10^\circ\text{C}$) vs. condenser rise ($+10^\circ\text{C}$) on R-134a

Given: Constant $\dot V_1=0.030,\text{m}^3/\text{s}$; base ($-10^\circ\text{C}/40^\circ\text{C}$): $v_1=0.09959,\text{m}^3/\text{kg}$, $q_L=136.25,\text{kJ/kg}$, $\text{COP}=4.024$. Case A ($-20^\circ\text{C}/40^\circ\text{C}$): $v_1=0.14739,\text{m}^3/\text{kg}$, $q_L=130.14$, $w_c=42.49,\text{kJ/kg}$. Case B ($-10^\circ\text{C}/50^\circ\text{C}$): $q_L=121.04$, $w_c=39.28,\text{kJ/kg}$.

- Base: $\dot m=0.030/0.09959=0.3012,\text{kg/s}$, $\dot Q_L=0.3012\times 136.25=\boxed{41.04,\text{kW}}$
- Case A (lower $T_e$): $\dot m_A=0.030/0.14739=0.2035,\text{kg/s}$, $\dot Q_{L,A}=\boxed{26.49,\text{kW}\ (-35.5\%)}$, $\text{COP}_A=\boxed{3.063\ (-23.9\%)}$
- Case B (higher $T_c$): $\dot m_B=0.3012,\text{kg/s}$, $\dot Q_{L,B}=\boxed{36.46,\text{kW}\ (-11.2\%)}$, $\text{COP}_B=\boxed{3.081\ (-23.4\%)}$

## 4. Traps

- **Mixing IIR and ASHRAE tables:** Subtracting ASHRAE $h_3$ ($0$ at $-40^\circ\text{C}$) from IIR $h_1$ ($200$ at $0^\circ\text{C}$) adds $148.14,\text{kJ/kg}$ of phantom cooling on R-134a. Keep every state on one datum.
- **Confusing $w_c$ with $\dot W$ under subcooling:** Subcooling leaves $w_c$ ($\text{kJ/kg}$) unchanged because states 1 and 2 stay fixed; total power $\dot W$ ($\text{kW}$) for fixed tonnage drops only because $\dot m$ drops.
- **Treating suction-line superheating as useful cooling:** Heat absorbed outside the cooled space adds zero cooling to $q_L$ while raising $w_c$, $v_1$, and $T_2$, so COP always drops.
- **Assuming useful superheating always raises COP:** Older board keys generalize R-12; useful superheating slightly raises COP on R-134a and R-12, but lowers COP on R-717 and R-22.
- **Assuming $\Delta T_{\text{sub}}=\Delta T_{\text{sup}}$ in an LSHX:** Because $c_{p,f}>c_{p,v}$, equal enthalpy transfer yields fewer degrees of liquid subcooling than vapor superheating.
- **Swapping flash gas and liquid fraction:** $x_4=(h_3-h_{f4})/h_{fg4}$ is flash gas (vapor); useful liquid entering the evaporator is $1-x_4$.
- **Multiplying by $\eta_c$ instead of dividing:** Actual compressor work is $w_{c,a}=w_{c,s}/\eta_c > w_{c,s}$.
- **Using Celsius in Carnot checks:** Convert $T_e$ and $T_c$ to Kelvin ($T+273.15$) before checking $\text{COP}_R < T_e/(T_c-T_e)$.
- **Underestimating the capacity hit of lower $T_e$:** Lowering $T_e$ expands $v_1$ rapidly via Clapeyron, cutting fixed-displacement capacity roughly three times faster per degree than raising $T_c$.
- **Using $h_2$ instead of $h_3$ at the expansion valve:** Condenser outlet liquid (state 3) feeds the valve, so $h_4=h_3$.
- **Mixing seconds and minutes in mass flow per TR:** $3.516/q_L$ gives $\text{kg/(s}\cdot\text{TR)}$, whereas $211/q_L$ gives $\text{kg/(min}\cdot\text{TR)}$; mixing them causes a factor-of-60 error in $\dot V_1$.
- **Specifying an LSHX on ammonia (R-717):** Ammonia already discharges above $110^\circ\text{C}$; an LSHX pushes discharge oil toward coking while lowering COP.
