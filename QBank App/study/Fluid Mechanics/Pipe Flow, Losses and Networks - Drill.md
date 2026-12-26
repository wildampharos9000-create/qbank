---
type: drill-set
generated: drill_to_md
drill: fmech-pipe-flow-losses-and-networks
area: Power and Industrial Plant Engineering (PIPE)
subject: Fluid Mechanics
semester: 3rd Year - 1st Semester
topic: "Pipe Flow, Losses and Networks"
companion: "[[Pipe Flow, Losses and Networks - Reviewer]]"
tags:
  - drill
---
# Pipe Flow, Losses and Networks - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Pipe Flow, Losses and Networks - Reviewer]].

## Formulas from memory

> [!question]- PF1F1. Reynolds number $Re$ for a circular pipe (in terms of $V$, $Q$, and $\dot{m}$) and the laminar/turbulent regime thresholds
> $$Re = \frac{\rho V D}{\mu} = \frac{V D}{\nu} = \frac{4Q}{\pi D \nu} = \frac{4\dot{m}}{\pi D \mu}$$ Laminar: $Re < 2300$ (reviewer: $Re \le 2000$); transitional: $2300 < Re < 4000$; turbulent: $Re > 4000$.

> [!question]- PF1F2. Hydrodynamic entrance length $L_e$ correlations for laminar and turbulent pipe flow
> $$L_{e,\text{lam}} \approx 0.05\,Re\,D$$ $$L_{e,\text{turb}} \approx 4.4\,Re^{1/6}D \text{ (White)} \quad \text{or} \quad 1.359\,Re^{1/4}D \text{ (Cengel)}$$ Rough turbulent rule of thumb: $L_e \approx 10D$ to $30D$.

> [!question]- PF1F3. Hagen-Poiseuille laminar pipe flow equations: velocity profile $u(r)$, mean-to-max velocity, discharge $Q$, head loss $h_f$, friction factor $f$, and wall shear stress $\tau_w$
> $$u(r) = u_{\max}\left(1 - \frac{r^2}{R^2}\right), \quad V = \frac{u_{\max}}{2}, \quad Q = \frac{\pi D^4 \Delta p}{128\mu L}$$ $$h_f = \frac{32\mu L V}{\gamma D^2}, \quad f = \frac{64}{Re}, \quad \tau_w = \frac{\Delta p\,D}{4L} = \frac{f\rho V^2}{8}$$

> [!question]- PF1F4. Darcy-Weisbach head loss equation (in terms of $V$ and $Q$), pressure drop $\Delta p$, hydraulic gradient $S$, and Fanning friction factor $f_F$
> $$h_f = f\frac{L}{D}\frac{V^2}{2g} = \frac{8 f L Q^2}{\pi^2 g D^5}, \qquad \Delta p = \rho g h_f, \qquad S = \frac{h_f}{L}, \qquad f_F = \frac{f}{4}$$

> [!question]- PF1F5. Colebrook-White equation for turbulent friction factor $f$ and its fully rough (von Karman) limit
> $$\frac{1}{\sqrt{f}} = -2\log_{10}\left(\frac{\varepsilon/D}{3.7} + \frac{2.51}{Re\sqrt{f}}\right)$$ Fully rough limit: $$\frac{1}{\sqrt{f}} = -2\log_{10}\left(\frac{\varepsilon/D}{3.7}\right)$$

> [!question]- PF1F6. Explicit turbulent friction-factor formulas: Swamee-Jain, Haaland, and Blasius (smooth pipe, $Re < 10^5$)
> Swamee-Jain: $$f = 0.25\left[\log_{10}\left(\frac{\varepsilon/D}{3.7} + \frac{5.74}{Re^{0.9}}\right)\right]^{-2}$$ Haaland: $$\frac{1}{\sqrt{f}} = -1.8\log_{10}\left[\left(\frac{\varepsilon/D}{3.7}\right)^{1.11} + \frac{6.9}{Re}\right]$$ Blasius: $f = 0.316\,Re^{-0.25}$.

> [!question]- PF1F7. Hazen-Williams formula in SI (velocity form and full circular pipe head-loss form) and its English velocity constant
> $$V = 0.849\,C\,R_h^{0.63} S^{0.54} \text{ (SI)}, \qquad h_f = \frac{10.67\,L\,Q^{1.852}}{C^{1.852} D^{4.87}}$$ In English units (ft/s, ft), replace $0.849$ with $1.318$. Higher $C$ means a smoother pipe.

