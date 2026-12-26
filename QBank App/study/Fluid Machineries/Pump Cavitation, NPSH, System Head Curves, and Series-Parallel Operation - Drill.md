---
type: drill-set
generated: drill_to_md
drill: fmach-pump-cavitation-npsh-system-head
area: Power and Industrial Plant Engineering (PIPE)
subject: Fluid Machineries
semester: 3rd Year - 2nd Semester
topic: "Pump Cavitation, NPSH, System Head Curves, and Series-Parallel Operation"
companion: "[[Pump Cavitation, NPSH, System Head Curves, and Series-Parallel Operation - Reviewer]]"
tags:
  - drill
---
# Pump Cavitation, NPSH, System Head Curves, and Series-Parallel Operation - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Pump Cavitation, NPSH, System Head Curves, and Series-Parallel Operation - Reviewer]].

## Formulas from memory

> [!question]- PC1F1. $\text{NPSH}_A$ from a suction-flange pressure gauge (with gauge datum correction $\Delta z_g$ above pump centerline)
> $$\text{NPSH}_A = \frac{P_{s,\text{abs}} - P_v}{\gamma} + \frac{V_s^2}{2g}, \qquad P_{s,\text{abs}}(\text{CL}) = P_{\text{atm}} + P_{s,\text{gauge}} + \gamma \Delta z_g$$ with vacuum gauge readings entered as negative $P_{s,\text{gauge}}$.

> [!question]- PC1F2. $\text{NPSH}_A$ from supply-tank conditions (source-tank design equation)
> $$\text{NPSH}_A = \frac{P_0 - P_v}{\gamma} + z_s - h_{f,s}$$ where $z_s > 0$ for flooded suction, $z_s < 0$ for suction lift, and $V_s^2/(2g)$ is not added.

> [!question]- PC1F3. $\text{NPSH}_A$ for a saturated closed vessel (deaerator or condenser hotwell) and for a reciprocating pump
> Saturated vessel ($P_0 = P_v$): $$\text{NPSH}_A = z_s - h_{f,s}$$ Reciprocating pump: $$\text{NPSH}_A = \frac{P_0 - P_v}{\gamma} + z_s - h_{f,s} - h_{a,s}$$ where $h_{a,s}$ is the suction acceleration head.

> [!question]- PC1F4. Theoretical (ideal) maximum suction lift from an open tank
> $$z_{\text{lift, max, ideal}} = \frac{P_{\text{atm}} - P_v}{\gamma}$$ assuming zero suction friction loss and zero $\text{NPSH}_R$.

> [!question]- PC1F5. Similarity scaling of $\text{NPSH}_R$ with pump speed $N$ and impeller diameter $D$
> $$\frac{\text{NPSH}_{R2}}{\text{NPSH}_{R1}} = \left(\frac{N_2}{N_1}\right)^2 \left(\frac{D_2}{D_1}\right)^2$$ at homologous operating points.

> [!question]- PC1F6. Thoma cavitation number ($\sigma$) and critical Thoma number ($\sigma_c$)
> $$\sigma = \frac{\text{NPSH}_A}{H}, \qquad \sigma_c = \frac{\text{NPSH}_R}{H}$$ Safe cavitation-free operation requires $\sigma > \sigma_c$.

> [!question]- PC1F7. Suction specific speed ($S$ or $N_{ss}$) and the eye-flow rule for double-suction impellers
> $$S = \frac{N \sqrt{Q_{\text{eye}}}}{\text{NPSH}_R^{3/4}}$$ In US units ($N$ in rpm, $Q_{\text{eye}}$ in gpm per eye, $\text{NPSH}_R$ in ft), $Q_{\text{eye}} = Q$ for single-suction and $Q_{\text{eye}} = Q/2$ for double-suction.

> [!question]- PC1F8. System head curve $H_{\text{sys}}(Q)$ including elevation, tank pressure difference, and friction coefficient $K_{\text{sys}}$
> $$H_{\text{sys}}(Q) = (z_2 - z_1) + \frac{P_2 - P_1}{\gamma} + K_{\text{sys}} Q^2, \qquad K_{\text{sys}} = \left(f\frac{L}{D} + \sum K_L\right)\frac{8}{\pi^2 g D^4}$$

