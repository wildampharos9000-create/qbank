---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Fluid Mechanics
topic: "Fluid flow & energy equations"
drill: fmech-linear-and-angular-momentum-in
board-subject: PIPE
tags:
  - fluid-mechanics
  - momentum
  - control-volume
  - reviewer
---

# Linear and Angular Momentum in Control Volumes (Jets, Vanes, and Pipe Bends) - Reviewer

> [!abstract] What this lesson asks for
> - Draw a fluid control volume, use gauge pressure invariance, and flip the reaction $\mathbf{R}$ to get the force on hardware.
> - Apply the momentum-flux correction factor $\beta$ and solve Borda-Carnot sudden expansions.
> - Find anchor forces on vertical reducing bends, multi-port wyes, and converging nozzles.
> - Compute free-jet forces and flow splits on inclined plates and curved vanes with friction.
> - Distinguish single moving vanes from Pelton bucket series (mass flow rate, optimum $u/V$, peak efficiency).
> - Solve accelerating carts, sluice gates, rotating sprinklers, and centrifugal pump Euler head.

Full treatment, derivations, and all 12 worked examples: [[Linear and Angular Momentum in Control Volumes (Jets, Vanes, and Pipe Bends)]].

## 1. Terms

- **Control volume (CV):** A fixed or moving region around the fluid inside hardware used to relate boundary forces to momentum flux.
- **Gauge pressure invariance:** Uniform atmospheric pressure integrates to zero over a closed surface, so gauge pressure applies on every cut face and equals zero at open-air exits.
- **Reaction force ($\mathbf{R}$):** Force exerted by walls, vanes, gates, or bolts on the fluid; the fluid force on the structure is $-\mathbf{R}$.
- **Momentum-flux correction factor ($\beta$):** Corrects $\dot{m}V$ for non-uniform profiles: $\beta = 1.00$ (uniform), $1.02$ (turbulent), and $4/3$ (laminar Poiseuille).
- **Borda-Carnot expansion:** An abrupt pipe enlargement where static pressure recovers ($p_2 > p_1$) while eddies dissipate head ($h_L > 0$).
- **Blade friction coefficient ($k$):** Ratio of exiting to entering relative speed along a vane ($k \le 1$).
- **Deflection angle ($\theta$):** Total angle the vane or bend turns the incoming flow from its inlet direction.
- **Whirl velocity ($V_t$):** Absolute tangential velocity component, positive in the direction of rotation $\omega$.
- **Euler head ($h_E$):** Theoretical head transferred between a rotating impeller or runner and the fluid.

![[cv-mom-01-control-volume-forces.webp|420]]
*Figure 1. Stationary CV force balance and Borda-Carnot sudden expansion.*

## 2. Formulas

**Constants (SI):** $\rho = 1000\text{ kg/m}^3$, $g = 9.81\text{ m/s}^2$, $\gamma = 9810\text{ N/m}^3$.

**Linear momentum and flux correction:** $$\sum\mathbf{F} = \sum_{\text{out}}\beta\dot{m}\mathbf{V} - \sum_{\text{in}}\beta\dot{m}\mathbf{V}, \qquad \mathbf{F}_{\text{on structure}} = -\mathbf{R}$$ $$\beta = \frac{1}{A}\int_A\left(\frac{v}{V}\right)^2 dA$$

**Borda-Carnot sudden expansion:** $$p_2 - p_1 = \rho V_2(V_1 - V_2), \qquad h_L = \frac{(V_1 - V_2)^2}{2g}$$

**Vertical reducing bend ($\theta$ from $+x$) and converging nozzle ($p_2 = 0$ gauge):** $$p_1 A_1 - p_2 A_2\cos\theta + R_x = \dot{m}(V_2\cos\theta - V_1)$$ $$-p_2 A_2\sin\theta - W + R_y = \dot{m}V_2\sin\theta$$ $$F_{\text{bolt}} = p_1 A_1 - \dot{m}(V_2 - V_1) = \frac{1}{2}\rho A_1(V_2 - V_1)^2$$ For a 3-port horizontal wye, use $\dot{m}_1 = \dot{m}_2 + \dot{m}_3$ and sum outlets minus inlet in $x$ and $y$.

