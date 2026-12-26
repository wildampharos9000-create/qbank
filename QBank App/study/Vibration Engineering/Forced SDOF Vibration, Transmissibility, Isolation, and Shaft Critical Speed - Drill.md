---
type: drill-set
generated: drill_to_md
drill: vib-forced-sdof-vibration
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Vibration Engineering
semester: 3rd Year - 1st Semester
topic: "Forced SDOF Vibration, Transmissibility, Isolation, and Shaft Critical Speed"
companion: "[[Forced SDOF Vibration, Transmissibility, Isolation, and Shaft Critical Speed - Reviewer]]"
tags:
  - drill
---
# Forced SDOF Vibration, Transmissibility, Isolation, and Shaft Critical Speed - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Forced SDOF Vibration, Transmissibility, Isolation, and Shaft Critical Speed - Reviewer]].

## Formulas from memory

> [!question]- FSD1F1. Magnification factor $M(r)$ and phase lag $\phi(r)$ for a viscously damped forced SDOF system
> $$M(r) = \frac{1}{\sqrt{(1 - r^2)^2 + (2\zeta r)^2}}, \qquad \tan\phi = \frac{2\zeta r}{1 - r^2}$$ where $r = \omega/\omega_n$; add $180^\circ$ to $\tan^{-1}$ when $r > 1$.

> [!question]- FSD1F2. Exact resonance peak frequency ratios for displacement ($r_p$), velocity ($r_v$), and acceleration ($r_a$) under constant-amplitude harmonic forcing ($\zeta < 1/\sqrt{2}$)
> $$r_p = \sqrt{1 - 2\zeta^2} < 1, \qquad r_v = 1, \qquad r_a = \frac{1}{\sqrt{1 - 2\zeta^2}} > 1$$

> [!question]- FSD1F3. Damped resonant startup amplitude envelope $X_{\text{env}}(t)$ and cycles $N_{90}$ needed to reach $90\%$ of steady-state resonant amplitude
> $$X_{\text{env}}(t) \approx \frac{\delta_{\text{st}}}{2\zeta}\left(1 - e^{-\zeta\omega_n t}\right), \qquad N_{90} = \frac{-\ln(0.10)}{2\pi\zeta} \approx \frac{0.366}{\zeta}$$

> [!question]- FSD1F4. Half-power bandwidth relations for quality factor $Q$ and light damping ratio $\zeta$ ($\zeta \le 0.1$)
> $$Q = \frac{1}{2\zeta} \approx \frac{f_n}{f_2 - f_1} \implies \zeta \approx \frac{f_2 - f_1}{2f_n}$$ where $f_1, f_2$ are the frequencies at $0.707 M_{\max}$.

> [!question]- FSD1F5. Coulomb dry-friction critical breakaway force $F_{\text{crit}}$, steady-state amplitude $X$, and equivalent viscous damping $c_{\text{eq}}$
> $$F_{\text{crit}} = \frac{4}{\pi}\mu N, \qquad X = \frac{F_0/k}{|1 - r^2|}\sqrt{1 - \left(\frac{4\mu N}{\pi F_0}\right)^2}, \qquad c_{\text{eq}} = \frac{4\mu N}{\pi\omega X}$$

> [!question]- FSD1F6. Structural (hysteretic) damped steady-state amplitude $X$, phase angle $\phi$, and equivalent viscous damping $c_{\text{eq}}$ in terms of loss factor $\eta$
> $$X = \frac{F_0/k}{\sqrt{(1 - r^2)^2 + \eta^2}}, \qquad \tan\phi = \frac{\eta}{1 - r^2}, \qquad c_{\text{eq}} = \frac{\eta k}{\omega}$$

> [!question]- FSD1F7. Rotating unbalance steady-state amplitude ratio $MX/(m_0 e)$ and exact peak frequency ratio $r_p$
> $$\frac{MX}{m_0 e} = \frac{r^2}{\sqrt{(1 - r^2)^2 + (2\zeta r)^2}}, \qquad r_p = \frac{1}{\sqrt{1 - 2\zeta^2}} > 1$$

