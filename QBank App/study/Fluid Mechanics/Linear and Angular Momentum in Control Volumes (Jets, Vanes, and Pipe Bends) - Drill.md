---
type: drill-set
generated: drill_to_md
drill: fmech-linear-and-angular-momentum-in
area: Power and Industrial Plant Engineering (PIPE)
subject: Fluid Mechanics
semester: 3rd Year - 1st Semester
topic: "Linear and Angular Momentum in Control Volumes (Jets, Vanes, and Pipe Bends)"
companion: "[[Linear and Angular Momentum in Control Volumes (Jets, Vanes, and Pipe Bends) - Reviewer]]"
tags:
  - drill
---
# Linear and Angular Momentum in Control Volumes (Jets, Vanes, and Pipe Bends) - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Linear and Angular Momentum in Control Volumes (Jets, Vanes, and Pipe Bends) - Reviewer]].

## Formulas from memory

> [!question]- MOMF1. Steady 1D control-volume linear momentum equation with correction factor $\beta$, and the sign relation for force on the structure
> $$\sum \mathbf{F} = \sum_{\text{out}} \beta \dot{m}\mathbf{V} - \sum_{\text{in}} \beta \dot{m}\mathbf{V}, \qquad \mathbf{F}_{\text{on structure}} = -\mathbf{R}$$ where $\sum \mathbf{F}$ includes inward gauge pressure forces $pA$, enclosed fluid weight $\mathbf{W}$, and wall-on-fluid reaction $\mathbf{R}$.

> [!question]- MOMF2. Definition of momentum-flux correction factor $\beta$ and standard values for uniform, turbulent, and laminar pipe flow
> $$\beta = \frac{1}{A}\int_A \left(\frac{v}{V}\right)^2 dA \ge 1$$ Standard circular pipe values: $\beta = 1.00$ (uniform), $\beta = 1.02$ (fully developed turbulent), and $\beta = 4/3 \approx 1.333$ (fully developed laminar Poiseuille).

> [!question]- MOMF3. Borda-Carnot sudden pipe expansion pressure rise $p_2 - p_1$ and head loss $h_L$
> $$p_2 - p_1 = \rho V_2(V_1 - V_2), \qquad h_L = \frac{(V_1 - V_2)^2}{2g}$$ with $p$ in Pa, $\rho$ in $\text{kg/m}^3$, $V$ in m/s, and $h_L$ in m.

> [!question]- MOMF4. Component momentum equations ($x$ and $y$) for a vertical reducing pipe bend turning flow through angle $\theta$ with enclosed fluid weight $W$
> $$p_1 A_1 - p_2 A_2\cos\theta + R_x = \dot{m}(V_2\cos\theta - V_1)$$ $$-p_2 A_2\sin\theta - W + R_y = \dot{m}V_2\sin\theta$$ Then flip signs for fluid force on the bend: $F_x = -R_x$ and $F_y = -R_y$.

> [!question]- MOMF5. Axial tension force on the flange bolts of a frictionless horizontal converging nozzle discharging to atmosphere ($p_2 = 0$ gauge)
> $$F_{\text{bolt}} = p_1 A_1 - \dot{m}(V_2 - V_1) = \frac{1}{2}\rho A_1(V_2 - V_1)^2$$ Always positive (downstream), placing the flange bolts in tension.

> [!question]- MOMF6. Normal force $F_n$, force components $F_x, F_y$, and flow split $Q_2, Q_3$ for a horizontal free jet striking a smooth flat plate inclined at angle $\phi$
> $$F_n = \rho Q V\sin\phi, \qquad F_x = \rho Q V\sin^2\phi, \qquad F_y = -\rho Q V\sin\phi\cos\phi$$ $$Q_2 = \frac{Q}{2}(1 + \cos\phi), \qquad Q_3 = \frac{Q}{2}(1 - \cos\phi)$$

> [!question]- MOMF7. Horizontal and vertical forces exerted by a free jet on a stationary curved vane with deflection angle $\theta$ and friction coefficient $k = V_2/V_1$
> $$F_x = \rho Q V_1(1 - k\cos\theta), \qquad F_y = -\rho Q V_1 k\sin\theta$$ where $\theta$ is the total deflection angle measured from the incoming $+x$ jet direction.

