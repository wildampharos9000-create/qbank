---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Industrial Plant Engineering
topic: "Compressed air & gas compressors"
drill: ipe-air-compressors-alco
board-subject: PIPE
tags:
  - industrial-plant-engineering
  - air-compressors
  - reviewer
---

# Air Compressors - Reviewer

> [!abstract] What this lesson asks for
> - Classify industrial compressor families by flow capacity, discharge pressure, and service.
> - Compute piston displacement, piston speed, clearance, and volumetric efficiency for single-acting and double-acting cylinders.
> - Convert actual intake capacity to Free Air Delivered (FAD) at standard ambient conditions.
> - Calculate polytropic, isentropic, and isothermal work, mean effective pressure, and compressor, adiabatic, and isothermal efficiencies.
> - Size multistage compressors with intercooling: optimum interstage pressure, power saved, and intercooler heat rejection.

Full treatment, derivations, and step-by-step problems: [[Air Compressors]].

## 1. Terms

- **Compressor:** A machine that increases gas pressure by decreasing its volume (Capote & Mandawe, p. II-1).
- **Positive-displacement compressor:** Traps a fixed volume of gas and shrinks it mechanically, holding high pressure ratios at low flow.
- **Dynamic compressor:** Accelerates gas continuously with rotating blades and converts velocity to static pressure in a diffuser, handling high flow at lower pressure per stage.
- **Piston displacement ($V_D$):** Volume swept by the piston from top dead center to bottom dead center per unit time.
- **Double-acting cylinder:** Compresses gas on both sides of the piston, doubling swept volume when the rod is neglected.
- **Clearance ($c$):** Ratio of clearance volume $V_c$ (gap above the piston at top dead center plus valve ports) to $V_D$; typical values are 3% to 10%.
- **Volumetric efficiency ($\eta_v$):** Ratio of actual intake gas volume $V_1'$ to $V_D$. Clearance re-expansion, valve pressure drop, cylinder heating, and ring leakage reduce $\eta_v$.
- **Capacity:** Actual volume rate delivered, measured at intake pressure and temperature ($V_1' = \eta_v V_D$).
- **Free Air Delivered (FAD):** Delivered mass flow restated as a volume rate at ambient pressure $P_F$ and temperature $T_F$.
- **Mean effective pressure ($P_m$):** Equivalent constant pressure over $V_D$ that produces the same net work as the $P\text{-}V$ loop.
- **Intercooler:** Heat exchanger between stages that cools gas back toward $T_1$ at constant interstage pressure, reducing specific volume and high-pressure stage work.
- **Aftercooler:** Heat exchanger after the final stage that cools discharge air and condenses moisture before the receiver.

| Family | Capacity and pressure range (Capote & Mandawe, p. II-1) |
| :---- | :---- |
| Reciprocating | Up to 10,000 ft³/min; up to 1,000 atm; vacuum to 0.50 in. Hg abs |
| Rotary (no liquid seal) | Up to 50,000 ft³/min; vacuum $\ge 15$ in. Hg abs; 5 to 20 psi |
| Rotary (liquid seal) | Up to 5,000 ft³/min; vacuum to 28 in. Hg; up to 75 psig |
| Centrifugal | 500 to 100,000 ft³/min; up to 150 psi (10 to 15 stages) |
| Axial flow | 2,000 to 100,000 ft³/min; 75 psi (20 to 25 stages) |
| Hydraulic / Vapor jet | Hydraulic: vacuum 1 to 4 in. Hg abs; Vapor: steam exhauster/blower |

![[comp-06-compressor-families.webp|420]]
*Operating capacity and discharge pressure envelopes of industrial compressor families (Capote & Mandawe, p. II-1).*

> [!tip] Quick fact Rotary compressors deliver large volumes at low pressure; reciprocating machines reach the highest pressures. Portable construction units span 1 to 2,000 ft³/min and 0.5 to 500 hp.

## 2. Formulas

**Symbols and constants:** $D$ bore (m), $L$ stroke (m), $d$ rod diameter (m), $N$ speed (rev/s for $\text{m}^3/\text{s}$), $P$ absolute pressure (kPa), $V$ volume flow ($\text{m}^3/\text{s}$), $T$ absolute temperature (K), $\dot{m}$ mass flow (kg/s), $k = 1.4$, $R = 0.287,\text{kJ}/(\text{kg}\cdot\text{K})$, $c_p = 1.0,\text{kJ}/(\text{kg}\cdot\text{K})$ (Capote & Mandawe), $1,\text{hp} = 0.746,\text{kW}$, $14.7,\text{psi} = 101.325,\text{kPa}$.

**Displacement, piston speed, and volumetric efficiency**

$$V_D = \frac{\pi}{4}D^2 L N \quad (\text{single acting}), \qquad V_D = 2\left(\frac{\pi}{4}D^2 L N\right) \quad (\text{double acting, rod neglected})$$

Subtract $\frac{\pi}{4}d^2 L N$ only if rod diameter $d$ is given. Piston speed is $v_p = 2LN$ ($LN = v_p/2$).

$$\eta_v = \frac{V_1'}{V_D} = 1 + c - c\left(\frac{P_2}{P_1}\right)^{1/n}, \qquad c = \frac{1 - \eta_v}{(P_2/P_1)^{1/n} - 1}$$

![[comp-01-reciprocating-pv-clearance.webp|420]]
*P-V diagram of a single-stage reciprocating compressor with clearance: 1-2 compression, 2-3 delivery, 3-4 re-expansion, 4-1 suction (Capote & Mandawe, p. II-2).*

![[comp-05-volumetric-efficiency.webp|420]]
*Clearance volumetric efficiency versus pressure ratio for three clearances at n = 1.3.*

**Free air and polytropic relations**

$$\frac{P_F V_F}{T_F} = \frac{P_1 V_1}{T_1}, \qquad \frac{T_2}{T_1} = \left(\frac{P_2}{P_1}\right)^{\frac{n-1}{n}}, \qquad \frac{n-1}{n} = \frac{\ln(T_2/T_1)}{\ln(P_2/P_1)}$$

**Single-stage steady-flow work** ($P$ in kPa, $V_1$ in $\text{m}^3/\text{s}$ gives kW; clearance does not change work per kg)

$$W_{\text{poly}} = \frac{n P_1 V_1}{n-1}\left[\left(\frac{P_2}{P_1}\right)^{\frac{n-1}{n}} - 1\right] = \frac{n \dot{m} R T_1}{n-1}\left[\left(\frac{P_2}{P_1}\right)^{\frac{n-1}{n}} - 1\right]$$

Use $n = k = 1.4$ for isentropic work $W_s$. For isothermal compression ($n = 1$, minimum reversible work):

$$W_{\text{iso}} = P_1 V_1 \ln\left(\frac{P_2}{P_1}\right) = \dot{m} R T_1 \ln\left(\frac{P_2}{P_1}\right)$$

![[comp-07-work-comparison-pv.webp|420]]
*Steady-flow work between 100 kPa and 700 kPa for isentropic (n = 1.4), polytropic (n = 1.3), and isothermal (n = 1.0) paths.*

**Efficiencies and mean effective pressure**

$$e_c = \frac{W_{\text{comp}}}{\text{BP}}, \qquad \eta_{\text{ad}} = \frac{W_s}{W_{\text{in}}}, \qquad \eta_{\text{iso}} = \frac{W_{\text{iso}}}{W_{\text{in}}}, \qquad P_m = \frac{W}{V_D}$$

For any compressor, $\eta_{\text{iso}} < \eta_{\text{ad}}$ since $W_{\text{iso}} < W_s$.

**Multistage compression with perfect intercooling ($T_3 = T_1$)**

$$P_x = \sqrt{P_1 P_2}, \qquad W_2 = \frac{2 n P_1 V_1}{n-1}\left[\left(\frac{P_x}{P_1}\right)^{\frac{n-1}{n}} - 1\right] \quad (\text{two stages})$$

Three stages ($P_1$ to $P_6$): $P_x = \sqrt[3]{P_1^2 P_6}$, $P_y = \sqrt[3]{P_1 P_6^2}$. For $s$ stages ($P_1$ to $P_f$): $r = (P_f/P_1)^{1/s}$, $P_x = \sqrt[s]{P_1^{,s-1} P_f}$, $W = \frac{s,n P_1 V_1}{n-1}[r^{(n-1)/n} - 1]$.

$$Q_{\text{ic}} = \dot{m} c_p (T_x - T_1) = \dot{m}*w c*{pw} \Delta T_w, \qquad T_x = T_1\left(\frac{P_x}{P_1}\right)^{\frac{n-1}{n}}$$

![[comp-03-two-stage-pv-intercooling.webp|420]]
*Two-stage compression with ideal intercooling versus single-stage compression over a pressure ratio of 9 at n = 1.3; shaded area is work saved.*

## 3. Worked answers

**1. Suction volume (ALCO No. 4).** $P_1 = 98,\text{kPa}$, $P_2 = 400,\text{kPa}$, $D = 0.355,\text{m}$, $L = 0.381,\text{m}$, $c = 0.05$, $N = 300,\text{rpm}$, single acting, $n = 1.4$. $$\eta_v = 1 + 0.05 - 0.05(400,\text{kPa}/98,\text{kPa})^{1/1.4} = 0.9135$$ $$V_D = \frac{\pi}{4}(0.355,\text{m})^2(0.381,\text{m})(300/60,\text{rev/s}) = 0.18856,\text{m}^3/\text{s}$$ $$V_1 = (0.9135)(0.18856,\text{m}^3/\text{s}) = 0.17224,\text{m}^3/\text{s} = \boxed{620.1,\text{m}^3/\text{h}}$$[^1]

**2. Clearance from delivery (ALCO No. 21).** $V_D = 0.358,\text{m}^3/\text{s}$, $V_1 = 0.166,\text{m}^3/\text{s}$, $P_1 = 101.325,\text{kPa}$, $P_2 = 675,\text{kPa}$, $n = 1.33$. $$\eta_v = (0.166,\text{m}^3/\text{s})/(0.358,\text{m}^3/\text{s}) = 0.4637$$ $$c = \frac{1 - 0.4637}{(675,\text{kPa}/101.325,\text{kPa})^{1/1.33} - 1} = \frac{0.5363}{4.1614 - 1} = \boxed{16.96\%}$$

**3. Power saved by two stages (ALCO No. 5).** $V_1 = 0.25,\text{m}^3/\text{s}$, $P_1 = 97,\text{kPa}$, $P_2 = 650,\text{kPa}$, $n = 1.4$, perfect intercooling. $$W_1 = \frac{1.4(97,\text{kPa})(0.25,\text{m}^3/\text{s})}{0.4}\left[(650,\text{kPa}/97,\text{kPa})^{0.4/1.4} - 1\right] = 61.28,\text{kW}$$ $$P_x = \sqrt{(97,\text{kPa})(650,\text{kPa})} = 251.10,\text{kPa}$$ $$W_2 = \frac{2(1.4)(97,\text{kPa})(0.25,\text{m}^3/\text{s})}{0.4}\left[(251.10,\text{kPa}/97,\text{kPa})^{0.4/1.4} - 1\right] = 53.01,\text{kW}$$ $$\Delta W = 61.28,\text{kW} - 53.01,\text{kW} = \boxed{8.28,\text{kW}}$$[^2]

**4. Polytropic exponent (ALCO No. 15).** Two stages, $P_1 = 100,\text{kPa}$, $P_2 = 690,\text{kPa}$, $T_1 = 295,\text{K}$, $T_x = 378,\text{K}$. $$P_x = \sqrt{(100,\text{kPa})(690,\text{kPa})} = 262.68,\text{kPa}$$ $$\frac{n-1}{n} = \frac{\ln(378,\text{K}/295,\text{K})}{\ln(262.68,\text{kPa}/100,\text{kPa})} = 0.2567$$ $$n = \frac{1}{1 - 0.2567} = \boxed{1.345}$$

**5. Intercooler heat (ALCO No. 28).** $\dot{m} = 0.50,\text{kg/s}$, $P_1 = 120,\text{kPa}$, $T_1 = 300,\text{K}$, $P_2 = 7000,\text{kPa}$, $k = 1.4$, $c_p = 1.0,\text{kJ}/(\text{kg}\cdot\text{K})$. $$P_x = \sqrt{(120,\text{kPa})(7000,\text{kPa})} = 916.52,\text{kPa}$$ $$T_x = (300,\text{K})(916.52,\text{kPa}/120,\text{kPa})^{0.4/1.4} = 536.28,\text{K}$$ $$Q_{\text{ic}} = (0.50,\text{kg/s})(1.0,\text{kJ}/(\text{kg}\cdot\text{K}))(536.28,\text{K} - 300,\text{K}) = \boxed{118.14,\text{kW}}$$

**6. Adiabatic and isothermal efficiencies (ALCO Nos. 29, 30).** $W_{\text{in}} = 37.3,\text{kW}$, $V_1 = 0.189,\text{m}^3/\text{s}$, $P_1 = 101.4,\text{kPa}$, $P_2 = 377.1,\text{kPa}$, $k = 1.4$. $$W_s = \frac{1.4(101.4,\text{kPa})(0.189,\text{m}^3/\text{s})}{0.4}\left[(377.1,\text{kPa}/101.4,\text{kPa})^{0.4/1.4} - 1\right] = 30.55,\text{kW}$$ $$\eta_{\text{ad}} = (30.55,\text{kW})/(37.3,\text{kW}) = \boxed{81.89\%}$$ $$W_{\text{iso}} = (101.4,\text{kPa})(0.189,\text{m}^3/\text{s})\ln(377.1,\text{kPa}/101.4,\text{kPa}) = 25.17,\text{kW}$$ $$\eta_{\text{iso}} = (25.17,\text{kW})/(37.3,\text{kW}) = \boxed{67.48\%}$$

**7. Imperfect intercooling (ALCO No. 25).** $V_D = 0.09439,\text{m}^3/\text{s}$, $\eta_v = 0.85$, $\text{BP} = 35,\text{hp}$, $\eta_m = 0.95$, $P_1 = 14.5,\text{psia}$, $P_x = 30,\text{psig}$, $P_2 = 100,\text{psig}$, $T_1 = 295,\text{K}$, $T_x = 378,\text{K}$, $T_3 = 317,\text{K}$. $$P_1 = 99.95,\text{kPa}, \quad P_x = 308.11,\text{kPa}, \quad P_2 = 790.61,\text{kPa}$$ $$V_1 = (0.85)(0.09439,\text{m}^3/\text{s}) = 0.08023,\text{m}^3/\text{s}$$ $$\dot{m} = \frac{(99.95,\text{kPa})(0.08023,\text{m}^3/\text{s})}{(0.287,\text{kJ}/(\text{kg}\cdot\text{K}))(295,\text{K})} = 0.09471,\text{kg/s}$$ $$\frac{n-1}{n} = \frac{\ln(378,\text{K}/295,\text{K})}{\ln(308.11,\text{kPa}/99.95,\text{kPa})} = 0.2202 \implies n = 1.2824$$ $$W_1 = \frac{1.2824(0.09471,\text{kg/s})(0.287,\text{kJ}/(\text{kg}\cdot\text{K}))(295,\text{K})}{0.2824}\left[(308.11/99.95)^{0.2202} - 1\right] = 10.25,\text{kW}$$ $$W_2 = \frac{1.2824(0.09471,\text{kg/s})(0.287,\text{kJ}/(\text{kg}\cdot\text{K}))(317,\text{K})}{0.2824}\left[(790.61/308.11)^{0.2202} - 1\right] = 9.02,\text{kW}$$ $$e_c = \frac{10.25,\text{kW} + 9.02,\text{kW}}{(35)(0.746,\text{kW})(0.95)} = \frac{19.27,\text{kW}}{24.80,\text{kW}} = \boxed{77.7\%}$$[^3]

## 4. Traps

- **Gauge vs. absolute pressure:** Convert gauge pressures to absolute before taking $P_2/P_1$ or $P_x = \sqrt{P_1 P_2}$; subtract atmospheric pressure only if gauge output is asked (ALCO No. 11: 14 psia and 130 psig give $45.01,\text{psia} = 208.9,\text{kPag}$).
- **Use $V_1$, not $V_D$, for work:** Always substitute actual intake flow $V_1 = \eta_v V_D$ into work formulas.
- **Cylinder action and geometry:** Unstated action means single acting; neglect the piston rod unless $d$ is stated; "square" means $L = D$.
- **Re-expansion exponent:** Set the clearance re-expansion exponent equal to the compression exponent $n$ (default $1.4$ if unstated).
- **Valve pressure drop:** Adjust cylinder pressures only when a valve drop is stated (ALCO No. 32: a 5% drop turns 100 and 1000 kPa into 95 and 1050 kPa, lowering $\eta_v$ from 84.07% to 82.49%).
- **Free air reference state:** Read the problem's stated ambient state; ALCO uses 100 kPa and $20\ ^\circ\text{C}$ (Nos. 6, 20), 101.325 kPa and $21.11\ ^\circ\text{C}$ (No. 24), and $\rho = 1.2,\text{kg/m}^3$ (No. 14).
- **$c_p$ convention:** Capote & Mandawe and ALCO use $c_p = 1.0,\text{kJ}/(\text{kg}\cdot\text{K})$ (118.14 kW in ALCO No. 28 versus 118.73 kW with $1.005$).
- **Imperfect intercooling and cooling failure:** When $T_3 \neq T_1$, compute stages separately with $T_1$ and $T_3$. If intercooler water fails completely, both stages compress along one continuous polytropic curve (11.15% more power in ALCO No. 35).
- **Source quirks and misprints:** ALCO No. 34 adds jacket heat (0.076 kW) to polytropic work (26.09 kW) to get 26.163 kW, even though polytropic work already includes wall heat transfer. ALCO No. 27 uses its 0.85 factor as an isothermal efficiency. ALCO No. 24 prints $\text{m}^3/\text{h}$ for a key (5.0) in $\text{m}^3/\text{min}$. ALCO No. 36 ($-145,\text{kJ/kg}$) matches none of the printed choices.

[^1]: ALCO rounds $\eta_v$ to 0.913 and prints $619.75,\text{m}^3/\text{h}$; unrounded it is $620.06,\text{m}^3/\text{h}$ (choice C, $620,\text{m}^3/\text{h}$).

[^2]: ALCO rounds $W_2$ to $53,\text{kW}$ and prints $8.27,\text{kW}$ (choice A).

[^3]: ALCO prints $8.956,\text{kW}$ for stage 2 and $77.41\%$ overall; with $n = 1.2824$ stage 2 is $9.02,\text{kW}$ and $e_c = 77.7\%$ ($77.6\%$ with $n = 1.28$, matching choice A).
