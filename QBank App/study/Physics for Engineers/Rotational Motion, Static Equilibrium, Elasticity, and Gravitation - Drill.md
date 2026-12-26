---
type: drill-set
generated: drill_to_md
drill: phys-rotational-motion-static
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Physics for Engineers
semester: 1st Year - 2nd Semester
topic: "Rotational Motion, Static Equilibrium, Elasticity, and Gravitation"
companion: "[[Rotational Motion, Static Equilibrium, Elasticity, and Gravitation - Reviewer]]"
tags:
  - drill
---
# Rotational Motion, Static Equilibrium, Elasticity, and Gravitation - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Rotational Motion, Static Equilibrium, Elasticity, and Gravitation - Reviewer]].

## Formulas from memory

> [!question]- RMF1. Angular speed $\omega$ from shaft speed $N$ (rpm) and the four constant-$\alpha$ rotational kinematic equations
> $$\omega = \frac{2\pi N}{60}, \quad \omega_f = \omega_0 + \alpha t, \quad \theta = \omega_0 t + \frac{1}{2}\alpha t^2, \quad \omega_f^2 - \omega_0^2 = 2\alpha\theta, \quad \theta = \frac{1}{2}(\omega_0 + \omega_f)t$$ with $\theta$ in rad, $\omega$ in rad/s, and $\alpha$ in $\text{rad/s}^2$.

> [!question]- RMF2. Linear-angular coupling at radius $r$: arc length $s$, tangential speed $v$, tangential acceleration $a_t$, centripetal acceleration $a_c$, and total acceleration $a$
> $$s = r\theta, \quad v = r\omega, \quad a_t = r\alpha, \quad a_c = r\omega^2 = \frac{v^2}{r}, \quad a = \sqrt{a_t^2 + a_c^2}$$ with $\theta, \omega, \alpha$ in radian units.

> [!question]- RMF3. Mass moment of inertia $I$, radius of gyration $k$, and the Parallel-Axis Theorem
> $$I = \int r^2\,dm = mk^2 = \frac{W}{g}k^2, \qquad k = \sqrt{\frac{I}{m}}, \qquad I = I_{\text{cm}} + Md^2$$ with SI units $\text{kg}\cdot\text{m}^2$ and English units $\text{slug}\cdot\text{ft}^2$ ($g = 32.174\ \text{ft/s}^2$).

> [!question]- RMF4. Centroidal mass moments of inertia ($ML^2$) for a hoop, solid cylinder, hollow cylinder, solid sphere, hollow sphere, cone, and slender rod
> Hoop: $mR^2$; solid cylinder: $\frac{1}{2}mR^2$; hollow cylinder: $\frac{1}{2}m(R^2+r^2)$; solid sphere: $\frac{2}{5}mR^2$; hollow sphere: $\frac{2}{3}mR^2$; cone: $\frac{3}{10}mR^2$; slender rod: $\frac{1}{12}mL^2$ (CM) or $\frac{1}{3}mL^2$ (end).

> [!question]- RMF5. Torque $\boldsymbol{\tau}$, rotational Newton's Second Law, rotational kinetic energy $K_{\text{rot}}$, and shaft power $P$ (SI and English board factors)
> $$\boldsymbol{\tau} = \mathbf{r} \times \mathbf{F}, \quad \sum \tau = I\alpha, \quad K_{\text{rot}} = \frac{1}{2}I\omega^2, \quad P = T\omega = \frac{2\pi T N}{60}$$ with $P_{\text{kW}} = \dfrac{T_{\text{N}\cdot\text{mm}} N}{9.549 \times 10^6}$ and $P_{\text{hp}} = \dfrac{T_{\text{in.}\cdot\text{lb}_f} N}{63{,}025}$.