> [!question]- PC1F9. Operating flow rate $Q_{\text{op}}$ from quadratic pump curve $H_p = A - BQ^2$ and system curve $H_{\text{sys}} = H_{\text{static,tot}} + K_{\text{sys}} Q^2$
> $$Q_{\text{op}} = \sqrt{\frac{A - H_{\text{static,tot}}}{B + K_{\text{sys}}}}$$ obtained by setting $H_p(Q_{\text{op}}) = H_{\text{sys}}(Q_{\text{op}})$.

> [!question]- PC1F10. VFD speed ratio $r = N_2/N_1$ to deliver target flow $Q_2$ on a system with nonzero static head (for $H_p = A - BQ^2$ at $N_1$)
> $$H_{p,\text{VFD}}(Q) = r^2 A - B Q^2 \implies r = \frac{N_2}{N_1} = \sqrt{\frac{H_{\text{sys}}(Q_2) + B Q_2^2}{A}}$$

> [!question]- PC1F11. Combined head-flow relation for pumps in series (general and $n$ identical pumps with $H_1 = A - BQ^2$)
> $$Q_{\text{series}} = Q_1 = Q_2, \qquad H_{\text{series}}(Q) = H_1(Q) + H_2(Q)$$ For $n$ identical pumps: $H_{\text{series}}(Q) = n(A - B Q^2)$.

> [!question]- PC1F12. Combined head-flow relation for pumps in parallel (general and $n$ identical pumps with $H_1 = A - BQ^2$)
> $$H_{\text{parallel}} = H_1 = H_2, \qquad Q_{\text{parallel}}(H) = Q_1(H) + Q_2(H)$$ For $n$ identical pumps: $$H_{\text{parallel}}(Q_{\text{tot}}) = A - \frac{B}{n^2} Q_{\text{tot}}^2$$


## Problems with fresh numbers

### PC1P1

A centrifugal pump delivers $Q = 0.065\text{ m}^3/\text{s}$ of water at $20^\circ\text{C}$ ($\rho = 998.2\text{ kg/m}^3$, $P_v = 2.339\text{ kPa}$) through a $150\text{ mm}$ ID suction pipe at sea level ($P_{\text{atm}} = 101.325\text{ kPa}$). A water-filled vacuum gauge mounted $0.2\text{ m}$ above the pump centerline reads $28\text{ kPa}$ vacuum. The manufacturer specifies $\text{NPSH}_R = 5.0\text{ m}$.

> [!question]- Part 1. Find the absolute static pressure at the pump centerline $P_{s,\text{abs}}(\text{CL})$ in kPa.
> **Hint**
>
> $P_{s,\text{abs}}(\text{CL}) = P_{\text{atm}} - P_{\text{vac}} + \gamma \Delta z_g$ with $\gamma = \rho g / 1000$.
>
> **Work**
>
> $\gamma = (998.2)(9.81)/1000 = 9.7923\text{ kN/m}^3$. $P_{s,\text{abs}}(\text{CL}) = 101.325 - 28 + (9.7923)(0.2) = 75.28\text{ kPa}$.
>
> **Answer:** $P_s,abs(CL) = 75.28$ kPa

> [!question]- Part 2. Find $\text{NPSH}_A$ in m and the cavitation margin ($\text{NPSH}_A - \text{NPSH}_R$) in m (enter a negative value if cavitating).
> **Hint**
>
> $\text{NPSH}_A = (P_{s,\text{abs}} - P_v)/\gamma + V_s^2/(2g)$, where $V_s = Q / (\pi D_s^2/4)$.
>
> **Work**
>
> $V_s = 0.065 / (\pi (0.150)^2/4) = 3.678\text{ m/s}$, $V_s^2/(2g) = 0.690\text{ m}$. $\text{NPSH}_A = (75.28 - 2.339)/9.7923 + 0.690 = 8.14\text{ m}$. Margin $= 8.14 - 5.0 = 3.14\text{ m}$.
>
> **Answer:** $NPSH_A = 8.139$ m; $Margin = 3.139$ m

### PC1P2

A boiler feed pump draws saturated water from a deaerator storage tank. Suction piping friction and minor losses total $h_{f,s} = 1.35\text{ m}$ at rated flow, and the pump requires $\text{NPSH}_R = 5.75\text{ m}$. Plant standards require $\text{NPSH}_A$ to satisfy both an additive margin of $1.50\text{ m}$ and a margin ratio of $1.25$.

