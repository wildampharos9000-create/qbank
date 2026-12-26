---
type: drill-set
generated: drill_to_md
drill: fmach-turbomachinery-fundamentals
area: Power and Industrial Plant Engineering (PIPE)
subject: Fluid Machineries
semester: 3rd Year - 2nd Semester
topic: "Turbomachinery Fundamentals"
companion: "[[Turbomachinery Fundamentals - Reviewer]]"
tags:
  - drill
---
# Turbomachinery Fundamentals - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Turbomachinery Fundamentals - Reviewer]].

## Formulas from memory

> [!question]- TMF1. Velocity triangle closure, blade speed $U$, whirl and meridional components (angles from tangent), and continuity for radial and axial rotors
> $$\vec{V} = \vec{W} + \vec{U}, \qquad U = \frac{\pi DN}{60}, \qquad V_u = V\cos\alpha = U - V_m\cot\beta, \qquad V_m = V\sin\alpha = W\sin\beta$$ Continuity: $Q = \pi D b V_m$ (radial, blade width $b$) and $Q = \frac{\pi}{4}(D_{\text{tip}}^2 - D_{\text{hub}}^2)V_m$ (axial).

> [!question]- TMF2. Euler turbomachine equation for shaft torque $T$, power $P$, work per unit mass $w$, and Euler head $H_e$ (pump and turbine)
> $$T = \dot{m}(r_2V_{u2} - r_1V_{u1}), \qquad P = \dot{m}(U_2V_{u2} - U_1V_{u1}) = \rho g Q H_e, \qquad w = U_2V_{u2} - U_1V_{u1}$$ Pump: $H_e = \frac{U_2V_{u2} - U_1V_{u1}}{g}$. Turbine: $H_e = \frac{U_1V_{u1} - U_2V_{u2}}{g}$.

> [!question]- TMF3. Energy form of the Euler head (showing dynamic, centrifugal, and diffusion terms) and hydraulic efficiency $\eta_h$
> $$gH_e = \frac{V_2^2 - V_1^2}{2} + \frac{U_2^2 - U_1^2}{2} + \frac{W_1^2 - W_2^2}{2}$$ Hydraulic efficiency: $\eta_h = H/H_e$ for a pump ($H = \eta_h H_e$) and $\eta_h = H_e/H$ for a turbine ($H_e = \eta_h H$).

> [!question]- TMF4. Ideal Euler head $H_e$ of a radial pump with no inlet whirl ($V_{u1} = 0$) as a function of flow $Q$, and ideal shutoff head
> $$H_e = \frac{U_2(U_2 - V_{m2}\cot\beta_2)}{g} = \frac{U_2^2}{g} - \frac{U_2\cot\beta_2}{g\pi D_2 b_2}Q$$ At shutoff ($Q = 0$), the ideal Euler head is $H_{e,0} = U_2^2/g$ for any outlet blade angle $\beta_2$.

