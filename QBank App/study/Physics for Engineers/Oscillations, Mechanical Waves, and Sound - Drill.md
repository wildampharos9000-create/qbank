---
type: drill-set
generated: drill_to_md
drill: phys-oscillations-mechanical-waves-and
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Physics for Engineers
semester: 1st Year - 2nd Semester
topic: "Oscillations, Mechanical Waves, and Sound"
companion: "[[Oscillations, Mechanical Waves, and Sound - Reviewer]]"
tags:
  - drill
---
# Oscillations, Mechanical Waves, and Sound - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Oscillations, Mechanical Waves, and Sound - Reviewer]].

## Formulas from memory

> [!question]- OWF1. Hooke's law restoring force, SHM differential equation, angular frequency $\omega$ (SI and English $g_c$), period $T$, and frequency $f$
> $$F_x = -kx, \quad \ddot{x} + \omega^2 x = 0, \quad \omega = \sqrt{\frac{k}{m}}\;\text{(SI)} = \sqrt{\frac{k g_c}{m}}\;\text{(lb}_m\text{)}, \quad T = \frac{1}{f} = \frac{2\pi}{\omega}$$ with $g_c = 32.174\ \text{lb}_m\cdot\text{ft}/(\text{lb}_f\cdot\text{s}^2)$.

> [!question]- OWF2. SHM kinematics $x(t), v(t), a(t)$, peak values $v_{\max}, a_{\max}$, and initial-condition formulas for $A$ and $\phi$
> $$x = A\cos(\omega t + \phi), \quad v_{\max} = \omega A, \quad a_{\max} = \omega^2 A, \quad A = \sqrt{x_0^2 + \left(\frac{v_0}{\omega}\right)^2}, \quad \tan\phi = -\frac{v_0}{\omega x_0}$$ with $\cos\phi$ matching the sign of $x_0$ and $\sin\phi$ matching $-v_0$.

> [!question]- OWF3. Equivalent stiffness $k_{\text{eq}}$ for parallel and series springs, plus the vertical-spring static deflection shortcut for $\omega$ and $T$
> $$k_{\text{par}} = \sum k_i, \qquad \frac{1}{k_{\text{ser}} } = \sum \frac{1}{k_i}, \qquad \delta_{\text{st}} = \frac{mg}{k}, \qquad \omega = \sqrt{\frac{g}{\delta_{\text{st}} }}, \qquad T = 2\pi\sqrt{\frac{\delta_{\text{st}} }{g}}$$ with $\delta_{\text{st}}$ in $\text{m}$ or $\text{ft}$.

> [!question]- OWF4. Total mechanical energy $E$ of an undamped SHM oscillator and speed $v$ as a function of displacement $x$
> $$E = \frac{1}{2}mv^2 + \frac{1}{2}kx^2 = \frac{1}{2}kA^2 = \frac{1}{2}mv_{\max}^2, \qquad v = \pm\omega\sqrt{A^2 - x^2}$$ with $E$ in $\text{J}$ or $\text{ft}\cdot\text{lb}_f$.

> [!question]- OWF5. Small-angle periods of a simple pendulum, physical pendulum (with $L_{\text{eq}}$ and $d_{\min}$), and torsional pendulum
> $$T_{\text{simple}} = 2\pi\sqrt{\frac{L}{g}}, \quad T_{\text{phys}} = 2\pi\sqrt{\frac{I}{mgd}}\;\left(L_{\text{eq}} = \frac{I}{md},\; d_{\min} = \sqrt{\frac{I_{\text{cm}} }{m}}\right), \quad T_{\text{tor}} = 2\pi\sqrt{\frac{I}{\kappa}}$$ where $I = I_{\text{cm}} + md^2$ is about the pivot.

> [!question]- OWF6. Viscous underdamped frequency $\omega'$, critical damping $b_c$, damping ratio $\zeta$, logarithmic decrement $\delta$, and quality factor $Q$
> $$\gamma = \frac{b}{2m}, \quad \omega' = \sqrt{\omega_0^2 - \gamma^2}, \quad b_c = 2\sqrt{mk}, \quad \zeta = \frac{b}{b_c}, \quad \delta = \ln\left(\frac{x_n}{x_{n+1}}\right) \approx 2\pi\zeta, \quad Q = \frac{\omega_0 m}{b} = \frac{1}{2\zeta}$$ with amplitude envelope $A(t) = A_0 e^{-\gamma t}$.

