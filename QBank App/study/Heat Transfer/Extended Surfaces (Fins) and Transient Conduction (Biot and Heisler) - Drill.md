---
type: drill-set
generated: drill_to_md
drill: ht-extended-surfaces-fins-and
area: Power and Industrial Plant Engineering (PIPE)
subject: Heat Transfer
semester: 3rd Year - 1st Semester
topic: "Extended Surfaces (Fins) and Transient Conduction (Biot and Heisler)"
companion: "[[Extended Surfaces (Fins) and Transient Conduction (Biot and Heisler) - Reviewer]]"
tags:
  - drill
---
# Extended Surfaces (Fins) and Transient Conduction (Biot and Heisler) - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Extended Surfaces (Fins) and Transient Conduction (Biot and Heisler) - Reviewer]].

## Formulas from memory

> [!question]- FTHF1. One-dimensional steady fin differential equation and fin parameter $m$ for constant cross-section $A_c$ and perimeter $p$
> $$\frac{d^2\theta}{dx^2} - m^2\theta = 0, \qquad m = \sqrt{\frac{hp}{k A_c}}$$ where $\theta(x) = T(x) - T_\infty$ (${}^\circ\text{C}$ or $\text{K}$) and $m$ has units of $\text{m}^{-1}$.

> [!question]- FTHF2. Fin parameter $m$ and corrected fin length $L_c$ for a thin rectangular plate fin ($w \gg t$) and a circular pin fin (diameter $D$)
> General: $L_c = L + A_c/p$. Plate fin: $$m = \sqrt{\frac{2h}{kt}}, \quad L_c = L + \frac{t}{2}$$ Pin fin: $$m = \sqrt{\frac{4h}{kD}}, \quad L_c = L + \frac{D}{4}$$ with $L, t, D$ in m.

> [!question]- FTHF3. Temperature profile $\theta(x)/\theta_b$ and heat transfer rate $\dot{Q}_{\text{fin}}$ for an infinitely long fin ($mL \ge 5$) and an adiabatic or corrected-tip fin
> With $M = \sqrt{hpkA_c}\,(T_b - T_\infty) = kA_c m\theta_b$: Long fin: $\theta/\theta_b = e^{-mx}$, $\dot{Q}_{\text{fin}} = M$. Adiabatic / corrected tip: $$\frac{\theta(x)}{\theta_b} = \frac{\cosh[m(L_c - x)]}{\cosh(mL_c)}, \qquad \dot{Q}_{\text{fin}} = M\tanh(mL_c)$$

> [!question]- FTHF4. Exact heat transfer rate $\dot{Q}_{\text{fin}}$ for (a) a convective-tip fin and (b) a specified tip temperature $\theta_L = T_L - T_\infty$
> Convective tip: $$\dot{Q}_{\text{fin}} = M\,\frac{\sinh(mL) + (h/mk)\cosh(mL)}{\cosh(mL) + (h/mk)\sinh(mL)}$$ Specified tip: $$\dot{Q}_{\text{fin}} = M\,\frac{\cosh(mL) - \theta_L/\theta_b}{\sinh(mL)}$$

> [!question]- FTHF5. General definition of fin efficiency $\eta_{\text{fin}}$ and its closed form for a uniform cross-section fin
> $$\eta_{\text{fin}} = \frac{\dot{Q}_{\text{fin}}}{h A_{\text{fin}}(T_b - T_\infty)} = \frac{\tanh(mL_c)}{mL_c}\text{ (uniform }A_c\text{)}$$ Dimensionless, with $0 < \eta_{\text{fin}} \le 1$.

> [!question]- FTHF6. Fin effectiveness $\varepsilon_{\text{fin}}$ in terms of $\dot{Q}_{\text{fin}}$, in terms of $\eta_{\text{fin}}$, and for an infinitely long fin
> $$\varepsilon_{\text{fin}} = \frac{\dot{Q}_{\text{fin}}}{h A_b(T_b - T_\infty)} = \frac{A_{\text{fin}}}{A_b}\eta_{\text{fin}}, \qquad \varepsilon_{\text{fin,long}} = \sqrt{\frac{kp}{h A_c}}$$ where $A_b$ is the bare base area.