> [!question]- MOMF8. Single receding moving vane: horizontal force $F_x$, extracted power $P$, optimum speed ratio $u/V$, and maximum hydraulic efficiency $\eta_{\max}$
> $$F_x = \rho A(V - u)^2(1 - k\cos\theta), \qquad P = \rho A u(V - u)^2(1 - k\cos\theta)$$ Optimum at $u/V = 1/3$, giving $\eta_{\max} = \frac{8}{27}(1 - k\cos\theta)$ (ideal $16/27 \approx 59.3\%$ at $\theta = 180^\circ, k = 1$).

> [!question]- MOMF9. Series of moving vanes (Pelton wheel): horizontal force $F_x$, developed power $P$, optimum speed ratio $u/V$, and maximum hydraulic efficiency $\eta_{\max}$
> $$F_x = \rho A V(V - u)(1 - k\cos\theta), \qquad P = \rho A V u(V - u)(1 - k\cos\theta)$$ Optimum at $u/V = 1/2$, giving $\eta_{\max} = \frac{1 - k\cos\theta}{2}$ (ideal $100\%$ at $\theta = 180^\circ, k = 1$).

> [!question]- MOMF10. Rectangular open-channel sluice gate hydrodynamic force $F_g$ and frictionless vena contracta velocity $V_2$
> $$F_g = \frac{1}{2}\gamma b(y_1^2 - y_2^2) - \rho Q(V_2 - V_1), \qquad V_2 = \sqrt{\frac{2g(y_1 - y_2)}{1 - (y_2/y_1)^2}}$$ with $b$ channel width and $y_1, y_2$ upstream and downstream depths.

> [!question]- MOMF11. Moment-of-momentum equation and rotating lawn sprinkler driving torque $T_{\text{drive}}$, free-running speed $\omega_{\text{free}}$, and maximum power $P_{\max}$
> $$\sum T_z = \sum_{\text{out}} \dot{m} r V_t - \sum_{\text{in}} \dot{m} r V_t$$ $$T_{\text{drive}} = \dot{m} r(V_r\cos\alpha - \omega r), \qquad \omega_{\text{free}} = \frac{V_r\cos\alpha}{r}, \qquad P_{\max} = \frac{1}{4} T_{\text{stall}}\omega_{\text{free}}$$

> [!question]- MOMF12. Euler turbomachine equations for pump shaft torque $T_{\text{shaft}}$, ideal power $P_{\text{shaft}}$, Euler head $h_E$, and outlet whirl velocity $V_{t2}$ (backward-curved blades)
> $$T_{\text{shaft}} = \dot{m}(r_2 V_{t2} - r_1 V_{t1}), \qquad P_{\text{shaft}} = \dot{m}(U_2 V_{t2} - U_1 V_{t1}), \qquad h_E = \frac{U_2 V_{t2} - U_1 V_{t1}}{g}$$ $$U_2 = \omega r_2, \qquad V_{r2} = \frac{Q}{2\pi r_2 b_2}, \qquad V_{t2} = U_2 - V_{r2}\cot\beta_2$$


## Problems with fresh numbers

### MOMP1

Water ($\rho = 1000\text{ kg/m}^3$, $g = 9.81\text{ m/s}^2$) flows at $Q = 0.090\text{ m}^3/\text{s}$ through a horizontal sudden pipe expansion from $D_1 = 125\text{ mm}$ to $D_2 = 250\text{ mm}$. The upstream pressure is $p_1 = 160\text{ kPa}$ gauge. Assume $\beta \approx 1$.

> [!question]- Part 1. Find the downstream gauge pressure $p_2$ in kPa.
> **Hint**
>
> Find $V_1 = Q/A_1$ and $V_2 = Q/A_2$, then apply $p_2 - p_1 = \rho V_2(V_1 - V_2)$.
>
> **Work**
>
> $V_1 = 7.3339\text{ m/s}$, $V_2 = 1.8335\text{ m/s}$. $\Delta p = (1000)(1.8335)(7.3339 - 1.8335)/1000 = 10.085\text{ kPa}$, so $p_2 = 160 + 10.085 = 170.08\text{ kPa}$.
>
> **Answer:** $p2 = 170.08$ kPa