> [!question]- RMF6. Pure rolling incline race equations for $a_{\text{cm}}$, bottom speed $v_{\text{cm}}$, and minimum static friction coefficient $\mu_{s,\min}$ using shape factor $c = I_{\text{cm}}/(mR^2)$
> $$a_{\text{cm}} = \frac{g\sin\theta}{1 + c}, \qquad v_{\text{cm}} = \sqrt{\frac{2gh}{1 + c}}, \qquad \mu_{s,\min} = \frac{\tan\theta}{1 + 1/c}$$ independent of mass $m$ and radius $R$.

> [!question]- RMF7. Angular momentum $\mathbf{L}$, angular impulse $\mathbf{J}_{\text{ang}}$, conservation of angular momentum, and steady gyroscopic precession $\Omega$
> $$\mathbf{L} = \mathbf{r} \times \mathbf{p} = I\boldsymbol{\omega}, \quad \mathbf{J}_{\text{ang}} = \boldsymbol{\tau}_{\text{avg}}\Delta t = \Delta\mathbf{L}, \quad I_1\omega_1 = I_2\omega_2, \quad \Omega = \frac{\tau}{L} = \frac{Mgr_{\text{cm}}}{I\omega}$$

> [!question]- RMF8. Equations of 2D static equilibrium and axial, shear, and bulk Hooke's law deformation formulas
> $$\sum F_x = 0, \quad \sum F_y = 0, \quad \sum M_O = 0; \qquad \delta = \frac{PL}{AE}, \quad \delta_s = \frac{F_s t}{A_s G}, \quad B = -\frac{\Delta p}{\Delta V / V_0} = \frac{1}{\beta}$$

> [!question]- RMF9. Poisson's ratio $\nu$ and the isotropic elastic-moduli relation linking $E$, $G$, and $B$
> $$\nu = -\frac{\varepsilon_{\text{lat}}}{\varepsilon_{\text{long}}}, \qquad E = 2G(1 + \nu) = 3B(1 - 2\nu)$$ with $0 \le \nu < 0.5$ for stable isotropic solids.

> [!question]- RMF10. Variable-force axial elongation of a hanging uniform bar, a hanging cone, and a rod rotating about one end
> $$\delta_{\text{bar}} = \frac{\rho g L^2}{2E} = \frac{MgL}{2AE}, \qquad \delta_{\text{cone}} = \frac{\rho g L^2}{6E}, \qquad \delta_{\text{rot}} = \frac{\rho \omega^2 L^3}{3E}$$

> [!question]- RMF11. Newton's Law of Universal Gravitation, altitude gravity $g(h)$, gravitational potential energy $U(r)$, and escape speed $v_e$
> $$F = G\frac{m_1 m_2}{r^2}, \quad g(h) = \frac{GM}{(R + h)^2} = g_0\left(\frac{R}{R + h}\right)^2, \quad U(r) = -\frac{GMm}{r}, \quad v_e = \sqrt{\frac{2GM}{R}} = \sqrt{2g_0 R}$$ with $G = 6.67430 \times 10^{-11}\ \text{N}\cdot\text{m}^2/\text{kg}^2$.

> [!question]- RMF12. Kepler's 3rd Law, elliptical geometry ($a, e$), total orbital energy $E$, and the vis-viva equation
> $$T^2 = \frac{4\pi^2}{GM}a^3, \quad a = \frac{r_p + r_a}{2}, \quad e = \frac{r_a - r_p}{r_a + r_p}, \quad E = -\frac{GMm}{2a}, \quad v^2 = GM\left(\frac{2}{r} - \frac{1}{a}\right)$$


## Problems with fresh numbers

### RMP1

A flywheel of radius $r = 0.65\ \text{m}$ accelerates uniformly from $N_0 = 150\ \text{rpm}$ to $N_f = 1200\ \text{rpm}$ in $t_1 = 5.0\ \text{s}$, runs at constant speed for $t_2 = 8.0\ \text{s}$, and then decelerates uniformly to rest in $t_3 = 8.0\ \text{s}$.

