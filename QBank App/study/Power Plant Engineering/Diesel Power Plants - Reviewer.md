---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Power Plant Design with Renewable Energy
topic: "Diesel & gas engine power plants"
drill: ppe-diesel-alco
board-subject: PIPE
tags:
  - power-plant-engineering
  - diesel-power-plants
  - reviewer
---

# Diesel Power Plants - Reviewer

> [!abstract] What this lesson asks for
> - Compression-ignition operation, four-stroke vs. two-stroke cycles, engine construction, and the seven plant auxiliary systems.
> - Fuel injection, combustion phases, diesel knock, and diesel vs. steam plant trade-offs.
> - Power cascade ($Q_s \to IP \to BP \to EP$), displacement, IMEP, BMEP, Morse test, efficiencies, SFC, and heat rate.
> - Fuel gravity correction to $15.6\,^\circ\text{C}$, API heating value, heat balance, WHRB steam output, and altitude derating.

Full treatment, derivations, and all 22 worked examples: [[Diesel Power Plants]].

## 1. Terms

- **Diesel power plant:** A generating station using a diesel engine as prime mover to drive an alternator (chemical $\to$ thermal $\to$ mechanical $\to$ electrical energy). Used for standby, peak-load, off-grid island (NPC-SPUG), mobile, and black-start service.
- **Compression ignition (CI) engine:** Compresses pure air at a high compression ratio ($12:1$ to $22:1$; reviewers often quote $14:1$ to $16:1$) to $500\text{--}700\,^\circ\text{C}$ ($500\text{--}1000\,\text{psi}$), then injects atomized fuel near TDC for self-ignition without a spark plug. Load is controlled by fuel quantity alone (quality governing), never by throttling air.
- **Four-stroke vs. two-stroke:** Four-stroke completes a cycle in 2 revolutions ($N/2$ power strokes/s) with intake and exhaust valves; two-stroke completes a cycle in 1 revolution ($N$ power strokes/s) using **scavenging** (blower, turbocharger, or crankcase compression). Medium- and high-speed sets are mostly four-stroke; large slow-speed units are two-stroke.
- **Trunk-piston vs. crosshead:** Trunk pistons take connecting-rod side thrust on the piston skirt (medium- and high-speed sets). Crosshead engines carry side thrust on a separate crosshead and guide (large slow-speed two-stroke units).
- **Plant auxiliary systems:** Fuel supply (storage, strainers, transfer pump, **day tank** holding 24 h of fuel with overflow return; heaters and centrifugal purifiers for heavy fuel oil), air intake (filters, mechanical **supercharger**, exhaust-driven **turbocharger**, **intercooler**), exhaust (silencer and ducts), cooling (air for small units; **closed water cooling** with heat exchanger and cooling tower for large units), lubrication (pump, filters, oil cooler, purifiers), starting (hand, auxiliary engine, electric starter, or **compressed air** above $75\,\text{kW}$), and governing (adjusts fuel racks with speed **droop** for parallel load sharing).

![[9.8-01-diesel-plant-layout.webp|420]]
*Diesel power plant layout showing fuel, air intake, exhaust, cooling, lubrication, and generator circuits. Agulan L4.0, slide 13.*

- **Fuel injection:** Meters, times, atomizes, penetrates, and distributes fuel. Modern engines use **solid (airless) injection** (jerk pump, common rail, unit injector, or distributor pump); early **air injection** ($600\text{--}1000\,\text{psi}$) is obsolete.
- **Combustion phases and diesel knock:** Four phases: ignition delay, rapid (uncontrolled) combustion, controlled combustion, and after-burning. **Diesel knock** comes from a **long ignition delay** causing rapid pressure rise; shorten the delay with high-cetane fuel, higher compression ratio or intake temperature, and stronger turbulence.

![[9.8-15-pressure-crank-angle-ignition-delay.webp|420]]
*Cylinder pressure versus crank angle showing ignition delay and combustion phases. Diesel Power Plants pack.*