> [!question]- Part 1. Find the governing required $\text{NPSH}_{A,\text{req}}$ in m.
> **Hint**
>
> Compute both $\text{NPSH}_R + m_{\text{add}}$ and $m_{\text{rat}}\,\text{NPSH}_R$, then take the larger value.
>
> **Work**
>
> Additive: $5.75 + 1.50 = 7.25\text{ m}$. Ratio: $(1.25)(5.75) = 7.19\text{ m}$. Governing $\text{NPSH}_{A,\text{req}} = 7.25\text{ m}$.
>
> **Answer:** $NPSH_A,req = 7.250$ m

> [!question]- Part 2. Find the minimum required deaerator elevation $z_{s,\min}$ above the pump centerline in m.
> **Hint**
>
> For a saturated vessel, $P_0 = P_v$, so $\text{NPSH}_A = z_s - h_{f,s}$.
>
> **Work**
>
> $z_{s,\min} = \text{NPSH}_{A,\text{req}} + h_{f,s} = 7.25 + 1.35 = 8.60\text{ m}$.
>
> **Answer:** $z_s,min = 8.600$ m

### PC1P3

A single-suction centrifugal pump runs at $N_1 = 1780\text{ rpm}$, delivering $Q_1 = 1100\text{ gpm}$ against $H_1 = 200\text{ ft}$ with $\text{NPSH}_{R1} = 18.0\text{ ft}$. It is sped up to $N_2 = 2100\text{ rpm}$ at a homologous operating point.

> [!question]- Part 1. Find the critical Thoma cavitation number $\sigma_c$ and the initial US suction specific speed $S$.
> **Hint**
>
> $\sigma_c = \text{NPSH}_{R1}/H_1$ and $S = N_1\sqrt{Q_1}/\text{NPSH}_{R1}^{3/4}$.
>
> **Work**
>
> $\sigma_c = 18.0/200 = 0.0900$. $S = 1780\sqrt{1100}/(18.0)^{0.75} = 6,756$.
>
> **Answer:** $sigma_c = 0.09000$; $S = 6,756$ US

> [!question]- Part 2. Find the new $\text{NPSH}_{R2}$ at $2100\text{ rpm}$ in ft.
> **Hint**
>
> $\text{NPSH}_{R2} = (N_2/N_1)^2\,\text{NPSH}_{R1}$.
>
> **Work**
>
> $r = 2100/1780 = 1.1798$, $\text{NPSH}_{R2} = (1.1798)^2(18.0) = 25.05\text{ ft}$.
>
> **Answer:** $NPSH_R2 = 25.05$ ft

> [!question]- Part 3. If replaced by a double-suction pump at $N_2 = 2100\text{ rpm}$ and $Q_2 = 1,297.8\text{ gpm}$ with a design limit of $S = 9500$ (US), find the required double-suction $\text{NPSH}_{R,\text{ds}}$ in ft.
> **Hint**
>
> Use $Q_{\text{eye}} = Q_2/2$ and solve $\text{NPSH}_R = (N_2\sqrt{Q_{\text{eye}}}/S)^{4/3}$.
>
> **Work**
>
> $Q_{\text{eye}} = 1,297.8/2 = 648.9\text{ gpm}$. $\text{NPSH}_{R,\text{ds}} = (2100\sqrt{648.9}/9500)^{4/3} = 10.02\text{ ft}$.
>
> **Answer:** $NPSH_R,ds = 10.02$ ft

### PC1P4

A pump draws warm water ($P_v = 2.339\text{ kPa}$, $\gamma = 9.78\text{ kN/m}^3$) from an open tank at a site where barometric pressure is $P_{\text{atm}} = 90.5\text{ kPa}$. Suction piping losses are $h_{f,s} = 1.60\text{ m}$, pump $\text{NPSH}_R = 7.00\text{ m}$, and a safety margin of $1.00\text{ m}$ is required.

> [!question]- Part 1. Find the available barometric head above vapor pressure $(P_{\text{atm}} - P_v)/\gamma$ in m.
> **Hint**
>
> Divide $(P_{\text{atm}} - P_v)$ in kPa by $\gamma$ in $\text{kN/m}^3$.
>
> **Work**
>
> $(P_{\text{atm}} - P_v)/\gamma = (90.5 - 2.339)/9.78 = 9.014\text{ m}$.
>
> **Answer:** $(P_atm - P_v)/gamma = 9.014$ m