> [!question]- OWF7. Steady-state forced oscillation amplitude $A(\omega_d)$ and resonant amplitude $A_{\text{res}}$ at $\omega_d = \omega_0$
> $$A(\omega_d) = \frac{F_0/k}{\sqrt{\left[1 - (\omega_d/\omega_0)^2\right]^2 + \left[2\zeta(\omega_d/\omega_0)\right]^2}}, \qquad A_{\text{res}} = \frac{F_0}{b\omega_0} = Q\left(\frac{F_0}{k}\right)$$ with driving force $F(t) = F_0\cos(\omega_d t)$.

> [!question]- OWF8. Traveling sinusoidal wave $y(x,t)$, wave speed $v$, 1D wave equation, taut-string wave speed, and average transmitted power $P_{\text{avg}}$
> $$y = A\cos(kx \mp \omega t + \phi), \quad v = \lambda f = \frac{\omega}{k} = \sqrt{\frac{T}{\mu}}, \quad \frac{\partial^2 y}{\partial t^2} = v^2\frac{\partial^2 y}{\partial x^2}, \quad P_{\text{avg}} = \frac{1}{2}\mu\omega^2 A^2 v$$ with $k = 2\pi/\lambda$ and $v = \sqrt{T g_c/\mu}$ for $\mu$ in $\text{lb}_m/\text{ft}$.

> [!question]- OWF9. Standing-wave equation from two counter-propagating waves, node spacing, and fixed-fixed string harmonic frequencies $f_n$
> $$y(x,t) = (2A\sin kx)\cos\omega t, \qquad \Delta x_{\text{node}} = \frac{\lambda}{2}, \qquad \lambda_n = \frac{2L}{n}, \qquad f_n = n\frac{v}{2L} = \frac{n}{2L}\sqrt{\frac{T}{\mu}}$$ for $n = 1, 2, 3, \dots$

> [!question]- OWF10. Speed of sound in fluids, slender solid rods, ideal gases (SI and English $g_c$), and dry-air linear approximation
> $$v_{\text{fluid}} = \sqrt{\frac{B}{\rho}}, \quad v_{\text{rod}} = \sqrt{\frac{E}{\rho}}, \quad v_{\text{gas}} = \sqrt{k R_{\text{sp}} T_K}\;\text{(SI)} = \sqrt{k g_c R_{\text{sp}} T_R}\;\text{(Eng)}, \quad v_{\text{air}} \approx 331.3 + 0.606\,T_C$$ in $\text{m/s}$ (or $\text{ft/s}$ for English).

> [!question]- OWF11. Sound pressure amplitude $\Delta p_{\max}$, isotropic intensity $I$, sound intensity level $\beta$, and distance-attenuation shortcut
> $$\Delta p_{\max} = \rho v \omega s_{\max}, \qquad I = \frac{P_{\text{avg}} }{4\pi r^2} = \frac{\Delta p_{\max}^2}{2\rho v}, \qquad \beta = 10\log_{10}\left(\frac{I}{I_0}\right), \qquad \beta_2 - \beta_1 = 20\log_{10}\left(\frac{r_1}{r_2}\right)$$ with $I_0 = 10^{-12}\ \text{W/m}^2$.

> [!question]- OWF12. Open-open and stopped pipe harmonics, beat frequency $f_{\text{beat}}$, Doppler shift $f'$, and supersonic Mach cone half-angle $\theta$
> $$f_{n,\text{open}} = n\frac{v}{2L}\;(n=1,2,3,\dots), \quad f_{n,\text{closed}} = n\frac{v}{4L}\;(n=1,3,5,\dots), \quad f_{\text{beat}} = |f_1 - f_2|, \quad f' = f\frac{v \pm v_o}{v \mp v_s}, \quad \sin\theta = \frac{v}{v_s} = \frac{1}{M}$$


## Problems with fresh numbers

### OWP1

