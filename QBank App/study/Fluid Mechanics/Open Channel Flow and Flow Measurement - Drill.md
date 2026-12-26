---
type: drill-set
generated: drill_to_md
drill: fmech-open-channel-flow-and-flow
area: Power and Industrial Plant Engineering (PIPE)
subject: Fluid Mechanics
semester: 3rd Year - 1st Semester
topic: "Open Channel Flow and Flow Measurement"
companion: "[[Open Channel Flow and Flow Measurement - Reviewer]]"
tags:
  - drill
---
# Open Channel Flow and Flow Measurement - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Open Channel Flow and Flow Measurement - Reviewer]].

## Formulas from memory

> [!question]- OCF1. Hydraulic radius $R$ and hydraulic depth $D_h$ of an open channel
> $$R = \frac{A}{P}, \qquad D_h = \frac{A}{T}$$ where $A$ is flow area, $P$ is wetted perimeter, and $T$ is top water-surface width.

> [!question]- OCF2. Manning uniform-flow velocity equation in SI and US customary units
> $$V = \frac{1}{n}R^{2/3}S^{1/2} \quad (\text{SI}), \qquad V = \frac{1.486}{n}R^{2/3}S^{1/2} \quad (\text{US})$$ with $Q = AV$, $R$ in m (or ft), and $S$ the dimensionless bed slope.

> [!question]- OCF3. Chezy equation and its link to Darcy friction factor $f$ and Manning $n$
> $$V = C\sqrt{RS}, \qquad C = \sqrt{\frac{8g}{f}} = \frac{R^{1/6}}{n}$$ where $C$ has units of $\text{m}^{1/2}/\text{s}$ in SI.

> [!question]- OCF4. Best hydraulic section conditions for a rectangle and a trapezoid (fixed side slope $m$ H:1 V)
> Every best section has $R = y/2$. Rectangle: $b = 2y$ ($A = 2y^2$). Trapezoid: $b = 2y(\sqrt{1+m^2} - m)$, with the overall best trapezoid at $m = 1/\sqrt{3}$ (half a regular hexagon).

> [!question]- OCF5. Specific energy $E$, critical depth $y_c$, and minimum specific energy $E_c$ in a rectangular channel
> $$E = y + \frac{V^2}{2g} = y + \frac{q^2}{2gy^2}, \qquad y_c = \left(\frac{q^2}{g}\right)^{1/3}, \qquad E_c = \frac{3}{2}y_c$$ where $q = Q/b$ is discharge per unit width.

> [!question]- OCF6. Froude number $Fr$ and the general critical-flow condition for any channel shape
> $$Fr = \frac{V}{\sqrt{gD_h}} = \frac{V}{\sqrt{gA/T}}, \qquad \frac{Q^2 T}{gA^3} = 1 \text{ at critical flow}$$

> [!question]- OCF7. Belanger hydraulic-jump conjugate depth ratio $y_2/y_1$ and energy loss $\Delta E$
> $$\frac{y_2}{y_1} = \frac{1}{2}\left(\sqrt{1 + 8Fr_1^2} - 1\right), \qquad \Delta E = \frac{(y_2 - y_1)^3}{4y_1 y_2}$$ with power dissipated $P = \gamma Q \Delta E$.

> [!question]- OCF8. Pitot-static tube velocity from stagnation-static pressure difference and from a differential manometer
> $$V = \sqrt{\frac{2(p_0 - p)}{\rho}} = \sqrt{2gh\left(\frac{\rho_m}{\rho} - 1\right)}$$ where $\rho_m$ is manometer fluid density and $h$ is the manometer deflection.

> [!question]- OCF9. Tank orifice discharge $Q$, jet velocity $V_c$, and relation among $C_d$, $C_c$, and $C_v$
> $$Q = C_d a_0 \sqrt{2gh}, \qquad V_c = C_v\sqrt{2gh}, \qquad C_d = C_c C_v$$ where $a_0$ is the orifice area and jet diameter at the vena contracta is $d_c = \sqrt{C_c}\,d_0$.