> [!question]- Part 2. Find the Borda-Carnot head loss $h_L$ across the expansion in m.
> **Hint**
>
> $h_L = (V_1 - V_2)^2 / (2g)$
>
> **Work**
>
> $h_L = (7.3339 - 1.8335)^2 / (2 \times 9.81) = 1.5420\text{ m}$.
>
> **Answer:** $hL = 1.5420$ m

### MOMP2

Water ($\rho = 1000\text{ kg/m}^3$, $\gamma = 9.81\text{ kN/m}^3$) enters a vertical reducing bend along $+x$ at $Q = 0.175\text{ m}^3/\text{s}$, $D_1 = 300\text{ mm}$, and $p_1 = 220\text{ kPa}$ gauge. It turns upward and back through $\theta = 120^\circ$ to an outlet of $D_2 = 225\text{ mm}$ at elevation $\Delta z = 1.40\text{ m}$ above the inlet. Bend head loss is $h_L = 0.45\text{ m}$ and enclosed water volume is $\mathcal{V} = 0.20\text{ m}^3$.

> [!question]- Part 1. Find the outlet gauge pressure $p_2$ in kPa.
> **Hint**
>
> Use energy: $p_2 = p_1 + \frac{1}{2}\rho(V_1^2 - V_2^2) - \gamma(\Delta z + h_L)$ (in consistent units).
>
> **Work**
>
> $V_1 = 2.4757\text{ m/s}$, $V_2 = 4.4013\text{ m/s}$. $p_2 = 220 + 0.5(2.4757^2 - 4.4013^2) - 9.81(1.40 + 0.45) = 195.23\text{ kPa}$.
>
> **Answer:** $p2 = 195.23$ kPa

> [!question]- Part 2. Find the force components $F_x$ and $F_y$ (in kN) exerted by the water on the bend.
> **Hint**
>
> Solve $p_1 A_1 - p_2 A_2\cos\theta + R_x = \dot{m}(V_{2x} - V_1)$ and $-p_2 A_2\sin\theta - W + R_y = \dot{m}V_{2y}$, then flip signs ($F_x = -R_x, F_y = -R_y$).
>
> **Work**
>
> $p_1 A_1 = 15.551\text{ kN}$, $p_2 A_2 = 7.763\text{ kN}$, $W = 1.962\text{ kN}$. Solving gives $R_x = -20.25\text{ kN}$, $R_y = 9.35\text{ kN}$, so $F_x = 20.25\text{ kN}$ and $F_y = -9.35\text{ kN}$.
>
> **Answer:** $Fx = 20.25$ kN; $Fy = -9.352$ kN

> [!question]- Part 3. Find the magnitude of the resultant force $F$ exerted by the water on the bend in kN.
> **Hint**
>
> $F = \sqrt{F_x^2 + F_y^2}$
>
> **Work**
>
> $F = \sqrt{(20.25)^2 + (-9.35)^2} = 22.31\text{ kN}$.
>
> **Answer:** $F = 22.31$ kN

### MOMP3

A horizontal fire hose of diameter $D_1 = 75\text{ mm}$ tapers smoothly to a nozzle of exit diameter $D_2 = 30\text{ mm}$ discharging water ($\rho = 1000\text{ kg/m}^3$) to the atmosphere. The hose velocity is $V_1 = 3.8\text{ m/s}$. Neglect friction inside the nozzle.

> [!question]- Part 1. Find the inlet gauge pressure $p_1$ in kPa.
> **Hint**
>
> Find $V_2 = V_1(D_1/D_2)^2$, then apply Bernoulli with $p_2 = 0$: $p_1 = \frac{1}{2}\rho(V_2^2 - V_1^2)$.
>
> **Work**
>
> $V_2 = 3.8(75/30)^2 = 23.75\text{ m/s}$. $p_1 = 0.5(23.75^2 - 3.8^2) = 274.81\text{ kPa}$ gauge.
>
> **Answer:** $p1 = 274.81$ kPa