> [!question]- Part 2. Find the minimum required static suction head $z_{s,\min}$ in m (negative means suction lift is allowed; positive means flooded suction is required).
> **Hint**
>
> From $\text{NPSH}_{A,\text{req}} = (P_{\text{atm}} - P_v)/\gamma + z_{s,\min} - h_{f,s}$, solve for $z_{s,\min}$.
>
> **Work**
>
> $\text{NPSH}_{A,\text{req}} = 7.00 + 1.00 = 8.00\text{ m}$. $z_{s,\min} = 8.00 - 9.014 + 1.60 = 0.59\text{ m}$.
>
> **Answer:** $z_s,min = 0.5856$ m

### PC1P5

A centrifugal pump transfers $20^\circ\text{C}$ water ($\gamma = 9.792\text{ kN/m}^3$) from an open sump ($z_1 = 0$, $P_1 = 0$ gauge) to a pressurized tank ($z_2 = 12.0\text{ m}$, $P_2 = 60.0\text{ kPa}$ gauge) through $L = 220\text{ m}$ of $D = 125\text{ mm}$ pipe ($f = 0.024$, $\sum K_L = 6.5$). The pump curve is $H_p = 56.0 - 4000\,Q^2$ ($H_p$ in m, $Q$ in $\text{m}^3/\text{s}$) with $\eta_p = 76\%$.

> [!question]- Part 1. Find the total static head $H_{\text{static,tot}}$ in m and the system coefficient $K_{\text{sys}}$ in $\text{s}^2/\text{m}^5$.
> **Hint**
>
> $H_{\text{static,tot}} = z_2 + P_2/\gamma$ and $K_{\text{sys}} = (fL/D + \sum K_L)\cdot 8/(\pi^2 g D^4)$.
>
> **Work**
>
> $H_{\text{static,tot}} = 12.0 + 60.0/9.792 = 18.13\text{ m}$. $fL/D + \sum K_L = 48.740$, so $K_{\text{sys}} = 16,495.5\text{ s}^2/\text{m}^5$.
>
> **Answer:** $H_static,tot = 18.13$ m; $K_sys = 16,495.5$ s^2/m^5

> [!question]- Part 2. Find the operating flow rate $Q_{\text{op}}$ in L/s and operating head $H_{\text{op}}$ in m.
> **Hint**
>
> $Q_{\text{op}} = \sqrt{(A - H_{\text{static,tot}})/(B + K_{\text{sys}})}$ in $\text{m}^3/\text{s}$; multiply by $1000$ for L/s.
>
> **Work**
>
> $Q_{\text{op}} = \sqrt{(56.0 - 18.13)/(4000 + 16,495.5)} = 0.04299\text{ m}^3/\text{s} = 42.99\text{ L/s}$. $H_{\text{op}} = 56.0 - 4000(0.04299)^2 = 48.61\text{ m}$.
>
> **Answer:** $Q_op = 42.99$ L/s; $H_op = 48.61$ m

> [!question]- Part 3. Find the pump brake power $P_b$ in kW.
> **Hint**
>
> $P_b = \gamma Q_{\text{op}} H_{\text{op}} / \eta_p$ using $Q_{\text{op}}$ in $\text{m}^3/\text{s}$.
>
> **Work**
>
> $P_w = (9.792)(0.04299)(48.61) = 20.46\text{ kW}$, $P_b = 20.46/0.76 = 26.92\text{ kW}$.
>
> **Answer:** $P_b = 26.92$ kW

### PC1P6

A cold-water pump ($\gamma = 9.81\text{ kN/m}^3$) runs at $N_1 = 1800\text{ rpm}$ with $H_p = 40.0 - 0.007\,Q^2$ ($H$ in m, $Q$ in L/s) on a system $H_{\text{sys}} = 14.0 + 0.014\,Q^2$. Flow is reduced to $80\%$ of full-speed flow ($Q_2 = 0.80\,Q_1$). Throttled efficiency is $76\%$ and VFD efficiency is $80\%$.