> [!question]- OCF10. Time to lower the liquid level from $h_1$ to $h_2$ in a vertical cylindrical tank through a bottom orifice
> $$t = \frac{2A}{C_d a \sqrt{2g}}\left(\sqrt{h_1} - \sqrt{h_2}\right)$$ where $A$ is the tank cross-sectional area, $a$ is the orifice area, and $h_1, h_2$ are measured above the orifice.

> [!question]- OCF11. Common discharge equation for obstruction meters (venturi, flow nozzle, orifice plate)
> $$Q = C_d E A_2 \sqrt{\frac{2\Delta p}{\rho}}, \qquad E = \frac{1}{\sqrt{1 - \beta^4}}, \qquad \beta = \frac{d_2}{D_1}$$ with $\Delta p = (\rho_m - \rho)gh$ for a differential manometer.

> [!question]- OCF12. Francis rectangular weir formula (SI) and V-notch (triangular) weir discharge formula
> Rectangular (Francis, SI): $$Q = 1.84(L - 0.1nH)H^{3/2}$$ (use $3.33$ in US units, $n = 0, 1, 2$ contractions). V-notch: $$Q = \frac{8}{15}C_d\sqrt{2g}\tan\left(\frac{\theta}{2}\right)H^{5/2}$$ ($1.417H^{5/2}$ at $90^\circ$, $C_d = 0.60$).


## Problems with fresh numbers

### OCP1

A trapezoidal concrete canal has a bottom width of 4.0 m, side slopes of 1.5 horizontal to 1 vertical, a uniform water depth of 1.60 m, Manning roughness $n = 0.014$, and bed slope $S = 0.0006$.

> [!question]- Part 1. Find the volume discharge $Q$ in $\text{m}^3/\text{s}$.
> **Hint**
>
> Compute $A = (b + my)y$, $P = b + 2y\sqrt{1+m^2}$, $R = A/P$, then $Q = \frac{1}{n}AR^{2/3}S^{1/2}$.
>
> **Work**
>
> $A = (4.0 + 1.5\times1.60)(1.60) = 10.240\text{ m}^2$, $P = 4.0 + 2(1.60)\sqrt{1 + 1.5^2} = 9.769\text{ m}$, $R = 1.0482\text{ m}$. $Q = \frac{1}{ 0.014 }(10.240)(1.0482)^{2/3}(0.0006)^{1/2} = 18.49\text{ m}^3/\text{s}$.
>
> **Answer:** $Q = 18.49$ m^3/s

> [!question]- Part 2. Find the mean velocity $V$ in $\text{m/s}$ and the Froude number $Fr$.
> **Hint**
>
> $V = Q/A$, $T = b + 2my$, $D_h = A/T$, and $Fr = V/\sqrt{gD_h}$.
>
> **Work**
>
> $V = 18.488/10.240 = 1.805\text{ m/s}$, $T = 4.0 + 2(1.5)(1.60) = 8.80\text{ m}$, $D_h = 1.1636\text{ m}$, $Fr = 1.805/\sqrt{9.81(1.1636)} = 0.534$.
>
> **Answer:** $V = 1.805$ m/s; $Fr = 0.5344$

### OCP2

A rectangular concrete flume ($n = 0.012$, bed slope $S = 0.0015$) must carry a uniform discharge of 11.5 $\text{m}^3/\text{s}$ using the best hydraulic section.

> [!question]- Part 1. Find the optimal depth $y$ and bottom width $b$ in m.
> **Hint**
>
> For a best rectangular section, $b = 2y$, $A = 2y^2$, and $R = y/2$. Substitute into Manning's equation and solve for $y^{8/3}$.
>
> **Work**
>
> $y^{8/3} = \frac{Qn\cdot 2^{2/3}}{2\sqrt{S}} = \frac{(11.5)(0.012)(2^{2/3})}{2\sqrt{ 0.0015 }} = 2.8281 \Rightarrow y = 1.477\text{ m}$, $b = 2y = 2.954\text{ m}$.
>
> **Answer:** $y = 1.477$ m; $b = 2.954$ m

