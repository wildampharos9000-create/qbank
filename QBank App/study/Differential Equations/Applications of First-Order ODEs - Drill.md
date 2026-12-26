---
type: drill-set
generated: drill_to_md
drill: de-applications-of-first-order-odes
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Differential Equations
semester: 2nd Year - 1st Semester
topic: "Applications of First-Order ODEs"
companion: "[[Applications of First-Order ODEs - Reviewer]]"
tags:
  - drill
---
# Applications of First-Order ODEs - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Applications of First-Order ODEs - Reviewer]].

## Formulas from memory

> [!question]- AFOF1. Cartesian orthogonal and isogonal (angle $\alpha$) trajectory slope replacements after eliminating $C$ from $F(x, y, C) = 0$
> Given $y' = f(x, y)$, Cartesian orthogonal trajectories satisfy $$\frac{dy}{dx} = -\frac{1}{f(x, y)}$$ and isogonal trajectories at constant angle $\alpha \ne 90^\circ$ satisfy $$\frac{dy}{dx} = \frac{f(x, y) + \tan\alpha}{1 - f(x, y)\tan\alpha}$$

> [!question]- AFOF2. Polar-coordinate orthogonal trajectory replacement for a family $F(r, \theta, C) = 0$
> After eliminating $C$ to obtain the family's polar ODE, replace $$\frac{dr}{d\theta} \longrightarrow -r^2\frac{d\theta}{dr}$$ (from $\tan\psi_1\tan\psi_2 = -1$ with $\tan\psi = r\,d\theta/dr$).

> [!question]- AFOF3. Exponential growth/decay ODE, closed-form solution, half-life / doubling time, and ratio form
> $$\frac{dQ}{dt} = kQ \implies Q(t) = Q_0 e^{kt}, \qquad \tau = \frac{\ln 2}{|k|}, \qquad \frac{Q(t)}{Q_0} = \left(\frac{Q_1}{Q_0}\right)^{t/t_1}$$ Continuous compounding uses the same form $P(t) = P_0 e^{rt}$.

> [!question]- AFOF4. Newton's law of cooling/heating ODE, constant-$T_m$ solution, and excess-temperature ratio identity
> $$\frac{dT}{dt} = k\bigl(T_m(t) - T\bigr) \quad (k > 0)$$ For constant $T_m$: $$T(t) = T_m + (T_0 - T_m)e^{-kt}, \qquad \frac{T(t) - T_m}{T_0 - T_m} = \left(\frac{T_1 - T_m}{T_0 - T_m}\right)^{t/t_1}$$ For drifting $T_m(t)$, solve $T' + kT = kT_m(t)$ with $\mu(t) = e^{kt}$.

> [!question]- AFOF5. Compartmental mixing-tank ODE for solute mass $Q(t)$, instantaneous volume $V(t)$, and integrating factors for constant vs. variable volume
> $$\frac{dQ}{dt} + \frac{r_o}{V(t)}Q = r_i c_i, \qquad V(t) = V_0 + (r_i - r_o)t$$ Constant volume ($r_i = r_o = r$): $\mu(t) = e^{(r/V_0)t}$. Variable volume ($r_i \ne r_o$): $\mu(t) = V(t)^{r_o/(r_i - r_o)}$. Concentration is $c(t) = Q(t)/V(t)$.

> [!question]- AFOF6. Second-order chemical reaction kinetics ODE ($A + B \to X$) and integrated solutions for $a \ne b$ and $a = b$
> $$\frac{dX}{dt} = k(a - X)(b - X), \qquad X(0) = 0$$ For $a \ne b$: $$\frac{1}{a - b}\ln\left|\frac{b(a - X)}{a(b - X)}\right| = kt$$ For $a = b$: $\dfrac{1}{a - X} - \dfrac{1}{a} = kt$, or $X(t) = \dfrac{a^2 kt}{1 + akt}$.