- **Test instruments:** **Engine indicator** ($P$-$V$ card), **planimeter** (card area), **dynamometer** (shaft torque), **tachometer** (rpm), **bridge gauge** (main bearing wear), **thermocouple** (exhaust/bearing temperature), **centrifuge** (removes water/sludge), and **unloader** (holds starting-compressor suction valve open).
- **Diesel vs. steam plant:** Diesel wins on cold-start speed (minutes), zero standby loss, compact layout, low water use, and part-load efficiency. Steam wins on single-unit capacity, lower fuel cost per kWh (coal vs. oil), maintenance, noise, and service life.

## 2. Formulas

![[9.8-13-engine-power-flow.webp|420]]
*Power flow through a diesel engine-generator from fuel heat supplied to electrical output. Diesel Power Plants pack.*

### Fuel energy and air-fuel ratio
$$Q_s = \dot m_f Q_h\,[\text{kW}], \quad \frac{A}{F} = \frac{\dot m_a}{\dot m_f}, \quad \dot m_a = \frac{P\dot V_a}{RT}, \quad \dot m_g = \dot m_a + \dot m_f$$
$$SG_t = SG_{15.6}[1 - 0.00072(t - 15.6)], \quad ^\circ\text{API} = \frac{141.5}{SG_{15.6}} - 131.5$$
$$Q_h = 41{,}130 + 139.6(^\circ\text{API})\,[\text{kJ/kg}], \quad Q_h = 51{,}716 - 8{,}793.8(SG_{15.6})^2\,[\text{kJ/kg}]$$
With $\dot m_f$ in $\text{kg/s}$, $t$ in $^\circ\text{C}$, $m_f = V_{\text{L}}\,SG$ ($\text{kg}$), and standard-temperature billed volume $V_{15.6} = V_t(SG_t/SG_{15.6})$.

### Displacement, power, MEP, and Morse test
$$V_D = \frac{\pi}{4}D^2 L N_{\text{eff}} n_c n_p\,[\text{m}^3/\text{s}], \quad \text{Piston speed} = 2LN\,[\text{m/s}]$$
Use $N_{\text{eff}} = N/2$ (four-stroke) or $N$ (two-stroke), $N$ in $\text{rev/s}$, $D$ bore ($\text{m}$), $L$ stroke ($\text{m}$), $n_c$ cylinders, $n_p = 1$ single-acting or $2$ double-acting. With piston rod diameter $d$: $V_D = \frac{\pi}{4}[D^2 + (D^2 - d^2)]LN_{\text{eff}} n_c$.
$$p_{mi} = \frac{A_c S_c}{L_c}\,[\text{kPa}], \quad IP = p_{mi}V_D\,[\text{kW}], \quad BP = p_{mb}V_D = 2\pi TN\,[\text{kW}]$$
$$FP = IP - BP, \quad IP_{\text{Morse}} = n_c(BP_{\text{all}} - BP_{\text{one cut}})$$
English units: $BP = 2\pi TN/33{,}000\,\text{hp}$ ($T$ in $\text{ft}\cdot\text{lb}$, $N$ in $\text{rpm}$). Rope brake: $F = W - S$, $R = (D_{\text{wheel}} + d_{\text{rope}})/2$.