> [!question]- FTHF7. Overall surface efficiency $\eta_o$ and equivalent thermal resistance $R_{t,o}$ of a finned array
> $$\eta_o = 1 - \frac{A_{\text{fin,total}}}{A_{\text{total}}}(1 - \eta_{\text{fin}}), \qquad R_{t,o} = \frac{1}{\eta_o h A_{\text{total}}}$$ with $\dot{Q}_{\text{total}} = \eta_o h A_{\text{total}}(T_b - T_\infty)$ in W and $R_{t,o}$ in K/W.

> [!question]- FTHF8. Thermal diffusivity $\alpha$ and the transient heat diffusion equation without heat generation
> $$\nabla^2 T = \frac{1}{\alpha}\frac{\partial T}{\partial t}, \qquad \alpha = \frac{k}{\rho c_p}$$ with $\alpha$ in $\text{m}^2/\text{s}$, $k$ in $\text{W/(m}\cdot\text{K)}$, $\rho$ in $\text{kg/m}^3$, and $c_p$ in $\text{J/(kg}\cdot\text{K)}$.

> [!question]- FTHF9. Biot number $\text{Bi}$ for lumped capacitance and characteristic length $L_c = V/A_s$ for a plane wall ($2L$), long cylinder ($r_0$), sphere ($r_0$), and cube ($a$)
> $$\text{Bi} = \frac{h L_c}{k_{\text{solid}}} \le 0.1, \qquad L_c = \frac{V}{A_s}$$ Plane wall: $L_c = L$; long cylinder: $L_c = r_0/2 = D/4$; sphere: $L_c = r_0/3 = D/6$; cube: $L_c = a/6$.

> [!question]- FTHF10. Lumped-capacitance temperature response, decay constant $b$, thermal time constant $\tau$, and cumulative heat transfer $Q(t)$
> $$\frac{T(t) - T_\infty}{T_i - T_\infty} = e^{-bt} = e^{-t/\tau}, \qquad b = \frac{h A_s}{\rho V c_p} = \frac{h}{\rho c_p L_c}, \qquad \tau = \frac{1}{b} = R_{\text{conv}} C_{\text{th}}$$ $$Q(t) = m c_p [T(t) - T_i] = Q_{\max}(1 - e^{-bt})$$

> [!question]- FTHF11. Fourier number $\text{Fo}$ and one-term transient solution ($\text{Fo} > 0.2$) for centerline temperature $\theta_0$, off-center ratio, and $Q/Q_{\max}$
> $$\text{Fo} = \frac{\alpha t}{L^2}\text{ (wall) or }\frac{\alpha t}{r_0^2}\text{ (cyl/sph)}, \qquad \theta_0 = A_1 e^{-\lambda_1^2 \text{Fo}}$$ Multiply $\theta_0$ by $\cos(\lambda_1 x/L)$ (wall), $J_0(\lambda_1 r/r_0)$ (cyl), or $\sin(\lambda_1 r/r_0)/(\lambda_1 r/r_0)$ (sphere), with $\lambda_1$ in radians. Wall $Q/Q_{\max} = 1 - \theta_0(\sin\lambda_1)/\lambda_1$; cylinder $1 - 2\theta_0 J_1(\lambda_1)/\lambda_1$.