> [!question]- Part 2. Find the resulting mean flow velocity $V$ in m/s.
> **Hint**
>
> $A = 2y^2$ and $V = Q/A$.
>
> **Work**
>
> $A = 2(1.477)^2 = 4.362\text{ m}^2$, $V = 11.5/4.362 = 2.637\text{ m/s}$.
>
> **Answer:** $V = 2.637$ m/s

### OCP3

Water flows in a rectangular channel 4.0 m wide at a discharge of 17.0 $\text{m}^3/\text{s}$ and a depth of 1.60 m.

> [!question]- Part 1. Find the specific energy $E$ in m and the Froude number $Fr$.
> **Hint**
>
> $q = Q/b$, $V = q/y$, $E = y + V^2/(2g)$, and $Fr = V/\sqrt{gy}$.
>
> **Work**
>
> $q = 17.0/4.0 = 4.250\text{ m}^2/\text{s}$, $V = 4.250/1.60 = 2.656\text{ m/s}$. $E = 1.60 + 2.656^2/(2\times 9.81) = 1.960\text{ m}$, $Fr = 2.656/\sqrt{9.81(1.60)} = 0.670$.
>
> **Answer:** $E = 1.960$ m; $Fr = 0.6705$

> [!question]- Part 2. Find the critical depth $y_c$ and minimum specific energy $E_{\min}$ in m.
> **Hint**
>
> For a rectangular channel, $y_c = (q^2/g)^{1/3}$ and $E_{\min} = 1.5\,y_c$.
>
> **Work**
>
> $y_c = (4.250^2 / 9.81)^{1/3} = 1.226\text{ m}$, $E_{\min} = 1.5(1.226) = 1.838\text{ m}$.
>
> **Answer:** $y_c = 1.226$ m; $E_min = 1.838$ m

### OCP4

A hydraulic jump forms downstream of a sluice gate in a rectangular channel 5.0 m wide. Just upstream of the jump, the supercritical stream has depth $y_1 = 0.35$ m and velocity $V_1 = 8.00$ m/s.

> [!question]- Part 1. Find the upstream Froude number $Fr_1$ and the downstream conjugate depth $y_2$ in m.
> **Hint**
>
> $Fr_1 = V_1/\sqrt{gy_1}$ and $y_2 = \frac{y_1}{2}(\sqrt{1 + 8Fr_1^2} - 1)$.
>
> **Work**
>
> $Fr_1 = 8.00/\sqrt{9.81(0.35)} = 4.317$. $y_2 = \frac{ 0.35 }{2}(\sqrt{1 + 8(4.317)^2} - 1) = 1.969\text{ m}$.
>
> **Answer:** $Fr_1 = 4.317$; $y_2 = 1.969$ m

> [!question]- Part 2. Find the head loss $\Delta E$ in m and the total power dissipated $P$ in kW.
> **Hint**
>
> $\Delta E = (y_2 - y_1)^3 / (4y_1 y_2)$ and $P = \gamma Q \Delta E$ with $\gamma = 9.81\text{ kN/m}^3$.
>
> **Work**
>
> $\Delta E = (1.969 - 0.35)^3 / [4(0.35)(1.969)] = 1.540\text{ m}$. $Q = (5.0)(0.35)(8.00) = 14.00\text{ m}^3/\text{s}$, $P = 9.81(14.00)(1.540) = 211.5\text{ kW}$.
>
> **Answer:** $Delta E = 1.540$ m; $P = 211.5$ kW

### OCP5

A vertical cylindrical tank of diameter 2.00 m holds water to an initial depth of 3.5 m above a sharp-edged bottom orifice of diameter 50 mm ($C_c = 0.61$, $C_v = 0.97$).