> [!question]- Part 1. Find the Stage 1 angular acceleration $\alpha_1$ (in $\text{rad/s}^2$) and the total revolutions turned over all three stages.
> **Hint**
>
> Convert rpm to $\text{rad/s}$ via $\omega = 2\pi N/60$, then use $\alpha_1 = (\omega_f - \omega_0)/t_1$ and $\theta = \frac{1}{2}(\omega_0 + \omega_f)t$.
>
> **Work**
>
> $\omega_0 = 15.708\ \text{rad/s}$, $\omega_f = 125.664\ \text{rad/s}$, $\alpha_1 = (125.664 - 15.708)/5.0 = 21.99\ \text{rad/s}^2$; $\text{rev}_{\text{tot}} = 56.25 + 160.00 + 80.00 = 296.2\ \text{rev}$
>
> **Answer:** $alpha_1 = 21.99$ rad/s^2; $Total rev = 296.2$ rev

> [!question]- Part 2. Find the rim tangential acceleration $a_t$ and total acceleration magnitude $a$ (in $\text{m/s}^2$) just as Stage 1 finishes.
> **Hint**
>
> Use $a_t = r\alpha_1$, $a_c = r\omega_f^2$, and $a = \sqrt{a_t^2 + a_c^2}$.
>
> **Work**
>
> $a_t = (0.65)(21.991) = 14.29\ \text{m/s}^2$, $a_c = (0.65)(125.664)^2 = 10,264.4\ \text{m/s}^2$, $a = \sqrt{a_t^2 + a_c^2} = 10,264.4\ \text{m/s}^2$
>
> **Answer:** $a_t = 14.29$ m/s^2; $a = 10,264.4$ m/s^2

### RMP2

(a) A solid disk of mass $M_d = 18.0\ \text{kg}$ and radius $R = 0.35\ \text{m}$ carries two identical $m_w = 2.50\ \text{kg}$ point balance weights bolted symmetrically on opposite sides at $d_w = 0.245\ \text{m}$ from the center. (b) Separately, a cast-iron flywheel weighs $W = 1700\ \text{lb}_f$ with radius of gyration $k = 24\ \text{in.}$ and spins at $N = 450\ \text{rpm}$ ($g = 32.174\ \text{ft/s}^2$).

> [!question]- Part 1. For the composite disk (a), find $I_{\text{cm}}$ ($\text{kg}\cdot\text{m}^2$), $k_{\text{cm}}$ ($\text{m}$), and $I_{\text{rim}}$ ($\text{kg}\cdot\text{m}^2$) about a parallel axis through the rim.
> **Hint**
>
> $I_{\text{cm}} = \frac{1}{2}M_d R^2 + 2m_w d_w^2$, $k_{\text{cm}} = \sqrt{I_{\text{cm}}/M_{\text{tot}}}$, and $I_{\text{rim}} = I_{\text{cm}} + M_{\text{tot}} R^2$.
>
> **Work**
>
> $I_{\text{cm}} = 1.102 + 0.300 = 1.403\ \text{kg}\cdot\text{m}^2$, $k_{\text{cm}} = \sqrt{1.403/23.0} = 0.247\ \text{m}$, $I_{\text{rim}} = 1.403 + (23.0)(0.35)^2 = 4.220\ \text{kg}\cdot\text{m}^2$
>
> **Answer:** $I_cm = 1.403$ kg*m^2; $k_cm = 0.2469$ m; $I_rim = 4.220$ kg*m^2

> [!question]- Part 2. For the English flywheel (b), find its mass moment of inertia $I$ (in $\text{slug}\cdot\text{ft}^2$) and rotational kinetic energy $K$ (in $\text{ft}\cdot\text{lb}_f$).
> **Hint**
>
> Convert $k$ to ft ($k/12$), divide $W$ by $g = 32.174\ \text{ft/s}^2$ for slugs, and convert rpm to rad/s.
>
> **Work**
>
> $I = (1700/32.174)(24/12)^2 = 211.35\ \text{slug}\cdot\text{ft}^2$; $\omega = 47.124\ \text{rad/s}$; $K = \frac{1}{2}(211.35)(47.124)^2 = 234,669\ \text{ft}\cdot\text{lb}_f$
>
> **Answer:** $I = 211.35$ slug*ft^2; $K = 234,669$ ft*lbf

