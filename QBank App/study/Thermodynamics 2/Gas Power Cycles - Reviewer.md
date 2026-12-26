---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Thermodynamics 2
topic: "Gas power cycles"
drill: thermo2-gas-power-cycles
board-subject: PIPE
tags:
  - thermodynamics-2
  - gas-power-cycles
  - reviewer
---

# Gas Power Cycles - Reviewer

> [!abstract] What this lesson asks for
> - Air-standard assumptions and reciprocating-engine geometry ($D$, $L$, $V_c$, $V_D$, $c$, $r_k$, MEP).
> - Otto, Diesel, and dual cycles: processes, temperatures, heat transfer, net work, thermal efficiency, and MEP.
> - Ideal and actual Brayton cycles: $r_p$, $BWR$, $r_{p,\text{opt}}$, $e_c$, $e_t$, and Table A-17 relative pressure $P_r$.
> - Regeneration ($T_4>T_2$), intercooling, reheating, Ericsson and Stirling cycles, and octane vs. cetane numbers.

Full treatment, derivations and every worked step: [[Gas Power Cycles]].

## 1. Terms

- **Internal combustion (IC) engine:** fuel burns inside the work-producing unit so combustion products form the working fluid (gasoline, diesel, gas turbines). **External combustion** transfers heat through a wall (Rankine steam plant).
- **Air-standard assumptions:** ideal-gas air circulates in an internally reversible closed loop; combustion and exhaust become external heat addition and rejection. **Cold-air-standard** adds constant room-temperature specific heats ($c_p=1.005$, $c_v=0.718$, $R=0.287\ \text{kJ/kg}\cdot\text{K}$, $k=1.4$).
- **Cylinder geometry:** **bore** $D$ (diameter), **stroke** $L$ (piston travel), **TDC** (minimum volume, **clearance** $V_c$), **BDC** (maximum volume $V_1=V_D+V_c$), **displacement** $V_D=V_1-V_2=\tfrac{\pi}{4}D^2 L$.
- **Compression ratio ($r_k$):** volume ratio $V_1/V_2$. **Percent clearance ($c$):** $V_c/V_D$.
- **Mean effective pressure (MEP, $P_m$):** constant pressure acting over one stroke that gives the same net work as the cycle.

![[2.2-11-reciprocating-geometry.png|420]]
*Cylinder geometry ($D$, $L$, TDC, BDC, $V_c$, $V_D$) and equal-area MEP rectangle on $P$-$V$ coordinates.*

- **Cutoff ratio ($r_c$):** volume ratio across constant-pressure heat addition ($V_3/V_2$ in Diesel, $V_4/V_3$ in dual), measuring fuel load. **Expansion ratio ($r_e$):** volume ratio across isentropic expansion ($V_4/V_3$ in Diesel).
- **Back work ratio ($BWR$):** $W_C/W_t$, typically 40 to 60 % in gas turbines (compressing gas) versus about 1 % in Rankine pumps.
- **Regenerator (recuperator):** counter-flow heat exchanger using exhaust gas to preheat compressed air; helpful only when $T_4>T_2$.
- **Intercooling and reheating:** intercooling lowers compression work ($\int v,dP$ drops); reheating raises turbine work. Alone, either lowers efficiency; paired with regeneration, both raise efficiency.
- **Ericsson and Stirling cycles:** isothermal compression and expansion with ideal regeneration at constant pressure (Ericsson) or constant volume (Stirling); both reach Carnot efficiency $1-T_L/T_H$.
- **Octane and cetane numbers:** **octane** rates spark-ignition knock resistance (% iso-octane in iso-octane/n-heptane; limits $r_k\approx 8\text{-}12$). **Cetane** rates diesel ignition quality (% n-cetane matching ignition delay; air-only compression allows $r_k\approx 14\text{-}22$).[^1]

| Cycle | Processes (compression / heat in / expansion / heat out) | Application |
| :---- | :---- | :---- |
| Otto | isentropic / $V=\text{const}$ / isentropic / $V=\text{const}$ | Spark-ignition |
| Diesel | isentropic / $P=\text{const}$ / isentropic / $V=\text{const}$ | Compression-ignition |
| Dual (5 states) | isentropic / $V=\text{const}$ (2-3) + $P=\text{const}$ (3-4) / isentropic / $V=\text{const}$ | High-speed diesel |
| Brayton | isentropic / $P=\text{const}$ / isentropic / $P=\text{const}$ | Gas turbine |

> [!tip] Quick fact Same $r_k$ and heat input: **Otto > dual > Diesel**. Same peak $P$ and $T$: **Diesel > dual > Otto**.