> [!question]- TMF5. Impeller slip factor $\sigma$, Stodola slip velocity $\Delta V_u$, and Wiesner slip factor with its validity limit
> $$\sigma = \frac{V_{u2}'}{V_{u2\infty}}, \qquad \Delta V_u = V_{u2\infty} - V_{u2}'$$ Stodola: $\Delta V_u = \frac{\pi U_2\sin\beta_2}{Z}$. Wiesner: $\sigma = 1 - \frac{\sqrt{\sin\beta_2}}{Z^{0.7}}$, valid for $D_1/D_2 < \exp(-8.16\sin\beta_2/Z)$.

> [!question]- TMF6. Degree of reaction $R$ for a general pump, a general turbine, a compressible stage, and an axial stage
> Pump: $$R = \frac{(U_2^2 - U_1^2) + (W_1^2 - W_2^2)}{2gH_e} = 1 - \frac{V_2^2 - V_1^2}{2gH_e}$$ Turbine: $R = 1 - \frac{V_1^2 - V_2^2}{2gH_e}$. Compressible stage: $R = \frac{\Delta h_{\text{moving}}}{\Delta h_{\text{moving}} + \Delta h_{\text{fixed}}}$. Axial stage ($V_u$ positive along $U$): $R = 1 - \frac{V_{u1} + V_{u2}}{2U}$.

> [!question]- TMF7. Dimensionless turbomachinery groups: flow coefficient $\phi$, head coefficient $\psi$, power coefficient $\lambda$, efficiency $\eta$, and Reynolds number $\text{Re}$
> $$\phi = \frac{Q}{\omega D^3}, \qquad \psi = \frac{gH}{\omega^2 D^2}, \qquad \lambda = \frac{P}{\rho \omega^3 D^5}, \qquad \eta = \frac{\psi\phi}{\lambda}, \qquad \text{Re} = \frac{\rho \omega D^2}{\mu}$$

> [!question]- TMF8. Exact affinity laws for geometrically similar turbomachines ($Q, H, P$) and the constraints for same head and same power
> $$\frac{Q_2}{Q_1} = \frac{N_2}{N_1}\left(\frac{D_2}{D_1}\right)^3, \qquad \frac{H_2}{H_1} = \left(\frac{N_2}{N_1}\right)^2\left(\frac{D_2}{D_1}\right)^2, \qquad \frac{P_2}{P_1} = \frac{\rho_2}{\rho_1}\left(\frac{N_2}{N_1}\right)^3\left(\frac{D_2}{D_1}\right)^5$$ Same head: $N_1D_1 = N_2D_2$. Same power (same fluid): $D_2 = D_1(N_1/N_2)^{3/5}$.

> [!question]- TMF9. Efficiency scale-up (step-up) relation from a smaller model ($D_m, \eta_m$) to a larger prototype ($D_p, \eta_p$)
> $$\frac{1 - \eta_p}{1 - \eta_m} = \left(\frac{D_m}{D_p}\right)^n$$ with exponent $n \approx 0.2$ to $0.25$.

> [!question]- TMF10. Pump specific speed in dimensionless ($\omega_s$), US customary ($N_s$), and metric forms, plus the conversion factors
> $$\omega_s = \frac{\omega\sqrt{Q}}{(gH)^{3/4}}, \qquad N_s = \frac{N\sqrt{Q}}{H^{3/4}}$$ US uses rpm, gpm (per eye), ft (per stage); metric uses rpm, $\text{m}^3/\text{s}$, m. Conversions: $N_s^{\text{US}} = 2734\,\omega_s = 51.65\,N_s^{\text{metric}}$.

> [!question]- TMF11. Turbine unit quantities ($N_u, Q_u, P_u$ and diameter-scaled $N_{11}, Q_{11}, P_{11}$) and model-to-prototype scaling
> $$N_u = \frac{N}{\sqrt{H}}, \quad Q_u = \frac{Q}{\sqrt{H}}, \quad P_u = \frac{P}{H^{3/2}}; \qquad N_{11} = \frac{ND}{\sqrt{H}}, \quad Q_{11} = \frac{Q}{D^2\sqrt{H}}, \quad P_{11} = \frac{P}{D^2H^{3/2}}$$ Prototype: $N_p = N_m\frac{D_m}{D_p}\sqrt{\frac{H_p}{H_m}}$, $Q_p = Q_m\left(\frac{D_p}{D_m}\right)^2\sqrt{\frac{H_p}{H_m}}$, $P_p = P_m\left(\frac{D_p}{D_m}\right)^2\left(\frac{H_p}{H_m}\right)^{3/2}$.

> [!question]- TMF12. Turbine specific speed in English, SI-to-English ($0.2623$), metric, and dimensionless forms, plus 60 Hz synchronous generator speed
> $$N_s^{\text{Eng}} = \frac{N\sqrt{\text{hp}}}{h_{\text{ft}}^{5/4}} = \frac{0.2623\,N\sqrt{\text{kW}}}{h_{\text{m}}^{5/4}}, \qquad N_s^{\text{met}} = \frac{N\sqrt{\text{kW}}}{h_{\text{m}}^{5/4}} = 3.81\,N_s^{\text{Eng}}$$ Dimensionless: $\omega_s = \frac{\omega\sqrt{P/\rho}}{(gH)^{5/4}}$ ($N_s^{\text{met}} = 165.8\,\omega_s$, $N_s^{\text{Eng}} = 43.5\,\omega_s$). Generator speed: $N = 120f/p = 7200/p$ rpm at 60 Hz.

> [!question]- TMF13. Cavitation similarity formulas: $\text{NPSH}_R$ scaling, Thoma number $\sigma$ (pump and turbine), suction specific speed $S$, and maximum turbine setting $H_{s,\max}$
> $$\frac{\text{NPSH}_{R2}}{\text{NPSH}_{R1}} = \left(\frac{N_2}{N_1}\right)^2\left(\frac{D_2}{D_1}\right)^2, \qquad S = \frac{N\sqrt{Q}}{\text{NPSH}_R^{3/4}}$$ Pump Thoma: $\sigma = \text{NPSH}/H$. Turbine Thoma: $\sigma = (H_b - H_v - H_s)/H$, giving $H_{s,\max} = H_b - H_v - \sigma_c H$.


## Problems with fresh numbers

### TMP1

A single-stage centrifugal pump runs at 1160 rpm and delivers water ($\rho = 998.2\text{ kg/m}^3$, $g = 9.81\text{ m/s}^2$) at $Q = 0.040\text{ m}^3/\text{s}$. The impeller has $D_1 = 0.17\text{ m}$, $b_1 = 30\text{ mm}$, $D_2 = 0.30\text{ m}$, $b_2 = 22\text{ mm}$, and backward outlet blade angle $\beta_2 = 23^\circ$ (measured from the tangent). Water enters radially without whirl ($V_{u1} = 0$), and blade thickness and slip are neglected.

> [!question]- Part 1. Find the inlet blade speed $U_1$ (m/s), the inlet blade angle $\beta_1$ (deg), and the outlet whirl velocity $V_{u2}$ (m/s).
> **Hint**
>
> $U = \pi DN/60$, $V_m = Q/(\pi Db)$, $\beta_1 = \tan^{-1}(V_{m1}/U_1)$, and $V_{u2} = U_2 - V_{m2}/\tan\beta_2$.
>
> **Work**
>
> $U_1 = \pi(0.17)(1160)/60 = 10.33\text{ m/s}$, $V_{m1} = 0.040/(\pi(0.17)(0.030)) = 2.497\text{ m/s}$, $\beta_1 = \tan^{-1}(2.497/10.33) = 13.6^\circ$. At outlet: $U_2 = \pi(0.30)(1160)/60 = 18.22\text{ m/s}$, $V_{m2} = 0.040/(\pi(0.30)(0.022)) = 1.929\text{ m/s}$, $V_{u2} = 18.22 - 1.929/\tan(23^\circ) = 13.68\text{ m/s}$.
>
> **Answer:** $U_1 = 10.33$ m/s; $\beta_1 = 13.59$ deg; $V_{u2} = 13.68$ m/s

> [!question]- Part 2. Find the Euler head $H_e$ (m) and Euler power $P$ (kW).
> **Hint**
>
> $H_e = U_2V_{u2}/g$ and $P = \rho gQH_e/1000$.
>
> **Work**
>
> $H_e = (18.22)(13.68)/9.81 = 25.40\text{ m}$, $P = (998.2)(9.81)(0.040)(25.40)/1000 = 10.0\text{ kW}$.
>
> **Answer:** $H_e = 25.40$ m; $P = 9.950$ kW

> [!question]- Part 3. Find the degree of reaction $R$ and the delivered head $H$ (m) if $\eta_h = 0.87$.
> **Hint**
>
> $R = 1 - (V_2^2 - V_1^2)/(2gH_e)$ with $V_1 = V_{m1}$, and $H = \eta_h H_e$.
>
> **Work**
>
> With $V_2 = \sqrt{1.929^2 + 13.68^2} = 13.81\text{ m/s}$, $R = 1 - (13.81^2 - 2.497^2)/(2\cdot 9.81\cdot 25.40) = 0.63$, and $H = (0.87)(25.40) = 22.10\text{ m}$.
>
> **Answer:** $R = 0.6297$; $H = 22.10$ m

### TMP2

A radial centrifugal pump impeller ($D_1/D_2 = 0.50$, no inlet whirl) has $Z = 8$ blades, outlet blade angle $\beta_2 = 21^\circ$ (from tangent), tip speed $U_2 = 23.0\text{ m/s}$, outlet meridional velocity $V_{m2} = 2.0\text{ m/s}$, and hydraulic efficiency $\eta_h = 0.90$.

> [!question]- Part 1. Find the ideal outlet whirl velocity $V_{u2\infty}$ (m/s) and the Wiesner slip factor $\sigma$.
> **Hint**
>
> $V_{u2\infty} = U_2 - V_{m2}/\tan\beta_2$ and $\sigma = 1 - \sqrt{\sin\beta_2}/Z^{0.7}$.
>
> **Work**
>
> $V_{u2\infty} = 23.0 - 2.0/\tan(21^\circ) = 17.79\text{ m/s}$. Validity: $\exp(-8.16\sin21^\circ/8) = 0.694 > 0.50$. $\sigma = 1 - \sqrt{\sin21^\circ}/8^{0.7} = 0.860$.
>
> **Answer:** $V_{u2\infty} = 17.79$ m/s; $\sigma = 0.8604$

> [!question]- Part 2. Using Wiesner's slip factor, find the Euler head with slip $H_e'$ (m) and the delivered head $H$ (m).
> **Hint**
>
> $V_{u2}' = \sigma V_{u2\infty}$, $H_e' = U_2V_{u2}'/g$, and $H = \eta_h H_e'$.
>
> **Work**
>
> $V_{u2}' = (0.860)(17.79) = 15.31\text{ m/s}$, $H_e' = (23.0)(15.31)/9.81 = 35.88\text{ m}$, $H = (0.90)(35.88) = 32.30\text{ m}$.
>
> **Answer:** $H_e' = 35.88$ m; $H = 32.30$ m

> [!question]- Part 3. For comparison, find the Euler head with slip $H_{e,\text{Stod}}'$ (m) using Stodola's correlation.
> **Hint**
>
> $\Delta V_u = \pi U_2\sin\beta_2/Z$, $V_{u2}' = V_{u2\infty} - \Delta V_u$, and $H_e' = U_2V_{u2}'/g$.
>
> **Work**
>
> $\Delta V_u = \pi(23.0)\sin(21^\circ)/8 = 3.24\text{ m/s}$, $V_{u2}' = 17.79 - 3.24 = 14.55\text{ m/s}$, $H_{e,\text{Stod}}' = (23.0)(14.55)/9.81 = 34.12\text{ m}$.
>
> **Answer:** $H_{e,\text{Stod}}' = 34.12$ m

### TMP3

A Francis turbine runner turns at 600 rpm under a net head $H = 90\text{ m}$ and passes $Q = 5.0\text{ m}^3/\text{s}$ of water ($\rho = 998.2\text{ kg/m}^3$, $g = 9.81\text{ m/s}^2$). The inlet diameter is $D_1 = 1.10\text{ m}$, inlet width is $B_1 = 0.29\text{ m}$, hydraulic efficiency is $\eta_h = 0.92$, overall efficiency is $\eta_o = 0.90$, and the discharge leaves without whirl ($V_{u2} = 0$). Neglect blade thickness.

> [!question]- Part 1. Find the inlet blade speed $U_1$ (m/s), inlet meridional velocity $V_{m1}$ (m/s), and inlet whirl velocity $V_{u1}$ (m/s).
> **Hint**
>
> $U_1 = \pi D_1N/60$, $V_{m1} = Q/(\pi D_1B_1)$, and $V_{u1} = \eta_h gH/U_1$ since $V_{u2} = 0$.
>
> **Work**
>
> $U_1 = \pi(1.10)(600)/60 = 34.56\text{ m/s}$, $V_{m1} = 5.0/(\pi(1.10)(0.29)) = 4.99\text{ m/s}$, $V_{u1} = (0.92)(9.81)(90)/34.56 = 23.50\text{ m/s}$.
>
> **Answer:** $U_1 = 34.56$ m/s; $V_{m1} = 4.989$ m/s; $V_{u1} = 23.50$ m/s

> [!question]- Part 2. Find the guide vane angle $\alpha_1$ (deg), runner torque $T$ ($\text{kN}\cdot\text{m}$), and shaft power $P_{\text{shaft}}$ (kW).
> **Hint**
>
> $\alpha_1 = \tan^{-1}(V_{m1}/V_{u1})$, $T = \rho Q r_1 V_{u1}/1000$, and $P_{\text{shaft}} = \eta_o \rho g Q H/1000$.
>
> **Work**
>
> $\alpha_1 = \tan^{-1}(4.99/23.50) = 12.0^\circ$, $T = (998.2)(5.0)(1.10/2)(23.50)/1000 = 64.5\text{ kN}\cdot\text{m}$, $P_{\text{shaft}} = (0.90)(998.2)(9.81)(5.0)(90)/1000 = 3,966\text{ kW}$.
>
> **Answer:** $\alpha_1 = 11.98$ deg; $T = 64.52$ kN*m; $P_{\text{shaft}} = 3,966$ kW

### TMP4

An axial turbine stage operates with constant blade speed $U = 110\text{ m/s}$ and constant meridional velocity $V_m = 60\text{ m/s}$ (whirl velocity $V_u$ taken positive in the direction of $U$, frictionless blading).

> [!question]- Part 1. For a 50% reaction (symmetrical) stage with inlet absolute flow angle $\alpha_1 = 36^\circ$ (from tangent), find $V_{u1}$ (m/s), $V_{u2}$ (m/s), and specific work $w$ (kJ/kg).
> **Hint**
>
> $V_{u1} = V_m/\tan\alpha_1$; for $R = 0.5$, $V_{u1} + V_{u2} = U$; and $w = U(V_{u1} - V_{u2})/1000$.
>
> **Work**
>
> $V_{u1} = 60/\tan(36^\circ) = 82.6\text{ m/s}$, $V_{u2} = 110 - 82.6 = 27.4\text{ m/s}$, $w = 110(82.6 - 27.4)/1000 = 6.07\text{ kJ/kg}$.
>
> **Answer:** $V_{u1} = 82.58$ m/s; $V_{u2} = 27.42$ m/s; $w_{\text{sym}} = 6.068$ kJ/kg

> [!question]- Part 2. For an impulse stage ($R = 0$) at the same $U$ and $V_m$ with inlet whirl $V_{u1} = 180\text{ m/s}$, find the outlet whirl $V_{u2}$ (m/s) and specific work $w$ (kJ/kg).
> **Hint**
>
> For $R = 0$, $V_{u1} + V_{u2} = 2U$; then $w = U(V_{u1} - V_{u2})/1000$.
>
> **Work**
>
> $V_{u2} = 2(110) - 180 = 40.0\text{ m/s}$, $w = 110(180 - 40.0)/1000 = 15.40\text{ kJ/kg}$.
>
> **Answer:** $V_{u2,\text{imp}} = 40.00$ m/s; $w_{\text{imp}} = 15.40$ kJ/kg

### TMP5

A centrifugal pump with impeller diameter $D_1 = 0.25\text{ m}$ runs at $N_1 = 1450\text{ rpm}$ and delivers $Q_1 = 0.050\text{ m}^3/\text{s}$ of water ($\rho = 998.2\text{ kg/m}^3$, $g = 9.81\text{ m/s}^2$) against a head $H_1 = 18\text{ m}$ at overall efficiency $\eta = 0.84$.

> [!question]- Part 1. Find the shaft power $P_1$ (kW) of pump 1.
> **Hint**
>
> $P_1 = \rho g Q_1 H_1 / (1000\,\eta)$.
>
> **Work**
>
> $P_1 = (998.2)(9.81)(0.050)(18)/(1000 \cdot 0.84) = 10.49\text{ kW}$.
>
> **Answer:** $P_1 = 10.49$ kW

> [!question]- Part 2. A geometrically similar pump of diameter $D_2 = 0.47\text{ m}$ runs at $N_2 = 1750\text{ rpm}$ at the homologous point (same efficiency). Find its flow $Q_2$ ($\text{m}^3/\text{s}$), head $H_2$ (m), and shaft power $P_2$ (kW).
> **Hint**
>
> $Q_2 = Q_1(N_2/N_1)(D_2/D_1)^3$, $H_2 = H_1(N_2/N_1)^2(D_2/D_1)^2$, $P_2 = P_1(N_2/N_1)^3(D_2/D_1)^5$.
>
> **Work**
>
> Ratios: $N_2/N_1 = 1750/1450 = 1.207$, $D_2/D_1 = 0.47/0.25 = 1.880$. $Q_2 = 0.050(1.207)(1.880)^3 = 0.4010\text{ m}^3/\text{s}$, $H_2 = 18(1.207)^2(1.880)^2 = 92.67\text{ m}$, $P_2 = 10.49(1.207)^3(1.880)^5 = 433.2\text{ kW}$.
>
> **Answer:** $Q_2 = 0.4010$ m^3/s; $H_2 = 92.67$ m; $P_2 = 433.2$ kW

> [!question]- Part 3. What diameter $D_3$ (m) of a similar pump running at $N_3 = 2100\text{ rpm}$ draws the same shaft power $P_1$?
> **Hint**
>
> Constant $N^3D^5$ gives $D_3 = D_1(N_1/N_3)^{3/5}$.
>
> **Work**
>
> $D_3 = 0.25(1450/2100)^{3/5} = 0.200\text{ m}$.
>
> **Answer:** $D_3 = 0.2002$ m

### TMP6

A single-stage, single-suction pump with impeller diameter $D_1 = 0.25\text{ m}$ delivers $Q_1 = 0.065\text{ m}^3/\text{s}$ against $H_1 = 20\text{ m}$ at $N_1 = 1450\text{ rpm}$ ($g = 9.81\text{ m/s}^2$, $1\text{ m}^3/\text{s} = 15{,}850\text{ gpm}$, $1\text{ ft} = 0.3048\text{ m}$).

> [!question]- Part 1. Find its dimensionless specific speed $\omega_s$ and its US customary specific speed $N_s$ (rpm, gpm, ft).
> **Hint**
>
> $\omega_s = \omega\sqrt{Q_1}/(gH_1)^{3/4}$ with $\omega = 2\pi N_1/60$, and $N_s = N_1\sqrt{Q_{1,\text{gpm}}}/H_{1,\text{ft}}^{3/4}$.
>
> **Work**
>
> $\omega = 2\pi(1450)/60 = 151.8\text{ rad/s}$, $\omega_s = 151.8\sqrt{0.065}/(9.81\cdot 20)^{3/4} = 0.738$. With $Q_1 = 1,030.2\text{ gpm}$ and $H_1 = 65.62\text{ ft}$, $N_s = 1450\sqrt{1,030.2}/65.62^{3/4} = 2,019$.
>
> **Answer:** $\omega_s = 0.7385$; $N_s = 2,019$ US

> [!question]- Part 2. A second pump of the same specific speed must deliver $Q_2 = 0.25\text{ m}^3/\text{s}$ at $N_2 = 1160\text{ rpm}$. Find its head $H_2$ (m) and impeller diameter $D_2$ (m).
> **Hint**
>
> $H_2 = H_1(N_2\sqrt{Q_2}/(N_1\sqrt{Q_1}))^{4/3}$ and $D_2 = D_1(N_1/N_2)\sqrt{H_2/H_1}$.
>
> **Work**
>
> $H_2 = 20\left(\frac{1160\sqrt{0.25}}{1450\sqrt{0.065}}\right)^{4/3} = 36.46\text{ m}$, $D_2 = 0.25\left(\frac{1450}{1160}\right)\sqrt{\frac{36.46}{20}} = 0.422\text{ m}$.
>
> **Answer:** $H_2 = 36.46$ m; $D_2 = 0.4219$ m

### TMP7

A model hydraulic turbine with runner diameter $D_m = 0.40\text{ m}$ is tested under $H_m = 6\text{ m}$ at $N_m = 500\text{ rpm}$, passing $Q_m = 0.48\text{ m}^3/\text{s}$ at efficiency $\eta_m = 0.90$ ($\gamma = 9.81\text{ kN/m}^3$). The geometrically similar prototype has diameter $D_p = 1.60\text{ m}$ and works under net head $H_p = 85\text{ m}$ at the same efficiency.

> [!question]- Part 1. Find the model power $P_m$ (kW) and the prototype speed $N_p$ (rpm).
> **Hint**
>
> $P_m = \gamma Q_m H_m \eta_m$ and $N_p = N_m(D_m/D_p)\sqrt{H_p/H_m}$ from equal $N_{11}$.
>
> **Work**
>
> $P_m = (9.81)(0.48)(6)(0.90) = 25.43\text{ kW}$, $N_p = 500(0.40/1.60)\sqrt{85/6} = 470.5\text{ rpm}$.
>
> **Answer:** $P_m = 25.43$ kW; $N_p = 470.5$ rpm

> [!question]- Part 2. Find the prototype discharge $Q_p$ ($\text{m}^3/\text{s}$) and prototype power $P_p$ (kW).
> **Hint**
>
> $Q_p = Q_m(D_p/D_m)^2\sqrt{H_p/H_m}$ and $P_p = P_m(D_p/D_m)^2(H_p/H_m)^{3/2}$.
>
> **Work**
>
> $Q_p = 0.48(1.60/0.40)^2\sqrt{85/6} = 28.91\text{ m}^3/\text{s}$, $P_p = 25.43(1.60/0.40)^2(85/6)^{3/2} = 21,693\text{ kW}$.
>
> **Answer:** $Q_p = 28.91$ m^3/s; $P_p = 21,693$ kW

> [!question]- Part 3. Find the turbine specific speed in metric units $N_{s,\text{met}}$ (rpm, kW, m) and English units $N_{s,\text{eng}}$ (rpm, hp, ft).
> **Hint**
>
> $N_{s,\text{met}} = N_p\sqrt{P_p}/H_p^{5/4}$ and $N_{s,\text{eng}} = 0.2623\,N_{s,\text{met}}$.
>
> **Work**
>
> $N_{s,\text{met}} = 470.5\sqrt{21,693}/85^{5/4} = 268$, $N_{s,\text{eng}} = 0.2623(268) = 70.4$.
>
> **Answer:** $N_{s,\text{met}} = 268.5$ metric; $N_{s,\text{eng}} = 70.43$ English

### TMP8

A Francis turbine works under a net head $H = 80\text{ m}$ with a critical Thoma cavitation number $\sigma_c = 0.10$ from model testing. Water is at $20^\circ\text{C}$ ($p_v = 2.339\text{ kPa}$, $\gamma = 9.792\text{ kN/m}^3$), and the plant site is at altitude $z = 1400\text{ m}$. Use the standard atmosphere relation $p_b = 101.325(1 - 2.25577\times 10^{-5}z)^{5.25588}\text{ kPa}$.

> [!question]- Part 1. Find the local barometric pressure $p_b$ (kPa) and atmospheric pressure head $H_b$ (m) at the site.
> **Hint**
>
> Evaluate $p_b$ at $z = 1400\text{ m}$ and divide by $\gamma = 9.792\text{ kN/m}^3$.
>
> **Work**
>
> $p_b = 101.325(1 - 2.25577\times 10^{-5}(1400))^{5.25588} = 85.60\text{ kPa}$, $H_b = 85.60/9.792 = 8.742\text{ m}$.
>
> **Answer:** $p_b = 85.60$ kPa; $H_b = 8.742$ m

> [!question]- Part 2. Find the maximum allowable runner setting $H_{s,\max}$ (m) above tailwater at the site (enter a negative value if submerged below tailwater), and compare with the sea-level maximum setting $H_{s,\max,0}$ (m).
> **Hint**
>
> $H_{s,\max} = H_b - H_v - \sigma_c H$ with $H_v = p_v/\gamma = 0.239\text{ m}$ and sea-level $H_{b0} = 101.325/9.792 = 10.348\text{ m}$.
>
> **Work**
>
> At site: $H_{s,\max} = 8.742 - 0.239 - (0.10)(80) = 0.50\text{ m}$. At sea level: $H_{s,\max,0} = 10.348 - 0.239 - (0.10)(80) = 2.11\text{ m}$.
>
> **Answer:** $H_{s,\max} = 0.5028$ m; $H_{s,\max,0} = 2.109$ m


## Terms

> [!question]- TMT1. Turbomachine (rotodynamic machine) vs. positive displacement machine
> A turbomachine transfers energy continuously between rotating blades and a flowing fluid by changing its angular momentum (fixing head $\approx U^2/g$ at shutoff); a positive displacement machine traps a fixed volume per cycle (piston, gear, vane, or screw) and fixes flow per revolution.

> [!question]- TMT2. Absorbing vs. producing turbomachines
> Absorbing machines add energy to the fluid (pumps, fans, blowers, compressors); producing machines extract energy from the fluid (hydraulic, steam, gas, and wind turbines).

> [!question]- TMT3. Meridional plane and radial, mixed, and axial flow paths
> The meridional plane contains the shaft axis. Radial rotors change radius sharply ($r_2 \gg r_1$, high head, small flow), mixed rotors change radius moderately (Francis), and axial rotors keep radius nearly constant ($r_2 \approx r_1$, low head, large flow).

> [!question]- TMT4. Absolute velocity ($V$), blade velocity ($U$), relative velocity ($W$), meridional velocity ($V_m$), and whirl velocity ($V_u$)
> $V$ is fluid velocity relative to the casing, $U = \omega r$ is tangential blade speed, and $W$ is fluid velocity relative to (tangent to) the blade ($\vec{V} = \vec{W} + \vec{U}$). $V_m$ carries the flow rate; $V_u$ (tangential projection of $V$ on $U$) carries angular momentum.

> [!question]- TMT5. Outlet blade angle $\beta_2$ categories (measured from tangent opposite $U$)
> Backward-curved ($\beta_2 < 90^\circ$, falling stable head curve, high efficiency), radial ($\beta_2 = 90^\circ$, flat ideal head curve), and forward-curved ($\beta_2 > 90^\circ$, rising unstable head curve with high exit kinetic energy).

> [!question]- TMT6. Euler head ($H_e$) and hydraulic efficiency ($\eta_h$)
> Euler head is the ideal energy per unit weight imparted to (or extracted from) the fluid by the blades with zero friction or leakage. Hydraulic efficiency $\eta_h$ accounts for passage and casing friction/shock losses ($H = \eta_h H_e$ for pumps; $H_e = \eta_h H$ for turbines).

> [!question]- TMT7. Impeller slip ($\Delta V_u$) and slip factor ($\sigma$)
> With a finite number of blades $Z$, a passage relative eddy turns the flow backward so actual outlet whirl $V_{u2}'$ is smaller than ideal $V_{u2\infty}$; $\Delta V_u = V_{u2\infty} - V_{u2}'$ and $\sigma = V_{u2}'/V_{u2\infty} < 1$.

> [!question]- TMT8. Degree of reaction ($R$)
> The fraction of total rotor energy transfer that occurs as a change in static pressure (static head or static enthalpy) inside the rotor, rather than kinetic energy ($R = 0$ is impulse; $R = 0.5$ is symmetrical blading).

> [!question]- TMT9. Geometric, kinematic, and dynamic similarity and homologous points
> Geometric similarity scales all lengths and keeps blade angles identical; kinematic similarity makes velocity triangles similar (equal $\phi$); dynamic similarity makes force ratios match (equal $\psi, \lambda$). Operating points with equal $\phi$ are homologous points.

> [!question]- TMT10. Specific speed ($N_s$)
> A shape number evaluated at the best-efficiency point that classifies rotor geometry independent of size: for a pump, the speed to deliver 1 gpm at 1 ft head; for a turbine, the speed to develop unit power under unit head.

> [!question]- TMT11. Unit quantities, Thoma cavitation number ($\sigma$), and suction specific speed ($S$)
> Unit quantities ($N_u, Q_u, P_u$) reduce turbine performance to 1 m (or 1 ft) head. Thoma number $\sigma = \text{NPSH}/H$ checks cavitation similarity ($\sigma > \sigma_c$ is safe). Suction specific speed $S = N\sqrt{Q}/\text{NPSH}_R^{3/4}$ characterizes impeller eye cavitation limit (typical $8000$ to $11{,}000$ US).


## Theory check

> [!question]- TMC1. Why is the Euler head of a pump the same for water and air at identical velocity triangles, while the pressure rise is roughly 800 times larger in water?
> $H_e = (U_2V_{u2} - U_1V_{u1})/g$ depends only on velocities, not density. Pressure rise is $\Delta p = \rho g H_e$, which scales directly with fluid density $\rho$.

> [!question]- TMC2. A forward-curved impeller gives a larger Euler head than a backward-curved impeller of the same size and speed. Why do pumps use backward-curved blades?
> The extra head of a forward-curved blade is mostly exit velocity head ($V_2^2/2g$), which suffers heavy losses during diffusion in the volute, and its rising $H$-$Q$ curve is unstable. Backward-curved blades give higher efficiency and a falling, stable head curve.

> [!question]- TMC3. What happens if the discharge valve is closed on a running rotodynamic pump compared with a positive displacement pump?
> A rotodynamic pump's pressure rises only to its shutoff head ($\approx U_2^2/g$ ideally) and stops there. A positive displacement pump keeps pushing a fixed volume per revolution, so pressure climbs until something fails unless a relief valve opens.

> [!question]- TMC4. If a pump's speed increases by 20% at homologous points, by what factors do flow, head, shaft power, and $\text{NPSH}_R$ change, and what does constant efficiency assume?
> Flow $\times 1.20$, head $\times 1.44$, power $\times 1.728$, and $\text{NPSH}_R \times 1.44$. Constant efficiency assumes negligible Reynolds-number (scale/viscosity) effects; because $\text{NPSH}_R$ grows as $N^2$, raising speed can trigger cavitation.

> [!question]- TMC5. When should you use impeller trim laws ($Q \propto D$, $P \propto D^3$) versus exact geometrically similar pump laws ($Q \propto D^3$, $P \propto D^5$)?
> Use trim laws only for trimming a smaller impeller inside the same casing (blade width $b$ stays fixed, approximate for small trims). Use exact similarity laws ($D^3, D^5$) whenever two machines are geometrically similar.

> [!question]- TMC6. Why does a radial-flow stage develop much higher head per stage than an axial-flow stage?
> In a radial rotor $r_2 \gg r_1$, so $U_2 \gg U_1$ adds a large centrifugal pressure term $(U_2^2 - U_1^2)/(2g)$ in Euler's equation. In an axial rotor $U_1 = U_2$, so head comes only from the change in whirl velocity.

> [!question]- TMC7. How do double-suction and multistage designs enter pump specific speed $N_s$, and by what factor is $N_s$ overstated if total flow is used for a double-suction pump?
> Double suction uses $Q/2$ (flow per eye) and multistage uses $H/n$ (head per stage). Using total $Q$ instead of $Q/2$ for a double-suction pump overstates $N_s$ by $\sqrt{2} = 1.414$.

> [!question]- TMC8. Why do students often misclassify a Francis turbine as a Pelton wheel when using $N_s = 0.2623\,N\sqrt{\text{kW}}/h_{\text{m}}^{5/4}$?
> The $0.2623$ formula returns the English specific speed (rpm, hp, ft), whereas the standard lecture runner-type table is in metric units ($3.81\times$ larger). For example, $N_s = 28$ English equals $107$ metric (Francis, not Pelton).

> [!question]- TMC9. What do $R = 0$ and $R = 0.5$ mean physically in a turbine stage, and why do high-head or high-altitude reaction turbines often require $H_{s,\max} < 0$?
> $R = 0$ (impulse) has zero static pressure drop across the rotor and $W_1 = W_2$; $R = 0.5$ has symmetrical blading ($V_1 = W_2$, $V_2 = W_1$) splitting static drop equally between fixed and moving rows. In $H_{s,\max} = H_b - H_v - \sigma_c H$, high altitude lowers $H_b$ and high head enlarges $\sigma_c H$, pushing $H_{s,\max}$ negative so the runner must be submerged below tailwater.