> [!question]- FSD1F8. ISO 21940-11 balance quality grade $G$ and permissible residual unbalance $U_{\text{per}}$
> $$G = e_{\text{per}}\omega \implies U_{\text{per}} = m_{\text{rotor}} e_{\text{per}} = \frac{m_{\text{rotor}} G}{\omega}$$ with $G$ in $\text{mm/s}$, $\omega$ in $\text{rad/s}$, and $e_{\text{per}}$ in $\text{mm}$.

> [!question]- FSD1F9. Force and displacement transmissibility $T_r$, relative base-excitation travel $Z/Y$, and transmitted force $F_T$ in base excitation
> $$T_r = \frac{F_T}{F_0} = \frac{X}{Y} = \sqrt{\frac{1 + (2\zeta r)^2}{(1 - r^2)^2 + (2\zeta r)^2}}, \qquad \frac{Z}{Y} = \frac{r^2}{\sqrt{(1 - r^2)^2 + (2\zeta r)^2}}, \qquad F_T = m\omega^2 X$$

> [!question]- FSD1F10. Undamped isolator frequency ratio $r$ and required static deflection $\delta_{\text{st}}$ for target transmissibility $T_r = 1 - \eta_{\text{iso}}$
> $$r = \sqrt{1 + \frac{1}{T_r}}, \qquad \delta_{\text{st}} = \frac{g}{\omega^2}\left(1 + \frac{1}{T_r}\right)$$

> [!question]- FSD1F11. Bearing series compliance $k_{\text{eff}}$ (two identical bearings of stiffness $k_b$) and axial thrust effect on shaft critical speed $N_{c,\text{axial}}$
> $$\frac{1}{k_{\text{eff}}} = \frac{1}{k_{\text{shaft}}} + \frac{1}{2k_b}, \qquad N_{c,\text{axial}} = N_c\sqrt{1 \mp \frac{P}{P_{\text{cr}}}}$$ with $P_{\text{cr}} = \pi^2 EI/L^2$ (minus for compression, plus for tension).

> [!question]- FSD1F12. Rayleigh upper bound and Dunkerley lower bound for a multi-rotor shaft (including bare shaft frequency $\omega_{00}$)
> $$\omega_{1,\text{Rayleigh}} = \sqrt{\frac{g\sum W_i y_i}{\sum W_i y_i^2}}, \qquad \frac{1}{\omega_{1,\text{Dunkerley}}^2} = \frac{1}{\omega_{00}^2} + \sum \frac{1}{\omega_{ii}^2}$$ where $\omega_{00} = \pi^2\sqrt{EI/(\rho A L^4)}$ for a uniform simply supported shaft.


## Problems with fresh numbers

### FSD1P1

A 15 kg reciprocating pump sub-assembly rests on elastic mounts with total stiffness $k = 7000$ N/m and viscous damping $c = 140$ N·s/m. A vertical harmonic force of amplitude $F_0 = 260$ N acts at $f = 4.2$ Hz.

> [!question]- Part 1. Find the steady-state displacement amplitude $X$ (mm) and phase lag $\phi$ (degrees).
> **Hint**
>
> $\omega_n = \sqrt{k/m}$, $\zeta = c/(2\sqrt{km})$, $r = 2\pi f/\omega_n$, $X = (F_0/k)M(r)$. Since $r > 1$, add $180^\circ$ to $\tan^{-1}[2\zeta r/(1 - r^2)]$.
>
> **Work**
>
> $\omega_n = 21.60\text{ rad/s}$, $\zeta = 0.216$, $r = 1.222$, $M(r) = 1.386$. $X = (260/7000)(1.386)(1000) = 51.5\text{ mm}$, $\phi = 180^\circ + \tan^{-1}[2(0.216)(1.222)/(1 - 1.222^2)] = 133.0^\circ$.
>
> **Answer:** $X = 51.46$ mm; $phi = 133.0$ deg

