---
type: reading-pack
area: Power and Industrial Plant Engineering
subject: Heat Transfer
semester: 3rd Year - 1st Semester
topic: Conduction
subtopic:
  - Fins & extended surfaces
  - Transient conduction
board-subject: PIPE
status: unread
needs:
  - "[[Steady-State Conduction and Thermal Resistance Networks]]"
  - "[[Higher-Order Linear ODEs]]"
concepts:
  - Extended surfaces (fins) and 1-D conduction-convection energy balance
  - Fin parameter m = sqrt(hp/kAc) and second-order homogeneous fin ODE
  - Four classic fin tip boundary conditions (infinitely long, adiabatic, convective, specified temperature)
  - Corrected fin length Lc = L + Ac/p for convective tips
  - Fin efficiency eta_fin, fin effectiveness epsilon_fin, and overall surface efficiency eta_o
  - Finned thermal resistance and material/geometry selection criteria
  - Thermal diffusivity alpha = k/(rho*cp) and unsteady heat diffusion equation
  - Biot number Bi = h*Lc/k and characteristic length Lc = V/As
  - Lumped-capacitance method (Bi <= 0.1) and thermal time constant tau
  - Fourier number Fo = alpha*t/L^2 and spatial temperature gradients
  - One-term approximation (lambda_1, A_1) and Heisler/Grober charts for plane wall, cylinder, and sphere
  - Semi-infinite solid conduction, Gaussian error function erf/erfc, and thermal penetration depth
  - Multidimensional transient conduction via product solutions and combined Q/Qmax
sources:
  - "Cengel, Introduction to Thermodynamics and Heat Transfer, 2nd ed. (2008), Ch. 10 (§10-6, pp. 435-450; PDF pp. 440-452)"
  - "Cengel, Introduction to Thermodynamics and Heat Transfer, 2nd ed. (2008), Ch. 11 (§11-1 to §11-4, pp. 474-514; PDF pp. 479-519)"
  - "Holman, Heat Transfer, 10th ed. (2009), Ch. 2 (§2-10, pp. 46-58; PDF pp. 71-83)"
  - "Holman, Heat Transfer, 10th ed. (2009), Ch. 4 (§4-1 to §4-5, pp. 139-168; PDF pp. 164-193)"
tags:
  - heat-transfer
  - conduction
  - fins
  - extended-surfaces
  - transient-conduction
  - biot-number
  - heisler-charts
  - pipe
  - reading-pack
---

# Extended Surfaces (Fins) and Transient Conduction (Biot and Heisler)

> [!abstract] Overview
> - **Section 1 (Extended surfaces and the fin ODE):** physical motivation for fins, the 1-D conduction-convection control volume, the fin parameter $m = \sqrt{hp/(kA_c)}$, and the general solution from [[Higher-Order Linear ODEs]].
> - **Section 2 (Fin tip boundary conditions):** temperature profiles and heat rates for infinitely long, adiabatic-tip, convective-tip, and specified-temperature fins, plus the corrected-length approximation $L_c = L + A_c/p$ (Worked Example 1).
> - **Section 3 (Fin performance and finned arrays):** fin efficiency $\eta_{\text{fin}}$, fin effectiveness $\varepsilon_{\text{fin}}$, overall surface efficiency $\eta_o$, annular fin curves, and finned thermal resistance (Worked Example 2).
> - **Section 4 (Lumped-capacitance transient conduction):** thermal diffusivity $\alpha$, the Biot number $\text{Bi} = hL_c/k$, the $\text{Bi} \le 0.1$ criterion, exponential temperature decay, and the thermal time constant $\tau$ (Worked Examples 3 and 4).
> - **Section 5 (Spatial effects, one-term approximation, and Heisler charts):** Fourier number $\text{Fo}$, characteristic length conventions, one-term analytical solutions with exact $\lambda_1$ and $A_1$ tables, and Heisler/Gröber chart usage (Worked Examples 5 and 6).
> - **Section 6 (Semi-infinite solids and multidimensional product solutions):** Gaussian error function $\text{erf}/\text{erfc}$ for thick media, surface heat flux, and 2-D/3-D product superposition for short cylinders and rectangular bars (Worked Examples 7 and 8).
> - **Practice and reference tools:** 7 folded self-checks (Section 7), Board-Exam Solving Guide (Section 8), Appendix A (Formula sheet), Appendix B (Board traps), and Appendix C (Source index and figure specifications).

**Sources.** Yunus A. Çengel, *Introduction to Thermodynamics and Heat Transfer* (2nd ed., McGraw-Hill, 2008), Chapter 10 Section 10-6 (book pp. 435-450) and Chapter 11 Sections 11-1 through 11-4 (book pp. 474-514), cited as *(Çengel §10-6, p. 443)* or *(Çengel Ex. 11-5, p. 493)*; and J. P. Holman, *Heat Transfer* (10th ed., McGraw-Hill, 2009), Chapter 2 Section 2-10 (book pp. 46-58) and Chapter 4 Sections 4-1 through 4-5 (book pp. 139-168), cited as *(Holman §2-10, p. 54)* or *(Holman Ex. 4-1, p. 143)*.

**How to read this pack.** Sections 1 through 3 relax the steady 1-D wall assumption by adding lateral convection along a protruding surface (fins). Sections 4 through 6 relax the steady-state assumption ($\partial T/\partial t = 0$) to track how solids heat up or cool down over time. Every calculation builds directly on the resistance networks in [[Steady-State Conduction and Thermal Resistance Networks]] and the constant-coefficient ODEs in [[Higher-Order Linear ODEs]].

**Assumed background.** Fourier's law, Newton's law of cooling, thermal resistance networks, and cylindrical coordinates from [[Steady-State Conduction and Thermal Resistance Networks]]; second-order homogeneous constant-coefficient linear ODEs and characteristic equations from [[Higher-Order Linear ODEs]]. Convective correlations for finding $h$ live in [[Forced and Natural Convection Correlations]].

---

## 1. Extended surfaces (fins) and the 1-D fin differential equation

Look at the cylinder block of an air-cooled motorcycle engine, an aluminum heat sink clipped to a power transistor, or a bank of steam-heating coils inside an industrial air handler. Each has thin metal plates, rings, or pins welded or extruded onto a hot primary wall. Without those protruding surfaces, heat leaving the wall by convection follows Newton's law of cooling, $\dot{Q} = h A_s (T_b - T_\infty)$, where the base temperature $T_b$ and ambient fluid temperature $T_\infty$ are fixed by the process. Raising the convection coefficient $h$ requires a larger fan or pump, which costs power and adds noise. Attaching **extended surfaces (fins)** increases the exposed surface area $A_s$ directly so the wall rejects far more heat into a low-$h$ gas stream *(Çengel §10-6, p. 435)*.

Fins do not stay uniformly at the base temperature $T_b$. Heat must first conduct from the base along the fin length before convecting into the surrounding fluid. Because conduction requires a temperature gradient, the fin temperature $T(x)$ drops continuously from the base ($x = 0$) toward the tip ($x = L$). The local driving potential $T(x) - T_\infty$ shrinks with distance, so each added millimeter of fin removes less heat than the millimeter before it.

### Control-volume energy balance and the fin ODE

Consider a straight fin of constant cross-sectional area $A_c$, constant perimeter $p$, and constant thermal conductivity $k$ attached to a base at $T_b$ and surrounded by a fluid at $T_\infty$ with uniform convection coefficient $h$. Assuming steady state, no internal heat generation, negligible radiation, and one-dimensional conduction along the $x$-axis (valid when the fin is thin relative to its length so transverse temperature variation is small), apply conservation of energy to a differential slice of thickness $dx$ *(Çengel §10-6, pp. 436-437; Holman §2-10, p. 46)*:

$$\dot{Q}_x = \dot{Q}_{x+dx} + d\dot{Q}_{\text{conv}}$$

![[ext-trans-01-fin-control-volume.webp|540]]
*Figure 1. Differential control volume of thickness $dx$ on a straight fin showing axial conduction and lateral convection, paired with the resulting temperature decay along $x/L$.*

The lateral surface area of the slice is $dA_s = p\,dx$, so $d\dot{Q}_{\text{conv}} = h(p\,dx)(T - T_\infty)$. Expanding $\dot{Q}_{x+dx} = \dot{Q}_x + \frac{d\dot{Q}_x}{dx}\,dx$ and substituting Fourier's law $\dot{Q}_x = -k A_c \frac{dT}{dx}$ cancels $\dot{Q}_x$ and yields:

$$\frac{d}{dx}\left(k A_c \frac{dT}{dx}\right) - h p (T - T_\infty) = 0$$

For constant $k$ and constant cross-section $A_c$, define the **excess temperature** $\theta(x) = T(x) - T_\infty$ (with base excess temperature $\theta_b = T_b - T_\infty$). Since $T_\infty$ is constant, $d^2\theta/dx^2 = d^2 T/dx^2$, and the governing equation simplifies to a standard second-order homogeneous linear ODE with constant coefficients:

> [!info] Definition: One-Dimensional Fin Equation and Fin Parameter $m$
> For a straight fin of constant cross-section $A_c$, perimeter $p$, conductivity $k$, and uniform convection coefficient $h$:
> $$\frac{d^2\theta}{dx^2} - m^2 \theta = 0, \qquad m = \sqrt{\frac{hp}{k A_c}}$$
> where $\theta(x) = T(x) - T_\infty$ is the excess temperature (${}^\circ\text{C}$ or $\text{K}$) and $m$ is the **fin parameter** ($\text{m}^{-1}$). The dimensionless product $mL$ measures how rapidly the fin temperature decays over its length $L$.
> *(Çengel §10-6, p. 437; Holman §2-10, p. 47)*

From [[Higher-Order Linear ODEs]], the characteristic equation of $\theta'' - m^2\theta = 0$ is $r^2 - m^2 = 0$, which has two distinct real roots $r = +m$ and $r = -m$. The general solution can be written in exponential form (convenient for infinitely long fins) or hyperbolic form (convenient for finite fins):

$$\theta(x) = C_1 e^{mx} + C_2 e^{-mx} = A\cosh(mx) + B\sinh(mx)$$

Two boundary conditions determine the constants $C_1, C_2$ (or $A, B$). At the fin base ($x = 0$), the temperature equals the known base temperature: $\theta(0) = \theta_b = T_b - T_\infty$. The second boundary condition depends on what happens at the fin tip ($x = L$).

> [!tip] Quick fact
> For a thin rectangular plate fin of width $w$ and thickness $t$ with $w \gg t$, the perimeter is $p = 2(w + t) \approx 2w$ and $A_c = wt$, so $m = \sqrt{2h/(kt)}$. For a circular pin fin of diameter $D$, $p = \pi D$ and $A_c = \pi D^2/4$, so $m = \sqrt{4h/(kD)}$.

---

## 2. Fin tip boundary conditions and temperature profiles

Once $\theta(x)$ is found, the total steady heat transfer rate entering the fin base equals the total heat convected from the entire fin surface. By Fourier's law at $x = 0$:

$$\dot{Q}_{\text{fin}} = -k A_c \left.\frac{dT}{dx}\right|_{x=0} = -k A_c \left.\frac{d\theta}{dx}\right|_{x=0}$$

Four standard tip boundary conditions at $x = L$ cover almost all practical and board-exam cases *(Çengel §10-6, pp. 437-439; Holman §2-10, pp. 47-48)*:

| Case | Tip Condition at $x = L$ | Temperature Profile $\theta(x)/\theta_b$ | Heat Transfer Rate $\dot{Q}_{\text{fin}}$ ($M = \sqrt{hpkA_c}\,\theta_b$) |
| :--- | :--- | :--- | :--- |
| **1. Infinitely long fin** | $\theta(L) \to 0$ as $L \to \infty$ | $e^{-mx}$ | $M = \sqrt{hpkA_c}\,(T_b - T_\infty)$ |
| **2. Adiabatic (insulated) tip** | $\left.\dfrac{d\theta}{dx}\right|_{x=L} = 0$ | $\dfrac{\cosh[m(L - x)]}{\cosh(mL)}$ | $M \tanh(mL)$ |
| **3. Convective tip** | $-k\left.\dfrac{d\theta}{dx}\right|_{x=L} = h\,\theta(L)$ | $\dfrac{\cosh[m(L - x)] + \frac{h}{mk}\sinh[m(L - x)]}{\cosh(mL) + \frac{h}{mk}\sinh(mL)}$ | $M\,\dfrac{\sinh(mL) + \frac{h}{mk}\cosh(mL)}{\cosh(mL) + \frac{h}{mk}\sinh(mL)}$ |
| **4. Specified tip temperature** | $\theta(L) = \theta_L = T_L - T_\infty$ | $\dfrac{(\theta_L/\theta_b)\sinh(mx) + \sinh[m(L - x)]}{\sinh(mL)}$ | $M\,\dfrac{\cosh(mL) - \theta_L/\theta_b}{\sinh(mL)}$ |