> [!question]- FTHF12. Semi-infinite solid constant-$T_s$ solution with surface heat flux $q''_s(t)$, plus 2-D product superposition for $\theta_{\text{2D}}$ and $(Q/Q_{\max})_{\text{2D}}$
> Semi-infinite: $$\frac{T(x,t) - T_s}{T_i - T_s} = \text{erf}\!\left(\frac{x}{2\sqrt{\alpha t}}\right), \qquad q''_s(t) = \frac{k(T_s - T_i)}{\sqrt{\pi \alpha t}}$$ 2-D product: $$\theta_{\text{2D}} = \theta_1 \theta_2, \qquad \left(\frac{Q}{Q_{\max}}\right)_{\text{2D}} = \left(\frac{Q}{Q_{\max}}\right)_1 + \left(\frac{Q}{Q_{\max}}\right)_2\left[1 - \left(\frac{Q}{Q_{\max}}\right)_1\right]$$


## Problems with fresh numbers

### FTHP1

A straight rectangular metal fin ($k = 385\text{ W/(m}\cdot{}^\circ\text{C)}$) of thickness $t = 3.0\text{ mm}$ and length $L = 5.0\text{ cm}$ protrudes from a wall held at $T_b = 170^\circ\text{C}$ into air at $T_\infty = 40^\circ\text{C}$ with $h = 25\text{ W/(m}^2\cdot{}^\circ\text{C)}$. Use the corrected-length method for a unit fin depth ($w = 1.0\text{ m}$, $w \gg t$).

> [!question]- Part 1. Find the corrected fin length $L_c$ in m and the fin parameter $m$ in $\text{m}^{-1}$.
> **Hint**
>
> $L_c = L + t/2$ and $m = \sqrt{2h/(kt)}$ with $L$ and $t$ in meters.
>
> **Work**
>
> $L_c = 0.0500 + 0.0030/2 = 0.0515\text{ m}$; $m = \sqrt{2(25)/((385)(0.0030))} = 6.580\text{ m}^{-1}$
>
> **Answer:** $Lc = 0.05150$ m; $m = 6.580$ m^-1

> [!question]- Part 2. Find the steady heat loss per meter of fin depth $\dot{Q}_{\text{fin}}$ in W/m and the fin efficiency $\eta_{\text{fin}}$ in %.
> **Hint**
>
> $M = k A_c m (T_b - T_\infty)$, $\dot{Q}_{\text{fin}} = M\tanh(mL_c)$, and $\eta_{\text{fin}} = \tanh(mL_c)/(mL_c)$.
>
> **Work**
>
> $mL_c = 0.3388$, $M = 987.91\text{ W/m}$, $\dot{Q}_{\text{fin}} = 987.91 \times 0.32645 = 322.5\text{ W/m}$, $\eta_{\text{fin}} = 96.3\%$
>
> **Answer:** $Q_fin = 322.5$ W/m; $eta_fin = 96.34$ %

### FTHP2

A steam pipe of outer diameter $D_1 = 2.5\text{ cm}$ has wall temperature $T_b = 130^\circ\text{C}$ in air at $T_\infty = 30^\circ\text{C}$ ($h = 40\text{ W/(m}^2\cdot{}^\circ\text{C)}$). Circular annular fins of outer diameter $D_2 = 5.5\text{ cm}$ and thickness $t = 2.5\text{ mm}$ are mounted with clear spacing $S = 5.0\text{ mm}$ ($n = 133.3\text{ fins/m}$). From the annular fin chart, $\eta_{\text{fin}} = 0.87$.

> [!question]- Part 1. Find the bare-pipe heat loss $\dot{Q}_{\text{no fin}}$ and the total finned-pipe heat loss $\dot{Q}_{\text{total}}$ per meter of pipe in W/m.
> **Hint**
>
> $A_{\text{fin}} = 2\pi(r_{2c}^2 - r_1^2)$ with $r_{2c} = r_2 + t/2$, $A_{\text{unfin}} = \pi D_1 S$, and $\dot{Q}_{\text{total}} = n(\dot{Q}_{\text{fin}} + \dot{Q}_{\text{unfin}})$.
>
> **Work**
>
> $\dot{Q}_{\text{no fin}} = 40(\pi)(0.025)(130 - 30) = 314.2\text{ W/m}$; $\dot{Q}_{\text{fin}} = 14.66\text{ W}$, $\dot{Q}_{\text{unfin}} = 1.57\text{ W}$, $\dot{Q}_{\text{total}} = 133.3(14.66 + 1.57) = 2,163.7\text{ W/m}$
>
> **Answer:** $Q_no_fin = 314.2$ W/m; $Q_total = 2,163.7$ W/m