> [!question]- Part 1. Find the full-speed operating flow $Q_1$ in L/s and the target flow $Q_2$ in L/s.
> **Hint**
>
> Equate $H_p = H_{\text{sys}}$ for $Q_1$, then multiply by $0.80$.
>
> **Work**
>
> $Q_1 = \sqrt{(40.0 - 14.0)/(0.007 + 0.014)} = 35.19\text{ L/s}$, $Q_2 = (0.80)(35.19) = 28.15\text{ L/s}$.
>
> **Answer:** $Q_1 = 35.19$ L/s; $Q_2 = 28.15$ L/s

> [!question]- Part 2. For discharge throttling, find the valve head loss $\Delta H_{\text{valve}}$ in m and throttled brake power $P_{b,\text{throt}}$ in kW.
> **Hint**
>
> $\Delta H_{\text{valve}} = H_p(Q_2) - H_{\text{sys}}(Q_2)$, and use $H_p(Q_2)$ in $P_{b,\text{throt}}$.
>
> **Work**
>
> $H_p(Q_2) = 34.45\text{ m}$, $H_{\text{sys}}(Q_2) = 25.09\text{ m}$, $\Delta H_{\text{valve}} = 9.36\text{ m}$. $P_{b,\text{throt}} = (9.81)(28.15/1000)(34.45)/0.76 = 12.52\text{ kW}$.
>
> **Answer:** $Delta H_valve = 9.360$ m; $P_b,throt = 12.52$ kW

> [!question]- Part 3. For VFD control, find the required pump speed $N_2$ in rpm and VFD brake power $P_{b,\text{VFD}}$ in kW.
> **Hint**
>
> $r = \sqrt{(H_{\text{sys}}(Q_2) + B Q_2^2)/A}$, $N_2 = r N_1$, and $P_{b,\text{VFD}} = \gamma Q_2 H_{\text{sys}}(Q_2)/\eta_{\text{VFD}}$.
>
> **Work**
>
> $r = \sqrt{(25.09 + 0.007(28.15)^2)/40.0} = 0.8752$, $N_2 = 1,575\text{ rpm}$. $P_{b,\text{VFD}} = (9.81)(28.15/1000)(25.09)/0.80 = 8.66\text{ kW}$.
>
> **Answer:** $N_2 = 1,575$ rpm; $P_b,VFD = 8.662$ kW

### PC1P7

Two dissimilar pumps operate in series pumping cold water ($\gamma = 9.81\text{ kN/m}^3$) against a steep system $H_{\text{sys}} = 20.0 + 0.010\,Q^2$ ($H$ in m, $Q$ in L/s): Pump A has $H_A = 40.0 - 0.010\,Q^2$ ($\eta_A = 80\%$), and Pump B has $H_B = 28.0 - 0.010\,Q^2$ ($\eta_B = 72\%$).

> [!question]- Part 1. Find the maximum valid series flow limit $Q_{\lim}$ in L/s and the combined series operating flow $Q_s$ in L/s.
> **Hint**
>
> $Q_{\lim} = \min(\sqrt{A_1/B_1}, \sqrt{A_2/B_2})$. Add heads vertically: $H_{\text{series}} = (A_1 + A_2) - (B_1 + B_2)Q^2$.
>
> **Work**
>
> $Q_{\max,A} = 63.25$, $Q_{\max,B} = 52.92$, so $Q_{\lim} = 52.92\text{ L/s}$. $Q_s = \sqrt{(68.0 - 20.0)/(0.020 + 0.010)} = 40.00\text{ L/s}$.
>
> **Answer:** $Q_lim = 52.92$ L/s; $Q_s = 40.00$ L/s

> [!question]- Part 2. Find the combined series head $H_s$ in m and total brake power $P_{b,\text{tot}}$ in kW.
> **Hint**
>
> Compute $H_A(Q_s)$ and $H_B(Q_s)$ separately, then sum $P_{b,A} + P_{b,B}$.
>
> **Work**
>
> $H_A = 24.00\text{ m}$, $H_B = 12.00\text{ m}$, $H_s = 36.00\text{ m}$. $P_{b,A} = 11.77\text{ kW}$, $P_{b,B} = 6.54\text{ kW}$, $P_{b,\text{tot}} = 18.31\text{ kW}$.
>
> **Answer:** $H_s = 36.00$ m; $P_b,tot = 18.31$ kW

### PC1P8