> [!question]- Part 2. Find the axial tension force $F_{\text{bolt}}$ carried by the nozzle flange bolts in N.
> **Hint**
>
> $F_{\text{bolt}} = p_1 A_1 - \dot{m}(V_2 - V_1) = \frac{1}{2}\rho A_1(V_2 - V_1)^2$
>
> **Work**
>
> $A_1 = 0.004418\text{ m}^2$. $F_{\text{bolt}} = 0.5(1000)(0.004418)(23.75 - 3.8)^2 = 879.2\text{ N}$.
>
> **Answer:** $Fbolt = 879.2$ N

> [!question]- Part 3. Find the kinetic power $P_{\text{jet}}$ of the exiting water jet in kW.
> **Hint**
>
> $P_{\text{jet}} = \frac{1}{2}\dot{m}V_2^2$
>
> **Work**
>
> $\dot{m} = 16.788\text{ kg/s}$. $P_{\text{jet}} = 0.5(16.788)(23.75)^2 / 1000 = 4.73\text{ kW}$.
>
> **Answer:** $Pjet = 4.735$ kW

### MOMP4

A horizontal water jet ($\rho = 1000\text{ kg/m}^3$) of diameter $d = 45\text{ mm}$ and speed $V = 22\text{ m/s}$ strikes a smooth stationary flat plate inclined at $\phi = 50^\circ$ to the horizontal.

> [!question]- Part 1. Find the normal force $F_n$ exerted by the jet on the plate in N.
> **Hint**
>
> $F_n = \rho Q V\sin\phi$
>
> **Work**
>
> $A = 0.001590\text{ m}^2$, $Q = 0.03499\text{ m}^3/\text{s}$. $F_n = (1000)(0.03499)(22)\sin(50^\circ) = 589.7\text{ N}$.
>
> **Answer:** $Fn = 589.7$ N

> [!question]- Part 2. Find the horizontal force $F_x$ and vertical force $F_y$ (signed, upward positive) exerted on the plate in N.
> **Hint**
>
> $F_x = F_n\sin\phi$ and $F_y = -F_n\cos\phi$.
>
> **Work**
>
> $F_x = 589.7\sin(50^\circ) = 451.7\text{ N}$, $F_y = -589.7\cos(50^\circ) = -379.0\text{ N}$.
>
> **Answer:** $Fx = 451.7$ N; $Fy = -379.0$ N

> [!question]- Part 3. Find the volume flow rate $Q_2$ flowing up the plate in $\text{m}^3/\text{s}$.
> **Hint**
>
> $Q_2 = \frac{Q}{2}(1 + \cos\phi)$
>
> **Work**
>
> $Q_2 = 0.5(0.03499)(1 + \cos(50^\circ)) = 0.0287\text{ m}^3/\text{s}$.
>
> **Answer:** $Q2 = 0.02874$ m^3/s

### MOMP5

A Pelton wheel operates under a net head of $H = 100\text{ m}$ with nozzle velocity coefficient $C_v = 0.96$ and jet diameter $d = 50\text{ mm}$ ($\rho = 1000\text{ kg/m}^3$, $g = 9.81\text{ m/s}^2$). The buckets move at $u = 22\text{ m/s}$, deflect the jet through $\theta = 160^\circ$, and have friction factor $k = 0.88$.

> [!question]- Part 1. Find the tangential force $F_x$ on the runner (in N) and the developed shaft power $P$ (in kW).
> **Hint**
>
> Use full nozzle mass flow $\dot{m} = \rho A V$ with $V = C_v\sqrt{2gH}$: $F_x = \dot{m}(V - u)(1 - k\cos\theta)$ and $P = F_x u$.
>
> **Work**
>
> $V = 42.523\text{ m/s}$, $\dot{m} = 83.493\text{ kg/s}$, $1 - k\cos\theta = 1.8269$. $F_x = (83.493)(42.523 - 22)(1.8269) = 3,130.4\text{ N}$ and $P = 3,130.4(22)/1000 = 68.87\text{ kW}$.
>
> **Answer:** $Fx = 3,130.4$ N; $P = 68.87$ kW

