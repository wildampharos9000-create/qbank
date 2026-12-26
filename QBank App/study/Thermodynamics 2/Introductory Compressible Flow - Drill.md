---
type: drill-set
generated: drill_to_md
drill: thermo2-introductory-compressible-flow
area: Power and Industrial Plant Engineering (PIPE)
subject: Thermodynamics 2
semester: 2nd Year - 2nd Semester
topic: "Introductory Compressible Flow"
companion: "[[Introductory Compressible Flow - Reviewer]]"
tags:
  - drill
---
# Introductory Compressible Flow - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Introductory Compressible Flow - Reviewer]].

## Formulas from memory

> [!question]- CF1F1. Stagnation enthalpy $h_0$ and stagnation temperature $T_0$ for an ideal gas (with $V$ in m/s and $c_p$ in kJ/(kg$\cdot$K))
> $$h_0 = h + \frac{V^2}{2000} \quad (\text{kJ/kg}), \qquad T_0 = T + \frac{V^2}{2000 c_p} \quad (\text{K})$$ The term $V^2/(2000 c_p)$ is the dynamic temperature.

> [!question]- CF1F2. Isentropic stagnation pressure ratio $P_0/P$ and density ratio $\rho_0/\rho$ from $T_0/T$
> $$\frac{P_0}{P} = \left(\frac{T_0}{T}\right)^{k/(k-1)}, \qquad \frac{\rho_0}{\rho} = \left(\frac{T_0}{T}\right)^{1/(k-1)}$$ For air ($k = 1.4$), the exponents are $3.5$ and $2.5$.

> [!question]- CF1F3. Speed of sound $c$ (general thermodynamic form and ideal-gas form) and Mach number $\text{Ma}$
> $$c = \sqrt{\left(\frac{\partial P}{\partial \rho}\right)_s} = \sqrt{kRT}, \qquad \text{Ma} = \frac{V}{c}$$ Use $R$ in J/(kg$\cdot$K) (287 for air) and absolute temperature $T$ in K.

> [!question]- CF1F4. Area-velocity and area-pressure relations for steady 1D isentropic flow
> $$\frac{dA}{A} = -\frac{dV}{V}\left(1 - \text{Ma}^2\right) = \frac{dP}{\rho V^2}\left(1 - \text{Ma}^2\right)$$ The sign of $(1 - \text{Ma}^2)$ reverses between subsonic ($\text{Ma} < 1$) and supersonic ($\text{Ma} > 1$) flow.

> [!question]- CF1F5. Isentropic stagnation-to-static ratios $T_0/T$, $P_0/P$, and $\rho_0/\rho$ in terms of Mach number
> $$\frac{T_0}{T} = 1 + \frac{k-1}{2}\text{Ma}^2, \qquad \frac{P_0}{P} = \left(1 + \frac{k-1}{2}\text{Ma}^2\right)^{k/(k-1)}, \qquad \frac{\rho_0}{\rho} = \left(1 + \frac{k-1}{2}\text{Ma}^2\right)^{1/(k-1)}$$

> [!question]- CF1F6. Critical (sonic, $\text{Ma} = 1$) temperature, pressure, and density ratios, plus numerical values for air ($k = 1.4$)
> $$\frac{T^*}{T_0} = \frac{2}{k+1}, \qquad \frac{P^*}{P_0} = \left(\frac{2}{k+1}\right)^{k/(k-1)}, \qquad \frac{\rho^*}{\rho_0} = \left(\frac{2}{k+1}\right)^{1/(k-1)}$$ For air ($k = 1.4$): $T^*/T_0 = 0.8333$, $P^*/P_0 = 0.5283$, $\rho^*/\rho_0 = 0.6339$.

> [!question]- CF1F7. Isentropic area ratio $A/A^*$ as a function of Mach number
> $$\frac{A}{A^*} = \frac{1}{\text{Ma}}\left[\frac{2}{k+1}\left(1 + \frac{k-1}{2}\text{Ma}^2\right)\right]^{(k+1)/[2(k-1)]}$$ For air ($k = 1.4$), the exponent is $3$. Every $A/A^* > 1$ has two Mach roots (one subsonic, one supersonic).