Two identical centrifugal pumps, each with characteristic curve $H_1 = 52.0 - 0.016\,Q^2$ ($H$ in m, $Q$ in L/s), operate in parallel against a system curve $H_{\text{sys}} = 10.0 + 0.010\,Q^2$.

> [!question]- Part 1. Find the combined two-pump total flow $Q_{\text{tot}}$ in L/s and header operating head $H_{\text{op},2}$ in m.
> **Hint**
>
> For 2 identical pumps in parallel, $H_{\text{par}} = A - (B/4)Q_{\text{tot}}^2$.
>
> **Work**
>
> $B/4 = 0.0040$. $Q_{\text{tot}} = \sqrt{(52.0 - 10.0)/(0.0040 + 0.010)} = 54.77\text{ L/s}$ ($27.39\text{ L/s}$ per pump). $H_{\text{op},2} = 52.0 - 0.0040(54.77)^2 = 40.00\text{ m}$.
>
> **Answer:** $Q_tot = 54.77$ L/s; $H_op,2 = 40.00$ m

> [!question]- Part 2. If one pump trips off, find the surviving pump's flow $Q_{1,\text{alone}}$ in L/s and its percentage runout jump above its two-pump flow.
> **Hint**
>
> Solve $A - B Q_{1,\text{alone}}^2 = H_{\text{static}} + K Q_{1,\text{alone}}^2$, then compare with $Q_{\text{tot}}/2$.
>
> **Work**
>
> $Q_{1,\text{alone}} = \sqrt{(52.0 - 10.0)/(0.016 + 0.010)} = 40.19\text{ L/s}$. Runout jump $= (40.19 - 27.39)/27.39 \times 100\% = 46.8\%$.
>
> **Answer:** $Q_1,alone = 40.19$ L/s; $Runout jump = 46.76$ %


## Terms

> [!question]- PC1T1. Cavitation
> Formation of vapor cavities in the low-pressure suction zone (impeller eye) when local absolute pressure drops to or below the liquid's vapor pressure $P_v$, followed by violent bubble collapse in higher-pressure zones, causing gravel-like noise, head drop, vibration, and metal pitting.

> [!question]- PC1T2. 3% head-drop criterion ($\text{NPSH}_R$ or $\text{NPSH}_{3\%}$)
> The Hydraulic Institute and ISO 9906 test standard at constant speed $N$ and flow $Q$ where suction head is reduced until total dynamic head drops 3% below the non-cavitating baseline $H_0$.

> [!question]- PC1T3. Incipient cavitation ($\text{NPSH}_i$)
> The higher suction head at which the very first vapor bubbles begin forming inside the impeller eye, before any measurable 3% head drop occurs.

> [!question]- PC1T4. $\text{NPSH}_A$ vs. $\text{NPSH}_R$
> $\text{NPSH}_A$ (Available) is a property of the installation (tank pressure, elevation, fluid temperature, suction piping losses); $\text{NPSH}_R$ (Required) is a property of the pump impeller and rises roughly as $Q^2$.

> [!question]- PC1T5. Thoma cavitation number ($\sigma$)
> Dimensionless ratio $\sigma = \text{NPSH}_A/H$ comparing available suction head to total dynamic head; safe operation requires $\sigma > \sigma_c = \text{NPSH}_R/H$.

> [!question]- PC1T6. Suction specific speed ($S$ or $N_{ss}$)
> Impeller-eye cavitation index $S = N\sqrt{Q_{\text{eye}}}/\text{NPSH}_R^{3/4}$; commercial pumps typically run $8{,}000$ to $11{,}000$ in US units (rpm, gpm per eye, ft), with values above $11{,}000$ risking part-load suction recirculation.

> [!question]- PC1T7. System head curve ($H_{\text{sys}}$)
> The piping network's head demand versus flow rate, equal to total static head (elevation plus tank pressure difference) plus parabolic friction and minor losses ($K_{\text{sys}} Q^2$).

> [!question]- PC1T8. Operating point (duty point)
> The unique intersection of the pump curve $H_p(Q)$ and system head curve $H_{\text{sys}}(Q)$ where head supplied equals head demanded.

> [!question]- PC1T9. Preferred Operating Region (POR)
> The Hydraulic Institute recommended continuous operating band of 70% to 120% of Best Efficiency Point (BEP) flow, avoiding low-flow recirculation on the left and runout or cavitation on the right.