A 0.40 kg block on a frictionless horizontal track is attached to a spring of stiffness $k = 320$ N/m. At $t = 0$, the block is at $x_0 = +5.0$ cm with initial velocity $v_0 = +1.10$ m/s. Use $x(t) = A\cos(\omega t + \phi)$ with $\phi \in (-\pi, \pi]$.

> [!question]- Part 1. Find the angular frequency $\omega$ (rad/s) and oscillation period $T$ (s).
> **Hint**
>
> $\omega = \sqrt{k/m}$ and $T = 2\pi/\omega$
>
> **Work**
>
> $\omega = \sqrt{ 320/0.40 } = 28.28\text{ rad/s}$, $T = 2\pi/28.28 = 0.2221\text{ s}$
>
> **Answer:** $\omega = 28.28$ rad/s; $T = 0.2221$ s

> [!question]- Part 2. Find the amplitude $A$ (cm) and phase constant $\phi$ (rad).
> **Hint**
>
> $A = \sqrt{x_0^2 + (v_0/\omega)^2}$ and $\tan\phi = -v_0/(\omega x_0)$ in Q4 since $x_0 > 0$ and $v_0 > 0$
>
> **Work**
>
> $A = \sqrt{(0.050)^2 + (1.10/28.28)^2} = 0.0633\text{ m} = 6.33\text{ cm}$; $\phi = \arctan(-1.10/(28.28\times0.050)) = -0.6611\text{ rad}$
>
> **Answer:** $A = 6.334$ cm; $\phi = -0.6611$ rad

> [!question]- Part 3. Find the maximum speed $v_{\max}$ (m/s) and total mechanical energy $E$ (J).
> **Hint**
>
> $v_{\max} = \omega A$ and $E = \frac{1}{2}kA^2$ with $A$ in meters
>
> **Work**
>
> $v_{\max} = (28.28)(0.0633) = 1.792\text{ m/s}$, $E = 0.5(320)(0.0633)^2 = 0.642\text{ J}$
>
> **Answer:** $v_{\max} = 1.792$ m/s; $E = 0.6420$ J

### OWP2

Two springs with stiffnesses $k_1 = 8.0\ \text{lb}_f/\text{in}$ and $k_2 = 32.0\ \text{lb}_f/\text{in}$ are connected in series and hang vertically from a rigid beam. A $14.0\ \text{lb}_m$ block hangs from the lower spring at standard gravity ($g = 32.174\ \text{ft/s}^2$, $g_c = 32.174\ \text{lb}_m\cdot\text{ft}/(\text{lb}_f\cdot\text{s}^2)$). The block is pulled $2.50$ in below static equilibrium and released from rest.

> [!question]- Part 1. Find the equivalent stiffness $k_{\text{eq}}$ ($\text{lb}_f/\text{ft}$) and static deflection $\delta_{\text{st}}$ (in).
> **Hint**
>
> $k_{\text{eq}} = k_1 k_2/(k_1 + k_2)$ (multiply by $12$ for $\text{lb}_f/\text{ft}$) and $\delta_{\text{st}} = W/k_{\text{eq}}$
>
> **Work**
>
> $k_{\text{eq}} = (8.0\times32.0)/(8.0+32.0) = 6.400\ \text{lb}_f/\text{in} = 76.80\ \text{lb}_f/\text{ft}$; $\delta_{\text{st}} = 14.0/6.400 = 2.19\text{ in}$
>
> **Answer:** $k_{\text{eq}} = 76.80$ lbf/ft; $\delta_{\text{st}} = 2.188$ in

> [!question]- Part 2. Find the natural frequency $f$ (Hz) and period $T$ (s).
> **Hint**
>
> $\omega = \sqrt{k_{\text{eq}} g_c / m}$, $f = \omega/(2\pi)$, $T = 1/f$
>
> **Work**
>
> $\omega = \sqrt{(76.80)(32.174)/14.0 } = 13.285\text{ rad/s}$, $f = 2.114\text{ Hz}$, $T = 0.4729\text{ s}$
>
> **Answer:** $f = 2.114$ Hz; $T = 0.4729$ s