> [!question]- Part 2. Find the operating hydraulic efficiency $\eta$ and the maximum possible hydraulic efficiency $\eta_{\max}$ (both in %).
> **Hint**
>
> $\eta = P / P_{\text{jet}}$ where $P_{\text{jet}} = \frac{1}{2}\dot{m}V^2$, and $\eta_{\max} = (1 - k\cos\theta)/2$.
>
> **Work**
>
> $P_{\text{jet}} = 75.49\text{ kW}$, so $\eta = 100(68.87/75.49) = 91.24\%$. At $u/V = 1/2$, $\eta_{\max} = 100(1.8269/2) = 91.35\%$.
>
> **Answer:** $eta = 91.24$ %; $etamax = 91.35$ %

### MOMP6

A horizontal water jet ($\rho = 1000\text{ kg/m}^3$) of diameter $d = 45\text{ mm}$ and velocity $V = 22\text{ m/s}$ strikes a single curved vane ($\theta = 135^\circ$, friction factor $k = 0.90$) receding from the nozzle at $u = 12\text{ m/s}$.

> [!question]- Part 1. Find the effective mass flow rate $\dot{m}_{\text{rel}}$ striking the single vane in kg/s.
> **Hint**
>
> For a single receding vane, $\dot{m}_{\text{rel}} = \rho A(V - u)$.
>
> **Work**
>
> $A = 0.001590\text{ m}^2$, $V_{\text{rel}} = 22 - 12 = 10\text{ m/s}$, so $\dot{m}_{\text{rel}} = (1000)(0.001590)(10) = 15.90\text{ kg/s}$.
>
> **Answer:** $mrel = 15.90$ kg/s

> [!question]- Part 2. Find the horizontal force $F_x$ on the vane (in N) and the extracted power $P_{\text{out}}$ (in kW).
> **Hint**
>
> $F_x = \dot{m}_{\text{rel}}(V - u)(1 - k\cos\theta)$ and $P_{\text{out}} = F_x u$.
>
> **Work**
>
> $F_x = (15.90)(10)(1.6364) = 260.3\text{ N}$, and $P_{\text{out}} = 260.3(12)/1000 = 3.12\text{ kW}$.
>
> **Answer:** $Fx = 260.3$ N; $Pout = 3.123$ kW

### MOMP7

Water ($\rho = 1000\text{ kg/m}^3$, $\gamma = 9.81\text{ kN/m}^3$, $g = 9.81\text{ m/s}^2$) flows beneath a vertical sluice gate in a horizontal rectangular channel of width $b = 3.0\text{ m}$. Upstream depth is $y_1 = 2.40\text{ m}$ and vena contracta depth is $y_2 = 0.70\text{ m}$. Neglect bed friction.

> [!question]- Part 1. Find the discharge $Q$ beneath the gate in $\text{m}^3/\text{s}$.
> **Hint**
>
> Use $V_2 = \sqrt{\frac{2g(y_1 - y_2)}{1 - (y_2/y_1)^2}}$ and $Q = b y_2 V_2$.
>
> **Work**
>
> $y_2/y_1 = 0.2917$, $V_2 = 6.0378\text{ m/s}$, $V_1 = 1.7610\text{ m/s}$, so $Q = (3.0)(0.70)(6.0378) = 12.68\text{ m}^3/\text{s}$.
>
> **Answer:** $Q = 12.68$ m^3/s

> [!question]- Part 2. Find the horizontal hydrodynamic force $F_g$ exerted by the water on the gate in kN.
> **Hint**
>
> $F_g = \frac{1}{2}\gamma b(y_1^2 - y_2^2) - \rho Q(V_2 - V_1)$.
>
> **Work**
>
> $F_1 = 84.758\text{ kN}$, $F_2 = 7.210\text{ kN}$, $\dot{m}(V_2 - V_1) = 54.227\text{ kN}$. Thus $F_g = 84.758 - 7.210 - 54.227 = 23.32\text{ kN}$.
>
> **Answer:** $Fg = 23.32$ kN

### MOMP8