> [!question]- Part 1. Find the initial discharge $Q$ in L/s and initial jet velocity $V_c$ in m/s.
> **Hint**
>
> $C_d = C_c C_v$, $Q = C_d a_0 \sqrt{2gh_1}$ (multiply by 1000 for L/s), and $V_c = C_v \sqrt{2gh_1}$.
>
> **Work**
>
> $C_d = (0.61)(0.97) = 0.5917$, $a_0 = \frac{\pi}{4}(0.050)^2 = 0.001963\text{ m}^2$. $V_c = 0.97\sqrt{2(9.81)(3.5)} = 8.04\text{ m/s}$, $Q = 0.5917(0.001963)\sqrt{2(9.81)(3.5)} = 0.00963\text{ m}^3/\text{s} = 9.63\text{ L/s}$.
>
> **Answer:** $Q = 9.628$ L/s; $V_c = 8.038$ m/s

> [!question]- Part 2. Find the time $t$ in minutes for the water level to drop from 3.5 m to 1.4 m.
> **Hint**
>
> For a vertical cylinder, $t = \frac{2A}{C_d a_0 \sqrt{2g}}(\sqrt{h_1} - \sqrt{h_2})$ in seconds, then divide by 60.
>
> **Work**
>
> $A = \frac{\pi}{4}(2.00)^2 = 3.142\text{ m}^2$. $t = \frac{2(3.142)(\sqrt{ 3.5 } - \sqrt{ 1.4 })}{(0.5917)(0.001963)\sqrt{2(9.81)}} = 839.5\text{ s} = 13.99\text{ min}$.
>
> **Answer:** $t = 13.99$ min

### OCP6

A horizontal venturi meter in a water line ($\rho = 1000\text{ kg/m}^3$) has an inlet diameter of 300 mm and a throat diameter of 135.0 mm. The measured pressure drop is 35 kPa and the discharge coefficient is $C_d = 0.96$.

> [!question]- Part 1. Find the actual discharge $Q$ in L/s.
> **Hint**
>
> Compute $\beta = d_2/D_1$, $E = 1/\sqrt{1-\beta^4}$, $A_2 = \pi d_2^2/4$, and $Q = C_d E A_2 \sqrt{2\Delta p/\rho}$.
>
> **Work**
>
> $\beta = 0.450$, $E = 1/\sqrt{1-0.450^4} = 1.0212$, $A_2 = 0.01431\text{ m}^2$. $Q = (0.96)(1.0212)(0.01431)\sqrt{2(35\times 10^3)/1000} = 0.1174\text{ m}^3/\text{s} = 117.4\text{ L/s}$.
>
> **Answer:** $Q = 117.4$ L/s

> [!question]- Part 2. Find the mean velocity at the throat $V_2$ in m/s.
> **Hint**
>
> $V_2 = Q / A_2$.
>
> **Work**
>
> $V_2 = 0.1174 / 0.01431 = 8.20\text{ m/s}$.
>
> **Answer:** $V_2 = 8.202$ m/s

### OCP7

A pitot-static tube ($C_p = 1.00$) is inserted into a pipe carrying a liquid of specific gravity $\text{SG} = 0.85$. It is connected to a mercury ($\text{SG}_m = 13.6$) differential U-tube manometer that reads 40 mm.

> [!question]- Part 1. Find the dynamic pressure difference $\Delta p = p_0 - p$ in kPa.
> **Hint**
>
> $\Delta p = (\rho_m - \rho) g h_m$.
>
> **Work**
>
> $\Delta p = (13.6 - 0.85)(1000)(9.81)(0.040)/1000 = 5.00\text{ kPa}$.
>
> **Answer:** $Delta p = 5.003$ kPa

> [!question]- Part 2. Find the local fluid velocity $V$ in m/s.
> **Hint**
>
> $V = C_p \sqrt{2g h_m (\text{SG}_m/\text{SG} - 1)}$. Do not omit the $-1$ for a liquid pipe fluid.
>
> **Work**
>
> $V = 1.00\sqrt{2(9.81)(0.040)(13.6/0.85 - 1)} = 3.43\text{ m/s}$.
>
> **Answer:** $V = 3.431$ m/s