> [!question]- Part 2. Find the heat-transfer increase $\Delta\dot{Q}$ in W/m and the overall finned-tube effectiveness $\varepsilon_{\text{fin,overall}}$.
> **Hint**
>
> $\Delta\dot{Q} = \dot{Q}_{\text{total}} - \dot{Q}_{\text{no fin}}$ and $\varepsilon_{\text{fin,overall}} = \dot{Q}_{\text{total}} / \dot{Q}_{\text{no fin}}$.
>
> **Work**
>
> $\Delta\dot{Q} = 2,163.7 - 314.2 = 1,849.5\text{ W/m}$; $\varepsilon_{\text{fin,overall}} = 2,163.7/314.2 = 6.89$
>
> **Answer:** $dQ_increase = 1,849.5$ W/m; $eps_overall = 6.887$

### FTHP3

A spherical thermocouple junction of diameter $D = 2.8\text{ mm}$ ($k = 80\text{ W/(m}\cdot{}^\circ\text{C)}$, $\rho = 8200\text{ kg/m}^3$, $c_p = 380\text{ J/(kg}\cdot{}^\circ\text{C)}$) measures a gas stream with convection coefficient $h = 340\text{ W/(m}^2\cdot{}^\circ\text{C)}$.

> [!question]- Part 1. Find the Biot number $\text{Bi}$ (confirming $\text{Bi} \le 0.1$) and the thermal time constant $\tau$ in s.
> **Hint**
>
> For a sphere, $L_c = D/6$, $\text{Bi} = hL_c/k$, and $\tau = \rho c_p L_c / h$.
>
> **Work**
>
> $L_c = 0.00280/6 = 0.000467\text{ m}$; $\text{Bi} = (340)(0.000467)/80 = 0.00198$; $\tau = (8200)(380)(0.000467)/340 = 4.28\text{ s}$
>
> **Answer:** $Bi = 0.001983$; $tau = 4.277$ s

> [!question]- Part 2. Determine the time $t$ in s required for the thermocouple to register $98\%$ of the initial temperature difference.
> **Hint**
>
> Reaching $98\%$ leaves $\theta/\theta_i = 0.02$ remaining, so $t = -\tau\ln(0.02)$.
>
> **Work**
>
> $t = -(4.277)\ln(0.02) = 16.73\text{ s}$
>
> **Answer:** $t = 16.73$ s

### FTHP4

A solid metal sphere of diameter $D = 2.5\text{ cm}$ ($k = 110\text{ W/(m}\cdot{}^\circ\text{C)}$, $\rho = 2700\text{ kg/m}^3$, $c_p = 900\text{ J/(kg}\cdot{}^\circ\text{C)}$) initially at $T_i = 500^\circ\text{C}$ is suddenly placed in an air stream at $T_\infty = 120^\circ\text{C}$ with $h = 20\text{ W/(m}^2\cdot{}^\circ\text{C)}$.

> [!question]- Part 1. Verify lumped capacitance ($\text{Bi} \le 0.1$) and find the cooling time $t$ in minutes required to reach $T = 180^\circ\text{C}$.
> **Hint**
>
> $L_c = r_0/3$, $b = h/(\rho c_p L_c)$ with $c_p$ in $\text{J/(kg}\cdot{}^\circ\text{C)}$, and $t = -(1/b)\ln[(T - T_\infty)/(T_i - T_\infty)]$.
>
> **Work**
>
> $\text{Bi} = 0.00076 \le 0.1$; $b = 0.001975\text{ s}^{-1}$; $\theta = (180 - 120)/(500 - 120) = 0.15789$; $t = 934.4\text{ s} = 15.6\text{ min}$
>
> **Answer:** $t = 15.57$ min