A centrifugal water pump ($\rho = 1000\text{ kg/m}^3$, $g = 9.81\text{ m/s}^2$) delivers $Q = 0.045\text{ m}^3/\text{s}$ at $N = 1750\text{ rpm}$ with radial inlet flow ($V_{t1} = 0$). The impeller outlet has radius $r_2 = 0.130\text{ m}$, width $b_2 = 14\text{ mm}$, and backward-curved blade angle $\beta_2 = 20^\circ$. Neglect blade thickness and slip.

> [!question]- Part 1. Find the outlet whirl velocity $V_{t2}$ (in m/s) and the shaft torque $T$ (in $\text{N}\cdot\text{m}$).
> **Hint**
>
> Compute $U_2 = \omega r_2$, $V_{r2} = Q/(2\pi r_2 b_2)$, $V_{t2} = U_2 - V_{r2}\cot\beta_2$, and $T = \dot{m} r_2 V_{t2}$.
>
> **Work**
>
> $\omega = 183.26\text{ rad/s}$, $U_2 = 23.824\text{ m/s}$, $V_{r2} = 3.9351\text{ m/s}$. $V_{t2} = 23.824 - 3.9351/\tan(20^\circ) = 13.01\text{ m/s}$ and $T = (45.00)(0.130)(13.01) = 76.12\text{ N}\cdot\text{m}$.
>
> **Answer:** $Vt2 = 13.01$ m/s; $T = 76.12$ N*m

> [!question]- Part 2. Find the ideal shaft power $P$ (in kW) and the theoretical Euler head $h_E$ (in m).
> **Hint**
>
> $P = T\omega$ and $h_E = U_2 V_{t2}/g$.
>
> **Work**
>
> $P = (76.12)(183.26)/1000 = 13.95\text{ kW}$, and $h_E = (23.824)(13.01)/9.81 = 31.60\text{ m}$.
>
> **Answer:** $P = 13.95$ kW; $hE = 31.60$ m


## Terms

> [!question]- MOMT1. Control volume (CV) and control surface (CS)
> A fixed or moving region in space drawn around the fluid of interest (CV), bounded by a closed imaginary boundary (CS) across which mass and momentum fluxes are evaluated.

> [!question]- MOMT2. Gauge pressure invariance
> Because a uniform atmospheric pressure $p_{\text{atm}}$ integrates to zero over any closed control surface, gauge pressure can be used on every cut boundary and drops to zero at open-air exits.

> [!question]- MOMT3. Momentum-flux correction factor ($\beta$)
> A dimensionless factor ($\beta \ge 1$) that corrects the 1D momentum flux $\dot{m}V$ for a non-uniform cross-sectional velocity profile ($1.00$ uniform, $1.02$ turbulent, $4/3$ laminar).

> [!question]- MOMT4. Borda-Carnot sudden expansion
> An abrupt pipe enlargement where linear momentum gives the actual pressure rise $p_2 - p_1 = \rho V_2(V_1 - V_2)$ and the energy equation yields the eddy head loss $h_L = (V_1 - V_2)^2/(2g)$.

> [!question]- MOMT5. Blade velocity (friction) coefficient ($k$)
> The ratio $k = V_{\text{rel},2}/V_{\text{rel},1} \le 1$ (or $V_2/V_1$ on a stationary vane) accounting for speed loss caused by surface friction along a curved vane or Pelton bucket.

> [!question]- MOMT6. Deflection angle ($\theta$) vs. acute blade exit angle ($\beta_2$)
> The deflection angle $\theta$ is the total angle turned from the incoming jet (giving $1 - k\cos\theta$), whereas the acute exit angle is $\beta_2 = 180^\circ - \theta$ (giving $1 + k\cos\beta_2$).

> [!question]- MOMT7. Non-inertial (accelerating) control volume
> A control volume attached to an accelerating vehicle (such as a water-jet cart or rocket) that adds the inertial term $-m_{\text{CV}}\mathbf{a}_{\text{CV}}$ to the external force sum.

> [!question]- MOMT8. Absolute tangential (whirl) velocity ($V_t$)
> The tangential component of the fluid's absolute velocity (measured in the stationary frame, positive in the direction of rotation $\omega$) required in the moment-of-momentum equation.