> [!question]- CF1F8. Maximum (choked) mass flow rate $\dot{m}_{\max}$ through a sonic throat $A^*$ and the SI shortcut for air
> $$\dot{m}_{\max} = A^* P_0 \sqrt{\frac{k}{RT_0}} \left(\frac{2}{k+1}\right)^{(k+1)/[2(k-1)]}$$ For air in SI base units ($A^*$ in $\text{m}^2$, $P_0$ in Pa, $T_0$ in K): $\dot{m}_{\max} = 0.0404\, A^* P_0 / \sqrt{T_0}$ (kg/s).

> [!question]- CF1F9. Normal shock relations for downstream Mach number $\text{Ma}_2^2$, static pressure ratio $P_2/P_1$, and density ratio $\rho_2/\rho_1$
> $$\text{Ma}_2^2 = \frac{(k-1)\text{Ma}_1^2 + 2}{2k\,\text{Ma}_1^2 - (k-1)}, \qquad \frac{P_2}{P_1} = \frac{2k\,\text{Ma}_1^2 - (k-1)}{k+1}, \qquad \frac{\rho_2}{\rho_1} = \frac{(k+1)\text{Ma}_1^2}{2 + (k-1)\text{Ma}_1^2}$$

> [!question]- CF1F10. Oblique shock normal Mach components ($\text{Ma}_{1,n}$, $\text{Ma}_{2,n}$) and Mach angle $\mu$
> $$\text{Ma}_{1,n} = \text{Ma}_1 \sin\beta, \qquad \text{Ma}_{2,n} = \text{Ma}_2 \sin(\beta - \theta), \qquad \sin\mu = \frac{1}{\text{Ma}}$$ Use $\text{Ma}_{1,n}$ in the normal-shock equations. The Mach angle $\mu$ does not depend on $k$.

> [!question]- CF1F11. Rayleigh flow heat addition $q$, maximum heat before thermal choking $q_{\max}$, and stagnation temperature ratio $T_0/T_0^*$
> $$q = c_p(T_{02} - T_{01}), \qquad q_{\max} = c_p(T_0^* - T_{01}), \qquad \frac{T_0}{T_0^*} = \frac{(k+1)\text{Ma}^2\left[2 + (k-1)\text{Ma}^2\right]}{(1 + k\,\text{Ma}^2)^2}$$ Maximum static temperature occurs at $\text{Ma} = 1/\sqrt{k}$ ($0.845$ for air).

> [!question]- CF1F12. Steam nozzle exit velocity $V_2$ from enthalpy drop $\Delta h$ (kJ/kg), nozzle efficiency $\eta_N$, and velocity coefficient $C_v$
> $$V_2 = \sqrt{V_1^2 + 2000(h_1 - h_2)}, \qquad \eta_N = \frac{h_{01} - h_2}{h_{01} - h_{2s}} = \frac{V_2^2}{V_{2s}^2}, \qquad C_v = \frac{V_2}{V_{2s}} = \sqrt{\eta_N}$$ With $V_1 = 0$, $V_2 = 44.72\sqrt{\Delta h}$ m/s (or $91.51\sqrt{\Delta h}$ if $\Delta h$ is in kcal/kg).


## Problems with fresh numbers

### CF1P1

Air ($k = 1.4$, $c_p = 1.005$ kJ/(kg$\cdot$K), $R = 0.287$ kJ/(kg$\cdot$K)) flows steadily in a duct at static pressure 200 kPa, static temperature 270 K, and velocity 150 m/s.

> [!question]- Part 1. Find the stagnation temperature $T_0$ in K and isentropic stagnation pressure $P_0$ in kPa.
> **Hint**
>
> $T_0 = T + V^2/(2000 c_p)$ and $P_0 = P(T_0/T)^{k/(k-1)}$.
>
> **Work**
>
> $T_0 = 270 + \frac{ 150^2}{2000(1.005)} = 281.19\text{ K}$; $P_0 = 200\left(\frac{ 281.19 }{ 270 }\right)^{3.5} = 230.56\text{ kPa}$
>
> **Answer:** $T_0 = 281.19$ K; $P_0 = 230.56$ kPa