> [!question]- Part 3. Find the maximum speed $v_{\max}$ (ft/s) as the block passes static equilibrium.
> **Hint**
>
> Convert $A$ to feet ($A/12$) before $v_{\max} = \omega A$
>
> **Work**
>
> $v_{\max} = (13.285)(2.50/12) = 2.768\text{ ft/s}$
>
> **Answer:** $v_{\max} = 2.768$ ft/s

### OWP3

A uniform slender rod of mass $m = 3.0$ kg and length $L = 1.50$ m is pivoted about a horizontal pin located $d = 0.40$ m from its center of mass. Use $g = 9.81\ \text{m/s}^2$.

> [!question]- Part 1. Find the rotational inertia $I$ about the pivot ($\text{kg}\cdot\text{m}^2$) and equivalent simple-pendulum length $L_{\text{eq}}$ (m).
> **Hint**
>
> $I = \frac{1}{12}mL^2 + md^2$ and $L_{\text{eq}} = I/(md)$
>
> **Work**
>
> $I = \frac{1}{12}(3.0)(1.50)^2 + (3.0)(0.40)^2 = 1.042\ \text{kg}\cdot\text{m}^2$, $L_{\text{eq}} = 1.042/(3.0\times0.40) = 0.869\text{ m}$
>
> **Answer:** $I = 1.042$ kg*m^2; $L_{\text{eq}} = 0.8687$ m

> [!question]- Part 2. Find the small-angle oscillation period $T$ (s).
> **Hint**
>
> $T = 2\pi\sqrt{L_{\text{eq}}/g}$
>
> **Work**
>
> $T = 2\pi\sqrt{ 0.869/9.81} = 1.870\text{ s}$
>
> **Answer:** $T = 1.870$ s

> [!question]- Part 3. Find the pivot offset $d_{\min}$ (m) from the CM that minimizes the period, and the resulting minimum period $T_{\min}$ (s).
> **Hint**
>
> $d_{\min} = \sqrt{I_{\text{cm}}/m} = L/\sqrt{12}$ and $T_{\min} = 2\pi\sqrt{2 d_{\min}/g}$
>
> **Work**
>
> $d_{\min} = 1.50/\sqrt{12} = 0.4330\text{ m}$, $T_{\min} = 2\pi\sqrt{2(0.4330)/9.81} = 1.867\text{ s}$
>
> **Answer:** $d_{\min} = 0.4330$ m; $T_{\min} = 1.867$ s

### OWP4

A $1.00$ kg machine mount is modeled by a spring of stiffness $k = 600$ N/m and a linear viscous dashpot with damping coefficient $b = 2.00\ \text{N}\cdot\text{s/m}$.

> [!question]- Part 1. Find the undamped angular frequency $\omega_0$ (rad/s) and damped angular frequency $\omega'$ (rad/s).
> **Hint**
>
> $\omega_0 = \sqrt{k/m}$, $\gamma = b/(2m)$, and $\omega' = \sqrt{\omega_0^2 - \gamma^2}$
>
> **Work**
>
> $\omega_0 = \sqrt{ 600/1.00 } = 24.49\text{ rad/s}$, $\gamma = 2.00/(2\times1.00) = 1.000\text{ s}^{-1}$, $\omega' = \sqrt{ 24.49^2 - 1.000^2} = 24.474\text{ rad/s}$
>
> **Answer:** $\omega_0 = 24.49$ rad/s; $\omega' = 24.474$ rad/s

> [!question]- Part 2. Find the damping ratio $\zeta$ and quality factor $Q$.
> **Hint**
>
> $b_c = 2\sqrt{mk}$, $\zeta = b/b_c$, and $Q = 1/(2\zeta)$
>
> **Work**
>
> $b_c = 2\sqrt{ 1.00\times600 } = 48.99\ \text{N}\cdot\text{s/m}$, $\zeta = 2.00/48.99 = 0.0408$, $Q = 1/(2\times0.0408) = 12.25$
>
> **Answer:** $\zeta = 0.04082$; $Q = 12.25$