## 2. Formulas

Cold air constants: $c_p=1.005\ \text{kJ/kg}\cdot\text{K}$, $c_v=0.718\ \text{kJ/kg}\cdot\text{K}$, $R=0.287\ \text{kJ/kg}\cdot\text{K}$, $k=1.4$ ($k-1=0.4$, $(k-1)/k=0.2857$). Units: $T$ in K, $P$ in kPa, $v$ in $\text{m}^3/\text{kg}$, $q$ and $w$ in $\text{kJ/kg}$.

### Geometry and Otto cycle

$$r_k=\frac{V_1}{V_2}=1+\frac{1}{c}, \quad c=\frac{V_c}{V_D}=\frac{1}{r_k-1}, \quad P_m=\frac{w_{\text{net}}}{v_1-v_2}$$

![[2.2-01-capote-otto-pv-ts.png|420]]
*Otto cycle on $P$-$V$ and $T$-$s$ diagrams. Capote & Mandawe p. 201.*

$$q_A=c_v(T_3-T_2), \quad q_R=c_v(T_4-T_1), \quad e=1-\frac{1}{r_k^{k-1}}, \quad \frac{T_2}{T_1}=\frac{T_3}{T_4}=r_k^{k-1}$$

### Diesel and dual cycles

![[2.2-06-diesel-cycle-pv-ts.png|420]]
*Diesel cycle on $P$-$V$ and $T$-$s$ diagrams. Agulan L4.0, slide 8.*

$$r_c=\frac{V_3}{V_2}=\frac{T_3}{T_2}, \quad r_k=r_c r_e, \quad q_A=c_p(T_3-T_2), \quad q_R=c_v(T_4-T_1), \quad T_4=T_1 r_c^k$$ $$e_{\text{Diesel}}=1-\frac{1}{r_k^{k-1}}\cdot\frac{r_c^k-1}{k(r_c-1)}$$ For fuel cutoff at $p\ \%$ of stroke: $r_c=1+(p/100)(r_k-1)$.

![[2.2-03-capote-dual-pv-ts.png|420]]
*Dual cycle on $P$-$V$ and $T$-$s$ diagrams ($Q_x$ at $V=\text{const}$, $Q_y$ at $P=\text{const}$). Capote & Mandawe p. 203.*

$$r_p=\frac{P_3}{P_2}=\frac{T_3}{T_2}, \quad r_c=\frac{V_4}{V_3}=\frac{T_4}{T_3}, \quad T_5=T_1 r_p r_c^k$$ $$q_A=c_v(T_3-T_2)+c_p(T_4-T_3), \quad e_{\text{dual}}=1-\frac{1}{r_k^{k-1}}\cdot\frac{r_p r_c^k-1}{(r_p-1)+r_p k(r_c-1)}$$

### Brayton cycle and modifications

![[2.2-08-brayton-processes-ts-pv.png|420]]
*Ideal Brayton cycle on $T$-$s$ and $P$-$v$ diagrams. Agulan L5.0, slide 11.*

$$r_p=\frac{P_2}{P_1}=\frac{P_3}{P_4}, \quad \frac{T_{2s}}{T_1}=\frac{T_3}{T_{4s}}=r_p^{(k-1)/k}, \quad e=1-\frac{1}{r_p^{(k-1)/k}}$$ $$w_C=c_p(T_2-T_1), \quad w_t=c_p(T_3-T_4), \quad BWR=\frac{w_C}{w_t}, \quad \dot{m}=\frac{P_1\dot{V}_1}{R T_1}$$

- **Max net work:** $r_{p,\text{opt}}=(T_3/T_1)^{k/[2(k-1)]}$, at $T_2=T_4=\sqrt{T_1 T_3}$.
- **Table A-17 (variable $c_p$):** $P_{r2}/P_{r1}=P_2/P_1$, $P_{r4}/P_{r3}=P_4/P_3$; read $h$ at $P_r$.
- **Machine efficiencies:** $e_c=(h_{2s}-h_1)/(h_{2a}-h_1)=w_{C,s}/w_{C,a}$; $e_t=(h_3-h_{4a})/(h_3-h_{4s})=w_{t,a}/w_{t,s}$.
- **Two-stage intercooling or reheating:** optimum intermediate pressure $P_x=\sqrt{P_1 P_2}$.

![[2.2-09-brayton-regeneration-ts.png|420]]
*Brayton cycle with regeneration on $T$-$s$ coordinates; 5' is the ideal limit. Agulan L5.0, slide 20.*