> [!question]- Part 2. Calculate the total heat removed $Q$ in kJ during this cooling period.
> **Hint**
>
> $m = \rho (4/3)\pi r_0^3$ and $Q = m c_p (T_i - T)$ (converting J to kJ).
>
> **Work**
>
> $m = 0.0221\text{ kg}$; $Q = (0.0221)(900/1000)(500 - 180) = 6.36\text{ kJ}$
>
> **Answer:** $Q = 6.362$ kJ

### FTHP5

Large metal plates of total thickness $2L = 9.0\text{ cm}$ ($\alpha = 12.0 \times 10^{-6}\text{ m}^2/\text{s}$) initially at $T_i = 15^\circ\text{C}$ pass through an oven at $T_\infty = 550^\circ\text{C}$ for $t = 12\text{ min}$ (heated symmetrically from both sides). For the plate's Biot number, the exact one-term plane-wall constants are $\lambda_1 = 0.3111\text{ rad}$ and $A_1 = 1.0161$.

> [!question]- Part 1. Find the Fourier number $\text{Fo}$ (using half-thickness $L$) and the midplane temperature $T_0$ in ${}^\circ\text{C}$.
> **Hint**
>
> $L = (2L)/2$, $\text{Fo} = \alpha t / L^2$, $\theta_0 = A_1 e^{-\lambda_1^2 \text{Fo}}$, and $T_0 = T_\infty + \theta_0 (T_i - T_\infty)$.
>
> **Work**
>
> $L = 0.045\text{ m}$; $\text{Fo} = 4.27$; $\theta_0 = 1.0161 e^{-(0.3111)^2(4.27)} = 0.6724$; $T_0 = 550 + 0.6724(15 - 550) = 190.3^\circ\text{C}$
>
> **Answer:** $Fo = 4.267$; $T0 = 190.3$ °C

> [!question]- Part 2. Find the surface temperature $T_s$ at $x/L = 1$ in ${}^\circ\text{C}$ (use radians for $\cos\lambda_1$).
> **Hint**
>
> $\theta_s = \theta_0 \cos(\lambda_1)$ with $\lambda_1$ in radians, then $T_s = T_\infty + \theta_s (T_i - T_\infty)$.
>
> **Work**
>
> $\theta_s = (0.6724)\cos(0.3111\text{ rad}) = 0.6401$; $T_s = 550 + 0.6401(15 - 550) = 207.6^\circ\text{C}$
>
> **Answer:** $Ts = 207.6$ °C

### FTHP6

A long cylindrical stainless-steel shaft ($D = 28\text{ cm}$, $\rho = 7800\text{ kg/m}^3$, $c_p = 477\text{ J/(kg}\cdot{}^\circ\text{C)}$, $\alpha = 4.50 \times 10^{-6}\text{ m}^2/\text{s}$) leaves a furnace at $T_i = 500^\circ\text{C}$ and cools in a chamber at $T_\infty = 250^\circ\text{C}$ for $t = 50\text{ min}$. For the shaft's Biot number ($\text{Bi} = hr_0/k$), the one-term cylinder constants are $\lambda_1 = 0.9706\text{ rad}$, $A_1 = 1.1218$, $J_0(\lambda_1) = 0.7780$, and $J_1(\lambda_1) = 0.4304$.

> [!question]- Part 1. Find the centerline temperature $T_0$ and outer surface temperature $T_s$ in ${}^\circ\text{C}$.
> **Hint**
>
> $\text{Fo} = \alpha t / r_0^2$, $\theta_0 = A_1 e^{-\lambda_1^2 \text{Fo}}$, and $\theta_s = \theta_0 J_0(\lambda_1)$.
>
> **Work**
>
> $\text{Fo} = 0.6888$, $\theta_0 = 0.5863$; $T_0 = 250 + 0.5863(500 - 250) = 396.6^\circ\text{C}$; $T_s = 250 + (0.5863)(0.7780)(500 - 250) = 364.0^\circ\text{C}$
>
> **Answer:** $T0 = 396.6$ °C; $Ts = 364.0$ °C