> [!question]- PC1T10. Single-pump runout
> When one pump in a parallel set trips off, header pressure drops and the surviving pump slides right along its $H$--$Q$ curve to a higher flow rate than it carried during multi-pump operation, risking cavitation and motor overload.

> [!question]- PC1T11. Dead-heading
> Operating a centrifugal pump at zero flow against a closed valve or against a higher header pressure from a stronger parallel pump (when $H_{\text{op}} \ge H_{0,2}$), causing trapped casing liquid to overheat and flash.


## Theory check

> [!question]- PC1C1. Why does throttling a suction valve trigger cavitation, whereas throttling a discharge valve often stops it?
> Throttling a suction valve adds a large minor loss directly to $h_{f,s}$, dropping $\text{NPSH}_A$ immediately. Throttling a discharge valve leaves $h_{f,s}$ untouched and moves the operating point left to lower flow $Q$, which lowers $\text{NPSH}_R$ and reduces suction-pipe friction.

> [!question]- PC1C2. Why does velocity head $V_s^2/(2g)$ appear in the suction-flange $\text{NPSH}_A$ equation but vanish in the source-tank equation?
> The tank equation starts at the quiet liquid surface ($V_0 \approx 0$), whose total head already accounts for the static pressure converted into kinetic energy as liquid accelerates into the suction pipe.

> [!question]- PC1C3. A deaerator holds saturated water at $400\text{ kPa}$. Does raising its steam pressure to $600\text{ kPa}$ (still saturated) increase $\text{NPSH}_A$?
> No. Because the water stays saturated, $P_v$ rises to match $P_0 = 600\text{ kPa}$, so $(P_0 - P_v)/\gamma$ stays zero and $\text{NPSH}_A = z_s - h_{f,s}$ is unchanged.

> [!question]- PC1C4. How do hot water and high site altitude affect maximum suction lift?
> Hot water raises vapor head $P_v/\gamma$ sharply (from $0.24\text{ m}$ at $20^\circ\text{C}$ to $4.97\text{ m}$ at $80^\circ\text{C}$ and $10.79\text{ m}$ at $100^\circ\text{C}$), while every $1000\text{ m}$ of altitude strips about $1.0$ to $1.2\text{ m}$ of atmospheric head, both reducing available suction lift.

> [!question]- PC1C5. How does switching from a single-suction to a double-suction impeller affect $\text{NPSH}_R$ at the same speed $N$, total flow $Q$, and suction specific speed $S$?
> Each eye carries half the flow ($Q_{\text{eye}} = Q/2$), which reduces $\text{NPSH}_R$ by a factor of $(1/2)^{2/3} = 0.630$ (a 37% reduction).

> [!question]- PC1C6. How does pipe aging (scale buildup and corrosion) shift the system head curve and operating point over time?
> Scale raises wall roughness and shrinks effective diameter $D$, increasing $K_{\text{sys}}$. The system curve swings steeper and shifts the operating point left (lower flow, higher head).

> [!question]- PC1C7. Why does the affinity cube law $P_2 = P_1(Q_2/Q_1)^3$ underestimate VFD shaft power when static head $H_{\text{static}} > 0$?
> With nonzero static head, the system curve does not pass through the origin, so the pump must still develop head above $H_{\text{static}}$ to move liquid. Speed cannot drop as far as $Q_2/Q_1$, yielding smaller power savings than $r^3$.

> [!question]- PC1C8. Which pump arrangement (series or parallel) fits a steep friction-dominated system vs. a flat static-dominated system, and which pump goes upstream in series?
> Series fits steep, friction-dominated systems (adds head); parallel fits flat, static-dominated systems (adds flow). In series, the pump with the lower $\text{NPSH}_R$ goes upstream, and the downstream casing must be rated for the full combined discharge pressure.

> [!question]- PC1C9. Why must parallel pump motors and $\text{NPSH}_R$ be checked at single-pump operation, and what happens if dissimilar parallel pumps are throttled above the weaker pump's shutoff head?
> If one pump trips, header pressure drops and the surviving pump runs out to higher flow (higher $\text{NPSH}_R$ and brake power). If header head exceeds the weaker pump's shutoff head $H_{0,2}$, its check valve closes and it dead-heads at zero flow, overheating trapped water.