### RMP3

A solid cylindrical drum of mass $M = 8.0\ \text{kg}$ and radius $R = 0.25\ \text{m}$ rotates on horizontal bearings with constant resisting friction torque $\tau_f = 1.50\ \text{N}\cdot\text{m}$. A light cord wrapped around the drum supports a hanging block of mass $m = 9.0\ \text{kg}$ released from rest ($g = 9.81\ \text{m/s}^2$).

> [!question]- Part 1. Find the downward acceleration $a$ ($\text{m/s}^2$) of the block, the drum angular acceleration $\alpha$ ($\text{rad/s}^2$), and the cord tension $T$ ($\text{N}$).
> **Hint**
>
> Combine $mg - T = ma$ and $TR - \tau_f = I(a/R)$ with $I = \frac{1}{2}MR^2$ to get $a = (mg - \tau_f/R)/(m + M/2)$.
>
> **Work**
>
> $m_{\text{eff}} = 9.0 + 0.5(8.0) = 13.00\ \text{kg}$; $a = (9.0\times 9.81 - 1.50/0.25)/13.00 = 6.33\ \text{m/s}^2$; $\alpha = 6.330/0.25 = 25.32\ \text{rad/s}^2$; $T = 9.0(9.81 - 6.330) = 31.32\ \text{N}$
>
> **Answer:** $a = 6.330$ m/s^2; $alpha = 25.32$ rad/s^2; $T = 31.32$ N

> [!question]- Part 2. Find the drum angular speed $\omega$ (in $\text{rad/s}$) after the block falls $h = 2.50\ \text{m}$.
> **Hint**
>
> Use $v = \sqrt{2ah}$ and $\omega = v/R$.
>
> **Work**
>
> $v = \sqrt{2(6.330)(2.50)} = 5.626\ \text{m/s}$, $\omega = 5.626/0.25 = 22.50\ \text{rad/s}$
>
> **Answer:** $omega = 22.50$ rad/s

### RMP4

(a) A solid sphere ($c = 2/5$) and a thick-walled hollow cylinder ($r_i = 0.50R$) roll without slipping from rest down a $19^\circ$ incline of vertical height $h = 4.25\ \text{m}$ ($g = 9.81\ \text{m/s}^2$). (b) Separately, a drive shaft transmits $T = 600\ \text{N}\cdot\text{m}$ at $N = 1200\ \text{rpm}$ ($1\ \text{hp} = 746\ \text{W}$).

> [!question]- Part 1. Find the solid sphere's acceleration $a_{\text{sph}}$ ($\text{m/s}^2$), bottom speed $v_{\text{sph}}$ ($\text{m/s}$), and minimum static friction coefficient $\mu_{s,\min}$.
> **Hint**
>
> $c_{\text{hol}} = \frac{1}{2}(1 + (r_i/R)^2)$, $a = g\sin\theta/(1+c)$, $v = \sqrt{2gh/(1+c)}$, and $\mu_{s,\min} = \tan\theta/(1 + 1/c)$.
>
> **Work**
>
> $a_{\text{sph}} = 9.81\sin(19^\circ)/1.40 = 2.28\ \text{m/s}^2$, $v_{\text{sph}} = 7.72\ \text{m/s}$, $\mu_{s,\min} = \tan(19^\circ)/3.50 = 0.098$; $c_{\text{hol}} = 0.625$, $v_{\text{hol}} = 7.16\ \text{m/s}$
>
> **Answer:** $a_sph = 2.281$ m/s^2; $v_sph = 7.718$ m/s; $mu_s,min = 0.09838$