> [!question]- Part 3. Find the time $t$ (s) and number of cycles $N$ for the amplitude envelope to decay to $15\%$ of its initial value.
> **Hint**
>
> $e^{-\gamma t} = \text{fraction} \implies t = \ln(1/\text{fraction})/\gamma$ and $N = \omega' t/(2\pi)$
>
> **Work**
>
> $t = \ln(100/15)/1.000 = 1.897\text{ s}$, $N = (24.474)(1.897)/(2\pi) = 7.39\text{ cycles}$
>
> **Answer:** $t = 1.897$ s; $N = 7.390$ cycles

### OWP5

A transverse traveling wave on a taut wire of linear mass density $\mu = 6.0$ g/m is described by $y(x,t) = (0.0110\ \text{m})\cos(12.0x - 480t)$ ($x$ in m, $t$ in s). Later, a $0.80$ m segment of the same wire under the same tension is clamped at both ends and vibrates in harmonic mode $n = 4$.

> [!question]- Part 1. Find the traveling wavelength $\lambda$ (m), wave speed $v$ (m/s), and wire tension $T$ (N).
> **Hint**
>
> $\lambda = 2\pi/k$, $v = \omega/k$, and $T = \mu v^2$ (convert $\mu$ to $\text{kg/m}$)
>
> **Work**
>
> $\lambda = 2\pi/12.0 = 0.5236\text{ m}$, $v = 480/12.0 = 40.00\text{ m/s}$, $T = (0.00600)(40.00)^2 = 9.60\text{ N}$
>
> **Answer:** $\lambda = 0.5236$ m; $v = 40.00$ m/s; $T = 9.600$ N

> [!question]- Part 2. Find the maximum transverse particle speed $v_{y,\max}$ (m/s) and average transmitted power $P_{\text{avg}}$ (W) of the traveling wave.
> **Hint**
>
> $v_{y,\max} = \omega A$ and $P_{\text{avg}} = \frac{1}{2}\mu\omega^2 A^2 v$
>
> **Work**
>
> $v_{y,\max} = (480)(0.0110) = 5.28\text{ m/s}$, $P_{\text{avg}} = 0.5(0.00600)(480)^2(0.0110)^2(40.00) = 3.345\text{ W}$
>
> **Answer:** $v_{y,\max} = 5.280$ m/s; $P_{\text{avg}} = 3.345$ W

> [!question]- Part 3. For the clamped $0.80$ m segment in mode $n = 4$, find the standing-wave frequency $f_n$ (Hz) and distance between adjacent nodes $\Delta x_{\text{node}}$ (m).
> **Hint**
>
> $f_n = n v/(2L)$ and $\Delta x_{\text{node}} = \lambda_n/2 = L/n$
>
> **Work**
>
> $f_1 = 40.00/(2\times0.80) = 25.00\text{ Hz}$, $f_{ 4 } = 4(25.00) = 100.00\text{ Hz}$, $\Delta x_{\text{node}} = 0.80/4 = 0.2000\text{ m}$
>
> **Answer:** $f_n = 100.00$ Hz; $\Delta x_{\text{node}} = 0.2000$ m

### OWP6

An organ pipe of effective length $L_1 = 1.10$ m operates in dry air at $35.0^\circ\text{C}$ ($k = 1.40$, $R = 287\ \text{J/(kg}\cdot\text{K)} = 53.342\ \text{ft}\cdot\text{lb}_f/(\text{lb}_m\cdot^\circ\text{R})$, $g_c = 32.174$). A second open-open pipe has effective length $L_2 = 1.112$ m.

> [!question]- Part 1. Find the ideal-gas speed of sound in this air in SI ($v_{\text{SI}}$, m/s) and in English units ($v_{\text{eng}}$, ft/s).
> **Hint**
>
> $v_{\text{SI}} = \sqrt{k R T_K}$ and $v_{\text{eng}} = \sqrt{k g_c R_{\text{eng}} T_R}$ with $T_K = T_C + 273.15$ and $T_R = (1.8 T_C + 32) + 459.67$
>
> **Work**
>
> $v_{\text{SI}} = \sqrt{(1.40)(287)(308.15)} = 351.9\text{ m/s}$, $v_{\text{eng}} = \sqrt{(1.40)(32.174)(53.342)(554.67)} = 1,154.4\text{ ft/s}$
>
> **Answer:** $v_{\text{SI}} = 351.9$ m/s; $v_{\text{eng}} = 1,154.4$ ft/s