> [!question]- PF1F8. Manning formula in SI (velocity form, full circular pipe head-loss form, and equivalent Darcy $f$)
> $$V = \frac{1}{n} R_h^{2/3} S^{1/2}, \qquad h_f = \frac{10.29\,n^2 Q^2 L}{D^{16/3}}, \qquad f = \frac{8 g n^2}{R_h^{1/3}}$$

> [!question]- PF1F9. Hydraulic radius $R_h$ and hydraulic diameter $D_h$, plus $D_h$ for a full circle, rectangle ($a \times b$), annulus ($D_o, D_i$), and equilateral triangle (side $a$)
> $$R_h = \frac{A}{P_{\text{wetted}}}, \qquad D_h = 4R_h = \frac{4A}{P_{\text{wetted}}}$$ Circle: $D_h = D$ ($R_h = D/4$); rectangle: $D_h = \frac{2ab}{a+b}$; annulus: $D_h = D_o - D_i$; equilateral triangle: $D_h = \frac{a}{\sqrt{3}}$.

> [!question]- PF1F10. Minor head loss $h_m$, fitting equivalent length $L_e$, Borda-Carnot sudden enlargement loss, and sudden contraction $K_c$ correlation
> $$h_m = K\frac{V^2}{2g}, \qquad L_e = \frac{K D}{f}$$ Sudden enlargement: $h_m = \frac{(V_1 - V_2)^2}{2g} = \left(1 - \frac{A_1}{A_2}\right)^2\frac{V_1^2}{2g}$. Sudden contraction: $K_c \approx 0.5\left(1 - \frac{A_2}{A_1}\right)^{0.75}$ on $V_2$.

> [!question]- PF1F11. Series and parallel pipe governing rules, series equivalent length $L_{\text{eq}}$ (at equal $f$), and parallel flow-split proportionality
> Series: $Q_1 = Q_2 = Q_3$, $h_{f,\text{tot}} = \sum h_{fi}$, and $L_{\text{eq}} = \sum L_i\left(\frac{D_0}{D_i}\right)^5$. Parallel: $h_{f1} = h_{f2} = h_{f3}$, $Q = \sum Q_i$, and $Q_i \propto \sqrt{\frac{D_i^5}{f_i L_i}}$.

> [!question]- PF1F12. Hardy Cross loop correction $\Delta Q$ (with Darcy resistance $r$) and pipeline pump total dynamic head $H_p$ and power equations
> $$\Delta Q = -\frac{\sum r Q|Q|}{2\sum r|Q|}, \qquad r = \frac{8 f L}{\pi^2 g D^5}$$ $$H_p = (z_2 - z_1) + \frac{p_2 - p_1}{\gamma} + h_f + \sum h_m, \quad P_{\text{hyd}} = \gamma Q H_p, \quad P_{\text{shaft}} = \frac{P_{\text{hyd}}}{\eta_p}, \quad P_{\text{motor}} = \frac{P_{\text{shaft}}}{\eta_m}$$


## Problems with fresh numbers

### PF1P1

Oil ($\rho = 870$ kg/m$^3$, $\mu = 0.14$ Pa$\cdot$s) flows at 0.60 L/s through a horizontal smooth tube of inside diameter 24 mm and length 40 m. Assume fully developed flow and $g = 9.81$ m/s$^2$.

> [!question]- Part 1. Find the Reynolds number $Re$ and Darcy friction factor $f$.
> **Hint**
>
> Find $V = 4Q/(\pi D^2)$, then $Re = \rho V D/\mu$ and $f = 64/Re$ for laminar flow.
>
> **Work**
>
> $V = \frac{4(0.000600)}{\pi(0.024)^2} = 1.3263\text{ m/s}$, $Re = \frac{(870)(1.3263)(0.024)}{0.14} = 197.8$ (laminar), $f = \frac{64}{197.8} = 0.3235$.
>
> **Answer:** $Re = 197.8$; $f = 0.3235$