> [!question]- AFOF7. Verhulst logistic ODE, explicit solution $P(t)$, inflection point, and maximum sustainable harvest rate $H_{\max}$
> $$\frac{dP}{dt} = r\left(1 - \frac{P}{P^*}\right)P \implies P(t) = \frac{P^*}{1 + \left(\frac{P^* - P_0}{P_0}\right)e^{-rt}}$$ Inflection (peak growth rate) occurs at $P = P^*/2$, giving $H_{\max} = \dfrac{rP^*}{4}$.

> [!question]- AFOF8. Gompertz population ODE, explicit solution, and point of maximum growth rate
> $$\frac{dP}{dt} = rP\ln\left(\frac{K}{P}\right) \implies P(t) = K\exp\!\left(-e^{-rt}\ln\frac{K}{P_0}\right)$$ Its inflection point occurs at $P = K/e \approx 0.368K$.

> [!question]- AFOF9. Linear fluid drag ODE ($F_d = kv$), terminal velocity $v_T$, velocity $v(t)$, and distance $x(t)$ starting from rest
> $$m\frac{dv}{dt} = F_{\text{drive}} - kv, \qquad v_T = \frac{F_{\text{drive}} }{k}, \qquad m = \frac{W}{g}$$ From rest ($v_0 = 0$): $$v(t) = v_T\left(1 - e^{-(k/m)t}\right), \qquad x(t) = v_T\left[t - \frac{m}{k}\left(1 - e^{-(k/m)t}\right)\right]$$

> [!question]- AFOF10. Quadratic fluid drag ($F_d = \kappa v^2$): falling-from-rest velocity $v(t)$, terminal velocity $v_T$, and maximum upward height $y_m$
> Falling from rest ($m\,dv/dt = mg - \kappa v^2$): $$v(t) = v_T\tanh\!\left(\frac{gt}{v_T}\right), \qquad v_T = \sqrt{\frac{mg}{\kappa}}$$ Rising upward ($m v\,dv/dy = -mg - \kappa v^2$): $$y_m = \frac{m}{2\kappa}\ln\!\left(1 + \frac{\kappa v_0^2}{mg}\right)$$

> [!question]- AFOF11. Variable-gravity escape velocity $v_{\text{esc}}$ and uniform self-weight catenary equations ($y, s, T, a$)
> From $v\,dv/dr = -gR^2/r^2$: $$v_{\text{esc}} = \sqrt{2gR}$$ For a uniform self-weight cable ($dp/dx = (1/a)\sqrt{1 + p^2}$, $a = H/w$): $$y = a\cosh\left(\frac{x}{a}\right), \qquad s = a\sinh\left(\frac{x}{a}\right), \qquad T = wy$$

> [!question]- AFOF12. Torricelli's draining-tank ODE and full emptying times for a vertical cylinder, inverted cone, and sphere
> $$A_s(h)\frac{dh}{dt} = -C_d A_0\sqrt{2gh}, \qquad t = \frac{1}{C_d A_0\sqrt{2g}}\int_{h_2}^{h_1}\frac{A_s(h)}{\sqrt{h}}\,dh$$ Cylinder: $\dfrac{R^2}{C_d r_0^2}\sqrt{\dfrac{2h_1}{g}}$. Inverted cone: $\dfrac{2R^2}{5C_d r_0^2}\sqrt{\dfrac{2H}{g}}$. Full sphere: $\dfrac{16 R^{5/2}}{15 C_d r_0^2\sqrt{g}}$.

> [!question]- AFOF13. Series RL (DC and sinusoidal AC) and series RC (DC charging) ODEs, solutions from zero initial state, and time constants
> RL ($L\,di/dt + Ri = E$, $\tau = L/R$): DC $i(t) = \dfrac{E}{R}(1 - e^{-t/\tau})$; AC $E_0\sin(\omega t)$ gives $i(t) = \dfrac{E_0}{Z^2}\bigl(R\sin\omega t - \omega L\cos\omega t + \omega L\,e^{-Rt/L}\bigr)$ with $Z^2 = R^2 + (\omega L)^2$. RC ($R\,dq/dt + q/C = E$, $\tau = RC$): $q(t) = CE(1 - e^{-t/\tau})$ and $i(t) = \dfrac{E}{R}e^{-t/\tau}$.