![[cv-mom-02-oblique-bend-tee.webp|420]]
*Figure 2. Vertical $135^\circ$ reducing bend and horizontal 3-port reducing wye.*

**Free jets on stationary targets ($p = 0$ gauge):**

- Smooth plate at angle $\phi$: $F_n = \rho QV\sin\phi$, $F_x = \rho QV\sin^2\phi$, $F_y = -\rho QV\sin\phi\cos\phi$, $Q_2 = \frac{Q}{2}(1+\cos\phi)$, $Q_3 = \frac{Q}{2}(1-\cos\phi)$.
- Curved vane ($V_2 = kV_1$): $F_x = \rho QV_1(1-k\cos\theta)$, $F_y = -\rho QV_1 k\sin\theta$.

![[cv-mom-03-stationary-vanes-split.webp|420]]
*Figure 3. Smooth inclined plate flow split and curved vane with friction.*

**Moving vanes and Pelton buckets ($V_{\text{rel}} = V \mp u$):**

| Quantity | Single Moving Vane | Series of Vanes (Pelton) |
| :---- | :---- | :---- |
| Mass flow rate | $\rho A(V-u)$ | $\rho AV$ |
| Force $F_x$ | $\rho A(V-u)^2(1-k\cos\theta)$ | $\rho AV(V-u)(1-k\cos\theta)$ |
| Optimum $u/V$ | $1/3$ | $1/2$ |
| $\eta_{\max}$ | $\frac{8}{27}(1-k\cos\theta)$ | $\frac{1}{2}(1-k\cos\theta)$ |

$P_{\text{jet}} = \frac{1}{2}\dot{m}V^2$, $P = F_x u$.

![[cv-mom-04-moving-vane-efficiency.webp|420]]
*Figure 4. Hydraulic efficiency versus speed ratio for single and series vanes.*

**Accelerating CV and sluice gate:** $$ma_{\text{CV}} = \rho A(V-u)^2(1-\cos\theta), \qquad T_{\text{rocket}} = \dot{m}_e V_e + (p_e - p_{\text{atm}})A_e$$ $$F_g = \frac{1}{2}\gamma b(y_1^2 - y_2^2) - \rho Q(V_2 - V_1), \qquad V_2 = \sqrt{\frac{2g(y_1 - y_2)}{1-(y_2/y_1)^2}}$$

![[cv-mom-05-propulsion-sluice.webp|420]]
*Figure 5. Accelerating water-jet cart and rectangular sluice gate.*

**Angular momentum, sprinkler, and Euler equation:** $$\sum T_z = \sum_{\text{out}}\dot{m}rV_t - \sum_{\text{in}}\dot{m}rV_t$$ $$T_{\text{drive}} = \dot{m}r(V_r\cos\alpha - \omega r), \qquad \omega_{\text{free}} = \frac{V_r\cos\alpha}{r}, \qquad P_{\max} = \frac{1}{4}T_{\text{stall}}\omega_{\text{free}}$$ $$T_{\text{shaft}} = \dot{m}(r_2 V_{t2} - r_1 V_{t1}), \qquad P_{\text{shaft}} = \dot{m}(U_2 V_{t2} - U_1 V_{t1}), \qquad h_E = \frac{U_2 V_{t2} - U_1 V_{t1}}{g}$$ Centrifugal pump: $U_2 = 2\pi Nr_2/60$, $V_{r2} = Q/(2\pi r_2 b_2)$, $V_{t2} = U_2 - V_{r2}\cot\beta_2$.

![[cv-mom-06-angular-momentum-sprinkler-rotor.webp|420]]
*Figure 6. Rotating two-arm sprinkler and centrifugal pump outlet velocity triangle.*

## 3. Worked answers

**1. Borda-Carnot expansion.** Water, $Q=0.080\text{ m}^3/\text{s}$, $D_1=150\text{ mm}$, $D_2=300\text{ mm}$, $p_1=180\text{ kPa}$ gauge. $V_1 = 0.080/[\frac{\pi}{4}(0.150)^2] = 4.5271\text{ m/s}$; $V_2 = 0.080/[\frac{\pi}{4}(0.300)^2] = 1.1318\text{ m/s}$ $\Delta p = (1000)(1.1318)(4.5271-1.1318) = 3843\text{ Pa} = 3.843\text{ kPa}$ $p_2 = 180 + 3.843 = \boxed{183.84\text{ kPa gauge}}$ $h_L = (4.5271-1.1318)^2/[2(9.81)] = \boxed{0.5876\text{ m}}$