> [!question]- Part 2. Find the total heat removed per meter of shaft length $Q$ in MJ/m.
> **Hint**
>
> $Q_{\max} = \rho(\pi r_0^2) c_p (T_i - T_\infty)$ and $Q/Q_{\max} = 1 - 2\theta_0 J_1(\lambda_1)/\lambda_1$.
>
> **Work**
>
> $Q_{\max} = 57.274\text{ MJ/m}$, $Q/Q_{\max} = 0.4801$, $Q = 27.50\text{ MJ/m}$
>
> **Answer:** $Q = 27.50$ MJ/m

### FTHP7

Soil initially at a uniform temperature $T_i = 12^\circ\text{C}$ ($k = 0.60\text{ W/(m}\cdot{}^\circ\text{C)}$, $\alpha = 0.12 \times 10^{-6}\text{ m}^2/\text{s}$) is held at a constant surface temperature $T_s = -4.6^\circ\text{C}$ for $70\text{ days}$. To keep buried water pipes at or above $0^\circ\text{C}$, $\text{erfc}(\eta) = (0 - T_i)/(T_s - T_i) = 0.7237$, which gives $\eta = 0.2500$ from the error-function table.

> [!question]- Part 1. Find the minimum burial depth $x$ in m to prevent freezing.
> **Hint**
>
> Convert days to seconds ($t = 86{,}400 \times \text{days}$) and solve $x = 2\eta\sqrt{\alpha t}$.
>
> **Work**
>
> $t = 70 \times 86{,}400 = 6,048,000\text{ s}$; $x = 2(0.2500)\sqrt{(0.12 \times 10^{-6})(6,048,000)} = 0.426\text{ m}$
>
> **Answer:** $x = 0.4260$ m

> [!question]- Part 2. Find the ground-surface heat flux $q''_s$ in $\text{W/m}^2$ at $t = 70\text{ days}$ (include the minus sign for heat leaving the soil).
> **Hint**
>
> $q''_s(t) = k(T_s - T_i) / \sqrt{\pi \alpha t}$.
>
> **Work**
>
> $q''_s = (0.60)(-4.6 - 12) / \sqrt{\pi (0.12 \times 10^{-6})(6,048,000)} = -6.59\text{ W/m}^2$
>
> **Answer:** $q''_s = -6.589$ W/m^2

### FTHP8

A short metal cylinder ($D = 12\text{ cm}$, $H = 10\text{ cm}$, $\rho = 8530\text{ kg/m}^3$, $c_p = 380\text{ J/(kg}\cdot{}^\circ\text{C)}$) initially at $T_i = 170^\circ\text{C}$ cools in air at $T_\infty = 35^\circ\text{C}$. At time $t$, the 1-D plane-wall solution ($2L = H$) gives $\theta_{\text{wall}}(0,t) = 0.55$, $\theta_{\text{wall}}(L,t) = 0.5445$, and $(Q/Q_{\max})_w = 0.30$; the 1-D infinite-cylinder solution ($r_0 = D/2$) gives $\theta_{\text{cyl}}(0,t) = 0.60$ and $(Q/Q_{\max})_c = 0.35$.

> [!question]- Part 1. Use product superposition to find the center temperature $T(0,0,t)$ and the top-face center temperature $T(L,0,t)$ in ${}^\circ\text{C}$.
> **Hint**
>
> $\theta_{\text{short}}(0,0,t) = \theta_{\text{wall}}(0,t)\theta_{\text{cyl}}(0,t)$ and $\theta_{\text{short}}(L,0,t) = \theta_{\text{wall}}(L,t)\theta_{\text{cyl}}(0,t)$.
>
> **Work**
>
> $\theta(0,0,t) = (0.55)(0.60) = 0.3300$, $T(0,0,t) = 79.6^\circ\text{C}$; $\theta(L,0,t) = (0.5445)(0.60) = 0.3267$, $T(L,0,t) = 79.1^\circ\text{C}$
>
> **Answer:** $T(0,0,t) = 79.55$ °C; $T(L,0,t) = 79.10$ °C