> [!question]- Part 2. Find the pressure drop $\Delta p$ in kPa, head loss $h_f$ in m of oil, and wall shear stress $\tau_w$ in Pa.
> **Hint**
>
> $\Delta p = 128\mu L Q/(\pi D^4)$, $h_f = \Delta p/(\rho g)$, and $\tau_w = \Delta p\,D/(4L)$.
>
> **Work**
>
> $\Delta p = \frac{128(0.14)(40)(0.000600)}{\pi(0.024)^4} = 412.6\text{ kPa}$, $h_f = \frac{412,624}{(870)(9.81)} = 48.35\text{ m}$, $\tau_w = \frac{(412,624)(0.024)}{4(40)} = 61.9\text{ Pa}$.
>
> **Answer:** $Delta p = 412.6$ kPa; $h_f = 48.35$ m; $tau_w = 61.89$ Pa

> [!question]- Part 3. Find the hydraulic pumping power $P$ in W and the radius $r$ in mm where local velocity equals the mean velocity.
> **Hint**
>
> $P = Q\,\Delta p$ and $r = R/\sqrt{2}$ for a laminar parabolic profile.
>
> **Work**
>
> $P = (0.000600)(412,624) = 247.6\text{ W}$, $r = \frac{24/2}{\sqrt{2}} = 8.49\text{ mm}$.
>
> **Answer:** $P = 247.6$ W; $r = 8.485$ mm

### PF1P2

Water at 20 deg C ($\rho = 1000$ kg/m$^3$, $\nu = 1.004\times 10^{-6}$ m$^2$/s) flows at 30 L/s through 800 m of horizontal pipe with inside diameter 125 mm and roughness $\varepsilon = 0.046$ mm. Use Colebrook-White and $g = 9.81$ m/s$^2$.

> [!question]- Part 1. Find the mean velocity $V$ in m/s and the converged Colebrook friction factor $f$.
> **Hint**
>
> $V = 4Q/(\pi D^2)$, $Re = VD/\nu$, then iterate $1/\sqrt{f} = -2\log_{10}(\varepsilon/(3.7D) + 2.51/(Re\sqrt{f}))$ from $f_0 = 0.02$.
>
> **Work**
>
> $V = \frac{4(0.0300)}{\pi(0.125)^2} = 2.445\text{ m/s}$, $Re = 304,360$, $\varepsilon/D = 0.000368$, Colebrook gives $f = 0.01740$.
>
> **Answer:** $V = 2.445$ m/s; $f = 0.01740$

> [!question]- Part 2. Find the head loss $h_f$ in m, pressure drop $\Delta p$ in kPa, and wall shear stress $\tau_w$ in Pa.
> **Hint**
>
> $h_f = f(L/D)(V^2/2g)$, $\Delta p = \rho g h_f$, and $\tau_w = (f/8)\rho V^2$.
>
> **Work**
>
> $h_f = (0.01740)\frac{800}{0.125}\frac{2.445^2}{2(9.81)} = 33.92\text{ m}$, $\Delta p = 9.81(33.92) = 332.7\text{ kPa}$, $\tau_w = \frac{0.01740}{8}(1000)(2.445)^2 = 13.00\text{ Pa}$.
>
> **Answer:** $h_f = 33.92$ m; $Delta p = 332.7$ kPa; $tau_w = 13.00$ Pa

### PF1P3

A full circular water main of diameter 350 mm and length 900 m carries 0.18 m$^3$/s. Compare the empirical Hazen-Williams formula ($C = 140$) and the Manning formula ($n = 0.015$) in SI units.

> [!question]- Part 1. Find the head loss $h_{f,\text{HW}}$ in m at 0.18 m$^3$/s by Hazen-Williams.
> **Hint**
>
> $h_f = 10.67 L Q^{1.852} / (C^{1.852} D^{4.87})$.
>
> **Work**
>
> $h_{f,\text{HW}} = \frac{10.67(900)(0.18)^{1.852}}{140^{1.852}(0.350)^{4.87}} = 7.06\text{ m}$.
>
> **Answer:** $h_f,HW = 7.062$ m