![[ext-trans-02-fin-tip-boundary-profiles.webp|540]]
*Figure 2. Left: Dimensionless temperature profiles for all four tip boundary conditions at $mL = 1.5$. Right: Effect of thermal conductivity $k$ on temperature drop along a $3\text{-mm}$ thick, $7.5\text{-cm}$ long straight fin.*

### The corrected-length approximation for convective tips

Case 3 is algebraically heavy for a timed exam. Because the tip cross-sectional area $A_c$ of a thin fin is much smaller than its lateral area $pL$, Harper and Brown showed that tip convection can be folded into the simpler **adiabatic-tip formula (Case 2)** by extending the fin length by a small fictitious increment $\Delta L = A_c/p$ so that the added lateral area $p\,\Delta L$ equals the actual tip area $A_c$ *(Çengel §10-6, p. 439; Holman §2-10, p. 49)*:

> [!info] Definition: Corrected Fin Length $L_c$
> $$L_c = L + \frac{A_c}{p}$$
> - Rectangular fin of thickness $t$ ($w \gg t$): $L_c = L + \dfrac{t}{2}$
> - Circular pin fin of diameter $D$: $L_c = L + \dfrac{D}{4}$
> - Annular (circular) fin of outer radius $r_2$ and thickness $t$: $r_{2c} = r_2 + \dfrac{t}{2}$ and $L_c = L + \dfrac{t}{2}$
>
> Substituting $L_c$ for $L$ in the adiabatic-tip formula gives $\dot{Q}_{\text{fin}} = \sqrt{hpkA_c}\,\theta_b\tanh(mL_c)$, which matches the exact Case 3 heat rate within $1\%$ whenever $ht/(2k) < 0.0625$ (nearly all metallic fins in air). *(Çengel §10-6, p. 439)*

> [!tip] Quick fact
> When $mL \ge 5$, $\tanh(5) = 0.99991$, so a finite fin behaves identically to an **infinitely long fin**. Beyond $mL \approx 2.65$ ($\tanh(2.65) = 0.990$), adding extra fin length yields less than $1\%$ additional heat transfer while adding weight and material cost.

> [!example] Worked Example 1. Heat Loss from a Straight Aluminum Fin (Holman Ex. 2-9)
> An aluminum fin ($k = 200\text{ W/m}\cdot{}^\circ\text{C}$) of thickness $t = 3.0\text{ mm}$ and length $L = 7.5\text{ cm}$ protrudes from a wall held at $T_b = 300^\circ\text{C}$ into ambient air at $T_\infty = 50^\circ\text{C}$ with $h = 10\text{ W/m}^2\cdot{}^\circ\text{C}$. Calculate the steady heat loss per meter of fin depth using the corrected-length method, and compare it against the exact convective-tip solution and the infinitely long fin limit. *(Holman Ex. 2-9, p. 55)*
>
> **Basis:** Steady 1-D conduction along the fin, uniform $h$ and $k$, unit depth $w = 1.0\text{ m}$ ($w \gg t$, so $p \approx 2w = 2.0\text{ m}$).
>
> **Step 1. Convert dimensions to meters and compute the corrected length $L_c$.**
> $$L = 0.075\text{ m}, \qquad t = 0.0030\text{ m}$$
> $$L_c = L + \frac{t}{2} = 0.075\text{ m} + \frac{0.0030\text{ m}}{2} = 0.0765\text{ m}$$
>
> **Step 2. Compute cross-sectional area $A_c$, fin parameter $m$, and $mL_c$.**
> $$A_c = w t = (1.0\text{ m})(0.0030\text{ m}) = 3.0 \times 10^{-3}\text{ m}^2$$
> $$m = \sqrt{\frac{2h}{kt}} = \sqrt{\frac{2(10\text{ W/m}^2\cdot{}^\circ\text{C})}{(200\text{ W/m}\cdot{}^\circ\text{C})(0.0030\text{ m})}} = 5.7735\text{ m}^{-1}$$
> $$mL_c = (5.7735\text{ m}^{-1})(0.0765\text{ m}) = 0.44167$$
>
> **Step 3. Compute the heat loss per unit depth with the corrected-length adiabatic-tip formula.**
> $$M = \sqrt{hpkA_c}\,(T_b - T_\infty) = k A_c m (T_b - T_\infty) = (200)(3.0 \times 10^{-3})(5.7735)(300 - 50) = 866.03\text{ W/m}$$
> $$\dot{Q}_{\text{fin}} = M \tanh(mL_c) = (866.03\text{ W/m})\tanh(0.44167) = (866.03)(0.41503) = 359.4\text{ W/m}$$
>
> **Step 4. Compare against the exact convective-tip solution and the infinite-fin limit.**
> With $mL = (5.7735)(0.075) = 0.43301$ and $h/(mk) = 10/[(5.7735)(200)] = 0.008660$:
> $$\dot{Q}_{\text{exact}} = 866.03 \left(\frac{\sinh(0.43301) + 0.008660\cosh(0.43301)}{\cosh(0.43301) + 0.008660\sinh(0.43301)}\right) = 359.4\text{ W/m}$$
> The corrected-length method matches the exact convective-tip solution to four significant figures. Because $mL = 0.433 \ll 5$, the infinite-fin limit ($M = 866.0\text{ W/m}$) would severely overestimate the heat loss by a factor of $2.4$.
>
> > [!success] Answer
> > $\dot{Q}_{\text{fin}} = \mathbf{359\text{ W/m}}$ (with tip temperature $T(L) = 277.5^\circ\text{C}$ and fin efficiency $\eta_{\text{fin}} = 94.0\%$).

---

## 3. Fin efficiency, fin effectiveness, and finned-surface arrays

In real equipment, fins come in tapered (triangular, parabolic) and circular (annular) profiles whose cross-sectional area varies with position $x$ or radius $r$. Solving Bessel equations on every design check is impractical, so engineers summarize fin behavior with two dimensionless metrics: **fin efficiency** and **fin effectiveness** *(Çengel §10-6, pp. 440-444; Holman §2-10, pp. 49-53)*.

### Fin efficiency $\eta_{\text{fin}}$

> [!info] Definition: Fin Efficiency $\eta_{\text{fin}}$
> **Fin efficiency** is the ratio of the actual heat transfer rate from the fin to the ideal maximum heat transfer rate if the entire fin surface were uniformly at the base temperature $T_b$:
> $$\eta_{\text{fin}} = \frac{\dot{Q}_{\text{fin}}}{\dot{Q}_{\text{fin,max}}} = \frac{\dot{Q}_{\text{fin}}}{h A_{\text{fin}} (T_b - T_\infty)}$$
> Once $\eta_{\text{fin}}$ is known from a formula or chart, the actual fin heat rate is simply $\dot{Q}_{\text{fin}} = \eta_{\text{fin}} h A_{\text{fin}} (T_b - T_\infty)$.
> *(Çengel §10-6, p. 440)*

For a straight fin of constant cross-section with corrected length $L_c$ (where $A_{\text{fin}} = p L_c$), dividing $\dot{Q}_{\text{fin}} = \sqrt{hpkA_c}\,\theta_b\tanh(mL_c)$ by $h p L_c \theta_b$ gives a compact closed form:

$$\eta_{\text{fin}} = \frac{\tanh(mL_c)}{mL_c}$$

For non-uniform profiles (triangular, parabolic, or circular annular fins on tubes), $\eta_{\text{fin}}$ is plotted against the Gardner profile parameter $\xi = L_c^{3/2}\sqrt{h/(k A_p)}$, where $A_p$ is the longitudinal profile area ($A_p = L_c t$ for rectangular and annular fins; $A_p = Lt/2$ for triangular fins).

![[ext-trans-03-fin-efficiency-curves.webp|540]]
*Figure 3. Left: Straight fin efficiencies for rectangular, triangular, and parabolic profiles. Right: Exact Bessel-function efficiency curves for circular (annular) fins of rectangular profile, with Worked Example 2 marked.*

### Fin effectiveness $\varepsilon_{\text{fin}}$ and installation criteria

High efficiency alone does not prove a fin is worth adding: a $1\text{-mm}$ stub has $\eta_{\text{fin}} \approx 100\%$ but transfers almost no extra heat. The true return on investment is measured by **fin effectiveness**.

> [!info] Definition: Fin Effectiveness $\varepsilon_{\text{fin}}$
> **Fin effectiveness** is the ratio of the heat transfer rate from the fin to the heat transfer rate that would leave the bare base area $A_b$ if the fin were removed:
> $$\varepsilon_{\text{fin}} = \frac{\dot{Q}_{\text{fin}}}{\dot{Q}_{\text{no fin}}} = \frac{\dot{Q}_{\text{fin}}}{h A_b (T_b - T_\infty)} = \frac{A_{\text{fin}}}{A_b}\,\eta_{\text{fin}}$$
> - $\varepsilon_{\text{fin}} > 1$: the fin enhances heat transfer.
> - $\varepsilon_{\text{fin}} = 1$: the fin has no net effect.
> - $\varepsilon_{\text{fin}} < 1$: the fin actually acts as **insulation** and slows heat transfer.
> *(Çengel §10-6, pp. 442-443)*

For an infinitely long fin ($A_b = A_c$), substituting $\dot{Q}_{\text{fin}} = \sqrt{hpkA_c}\,\theta_b$ reveals the physics of fin design immediately:

$$\varepsilon_{\text{fin,long}} = \frac{\sqrt{hpkA_c}\,\theta_b}{h A_c \theta_b} = \sqrt{\frac{kp}{h A_c}}$$

Three engineering design rules follow directly from that square root:
1. **Use high-conductivity metals ($k$ large):** aluminum ($k \approx 200\text{ W/m}\cdot\text{K}$) and copper ($k \approx 400\text{ W/m}\cdot\text{K}$) maximize $\varepsilon_{\text{fin}}$; stainless steel ($k \approx 15\text{ W/m}\cdot\text{K}$) makes a poor fin.
2. **Use thin, closely spaced fins ($p/A_c$ large):** thin plates ($p/A_c \approx 2/t$) and slender pins ($p/A_c = 4/D$) give much higher effectiveness than thick bars.
3. **Place fins on the low-$h$ side:** because $h$ sits in the denominator, fins work best on the **gas or air side** ($h \approx 10\text{ to }100\text{ W/m}^2\cdot\text{K}$). Adding fins to a boiling or condensing liquid side ($h > 5000\text{ W/m}^2\cdot\text{K}$) is rarely justified because $h$ is already large enough that conduction inside the fin becomes the bottleneck.

> [!tip] Quick fact
> In engineering practice, adding fins is economically justified only when **$\varepsilon_{\text{fin}} \ge 2$** *(Çengel §10-6, p. 443)*. In a liquid-to-gas heat exchanger (such as an automotive radiator or air-cooled condenser), fins are always placed on the **air side**, never on the water or refrigerant side.

### Finned-surface arrays and thermal resistance

A real heat sink or finned tube consists of $N$ fins of area $A_{\text{fin}}$ each, separated by exposed bare base area $A_{\text{unfin}}$. Total surface area is $A_{\text{total}} = A_{\text{unfin}} + N A_{\text{fin}}$. Adding the two parallel heat paths gives:

$$\dot{Q}_{\text{total}} = \dot{Q}_{\text{unfin}} + \dot{Q}_{\text{fins}} = h\left(A_{\text{unfin}} + \eta_{\text{fin}} A_{\text{fin,total}}\right)(T_b - T_\infty) = \eta_o h A_{\text{total}} (T_b - T_\infty)$$

where the **overall surface efficiency** $\eta_o$ and the equivalent **finned-surface thermal resistance** $R_{\text{t,o}}$ are:

