---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Thermodynamics 1
topic: "Second law, entropy & availability"
drill: thermo1-entropy
board-subject: PIPE
tags:
  - thermodynamics-1
  - entropy
  - second-law
  - reviewer
---

# Entropy - Reviewer

> [!abstract] What this lesson asks for
> - Evaluate entropy change $\Delta S$ and entropy generation $S_{\text{gen}}$ for isothermal reservoirs, finite-$\Delta T$ heat transfer, and closed mixing or quenching problems.
> - Look up steam and refrigerant entropy from property tables, solve quality $x$ inside the dome, approximate compressed liquids at $T$, and read $T$-$s$ and $h$-$s$ (Mollier) diagrams.
> - Compute ideal-gas entropy change using constant specific heats or Table A-17 $s^\circ$, and find final states after isentropic processes using $k$, $P_r$, or $v_r$.
> - Calculate reversible steady-flow work, compare compression modes, and find optimal interstage pressure $P_x$ for multistage intercooled compression.
> - Apply isentropic efficiencies ($\eta_T, \eta_C, \eta_P, \eta_N$) to steady-flow turbines, compressors, pumps, and nozzles to find actual exit states and power.
> - Compute entropy generation in control volumes, irreversibility via Gouy-Stodola ($I = T_0 S_{\text{gen}}$), and Second-Law efficiency $\eta_{II}$.

Full treatment, derivations, and every worked step: [[Entropy]].

## 1. Terms

- **Clausius inequality:** For any cyclic process (reversible or irreversible), $\oint \delta Q/T \le 0$. Equality holds for internally reversible cycles, which defines entropy as a property.
- **Entropy ($S, s$):** Extensive property ($S$, kJ/K) or specific property ($s$, kJ/(kg$\cdot$K)) whose change between two states is independent of path: $dS = (\delta Q/T)_{\text{int rev}}$.
- **Entropy generation ($S_{\text{gen}}$):** Entropy created inside a system or isolated universe by irreversibilities (friction, unrestrained expansion, mixing, finite-$\Delta T$ heat transfer). Always $S_{\text{gen}} \ge 0$.
- **Increase of Entropy Principle:** The entropy of an isolated system never decreases ($\Delta S_{\text{isolated}} = S_{\text{gen}} \ge 0$); a negative $S_{\text{gen}}$ indicates an impossible process.
- **Isentropic process:** A process with constant entropy ($s_2 = s_1$). An adiabatic process ($Q = 0$) is isentropic only if it is also internally reversible.
- **Mollier ($h$-$s$) diagram:** Enthalpy versus entropy plot widely used for steam turbines because vertical distance represents ideal or actual work per unit mass ($h_1 - h_2$).
- **Third Law of Thermodynamics:** The entropy of a pure crystalline substance at absolute zero temperature ($0\ \text{K}$ or $0\ ^\circ\text{R}$) is zero ($S = k \ln 1 = 0$).
- **Isentropic efficiency ($\eta_T, \eta_C, \eta_P, \eta_N$):** Ratio comparing actual device performance against an adiabatic reversible device between the same inlet state and exit pressure.
- **Dead state and exergy ($\phi, \psi$):** The dead state is equilibrium with the environment $(T_0, P_0)$ at rest and zero elevation. Nonflow exergy $\phi$ is maximum useful work of a closed mass; flow exergy $\psi$ is maximum useful work of a steady stream.
- **Irreversibility ($I$) and Second-Law efficiency ($\eta_{II}$):** Irreversibility (exergy destroyed) is lost work potential, $I = W_{\text{rev}} - W_u = T_0 S_{\text{gen}}$. Second-Law efficiency compares actual performance to the reversible limit ($\eta_{II} = \eta_{\text{th}}/\eta_{\text{th,rev}} = W_u/W_{\text{rev}}$).

>
> [!tip] Quick fact Default dead state when unstated: $T_0 = 25\ ^\circ\text{C} = 298.15\ \text{K}$ ($77\ ^\circ\text{F} = 537\ ^\circ\text{R}$) and $P_0 = 101.325\ \text{kPa}$ ($14.7\ \text{psia}$). Boltzmann constant: $k = 1.3806 \times 10^{-23}\ \text{J/K}$.