> [!question]- Part 2. Find the local speed of sound $c$ in m/s and the Mach number $\text{Ma}$.
> **Hint**
>
> $c = \sqrt{kRT}$ with $R = 287$ J/(kg$\cdot$K), and $\text{Ma} = V/c$.
>
> **Work**
>
> $c = \sqrt{1.4(287)(270)} = 329.37\text{ m/s}$; $\text{Ma} = \frac{ 150 }{ 329.37 } = 0.455$
>
> **Answer:** $c = 329.37$ m/s; $Ma = 0.4554$

### CF1P2

An aircraft flies at 1200 km/h through air at a static temperature of -20 $^\circ$C ($k = 1.4$, $R = 287$ J/(kg$\cdot$K)).

> [!question]- Part 1. Find the local speed of sound $c$ in m/s.
> **Hint**
>
> Convert temperature to kelvin ($T = T_C + 273.15$) before using $c = \sqrt{kRT}$.
>
> **Work**
>
> $T = -20 + 273.15 = 253.15\text{ K}$; $c = \sqrt{1.4(287)(253.15)} = 318.93\text{ m/s}$
>
> **Answer:** $c = 318.93$ m/s

> [!question]- Part 2. Find the flight Mach number $\text{Ma}$.
> **Hint**
>
> Convert km/h to m/s by dividing by 3.6, then compute $\text{Ma} = V/c$.
>
> **Work**
>
> $V = \frac{ 1200 }{3.6} = 333.33\text{ m/s}$; $\text{Ma} = \frac{ 333.33 }{ 318.93 } = 1.045$
>
> **Answer:** $Ma = 1.045$

### CF1P3

Air ($k = 1.4$, $R = 287$ J/(kg$\cdot$K)) flows through a nozzle. At a cross section, the static temperature is 460 K and the stagnation temperature is 600 K.

> [!question]- Part 1. Find the local Mach number $\text{Ma}$.
> **Hint**
>
> Solve $T_0/T = 1 + \frac{k-1}{2}\text{Ma}^2$ for $\text{Ma}$ with $(k-1)/2 = 0.2$.
>
> **Work**
>
> $\text{Ma} = \sqrt{5\left(\frac{ 600 }{ 460 } - 1\right)} = 1.234$
>
> **Answer:** $Ma = 1.234$

> [!question]- Part 2. Find the flow velocity $V$ in m/s.
> **Hint**
>
> Compute local speed of sound $c = \sqrt{kRT}$ using the static temperature $T$, then $V = \text{Ma}\cdot c$.
>
> **Work**
>
> $c = \sqrt{1.4(287)(460)} = 429.92\text{ m/s}$; $V = (1.234)(429.92) = 530.34\text{ m/s}$
>
> **Answer:** $V = 530.34$ m/s

### CF1P4

Air ($k = 1.4$, $R = 0.287$ kJ/(kg$\cdot$K)) from a large tank at $P_0 = 1175$ kPa and $T_0 = 360$ K discharges isentropically through a converging nozzle of exit area 20 $\text{cm}^2$ into a region at back pressure $P_b = 120$ kPa.

> [!question]- Part 1. Find the exit pressure $P_e$ in kPa and exit temperature $T_e$ in K.
> **Hint**
>
> Test choking: $P^* = 0.5283 P_0$. If $P_b < P^*$, the converging nozzle is choked so $P_e = P^*$ and $T_e = T^* = 0.8333 T_0$.
>
> **Work**
>
> $P^* = 0.5283(1175) = 620.73\text{ kPa} > 120\text{ kPa}$ (choked). $P_e = 620.73\text{ kPa}$, $T_e = \frac{2}{2.4}(360) = 300.00\text{ K}$
>
> **Answer:** $P_e = 620.73$ kPa; $T_e = 300.00$ K