$$\eta_o = 1 - \frac{A_{\text{fin,total}}}{A_{\text{total}}}\left(1 - \eta_{\text{fin}}\right), \qquad R_{\text{t,o}} = \frac{1}{\eta_o h A_{\text{total}}}$$

Because $R_{\text{t,o}}$ has units of $\text{K/W}$, it plugs directly into any series thermal resistance network from [[Steady-State Conduction and Thermal Resistance Networks]] in place of the plain convection resistor $1/(hA)$.

> [!example] Worked Example 2. Effect of Circular Fins on Heat Transfer from a Steam Pipe (Çengel Ex. 10-12)
> Steam flows through a heating tube of outer diameter $D_1 = 3\text{ cm}$ whose outer wall is maintained at $T_b = 120^\circ\text{C}$. Circular aluminum-alloy fins ($k = 180\text{ W/m}\cdot{}^\circ\text{C}$) of outer diameter $D_2 = 6\text{ cm}$ and constant thickness $t = 2\text{ mm}$ are attached along the tube with a clear spacing $S = 3\text{ mm}$ between adjacent fins (giving $n = 1/(0.002 + 0.003) = 200\text{ fins/m}$). Surrounding air is at $T_\infty = 25^\circ\text{C}$ with $h = 60\text{ W/m}^2\cdot{}^\circ\text{C}$. Determine the increase in heat transfer per meter of tube length and the overall finned-tube effectiveness. *(Çengel Ex. 10-12, pp. 443-444)*
>
> **Basis:** Steady 1-D radial conduction in each annular fin, uniform $h$ and $k$, negligible radiation, tube length $L_{\text{tube}} = 1.0\text{ m}$.
>
> **Step 1. Compute heat transfer from the bare (unfinned) $1\text{-m}$ tube.**
> $$A_{\text{no fin}} = \pi D_1 L_{\text{tube}} = \pi (0.03\text{ m})(1.0\text{ m}) = 0.09425\text{ m}^2$$
> $$\dot{Q}_{\text{no fin}} = h A_{\text{no fin}} (T_b - T_\infty) = (60\text{ W/m}^2\cdot{}^\circ\text{C})(0.09425\text{ m}^2)(120 - 25)^\circ\text{C} = 537.2\text{ W}$$
>
> **Step 2. Find the annular fin efficiency $\eta_{\text{fin}}$ from geometry and Figure 3.**
> $$r_1 = \frac{D_1}{2} = 0.015\text{ m}, \qquad r_2 = \frac{D_2}{2} = 0.030\text{ m}, \qquad L = r_2 - r_1 = 0.015\text{ m}$$
> $$r_{2c} = r_2 + \frac{t}{2} = 0.030 + 0.001 = 0.031\text{ m}, \qquad L_c = L + \frac{t}{2} = 0.016\text{ m}$$
> $$A_p = L_c t = (0.016\text{ m})(0.002\text{ m}) = 3.20 \times 10^{-5}\text{ m}^2, \qquad \frac{r_{2c}}{r_1} = \frac{0.031}{0.015} = 2.07$$
> $$\xi = L_c^{3/2}\sqrt{\frac{h}{k A_p}} = (0.016)^{3/2}\sqrt{\frac{60}{(180)(3.20 \times 10^{-5})}} = 0.2066$$
> Reading the annular fin curve in Figure 3 (Çengel Fig. 10-43) at $\xi = 0.207$ and $r_{2c}/r_1 = 2.07$ gives $\eta_{\text{fin}} = 0.96$ (exact Bessel-function evaluation gives $\eta_{\text{fin}} = 0.9608$)[^cengel-10-12].
>
> **Step 3. Compute heat transfer from one fin and one unfinned gap.**
> $$A_{\text{fin}} = 2\pi(r_{2c}^2 - r_1^2) = 2\pi[(0.031)^2 - (0.015)^2] = 0.004624\text{ m}^2$$
> $$\dot{Q}_{\text{fin}} = \eta_{\text{fin}} h A_{\text{fin}} (T_b - T_\infty) = (0.9608)(60)(0.004624)(95) = 25.32\text{ W}$$
> $$A_{\text{unfin}} = \pi D_1 S = \pi (0.03\text{ m})(0.003\text{ m}) = 2.827 \times 10^{-4}\text{ m}^2$$
> $$\dot{Q}_{\text{unfin}} = h A_{\text{unfin}} (T_b - T_\infty) = (60)(2.827 \times 10^{-4})(95) = 1.61\text{ W}$$
>
> **Step 4. Sum over $200$ fins and $200$ inter-fin spacings per meter of tube.**
> $$\dot{Q}_{\text{total,fin}} = 200(\dot{Q}_{\text{fin}} + \dot{Q}_{\text{unfin}}) = 200(25.32 + 1.61) = 5387\text{ W/m}$$
> $$\Delta \dot{Q}_{\text{increase}} = \dot{Q}_{\text{total,fin}} - \dot{Q}_{\text{no fin}} = 5387 - 537 = 4850\text{ W/m}$$
> $$\varepsilon_{\text{fin,overall}} = \frac{\dot{Q}_{\text{total,fin}}}{\dot{Q}_{\text{no fin}}} = \frac{5387}{537.2} = 10.0$$
>
> > [!success] Answer
> > Adding circular aluminum fins increases heat transfer by **$\mathbf{4850\text{ W/m}}$** (total $5387\text{ W/m}$ vs. $537\text{ W/m}$ bare). The overall finned-tube effectiveness is **$\mathbf{10.0}$**, with an overall surface efficiency $\eta_o = 96.3\%$.

---

## 4. Transient conduction, the Biot number, and lumped-capacitance analysis

Drop a red-hot steel gear from a $850^\circ\text{C}$ heat-treating furnace into a quench tank of oil, or dip a room-temperature thermocouple bead into a $400^\circ\text{C}$ exhaust duct. The temperature of the solid changes with time $t$, so internal thermal energy storage $\rho V c_p (dT/dt)$ is no longer zero. In general, temperature depends on both position and time, $T = T(x, y, z, t)$, governed by the transient heat diffusion equation *(Çengel §11-1, p. 474)*:

$$\nabla^2 T = \frac{1}{\alpha}\frac{\partial T}{\partial t}, \qquad \alpha = \frac{k}{\rho c_p}$$

where $\alpha$ is the **thermal diffusivity** ($\text{m}^2/\text{s}$), which measures how fast a material conducts heat relative to how much thermal energy it stores per unit volume. Metals like copper ($\alpha \approx 1.17 \times 10^{-4}\text{ m}^2/\text{s}$) respond to temperature changes roughly $1000$ times faster than wood or dry soil ($\alpha \approx 1.5 \times 10^{-7}\text{ m}^2/\text{s}$).

### When can spatial temperature gradients be ignored? The Biot number

Before solving a partial differential equation, ask a simpler physical question: is the solid nearly isothermal throughout its interior at every instant $t$, or does its surface cool much faster than its core? Think of two thermal resistors in series: the **internal conduction resistance** inside the solid, $R_{\text{cond}} \sim L_c/k$, and the **external convection resistance** at its surface, $R_{\text{conv}} \sim 1/h$. Their ratio is the **Biot number**.

> [!info] Definition: Biot Number ($\text{Bi}$) and Characteristic Length ($L_c$)
> $$\text{Bi} = \frac{R_{\text{cond,internal}}}{R_{\text{conv,external}}} = \frac{L_c / k}{1 / h} = \frac{h L_c}{k}$$
> For lumped-capacitance analysis, the characteristic length is the volume-to-surface-area ratio:
> $$L_c = \frac{V}{A_s}$$
> - Large plane wall of total thickness $2L$ (exposed on both faces): $L_c = \dfrac{(2L)A}{2A} = L$
> - Long cylinder of radius $r_0$ (diameter $D$): $L_c = \dfrac{\pi r_0^2 H}{2\pi r_0 H} = \dfrac{r_0}{2} = \dfrac{D}{4}$
> - Sphere of radius $r_0$ (diameter $D$): $L_c = \dfrac{\frac{4}{3}\pi r_0^3}{4\pi r_0^2} = \dfrac{r_0}{3} = \dfrac{D}{6}$
> - Cube of side $a$: $L_c = \dfrac{a^3}{6a^2} = \dfrac{a}{6}$
> *(Çengel §11-1, pp. 475-476; Holman §4-2, p. 142)*

When $\text{Bi} \ll 1$, internal conduction is far easier than external convection. Heat redistributes inside the body almost instantaneously compared to how slowly it leaves the surface, so $T$ is a function of time $t$ alone. The accepted engineering threshold is **$\text{Bi} \le 0.1$**, which keeps the internal temperature difference between center and surface below $5\%$ *(Çengel §11-1, p. 476; Holman §4-2, p. 142)*.

![[ext-trans-04-biot-lumped-capacitance.webp|540]]
*Figure 4. Left: Normalized internal temperature profiles across a cooling slab for $\text{Bi} = 0.05$, $1.0$, and $20$. Right: Lumped-capacitance exponential decay curve marking $1\tau$, $3\tau$, and $4.61\tau$ ($99\%$ response, Worked Example 3).*

### Lumped-capacitance equations and the thermal time constant

When $\text{Bi} \le 0.1$, an energy balance on the entire body of mass $m = \rho V$, specific heat $c_p$, and initial uniform temperature $T_i$ plunged into a fluid at $T_\infty$ gives a separable first-order ODE:

$$-h A_s (T - T_\infty) = \rho V c_p \frac{dT}{dt}$$

Integrating from $T(0) = T_i$ to $T(t)$ gives the exponential response *(Çengel §11-1, p. 475)*:

$$\frac{T(t) - T_\infty}{T_i - T_\infty} = e^{-bt} = e^{-t/\tau} = e^{-\text{Bi}\cdot\text{Fo}}$$

where the decay constant $b$ ($\text{s}^{-1}$) and the **thermal time constant** $\tau$ ($\text{s}$) are:

$$b = \frac{h A_s}{\rho V c_p} = \frac{h}{\rho c_p L_c}, \qquad \tau = \frac{1}{b} = \frac{\rho V c_p}{h A_s} = R_{\text{conv}} C_{\text{th}}$$

Here $R_{\text{conv}} = 1/(h A_s)$ is the convective thermal resistance ($\text{K/W}$) and $C_{\text{th}} = \rho V c_p = m c_p$ is the **lumped thermal capacitance** ($\text{J/K}$), directly analogous to an electrical RC circuit.

The total thermal energy transferred between the body and the fluid from $t = 0$ to time $t$ is found directly from the First Law:

$$Q(t) = m c_p \left[T(t) - T_i\right] = Q_{\max}\left(1 - e^{-bt}\right), \qquad Q_{\max} = m c_p (T_\infty - T_i)$$

> [!tip] Quick fact
> After $1$ time constant ($t = \tau$), a lumped body has completed **$63.2\%$** of its total temperature change ($36.8\%$ remains). After $3\tau$, it has completed **$95.0\%$**; after $4.605\tau$, **$99.0\%$** ($e^{-4.605} = 0.01$). Also note the classic exam trap: **Biot number** uses the **solid's** conductivity ($k_{\text{solid}}$), whereas **Nusselt number** ($\text{Nu} = h L_c / k_{\text{fluid}}$) uses the **fluid's** conductivity.