**2. Vertical $135^\circ$ reducing bend.** Water, $Q=0.250\text{ m}^3/\text{s}$, $D_1=350\text{ mm}$, $D_2=200\text{ mm}$, $p_1=280\text{ kPa}$, $\Delta z=1.20\text{ m}$, $h_L=0.45\text{ m}$, $\mathcal{V}=0.14\text{ m}^3$. $V_1 = 2.5984\text{ m/s}$; $V_2 = 7.9577\text{ m/s}$; $\dot{m} = 250.0\text{ kg/s}$ $p_2 = 280,000 + 500(2.5984^2 - 7.9577^2) - 9810(1.20+0.45) = 235,527\text{ Pa}$ $p_1A_1 = 26.939\text{ kN}$; $p_2A_2 = 7.399\text{ kN}$; $W = 9810(0.14) = 1.3734\text{ kN}$ $R_x = 0.250(7.9577\cos135^\circ - 2.5984) - 26.939 + 7.399\cos135^\circ = -34.23\text{ kN}$ $R_y = 0.250(7.9577\sin135^\circ) + 7.399\sin135^\circ + 1.3734 = +8.01\text{ kN}$ $F = \sqrt{34.23^2+(-8.01)^2} = \boxed{35.15\text{ kN at }13.17^\circ\text{ below }+x}$

**3. Nozzle bolt tension.** Water, $D_1=75\text{ mm}$, $D_2=25\text{ mm}$, $V_1=3.2\text{ m/s}$, $p_2=0$. $A_1 = \frac{\pi}{4}(0.075)^2 = 0.0044179\text{ m}^2$; $V_2 = 3.2(75/25)^2 = 28.80\text{ m/s}$ $F_{\text{bolt}} = \frac{1}{2}(1000)(0.0044179)(28.80-3.2)^2 = \boxed{1.45\text{ kN tension}}$ $P_{\text{jet}} = \frac{1}{2}(14.137)(28.80)^2 = \boxed{5.86\text{ kW}}$

**4. Smooth inclined plate.** Water jet, $d=60\text{ mm}$, $V=24\text{ m/s}$, $\phi=40^\circ$. $Q = \frac{\pi}{4}(0.060)^2(24) = 0.067858\text{ m}^3/\text{s}$; $\rho QV = 1628.60\text{ N}$ $F_n = 1628.60\sin40^\circ = \boxed{1046.84\text{ N}}$ ($F_x=672.90\text{ N}$, $F_y=-801.93\text{ N}$) $Q_2 = \frac{0.067858}{2}(1+\cos40^\circ) = \boxed{0.05992\text{ m}^3/\text{s}}$; $Q_3 = \boxed{0.00794\text{ m}^3/\text{s}}$

**5. Pelton wheel series.** $H=120\text{ m}$, $C_v=0.98$, $d=50\text{ mm}$, $u=22.0\text{ m/s}$, $\theta=165^\circ$, $k=0.90$. $V = 0.98\sqrt{2(9.81)(120)} = 47.552\text{ m/s}$; $\dot{m} = 93.368\text{ kg/s}$; $1-k\cos165^\circ = 1.8693$ $F_x = 93.368(47.552-22.0)(1.8693) = \boxed{4459.7\text{ N}}$ $P = (4459.7)(22.0) = \boxed{98.11\text{ kW}}$; $\eta = 98.11/105.56 = \boxed{92.95\%}$ $u_{\text{opt}} = 47.552/2 = \boxed{23.78\text{ m/s}}$; $\eta_{\max} = 1.8693/2 = \boxed{93.47\%}$