### OCP8

An irrigation station uses two sharp-crested weirs: (1) a rectangular weir of crest length 2.25 m with two end contractions operating at a head of 0.20 m, and (2) a $90^\circ$ V-notch weir ($C_d = 0.59$) operating at a head of 0.20 m.

> [!question]- Part 1. Using the Francis formula (SI), find the discharge $Q_{\text{rect}}$ over the rectangular weir in $\text{m}^3/\text{s}$.
> **Hint**
>
> With two end contractions ($n = 2$), $L_e = L - 0.1(2)H$ and $Q = 1.84 L_e H^{3/2}$.
>
> **Work**
>
> $L_e = 2.25 - 0.2(0.20) = 2.210\text{ m}$. $Q_{\text{rect}} = 1.84(2.210)(0.20)^{1.5} = 0.364\text{ m}^3/\text{s}$.
>
> **Answer:** $Q_rect = 0.3637$ m^3/s

> [!question]- Part 2. Find the discharge $Q_{\text{vee}}$ over the $90^\circ$ V-notch weir in L/s.
> **Hint**
>
> $Q = \frac{8}{15}C_d\sqrt{2g}\tan(45^\circ)H^{5/2}$ in $\text{m}^3/\text{s}$, then multiply by 1000 for L/s.
>
> **Work**
>
> $Q_{\text{vee}} = \frac{8}{15}(0.59)\sqrt{2(9.81)}(1)(0.20)^{2.5} = 0.02493\text{ m}^3/\text{s} = 24.9\text{ L/s}$.
>
> **Answer:** $Q_vee = 24.93$ L/s


## Terms

> [!question]- OCT1. Open channel
> A conduit carrying a liquid with a free surface at atmospheric pressure, driven by gravity along the bed slope. A partly full pipe is an open channel, whereas a full pipe under pressure is not.

> [!question]- OCT2. Prismatic channel, flume, and culvert
> A prismatic channel has constant cross-section and bed slope along its length. A flume is an open channel supported above ground on a structure; a culvert is a short covered channel running under a road or embankment.

> [!question]- OCT3. Uniform flow and normal depth ($y_n$)
> Steady prismatic flow in which depth and velocity remain constant along the channel, so the bed slope, water-surface slope, and energy grade line are parallel. The constant depth at which gravity balances friction is the normal depth $y_n$.

> [!question]- OCT4. Best hydraulic section
> The cross-sectional proportions that maximize discharge for a fixed flow area, slope, and roughness by minimizing the wetted perimeter $P$. Every best hydraulic section satisfies $R = y/2$.

> [!question]- OCT5. Specific energy ($E$) and alternate depths
> Specific energy is the energy head measured above the channel bed, $E = y + V^2/(2g)$. For any $E$ above $E_{\min}$ at fixed $q$, two positive depths share the same specific energy (one subcritical, one supercritical): these are alternate depths.

> [!question]- OCT6. Hydraulic jump and conjugate (sequent) depths
> An abrupt, turbulent transition from supercritical ($Fr_1 > 1$) to subcritical ($Fr_2 < 1$) flow that conserves momentum while dissipating energy. The upstream and downstream depths $y_1$ and $y_2$ are called conjugate (or sequent) depths.

> [!question]- OCT7. Vena contracta
> The narrowest cross-section of a fluid jet just downstream of a sharp-edged orifice (about half a diameter away), where streamlines become parallel and static pressure is minimum.

> [!question]- OCT8. Velocity-of-approach factor ($E$) and expansion factor ($Y$)
> In obstruction meters, $E = 1/\sqrt{1 - \beta^4}$ corrects for non-zero upstream approach velocity, while $Y < 1$ corrects for gas density dropping between the upstream tap and the throat ($Y = 1$ for liquids).