> [!example] Worked Example 3. Thermocouple Response Time (Çengel Ex. 11-1)
> The temperature of a gas stream is measured by a spherical thermocouple junction of diameter $D = 1\text{ mm}$ with $k = 35\text{ W/m}\cdot{}^\circ\text{C}$, $\rho = 8500\text{ kg/m}^3$, and $c_p = 320\text{ J/kg}\cdot{}^\circ\text{C}$. The convection coefficient between the junction and the gas is $h = 210\text{ W/m}^2\cdot{}^\circ\text{C}$. Determine how long it takes for the thermocouple to register $99\%$ of the initial temperature difference. *(Çengel Ex. 11-1, pp. 476-477)*
>
> **Basis:** Spherical junction, constant properties and $h$, negligible wire conduction and radiation.
>
> **Step 1. Compute $L_c$ and check the Biot number.**
> $$L_c = \frac{V}{A_s} = \frac{D}{6} = \frac{0.001\text{ m}}{6} = 1.667 \times 10^{-4}\text{ m}$$
> $$\text{Bi} = \frac{h L_c}{k} = \frac{(210\text{ W/m}^2\cdot{}^\circ\text{C})(1.667 \times 10^{-4}\text{ m})}{35\text{ W/m}\cdot{}^\circ\text{C}} = 0.00100 \le 0.1 \quad (\text{lumped model valid})$$
>
> **Step 2. Compute the decay constant $b$ and thermal time constant $\tau$.**
> $$b = \frac{h}{\rho c_p L_c} = \frac{210\text{ W/m}^2\cdot{}^\circ\text{C}}{(8500\text{ kg/m}^3)(320\text{ J/kg}\cdot{}^\circ\text{C})(1.667 \times 10^{-4}\text{ m})} = 0.4632\text{ s}^{-1}$$
> $$\tau = \frac{1}{b} = 2.159\text{ s}$$
>
> **Step 3. Solve for $t$ when $99\%$ of the initial $\Delta T$ has been reached.**
> Reading $99\%$ of the temperature step means $1\%$ remains: $(T(t) - T_\infty)/(T_i - T_\infty) = 0.01$.
> $$0.01 = e^{-b t} \implies t = -\frac{\ln(0.01)}{0.4632\text{ s}^{-1}} = \frac{4.6052}{0.4632} = 9.94\text{ s} \approx 10\text{ s}$$
>
> > [!success] Answer
> > $t = \mathbf{9.94\text{ s}}$ (approximately **$10\text{ s}$**; thermal time constant $\tau = 2.16\text{ s}$).

> [!example] Worked Example 4. Cooling a Steel Ball in Air (Holman Ex. 4-1)
> A steel ball ($k = 35\text{ W/m}\cdot{}^\circ\text{C}$, $\rho = 7800\text{ kg/m}^3$, $c_p = 460\text{ J/kg}\cdot{}^\circ\text{C}$) of diameter $D = 5.0\text{ cm}$ and initial uniform temperature $T_i = 450^\circ\text{C}$ is suddenly placed in an air environment at $T_\infty = 100^\circ\text{C}$ with $h = 10\text{ W/m}^2\cdot{}^\circ\text{C}$. Calculate (a) the time required to cool the ball to $150^\circ\text{C}$ and (b) the total heat removed during this cooling period. *(Holman Ex. 4-1, p. 143)*
>
> **Basis:** Spherical solid, constant properties and $h$, negligible radiation.
>
> **Step 1. Compute $L_c$ and check $\text{Bi}$.**
> $$r_0 = \frac{0.050\text{ m}}{2} = 0.025\text{ m}, \qquad L_c = \frac{r_0}{3} = \frac{0.025\text{ m}}{3} = 0.008333\text{ m}$$
> $$\text{Bi} = \frac{h L_c}{k} = \frac{(10\text{ W/m}^2\cdot{}^\circ\text{C})(0.008333\text{ m})}{35\text{ W/m}\cdot{}^\circ\text{C}} = 0.00238 \le 0.1 \quad (\text{lumped model valid})$$
>
> **Step 2. Compute $b$ and solve for the cooling time $t$.**
> $$b = \frac{h}{\rho c_p L_c} = \frac{10}{(7800)(460)(0.008333)} = 3.3445 \times 10^{-4}\text{ s}^{-1} \quad (\tau = 2990\text{ s})$$
> $$\frac{T(t) - T_\infty}{T_i - T_\infty} = \frac{150 - 100}{450 - 100} = \frac{50}{350} = 0.14286 = e^{-bt}$$
> $$t = -\frac{\ln(0.14286)}{3.3445 \times 10^{-4}\text{ s}^{-1}} = 5818\text{ s} = 97.0\text{ min} = 1.62\text{ h}$$
>
> **Step 3. Compute the mass of the ball and total heat removed $Q$.**
> $$m = \rho \left(\frac{4}{3}\pi r_0^3\right) = (7800\text{ kg/m}^3)\left(\frac{4}{3}\pi (0.025\text{ m})^3\right) = 0.5105\text{ kg}$$
> $$Q = m c_p (T_i - T) = (0.5105\text{ kg})(0.460\text{ kJ/kg}\cdot{}^\circ\text{C})(450 - 150)^\circ\text{C} = 70.45\text{ kJ}$$
>
> > [!success] Answer
> > (a) Cooling time $t = \mathbf{5818\text{ s}}$ (**$1.62\text{ h}$**); (b) Total heat removed $Q = \mathbf{70.45\text{ kJ}}$ (out of $Q_{\max} = 82.19\text{ kJ}$).

---

## 5. Spatial effects, one-term approximation, and Heisler/Gröber charts

When $\text{Bi} > 0.1$ (for instance, a thick stainless-steel shaft quenched in water or a large refractory brick heated in a kiln), internal conduction resistance is comparable to or larger than surface convection resistance. The surface temperature changes much faster than the center temperature, so $T$ depends on both location and time.

For three symmetric 1-D geometries (a large plane wall of thickness $2L$, an infinitely long cylinder of radius $r_0$, and a sphere of radius $r_0$) initially at uniform $T_i$ and suddenly exposed to convection ($h, T_\infty$), separation of variables yields an infinite series in terms of two dimensionless groups: the Biot number and the **Fourier number** *(Çengel §11-2, pp. 480-482)*.

> [!info] Definition: Fourier Number ($\text{Fo}$) and Heisler Length Convention
> $$\text{Fo} = \frac{\alpha t}{L^2} \quad (\text{plane wall}), \qquad \text{Fo} = \frac{\alpha t}{r_0^2} \quad (\text{cylinder or sphere})$$
> The **Fourier number** is dimensionless time: the ratio of the rate of heat conduction to the rate of thermal energy storage.
>
> **Critical convention shift:** Lumped capacitance uses $L_c = V/A_s$ ($r_0/2$ for cylinder, $r_0/3$ for sphere). **Heisler charts and one-term approximations always use the half-thickness $L$ for a plane wall and the full outer radius $r_0$ for a cylinder or sphere** in both $\text{Bi}$ and $\text{Fo}$.
> *(Çengel §11-2, p. 482; Holman §4-4, p. 151)*

### One-term approximate solutions (valid for $\text{Fo} > 0.2$)

Because the higher-order eigenvalues decay exponentially fast, keeping only the first term of the infinite series is accurate to within **$2\%$** whenever $\text{Fo} > 0.2$ *(Çengel §11-2, p. 483)*:

| Geometry | Dimensionless Temperature $\theta(x\text{ or }r, t) = \dfrac{T - T_\infty}{T_i - T_\infty}$ | Midplane / Centerline $\theta_0$ | Heat Transfer Ratio $\dfrac{Q}{Q_{\max}}$ |
| :--- | :--- | :--- | :--- |
| **Plane wall** (half-thickness $L$) | $A_1 e^{-\lambda_1^2 \text{Fo}} \cos\!\left(\dfrac{\lambda_1 x}{L}\right)$ | $A_1 e^{-\lambda_1^2 \text{Fo}}$ | $1 - \theta_0 \dfrac{\sin\lambda_1}{\lambda_1}$ |
| **Infinite cylinder** (radius $r_0$) | $A_1 e^{-\lambda_1^2 \text{Fo}} J_0\!\left(\dfrac{\lambda_1 r}{r_0}\right)$ | $A_1 e^{-\lambda_1^2 \text{Fo}}$ | $1 - 2\theta_0 \dfrac{J_1(\lambda_1)}{\lambda_1}$ |
| **Sphere** (radius $r_0$) | $A_1 e^{-\lambda_1^2 \text{Fo}} \dfrac{\sin(\lambda_1 r/r_0)}{\lambda_1 r/r_0}$ | $A_1 e^{-\lambda_1^2 \text{Fo}}$ | $1 - 3\theta_0 \dfrac{\sin\lambda_1 - \lambda_1\cos\lambda_1}{\lambda_1^3}$ |

Here $J_0$ and $J_1$ are Bessel functions of the first kind, and $\lambda_1$ (in **radians**) and $A_1$ depend solely on the Biot number ($\text{Bi} = hL/k$ for a wall, $\text{Bi} = hr_0/k$ for a cylinder or sphere).

### Exact one-term coefficients $\lambda_1$ (rad) and $A_1$ (Çengel Table 11-1)

| $\text{Bi}$ | Plane Wall $\lambda_1$ | Plane Wall $A_1$ | Cylinder $\lambda_1$ | Cylinder $A_1$ | Sphere $\lambda_1$ | Sphere $A_1$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $0.01$ | $0.0998$ | $1.0017$ | $0.1412$ | $1.0025$ | $0.1730$ | $1.0030$ |
| $0.05$ | $0.2218$ | $1.0082$ | $0.3143$ | $1.0124$ | $0.3854$ | $1.0150$ |
| $0.10$ | $0.3111$ | $1.0161$ | $0.4417$ | $1.0246$ | $0.5423$ | $1.0298$ |
| $0.20$ | $0.4328$ | $1.0311$ | $0.6170$ | $1.0483$ | $0.7593$ | $1.0592$ |
| $0.50$ | $0.6533$ | $1.0701$ | $0.9408$ | $1.1143$ | $1.1656$ | $1.1441$ |
| $1.00$ | $0.8603$ | $1.1191$ | $1.2558$ | $1.2071$ | $1.5708$ | $1.2732$ |
| $2.00$ | $1.0769$ | $1.1785$ | $1.5994$ | $1.3384$ | $2.0288$ | $1.4793$ |
| $5.00$ | $1.3138$ | $1.2402$ | $1.9898$ | $1.5029$ | $2.5704$ | $1.7870$ |
| $10.0$ | $1.4289$ | $1.2620$ | $2.1795$ | $1.5677$ | $2.8363$ | $1.9249$ |
| $50.0$ | $1.5400$ | $1.2727$ | $2.3572$ | $1.6002$ | $3.0788$ | $1.9962$ |
| $100.0$ | $1.5552$ | $1.2731$ | $2.3809$ | $1.6015$ | $3.1102$ | $1.9990$ |

### Reading Heisler and Gröber charts

For each of the three basic shapes, **Heisler (1947)** and **Gröber** plotted the one-term solution as a set of three graphical charts *(Çengel §11-2, pp. 484-490; Holman §4-4, pp. 151-160)*:
1. **Chart (a) Midplane / Centerline temperature:** plots $\theta_0 = (T_0 - T_\infty)/(T_i - T_\infty)$ on a logarithmic vertical axis against $\text{Fo}$ for curves of constant **$1/\text{Bi} = k/(hL)$** (or $k/(hr_0)$). Notice that the chart parameter is the **reciprocal** of the Biot number!
2. **Chart (b) Position correction:** plots $(T(x,t) - T_\infty)/(T_0(t) - T_\infty)$ against $1/\text{Bi}$ for curves of constant $x/L$ (or $r/r_0$). Multiply Chart (a) by Chart (b) to obtain the temperature at any off-center point.
3. **Chart (c) Gröber heat transfer chart:** plots cumulative heat fraction $Q/Q_{\max}$ against $\text{Bi}^2\,\text{Fo} = h^2\alpha t/k^2$ for curves of constant $\text{Bi}$.

![[ext-trans-05-heisler-midplane-chart.webp|540]]
*Figure 5. Heisler centerline temperature chart for an infinite cylinder computed from the exact one-term Bessel solution, with the crosshair lookup for Worked Example 6 ($\text{Fo} = 1.07$, $1/\text{Bi} = 1.86$, $\theta_0 = 0.411$).*

> [!tip] Quick fact
> When the table of $\lambda_1$ and $A_1$ is available, the one-term analytical formula is both faster and more accurate than eyeballing a logarithmic Heisler chart (which carries $2\%$ to $5\%$ reading error). Always set your calculator to **radians** when evaluating $\cos(\lambda_1 x/L)$ or $\sin(\lambda_1)$!