## Problems with fresh numbers

### AFOP1

Two independent exponential processes obey $dQ/dt = kQ$. (a) A country's population doubles in 18 years. (b) A radioactive isotope has a half-life of 42 h.

> [!question]- Part 1. In how many years will the population reach 3 times its present size?
> **Hint**
>
> Use the ratio form $t = t_d \dfrac{\ln m}{\ln 2}$ without rounding $k$ midway.
>
> **Work**
>
> $t = 18 \cdot \dfrac{\ln(3)}{\ln 2} = 28.53\text{ yr}$
>
> **Answer:** $t_pop = 28.53$ yr

> [!question]- Part 2. How many hours does it take for 95% of the radioactivity to be dissipated?
> **Hint**
>
> 95% dissipated means $(100 - 95)\%$ remains, so $Q/Q_0 = 0.05$.
>
> **Work**
>
> $t = 42 \cdot \dfrac{\ln(1/0.05)}{\ln 2} = 181.52\text{ h}$
>
> **Answer:** $t_decay = 181.52$ h

### AFOP2

A thermometer initially reading 80 $^\circ\text{F}$ indoors is taken outside where the air temperature is 15 $^\circ\text{F}$. After 6 min outdoors, it reads 46 $^\circ\text{F}$. At $t = 12$ min, it is brought back indoors where the room temperature is fixed at 80 $^\circ\text{F}$.

> [!question]- Part 1. Find the thermometer reading when it is brought back indoors at $t = 12$ min.
> **Hint**
>
> Over equal intervals of 6 min, the excess temperature $T - T_{m1}$ multiplies by the same ratio $r = (T_1 - T_{m1})/(T_0 - T_{m1})$.
>
> **Work**
>
> $r = \dfrac{ 46 - 15 }{ 80 - 15 } = 0.4769$; $T(12) = 15 + (80 - 15)(0.4769)^2 = 29.78\ ^\circ\text{F}$
>
> **Answer:** $T_move = 29.78$ degF

> [!question]- Part 2. Find the thermometer reading 10 min after it is brought back indoors.
> **Hint**
>
> Reset $T_0 \leftarrow T_{\text{move}}$ and $T_m \leftarrow 80\ ^\circ\text{F}$, keeping the same cooling constant $k$ so $e^{-k\Delta t} = r^{\Delta t / t_1}$.
>
> **Work**
>
> $T_{\text{final}} = 80 + (29.78 - 80)(0.4769)^{ 10/6 } = 65.38\ ^\circ\text{F}$
>
> **Answer:** $T_final = 65.38$ degF

### AFOP3

A tank initially holds 240 L of fresh water ($Q_0 = 0$). Brine containing 2.5 kg/L of salt enters at 5 L/min, and the well-stirred mixture leaves at 3 L/min.

> [!question]- Part 1. Find the total mass of salt $Q(30)$ in the tank after 30 min.
> **Hint**
>
> With $V(t) = V_0 + (r_i - r_o)t$, solve $Q' + \dfrac{r_o}{V(t)}Q = r_i c_i$ using $\mu(t) = V(t)^{r_o/(r_i - r_o)}$ to get $Q(t) = c_i V(t)\left[1 - (V_0/V(t))^{r_i/(r_i - r_o)}\right]$.
>
> **Work**
>
> $V(30) = 240 + (5 - 3)(30) = 300\text{ L}$; $Q(30) = (2.5)(300)\left[1 - (240/300)^{ 2.50 }\right] = 320.67\text{ kg}$
>
> **Answer:** $Q = 320.67$ kg