> [!question]- Part 2. Find the hollow cylinder's bottom speed $v_{\text{hol}}$ ($\text{m/s}$) and the drive shaft power in $\text{kW}$ and $\text{hp}$.
> **Hint**
>
> Use $P_{\text{kW}} = 2\pi T N / 60{,}000$ and $P_{\text{hp}} = P_{\text{W}} / 746$.
>
> **Work**
>
> $v_{\text{hol}} = \sqrt{2(9.81)(4.25)/(1 + 0.625)} = 7.16\ \text{m/s}$; $P = 2\pi(600)(1200)/60{,}000 = 75.40\ \text{kW} = 101.07\ \text{hp}$
>
> **Answer:** $v_hol = 7.163$ m/s; $P (kW) = 75.40$ kW; $P (hp) = 101.07$ hp

### RMP5

(a) A turntable ($I_t = 6.00\ \text{kg}\cdot\text{m}^2$) spins freely at $\omega_1 = 4.00\ \text{rad/s}$. A uniform solid disk ($m_d = 4.00\ \text{kg}$, $R_d = 0.40\ \text{m}$) drops coaxially from rest onto it and sticks without external torque. (b) Separately, a gyroscope rotor ($M_g = 2.20\ \text{kg}$, $k_g = 0.100\ \text{m}$) spins at $N = 3000\ \text{rpm}$ on a horizontal shaft pivoted at $r_{\text{cm}} = 0.140\ \text{m}$ from its CM ($g = 9.81\ \text{m/s}^2$).

> [!question]- Part 1. For the coaxial drop (a), find the final angular velocity $\omega_2$ ($\text{rad/s}$) and the kinetic energy lost $\Delta K_{\text{lost}}$ ($\text{J}$).
> **Hint**
>
> $I_d = \frac{1}{2}m_d R_d^2$, $\omega_2 = I_t\omega_1 / (I_t + I_d)$, and $\Delta K_{\text{lost}} = \frac{1}{2}I_t\omega_1^2 - \frac{1}{2}(I_t + I_d)\omega_2^2$.
>
> **Work**
>
> $I_d = 0.320\ \text{kg}\cdot\text{m}^2$, $\omega_2 = (6.00)(4.00)/6.320 = 3.80\ \text{rad/s}$; $\Delta K_{\text{lost}} = 48.00 - 45.57 = 2.43\ \text{J}$
>
> **Answer:** $omega_2 = 3.797$ rad/s; $Delta K_lost = 2.430$ J

> [!question]- Part 2. For the gyroscope (b), find the steady precession angular speed $\Omega$ in $\text{rad/s}$ and in $\text{rpm}$.
> **Hint**
>
> $I_g = M_g k_g^2$, $\omega = 2\pi N/60$, and $\Omega = M_g g r_{\text{cm}} / (I_g\omega)$.
>
> **Work**
>
> $I_g = 0.02200\ \text{kg}\cdot\text{m}^2$, $\omega = 314.16\ \text{rad/s}$, $\Omega = (2.20)(9.81)(0.140)/(0.02200\times 314.16) = 0.437\ \text{rad/s} = 4.17\ \text{rpm}$
>
> **Answer:** $Omega (rad/s) = 0.4372$ rad/s; $Omega (rpm) = 4.175$ rpm

### RMP6

A uniform horizontal boom $AB$ of length $L = 3.50\ \text{m}$ and mass $M_b = 100\ \text{kg}$ is hinged to a vertical wall at $A$ and held by a cable attached at $C$ ($x_c = 2.80\ \text{m}$ from $A$) anchored to the wall at $D$ ($y_d = 1.40\ \text{m}$ directly above $A$). A load of mass $m_L = 500\ \text{kg}$ hangs from tip $B$ ($g = 9.81\ \text{m/s}^2$; take $+x$ right and $+y$ up).

> [!question]- Part 1. Find the cable tension $T$ (in $\text{kN}$) and the pin reaction components $A_x$ and $A_y$ (in $\text{kN}$, keeping sign).
> **Hint**
>
> Sum moments about hinge $A$: $(T\sin\theta)x_c = W_b(L/2) + W_L L$, where $\sin\theta = y_d/\sqrt{x_c^2 + y_d^2}$. Then use $\sum F_x = 0$ and $\sum F_y = 0$.
>
> **Work**
>
> $\sin\theta = 0.4472$, $\cos\theta = 0.8944$; $T = (981.0\times 3.50/2 + 4,905.0\times 3.50)/(2.80\times 0.4472) = 15.08\ \text{kN}$; $A_x = 13.49\ \text{kN}$, $A_y = -0.858\ \text{kN}$
>
> **Answer:** $T = 15.08$ kN; $A_x = 13.49$ kN; $A_y = -0.8584$ kN