> [!question]- Part 2. Find the flow rate $Q_{\max}$ in m$^3$/s if the Hazen-Williams head loss is limited to 12 m.
> **Hint**
>
> Invert Hazen-Williams: $Q = [h_f C^{1.852} D^{4.87} / (10.67 L)]^{1/1.852}$.
>
> **Work**
>
> $Q_{\max} = \left[\frac{(12)(140)^{1.852}(0.350)^{4.87}}{10.67(900)}\right]^{1/1.852} = 0.240\text{ m}^3\text{/s}$.
>
> **Answer:** $Q_max = 0.2397$ m^3/s

> [!question]- Part 3. Find the Manning head loss $h_{f,\text{M}}$ in m at the original flow 0.18 m$^3$/s.
> **Hint**
>
> $h_f = 10.29 n^2 Q^2 L / D^{16/3}$.
>
> **Work**
>
> $h_{f,\text{M}} = \frac{10.29(0.015)^2(0.18)^2(900)}{(0.350)^{16/3}} = 18.24\text{ m}$.
>
> **Answer:** $h_f,M = 18.24$ m

### PF1P4

Air at 20 deg C ($\rho = 1.2$ kg/m$^3$, $\mu = 1.81\times 10^{-5}$ Pa$\cdot$s) moves at 14.0 m/s through a 0.55 m by 0.35 m rectangular galvanized sheet-metal duct ($\varepsilon = 0.150$ mm) of length 40 m.

> [!question]- Part 1. Find the hydraulic diameter $D_h$ in m and the volume flow rate $Q$ in m$^3$/s.
> **Hint**
>
> $D_h = 4A/P = 2ab/(a+b)$ and $Q = abV$.
>
> **Work**
>
> $D_h = \frac{2(0.55)(0.35)}{0.55 + 0.35} = 0.4278\text{ m}$, $Q = (0.55)(0.35)(14.0) = 2.695\text{ m}^3\text{/s}$.
>
> **Answer:** $D_h = 0.4278$ m; $Q = 2.695$ m^3/s

> [!question]- Part 2. Find the Colebrook friction factor $f$ and the pressure drop $\Delta p$ in Pa.
> **Hint**
>
> $Re = \rho V D_h/\mu$, $\varepsilon/D_h$, iterate Colebrook, then $\Delta p = f(L/D_h)(\rho V^2/2)$.
>
> **Work**
>
> $Re = 397,053$, $\varepsilon/D_h = 0.000351$, Colebrook gives $f = 0.01692$, $\Delta p = (0.01692)\frac{40}{0.4278}\frac{1.2(14.0)^2}{2} = 186.1\text{ Pa}$.
>
> **Answer:** $f = 0.01692$; $Delta p = 186.1$ Pa

### PF1P5

Water ($\rho = 1000$ kg/m$^3$) flows at 3.0 m/s in a horizontal 150 mm pipe that enters a 250 mm pipe through a sudden enlargement. Upstream in the 150 mm pipe sits an elbow with $K = 1.5$ where the Darcy friction factor is $f = 0.0220$.

> [!question]- Part 1. Find the downstream velocity $V_2$ in m/s and the Borda-Carnot head loss $h_m$ in m.
> **Hint**
>
> $V_2 = V_1(D_1/D_2)^2$ and $h_m = (V_1 - V_2)^2/(2g)$.
>
> **Work**
>
> $V_2 = (3.0)(150/250)^2 = 1.08\text{ m/s}$, $h_m = \frac{(3.0 - 1.08)^2}{2(9.81)} = 0.188\text{ m}$.
>
> **Answer:** $V_2 = 1.080$ m/s; $h_m = 0.1879$ m

> [!question]- Part 2. Find the actual static pressure rise $\Delta p_{\text{act}}$ in kPa across the sudden enlargement.
> **Hint**
>
> $\Delta p_{\text{act}} = \frac{1}{2}\rho(V_1^2 - V_2^2) - \rho g h_m$.
>
> **Work**
>
> $\Delta p_{\text{ideal}} = 3.92\text{ kPa}$, $\Delta p_{\text{act}} = 3.92 - 9.81(0.188) = 2.07\text{ kPa}$.
>
> **Answer:** $Delta p_act = 2.074$ kPa

> [!question]- Part 3. Find the equivalent length $L_e$ in m of the upstream elbow in the 150 mm pipe.
> **Hint**
>
> $L_e = K D_1 / f$.
>
> **Work**
>
> $L_e = \frac{(1.5)(0.150)}{0.0220} = 10.23\text{ m}$.
>
> **Answer:** $L_e = 10.23$ m