> [!question]- Part 2. Find the salt concentration $c(30)$ in kg/L at $t = 30$ min.
> **Hint**
>
> Divide solute mass by the instantaneous volume $V(30) = 300$ L.
>
> **Work**
>
> $c(30) = \dfrac{Q(30)}{V(30)} = \dfrac{ 320.67 }{ 300 } = 1.069\text{ kg/L}$
>
> **Answer:** $c = 1.069$ kg/L

### AFOP4

A fish colony follows the Verhulst logistic model $\dfrac{dP}{dt} = 0.06\left(1 - \dfrac{P}{ 1200 }\right)P$ with initial population $P(0) = 280$ and $t$ in years.

> [!question]- Part 1. Find the time $t_1$ (in years) to reach the point of maximum growth rate ($P = P^*/2$).
> **Hint**
>
> At $P = P^*/2$, $\left(\dfrac{P^* - P_0}{P_0}\right)e^{-rt_1} = 1$, so $t_1 = \dfrac{1}{r}\ln\left(\dfrac{P^* - P_0}{P_0}\right)$.
>
> **Work**
>
> $\dfrac{P^* - P_0}{P_0} = 3.286$; $t_1 = \dfrac{\ln(3.286)}{ 0.06 } = 19.83\text{ yr}$
>
> **Answer:** $t_1 = 19.83$ yr

> [!question]- Part 2. Find the time $t_2$ (in years) to reach $75\%$ of the carrying capacity ($P = 0.75P^*$).
> **Hint**
>
> At $P = 0.75P^*$, $1 + \left(\dfrac{P^* - P_0}{P_0}\right)e^{-rt_2} = \dfrac{4}{3}$, giving $t_2 = \dfrac{1}{r}\ln\left(3\dfrac{P^* - P_0}{P_0}\right)$.
>
> **Work**
>
> $t_2 = \dfrac{\ln(3 \times 3.286)}{ 0.06 } = 38.14\text{ yr}$
>
> **Answer:** $t_2 = 38.14$ yr

> [!question]- Part 3. Find the maximum sustainable constant harvest rate $H_{\max}$ (fish/yr).
> **Hint**
>
> Maximum sustainable yield equals the peak growth rate $H_{\max} = rP^*/4$.
>
> **Work**
>
> $H_{\max} = \dfrac{(0.06)(1200)}{4} = 18.00\text{ fish/yr}$
>
> **Answer:** $H_max = 18.00$ fish/yr

### AFOP5

A motorboat and its load weigh 2800 N (use $g = 9.81\text{ m/s}^2$). The propeller exerts a constant forward thrust of 140 N, and water resistance is numerically equal to $10.0v$ (in newtons, with $v$ in m/s). The boat starts from rest.

> [!question]- Part 1. Find the terminal velocity $v_T$ in m/s.
> **Hint**
>
> At terminal velocity, $dv/dt = 0$, so $F - kv_T = 0$.
>
> **Work**
>
> $v_T = \dfrac{F}{k} = \dfrac{ 140 }{ 10.0 } = 14.00\text{ m/s}$
>
> **Answer:** $v_T = 14.00$ m/s

> [!question]- Part 2. Find the speed $v(18)$ at $t = 18$ s.
> **Hint**
>
> Convert weight to mass $m = W/9.81$, then evaluate $v(t) = v_T(1 - e^{-(k/m)t})$.
>
> **Work**
>
> $m = 2800/9.81 = 285.42\text{ kg}$, $k/m = 0.0350\text{ s}^{-1}$; $v(18) = 14.00(1 - e^{-(0.0350)(18)}) = 6.55\text{ m/s}$
>
> **Answer:** $v = 6.549$ m/s

> [!question]- Part 3. Find the distance traveled $x(18)$ in meters during the first 18 s.
> **Hint**
>
> Integrate $v(t)$ from $0$ to $t$: $x(t) = v_T\left[t - \dfrac{m}{k}\left(1 - e^{-(k/m)t}\right)\right]$.
>
> **Work**
>
> $x(18) = 14.00\left[18 - \dfrac{1}{ 0.0350 }\left(1 - e^{-(0.0350)(18)}\right)\right] = 65.09\text{ m}$
>
> **Answer:** $x = 65.09$ m