> [!question]- Part 2. Find the exit velocity $V_e$ in m/s and mass flow rate $\dot{m}$ in kg/s.
> **Hint**
>
> At the choked exit, $V_e = c^* = \sqrt{kRT_e}$, $\rho_e = P_e/(RT_e)$, and $\dot{m} = \rho_e A_e V_e$.
>
> **Work**
>
> $V_e = \sqrt{1.4(287)(300.00)} = 347.19\text{ m/s}$; $\rho_e = \frac{ 620.73 }{0.287(300.00)} = 7.209\text{ kg/m}^3$; $\dot{m} = (7.209)(20 \times 10^{-4})(347.19) = 5.006\text{ kg/s}$
>
> **Answer:** $V_e = 347.19$ m/s; $\dot{m} = 5.006$ kg/s

### CF1P5

Air ($k = 1.4$, $R = 0.287$ kJ/(kg$\cdot$K)) enters a converging-diverging nozzle from a reservoir at $P_0 = 1200$ kPa and $T_0 = 675$ K with negligible velocity. The flow is 1D isentropic with a sonic throat of area $A_t = 26$ $\text{cm}^2$ and a design exit Mach number of $\text{Ma}_e = 2.0$.

> [!question]- Part 1. Find the exit temperature $T_e$ in K and exit pressure $P_e$ in kPa.
> **Hint**
>
> $T_e = T_0/(1 + 0.2\text{Ma}_e^2)$ and $P_e = P_0/(1 + 0.2\text{Ma}_e^2)^{3.5}$.
>
> **Work**
>
> $1 + 0.2(2.0)^2 = 1.8000$; $T_e = \frac{ 675 }{ 1.8000 } = 375.00\text{ K}$; $P_e = \frac{ 1200 }{(1.8000)^{3.5} } = 153.37\text{ kPa}$
>
> **Answer:** $T_e = 375.00$ K; $P_e = 153.37$ kPa

> [!question]- Part 2. Find the exit area $A_e$ in $\text{cm}^2$ and exit velocity $V_e$ in m/s.
> **Hint**
>
> Compute $A_e/A^* = \frac{1}{\text{Ma}_e}\left[\frac{2}{2.4}(1+0.2\text{Ma}_e^2)\right]^3$ and $V_e = \text{Ma}_e\sqrt{kRT_e}$.
>
> **Work**
>
> $A_e/A^* = 1.6875$, so $A_e = (1.6875)(26) = 43.88\text{ cm}^2$; $V_e = (2.0)\sqrt{1.4(287)(375.00)} = 776.34\text{ m/s}$
>
> **Answer:** $A_e = 43.88$ cm^2; $V_e = 776.34$ m/s

> [!question]- Part 3. Find the mass flow rate $\dot{m}$ in kg/s.
> **Hint**
>
> Use sonic throat properties: $\dot{m} = \rho^* A_t c^*$ (or $0.0404 A_t P_0 / \sqrt{T_0}$ in SI base units).
>
> **Work**
>
> $P^* = 633.94\text{ kPa}$, $T^* = 562.50\text{ K}$, $\rho^* = 3.927\text{ kg/m}^3$, $c^* = 475.41\text{ m/s}$; $\dot{m} = (3.927)(26 \times 10^{-4})(475.41) = 4.854\text{ kg/s}$
>
> **Answer:** $\dot{m} = 4.854$ kg/s

### CF1P6

Air ($k = 1.4$, $c_p = 1.005$ kJ/(kg$\cdot$K), $R = 0.287$ kJ/(kg$\cdot$K)) at $\text{Ma}_1 = 2.4$, static pressure $P_1 = 170$ kPa, and static temperature $T_1 = 435$ K passes through a normal shock wave.

> [!question]- Part 1. Find the downstream Mach number $\text{Ma}_2$.
> **Hint**
>
> $\text{Ma}_2 = \sqrt{\frac{0.4\text{Ma}_1^2 + 2}{2.8\text{Ma}_1^2 - 0.4}}$.
>
> **Work**
>
> $\text{Ma}_2 = \sqrt{\frac{0.4(2.4)^2 + 2}{2.8(2.4)^2 - 0.4}} = 0.5231$
>
> **Answer:** $Ma_2 = 0.5231$