### PF1P6

Two open reservoirs differ in water surface elevation by 8 m and are joined by 160 m of 100 mm steel pipe ($\varepsilon = 0.045$ mm). Fittings include a sharp-edged entrance ($K = 0.5$), 4 elbows ($K = 0.5$ each), a fully open gate valve ($K = 0.2$), and a submerged exit ($K = 1.0$). Water is at 20 deg C ($\nu = 1.004\times 10^{-6}$ m$^2$/s).

> [!question]- Part 1. Find the total minor loss coefficient $\sum K$ and the converged pipe velocity $V$ in m/s.
> **Hint**
>
> $H = (fL/D + \sum K)(V^2/2g)$; guess $f = 0.02$, solve for $V$ and $Re$, and update $f$ with Colebrook.
>
> **Work**
>
> $\sum K = 0.5 + 4(0.5) + 0.2 + 1.0 = 3.70$; iterating Colebrook converges at $f = 0.01842$, $V = 2.18\text{ m/s}$.
>
> **Answer:** $sum K = 3.700$; $V = 2.175$ m/s

> [!question]- Part 2. Find the volume flow rate $Q$ in L/s and the total minor head loss $\sum h_m$ in m.
> **Hint**
>
> $Q = V(\pi D^2/4)$ and $\sum h_m = (\sum K)(V^2/2g)$.
>
> **Work**
>
> $Q = (2.175)\frac{\pi(0.100)^2}{4}(1000) = 17.1\text{ L/s}$, $\sum h_m = (3.70)\frac{2.175^2}{2(9.81)} = 0.89\text{ m}$.
>
> **Answer:** $Q = 17.08$ L/s; $sum h_m = 0.8923$ m

### PF1P7

A total flow of 120 L/s enters node A and leaves node C through a single loop with $f = 0.025$ in all pipes. Clockwise path A-B-C has pipe 1 (400 m, 200 mm) and pipe 2 (500 m, 150 mm); counterclockwise path A-D-C has pipe 3 (400 m, 150 mm) and pipe 4 (800 m, 200 mm). Start Hardy Cross with 78.0 L/s along A-B-C and 42.0 L/s along A-D-C.

> [!question]- Part 1. Find the signed clockwise loop head imbalance $\sum rQ|Q|$ in m and the first-iteration Hardy Cross correction $\Delta Q$ in L/s.
> **Hint**
>
> $r = 8fL/(\pi^2 g D^5)$; clockwise positive, counterclockwise negative; $\Delta Q = -\sum rQ|Q| / (2\sum r|Q|)$.
>
> **Work**
>
> $r_{\text{ABC}} = 16,183.2$, $r_{\text{ADC}} = 16,045.1\text{ s}^2/\text{m}^5$; $\sum rQ|Q| = 70.16\text{ m}$, $2\sum r|Q| = 3,872.4$, $\Delta Q = -18.12\text{ L/s}$.
>
> **Answer:** $sum h_f = 70.16$ m; $Delta Q = -18.12$ L/s

> [!question]- Part 2. Find the updated flow in path A-B-C after Iteration 1 (in L/s) and the exact balanced head loss from A to C (in m).
> **Hint**
>
> $Q_{\text{ABC,1}} = Q_{\text{ABC,0}} + \Delta Q$; exact balance satisfies $r_{\text{ABC}} Q_1^2 = r_{\text{ADC}} (Q_{\text{tot}} - Q_1)^2$.
>
> **Work**
>
> $Q_{\text{ABC,1}} = 78.0 + (-18.12) = 59.88\text{ L/s}$; exact balanced $h_{f,\text{AC}} = 58.0\text{ m}$.
>
> **Answer:** $Q_ABC,1 = 59.88$ L/s; $h_f,AC = 58.01$ m

### PF1P8

A pump lifts water at 20 deg C ($\gamma = 9.81$ kN/m$^3$, $\nu = 1.004\times 10^{-6}$ m$^2$/s) at 55 L/s between two open reservoirs differing in elevation by 50 m through 1600 m of 250 mm steel pipe ($\varepsilon = 0.046$ mm). Total minor loss coefficient is $\sum K = 6.5$, pump efficiency is 70%, and motor efficiency is 94%.