### AFOP6

A spherical celestial body has radius $R = 800$ miles and surface gravitational acceleration equal to $0.38$ times Earth's surface gravity ($g_e = 32.2\text{ ft/s}^2$, $1\text{ mi} = 5280\text{ ft}$).

> [!question]- Part 1. Compute the surface gravitational acceleration $g_s$ in $\text{ft/s}^2$.
> **Hint**
>
> Multiply the given gravity ratio by $g_e = 32.2\text{ ft/s}^2$.
>
> **Work**
>
> $g_s = 0.38 \times 32.2 = 12.236\text{ ft/s}^2$
>
> **Answer:** $g_s = 12.236$ ft/s^2

> [!question]- Part 2. Determine the escape velocity $v_{\text{esc}}$ from its surface in mi/s.
> **Hint**
>
> Convert $g_s$ to $\text{mi/s}^2$ by dividing by $5280$, then evaluate $v_{\text{esc}} = \sqrt{2g_s R}$.
>
> **Work**
>
> $g_s = 12.236/5280 = 0.002317\text{ mi/s}^2$; $v_{\text{esc}} = \sqrt{2(0.002317)(800)} = 1.926\text{ mi/s}$
>
> **Answer:** $v_esc = 1.926$ mi/s

### AFOP7

A spherical tank of radius $R = 1.4$ m is completely full of water and drains through a circular orifice of radius $r_0 = 6.0$ cm at the bottom with discharge coefficient $C_d = 0.60$ (use $g = 9.81\text{ m/s}^2$).

> [!question]- Part 1. Find the time in minutes for the tank to empty completely (from $h = 2R$ to $h = 0$).
> **Hint**
>
> Convert $r_0$ to meters, apply $t_{\text{empty}} = \dfrac{16 R^{5/2}}{15 C_d r_0^2 \sqrt{g}}$, and divide by $60$ to get minutes.
>
> **Work**
>
> $r_0 = 0.0600\text{ m}$; $t_{\text{empty}} = \dfrac{16(1.4)^{2.5}}{15(0.60)(0.0600)^2\sqrt{9.81}} = 365.65\text{ s} = 6.09\text{ min}$
>
> **Answer:** $t_empty = 6.094$ min

> [!question]- Part 2. Find the time in minutes for the tank to become half empty (from $h = 2R$ to $h = R$).
> **Hint**
>
> Integrate $(2Rh - h^2)/\sqrt{h}$ from $R$ to $2R$ to get $R^{5/2}(16\sqrt{2} - 14)/15$, then divide by $C_d r_0^2\sqrt{2g}$ and $60$.
>
> **Work**
>
> $t_{\text{half}} = \dfrac{(1.4)^{2.5}(16\sqrt{2} - 14)/15}{(0.60)(0.0600)^2\sqrt{2(9.81)}} = 139.41\text{ s} = 2.32\text{ min}$
>
> **Answer:** $t_half = 2.324$ min

### AFOP8

A series RL circuit has resistance $R = 10\,\Omega$, inductance $L = 2.5$ H, and zero initial current $i(0) = 0$.

> [!question]- Part 1. If connected to a constant DC source $E = 120$ V, find the time constant $\tau$ (s) and current $i(0.10)$ (A).
> **Hint**
>
> Compute $\tau = L/R$ and $i(t) = (E/R)(1 - e^{-t/\tau})$.
>
> **Work**
>
> $\tau = 2.5/10 = 0.250\text{ s}$; $i(0.10) = (120/10)(1 - e^{-0.10/0.250 }) = 3.956\text{ A}$
>
> **Answer:** $tau = 0.2500$ s; $i_dc = 3.956$ A