> [!example] Worked Example 5. Heating of Brass Plates in an Oven (Çengel Ex. 11-4)
> Large brass plates of total thickness $2L = 4\text{ cm}$ ($k = 110\text{ W/m}\cdot{}^\circ\text{C}$, $\rho = 8530\text{ kg/m}^3$, $c_p = 380\text{ J/kg}\cdot{}^\circ\text{C}$, $\alpha = 33.9 \times 10^{-6}\text{ m}^2/\text{s}$) initially at $T_i = 20^\circ\text{C}$ pass through an oven at $T_\infty = 500^\circ\text{C}$ for $t = 7\text{ min}$ with $h = 120\text{ W/m}^2\cdot{}^\circ\text{C}$. Determine the surface temperature of the plates exiting the oven using the one-term solution, and compare against lumped-capacitance analysis. *(Çengel Ex. 11-4, pp. 491-492)*
>
> **Basis:** Large plane wall heated symmetrically from both sides, half-thickness $L = 2\text{ cm} = 0.02\text{ m}$, constant properties.
>
> **Step 1. Compute $\text{Bi}$, $1/\text{Bi}$, and $\text{Fo}$.**
> $$\text{Bi} = \frac{h L}{k} = \frac{(120\text{ W/m}^2\cdot{}^\circ\text{C})(0.02\text{ m})}{110\text{ W/m}\cdot{}^\circ\text{C}} = 0.02182 \implies \frac{1}{\text{Bi}} = 45.83$$
> $$\text{Fo} = \frac{\alpha t}{L^2} = \frac{(33.9 \times 10^{-6}\text{ m}^2/\text{s})(7 \times 60\text{ s})}{(0.02\text{ m})^2} = 35.59 > 0.2 \quad (\text{one-term valid})$$
>
> **Step 2. Evaluate the one-term plane-wall solution at the surface ($x/L = 1$).**
> Solving $\lambda_1 \tan\lambda_1 = 0.02182$ gives $\lambda_1 = 0.1472\text{ rad}$ and $A_1 = 1.0036$.
> $$\theta_0 = A_1 e^{-\lambda_1^2 \text{Fo}} = (1.0036) e^{-(0.14717)^2(35.59)} = 0.4642$$
> $$\theta_s = \theta_0 \cos(\lambda_1) = (0.4642)\cos(0.1472\text{ rad}) = (0.4642)(0.9892) = 0.4592$$
> $$T_s = T_\infty + \theta_s (T_i - T_\infty) = 500 + (0.4592)(20 - 500) = 279.6^\circ\text{C}$$
> *(Using the Heisler chart, Çengel reads $\theta_0 \approx 0.46$ and $\theta_s/\theta_0 \approx 0.99$, which yields $T_s = 282^\circ\text{C}$.)*[^cengel-11-4]
>
> **Step 3. Compare with lumped-capacitance analysis.**
> Since $\text{Bi} = 0.0218 \ll 0.1$, lumped capacitance applies directly with $L_c = L = 0.02\text{ m}$:
> $$b = \frac{h}{\rho c_p L_c} = \frac{120}{(8530)(380)(0.02)} = 0.001851\text{ s}^{-1}$$
> $$T(420\text{ s}) = 500 + (20 - 500)e^{-(0.001851)(420)} = 279.4^\circ\text{C}$$
> The lumped-capacitance answer ($279.4^\circ\text{C}$) agrees with the exact one-term surface temperature ($279.6^\circ\text{C}$) to within $0.2^\circ\text{C}$.
>
> > [!success] Answer
> > Surface temperature $T_s = \mathbf{279.6^\circ\text{C}}$ (lumped-capacitance check: **$279.4^\circ\text{C}$**; midplane temperature $T_0 = 277.2^\circ\text{C}$).

> [!example] Worked Example 6. Cooling of a Long Stainless-Steel Cylindrical Shaft (Çengel Ex. 11-5)
> A long cylindrical shaft of stainless steel 304 ($D = 20\text{ cm}$, $k = 14.9\text{ W/m}\cdot{}^\circ\text{C}$, $\rho = 7900\text{ kg/m}^3$, $c_p = 477\text{ J/kg}\cdot{}^\circ\text{C}$, $\alpha = 3.95 \times 10^{-6}\text{ m}^2/\text{s}$) leaves an oven at uniform temperature $T_i = 600^\circ\text{C}$ and cools in a chamber at $T_\infty = 200^\circ\text{C}$ with $h = 80\text{ W/m}^2\cdot{}^\circ\text{C}$. Determine (a) the centerline temperature, (b) the outer surface temperature, and (c) the heat transferred per meter of shaft length after $t = 45\text{ min}$. *(Çengel Ex. 11-5, pp. 493-494)*
>
> **Basis:** Long cylinder (1-D radial conduction), outer radius $r_0 = D/2 = 0.10\text{ m}$, constant properties.
>
> **Step 1. Check whether lumped capacitance applies, then compute $\text{Bi}$ and $\text{Fo}$ for the cylinder.**
> For lumped capacitance, $L_c = r_0/2 = 0.05\text{ m}$, so $\text{Bi}_{\text{lump}} = (80)(0.05)/14.9 = 0.268 > 0.1$. Lumped capacitance is **invalid**; we must use the one-term / Heisler cylinder solution with $r_0 = 0.10\text{ m}$:
> $$\text{Bi} = \frac{h r_0}{k} = \frac{(80\text{ W/m}^2\cdot{}^\circ\text{C})(0.10\text{ m})}{14.9\text{ W/m}\cdot{}^\circ\text{C}} = 0.5369 \implies \frac{1}{\text{Bi}} = 1.863$$
> $$\text{Fo} = \frac{\alpha t}{r_0^2} = \frac{(3.95 \times 10^{-6}\text{ m}^2/\text{s})(45 \times 60\text{ s})}{(0.10\text{ m})^2} = 1.0665 > 0.2 \quad (\text{one-term valid})$$
>
> **Step 2. Find $\lambda_1$ and $A_1$ by interpolating Table 11-1 between $\text{Bi} = 0.50$ and $\text{Bi} = 1.00$.**
>
> | $\text{Bi}$ | Cylinder $\lambda_1$ (rad) | Cylinder $A_1$ |
> | :---: | :---: | :---: |
> | $0.50$ | $0.9408$ | $1.1143$ |
> | **$0.5369$** | **$0.9706$** | **$1.1218$** |
> | $1.00$ | $1.2558$ | $1.2071$ |
>
> Exact transcendental values at $\text{Bi} = 0.5369$: $\lambda_1 = 0.9706\text{ rad}$, $A_1 = 1.1218$, $J_0(0.9706) = 0.7780$, $J_1(0.9706) = 0.4304$.
>
> **Step 3. Compute the centerline temperature $T_0$ and surface temperature $T_s$.**
> $$\theta_0 = A_1 e^{-\lambda_1^2 \text{Fo}} = (1.1218) e^{-(0.9706)^2(1.0665)} = 0.4107$$
> $$T_0 = T_\infty + \theta_0 (T_i - T_\infty) = 200 + (0.4107)(600 - 200) = 364.3^\circ\text{C}$$
> $$\theta_s = \theta_0 J_0(\lambda_1) = (0.4107)(0.7780) = 0.3196$$
> $$T_s = 200 + (0.3196)(600 - 200) = 327.8^\circ\text{C}$$
> *(That $36.5^\circ\text{C}$ drop from center to surface is why lumped capacitance failed.)*[^cengel-11-5]
>
> **Step 4. Compute the maximum sensible energy $Q_{\max}$ and total heat transferred $Q$ per meter.**
> $$m = \rho (\pi r_0^2 L_{\text{shaft}}) = (7900\text{ kg/m}^3)\,\pi (0.10\text{ m})^2 (1.0\text{ m}) = 248.19\text{ kg/m}$$
> $$Q_{\max} = m c_p (T_i - T_\infty) = (248.19\text{ kg/m})(0.477\text{ kJ/kg}\cdot{}^\circ\text{C})(600 - 200)^\circ\text{C} = 47{,}354\text{ kJ/m}$$
> $$\frac{Q}{Q_{\max}} = 1 - 2\theta_0 \frac{J_1(\lambda_1)}{\lambda_1} = 1 - 2(0.4107)\frac{0.4304}{0.9706} = 0.6358$$
> $$Q = (0.6358)(47{,}354\text{ kJ/m}) = 30{,}106\text{ kJ/m} \approx 30.1\text{ MJ/m}$$
>
> > [!success] Answer
> > (a) Centerline temperature $T_0 = \mathbf{364.3^\circ\text{C}}$; (b) Surface temperature $T_s = \mathbf{327.8^\circ\text{C}}$; (c) Heat removed per meter $Q = \mathbf{30.1\text{ MJ/m}}$ ($63.6\%$ of $Q_{\max}$).

---

## 6. Semi-infinite solids and multidimensional transient product solutions

### Transient conduction in a semi-infinite solid

Sometimes a body is so thick (such as the earth beneath a buried water main, a thick concrete dam wall, or a steel slab during the first few seconds of laser surface hardening) that a thermal disturbance at the exposed surface $x = 0$ has not yet reached the far boundary. As long as the far face stays at its initial temperature $T_i$, the body behaves as a **semi-infinite solid** extending from $x = 0$ to $x \to \infty$ *(Çengel §11-3, p. 494; Holman §4-3, p. 144)*.

Introducing the Boltzmann similarity variable $\eta = \dfrac{x}{2\sqrt{\alpha t}}$ reduces the 1-D heat diffusion PDE $\frac{\partial^2 T}{\partial x^2} = \frac{1}{\alpha}\frac{\partial T}{\partial t}$ to an ordinary differential equation whose solution involves the **Gaussian error function** $\text{erf}(\eta)$ and its complement $\text{erfc}(\eta) = 1 - \text{erf}(\eta)$:

$$\text{erf}(\eta) = \frac{2}{\sqrt{\pi}} \int_0^\eta e^{-u^2}\,du, \qquad \text{erfc}(\eta) = 1 - \text{erf}(\eta)$$

Three classic surface boundary conditions at $x = 0$ govern semi-infinite solids *(Çengel §11-3, pp. 495-499; Holman §4-3, pp. 144-147)*:

1. **Case 1: Constant surface temperature $T(0,t) = T_s$ (most common on board exams):**
   $$\frac{T(x,t) - T_s}{T_i - T_s} = \text{erf}\!\left(\frac{x}{2\sqrt{\alpha t}}\right) \iff \frac{T(x,t) - T_i}{T_s - T_i} = \text{erfc}\!\left(\frac{x}{2\sqrt{\alpha t}}\right)$$
   $$q''_s(t) = -k\left.\frac{\partial T}{\partial x}\right|_{x=0} = \frac{k(T_s - T_i)}{\sqrt{\pi \alpha t}}$$
2. **Case 2: Constant surface heat flux $q''_s = \text{const}$:**
   $$T(x,t) - T_i = \frac{2 q''_s \sqrt{\alpha t / \pi}}{k}\exp\!\left(-\frac{x^2}{4\alpha t}\right) - \frac{q''_s x}{k}\,\text{erfc}\!\left(\frac{x}{2\sqrt{\alpha t}}\right)$$
   At the surface ($x = 0$), this simplifies cleanly to $T_s(t) - T_i = \dfrac{2 q''_s}{k}\sqrt{\dfrac{\alpha t}{\pi}}$.
3. **Case 3: Surface convection ($h, T_\infty$):**
   $$\frac{T(x,t) - T_i}{T_\infty - T_i} = \text{erfc}\!\left(\frac{x}{2\sqrt{\alpha t}}\right) - \exp\!\left(\frac{hx}{k} + \frac{h^2 \alpha t}{k^2}\right)\text{erfc}\!\left(\frac{x}{2\sqrt{\alpha t}} + \frac{h\sqrt{\alpha t}}{k}\right)$$

### Compact Gaussian error function table (Çengel Table 11-4)

| $\eta$ | $\text{erf}(\eta)$ | $\text{erfc}(\eta)$ | $\eta$ | $\text{erf}(\eta)$ | $\text{erfc}(\eta)$ | $\eta$ | $\text{erf}(\eta)$ | $\text{erfc}(\eta)$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $0.00$ | $0.0000$ | $1.0000$ | $0.40$ | $0.4284$ | $0.5716$ | $1.00$ | $0.8427$ | $0.1573$ |
| $0.10$ | $0.1125$ | $0.8875$ | $0.50$ | $0.5205$ | $0.4795$ | $1.20$ | $0.9103$ | $0.0897$ |
| $0.20$ | $0.2227$ | $0.7773$ | $0.60$ | $0.6039$ | $0.3961$ | $1.50$ | $0.9661$ | $0.0339$ |
| $0.30$ | $0.3286$ | $0.6714$ | $0.80$ | $0.7421$ | $0.2579$ | $2.00$ | $0.9953$ | $0.0047$ |