> [!question]- Part 2. Find the combined heat transfer fraction $(Q/Q_{\max})_{\text{short}}$ and the total heat transferred $Q$ in kJ.
> **Hint**
>
> $(Q/Q_{\max})_{\text{short}} = (Q/Q_{\max})_w + (Q/Q_{\max})_c[1 - (Q/Q_{\max})_w]$ and $Q_{\max} = \rho(\pi r_0^2 H) c_p (T_i - T_\infty)$.
>
> **Work**
>
> $(Q/Q_{\max})_{\text{short}} = 0.30 + 0.35(1 - 0.30) = 0.5450$; $m = 9.647\text{ kg}$, $Q_{\max} = 494.9\text{ kJ}$, $Q = 269.7\text{ kJ}$
>
> **Answer:** $Q/Q_max = 0.5450$; $Q = 269.7$ kJ


## Terms

> [!question]- FTHT1. Extended surface (fin)
> A thin plate, ring, or pin attached to a primary wall to increase exposed surface area $A_s$ and enhance convection into a low-$h$ gas stream.

> [!question]- FTHT2. Excess temperature ($\theta$)
> Local solid temperature above the ambient fluid, $\theta(x) = T(x) - T_\infty$, with base value $\theta_b = T_b - T_\infty$.

> [!question]- FTHT3. Fin parameter ($m$)
> Axial temperature decay constant $m = \sqrt{hp/(kA_c)}$ ($\text{m}^{-1}$); the dimensionless product $mL$ measures how rapidly temperature drops from base to tip.

> [!question]- FTHT4. Corrected fin length ($L_c$)
> Fictitious extended length $L_c = L + A_c/p$ (Harper-Brown approximation) that folds tip convection into the simpler adiabatic-tip formula.

> [!question]- FTHT5. Fin efficiency ($\eta_{\text{fin}}$) versus fin effectiveness ($\varepsilon_{\text{fin}}$)
> Fin efficiency ($0 < \eta_{\text{fin}} \le 1$) compares actual fin heat transfer to an ideal fin uniformly at $T_b$ (dividing by $hA_{\text{fin}}\theta_b$). Fin effectiveness compares fin heat transfer to bare base heat transfer (dividing by $hA_b\theta_b$) and should exceed $2$.

> [!question]- FTHT6. Overall surface efficiency ($\eta_o$)
> Area-weighted efficiency of a complete finned array (all fins plus unfinned bare gaps), giving $R_{t,o} = 1/(\eta_o h A_{\text{total}})$ for series resistance networks.

> [!question]- FTHT7. Thermal diffusivity ($\alpha$)
> Property ratio $\alpha = k/(\rho c_p)$ ($\text{m}^2/\text{s}$) comparing how fast a solid conducts heat relative to how much thermal energy it stores per unit volume.

> [!question]- FTHT8. Biot number ($\text{Bi}$)
> Dimensionless ratio of internal solid conduction resistance to external convection resistance, $\text{Bi} = hL_c/k_{\text{solid}}$. When $\text{Bi} \le 0.1$, internal temperature variation stays under $5\%$ and lumped capacitance applies.

> [!question]- FTHT9. Thermal time constant ($\tau$)
> Characteristic response time $\tau = \rho V c_p / (h A_s) = R_{\text{conv}} C_{\text{th}}$ (s) of a lumped body; at $t = \tau$, the body completes $63.2\%$ of its temperature step.

> [!question]- FTHT10. Fourier number ($\text{Fo}$) and semi-infinite solid
> Fourier number is dimensionless time, $\text{Fo} = \alpha t / L^2$ (wall) or $\alpha t / r_0^2$ (cylinder/sphere). A semi-infinite solid is a body thick enough that a surface thermal disturbance has not yet reached the far face ($\text{Fo} < 0.05$).