> [!question]- Part 2. Find the exact frequency $f_p$ (Hz) at which steady-state displacement peaks.
> **Hint**
>
> $r_p = \sqrt{1 - 2\zeta^2}$ and $f_p = r_p f_n$.
>
> **Work**
>
> $f_n = 3.438\text{ Hz}$, $f_p = (3.438)\sqrt{1 - 2(0.216)^2} = 3.27\text{ Hz}$.
>
> **Answer:** $f_p = 3.274$ Hz

> [!question]- Part 3. Find the number of cycles $N_{90}$ at resonance needed to reach $90\%$ of steady-state resonant amplitude starting from rest.
> **Hint**
>
> $1 - e^{-\zeta(2\pi N_{90})} = 0.90 \implies N_{90} = -\ln(0.10)/(2\pi\zeta)$.
>
> **Work**
>
> $N_{90} = \frac{-\ln(0.10)}{2\pi(0.216)} = 1.70\text{ cycles}$.
>
> **Answer:** $N_90 = 1.696$ cycles

### FSD1P2

A 45 kg machine slide rides on dry cast-iron ways ($\mu = 0.18$) tied to a spring of stiffness $k = 14000$ N/m. A harmonic force $F_0 = 140$ N drives the slide at frequency ratio $r = 0.65$. Use $g = 9.80665\text{ m/s}^2$.

> [!question]- Part 1. Find the critical harmonic force threshold $F_{\text{crit}}$ (N) above which resonant amplitude becomes unbounded.
> **Hint**
>
> $F_d = \mu mg$ and $F_{\text{crit}} = (4/\pi)F_d$.
>
> **Work**
>
> $F_d = (0.18)(45)(9.80665) = 79.43\text{ N}$, $F_{\text{crit}} = (4/\pi)(79.43) = 101.14\text{ N}$.
>
> **Answer:** $F_crit = 101.14$ N

> [!question]- Part 2. Find the steady-state displacement amplitude $X$ (mm) at $r = 0.65$.
> **Hint**
>
> $X = \frac{F_0/k}{|1 - r^2|}\sqrt{1 - (F_{\text{crit}}/F_0)^2}$.
>
> **Work**
>
> $X = \frac{140/14000}{|1 - 0.65^2|}\sqrt{1 - (101.14/140)^2} \times 1000 = 11.97\text{ mm}$.
>
> **Answer:** $X = 11.97$ mm

> [!question]- Part 3. Find the equivalent viscous damping coefficient $c_{\text{eq}}$ (N·s/m) at this operating point.
> **Hint**
>
> $\omega = r\sqrt{k/m}$ and $c_{\text{eq}} = 4F_d/(\pi\omega X)$ with $X$ in meters.
>
> **Work**
>
> $\omega = (0.65)\sqrt{14000/45} = 11.46\text{ rad/s}$, $c_{\text{eq}} = \frac{4(79.43)}{\pi(11.46)(11.97/1000)} = 736.8\text{ N}\cdot\text{s/m}$.
>
> **Answer:** $c_eq = 736.8$ N*s/m

### FSD1P3

A 140 kg industrial blower assembly rests on mounts of total stiffness $k = 24000$ N/m and damping ratio $\zeta = 0.18$. Its 30 kg impeller runs at $N = 1800$ rpm and carries a rotating unbalance of $m_0 = 0.10$ kg at radius $e = 80$ mm. The rotor is specified to ISO balance grade G6.3 ($G = 6.3$ mm/s).

> [!question]- Part 1. Find the steady-state amplitude $X$ (mm) at 1800 rpm and the exact run-up peak speed $N_p$ (rpm).
> **Hint**
>
> $X = (m_0 e/M)r^2/\sqrt{(1 - r^2)^2 + (2\zeta r)^2}$ and $N_p = N_n/\sqrt{1 - 2\zeta^2}$.
>
> **Work**
>
> $\omega_n = 13.09\text{ rad/s}$ ($N_n = 125.0\text{ rpm}$), $\omega = 188.5\text{ rad/s}$, $r = 14.397$. $X = 0.057\text{ mm}$ and $N_p = 125.0/\sqrt{1 - 2(0.18)^2} = 129.3\text{ rpm}$.
>
> **Answer:** $X = 0.05740$ mm; $N_p = 129.3$ rpm