> [!question]- Part 1. Find the Colebrook friction factor $f$ and the required total dynamic head $H_p$ in m.
> **Hint**
>
> $H_p = \Delta z + (fL/D + \sum K)(V^2/2g)$.
>
> **Work**
>
> $V = 1.120\text{ m/s}$, $Re = 278,997$, $f = 0.01627$; $h_f = 6.66\text{ m}$, $\sum h_m = 0.42\text{ m}$, $H_p = 50 + 6.66 + 0.42 = 57.08\text{ m}$.
>
> **Answer:** $f = 0.01627$; $H_p = 57.08$ m

> [!question]- Part 2. Find the hydraulic power $P_{\text{hyd}}$ in kW, shaft power $P_{\text{shaft}}$ in hp ($1\text{ hp} = 0.746\text{ kW}$), and motor input power $P_{\text{motor}}$ in kW.
> **Hint**
>
> $P_{\text{hyd}} = \gamma Q H_p$, $P_{\text{shaft}} = P_{\text{hyd}}/\eta_p$, $P_{\text{motor}} = P_{\text{shaft}}/\eta_m$.
>
> **Work**
>
> $P_{\text{hyd}} = 9.81(0.055)(57.08) = 30.80\text{ kW}$, $P_{\text{shaft}} = \frac{30.80}{70/100} = 44.00\text{ kW} = 59.0\text{ hp}$, $P_{\text{motor}} = \frac{44.00}{94/100} = 46.80\text{ kW}$.
>
> **Answer:** $P_hyd = 30.80$ kW; $P_shaft = 58.98$ hp; $P_motor = 46.80$ kW


## Terms

> [!question]- PF1T1. Reynolds number ($Re$) and critical (transitional) zone
> Dimensionless ratio of inertial forces to viscous forces in a flow ($Re = VD/\nu$). Between $Re \approx 2000$ (or 2300) and 4000 lies the transitional zone where turbulence occurs intermittently and $f$ is unpredictable.

> [!question]- PF1T2. Hydrodynamic entrance length ($L_e$)
> Distance from a pipe inlet to where wall boundary layers merge and the velocity profile becomes fully developed (within 1 to 2% of centerline speed). Wall shear and pressure gradient are steeper inside the entrance region.

> [!question]- PF1T3. Hagen-Poiseuille flow
> Steady, incompressible, fully developed laminar flow in a circular pipe. It has a parabolic velocity profile ($V = u_{\max}/2$), head loss proportional to $V$ (not $V^2$), and $f = 64/Re$ independent of wall roughness.

> [!question]- PF1T4. Darcy (Moody) friction factor ($f$) vs. Fanning friction factor ($f_F$)
> Darcy $f$ appears in $h_f = f(L/D)(V^2/2g)$ and ranges from 0.008 to 0.1 in turbulent flow. Fanning $f_F = f/4 = \tau_w / (\tfrac{1}{2}\rho V^2)$ ranges from 0.002 to 0.025 and requires a factor of 4 in the head-loss equation.

> [!question]- PF1T5. Relative roughness ($\varepsilon/D$) and fully rough flow
> Ratio of mean wall-projection height $\varepsilon$ to pipe inside diameter $D$. In fully rough (fully turbulent) flow at high $Re$, roughness pokes completely through the viscous sublayer and $f$ depends on $\varepsilon/D$ alone.

> [!question]- PF1T6. Hydraulic gradient ($S$), EGL, and HGL
> Hydraulic gradient $S = h_f/L$ is the slope of the hydraulic grade line (HGL, $z + p/\gamma$) in a uniform pipe. The energy grade line (EGL, $z + p/\gamma + V^2/2g$) lies parallel above the HGL by the velocity head $V^2/2g$.

> [!question]- PF1T7. Hydraulic radius ($R_h$) and hydraulic diameter ($D_h$)
> $R_h = A/P_{\text{wetted}}$ and $D_h = 4R_h = 4A/P_{\text{wetted}}$, where $P_{\text{wetted}}$ counts only solid walls in contact with fluid (excluding any free liquid surface).