### Efficiencies, SFC, heat rate, and generator speed
$$e_m = \frac{BP}{IP} = \frac{p_{mb}}{p_{mi}}, \quad e_g = \frac{EP}{BP}, \quad e_{ti} = \frac{IP}{Q_s}, \quad e_{tb} = \frac{BP}{Q_s}, \quad e_{tc} = \frac{EP}{Q_s} = e_{ti}e_m e_g$$
$$e_e = \frac{e_{\text{th}}}{e_{\text{Diesel}}}, \quad e_{\text{Diesel}} = 1 - \frac{1}{r_k^{k-1}}\left[\frac{r_c^k - 1}{k(r_c - 1)}\right], \quad e_v = \frac{V_a}{V_D}$$
$$\text{SFC} = \frac{3600\,\dot m_f}{P}\,[\text{kg/kWh}], \quad \text{HR} = (\text{SFC})(Q_h) = \frac{3600}{e}\,[\text{kJ/kWh}], \quad N_{\text{gen}} = \frac{120f}{P_{\text{poles}}}$$
English heat rate: $2545/e\,\text{Btu/hp}\cdot\text{h}$ or $3412/e\,\text{Btu/kWh}$. Engine-driven exciter: $BP = EP/e_g + P_{\text{exciter}}$.

### Heat balance, cooling, and WHRB
$$Q_s = BP + Q_{\text{cool}} + Q_{\text{exh}} + Q_{\text{rad,fric,unacc}}$$
$$Q_{\text{cool}} = \dot m_w c_w(t_2 - t_1), \quad \dot m_{wj}\Delta T_{wj} = \dot m_w\Delta T_w, \quad Q_{\text{exh}} = \dot m_g c_{pg}(t_g - t_a)$$
$$\dot m_s(h_s - h_f) = e_{\text{boiler}}\,\dot m_g c_{pg}(t_{gi} - t_{go})$$
Typical diesel heat balance: **34 % brake, 30 % cooling, 26 % exhaust, 10 % other**.

![[9.8-12-waste-heat-recovery-boiler.webp|420]]
*Waste heat recovery boiler with exhaust gas entering at $t_{gi}$, leaving at $t_{go}$, and optional jacket-water feed. Capote & Mandawe p. 322.*

### Altitude derating and engine constants
Sea level: $29.92\,\text{in Hg}$ ($101.325\,\text{kPa}$) and $520\,^\circ\text{R}$ ($288.6\,\text{K}$). With $h$ in $\text{ft}$:
$$B = 29.92 - \frac{h}{1000}, \quad T = 520 - \frac{3.6h}{1000}, \quad P = P_s\left(\frac{B}{29.92}\right)\sqrt{\frac{520}{T}}$$
Pressure effect alone: $P = P_s(B/29.92)$. **Engine constants** (when $e_m$ and site $P_2, T_2$ are given): $FP$, $\dot m_f$, and $V_a$ stay constant; $IP_2 = IP_1(P_2/P_1)(T_1/T_2)$ and $BP_2 = IP_2 - FP$ ($T$ in $\text{K}$).

![[9.8-14-altitude-derating.webp|420]]
*Naturally aspirated engine power at elevation across pressure-alone, standard, and printed-source correction forms. Diesel Power Plants pack.*

> [!tip] Quick fact (board conversion constants)
> $1\,\text{hp} = 0.746\,\text{kW} = 42.4\,\text{Btu/min}$; $1\,\text{kgf/cm}^2 = 98.0665\,\text{kPa}$; $1\,\text{kgf on arm} = 0.00981\,\text{kN}$; $1\,\text{bbl} = 42\,\text{US gal}$; $1\,\text{US gal} = 3.785\,\text{L}$; $1\,\text{ft}^3 = 7.481\,\text{US gal}$; $\rho_w = 62.4\,\text{lb/ft}^3$.

## 3. Worked answers

**1. Hydrometer correction and brake thermal efficiency (Agulan L4.0 PS, Problem 1).**
Given: $154\,\text{bhp}$, $15.34\,\text{kg}$ fuel in $30\,\text{min}$, $SG_{23.9} = 0.905$.
$$SG_{15.6} = \frac{0.905}{1 - 0.00072(23.9 - 15.6)} = 0.91044, \quad ^\circ\text{API} = \frac{141.5}{0.91044} - 131.5 = 23.92$$
$$Q_h = 41{,}130 + 139.6(23.92) = 44{,}469\,\text{kJ/kg}$$
$$BP = (154\,\text{hp})(0.746\,\text{kW/hp}) = 114.88\,\text{kW}, \quad \dot m_f = \frac{15.34\,\text{kg}}{1800\,\text{s}} = 0.0085222\,\text{kg/s}$$
$$e_{tb} = \frac{114.88\,\text{kW}}{(0.0085222\,\text{kg/s})(44{,}469\,\text{kJ/kg})} = \boxed{30.31\,\%}$$