> [!question]- Part 2. Find the dynamic force $F_T$ (N) transmitted to the floor at 1800 rpm.
> **Hint**
>
> $F_0 = m_0 e \omega^2$ (with $e$ in meters) and $F_T = F_0 T_r$.
>
> **Work**
>
> $F_0 = 284.2\text{ N}$, $T_r = 0.0256$, so $F_T = (284.2)(0.0256) = 7.3\text{ N}$.
>
> **Answer:** $F_T = 7.272$ N

> [!question]- Part 3. Find the ISO G6.3 permissible residual unbalance $U_{\text{per}}$ ($\text{g}\cdot\text{mm}$) for the 30 kg rotor.
> **Hint**
>
> $e_{\text{per}} = G/\omega$ (mm), then $U_{\text{per}} = m_{\text{rotor}}(e_{\text{per}}\times 1000)$ in $\text{g}\cdot\text{mm}$.
>
> **Work**
>
> $U_{\text{per}} = (30)(6.3/188.5)(1000) = 1,003\text{ g}\cdot\text{mm}$.
>
> **Answer:** $U_per = 1,003$ g*mm

### FSD1P4

A 1000 kg trailer-mounted generator skid rides on a suspension of total stiffness $k = 76000$ N/m and damping ratio $\zeta = 0.15$. It travels at $v = 60$ km/h over a sinusoidal corrugated road of amplitude $Y = 28$ mm and wavelength $\lambda = 4.5$ m.

> [!question]- Part 1. Find the frequency ratio $r$ and the absolute vertical amplitude $X$ (mm) of the generator skid.
> **Hint**
>
> Convert $v$ to m/s by dividing by $3.6$, then $f = v/\lambda$, $r = 2\pi f/\sqrt{k/m}$, and $X = T_r Y$.
>
> **Work**
>
> $v = 16.67\text{ m/s}$, $f = 3.70\text{ Hz}$, $\omega_n = 8.718\text{ rad/s}$, $r = 2.669$, $T_r = 0.2074$, $X = (0.2074)(28) = 5.81\text{ mm}$.
>
> **Answer:** $r = 2.669$; $X = 5.807$ mm

> [!question]- Part 2. Find the required minimum suspension stroke (peak-to-peak relative travel $2Z$) in mm.
> **Hint**
>
> $Z/Y = r^2/\sqrt{(1 - r^2)^2 + (2\zeta r)^2}$ and peak-to-peak stroke $= 2Z$.
>
> **Work**
>
> $\text{stroke} = 2(28)\frac{2.669^2}{6.1777} = 64.6\text{ mm}$.
>
> **Answer:** $2Z = 64.59$ mm

> [!question]- Part 3. Find the peak dynamic force $F_T$ (kN) transmitted to the skid frame and the resonant travel speed $v_{\text{res}}$ (km/h).
> **Hint**
>
> $F_T = m\omega^2 X$ and $v_{\text{res}} = 3.6 f_n \lambda$.
>
> **Work**
>
> $F_T = (1000)(23.27)^2(5.81/1000)/1000 = 3.14\text{ kN}$, $v_{\text{res}} = 3.6(1.387)(4.5) = 22.5\text{ km/h}$.
>
> **Answer:** $F_T = 3.145$ kN; $v_res = 22.48$ km/h

### FSD1P5

A 600 kg centrifugal chiller running at $N = 1750$ rpm is bolted onto a 1500 kg concrete inertia block and supported by 4 identical elastomeric mounts having damping ratio $\zeta = 0.10$. Specify the mounts to achieve $90\%$ force isolation. Use $g = 9.80665\text{ m/s}^2$.