**6. Sluice gate.** Water, $b=2.5\text{ m}$, $y_1=1.80\text{ m}$, $y_2=0.45\text{ m}$. $V_2 = \sqrt{2(9.81)(1.80-0.45)/(1-0.25^2)} = 5.3153\text{ m/s}$; $V_1 = 1.3288\text{ m/s}$ $Q = (2.5)(0.45)(5.3153) = \boxed{5.98\text{ m}^3/\text{s}}$; $\dot{m} = 5979.8\text{ kg/s}$ $F_g = \frac{1}{2}(9810)(2.5)(1.80^2-0.45^2) - 5979.8(5.3153-1.3288) = \boxed{13.41\text{ kN}}$

**7. Rotating sprinkler.** 2 arms, $r=0.25\text{ m}$, $d_n=9.0\text{ mm}$, $\alpha=30^\circ$, $Q=0.90\text{ L/s}$, $T_f=0.35\text{ N}\cdot\text{m}$. $V_r = 0.90\times10^{-3}/[2\frac{\pi}{4}(0.0090)^2] = 7.0736\text{ m/s}$; $V_r\cos30^\circ = 6.1259\text{ m/s}$ $T_{\text{stall}} = (0.90)(0.25)(6.1259) = \boxed{1.378\text{ N}\cdot\text{m}}$ $\omega_{\text{free}} = 6.1259/0.25 = 24.50\text{ rad/s} = \boxed{234.0\text{ rpm}}$ $\omega = 24.50 - 0.35/[0.90(0.25)^2] = 18.28\text{ rad/s} = \boxed{174.6\text{ rpm}}$ $P_{\max} = \frac{1}{4}(1.378)(24.50) = \boxed{8.44\text{ W}}$ at $117.0\text{ rpm}$

**8. Centrifugal pump Euler head.** Water, $Q=0.045\text{ m}^3/\text{s}$, $N=1750\text{ rpm}$, $V_{t1}=0$, $r_2=0.120\text{ m}$, $b_2=18\text{ mm}$, $\beta_2=25^\circ$. $\omega = 2\pi(1750)/60 = 183.26\text{ rad/s}$; $U_2 = 21.991\text{ m/s}$; $V_{r2} = 0.045/[2\pi(0.120)(0.018)] = 3.3157\text{ m/s}$ $V_{t2} = 21.991 - 3.3157\cot25^\circ = 14.881\text{ m/s}$ $T = (45.00)(0.120)(14.881) = \boxed{80.35\text{ N}\cdot\text{m}}$; $P = 80.35(183.26) = \boxed{14.73\text{ kW}}$ $h_E = (21.991)(14.881)/9.81 = \boxed{33.36\text{ m}}$

## 4. Traps

1. **Reporting $\mathbf{R}$ instead of $-\mathbf{R}$:** The momentum equation gives the wall-on-fluid reaction. Flip the sign for the fluid force on the bend, vane, or gate.
2. **Using absolute pressure instead of gauge pressure:** Adding $101.325\text{ kPa}$ without integrating atmosphere over the outer walls adds a bogus force.
3. **Mixing up single-vane and Pelton mass flow rates:** Single vane uses $\rho A(V-u)$ (peak at $u/V=1/3$); Pelton series uses $\rho AV$ (peak at $u/V=1/2$).
4. **Confusing deflection angle $\theta$ with exit angle $\beta_2$:** In $1-k\cos\theta$, $\theta$ is the total turn angle (e.g., $165^\circ$). With acute exit angle $\beta_2 = 180^\circ - \theta$, use $1+k\cos\beta_2$.
5. **Keeping $p_2 = p_1$ in a reducing bend:** Faster outlet flow drops $p_2$; solve Bernoulli (with $\Delta z$ and $h_L$) unless $D_1=D_2$, $\Delta z=0$, and $h_L=0$.
6. **Dropping fluid weight in a vertical bend:** Include $W=\gamma\mathcal{V}$ in the $y$-momentum equation.
7. **Using relative velocity $V_r$ in angular momentum:** Always use absolute whirl $V_t$. For a sprinkler, $V_{t2} = \omega r - V_r\cos\alpha$; omitting $\omega r$ gives stall torque.
8. **Treating a sluice gate as a static dam:** Omitting $\dot{m}(V_2-V_1)$ can overestimate the gate force by over $100\%$.