**2. BMEP with engine-driven exciter (Agulan L4.0 PS, Problem 2).**
Given: $39.37\,\text{cm}\times55.88\,\text{cm}$, $327\,\text{rpm}$, $16$-cyl 4-stroke, $3125\,\text{kVA}$ at $0.80\,\text{pf}$, $e_g = 92\,\%$, $30\,\text{kW}$ exciter.
$$EP = (3125\,\text{kVA})(0.80) = 2500\,\text{kW}, \quad BP = \frac{2500\,\text{kW}}{0.92} + 30\,\text{kW} = 2747.39\,\text{kW}$$
$$V_D = \frac{\pi}{4}(0.3937\,\text{m})^2(0.5588\,\text{m})\left(\frac{327}{120}\,\text{s}^{-1}\right)(16) = 2.9659\,\text{m}^3/\text{s}$$
$$p_{mb} = \frac{2747.39\,\text{kW}}{2.9659\,\text{m}^3/\text{s}} = \boxed{926.3\,\text{kPa}}$$

**3. Morse test (Capote & Mandawe, p. 310).**
Given: $6$-cyl 4-stroke, $2000\,\text{rpm}$, $T_{\text{all}} = 153.5\,\text{N}\cdot\text{m}$, $T_{\text{cut}} = 123\,\text{N}\cdot\text{m}$, $\dot m_f = 12.2\,\text{kg/h}$.
$$BP_{\text{all}} = 2\pi(0.1535\,\text{kN}\cdot\text{m})(33.33\,\text{s}^{-1}) = 32.149\,\text{kW}, \quad BP_{\text{cut}} = 2\pi(0.123)(33.33) = 25.761\,\text{kW}$$
$$IP = 6(32.149 - 25.761) = \boxed{38.33\,\text{kW}}, \quad FP = 38.33 - 32.15 = \boxed{6.18\,\text{kW}}$$
$$e_m = \frac{32.15}{38.33} = \boxed{83.9\,\%}, \quad \text{ISFC} = \frac{12.2\,\text{kg/h}}{38.33\,\text{kW}} = \boxed{0.318\,\text{kg/kWh}}$$

**4. Heat balance and WHRB steam output (ALCO No. 38).**
Given: $BP = 1119\,\text{kW}$, $\text{BSFC} = 0.23\,\text{kg/kWh}$, $Q_h = 44{,}099\,\text{kJ/kg}$, jacket $30\,\%$, friction/rad $8\,\%$, WHRB recovers $35\,\%$ of exhaust loss, steam dry saturated at $136\,\text{kPa}$ ($h_g = 2689.1\,\text{kJ/kg}$), feedwater $70\,^\circ\text{C}$ ($h_f = 292.98\,\text{kJ/kg}$).
$$Q_s = \frac{(0.23)(1119)}{3600}(44{,}099) = 3152.7\,\text{kW}$$
$$Q_{\text{exh}} = 3152.7 - 0.30(3152.7) - 1119 - 0.08(3152.7) = 835.7\,\text{kW}, \quad Q_b = 0.35(835.7) = 292.5\,\text{kW}$$
$$\dot m_s = \frac{292.5\,\text{kW}}{(2689.1 - 292.98)\,\text{kJ/kg}}(3600\,\text{s/h}) = \boxed{439\,\text{kg/h}}$$