$$\varepsilon=\frac{h_5-h_2}{h_4-h_2}\approx\frac{T_5-T_2}{T_4-T_2}, \quad q_A=c_p(T_3-T_5), \quad e_{\text{ideal regen}}=1-\frac{T_1}{T_3}r_p^{(k-1)/k}$$

## 3. Worked answers

**1. Otto cycle.** Given: $r_k=8$, $P_1=100\ \text{kPa}$, $T_1=300\ \text{K}$, $q_A=800\ \text{kJ/kg}$. $T_2=(300\ \text{K})(8)^{0.4}=689.2\ \text{K}$; $P_2=(100\ \text{kPa})(8)^{1.4}=1837.9\ \text{kPa}$ $T_3=689.2+800/0.718=1803.4\ \text{K}$; $P_3=(1837.9)(1803.4/689.2)=4809\ \text{kPa}$ $T_4=1803.4/8^{0.4}=785.0\ \text{K}$; $q_R=(0.718)(785.0-300)=348.2\ \text{kJ/kg}$ $w_{\text{net}}=800-348.2=451.8\ \text{kJ/kg}$; $e=451.8/800=0.5647$ ($1-8^{-0.4}=0.5647$) $v_1=(0.287)(300)/100=0.8610\ \text{m}^3/\text{kg}$; $v_2=0.8610/8=0.1076\ \text{m}^3/\text{kg}$ $P_m=451.8/(0.8610-0.1076)=599.7\ \text{kPa}$; $c=1/(8-1)=0.1429$ $\boxed{w_{\text{net}}=451.8\ \text{kJ/kg},\ e=56.5\ \%,\ P_m=599.7\ \text{kPa},\ c=14.3\ \%}$

**2. Diesel cycle.** Given: $r_k=18$, $r_c=2$, $P_1=100\ \text{kPa}$, $T_1=300\ \text{K}$. $T_2=(300)(18)^{0.4}=953.3\ \text{K}$; $T_3=(953.3)(2)=1906.6\ \text{K}$; $T_4=(300)(2)^{1.4}=791.7\ \text{K}$ $q_A=(1.005)(1906.6-953.3)=958.1\ \text{kJ/kg}$; $q_R=(0.718)(791.7-300)=353.0\ \text{kJ/kg}$ $w_{\text{net}}=958.1-353.0=605.0\ \text{kJ/kg}$; $e=605.0/958.1=0.6315$ $v_1=0.8610\ \text{m}^3/\text{kg}$; $v_2=0.8610/18=0.04783\ \text{m}^3/\text{kg}$; $P_m=605.0/(0.8610-0.04783)=744.0\ \text{kPa}$ $\boxed{q_A=958.1\ \text{kJ/kg},\ w_{\text{net}}=605.0\ \text{kJ/kg},\ e=63.2\ \%,\ P_m=744\ \text{kPa}}$

**3. Dual cycle.** Given: $r_k=16$, $r_p=1.5$, $r_c=1.6$, $P_1=100\ \text{kPa}$, $T_1=300\ \text{K}$. $T_2=(300)(16)^{0.4}=909.4\ \text{K}$; $T_3=(1.5)(909.4)=1364.1\ \text{K}$; $T_4=(1.6)(1364.1)=2182.6\ \text{K}$ $q_A=(0.718)(1364.1-909.4)+(1.005)(2182.6-1364.1)=326.5+822.6=1149.1\ \text{kJ/kg}$ $T_5=(300)(1.5)(1.6)^{1.4}=868.9\ \text{K}$; $q_R=(0.718)(868.9-300)=408.5\ \text{kJ/kg}$ $w_{\text{net}}=1149.1-408.5=740.6\ \text{kJ/kg}$; $e=740.6/1149.1=0.6445$ $\boxed{q_A=1149.1\ \text{kJ/kg},\ w_{\text{net}}=740.6\ \text{kJ/kg},\ e=64.5\ \%}$

**4. Ideal Brayton + regeneration.** Given: $r_p=8$, $T_1=300\ \text{K}$, $T_3=1300\ \text{K}$; add $\varepsilon=0.80$ and $\varepsilon=1$. $8^{0.2857}=1.8114$; $T_2=(300)(1.8114)=543.4\ \text{K}$; $T_4=1300/1.8114=717.7\ \text{K}$ $w_C=(1.005)(543.4-300)=244.7\ \text{kJ/kg}$; $w_t=(1.005)(1300-717.7)=585.3\ \text{kJ/kg}$; $w_{\text{net}}=340.6\ \text{kJ/kg}$ $BWR=244.7/585.3=0.4180$; $e=1-1/1.8114=0.4480$; $r_{p,\text{opt}}=(1300/300)^{1.75}=13.0$ $\varepsilon=0.80$: $T_5=543.4+0.80(717.7-543.4)=682.8\ \text{K}$; $q_A=(1.005)(1300-682.8)=620.3\ \text{kJ/kg}$; $e=340.6/620.3=0.5491$ $\varepsilon=1$: $e=1-(300/1300)(1.8114)=0.5820$ $\boxed{BWR=41.8\ \%,\ e=44.8\ \%,\ r_{p,\text{opt}}=13.0;\ e_{\text{reg},0.80}=54.9\ \%,\ e_{\text{reg},1}=58.2\ \%}$