![[1.8-01-clausius-and-increase-of-entropy.png|420]]
*Path-independent entropy change between states 1 and 2 (left) and positive entropy generation across a finite temperature difference (right). Çengel Ch. 7.*

## 2. Formulas

Symbols: $T, T_0$ absolute temperature (K or $^\circ$R); $P$ absolute pressure (kPa or psia); $v$ specific volume ($\text{m}^3$/kg); $h, u$ specific enthalpy and internal energy (kJ/kg); $s$ specific entropy (kJ/(kg$\cdot$K)); $Q, W, I$ (kJ or Btu); $\dot{m}$ mass flow rate (kg/s).

### Clausius inequality, Increase of Entropy, and pure substances

$$\oint \frac{\delta Q}{T} \le 0, \qquad dS = \left(\frac{\delta Q}{T}\right)_{\text{int rev}}, \qquad \Delta S_{\text{isothermal}} = \frac{Q}{T_0}$$

$$S_{\text{gen}} = \Delta S_{\text{total}} = \Delta S_{\text{sys}} + \Delta S_{\text{surr}} \ge 0$$

$$s = s_f + x s_{fg}, \qquad x = \frac{s - s_f}{s_{fg}}, \qquad s_{\text{comp liq}}(P, T) \approx s_{f @ T}$$

![[1.8-02-ts-hs-mollier-diagrams.png|420]]
*$T$-$s$ diagram showing saturation dome, constant-pressure line, and Carnot cycle area (left), alongside the $h$-$s$ Mollier diagram (right). Çengel Ch. 7.*

### Microscopic entropy, $T,ds$ relations, liquids, solids, and ideal gases

$$S = k \ln W, \qquad T,ds = du + P,dv, \qquad T,ds = dh - v,dP$$

$$\Delta s_{\text{incomp}} = c_{\text{avg}} \ln \frac{T_2}{T_1} \qquad (\Delta s = 0 \implies T_2 = T_1)$$

$$\Delta s = c_v \ln \frac{T_2}{T_1} + R \ln \frac{v_2}{v_1} = c_p \ln \frac{T_2}{T_1} - R \ln \frac{P_2}{P_1} \qquad (\text{constant } c_p, c_v)$$

$$\Delta s = s^\circ_2 - s^\circ_1 - R \ln \frac{P_2}{P_1} \qquad (\text{variable } c_p,\ \text{Table A-17})$$

$$\frac{T_2}{T_1} = \left(\frac{v_1}{v_2}\right)^{k-1} = \left(\frac{P_2}{P_1}\right)^{(k-1)/k}, \qquad \frac{P_2}{P_1} = \frac{P_{r2}}{P_{r1}}, \qquad \frac{v_2}{v_1} = \frac{v_{r2}}{v_{r1}} \qquad (\text{isentropic})$$

![[1.8-04-ideal-gas-entropy-isentropic.png|420]]
*Ideal-gas process curves on the $T$-$s$ plane from a common state (left) and exact Table A-17 $s^\circ(T)$ versus constant $c_p$ (right). Çengel Ch. 7.*

### Reversible steady-flow work and multistage compression

$$w_{\text{rev}} = -\int_1^2 v,dP - \Delta\text{ke} - \Delta\text{pe}, \qquad w_{\text{pump,rev}} = v(P_2 - P_1)$$

$$w_{\text{comp,in}} = \frac{n R T_1}{n - 1}\left[\left(\frac{P_2}{P_1}\right)^{(n-1)/n} - 1\right], \qquad w_{\text{iso}} = R T \ln \frac{P_2}{P_1}, \qquad P_x = \sqrt{P_1 P_2}$$

Use $n = k$ for isentropic compression and $1 < n < k$ for polytropic compression. For $N$ equal intercooled stages, $r_p = (P_2/P_1)^{1/N}$ and $w_{\text{total}} = N w_{\text{stage}}$.

![[1.8-05-compressor-work-intercooling.png|420]]
*Reduction of steady-flow compressor work $\int v,dP$ from isentropic through polytropic to isothermal (left) and two-stage intercooling (right). Çengel Ch. 7.*