> [!question]- Part 2. Find the downstream static pressure $P_2$ in kPa and static temperature $T_2$ in K.
> **Hint**
>
> $P_2/P_1 = (2.8\text{Ma}_1^2 - 0.4)/2.4$ and $T_2/T_1 = (2 + 0.4\text{Ma}_1^2)/(2 + 0.4\text{Ma}_2^2)$.
>
> **Work**
>
> $P_2/P_1 = 6.5533 \Rightarrow P_2 = 1,114.07\text{ kPa}$; $T_2/T_1 = 2.0403 \Rightarrow T_2 = 887.54\text{ K}$
>
> **Answer:** $P_2 = 1,114.07$ kPa; $T_2 = 887.54$ K

> [!question]- Part 3. Find the entropy rise across the shock, $s_2 - s_1$, in kJ/(kg$\cdot$K).
> **Hint**
>
> $s_2 - s_1 = c_p\ln(T_2/T_1) - R\ln(P_2/P_1)$.
>
> **Work**
>
> $s_2 - s_1 = 1.005\ln(2.0403) - 0.287\ln(6.5533) = 0.1771\text{ kJ/(kg}\cdot\text{K)}$
>
> **Answer:** $\Delta s = 0.1771$ kJ/(kg·K)

### CF1P7

Air ($k = 1.4$, $c_p = 1.005$ kJ/(kg$\cdot$K)) enters a constant-area frictionless combustor (Rayleigh flow) at $\text{Ma}_1 = 0.20$ and static temperature $T_1 = 380$ K.

> [!question]- Part 1. Find the inlet stagnation temperature $T_{01}$ in K and the critical (choking) stagnation temperature $T_0^*$ in K.
> **Hint**
>
> $T_{01} = T_1(1 + 0.2\text{Ma}_1^2)$ and $\frac{T_{01}}{T_0^*} = \frac{(k+1)\text{Ma}_1^2[2+(k-1)\text{Ma}_1^2]}{(1+k\text{Ma}_1^2)^2}$.
>
> **Work**
>
> $T_{01} = 380[1 + 0.2(0.20)^2] = 383.04\text{ K}$; $T_{01}/T_0^* = 0.1736$, so $T_0^* = 2,207.0\text{ K}$
>
> **Answer:** $T_{01} = 383.04$ K; $T_0^* = 2,207.0$ K

> [!question]- Part 2. Find the maximum heat addition $q_{\max}$ in kJ/kg before thermal choking occurs.
> **Hint**
>
> $q_{\max} = c_p(T_0^* - T_{01})$.
>
> **Work**
>
> $q_{\max} = 1.005(2,207.0 - 383.04) = 1,833.1\text{ kJ/kg}$
>
> **Answer:** $q_{\max} = 1,833.1$ kJ/kg

### CF1P8

Superheated steam enters a nozzle at $P_1 = 3000$ kPa with negligible inlet velocity and expands with an isentropic enthalpy drop of $\Delta h_s = 280$ kJ/kg. The nozzle efficiency is 91%.

> [!question]- Part 1. Find the critical throat pressure $P^*$ in kPa (using the superheated steam ratio $0.546$).
> **Hint**
>
> For superheated steam, $P^* = 0.546 P_1$.
>
> **Work**
>
> $P^* = 0.546(3000) = 1,638.0\text{ kPa}$
>
> **Answer:** $P^* = 1,638.0$ kPa

> [!question]- Part 2. Find the ideal (isentropic) exit velocity $V_{2s}$ in m/s.
> **Hint**
>
> $V_{2s} = \sqrt{2000 \Delta h_s}$ with $\Delta h_s$ in kJ/kg.
>
> **Work**
>
> $V_{2s} = \sqrt{2000(280)} = 748.3\text{ m/s}$
>
> **Answer:** $V_{2s} = 748.3$ m/s