> [!question]- Part 2. Find the resultant pin reaction magnitude $R_A$ (in $\text{kN}$) and its signed angle $\phi_A = \tan^{-1}(A_y / A_x)$ (in degrees from $+x$).
> **Hint**
>
> $R_A = \sqrt{A_x^2 + A_y^2}$ and $\phi_A = \tan^{-1}(A_y / A_x)$.
>
> **Work**
>
> $R_A = \sqrt{(13.49)^2 + (-0.858)^2} = 13.52\ \text{kN}$; $\phi_A = \tan^{-1}(-0.858/13.49) = -3.64^\circ$
>
> **Answer:** $R_A = 13.52$ kN; $phi_A = -3.641$ deg

### RMP7

(a) A square bar ($60\ \text{mm} \times 60\ \text{mm}$, $L = 1.50\ \text{m}$, $E = 70\ \text{GPa}$, $\nu = 0.33$) carries an axial tension $P = 120\ \text{kN}$. (b) An isolation pad ($A_s = 0.020\ \text{m}^2$, $t = 40\ \text{mm}$, $G = 1.20\ \text{MPa}$) carries shear force $F_s = 5.50\ \text{kN}$. (c) Find seawater compression at depth $h = 3250\ \text{m}$ ($\rho = 1030\ \text{kg/m}^3$, $B_w = 2.20\ \text{GPa}$, $g = 9.81\ \text{m/s}^2$).

> [!question]- Part 1. For the square bar (a), find axial elongation $\delta_L$ ($\text{mm}$), signed lateral width change $\delta_w$ ($\text{mm}$), and shear modulus $G$ ($\text{GPa}$).
> **Hint**
>
> $\sigma = P/A$ ($1\ \text{MPa} = 1\ \text{N/mm}^2$), $\delta_L = \sigma L / E$, $\delta_w = -\nu\varepsilon_{\text{long}}w$, and $G = E/[2(1+\nu)]$.
>
> **Work**
>
> $\sigma = 33.33\ \text{MPa}$, $\delta_L = 0.714\ \text{mm}$, $\delta_w = -0.00943\ \text{mm}$, $G = 26.32\ \text{GPa}$ (and $B = 68.63\ \text{GPa}$)
>
> **Answer:** $delta_L = 0.7143$ mm; $delta_w = -0.009429$ mm; $G = 26.32$ GPa

> [!question]- Part 2. Find the pad shear displacement $\delta_s$ ($\text{mm}$) in (b) and the signed seawater fractional volume change $\Delta V/V_0$ (in $\%$) in (c).
> **Hint**
>
> $\delta_s = F_s t / (A_s G)$ and $\Delta V/V_0 = -\rho g h / B_w$.
>
> **Work**
>
> $\delta_s = 9.17\ \text{mm}$; $\Delta p = 32.84\ \text{MPa}$, $\Delta V/V_0 = -(32.84/2200)\times 100 = -1.49\%$
>
> **Answer:** $delta_s = 9.167$ mm; $Delta V/V_0 = -1.493$ %

### RMP8

Use $G = 6.67430 \times 10^{-11}\ \text{N}\cdot\text{m}^2/\text{kg}^2$, $M_E = 5.972 \times 10^{24}\ \text{kg}$, and $R_E = 6371\ \text{km}$. (a) Find gravitational acceleration $g(h)$ at altitude $h = 3400\ \text{km}$, and the exact maximum altitude $h_{\max}$ of a payload launched vertically from Earth's surface at $v_0 = 6.75\ \text{km/s}$ (no drag). (b) A satellite moves in an elliptical orbit with perigee $r_p = 6700\ \text{km}$ and apogee $r_a = 26000\ \text{km}$.