> [!question]- Part 1. Find the exact required damped frequency ratio $r_{\text{damped}}$.
> **Hint**
>
> Set $T_r = 1 - \eta_{\text{iso}}$ and solve $T_r^2 u^2 + [T_r^2(4\zeta^2 - 2) - 4\zeta^2]u + (T_r^2 - 1) = 0$ for $u = r^2 > 2$.
>
> **Work**
>
> $T_r = 0.10$, $u = 13.367$, so $r_{\text{damped}} = \sqrt{13.367} = 3.66$.
>
> **Answer:** $r_damped = 3.656$

> [!question]- Part 2. Find the required stiffness per mount $k_{\text{mount}}$ (kN/m).
> **Hint**
>
> $\omega_n = \omega/r_{\text{damped}}$, $k_{\text{total}} = (M_{\text{mach}} + M_{\text{block}})\omega_n^2$, $k_{\text{mount}} = k_{\text{total}}/n$.
>
> **Work**
>
> $\omega = 183.26\text{ rad/s}$, $\omega_n = 50.13\text{ rad/s}$, $k_{\text{total}} = 5,276.3\text{ kN/m}$, $k_{\text{mount}} = 5,276.3/4 = 1,319.1\text{ kN/m}$.
>
> **Answer:** $k_mount = 1,319.1$ kN/m

> [!question]- Part 3. Find the static deflection $\delta_{\text{st}}$ (mm) of the mounts under the total weight.
> **Hint**
>
> $\delta_{\text{st}} = M_{\text{total}} g / k_{\text{total}}$.
>
> **Work**
>
> $\delta_{\text{st}} = (2100)(9.80665)/(5,276.3\times 10^3) \times 1000 = 3.90\text{ mm}$.
>
> **Answer:** $delta_st = 3.903$ mm

### FSD1P6

A solid steel shaft ($d = 60$ mm, $L = 0.90$ m, $E = 200$ GPa) carries a centered 25 kg impeller. Neglect shaft self-weight.

> [!question]- Part 1. Find the lowest critical speed $N_{c,\text{ss}}$ (rpm) for rigid self-aligning (simply supported) bearings.
> **Hint**
>
> $I = \pi d^4/64$, $k_{\text{ss}} = 48EI/L^3$, and $N_c = (30/\pi)\sqrt{k_{\text{ss}}/m}$.
>
> **Work**
>
> $k_{\text{ss}} = 48EI/L^3 = 8,377,580\text{ N/m}$, $N_{c,\text{ss}} = (30/\pi)\sqrt{8,377,580/25} = 5,528\text{ rpm}$.
>
> **Answer:** $N_c,ss = 5,528$ rpm

> [!question]- Part 2. Find the critical speed $N_{c,\text{brg}}$ (rpm) when each simply supported bearing pedestal has radial stiffness $k_b = 10$ MN/m.
> **Hint**
>
> Combine shaft stiffness and $2k_b$ in series: $1/k_{\text{eff}} = 1/k_{\text{ss}} + 1/(2k_b)$.
>
> **Work**
>
> $k_{\text{eff}} = (1/8,377,580 + 1/(2\times 10\times 10^6))^{-1} = 5,904,366\text{ N/m}$, $N_{c,\text{brg}} = 4,641\text{ rpm}$.
>
> **Answer:** $N_c,brg = 4,641$ rpm

> [!question]- Part 3. Find the critical speed $N_{c,\text{axial}}$ (rpm) of the rigid simply supported shaft under a steady axial compressive thrust of $P = 80$ kN.
> **Hint**
>
> $P_{\text{cr}} = \pi^2 EI/L^2$ and $N_{c,\text{axial}} = N_{c,\text{ss}}\sqrt{1 - P/P_{\text{cr}}}$.
>
> **Work**
>
> $P_{\text{cr}} = 1,550,314\text{ N}$, $N_{c,\text{axial}} = (5,528)\sqrt{1 - (80\times 10^3)/1,550,314} = 5,383\text{ rpm}$.
>
> **Answer:** $N_c,axial = 5,383$ rpm

### FSD1P7