> [!question]- Part 3. Find the velocity coefficient $C_v$ and the actual exit velocity $V_2$ in m/s.
> **Hint**
>
> $C_v = \sqrt{\eta_N}$ and $V_2 = C_v V_{2s}$ (never $\eta_N V_{2s}$).
>
> **Work**
>
> $C_v = \sqrt{ 0.91 } = 0.9539$; $V_2 = (0.9539)(748.3) = 713.9\text{ m/s}$
>
> **Answer:** $C_v = 0.9539$; $V_2 = 713.9$ m/s


## Terms

> [!question]- CF1T1. Stagnation (total) enthalpy $h_0$ and stagnation state
> The enthalpy and thermodynamic state a moving fluid would reach if brought to rest adiabatically ($h_0 = h + V^2/2$). If the stopping process is also reversible, it is the isentropic stagnation state.

> [!question]- CF1T2. Dynamic temperature
> The temperature rise $V^2/(2c_p)$ that occurs when a moving ideal gas is brought to rest adiabatically. A stationary temperature probe in a fast stream reads $T_0 = T + V^2/(2c_p)$.

> [!question]- CF1T3. Speed of sound $c$ and Mach number $\text{Ma}$
> The speed of sound $c = \sqrt{(\partial P/\partial \rho)_s}$ is the speed at which an infinitesimal pressure disturbance travels through a fluid; for an ideal gas $c = \sqrt{kRT}$ depends only on temperature and gas identity. The Mach number $\text{Ma} = V/c$ classifies flow as subsonic ($<1$), sonic ($=1$), transonic ($\approx 1$), supersonic ($>1$), or hypersonic ($\gg 1$).

> [!question]- CF1T4. Critical properties ($P^*$, $T^*$, $\rho^*$, $A^*$) in compressible flow
> The local fluid properties and flow area at the section where the flow reaches sonic speed ($\text{Ma} = 1$). They are sonic-state properties, not the thermodynamic critical-point properties of the substance.

> [!question]- CF1T5. Choked flow
> Flow through a nozzle or duct where the throat reaches $\text{Ma} = 1$ and the mass flow rate hits its maximum $\dot{m}_{\max}$. Further lowering of back pressure cannot send pressure waves upstream past the sonic throat, so mass flow stays constant.

> [!question]- CF1T6. Normal shock wave
> An extremely thin, adiabatic, and strongly irreversible compression discontinuity perpendicular to a supersonic flow. Across it, flow drops abruptly from supersonic ($\text{Ma}_1 > 1$) to subsonic ($\text{Ma}_2 < 1$) while static pressure, temperature, density, and entropy jump up.

> [!question]- CF1T7. Fanno line vs. Rayleigh line
> The Fanno line is the locus of states with constant stagnation enthalpy $h_0$ and constant mass flux $\rho V$ (adiabatic constant-area flow with friction). The Rayleigh line is the locus with constant mass flux $\rho V$ and constant impulse function $P + \rho V^2$ (frictionless constant-area flow with heat transfer). Both peak in entropy at $\text{Ma} = 1$, and a normal shock jumps between their two intersections.

> [!question]- CF1T8. Oblique shock, Mach wave, and Prandtl-Meyer expansion fan
> An oblique shock is an inclined compression shock formed when supersonic flow turns into itself (as on a wedge). A Mach wave is the vanishingly weak isentropic limit at angle $\mu = \sin^{-1}(1/\text{Ma})$. A Prandtl-Meyer expansion fan is a continuous fan of Mach waves that turns supersonic flow away from itself nearly isentropically, raising $\text{Ma}$ and lowering $P$.

> [!question]- CF1T9. Thermal choking (Rayleigh flow)
> The condition in frictionless constant-area duct heating where heat addition reaches $q_{\max} = c_p(T_0^* - T_{01})$ and drives the exit flow to $\text{Ma} = 1$. Adding more heat cannot accelerate the flow past $\text{Ma} = 1$ and instead alters the inlet state and lowers mass flow.

> [!question]- CF1T10. Supersaturated steam and the Wilson line
> Supersaturated steam is metastable steam that expands rapidly past the saturation line into the wet region without yet forming droplets. The Wilson line (about 4% moisture, $x \approx 0.96$) is the locus on the $h$-$s$ diagram where condensation begins regardless of nozzle inlet conditions.