> [!question]- Part 2. Using $v_{\text{SI}}$, find the fundamental frequency $f_{1,\text{open}}$ (Hz) when pipe 1 has both ends open, and the 1st overtone $f_{3,\text{closed}}$ (Hz) when one end is closed.
> **Hint**
>
> $f_{1,\text{open}} = v/(2L_1)$ and for a stopped pipe the 1st overtone is $n = 3$: $f_{3,\text{closed}} = 3v/(4L_1)$
>
> **Work**
>
> $f_{1,\text{open}} = 351.9/(2\times1.10) = 159.9\text{ Hz}$, $f_{3,\text{closed}} = 3(351.9)/(4\times1.10) = 239.9\text{ Hz}$
>
> **Answer:** $f_{1,\text{open}} = 159.9$ Hz; $f_{3,\text{closed}} = 239.9$ Hz

> [!question]- Part 3. Find the beat frequency $f_{\text{beat}}$ (Hz) when pipe 1 and pipe 2 sound together at their open-open fundamentals.
> **Hint**
>
> $f_{\text{beat}} = |f_{1,\text{open}} - v/(2L_2)|$
>
> **Work**
>
> $f_{1,b} = 351.9/(2\times1.112) = 158.22\text{ Hz}$, $f_{\text{beat}} = |159.94 - 158.22| = 1.73\text{ Hz}$
>
> **Answer:** $f_{\text{beat}} = 1.726$ Hz

### OWP7

A pile-driving hammer emits $P = 240$ W of acoustic power isotropically into open air (ignore ground reflections, $I_0 = 1.0 \times 10^{-12}\ \text{W/m}^2$).

> [!question]- Part 1. Find the sound intensity $I_1$ ($\text{W/m}^2$) and decibel level $\beta_1$ (dB) at distance $r_1 = 18.0$ m.
> **Hint**
>
> $I_1 = P/(4\pi r_1^2)$ and $\beta_1 = 10\log_{10}(I_1/I_0)$
>
> **Work**
>
> $I_1 = 240/(4\pi\times18.0^2) = 0.0589\ \text{W/m}^2$, $\beta_1 = 10\log_{10}(0.0589/10^{-12}) = 107.70\text{ dB}$
>
> **Answer:** $I_1 = 0.05895$ W/m^2; $\beta_1 = 107.70$ dB

> [!question]- Part 2. Find the intensity $I_2$ ($\text{W/m}^2$) and decibel level $\beta_2$ (dB) at double the distance, $r_2 = 36.0$ m.
> **Hint**
>
> Doubling distance quarters $I$ ($I_2 = I_1/4$) and lowers $\beta$ by $10\log_{10}(4) \approx 6.02\text{ dB}$
>
> **Work**
>
> $I_2 = 0.0589/4 = 0.0147\ \text{W/m}^2$, $\beta_2 = 107.70 - 6.02 = 101.68\text{ dB}$
>
> **Answer:** $I_2 = 0.01474$ W/m^2; $\beta_2 = 101.68$ dB

> [!question]- Part 3. Find the safe distance $r_3$ (m) at which the sound level drops to $90$ dB.
> **Hint**
>
> $I_3 = I_0 \times 10^{\beta_3/10}$ and $r_3 = \sqrt{P/(4\pi I_3)}$
>
> **Work**
>
> $I_3 = 10^{(90/10) - 12}$, $r_3 = \sqrt{ 240/(4\pi I_3)} = 138.2\text{ m}$
>
> **Answer:** $r_3 = 138.2$ m

### OWP8

Take the speed of sound in air as $v = 346$ m/s. An emergency vehicle emitting a $900$ Hz siren travels at $v_s = 22.0$ m/s directly toward an oncoming car moving at $v_o = 10.0$ m/s. Separately, a supersonic jet flies overhead in the same air at Mach $M = 1.25$.

> [!question]- Part 1. Find the siren frequency $f'_{\text{app}}$ (Hz) heard by the oncoming driver while approaching.
> **Hint**
>
> Approaching raises frequency: $f'_{\text{app}} = f(v + v_o)/(v - v_s)$
>
> **Work**
>
> $f'_{\text{app}} = 900\left(\frac{ 346 + 10.0 }{ 346 - 22.0 }\right) = 988.9\text{ Hz}$
>
> **Answer:** $f'_{\text{app}} = 988.9$ Hz