**5. Ideal and actual Brayton (Table A-17).** Given: $P_1=100\ \text{kPa}$, $T_1=300\ \text{K}$, $\dot{V}_1=5\ \text{m}^3/\text{s}$, $r_p=10$, $T_3=1400\ \text{K}$; then $e_c=e_t=0.80$. Table A-17: $h_1=300.19\ \text{kJ/kg}$, $P_{r1}=1.3860$; $h_3=1515.42\ \text{kJ/kg}$, $P_{r3}=450.5$ $P_{r2}=13.860\Rightarrow h_{2s}=579.87\ \text{kJ/kg}$; $P_{r4}=45.05\Rightarrow h_{4s}=808.50\ \text{kJ/kg}$ Ideal: $w_{C,s}=279.68$, $w_{t,s}=706.92$, $q_{A,s}=935.55$, $w_{\text{net},s}=427.24\ \text{kJ/kg}$ $\dot{m}=(100)(5)/[(0.287)(300)]=5.807\ \text{kg/s}$; $\dot{W}_{\text{net},s}=(5.807)(427.24)=2481\ \text{kW}$ Actual: $w_{C,a}=279.68/0.80=349.60\ \text{kJ/kg}$; $h_{2a}=649.79\ \text{kJ/kg}$; $w_{t,a}=0.80(706.92)=565.54\ \text{kJ/kg}$ $q_{A,a}=1515.42-649.79=865.63\ \text{kJ/kg}$; $w_{\text{net},a}=215.94\ \text{kJ/kg}$; $\dot{W}_{\text{net},a}=1254\ \text{kW}$ $\boxed{\text{Ideal: } e=45.7\ \%,\ BWR=39.6\ \%,\ 2481\ \text{kW};\quad \text{Actual: } e=24.9\ \%,\ BWR=61.8\ \%,\ 1254\ \text{kW}}$

## 4. Traps

- **Volume vs. pressure ratio:** $r_k=V_1/V_2$ is a volume ratio (Otto, Diesel, dual); $r_p=P_2/P_1$ is a pressure ratio (Brayton), with $r_p=r_k^k$ for isentropic compression.
- **Wrong specific heat:** use $c_v$ for constant-volume heat and $c_p$ for constant-pressure heat (Diesel $q_A$ uses $c_p$, $q_R$ uses $c_v$). Some Philippine reviewers use $c_p=1.0062$ and $c_v=0.7186\ \text{kJ/kg}\cdot\text{K}$, shifting answers only in the third digit.
- **Celsius in ratios:** convert all temperatures to kelvin before using isentropic ratios, Carnot bounds, or $Pv=RT$.
- **MEP denominator:** divide net work by displacement $V_1-V_2$, never by total volume $V_1$.
- **Diesel cutoff exponent:** use $r_c^k$ in the numerator and $k(r_c-1)$ in the denominator, not $r_c^{k-1}$.
- **Dual-cycle state count:** five states total (state 3 ends $V=\text{const}$ heating, state 4 ends $P=\text{const}$ heating, state 5 is exhaust).
- **Efficiency direction:** compressor $e_c=w_{C,s}/w_{C,a}$ (ideal over actual); turbine $e_t=w_{t,a}/w_{t,s}$ (actual over ideal).
- **Regeneration cutoff:** useless above $r_{p,\text{opt}}$, where $T_4<T_2$ and the exchanger cools compressed air.
- **Variable specific heats:** use $P_{r2}/P_{r1}=P_2/P_1$ with Table A-17, never $T_2/T_1=r_p^{(k-1)/k}$.
- **Intercooling or reheating alone:** lowers thermal efficiency unless paired with regeneration.
- **Octane vs. cetane:** gasoline needs high octane (resists knock); diesel needs high cetane (ignites readily). Spark-ignition engines also run on LPG, CNG, biogas, and alcohols, not only gasoline.

[^1]: Capote & Mandawe p. 204 appends "which when made to act against the engine piston will produce the work of the cycle" to the cetane definition; that phrase belongs to mean effective pressure.