## Theory check

> [!question]- CF1C1. In steady adiabatic no-work duct flow with friction, what happens to stagnation temperature $T_0$ and stagnation pressure $P_0$ of an ideal gas?
> Stagnation enthalpy $h_0$ and stagnation temperature $T_0$ stay constant (since $q = 0$ and $w = 0$), while stagnation pressure $P_0$ decreases because irreversibility raises entropy.

> [!question]- CF1C2. Why can a converging nozzle never produce supersonic flow, and what happens inside it if back pressure $P_b$ drops below $P^*$?
> From $dA/A = -(dV/V)(1-\text{Ma}^2)$, accelerating past $\text{Ma} = 1$ requires $dA > 0$ (a diverging section). Once $P_b < P^*$, nothing changes inside the converging nozzle: exit pressure stays at $P^*$, exit Mach stays at 1, mass flow stays at $\dot{m}_{\max}$, and expansion to $P_b$ occurs outside.

> [!question]- CF1C3. In the diverging section of a supersonic converging-diverging nozzle, why does velocity keep increasing even though the flow area is expanding?
> Because density drops faster than the cross-sectional area increases in supersonic flow, so continuity ($\dot{m} = \rho A V = \text{constant}$) requires velocity $V$ to rise.

> [!question]- CF1C4. In a converging-diverging nozzle with a normal shock standing in the diverging section ($P_E < P_b < P_C$), does lowering $P_b$ to move the shock downstream change the mass flow rate?
> No. The throat is sonic for every $P_b \le P_C$, so mass flow is locked at $\dot{m}_{\max}$. Moving the shock downstream puts it at a higher upstream Mach number, which increases the stagnation-pressure loss and lowers the exit pressure.

> [!question]- CF1C5. Which properties increase, decrease, or stay constant across a normal shock, and why can a normal shock not occur in subsonic flow?
> Constant: $\rho V$, $P + \rho V^2$, $h_0$, and (for an ideal gas) $T_0$. Increase: $P$, $T$, $\rho$, and $s$. Decrease: $\text{Ma}$ (to $<1$), $V$, and $P_0$. A shock in subsonic flow would require $s_2 < s_1$, which violates the second law.

> [!question]- CF1C6. For a given supersonic $\text{Ma}_1$ and wedge half-angle $\theta < \theta_{\max}$, how do the weak and strong oblique shock solutions differ, and what happens if $\theta > \theta_{\max}$?
> The weak shock (smaller wave angle $\beta$) is the usual physical solution and usually leaves $\text{Ma}_2$ supersonic; the strong shock (larger $\beta$) drops $\text{Ma}_2$ to subsonic with a much larger pressure jump. If $\theta > \theta_{\max}$, the shock detaches and forms a curved bow wave.

> [!question]- CF1C7. How does heating in Rayleigh flow affect Mach number, stagnation pressure $P_0$, and static temperature $T$ in subsonic flow between $\text{Ma} = 1/\sqrt{k}$ and $\text{Ma} = 1$?
> Heating drives $\text{Ma}$ toward 1 from either side (raising subsonic $\text{Ma}$, lowering supersonic $\text{Ma}$) and always lowers stagnation pressure $P_0$. Between $\text{Ma} = 1/\sqrt{k}$ ($0.845$ for air) and $\text{Ma} = 1$, heating actually lowers static temperature $T$ as kinetic energy rises faster than $h_0$.

> [!question]- CF1C8. What are the board critical pressure ratios for superheated and dry saturated steam, and how does nozzle friction affect exit steam quality?
> Superheated steam uses $P^*/P_1 = 0.546$ ($k = 1.3$); dry saturated steam uses $0.577$ ($n = 1.135$, board convention; Cengel prints $0.576$ for $k = 1.14$). Friction reheats the steam so $h_2 > h_{2s}$, making the actual exit steam drier (higher quality $x_2$) than the isentropic exit state.