> [!question]- Part 2. Find the siren frequency $f'_{\text{rec}}$ (Hz) heard after the two vehicles pass and move apart.
> **Hint**
>
> Receding lowers frequency: $f'_{\text{rec}} = f(v - v_o)/(v + v_s)$
>
> **Work**
>
> $f'_{\text{rec}} = 900\left(\frac{ 346 - 10.0 }{ 346 + 22.0 }\right) = 821.7\text{ Hz}$
>
> **Answer:** $f'_{\text{rec}} = 821.7$ Hz

> [!question]- Part 3. Find the supersonic jet speed $v_{\text{jet}}$ (m/s) and Mach cone half-angle $\theta$ (deg).
> **Hint**
>
> $v_{\text{jet}} = M v$ and $\sin\theta = 1/M$
>
> **Work**
>
> $v_{\text{jet}} = (1.25)(346) = 432.5\text{ m/s}$, $\theta = \arcsin(1/1.25) = 53.13^\circ$
>
> **Answer:** $v_{\text{jet}} = 432.5$ m/s; $\theta = 53.13$ deg


## Terms

> [!question]- OWT1. Simple harmonic motion (SHM)
> Periodic oscillatory motion driven by a linear restoring force proportional to displacement and directed opposite to it ($F_x = -kx$, $\ddot{x} + \omega^2 x = 0$).

> [!question]- OWT2. Amplitude ($A$) and phase constant ($\phi$)
> $A > 0$ is the maximum displacement from equilibrium, and $\phi$ is the initial phase angle at $t = 0$ set by initial position $x_0$ and initial velocity $v_0$.

> [!question]- OWT3. Static equilibrium deflection ($\delta_{\text{st}}$)
> The steady stretch of a vertical spring under a hanging weight ($\delta_{\text{st}} = mg/k$ in SI); it shifts the equilibrium center downward without changing the oscillation period $T$.

> [!question]- OWT4. Physical pendulum and equivalent length ($L_{\text{eq}}$)
> A rigid body oscillating under gravity about a fixed horizontal axis offset by $d$ from its center of mass; $L_{\text{eq}} = I/(md)$ is the length of the simple pendulum with the same small-angle period (also the center-of-percussion distance).

> [!question]- OWT5. Torsional pendulum
> A rigid body of rotational inertia $I$ suspended on an elastic shaft with torsional stiffness $\kappa$ ($\tau = -\kappa\theta$), giving exact angular SHM ($T = 2\pi\sqrt{I/\kappa}$) without a small-angle approximation.

> [!question]- OWT6. Underdamped, critically damped, and overdamped regimes
> Free-decay regimes classified by $\zeta = b/b_c$ ($b_c = 2\sqrt{mk}$): underdamped ($\zeta < 1$, decaying oscillation), critically damped ($\zeta = 1$, fastest non-oscillatory return), and overdamped ($\zeta > 1$, sluggish non-oscillatory return).

> [!question]- OWT7. Quality factor ($Q$) and resonance
> $Q = 2\pi E / \Delta E_{\text{cycle}} = 1/(2\zeta)$ measures sharpness of oscillation; resonance occurs when external driving frequency $\omega_d$ nears natural frequency $\omega_0$, maximizing steady-state amplitude.

> [!question]- OWT8. Transverse vs. longitudinal mechanical wave
> In a transverse wave (taut string), particles oscillate perpendicular to wave propagation $\mathbf{v}$; in a longitudinal wave (sound in air), particles oscillate parallel to $\mathbf{v}$ as compressions and rarefactions.

> [!question]- OWT9. Standing wave, nodes, and antinodes
> A stationary interference pattern formed by two counter-propagating waves of equal frequency, speed, and amplitude; nodes have permanent zero amplitude ($\lambda/2$ apart) and antinodes oscillate at peak amplitude $2A$ midway between nodes.