## Theory check

> [!question]- FTHC1. Why does the 1-D fin ODE produce hyperbolic functions instead of sines and cosines?
> The ODE is $\theta'' - m^2\theta = 0$, whose characteristic equation $r^2 - m^2 = 0$ has real roots $r = \pm m$, giving $e^{\pm mx}$ or $\cosh(mx), \sinh(mx)$. Physically, oscillating temperatures would require spontaneous heat flow from cooler to warmer zones, violating the Second Law.

> [!question]- FTHC2. When does adding fins actually reduce heat transfer, and what three design rules maximize $\varepsilon_{\text{fin}}$?
> When $\varepsilon_{\text{fin}} < 1$, the fin adds more conduction resistance than convection area and acts as insulation. From $\varepsilon_{\text{fin,long}} = \sqrt{kp/(hA_c)}$, use high-$k$ metals (Al, Cu), thin closely spaced fins (large $p/A_c$), and place fins on the low-$h$ side.

> [!question]- FTHC3. In a liquid-to-gas heat exchanger, which side gets the fins, and what minimum effectiveness justifies adding fins?
> Fins always go on the gas (air) side, where $h$ is low ($10$ to $100\text{ W/(m}^2\cdot\text{K)}$), never on a boiling or condensing liquid side ($h > 5000\text{ W/(m}^2\cdot\text{K)}$). In practice, fins are economically justified when $\varepsilon_{\text{fin}} \ge 2$.

> [!question]- FTHC4. Why is extending a fin beyond $mL \approx 2.65$ (or $mL \ge 5$) usually uneconomical?
> At $mL = 2.65$, $\tanh(2.65) = 0.990$, so extra length adds less than $1\%$ more heat transfer while increasing weight and material cost. By $mL \ge 5$ ($\tanh(5) = 0.99991$), the fin behaves identically to an infinitely long fin.

> [!question]- FTHC5. Both $\text{Bi} = hL_c/k$ and $\text{Nu} = hL_c/k$ look identical. What is the physical difference between them?
> The Biot number uses the solid's thermal conductivity $k_{\text{solid}}$ (comparing internal solid conduction resistance to external convection resistance). The Nusselt number uses the fluid's thermal conductivity $k_{\text{fluid}}$ (comparing convection to pure fluid conduction).

> [!question]- FTHC6. How does the characteristic length change when moving from lumped capacitance to Heisler charts and Table 11-1?
> Lumped capacitance uses $L_c = V/A_s$ ($r_0/2$ for a long cylinder, $r_0/3$ for a sphere). Heisler charts and one-term tables always use the half-thickness $L$ for a plane wall and the full outer radius $r_0$ for a cylinder or sphere, and Heisler curves are indexed by $1/\text{Bi}$.

> [!question]- FTHC7. What percentage of the temperature step is completed at $1\tau$, $3\tau$, and $4.605\tau$, and how does $\tau$ scale with thermocouple diameter $D$?
> A lumped body completes $63.2\%$ at $1\tau$, $95.0\%$ at $3\tau$, and $99.0\%$ at $4.605\tau$ ($e^{-4.605} = 0.01$). Since $\tau = \rho c_p D / (6h)$, $\tau$ is directly proportional to $D$, so halving diameter halves $\tau$ and doubles response speed.

> [!question]- FTHC8. How does penetration time scale with depth in a semi-infinite solid, and why can you not add $(Q/Q_{\max})_1 + (Q/Q_{\max})_2$ directly in 2-D cooling?
> Constant $\eta = x/(2\sqrt{\alpha t})$ implies $t \propto x^2$, so doubling depth takes $4$ times as long and tripling depth takes $9$ times as long. Adding 1-D heat fractions double-counts energy and can exceed $1$; remaining uncooled fractions multiply, giving $Q_1 + Q_2(1 - Q_1)$.