> [!question]- PF1T8. Minor losses and equivalent length ($L_e$)
> Minor losses are concentrated head losses ($h_m = K V^2/2g$) at entrances, exits, bends, valves, and area changes. Equivalent length $L_e = KD/f$ is the straight pipe length that produces the same head loss as a fitting.

> [!question]- PF1T9. Piezometric head at a junction ($h_J$) and Hardy Cross method
> $h_J = z_J + p_J/\gamma$ is the single HGL elevation shared by all pipes meeting at a junction. The Hardy Cross method iteratively adjusts loop flows until $\sum Q = 0$ at every node and $\sum h_f = 0$ around every closed loop.

> [!question]- PF1T10. Total dynamic head ($H_p$), system curve, and operating point
> $H_p$ is the total head a pump must supply (static lift plus pressure-head rise plus friction and minor losses). The system curve plots required head $H_{\text{sys}}(Q)$ vs. $Q$; where it intersects the pump head curve is the operating point.


## Theory check

> [!question]- PF1C1. If pipe diameter $D$ is doubled at the same volume flow rate $Q$, by what factor does head loss (or $\Delta p$) change in laminar flow vs. turbulent flow with fixed $f$?
> Laminar flow scales as $\Delta p \propto Q/D^4$, so doubling $D$ cuts $\Delta p$ to $1/16$. Turbulent flow with fixed $f$ scales as $h_f \propto Q^2/D^5$, so doubling $D$ cuts $h_f$ to $1/32$ (and slightly more as $f$ drops).

> [!question]- PF1C2. Why does wall roughness have zero effect on $f$ in laminar flow yet control $f$ completely at very high turbulent $Re$?
> In laminar flow, viscosity keeps fluid in smooth layers that glide over wall projections. In turbulent flow, a thin viscous sublayer shields the wall at low $Re$, but as $Re$ grows the sublayer thins until projections protrude and form drag dominates, making $f$ depend only on $\varepsilon/D$.

> [!question]- PF1C3. A turbulent water-pipe problem gives $f = 0.0045$, and plugging it into $h_f = f(L/D)(V^2/2g)$ yields an unusually small loss. What is the trap?
> The given value is a Fanning friction factor ($f_F = f/4$), not Darcy. Multiply by 4 to get the Darcy value $f = 0.018$, which sits in the normal turbulent range of 0.008 to 0.1.

> [!question]- PF1C4. When do minor losses exceed major friction losses, and what default $K$ values apply to unstated sharp entrances and submerged exits?
> Minor losses dominate in short piping runs with many fittings whenever $\sum K > fL/D$. On the board, an unstated sharp-edged entrance takes $K = 0.5$ and a submerged pipe exit into a tank or atmosphere takes $K = 1.0$.

> [!question]- PF1C5. How does the hydraulic radius $R_h$ of a circular pipe flowing exactly half full compare to the same pipe flowing completely full?
> They are identical: $R_h = D/4$. Both the flow area $A$ and the wetted perimeter $P_{\text{wetted}}$ are halved because the free water surface carries no wall shear and is excluded from $P_{\text{wetted}}$.

> [!question]- PF1C6. Two parallel pipes have the same diameter and equal $f$, but pipe 1 is half as long as pipe 2. Which takes more flow, and what fraction does it carry?
> Because parallel branches share $h_f$ and $Q \propto 1/\sqrt{L}$, the shorter pipe takes more flow: $Q_1/Q_2 = \sqrt{2} = 1.414$, so the shorter branch carries $1.414 / (1 + 1.414) = 58.6\%$ of total flow.

> [!question]- PF1C7. In a three-reservoir problem (A highest, B middle, C lowest), how do you quickly determine whether reservoir B receives water or supplies water?
> Set a test junction head $h_J = z_B$ so $Q_B = 0$ and compare $Q_A$ (inflow from A) against $Q_C$ (outflow to C). If $Q_A > Q_C$, excess inflow forces $h_J > z_B$ and B fills; if $Q_A < Q_C$, $h_J < z_B$ and B feeds the junction.

> [!question]- PF1C8. What happens to a pump's operating point (flow $Q$ and head $H$) when a throttling gate valve in the discharge line is partially closed?
> Closing the valve raises $\sum K$, which steepens the system curve. Its intersection with the falling pump curve shifts left to a lower flow rate $Q$ and a higher pump head $H$, with the valve dissipating the extra head as loss.