> [!question]- Part 1. For part (a), find $g(h)$ (in $\text{m/s}^2$) and the exact maximum altitude $h_{\max}$ (in $\text{km}$).
> **Hint**
>
> $g(h) = GM_E/(R_E + h)^2$ and $1/r_{\max} = 1/R_E - v_0^2/(2GM_E)$, with $h_{\max} = r_{\max} - R_E$.
>
> **Work**
>
> $g(h) = 4.175\ \text{m/s}^2$; $h_{\max} = r_{\max} - R_E = 3,648\ \text{km}$
>
> **Answer:** $g(h) = 4.175$ m/s^2; $h_max = 3,648$ km

> [!question]- Part 2. For the elliptical orbit (b), find its eccentricity $e$, perigee speed $v_p$ (in $\text{km/s}$), and orbital period $T$ (in hours).
> **Hint**
>
> $a = (r_p + r_a)/2$, $e = (r_a - r_p)/(r_a + r_p)$, $v_p = \sqrt{GM_E(2/r_p - 1/a)}$, and $T = 2\pi\sqrt{a^3/(GM_E)}$.
>
> **Work**
>
> $a = 16,350\ \text{km}$, $e = 0.5902$, $v_p = 9.73\ \text{km/s}$, $T = 5.78\ \text{h}$
>
> **Answer:** $e = 0.5902$; $v_p = 9.726$ km/s; $T = 5.780$ h


## Terms

> [!question]- RMT1. Mass moment of inertia ($I$) vs. area moment of inertia ($I_{\text{area}}$)
> Mass moment of inertia ($I = \int r^2\,dm$, dimensions $ML^2$) measures resistance to angular acceleration about an axis. Area moment of inertia ($I_{\text{area}} = \int y^2\,dA$, dimensions $L^4$) measures a cross-section's geometric resistance to beam bending.

> [!question]- RMT2. Radius of gyration ($k$)
> The radial distance from a rotation axis at which a body's entire mass $m$ could be concentrated as a thin ring without changing its moment of inertia ($I = mk^2$, so $k = \sqrt{I/m}$).

> [!question]- RMT3. Couple
> Two equal, parallel, oppositely directed forces separated by a perpendicular distance $d$, producing a pure moment $M = Fd$ with zero net resultant force.

> [!question]- RMT4. Pure rolling without slipping (and instantaneous center of zero velocity)
> Rolling motion in which the ground contact point has zero instantaneous velocity ($v_{\text{cm}} = R\omega$, $a_{\text{cm}} = R\alpha$), so static friction supplies rolling torque without dissipating mechanical energy.

> [!question]- RMT5. Gyroscopic precession ($\Omega$)
> The steady horizontal sweep of a spinning rotor's axle caused by a perpendicular external gravity torque $\boldsymbol{\tau} = \mathbf{r}_{\text{cm}} \times M\mathbf{g}$, with rate $\Omega = \tau / L = Mgr_{\text{cm}} / (I\omega)$.

> [!question]- RMT6. Statically indeterminate structure
> A structure whose unknown support reactions outnumber the independent static equilibrium equations (more than 3 in 2D or 6 in 3D), requiring elastic deformation compatibility equations to solve.

> [!question]- RMT7. Center of gravity (CG), center of mass (CM), and centroid
> CG is the point through which the resultant weight acts regardless of orientation. It coincides with the CM whenever $g$ is uniform over the body, and both coincide with the geometric centroid (barycenter) when density is uniform.

> [!question]- RMT8. Proportional limit, elastic limit, yield point, and ultimate strength
> Proportional limit ends linear stress-strain behavior; elastic limit is the threshold of permanent plastic deformation; yield point begins rapid strain at nearly constant stress; ultimate strength is the peak stress on the engineering stress-strain curve.

> [!question]- RMT9. Ductility vs. malleability
> Ductility is a material's ability to undergo large plastic elongation under tension (drawn into wires), whereas malleability is its ability to deform plastically into thin sheets under compression.