### Isentropic efficiencies, entropy balance, and exergy

$$\eta_T = \frac{h_1 - h_{2a}}{h_1 - h_{2s}}, \qquad \eta_C = \frac{h_{2s} - h_1}{h_{2a} - h_1}, \qquad \eta_P = \frac{v(P_2 - P_1)}{h_{2a} - h_1}, \qquad \eta_N = \frac{V_{2a}^2}{V_{2s}^2}$$

$$\sum \frac{Q_k}{T_k} + S_{\text{gen}} = \Delta S_{\text{sys}} \quad (\text{closed}), \qquad \dot{S}_{\text{gen}} = \sum \dot{m}_e s_e - \sum \dot{m}_i s_i - \sum \frac{\dot{Q}_k}{T_k} \quad (\text{steady CV})$$

$$\phi = (u - u_0) + P_0(v - v_0) - T_0(s - s_0) + \text{ke} + \text{pe}, \qquad \psi = (h - h_0) - T_0(s - s_0) + \text{ke} + \text{pe}$$

$$I = X_{\text{destroyed}} = W_{\text{rev}} - W_u = T_0 S_{\text{gen}}, \qquad X_{\text{heat}} = \left(1 - \frac{T_0}{T}\right)Q, \qquad \eta_{II} = \frac{\eta_{\text{th}}}{\eta_{\text{th,rev}}} = \frac{W_u}{W_{\text{rev}}}$$

![[1.8-06-isentropic-efficiencies-hs.png|420]]
*Isentropic ($1 \to 2s$) versus actual ($1 \to 2a$) processes on $h$-$s$ coordinates for turbines, compressors/pumps, and nozzles. Çengel Ch. 7.*

![[1.8-07-entropy-balance-control-volume.png|420]]
*Control-volume entropy balance showing heat ($\dot{Q}k/T_k$) and mass ($\dot{m}s$) transfers with $S{\text{work}} = 0$ (left) and extended-boundary $\Delta T$ analysis (right). Çengel Ch. 7.*

## 3. Worked answers

**1. Isentropic steam turbine (Çengel Ex. 7-5).** Steam expands reversibly and adiabatically from $5\ \text{MPa}, 450\ ^\circ\text{C}$ to $1.4\ \text{MPa}$. Find $w_{\text{out}}$.

- State 1 (Table A-6): $h_1 = 3317.2\ \text{kJ/kg}$, $s_1 = 6.8210\ \text{kJ/(kg}\cdot\text{K)}$.
- State 2 at $1.4\ \text{MPa}$: $s_2 = s_1 = 6.8210 > s_g = 6.4675$, so superheated.
- Interpolation factor (Table A-6, $250\ ^\circ\text{C}$ to $300\ ^\circ\text{C}$): $f = (6.8210 - 6.7488)/(6.9553 - 6.7488) = 0.3496$.
- Exit enthalpy: $h_2 = 2927.9 + 0.3496(3040.9 - 2927.9) = 2967.41\ \text{kJ/kg}$.
- Turbine work: $w_{\text{out}} = h_1 - h_2 = 3317.2 - 2967.41 = \boxed{349.8\ \text{kJ/kg}}$.

**2. Isentropic air compression (Çengel Ex. 7-10).** Air compresses reversibly and adiabatically from $22\ ^\circ\text{C}, 95\ \text{kPa}$ with $V_1/V_2 = 8$. Find $T_2$ via Table A-17 and constant $k = 1.391$.

- Inlet temperature: $T_1 = 22 + 273 = 295\ \text{K}$, Table A-17 $v_{r1} = 647.9$.
- Relative volume ratio: $v_{r2} = 647.9 / 8 = 80.9875$.
- Table A-17 interpolation ($660\ \text{K}$ to $670\ \text{K}$): $f = (80.9875 - 81.89)/(78.61 - 81.89) = 0.2752$.
- Exact exit temperature: $T_2 = 660 + 0.2752(10) = \boxed{662.8\ \text{K}}$ [^1].
- Constant-$k$ check: $T_2 = (295\ \text{K})(8)^{1.391 - 1} = \boxed{665.2\ \text{K}}$ ($0.36\%$ difference).