> [!question]- Part 2. If connected instead to a sinusoidal AC source $E(t) = 120\sin(120t)$ V (with $\omega = 120$ rad/s), find the current $i(0.01)$ in A (keep calculator in radians).
> **Hint**
>
> Use $i(t) = \dfrac{E_0}{R^2 + (\omega L)^2}\bigl(R\sin\omega t - \omega L\cos\omega t + \omega L\,e^{-(R/L)t}\bigr)$ with $\omega t$ in radians.
>
> **Work**
>
> $Z^2 = 10^2 + (120 \cdot 2.5)^2 = 90,100.0$; $i(0.01) = 0.252\text{ A}$
>
> **Answer:** $i_ac = 0.2515$ A


## Terms

> [!question]- AFOT1. Orthogonal trajectories
> Two one-parameter families of plane curves that intersect every member of the other family at $90^\circ$ ($m_1 m_2 = -1$ in Cartesian coordinates; $\tan\psi_1\tan\psi_2 = -1$ in polar coordinates).

> [!question]- AFOT2. Isogonal trajectories
> Two one-parameter families of plane curves that intersect at a constant angle $\alpha \ne 90^\circ$, governed by $y' = (f + \tan\alpha)/(1 - f\tan\alpha)$.

> [!question]- AFOT3. Half-life ($\tau$) and doubling time ($t_d$)
> The constant time interval required for an exponentially decaying quantity to halve ($k < 0$) or an exponentially growing quantity to double ($k > 0$), both equal to $\ln(2)/|k|$.

> [!question]- AFOT4. Newton's law of cooling (and heating)
> The thermal relaxation model stating that an object's temperature rate of change $dT/dt$ is proportional to the temperature difference between the surroundings and the object: $dT/dt = k(T_m - T)$.

> [!question]- AFOT5. Well-stirred control volume assumption
> The mixing-tank modeling assumption that incoming solute disperses instantaneously so the tank concentration $c(t) = Q(t)/V(t)$ is spatially uniform and matches the outflow concentration.

> [!question]- AFOT6. Carrying capacity ($P^*$) and maximum sustainable yield ($H_{\max}$)
> In the Verhulst logistic model, $P^*$ is the stable upper equilibrium population supported by the environment, and $H_{\max} = rP^*/4$ is the peak growth rate (at $P = P^*/2$) that can be harvested continuously without collapse.

> [!question]- AFOT7. Terminal velocity ($v_T$)
> The asymptotic constant speed at which fluid drag balances the driving force ($mg$ or thrust $F$), making acceleration $dv/dt = 0$ ($v_T = F/k$ for linear drag; $v_T = \sqrt{mg/\kappa}$ for quadratic drag).

> [!question]- AFOT8. Escape velocity ($v_{\text{esc}}$)
> The minimum launch speed from a planet's surface (neglecting air drag) needed for a projectile under inverse-square gravity to move outward indefinitely with $v \to 0$ as $r \to \infty$: $v_{\text{esc}} = \sqrt{2gR}$.

> [!question]- AFOT9. Catenary vs. parabolic hanging cable
> A flexible cable carrying only its own uniform weight per unit arc length forms a catenary ($y = a\cosh(x/a)$), whereas a cable carrying a uniform load per unit horizontal distance (such as a suspension bridge deck) forms a parabola.

> [!question]- AFOT10. Discharge coefficient ($C_d$) and first-order electrical time constant ($\tau$)
> $C_d$ is the ratio of actual to ideal orifice discharge ($1.0$ ideal, about $0.6$ for a sharp-edged orifice due to vena contracta and head loss). $\tau$ is the DC decay timescale ($\tau = L/R$ for RL; $\tau = RC$ for RC), where rising steps reach $63.2\%$, $95.0\%$, and $99.3\%$ at $1\tau$, $3\tau$, and $5\tau$.


## Theory check