> [!question]- RMT10. Perigee, apogee, eccentricity ($e$), and Newton's Shell Theorem
> Perigee ($r_p$) is a satellite's closest approach to Earth and apogee ($r_a$) is its farthest point; eccentricity $e = c/a$ measures orbital elongation. Newton's Shell Theorem states that a spherical mass attracts external bodies as a point mass at its center, while inside a uniform sphere only the enclosed mass pulls inward.


## Theory check

> [!question]- RMC1. Does mass moment of inertia $I$ of a solid cylinder depend on its angular speed $\omega$, run time, or length $L$ (at fixed mass $m$ and radius $R$)?
> No. $I = \frac{1}{2}mR^2$ depends solely on total mass and how that mass is distributed radially about the axis; $\omega$, run time, and cylinder length $L$ (for fixed $m$ and $R$) have zero effect.

> [!question]- RMC2. In a pure-rolling incline race from rest, why does a solid sphere beat a solid cylinder and a thin hoop regardless of mass $m$ or radius $R$?
> Both $m$ and $R$ cancel out of $a_{\text{cm}} = g\sin\theta / (1 + c)$, leaving only the dimensionless shape factor $c = I_{\text{cm}}/(mR^2)$. The solid sphere has the smallest $c$ ($0.40 < 0.50 < 1.00$), so less potential energy goes into rotation and more goes into translation.

> [!question]- RMC3. When a spinning skater pulls arms inward with zero external torque, $L$ stays constant while $K_{\text{rot}} = L^2/(2I)$ rises. Where does the extra kinetic energy come from, and what happens in a coaxial disk drop?
> Pulling mass inward against outward inertia requires an inward force through a radial displacement, so internal muscles do positive mechanical work ($W_{\text{int}} = \Delta K > 0$). In a coaxial disk drop, internal sliding friction dissipates kinetic energy as heat while total $L$ stays conserved.

> [!question]- RMC4. How does doubling a gyroscope rotor's spin speed $\omega$ affect its steady precession rate $\Omega$?
> It halves $\Omega$. Because $\Omega = Mgr_{\text{cm}} / (I\omega)$, faster spin increases spin angular momentum $L = I\omega$, which makes the axle sweep horizontally more slowly.

> [!question]- RMC5. If the force polygon of all external forces on a rigid beam closes ($\sum \mathbf{F} = \mathbf{0}$), is the beam guaranteed to be in static equilibrium?
> No. A closed force polygon ensures only translational equilibrium ($\sum \mathbf{F} = \mathbf{0}$). Two equal, opposite, non-collinear forces form a couple with zero net force yet a nonzero net moment ($\sum M \ne 0$).

> [!question]- RMC6. Why can a stable homogeneous isotropic solid never have Poisson's ratio $\nu \ge 0.50$?
> From $E = 3B(1 - 2\nu)$, as $\nu \to 0.50$ the bulk modulus $B \to \infty$ (incompressible), and for $\nu > 0.50$, $B$ becomes negative, meaning the solid would impossibly expand under hydrostatic compression.

> [!question]- RMC7. Why does $W = mgh$ overpredict the work required to lift a satellite from Earth's surface to altitude $h = R_E$ by a factor of 2?
> Gravity weakens as $1/r^2$ above the surface and drops to $g_0/4$ at $r = 2R_E$. Exact integration gives $\Delta U = GM_E m(1/R_E - 1/(2R_E)) = \frac{1}{2}mg_0 R_E$, which is half of the constant-$g$ estimate $mg_0 R_E$.

> [!question]- RMC8. In an elliptical orbit, where are satellite speed $v$ and gravitational potential energy magnitude $|U|$ maximized, and what determines total orbital energy $E$?
> Both $v$ and $|U|$ peak at perigee ($r = r_p$, closest to the central focus) because $r_p v_p = r_a v_a$ and $U = -GMm/r$. Total orbital energy $E = -GMm/(2a)$ depends only on the semi-major axis $a$, not on eccentricity $e$.