**3. Quenching a hot iron block (Çengel Ex. 7-19).** A $50\ \text{kg}$ iron casting ($c_{\text{avg}} = 0.45\ \text{kJ/(kg}\cdot\text{K)}$) at $500\ \text{K}$ cools to lake temperature $285\ \text{K}$. Find $\Delta S_{\text{iron}}$, $\Delta S_{\text{lake}}$, and $S_{\text{gen}}$.

- Iron entropy change: $\Delta S_{\text{iron}} = (50\ \text{kg})(0.45\ \text{kJ/(kg}\cdot\text{K)})\ln(285/500) = \boxed{-12.65\ \text{kJ/K}}$.
- Heat rejected to lake: $Q_{\text{out}} = (50\ \text{kg})(0.45\ \text{kJ/(kg}\cdot\text{K)})(500 - 285)\ \text{K} = 4837.5\ \text{kJ}$.
- Lake entropy change: $\Delta S_{\text{lake}} = 4837.5\ \text{kJ}/285\ \text{K} = \boxed{+16.97\ \text{kJ/K}}$.
- Total entropy generated: $S_{\text{gen}} = -12.6477 + 16.9737 = \boxed{+4.33\ \text{kJ/K}}$.

**4. Steam turbine isentropic efficiency (Çengel Ex. 7-14).** Steam enters at $3\ \text{MPa}, 400\ ^\circ\text{C}$ and exits at $50\ \text{kPa}, 100\ ^\circ\text{C}$ producing $2\ \text{MW}$. Find $\eta_T$ and $\dot{m}$.

- Table A-6 lookups: $h_1 = 3231.7\ \text{kJ/kg}$, $s_1 = 6.9235\ \text{kJ/(kg}\cdot\text{K)}$, $h_{2a} = 2682.4\ \text{kJ/kg}$.
- Isentropic exit quality at $50\ \text{kPa}$ (Table A-5): $x_{2s} = (6.9235 - 1.0912)/6.5019 = 0.8970$.
- Isentropic exit enthalpy: $h_{2s} = 340.54 + 0.8970(2304.7) = 2407.9\ \text{kJ/kg}$.
- Turbine efficiency: $\eta_T = (3231.7 - 2682.4)/(3231.7 - 2407.9) = 0.6668 = \boxed{66.7\%}$.
- Mass flow rate: $\dot{m} = (2000\ \text{kW})/(3231.7 - 2682.4)\ \text{kJ/kg} = \boxed{3.64\ \text{kg/s}}$.

**5. Compressor work across four modes (Çengel Ex. 7-13).** Air ($R = 0.287\ \text{kJ/(kg}\cdot\text{K)}$) compresses from $100\ \text{kPa}, 300\ \text{K}$ to $900\ \text{kPa}$. Find $w_{\text{comp,in}}$ for isentropic ($k = 1.4$), polytropic ($n = 1.3$), isothermal, and two-stage intercooled ($n = 1.3$).

- Isentropic: $w_{\text{in}} = \frac{1.4(0.287)(300)}{0.4}[(9)^{0.4/1.4} - 1] = \boxed{263.2\ \text{kJ/kg}}$.
- Single-stage polytropic: $w_{\text{in}} = \frac{1.3(0.287)(300)}{0.3}[(9)^{0.3/1.3} - 1] = \boxed{246.4\ \text{kJ/kg}}$.
- Isothermal: $w_{\text{in}} = (0.287)(300)\ln(9) = \boxed{189.2\ \text{kJ/kg}}$.
- Two-stage interstage pressure: $P_x = \sqrt{(100)(900)} = 300\ \text{kPa}$.
- Two-stage polytropic: $w_{\text{in}} = 2 \cdot \frac{1.3(0.287)(300)}{0.3}[(3)^{0.3/1.3} - 1] = \boxed{215.3\ \text{kJ/kg}}$.

**6. Heat engine irreversibility rate (Çengel Ex. 8-3).** An engine receives $500\ \text{kW}$ at $1200\ \text{K}$, rejects heat to $300\ \text{K}$, and delivers $180\ \text{kW}$. Find $\dot{W}_{\text{rev,out}}$, $\dot{I}$, and $\eta_{II}$.