![[ext-trans-06-semi-infinite-soil.webp|540]]
*Figure 6. Left: Error function $\text{erf}(\eta)$ and complementary error function $\text{erfc}(\eta)$ with Worked Example 7 marked. Right: Soil temperature versus burial depth after 7, 30, 60, and 90 days of $-10^\circ\text{C}$ snow cover.*

> [!tip] Quick fact
> The thermal penetration depth scales as $\sqrt{\alpha t}$: to double the depth of a freezing front or heat-affected zone takes **four times** as long. A finite slab of thickness $L$ behaves as a semi-infinite solid while $\text{Fo} = \alpha t / L^2 < 0.05$.

> [!example] Worked Example 7. Minimum Burial Depth of Water Pipes to Avoid Freezing (Çengel Ex. 11-6)
> Soil initially at a uniform temperature of $T_i = 15^\circ\text{C}$ ($k = 0.4\text{ W/m}\cdot{}^\circ\text{C}$, $\alpha = 0.15 \times 10^{-6}\text{ m}^2/\text{s}$) is covered by a snow pack at $T_s = -10^\circ\text{C}$ for a continuous period of $90\text{ days}$. Determine the minimum burial depth $x$ required to keep underground water pipes above $0^\circ\text{C}$. *(Çengel Ex. 11-6, p. 501)*
>
> **Basis:** Semi-infinite soil medium, constant surface temperature $T_s = -10^\circ\text{C}$, constant soil properties.
>
> **Step 1. Convert elapsed time to seconds and compute the target $\text{erfc}(\eta)$.**
> $$t = (90\text{ days})(24\text{ h/day})(3600\text{ s/h}) = 7.776 \times 10^6\text{ s}$$
> $$\text{erfc}(\eta) = \frac{T(x,t) - T_i}{T_s - T_i} = \frac{0 - 15}{-10 - 15} = \frac{-15}{-25} = 0.6000 \quad (\text{so }\text{erf}(\eta) = 0.4000)$$
>
> **Step 2. Interpolate $\eta$ from the error-function table between $\eta = 0.30$ and $\eta = 0.40$.**
>
> | $\eta$ | $\text{erfc}(\eta)$ |
> | :---: | :---: |
> | $0.30$ | $0.6714$ |
> | **$0.371$** | **$0.6000$** |
> | $0.40$ | $0.5716$ |
>
> Linear interpolation: $\eta = 0.30 + (0.40 - 0.30)\dfrac{0.6714 - 0.6000}{0.6714 - 0.5716} = 0.3715$ (exact inverse $\text{erfc}^{-1}(0.60) = 0.3708$).
>
> **Step 3. Solve for the minimum burial depth $x$.**
> $$x = 2\eta\sqrt{\alpha t} = 2(0.3708)\sqrt{(0.15 \times 10^{-6}\text{ m}^2/\text{s})(7.776 \times 10^6\text{ s})} = (0.7416)(1.080\text{ m}) = 0.801\text{ m}$$
> *(At $t = 90\text{ days}$, the ground-surface heat flux leaving the soil is $q''_s = k(T_s - T_i)/\sqrt{\pi \alpha t} = -5.22\text{ W/m}^2$.)*[^cengel-11-6]
>
> > [!success] Answer
> > Minimum burial depth $x_{\min} = \mathbf{0.80\text{ m}}$ ($80\text{ cm}$).

### Multidimensional transient conduction: product solutions

Real engineering parts are rarely infinite: a billet is a **short cylinder** of diameter $D$ and height $H$, a steel beam is a **long rectangular bar** ($a \times b$), and a brick is a **rectangular block** ($a \times b \times c$). Because the transient heat diffusion equation is linear and homogeneous in excess temperature, the exact multidimensional solution for any body formed by intersecting two or three 1-D geometries (with uniform initial temperature $T_i$ and uniform convective boundary conditions $h, T_\infty$) equals the **product** of the 1-D dimensionless temperatures *(Çengel §11-4, pp. 503-506; Holman §4-5, pp. 165-167)*:

- **Short cylinder** (radius $r_0$, height $H = 2L$): $\theta_{\text{short cyl}}(r, x, t) = \theta_{\text{wall}}(x, t) \times \theta_{\text{inf cyl}}(r, t)$
- **Long rectangular bar** ($2L_1 \times 2L_2$): $\theta_{\text{bar}}(x, y, t) = \theta_{\text{wall}}(x, t) \times \theta_{\text{wall}}(y, t)$
- **Rectangular parallelepiped** ($2L_1 \times 2L_2 \times 2L_3$): $\theta_{\text{block}}(x, y, z, t) = \theta_{\text{wall}}(x, t) \times \theta_{\text{wall}}(y, t) \times \theta_{\text{wall}}(z, t)$

The cumulative heat transfer fraction $Q/Q_{\max}$ does **not** multiply directly; instead, the remaining uncooled energy fractions multiply: $1 - (Q/Q_{\max})_{\text{2D}} = [1 - (Q/Q_{\max})_1][1 - (Q/Q_{\max})_2]$, which expands to *(Çengel §11-4, p. 507)*:

$$\left(\frac{Q}{Q_{\max}}\right)_{\text{2D}} = \left(\frac{Q}{Q_{\max}}\right)_1 + \left(\frac{Q}{Q_{\max}}\right)_2\left[1 - \left(\frac{Q}{Q_{\max}}\right)_1\right]$$

![[ext-trans-07-multidim-product-solution.webp|540]]
*Figure 7. Product-superposition decomposition of a short brass cylinder ($D = 10\text{ cm}$, $H = 12\text{ cm}$) into an infinite plane wall ($2L = 12\text{ cm}$) and an infinite cylinder ($r_0 = 5\text{ cm}$) for Worked Example 8.*

> [!example] Worked Example 8. Cooling of a Short Brass Cylinder (Çengel Ex. 11-8 and 11-9)
> A short brass cylinder ($D = 10\text{ cm}$, $H = 12\text{ cm}$, $k = 110\text{ W/m}\cdot{}^\circ\text{C}$, $\rho = 8530\text{ kg/m}^3$, $c_p = 380\text{ J/kg}\cdot{}^\circ\text{C}$, $\alpha = 33.9 \times 10^{-6}\text{ m}^2/\text{s}$) initially at $T_i = 120^\circ\text{C}$ cools in air at $T_\infty = 25^\circ\text{C}$ with $h = 60\text{ W/m}^2\cdot{}^\circ\text{C}$. After $t = 15\text{ min}$, find (a) the center temperature, (b) the temperature at the center of the top face, and (c) the total heat transferred. *(Çengel Ex. 11-8 and 11-9, pp. 505-507)*
>
> **Basis:** Intersection of a plane wall ($2L = H = 12\text{ cm} \implies L = 0.06\text{ m}$) and an infinite cylinder ($r_0 = D/2 = 0.05\text{ m}$); $t = 15\text{ min} = 900\text{ s}$.
>
> **Step 1. Solve the 1-D plane wall ($L = 0.06\text{ m}$).**
> $$\text{Bi}_w = \frac{hL}{k} = \frac{(60)(0.06)}{110} = 0.03273, \qquad \text{Fo}_w = \frac{\alpha t}{L^2} = \frac{(33.9 \times 10^{-6})(900)}{(0.06)^2} = 8.475$$
> From the one-term plane-wall equation ($\lambda_{1,w} = 0.1799\text{ rad}$, $A_{1,w} = 1.0054$):
> $$\theta_{\text{wall}}(0, t) = 1.0054\,e^{-(0.1799)^2(8.475)} = 0.7642$$
> $$\theta_{\text{wall}}(L, t) = \theta_{\text{wall}}(0, t)\cos(0.1799\text{ rad}) = (0.7642)(0.9839) = 0.7518$$
> $$\left(\frac{Q}{Q_{\max}}\right)_w = 1 - (0.7642)\frac{\sin(0.1799)}{0.1799} = 0.2400$$
>
> **Step 2. Solve the 1-D infinite cylinder ($r_0 = 0.05\text{ m}$).**
> $$\text{Bi}_c = \frac{h r_0}{k} = \frac{(60)(0.05)}{110} = 0.02727, \qquad \text{Fo}_c = \frac{\alpha t}{r_0^2} = \frac{(33.9 \times 10^{-6})(900)}{(0.05)^2} = 12.204$$
> From the one-term cylinder equation ($\lambda_{1,c} = 0.2328\text{ rad}$, $A_{1,c} = 1.0068$, $J_1(0.2328) = 0.1156$):
> $$\theta_{\text{cyl}}(0, t) = 1.0068\,e^{-(0.2328)^2(12.204)} = 0.5198$$
> $$\left(\frac{Q}{Q_{\max}}\right)_c = 1 - 2(0.5198)\frac{0.1156}{0.2328} = 0.4838$$
>
> **Step 3. Combine by product superposition for parts (a) and (b).**
> $$\theta_{\text{short}}(0, 0, t) = \theta_{\text{wall}}(0, t)\,\theta_{\text{cyl}}(0, t) = (0.7642)(0.5198) = 0.3972$$
> $$T(0, 0, t) = 25 + (0.3972)(120 - 25) = 62.7^\circ\text{C}$$
> $$\theta_{\text{short}}(L, 0, t) = \theta_{\text{wall}}(L, t)\,\theta_{\text{cyl}}(0, t) = (0.7518)(0.5198) = 0.3908$$
> $$T(L, 0, t) = 25 + (0.3908)(120 - 25) = 62.1^\circ\text{C}$$
>
> **Step 4. Compute total heat transferred $Q$ for part (c).**
> $$m = \rho (\pi r_0^2 H) = (8530)\,\pi (0.05)^2 (0.12) = 8.039\text{ kg}$$
> $$Q_{\max} = m c_p (T_i - T_\infty) = (8.039\text{ kg})(0.380\text{ kJ/kg}\cdot{}^\circ\text{C})(120 - 25)^\circ\text{C} = 290.2\text{ kJ}$$
> $$\left(\frac{Q}{Q_{\max}}\right)_{\text{short}} = 0.2400 + 0.4838(1 - 0.2400) = 0.6076$$
> $$Q = (0.6076)(290.2\text{ kJ}) = 176.3\text{ kJ}$$
> *(Using graphical Heisler/Gröber charts, Çengel reports $T(0,0,t) = 63^\circ\text{C}$, $T(L,0,t) = 62.2^\circ\text{C}$, and $Q = 172\text{ kJ}$.)*[^cengel-11-9]
>
> > [!success] Answer
> > (a) Center temperature $T(0,0,t) = \mathbf{62.7^\circ\text{C}}$; (b) Top-face center temperature $T(L,0,t) = \mathbf{62.1^\circ\text{C}}$; (c) Total heat transferred $Q = \mathbf{176.3\text{ kJ}}$.

---

## 7. Self-checks

> [!question]- 1. Why does the fin ODE produce hyperbolic functions instead of sines and cosines?
> The fin equation is $\theta'' - m^2\theta = 0$ rather than $\theta'' + m^2\theta = 0$. Explain mathematically and physically why the solution cannot oscillate.
>
> > [!success]- Answer
> > Mathematically, the characteristic equation $r^2 - m^2 = 0$ has real roots $r = \pm m$ (from [[Higher-Order Linear ODEs]]), yielding real exponentials $e^{\pm mx}$ or hyperbolic functions $\cosh(mx)$ and $\sinh(mx)$, never sines or cosines. Physically, an oscillating fin temperature would require heat to flow spontaneously from a cooler zone to a warmer zone, which violates the Second Law of Thermodynamics.

> [!question]- 2. When does adding fins to a hot wall actually reduce heat transfer?
> Suppose an engineer attaches thick stainless-steel fins ($k = 15\text{ W/m}\cdot\text{K}$, $t = 20\text{ mm}$) to a boiling-water tube with $h = 5000\text{ W/m}^2\cdot\text{K}$. Compute the long-fin effectiveness $\varepsilon_{\text{fin,long}}$ and interpret the result.
>
> > [!success]- Answer
> > For a straight rectangular fin, $p/A_c \approx 2/t = 2/0.020 = 100\text{ m}^{-1}$. Then
> > $$\varepsilon_{\text{fin,long}} = \sqrt{\frac{k p}{h A_c}} = \sqrt{\frac{(15)(100)}{5000}} = \sqrt{0.30} = 0.548 < 1$$
> > Because $\varepsilon_{\text{fin}} < 1$, the fins add more conduction resistance than convection area and actually **insulate** the tube. Heat transfer drops by almost half.