A uniform simply supported steel shaft ($d = 45$ mm, $L = 1.40$ m, $E = 200$ GPa, $\rho = 7850\text{ kg/m}^3$) carries two rotors: $m_1 = 20$ kg at $x_1 = 0.42$ m and $m_2 = 30$ kg at $x_2 = 0.98$ m from the left bearing. Use $g = 9.80665\text{ m/s}^2$.

> [!question]- Part 1. Find Rayleigh's upper bound $N_{1,\text{Rayleigh}}$ (rpm), neglecting shaft self-weight.
> **Hint**
>
> Compute $\alpha_{11} = \alpha_{22} = a^2 b^2/(3EIL)$, $\alpha_{12} = b_2 x_1(L^2 - b_2^2 - x_1^2)/(6EIL)$, $y_i = \sum \alpha_{ij} W_j$, and $\omega_1 = \sqrt{g\sum W_i y_i / \sum W_i y_i^2}$.
>
> **Work**
>
> $N_{1,\text{Rayleigh}} = (30/\pi)\sqrt{\frac{g(W_1 y_1 + W_2 y_2)}{W_1 y_1^2 + W_2 y_2^2}} = 1,405\text{ rpm}$.
>
> **Answer:** $N_1,Rayleigh = 1,405$ rpm

> [!question]- Part 2. Find Dunkerley's lower bound $N_{1,\text{Dunkerley}}$ (rpm) for the two disks alone.
> **Hint**
>
> $N_{ii} = (30/\pi)\sqrt{g/(\alpha_{ii} W_i)}$ and $1/N_1^2 = 1/N_{11}^2 + 1/N_{22}^2$.
>
> **Work**
>
> $N_{11} = 2,133\text{ rpm}$, $N_{22} = 1,742\text{ rpm}$, $N_{1,\text{Dunkerley}} = (1/2,133^2 + 1/1,742^2)^{-1/2} = 1,349\text{ rpm}$.
>
> **Answer:** $N_1,Dunkerley = 1,349$ rpm

> [!question]- Part 3. Find Dunkerley's lower bound $N_{1,\text{full}}$ (rpm) when the distributed mass of the steel shaft is included.
> **Hint**
>
> $N_{00} = (30/\pi)\pi^2\sqrt{EI/(\rho A L^4)}$ and add $1/N_{00}^2$ inside Dunkerley's sum.
>
> **Work**
>
> $N_{00} = 2,731\text{ rpm}$, so $N_{1,\text{full}} = (1/2,731^2 + 1/2,133^2 + 1/1,742^2)^{-1/2} = 1,210\text{ rpm}$.
>
> **Answer:** $N_1,full = 1,210$ rpm

### FSD1P8

A long rigid rotor carries two unbalance masses: $m_1 = 1.4$ kg at $r_1 = 0.15$ m, $\theta_1 = 0^\circ$, $z_1 = 0.20$ m; and $m_2 = 1.8$ kg at $r_2 = 0.24$ m, $\theta_2 = 90^\circ$, $z_2 = 0.60$ m. Correction masses $m_A$ (at $z_A = 0$) and $m_B$ (at $z_B = 0.90$ m) will be mounted at correction radius $r_c = 0.20$ m.

> [!question]- Part 1. Find the required correction mass $m_B$ (kg) and its angular position $\theta_B$ (degrees) at Plane B.
> **Hint**
>
> Take moments about Plane A ($z_A = 0$): $(m_B)_x = -m_1 r_1 z_1/(r_c L)$ and $(m_B)_y = -m_2 r_2 z_2/(r_c L)$. Both components are negative (quadrant III).
>
> **Work**
>
> $(m_B)_x = -0.233\text{ kg}$, $(m_B)_y = -1.440\text{ kg}$, $m_B = 1.459\text{ kg}$, $\theta_B = 180^\circ + \tan^{-1}(-1.440/-0.233) = 260.8^\circ$.
>
> **Answer:** $m_B = 1.459$ kg; $theta_B = 260.8$ deg