> [!question]- OWT10. Sound intensity ($I$), decibel level ($\beta$), beats, and Mach cone
> $I$ is acoustic power per unit area ($\text{W/m}^2$); $\beta = 10\log_{10}(I/I_0)$ expresses $I$ in decibels; beats are loudness pulsations at $|f_1 - f_2|$; a Mach cone is the conical shock front behind a supersonic source ($M > 1$).


## Theory check

> [!question]- OWC1. How does moving from Earth to the Moon ($g_{\text{moon}} \approx g/6$) or an orbiting space station affect the period of a simple pendulum vs. a horizontal spring-mass oscillator?
> A simple pendulum ($T = 2\pi\sqrt{L/g}$) slows down by $\sqrt{6} \approx 2.45$ on the Moon and stops oscillating in orbit ($g_{\text{eff}} = 0$). A horizontal spring-mass oscillator ($T = 2\pi\sqrt{m/k}$) keeps the exact same period because $T$ does not depend on $g$.

> [!question]- OWC2. Two identical springs of stiffness $k$ support a mass $m$ in parallel ($T_{\text{par}}$), then are reconnected in series ($T_{\text{ser}}$). What is the ratio $T_{\text{ser}}/T_{\text{par}}$?
> Parallel gives $k_{\text{par}} = 2k$ and series gives $k_{\text{ser}} = k/2$. Because $T \propto 1/\sqrt{k_{\text{eq}} }$, $T_{\text{ser}}/T_{\text{par}} = \sqrt{2k/(k/2)} = 2$.

> [!question]- OWC3. In ideal SHM, what are the phase leads of velocity $v(t)$ and acceleration $a(t)$ relative to displacement $x(t)$, and at what displacement does $K = U$?
> Velocity leads displacement by $\pi/2\ \text{rad}$ ($90^\circ$) and acceleration leads displacement by $\pi\ \text{rad}$ ($180^\circ$, opposing $x$). Kinetic and potential energy are equal ($K = U = \frac{1}{2}E$) at $x = \pm A/\sqrt{2} \approx \pm 0.707 A$.

> [!question]- OWC4. When a mechanical wave passes from air ($340\ \text{m/s}$) into water ($1480\ \text{m/s}$), which wave quantity stays invariant and how do the others change?
> Frequency $f$ stays strictly invariant because the boundary oscillates at the incident rate. Wave speed $v$ and wavelength $\lambda = v/f$ increase proportionally by $1480/340 \approx 4.35$.

> [!question]- OWC5. What phase shift occurs upon reflection at a fixed end (or heavier medium) vs. a free end (or lighter medium), and does the transmitted wave invert?
> A fixed end (or heavier, slower medium $\mu_2 > \mu_1$) inverts the reflected wave by $\pi\ \text{rad}$ ($180^\circ$), whereas a free end (or lighter medium $\mu_2 < \mu_1$) reflects it upright ($0\ \text{rad}$ shift). The transmitted wave never inverts.

> [!question]- OWC6. Why is it false to say that two identical waves traveling in opposite directions always produce destructive interference?
> Two counter-propagating waves of equal frequency, speed, and amplitude form a standing wave $y = (2A\sin kx)\cos\omega t$: destructive interference holds permanently only at nodes ($\lambda/2$ apart), while constructive interference produces peak amplitude $2A$ at antinodes midway between them.

> [!question]- OWC7. How are displacement and pressure related at the closed end of a stopped pipe, and what happens to the fundamental frequency and overtones when one end of an open pipe is closed?
> Displacement and pressure are $90^\circ$ out of phase, so a closed end is a displacement node ($s = 0$) and a pressure antinode (peak $|\Delta p|$). Closing one end halves $f_1$ (from $v/2L$ to $v/4L$) and eliminates all even harmonics so the 1st overtone is $3f_1$.

> [!question]- OWC8. How does the decibel level change when four identical incoherent machines run together, and in the Doppler effect why does a moving source produce a larger upward shift than a moving observer at the same speed?
> Four identical sources multiply intensity by $4$, adding $10\log_{10}(4) = +6.02\ \text{dB}$ (never multiply or add dB directly). For equal speed $u$, a moving source toward a stationary observer gives $f/(1 - u/v)$, which exceeds $f(1 + u/v)$ for a moving observer.