> [!question]- 3. Corrected length for a circular pin fin
> A circular copper pin fin of diameter $D = 8\text{ mm}$ and length $L = 60\text{ mm}$ convects heat from its tip as well as its sides. What is its corrected length $L_c$?
>
> > [!success]- Answer
> > For a circular pin fin, $A_c/p = (\pi D^2/4)/(\pi D) = D/4$. Therefore $L_c = L + D/4 = 60 + 8/4 = 62\text{ mm}$ (not $L + D/2 = 64\text{ mm}$, which is a common mistake).

> [!question]- 4. Biot number versus Nusselt number
> Both $\text{Bi} = h L_c / k$ and $\text{Nu} = h L_c / k$ have identical algebraic form. What is the physical difference between them?
>
> > [!success]- Answer
> > In the **Biot number**, $k$ is the thermal conductivity of the **solid** body, comparing internal solid conduction resistance to external fluid convection resistance. In the **Nusselt number**, $k$ is the thermal conductivity of the **fluid**, comparing convective heat transfer to pure conduction across a stagnant fluid layer.

> [!question]- 5. Lumped-capacitance $L_c$ versus Heisler chart radius $r_0$
> A solid steel sphere ($k = 40\text{ W/m}\cdot\text{K}$) of diameter $D = 60\text{ mm}$ cools in oil with $h = 300\text{ W/m}^2\cdot\text{K}$. Compute $\text{Bi}_{\text{lump}}$ and decide whether lumped capacitance is valid. If you used the Heisler sphere chart instead, what value of $1/\text{Bi}$ would you enter?
>
> > [!success]- Answer
> > Radius $r_0 = 0.030\text{ m}$. For lumped capacitance, $L_c = r_0/3 = 0.010\text{ m}$, so $\text{Bi}_{\text{lump}} = (300)(0.010)/40 = 0.075 \le 0.1$ (lumped capacitance **is valid**). On the Heisler sphere chart, $\text{Bi}_{\text{Heisler}} = h r_0/k = (300)(0.030)/40 = 0.225$, so you would enter $1/\text{Bi}_{\text{Heisler}} = 4.44$ (three times smaller than $1/\text{Bi}_{\text{lump}}$).

> [!question]- 6. Scaling the thermal time constant
> A $2\text{-mm}$ spherical thermocouple bead has a time constant of $\tau = 4.0\text{ s}$ in an air stream. If you replace it with a $1\text{-mm}$ bead of the same metal under the same $h$, what is the new time constant?
>
> > [!success]- Answer
> > Since $\tau = \rho c_p L_c / h = \rho c_p D / (6h)$, the time constant is directly proportional to diameter $D$. Halving the diameter halves the time constant to $\tau = 2.0\text{ s}$ and doubles the response speed.

> [!question]- 7. Semi-infinite solid penetration time scaling
> In a thick concrete slab subjected to a sudden surface temperature drop, it takes $30\text{ min}$ for a $10^\circ\text{C}$ temperature drop to reach a depth of $5\text{ cm}$. How long will it take for the same $10^\circ\text{C}$ drop to reach a depth of $15\text{ cm}$?
>
> > [!success]- Answer
> > Constant temperature means constant similarity variable $\eta = x/(2\sqrt{\alpha t})$, so $t \propto x^2$. Tripling the depth multiplies the time by $3^2 = 9$: $t_2 = 9(30\text{ min}) = 270\text{ min} = 4.5\text{ h}$.

---

## 8. Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Straight or Pin Fin Heat Loss and Efficiency
- **Spot it:** Keywords *fin*, *extended surface*, *pin fin*, *heat sink*, *fin efficiency*, or *fin effectiveness*, with $k$, $h$, $t$ (or $D$), $L$, $T_b$, and $T_\infty$ given.
- **3-Minute Steps:**
  1. Convert $L$, $t$, $D$ to meters. Compute $m = \sqrt{2h/(kt)}$ (plate) or $m = \sqrt{4h/(kD)}$ (pin).
  2. Compute $L_c = L + t/2$ (plate) or $L_c = L + D/4$ (pin), then evaluate $m L_c$.
  3. If $m L_c \ge 5$, use the long-fin formula $\dot{Q}_{\text{fin}} = \sqrt{hpkA_c}\,(T_b - T_\infty)$. Otherwise use $\dot{Q}_{\text{fin}} = \sqrt{hpkA_c}\,(T_b - T_\infty)\tanh(mL_c)$ and $\eta_{\text{fin}} = \tanh(mL_c)/(mL_c)$.
  4. For a finned array, sum $N\dot{Q}_{\text{fin}} + h A_{\text{unfin}}(T_b - T_\infty)$.
- **Traps & conventions:** Never confuse fin efficiency $\eta_{\text{fin}}$ (uses $A_{\text{fin}}$) with fin effectiveness $\varepsilon_{\text{fin}}$ (uses base area $A_b$). Never forget the factor of $2$ in $p = 2w$ for a plate fin convecting on both sides.
- **Sanity check:** $\eta_{\text{fin}}$ must lie strictly between $0$ and $1$; a good metallic fin in air typically has $\eta_{\text{fin}} \in [0.6, 0.98]$ and $\varepsilon_{\text{fin}} > 2$.

### Pattern 2: Lumped-Capacitance Cooling or Heating
- **Spot it:** Keywords *quenched*, *thermocouple*, *steel ball*, *time constant*, *how long to reach temperature $T$*, or *temperature after $t$ minutes*, with small dimensions or high $k$ / low $h$.
- **3-Minute Steps:**
  1. Compute $L_c = V/A_s$ ($L$ for half-thickness of slab, $r_0/2$ for cylinder, $r_0/3$ for sphere).
  2. Check $\text{Bi} = h L_c / k$. Proceed with lumped capacitance if $\text{Bi} \le 0.1$.
  3. Compute $b = h / (\rho c_p L_c)$ (keep $c_p$ in $\text{J/kg}\cdot\text{K}$, **not** $\text{kJ/kg}\cdot\text{K}$, to match $h$ in $\text{W/m}^2\cdot\text{K}$!).
  4. Apply $(T - T_\infty)/(T_i - T_\infty) = e^{-bt}$ to solve for $T$ or $t = -\frac{1}{b}\ln\!\left(\frac{T - T_\infty}{T_i - T_\infty}\right)$.
- **Traps & conventions:** Using $c_p$ in $\text{kJ/kg}\cdot\text{K}$ with $h$ in $\text{W/m}^2\cdot\text{K}$ makes $t$ off by a factor of $1000$. Using $D/3$ instead of $D/6$ for a sphere doubles $L_c$ and doubles $t$.
- **Sanity check:** $T(t)$ must always stay strictly between $T_i$ and $T_\infty$; if $t \approx \tau = 1/b$, about $63\%$ of the temperature change is complete.

### Pattern 3: One-Term Approximation and Heisler Charts
- **Spot it:** $\text{Bi}_{\text{lump}} > 0.1$, or the problem asks for **both** center temperature $T_0$ and surface temperature $T_s$ (or gives $\lambda_1, A_1$ or Heisler charts).
- **3-Minute Steps:**
  1. Switch to Heisler length: half-thickness $L$ for a slab, outer radius $r_0$ for a cylinder or sphere.
  2. Compute $\text{Bi} = hL/k$ (or $hr_0/k$) and $\text{Fo} = \alpha t / L^2$ (or $\alpha t / r_0^2$). Confirm $\text{Fo} > 0.2$.
  3. Read $\lambda_1, A_1$ from Table 11-1 (or read $\theta_0$ from the Heisler chart at $1/\text{Bi}$ and $\text{Fo}$).
  4. Compute $\theta_0 = A_1 e^{-\lambda_1^2 \text{Fo}}$, multiply by $\cos(\lambda_1 x/L)$ or $J_0(\lambda_1 r/r_0)$ (in **radians**) for off-center points, and recover $T = T_\infty + \theta(T_i - T_\infty)$.
- **Traps & conventions:** Entering the Heisler chart with $\text{Bi}$ instead of $1/\text{Bi}$, leaving the calculator in degrees instead of radians, or using full plate thickness $2L$ instead of half-thickness $L$.
- **Sanity check:** During cooling, $T_i > T_0 > T_s > T_\infty$; during heating, $T_i < T_0 < T_s < T_\infty$.

### Pattern 4: Semi-Infinite Solid and 2-D Product Solutions
- **Spot it:** Keywords *buried pipe*, *thick slab*, *ground/soil*, *error function*, or a *short cylinder / rectangular block*.
- **3-Minute Steps:**
  1. For a semi-infinite solid at constant $T_s$, form $(T - T_i)/(T_s - T_i) = \text{erfc}(\eta)$ (or $(T - T_s)/(T_i - T_s) = \text{erf}(\eta)$), read $\eta$, and solve $x = 2\eta\sqrt{\alpha t}$.
  2. For a short cylinder ($D, H$) or rectangular bar ($a \times b$), compute each 1-D dimensionless temperature $\theta_1, \theta_2$ separately, multiply $\theta_{\text{2D}} = \theta_1 \theta_2$, and then convert back to $T = T_\infty + \theta_{\text{2D}}(T_i - T_\infty)$.
- **Traps & conventions:** Never multiply raw temperatures $T_1 \times T_2$; multiply only the **dimensionless ratios** $\theta_1 \times \theta_2$. Never add $(Q/Q_{\max})_1 + (Q/Q_{\max})_2$ directly (that can exceed $1.0$!).
- **Sanity check:** Every $\theta$ and every $Q/Q_{\max}$ must lie strictly between $0$ and $1$.

---

## Appendix A. Formula sheet

| Category | Equation | Symbols / Units |
| :--- | :--- | :--- |
| 1-D fin ODE | $\dfrac{d^2\theta}{dx^2} - m^2\theta = 0$, $\quad m = \sqrt{\dfrac{hp}{k A_c}}$ | $\theta = T - T_\infty$ (${}^\circ\text{C}$), $m$ ($\text{m}^{-1}$) |
| Plate fin ($w \gg t$) / Pin fin ($D$) | $m_{\text{plate}} = \sqrt{\dfrac{2h}{kt}}$, $\quad m_{\text{pin}} = \sqrt{\dfrac{4h}{kD}}$ | $t, D$ in $\text{m}$ |
| Corrected fin length | $L_c = L + \dfrac{A_c}{p}$ ($L + t/2$ plate; $L + D/4$ pin) | $L_c$ in $\text{m}$ |
| Long fin ($mL \ge 5$) | $\dot{Q}_{\text{long}} = \sqrt{hpkA_c}\,(T_b - T_\infty)$, $\quad \theta/\theta_b = e^{-mx}$ | $\dot{Q}$ in $\text{W}$ |
| Adiabatic / corrected tip | $\dot{Q}_{\text{fin}} = \sqrt{hpkA_c}\,(T_b - T_\infty)\tanh(mL_c)$ | $\theta/\theta_b = \cosh[m(L_c - x)]/\cosh(mL_c)$ |
| Fin efficiency | $\eta_{\text{fin}} = \dfrac{\dot{Q}_{\text{fin}}}{h A_{\text{fin}}(T_b - T_\infty)} = \dfrac{\tanh(mL_c)}{mL_c}$ (uniform $A_c$) | Dimensionless ($0 < \eta_{\text{fin}} \le 1$) |
| Fin effectiveness | $\varepsilon_{\text{fin}} = \dfrac{\dot{Q}_{\text{fin}}}{h A_b(T_b - T_\infty)} = \dfrac{A_{\text{fin}}}{A_b}\eta_{\text{fin}}$ | Long fin: $\varepsilon_{\text{fin}} = \sqrt{kp/(hA_c)}$ |
| Overall surface efficiency | $\eta_o = 1 - \dfrac{A_{\text{fin,total}}}{A_{\text{total}}}(1 - \eta_{\text{fin}})$, $\quad R_{\text{t,o}} = \dfrac{1}{\eta_o h A_{\text{total}}}$ | $R_{\text{t,o}}$ in $\text{K/W}$ |
| Thermal diffusivity | $\alpha = \dfrac{k}{\rho c_p}$ | $\alpha$ in $\text{m}^2/\text{s}$ |
| Biot number (lumped) | $\text{Bi} = \dfrac{h L_c}{k}$, $\quad L_c = \dfrac{V}{A_s}$ | Valid when $\text{Bi} \le 0.1$ |
| Lumped temperature & time | $\dfrac{T(t) - T_\infty}{T_i - T_\infty} = e^{-bt} = e^{-t/\tau}$, $\quad b = \dfrac{h A_s}{\rho V c_p} = \dfrac{1}{\tau}$ | $\tau = R_{\text{conv}} C_{\text{th}}$ ($\text{s}$) |
| Lumped cumulative heat | $Q(t) = m c_p [T(t) - T_i] = Q_{\max}(1 - e^{-bt})$ | $Q$ in $\text{J}$ or $\text{kJ}$ |
| Fourier number (Heisler) | $\text{Fo} = \dfrac{\alpha t}{L^2}$ (wall) or $\dfrac{\alpha t}{r_0^2}$ (cyl/sph) | One-term valid for $\text{Fo} > 0.2$ |
| One-term center temperature | $\theta_0 = \dfrac{T_0 - T_\infty}{T_i - T_\infty} = A_1 e^{-\lambda_1^2 \text{Fo}}$ | $\lambda_1$ in **radians** |
| Semi-infinite (const. $T_s$) | $\dfrac{T(x,t) - T_s}{T_i - T_s} = \text{erf}\!\left(\dfrac{x}{2\sqrt{\alpha t}}\right)$, $\quad q''_s = \dfrac{k(T_s - T_i)}{\sqrt{\pi \alpha t}}$ | $\text{erfc}(\eta) = 1 - \text{erf}(\eta)$ |
| 2-D product superposition | $\theta_{\text{2D}} = \theta_1 \theta_2$, $\quad \left(\dfrac{Q}{Q_{\max}}\right)_{\text{2D}} = \left(\dfrac{Q}{Q_{\max}}\right)_1 + \left(\dfrac{Q}{Q_{\max}}\right)_2\left[1 - \left(\dfrac{Q}{Q_{\max}}\right)_1\right]$ | Intersecting 1-D shapes |