> [!question]- MOMT9. Stall torque ($T_{\text{stall}}$) vs. free-running speed ($\omega_{\text{free}}$)
> For a rotating sprinkler, stall torque is the maximum torque when locked stationary ($\omega = 0$, $T_{\text{stall}} = \dot{m} r V_r\cos\alpha$), while free-running speed is the zero-torque speed with no friction ($\omega_{\text{free}} = V_r\cos\alpha/r$).

> [!question]- MOMT10. Euler head ($h_E$)
> The theoretical head imparted to a fluid by a pump impeller (or extracted by a turbine runner) from angular momentum balance: $h_E = (U_2 V_{t2} - U_1 V_{t1})/g$.


## Theory check

> [!question]- MOMC1. Why does $\beta = 4/3$ for laminar pipe flow matter in momentum problems?
> Because momentum flux integrates $v^2\,dA$, a parabolic laminar profile carries $33.3\%$ more momentum per second than a uniform plug flow at the same discharge $Q$; using $\beta = 1$ underestimates momentum flux by $25\%$.

> [!question]- MOMC2. In a vertical $135^\circ$ reducing bend (inlet along $+x$), what sign does the outlet pressure force $p_2 A_2$ have in the $x$-momentum equation?
> Positive. Pressure always pushes into the control volume across a cut face; since the outlet points up and left ($\cos 135^\circ < 0$), the inward pressure force $-p_2 A_2\cos 135^\circ$ pushes in the $+x$ direction.

> [!question]- MOMC3. Are the flange bolts holding a converging fire-hose nozzle in tension or compression, and why does the firefighter still feel a backward kick?
> The flange bolts are always in tension because $F_{\text{bolt}} = \frac{1}{2}\rho A_1(V_2 - V_1)^2 > 0$ pushes the nozzle downstream. The firefighter feels a backward kick ($-\dot{m}V_2$) on the nozzle-plus-bend assembly that turns the hose.

> [!question]- MOMC4. A horizontal jet hits a smooth flat plate inclined at $\phi = 60^\circ$. What percentage of the flow goes up the plate vs. down the plate?
> Using $Q_2/Q = \frac{1}{2}(1 + \cos 60^\circ) = 0.75$, exactly $75\%$ goes up the plate and $25\%$ goes down (whereas at $\phi = 90^\circ$, the flow splits $50\%/50\%$).

> [!question]- MOMC5. Why does a Pelton wheel achieve peak efficiency at $u/V = 1/2$ while a single receding vane peaks at $u/V = 1/3$?
> Consecutive Pelton buckets intercept the full nozzle flow $\dot{m} = \rho A V$, giving $P \propto u(V - u)$ which peaks at $u/V = 1/2$. A single receding vane only intercepts $\rho A(V - u)$, giving $P \propto u(V - u)^2$ which peaks at $u/V = 1/3$.

> [!question]- MOMC6. How does the thrust on a frictionless cart carrying a $180^\circ$ vane change when the cart accelerates from rest ($u = 0$) to $u = V/2$?
> Because $F = 2\rho A(V - u)^2$, halving the relative velocity at $u = V/2$ cuts both the jet thrust and the cart acceleration to $1/4$ of their starting values.

> [!question]- MOMC7. Why is the hydrodynamic force on a sluice gate much smaller than the hydrostatic difference $\frac{1}{2}\gamma b(y_1^2 - y_2^2)$?
> Accelerating the water from $V_1$ to $V_2$ beneath the gate requires a net downstream force $\dot{m}(V_2 - V_1)$, which is supplied by the hydrostatic pressure difference and leaves a smaller residual reaction $F_g = F_1 - F_2 - \dot{m}(V_2 - V_1)$ on the gate.

> [!question]- MOMC8. In a centrifugal pump with backward-curved blades ($\beta_2 < 90^\circ$), how does theoretical Euler head $h_E$ change if flow rate $Q$ increases at constant speed $N$?
> Higher $Q$ increases $V_{r2} = Q/(2\pi r_2 b_2)$, which lowers $V_{t2} = U_2 - V_{r2}\cot\beta_2$ (since $\cot\beta_2 > 0$), so theoretical Euler head $h_E = U_2 V_{t2}/g$ decreases linearly with $Q$.