> [!question]- Part 2. Find the required correction mass $m_A$ (kg) and its angular position $\theta_A$ (degrees) at Plane A.
> **Hint**
>
> Enforce radial force equilibrium: $(m_A)_x = -(m_1 r_1 + (m_B)_x r_c)/r_c$ and $(m_A)_y = -(m_2 r_2 + (m_B)_y r_c)/r_c$.
>
> **Work**
>
> $(m_A)_x = -0.817\text{ kg}$, $(m_A)_y = -0.720\text{ kg}$, $m_A = 1.089\text{ kg}$, $\theta_A = 180^\circ + \tan^{-1}(-0.720/-0.817) = 221.4^\circ$.
>
> **Answer:** $m_A = 1.089$ kg; $theta_A = 221.4$ deg


## Terms

> [!question]- FSD1T1. Receptance, mobility, and accelerance (complex FRFs)
> Complex ratios of steady-state harmonic output to input force $F_0$: receptance $H(\omega) = \bar{X}/F_0$ (displacement/force), mobility $Y(\omega) = j\omega H(\omega)$ (velocity/force), and accelerance $A(\omega) = -\omega^2 H(\omega)$ (acceleration/force).

> [!question]- FSD1T2. Beating (in undamped forced vibration)
> Slow periodic modulation of oscillation amplitude when an undamped system is driven close to its natural frequency ($\omega \approx \omega_n$), pulsing at beat frequency $\omega_b = |\omega_n - \omega|$.

> [!question]- FSD1T3. Half-power bandwidth ($\Delta f = f_2 - f_1$)
> The frequency span between the two points on either side of resonance where response amplitude drops to $M_{\max}/\sqrt{2} \approx 0.707 M_{\max}$ (half the peak dissipated power), giving $\zeta \approx \Delta f/(2f_n)$ for light damping.

> [!question]- FSD1T4. Equivalent viscous damping ($c_{\text{eq}}$)
> The fictitious linear viscous damping coefficient $c_{\text{eq}} = \Delta W/(\pi\omega X^2)$ that dissipates the exact same mechanical energy per cycle as a non-viscous damper (Coulomb or structural) at frequency $\omega$ and amplitude $X$.

> [!question]- FSD1T5. Structural loss factor ($\eta$)
> The dimensionless ratio $\eta = h/k$ measuring frequency-independent internal material hysteresis damping ($\Delta W = \pi\eta k X^2$), acting identically to $2\zeta$ at exact resonance.

> [!question]- FSD1T6. ISO 21940-11 balance quality grade ($G$)
> The constant peripheral velocity product $G = e_{\text{per}}\omega$ (in mm/s) that limits permissible residual unbalance $U_{\text{per}} = m_{\text{rotor}} G/\omega$ for a rotor class (for example, G6.3 for pumps/fans and G2.5 for turbines).

> [!question]- FSD1T7. Rattle space (relative suspension travel $Z$)
> The relative displacement $z(t) = x(t) - y(t)$ across a base-excited suspension or isolator; its peak-to-peak travel $2Z$ sets the minimum clearance needed to prevent bottoming out.

> [!question]- FSD1T8. Concrete inertia block (seismic base)
> A reinforced concrete mass cast into a steel channel frame between a vibrating machine and its spring isolators to lower vibration amplitude $X$, lower the combined center of gravity, and stabilize rocking.

> [!question]- FSD1T9. Jeffcott rotor and synchronous whirling
> A single eccentric disk on a massless flexible shaft whose bow rotates at the spin speed $\omega$, peaking violently at $\omega_c = \sqrt{k/m}$ and self-centering ($r_s \to e$, $\phi \to 180^\circ$) at supercritical speeds.

> [!question]- FSD1T10. Flexibility influence coefficient ($\alpha_{ij}$)
> The transverse static deflection (m/N) at shaft station $i$ caused by a unit load ($1$ N) applied at station $j$; by Maxwell's reciprocity theorem, $\alpha_{ij} = \alpha_{ji}$.


## Theory check