**5. Altitude derating by engine constants (Agulan L4.0 PS, Problem 5).**
Given: $BP_1 = 500\,\text{kW}$ at $101.3\,\text{kPa}$, $27\,^\circ\text{C}$, $e_m = 85\,\%$; moved to $93\,\text{kPa}$, $23\,^\circ\text{C}$.
$$IP_1 = \frac{500\,\text{kW}}{0.85} = 588.24\,\text{kW}, \quad FP = 588.24 - 500 = 88.24\,\text{kW}$$
$$\frac{\rho_2}{\rho_1} = \frac{93/296.15}{101.3/300.15} = 0.9305, \quad IP_2 = (588.24)(0.9305) = 547.34\,\text{kW}$$
$$BP_2 = 547.34 - 88.24 = \boxed{459.1\,\text{kW}}$$

**6. Altitude power by elevation formula (Agulan L4.0 PS, Problem 8).**
Given: $P_s = 2.5\,\text{MW}$ at $h = 1981.2\,\text{m}$ ($6500\,\text{ft}$), pressure and temperature included.
$$B = 29.92 - 6.5 = 23.42\,\text{in Hg}, \quad T = 520 - 3.6(6.5) = 496.6\,^\circ\text{R}$$
$$P = (2.5\,\text{MW})\left(\frac{23.42}{29.92}\right)\sqrt{\frac{520}{496.6}} = \boxed{2.00\,\text{MW}} \quad (\text{printed }\sqrt{T/520}\text{ form gives }1.91\,\text{MW})$$

## 4. Traps

- **Four-stroke vs. two-stroke:** Use $N/2$ in $V_D$ for four-stroke and $N$ for two-stroke. Forgetting $/2$ doubles $V_D$ and halves MEP. Bore always precedes stroke in "$D \times L$".
- **Power hierarchy and exciter:** Keep $IP > BP > EP$ with $FP = IP - BP$. An engine-driven exciter adds directly to shaft demand: $BP = EP/e_g + P_{\text{exciter}}$.
- **Thermal vs. engine efficiency:** Thermal efficiency divides power by $Q_s$ (use HHV unless stated). Engine (relative) efficiency divides thermal efficiency by ideal Diesel cycle efficiency.
- **Heat rate floor:** $\text{HR} = 3600/e$ at the same power level; any SI heat rate below $3600\,\text{kJ/kWh}$ is impossible.
- **Gravity correction and US gallons:** Correct warm $SG_t$ to $15.6\,^\circ\text{C}$ before finding $^\circ\text{API}$ (Agulan uses $0.00072/^\circ\text{C}$; ALCO uses $0.0007$). Always use US gallons ($3.785\,\text{L}$), never imperial ($4.546\,\text{L}$).
- **Heat balance bases:** Jacket-water loss percentage is a fraction of **heat supplied $Q_s$**, not brake power. WHRB recovery percentage applies to **exhaust loss**, not total fuel energy.
- **Altitude rules:** Hold $FP$ constant so $BP_2 = IP_2 - FP$ (never $e_m IP_2$). Standard temperature correction is $\sqrt{520/T}$, though Agulan L4.0 PS and Capote & Mandawe print $\sqrt{T/520}$; check both if choices are tight.[^alt-print]
- **Source misprints:** Agulan L4.0 PS (p. 4) prints a plus sign in $Q_h = 51{,}716 - 8{,}793.8\,SG^2$ (correct is minus). Capote & Mandawe (p. 310) prints $P_{\text{ind}} = P_b - P_f$ instead of $IP = BP + FP$, and $200\,\text{rpm}$ where the solution uses $2000\,\text{rpm}$. ALCO No. 25 asks for pressure alone ($835.5\,\text{kW}$) but keys a temperature-only value ($983\,\text{kW}$).

[^alt-print]: Agulan L4.0 PS (p. 8) and Capote & Mandawe (p. 323) print $\sqrt{T/520}$, which lowers power for colder air; the standard SAE/DIN site correction uses $\sqrt{520/T}$.