---

## Appendix B. Board traps

1. **Mixing $\text{kJ/kg}\cdot\text{K}$ with $\text{W/m}^2\cdot\text{K}$ in lumped capacitance:** Because $1\text{ W} = 1\text{ J/s}$, specific heat $c_p$ must be in $\text{J/kg}\cdot\text{K}$ (not $\text{kJ/kg}\cdot\text{K}$) inside $b = h/(\rho c_p L_c)$ and $\alpha = k/(\rho c_p)$.
2. **Using $L_c = V/A_s$ in Heisler charts or using $r_0$ in lumped capacitance:** Lumped capacitance uses $L_c = r_0/2$ (cylinder) and $r_0/3$ (sphere). Heisler charts and Table 11-1 use the full radius $r_0$ (and half-thickness $L$ for a slab).
3. **Entering Heisler charts with $\text{Bi}$ instead of $1/\text{Bi}$:** Çengel and Holman label Heisler curves by the reciprocal $1/\text{Bi} = k/(hL)$. Mixing them up flips conduction-limited and convection-limited regimes.
4. **Degree mode on the calculator in one-term formulas:** The eigenvalue $\lambda_1$ is always in **radians**. Evaluating $\cos(0.8603^\circ)$ instead of $\cos(0.8603\text{ rad})$ ruins the surface temperature.
5. **Full plate thickness $2L$ instead of half-thickness $L$:** A symmetrically heated $4\text{-cm}$ plate has $L = 2\text{ cm} = 0.02\text{ m}$. Using $0.04\text{ m}$ cuts $\text{Fo}$ by a factor of $4$ and doubles $\text{Bi}$.
6. **Confusing fin efficiency $\eta_{\text{fin}}$ with fin effectiveness $\varepsilon_{\text{fin}}$:** Efficiency divides by $h A_{\text{fin}} \theta_b$ (always $\le 1$); effectiveness divides by $h A_b \theta_b$ (must exceed $1$, ideally $\ge 2$).
7. **Using $D/2$ instead of $D/4$ in pin-fin corrected length:** For a plate fin, $A_c/p = t/2$, so $L_c = L + t/2$. For a circular pin fin, $A_c/p = D/4$, so $L_c = L + D/4$.
8. **Confusing Biot number with Nusselt number:** Both equal $h L_c / k$, but $\text{Bi}$ uses $k_{\text{solid}}$ while $\text{Nu}$ uses $k_{\text{fluid}}$.
9. **Assuming "99% of initial temperature difference" means $\theta/\theta_i = 0.99$:** Reaching $99\%$ of the step leaves $1\%$ remaining, so $\theta/\theta_i = 0.01$ (see Worked Example 3).
10. **Multiplying raw temperatures in 2-D product solutions:** Product superposition applies only to dimensionless excess ratios $\theta = (T - T_\infty)/(T_i - T_\infty)$, never to $T$ in ${}^\circ\text{C}$ or $\text{K}$.
11. **Adding $(Q/Q_{\max})_1 + (Q/Q_{\max})_2$ directly in 2-D cooling:** Direct addition double-counts the heat removed and can exceed $100\%$. Always use $Q_1 + Q_2(1 - Q_1)$.
12. **Applying the one-term approximation when $\text{Fo} < 0.2$:** At very short times ($\text{Fo} < 0.05$), the center has not yet felt the surface change; use the semi-infinite solid error-function model instead.

---

## Appendix C. Source index and figure specifications

### Source mapping

| Source | Pages / Sections | Where Used in This Pack |
| :--- | :--- | :--- |
| Çengel, *Introduction to Thermodynamics and Heat Transfer* (2nd ed., 2008) | Ch. 10 §10-6 (pp. 435-450; PDF pp. 440-452) | Sections 1-3 (fin ODE, 4 tip BCs, $L_c$, $\eta_{\text{fin}}$, $\varepsilon_{\text{fin}}$, Worked Example 2 / Ex. 10-12) |
| Çengel, *Introduction to Thermodynamics and Heat Transfer* (2nd ed., 2008) | Ch. 11 §11-1 (pp. 474-480; PDF pp. 479-485) | Section 4 (lumped capacitance, Biot number, Worked Example 3 / Ex. 11-1) |
| Çengel, *Introduction to Thermodynamics and Heat Transfer* (2nd ed., 2008) | Ch. 11 §11-2 (pp. 480-494; PDF pp. 485-502) | Section 5 (Table 11-1 one-term coefficients, Heisler/Gröber charts, Worked Examples 5-6 / Ex. 11-4, 11-5) |
| Çengel, *Introduction to Thermodynamics and Heat Transfer* (2nd ed., 2008) | Ch. 11 §11-3 to §11-4 (pp. 494-510; PDF pp. 502-516) | Section 6 (semi-infinite solids, Table 11-4 $\text{erf}/\text{erfc}$, product solutions, Worked Examples 7-8 / Ex. 11-6, 11-8, 11-9) |
| Holman, *Heat Transfer* (10th ed., 2009) | Ch. 2 §2-10 (pp. 46-58; PDF pp. 71-83) | Sections 1-3 (fin derivation, corrected length, Worked Example 1 / Ex. 2-9) |
| Holman, *Heat Transfer* (10th ed., 2009) | Ch. 4 §4-1 to §4-5 (pp. 139-168; PDF pp. 164-193) | Sections 4-6 (lumped cooling Worked Example 4 / Ex. 4-1, semi-infinite and Heisler conventions) |

### Figure inventory

| Figure File | Section | Description and Data Basis |
| :--- | :--- | :--- |
| `ext-trans-01-fin-control-volume.webp` | Section 1 | Differential control volume $dx$ of a straight fin with conduction/convection arrows paired with the dimensionless temperature decay curve ($mL = 1.5$). |
| `ext-trans-02-fin-tip-boundary-profiles.webp` | Section 2 | Left: Four tip boundary condition profiles at $mL = 1.5$. Right: Material conductivity comparison ($k = 401, 200, 54, 15\text{ W/m}\cdot\text{K}$) for a $3\text{-mm} \times 7.5\text{-cm}$ fin (Worked Example 1). |
| `ext-trans-03-fin-efficiency-curves.webp` | Section 3 | Left: Straight rectangular, triangular, and parabolic fin efficiency curves. Right: Exact modified Bessel-function efficiency curves for annular fins ($r_{2c}/r_1 = 1\text{ to }5$) with Worked Example 2 marked. |
| `ext-trans-04-biot-lumped-capacitance.webp` | Section 4 | Left: Internal slab temperature profiles for $\text{Bi} = 0.05, 1.0, 20$. Right: Lumped exponential decay curve marking $1\tau$, $3\tau$, and $4.61\tau$ (Worked Example 3). |
| `ext-trans-05-heisler-midplane-chart.webp` | Section 5 | Exact computed Heisler centerline chart for an infinite cylinder ($\theta_0$ vs. $\text{Fo}$ for $1/\text{Bi} = 0.01\text{ to }10$) with Worked Example 6 crosshair. |
| `ext-trans-06-semi-infinite-soil.webp` | Section 6 | Left: $\text{erf}(\eta)$ and $\text{erfc}(\eta)$ curves with Worked Example 7 point. Right: Soil temperature profiles vs. depth at $7, 30, 60, 90\text{ days}$ highlighting $x_{\min} = 0.80\text{ m}$. |
| `ext-trans-07-multidim-product-solution.webp` | Section 6 | Product-superposition diagram decomposing the short brass cylinder of Worked Example 8 into an infinite plane wall ($2L = 12\text{ cm}$) and an infinite cylinder ($r_0 = 5\text{ cm}$). |

[^cengel-10-12]: Çengel Ex. 10-12 reads $\eta_{\text{fin}} = 0.96$ from Fig. 10-43 and rounds $\dot{Q}_{\text{fin}} = 25.3\text{ W}$, $\dot{Q}_{\text{unfin}} = 1.6\text{ W}$, giving $\dot{Q}_{\text{total,fin}} = 5380\text{ W}$ and $\Delta\dot{Q} = 4843\text{ W/m}$. Exact Bessel-function evaluation gives $\eta_{\text{fin}} = 0.9608$, $\dot{Q}_{\text{total,fin}} = 5387\text{ W}$, and $\Delta\dot{Q} = 4850\text{ W/m}$ ($0.1\%$ difference).
[^cengel-11-4]: Çengel Ex. 11-4 reads $\theta_0 \approx 0.46$ and $\theta_s/\theta_0 \approx 0.99$ from the Heisler plane-wall charts and reports $T_s = 282^\circ\text{C}$. The exact one-term solution gives $\theta_0 = 0.4642$, $\theta_s = 0.4592$, and $T_s = 279.6^\circ\text{C}$, closely matching the lumped-capacitance value of $279.4^\circ\text{C}$.
[^cengel-11-5]: Çengel Ex. 11-5 reads $\theta_0 \approx 0.40$ from the Heisler cylinder chart and reports $T_0 = 360^\circ\text{C}$. The exact one-term Bessel solution gives $\theta_0 = 0.4107$ and $T_0 = 364.3^\circ\text{C}$ ($1.2\%$ difference due to chart reading).
[^cengel-11-6]: Çengel Ex. 11-6 obtains $x = 0.78\text{ m}$ from the graphical chart ($\eta \approx 0.36$) and $x = 0.80\text{ m}$ from Table 11-4 ($\eta \approx 0.37$). Exact inverse error function gives $\eta = 0.3708$ and $x = 0.801\text{ m}$.
[^cengel-11-9]: Çengel Ex. 11-8 and 11-9 read the graphical Heisler/Gröber charts ($\theta_{\text{wall}} \approx 0.8$, $\theta_{\text{cyl}} \approx 0.5$, $(Q/Q_{\max})_w \approx 0.23$, $(Q/Q_{\max})_c \approx 0.47$) and report $T(0,0,t) = 63^\circ\text{C}$ and $Q = 172\text{ kJ}$. Exact one-term evaluation gives $T(0,0,t) = 62.7^\circ\text{C}$ and $Q = 176.3\text{ kJ}$ ($2.5\%$ difference due to chart reading).