> [!question]- FSD1C1. Under constant-amplitude harmonic forcing with light damping ($\zeta < 0.707$), rank the peak frequencies of displacement, velocity, and acceleration from lowest to highest, and state why velocity peaks at $r = 1$.
> Displacement ($r_p = \sqrt{1 - 2\zeta^2}$) $<$ Velocity ($r_v = 1$) $<$ Acceleration ($r_a = 1/\sqrt{1 - 2\zeta^2}$). Velocity peaks at exact $r = 1$ because spring and inertia forces cancel, leaving the driving force $100\%$ in phase with velocity ($\sin\phi = 1$) for maximum power transfer.

> [!question]- FSD1C2. Why can dry Coulomb friction fail to limit resonant amplitude even when $\mu$ is large?
> Viscous loss grows as $X^2$ and always overtakes linear input work $\pi F_0 X$, whereas Coulomb loss grows only linearly as $4\mu N X$. Whenever $F_0 > (4/\pi)\mu N \approx 1.273\mu N$, energy input exceeds friction loss at every amplitude at $r = 1$ and motion grows without bound.

> [!question]- FSD1C3. How does rotating unbalance differ from constant-force excitation in peak location and high-speed behavior?
> Rotating unbalance peaks above $r = 1$ at $r_p = 1/\sqrt{1 - 2\zeta^2}$ (not below $r = 1$) because $F_0 = m_0 e\omega^2$ scales with $\omega^2$, and as $r \to \infty$ its amplitude approaches the constant self-centering limit $X \to m_0 e/M$ rather than zero.

> [!question]- FSD1C4. Why is static balancing ($\sum m_i \mathbf{r}_i = \mathbf{0}$) insufficient for a long rotor?
> Two equal opposite unbalances separated axially satisfy $\sum m_i \mathbf{r}_i = \mathbf{0}$ (zero net force) yet still generate a rotating rocking couple $mr\omega^2 d$ that hammers both bearings out of phase unless moment equilibrium $\sum m_i \mathbf{r}_i z_i = \mathbf{0}$ is also satisfied.

> [!question]- FSD1C5. Why is $\zeta \approx 0.65$ to $0.707$ optimal for a damped seismic accelerometer?
> At $\zeta \approx 0.707$, the phase lag $\phi(r) \approx (\pi/2)r$ stays nearly linear with frequency up to $r = 1$ (giving all harmonics the same time delay so complex waveforms do not distort), while $M(r)$ stays within $\pm 2\%$ of unity up to $r \approx 0.4$.

> [!question]- FSD1C6. If you double the mass of a concrete inertia block while keeping the same target isolation efficiency at the same speed, how do required static deflection $\delta_{\text{st}}$ and total spring stiffness $k_{\text{total}}$ change?
> Required static deflection $\delta_{\text{st}} = (g/\omega^2)r^2$ stays unchanged because $\omega$ and $r$ did not change. Total spring stiffness $k_{\text{total}} = M_{\text{total}}\omega_n^2$ must increase in direct proportion to the larger total mounted mass.

> [!question]- FSD1C7. How do (a) changing supports from simply supported to fixed-fixed, (b) flexible bearings, and (c) axial compressive thrust affect a shaft's critical speed $N_c$?
> (a) Fixed-fixed quadruples stiffness ($192/48 = 4$) and doubles $N_c$. (b) Flexible bearings act in series with shaft bending and lower $N_c$. (c) Axial compression softens transverse stiffness and lowers $N_c$ by $\sqrt{1 - P/P_{\text{cr}}}$.

> [!question]- FSD1C8. Between Dunkerley's formula and Rayleigh's method, which is the lower bound and which should you use to size a stiff shaft ($N_{\text{op}} \le 0.75 N_c$)?
> Dunkerley's formula is always the lower bound and Rayleigh's method is always the upper bound ($N_{1,\text{Dunkerley}} \le N_{1,\text{exact}} \le N_{1,\text{Rayleigh}}$). Use Dunkerley for stiff-shaft sizing so $N_{\text{op}} \le 0.75 N_{1,\text{Dunkerley}}$ guarantees safe clearance below the true critical speed.