> [!question]- AFOC1. Why must you eliminate the arbitrary constant $C$ before replacing $y'$ with $-1/y'$ when finding orthogonal trajectories?
> Keeping $C$ fixes one individual curve from the family, so $-1/y'$ only gives slopes perpendicular to that single curve. Eliminating $C$ expresses the slope $y' = f(x, y)$ purely in coordinates $(x, y)$ for the entire family at once.

> [!question]- AFOC2. Why does polar orthogonality replace $dr/d\theta$ with $-r^2\,d\theta/dr$ rather than $-d\theta/dr$?
> Because polar arc length is $ds^2 = dr^2 + (r\,d\theta)^2$, the angle $\psi$ between the radius vector and tangent satisfies $\tan\psi = r\,d\theta/dr$. Imposing $\tan\psi_1\tan\psi_2 = -1$ introduces the $r^2$ metric factor.

> [!question]- AFOC3. A hot metal block cools from $100^\circ\text{C}$ to $70^\circ\text{C}$ in $10\text{ min}$ inside a $20^\circ\text{C}$ room. Will it cool from $70^\circ\text{C}$ to $40^\circ\text{C}$ in the next $10\text{ min}$?
> No, it takes longer than $10\text{ min}$. Equal time intervals multiply the excess temperature $\Delta T = T - 20$ by the same ratio ($50/80 = 5/8$), so after the next $10\text{ min}$, $T(20) = 20 + 50(5/8) = 51.25^\circ\text{C} > 40^\circ\text{C}$.

> [!question]- AFOC4. In a well-stirred tank with $r_i > r_o$ and constant inflow concentration $c_i$ (assuming no overflow), what happens to total solute mass $Q(t)$ versus concentration $c(t)$ as $t \to \infty$?
> Total solute mass $Q(t)$ grows without bound because the liquid volume $V(t) = V_0 + (r_i - r_o)t$ grows indefinitely, while the concentration $c(t) = Q(t)/V(t)$ approaches the finite inflow concentration $c_i$.

> [!question]- AFOC5. How do the inflection points of the Verhulst logistic and Gompertz models differ, and what happens if constant harvesting exceeds $H_{\max} = rP^*/4$ in a logistic population?
> The logistic S-curve inflects symmetrically at $P = P^*/2$, whereas the Gompertz curve inflects earlier at $P = K/e \approx 0.368K$. If $H > rP^*/4$, the logistic right-hand side has no real roots, $P'(t) < 0$ everywhere, and the population goes extinct in finite time.

> [!question]- AFOC6. Why must you change the drag sign between upward and downward motion under quadratic drag ($F_d = \kappa v^2$), and when should you substitute $dv/dt = v\,dv/dy$?
> Because $v^2$ is always nonnegative, drag opposes velocity only if its sign is written explicitly ($-\kappa v^2$ when rising with $v > 0$, $-\kappa v^2$ vs. $+mg$ when falling with downward positive). Substitute $dv/dt = v\,dv/dy$ whenever maximum height or impact speed is asked without needing time $t$.

> [!question]- AFOC7. Under Torricelli's law, how does doubling the orifice radius $r_0$ affect emptying time, and why does the top half of a full spherical tank drain faster than the bottom half?
> Emptying time scales as $1/A_0 \propto 1/r_0^2$, so doubling $r_0$ reduces emptying time to $1/4$. The top half drains faster (about $38.1\%$ of total time) because the hydrostatic head $h$ and efflux velocity $\sqrt{2gh}$ are larger in the upper half.

> [!question]- AFOC8. When a DC switch closes at $t = 0^+$ on an unenergized series RL circuit versus an uncharged series RC circuit, how do their initial currents and steady-state behaviors compare?
> The inductor resists sudden current change, so the RL circuit starts at $i(0^+) = 0$ and rises to $E/R$. The uncharged capacitor starts at $v_C(0^+) = 0$ (acting like a short circuit), so the RC circuit starts at maximum current $i(0^+) = E/R$ and decays to $0$ as charge approaches $CE$.