> [!question]- OCT9. Rotameter (variable-area meter)
> A vertically mounted tapered tube containing a float that rises until upward fluid drag balances net float weight, maintaining a constant pressure drop while varying the annular flow area nearly linearly with $Q$.

> [!question]- OCT10. Suppressed weir, contracted weir, and Cipolletti weir
> A suppressed rectangular weir spans the full channel width ($n = 0$ end contractions); a contracted weir is narrower than the channel ($n = 1$ or $2$). A Cipolletti weir is trapezoidal with 1H:4V sloping sides that compensate for end contractions so $L_e = L$.


## Theory check

> [!question]- OCC1. At what relative depths $y/D$ does a partly full circular pipe achieve maximum discharge and maximum velocity?
> Maximum discharge occurs at $y = 0.938D$ ($1.076\,Q_{\text{full}}$) and maximum velocity occurs at $y = 0.81D$ ($1.14\,V_{\text{full}}$). At half depth ($y = 0.5D$), $R = D/4$, so $V = V_{\text{full}}$ and $Q = 0.5\,Q_{\text{full}}$.

> [!question]- OCC2. What happens to the water depth when a subcritical flow passes over a smooth bed hump, and what causes choking?
> In subcritical flow ($Fr < 1$), the depth falls and the water speeds up over the hump because $E_2 = E_1 - \Delta z$ moves left along the upper branch of the specific-energy curve. If $\Delta z > E_1 - E_c$, the flow chokes and the upstream depth must rise.

> [!question]- OCC3. Why can you not apply Bernoulli's equation across a hydraulic jump, and in which direction can a jump occur?
> A hydraulic jump dissipates large amounts of mechanical energy in its turbulent roller, so energy is not conserved (momentum is conserved instead). A jump can only occur from supercritical ($Fr_1 > 1$) to subcritical ($Fr_2 < 1$) flow, never the reverse.

> [!question]- OCC4. Why is the coefficient of discharge $C_d$ of a sharp-edged orifice always smaller than its coefficient of velocity $C_v$?
> Because $C_d = C_c C_v$. While $C_v \approx 0.97$ to $0.99$ accounts only for small friction losses, the jet contracts to a vena contracta with $C_c \approx 0.61$ to $0.64 < 1$, pulling $C_d$ down to about $0.60$ to $0.62$.

> [!question]- OCC5. Compare the time to empty a vertical cylindrical tank with the time to discharge the same volume at the initial flow rate, and state how the draining time splits between the top and bottom halves.
> Emptying takes exactly twice as long as discharging the same volume at the initial rate. Because head falls as $\sqrt{h}$, the top half of the volume drains in $29.3\%$ of the total time and the bottom half takes $70.7\%$.

> [!question]- OCC6. Rank the three main obstruction meters (venturi meter, flow nozzle, orifice plate) from smallest to largest permanent pressure loss, and explain why the orifice plate has the largest loss.
> Smallest to largest permanent loss: venturi meter (5 to 15% of $\Delta p$), flow nozzle, orifice plate (50 to 90% of $\Delta p$). An orifice plate has no gradual diffuser, so the jet expands abruptly after the vena contracta and turbulent mixing dissipates most of the kinetic energy.

> [!question]- OCC7. Does an inclined venturi meter with a U-tube differential manometer require a separate elevation correction term $\gamma(z_1 - z_2)$?
> No. A differential manometer connected across the two pressure taps directly measures the piezometric pressure difference $(p_1 + \gamma z_1) - (p_2 + \gamma z_2) = (\rho_m - \rho)gh$, regardless of the meter's inclination.

> [!question]- OCC8. Why is a V-notch weir preferred over a rectangular weir for measuring small or widely varying flows, and how does a relative head error affect $Q$?
> A V-notch gives a larger, easier-to-read head $H$ at low flow because its width narrows toward the vertex. Since $Q \propto H^{5/2}$ for a V-notch (vs. $H^{3/2}$ for a rectangular weir), a $1\%$ error in head causes a $2.5\%$ error in $Q$ (vs. $1.5\%$ for a rectangle).