- Reversible power: $\dot{W}_{\text{rev,out}} = (1 - 300/1200)(500\ \text{kW}) = \boxed{375\ \text{kW}}$.
- Irreversibility rate: $\dot{I} = 375.0 - 180.0 = \boxed{195\ \text{kW}}$.
- Gouy-Stodola check: $\dot{S}_{\text{gen}} = 320/300 - 500/1200 = 0.6500\ \text{kW/K}$, so $T_0 \dot{S}_{\text{gen}} = 300(0.6500) = 195\ \text{kW}$.
- Second-Law efficiency: $\eta_{II} = 180/375 = \boxed{48.0\%}$.

## 4. Traps

- **Adiabatic vs. isentropic:** Adiabatic means $Q = 0$ only. Throttling valves and real adiabatic turbines have $Q = 0$ yet generate entropy ($s_2 > s_1$). Isentropic requires both adiabatic and internally reversible.
- **Evaluating $\int \delta Q/T$ on an irreversible path:** Only $\int (\delta Q/T)_{\text{int rev}}$ equals $\Delta S$. For irreversible processes, $\Delta S > \int \delta Q/T$ by $S_{\text{gen}}$.
- **Assuming $\Delta S_{\text{sys}}$ cannot be negative:** Cooling a closed system lowers $\Delta S_{\text{sys}}$. Only total entropy generation $S_{\text{gen}} = \Delta S_{\text{sys}} + \Delta S_{\text{surr}}$ must be $\ge 0$.
- **One-term ideal-gas formula misuse:** $\Delta s = c\ln(T_2/T_1)$ applies only to incompressible solids/liquids, isometric ($c_v$), or isobaric ($c_p$) gas paths. General gas processes need the $R\ln(v_2/v_1)$ or $-R\ln(P_2/P_1)$ term [^2].
- **Using Celsius or Fahrenheit inside ratios:** Always convert to Kelvin or Rankine for $Q/T$, $\ln(T_2/T_1)$, $(P_2/P_1)^{(k-1)/k}$, and $I = T_0 S_{\text{gen}}$.
- **Wet-steam quality above 1.0:** Check $s$ against $s_g$ at $P_2$ first. If $s > s_g$, the steam is superheated and needs Table A-6 interpolation.
- **Compressed liquid lookup:** Approximate $s(P, T) \approx s_{f @ T}$ (at temperature, never at pressure).
- **Relative pressure $P_r$ vs. reduced pressure $P_R$:** Table A-17 $P_r$ applies only to isentropic air processes ($s_2 = s_1$), not compressibility charts.
- **Flipped compressor efficiency and nozzle velocity:** Use $\eta_C = w_s / w_a$ (not $w_a / w_s$). For nozzles, $\eta_N = V_{2a}^2 / V_{2s}^2$, so $V_{2a} = \sqrt{\eta_N},V_{2s}$.
- **Work carrying entropy and Third Law zero:** Work carries zero entropy ($S_{\text{work}} = 0$). Perfect-crystal zero entropy occurs at $0\ \text{K}$ ($0\ ^\circ\text{R}$), never $0\ ^\circ\text{C}$ or $0\ ^\circ\text{F}$.
- **Waste heat vs. irreversibility:** Even a Carnot engine rejects $Q_L = (T_0/T_H)Q_H$. Irreversibility is only the lost work potential, $I = W_{\text{rev}} - W_u = T_0 S_{\text{gen}}$.
- **Source misprint check:** Capote & Mandawe (p. 11) prints $dS = dQ/dT$; the correct differential form is $dS = (\delta Q/T)_{\text{int rev}}$.

[^1]: Using rounded $v_{r2} = 80.99$, the source pack reports $662.7\ \text{K}$. Retaining unrounded $v_{r2} = 80.9875$ gives $662.75\ \text{K}$, rounded to $662.8\ \text{K}$.

[^2]: Capote & Mandawe (p. 8) lists $\Delta S = mC\ln(T_2/T_1)$ without stating the constant-volume or constant-pressure condition.
