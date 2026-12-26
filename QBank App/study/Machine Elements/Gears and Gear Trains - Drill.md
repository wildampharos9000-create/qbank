---
type: drill-set
generated: drill_to_md
drill: melem-gears-and-gear-trains
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Machine Elements
semester: 3rd Year - 2nd Semester
topic: "Gears and Gear Trains"
companion: "[[Gears and Gear Trains - Reviewer]]"
tags:
  - drill
---
# Gears and Gear Trains - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Gears and Gear Trains - Reviewer]].

## Formulas from memory

> [!question]- GGTF1. Velocity ratio of a mating gear pair and center distance $C$ for external vs. internal gears
> $$\frac{\omega_1}{\omega_2} = \frac{n_1}{n_2} = \frac{N_2}{N_1} = \frac{r_2}{r_1} = \frac{r_{b2}}{r_{b1}}$$ External pair: $C = r_1 + r_2 = \frac{d_1 + d_2}{2}$. Internal pair: $C = r_g - r_p = \frac{d_g - d_p}{2}$.

> [!question]- GGTF2. Module $m$, diametral pitch $P_d$, circular pitch $p$, base pitch $p_b$, and conversion between $m$ and $P_d$
> $$m = \frac{d}{N}\text{ (mm)}, \quad P_d = \frac{N}{d}\text{ (teeth/in)}, \quad p = \pi m = \frac{\pi}{P_d}, \quad m = \frac{25.4}{P_d}\text{ mm}$$ Base pitch along the line of action: $p_b = p\cos\phi = \pi m\cos\phi$.

> [!question]- GGTF3. Involute profile equations: radius $r$ at pressure angle $\phi$, base radius $r_b$, string length $\overline{TY}$, and involute function $\operatorname{inv}\phi$
> $$r_b = r\cos\phi, \qquad r = \frac{r_b}{\cos\phi}, \qquad \overline{TY} = r_b\tan\phi, \qquad \operatorname{inv}\phi = \tan\phi - \phi$$ where $\phi$ in $\operatorname{inv}\phi$ is in radians.

> [!question]- GGTF4. Standard $20^\circ$ full-depth tooth proportions ($a$, $b$, $c$, whole depth, $d_a$, $d_f$) and backlash $B$ from a center-distance shift $\Delta C$
> $$a = 1.00m, \quad b = 1.25m, \quad c = b - a = 0.25m, \quad \text{whole depth} = 2.25m$$ Outside diameter $d_a = d + 2a = m(N+2)$, root diameter $d_f = d - 2b$, and backlash $B \approx 2\Delta C\tan\phi$.

> [!question]- GGTF5. Path of approach $\overline{AP}$, path of recess $\overline{PB}$, length of action $\overline{AB}$, arc of contact, and contact ratio $m_c$
> $$\overline{AP} = \sqrt{r_{a2}^2 - r_{b2}^2} - r_{b2}\tan\phi, \qquad \overline{PB} = \sqrt{r_{a1}^2 - r_{b1}^2} - r_{b1}\tan\phi$$ $$\overline{AB} = \sqrt{r_{a1}^2 - r_{b1}^2} + \sqrt{r_{a2}^2 - r_{b2}^2} - C\sin\phi, \qquad \text{arc} = \frac{\overline{AB}}{\cos\phi}, \qquad m_c = \frac{\overline{AB}}{\pi m\cos\phi}$$

> [!question]- GGTF6. Operating pressure angle $\phi'$ when an involute gear pair is mounted at a modified center distance $C'$
> $$\cos\phi' = \frac{r_{b1} + r_{b2}}{C'} = \frac{C\cos\phi}{C'}$$ The base circles are fixed after cutting, so the velocity ratio remains unchanged.

> [!question]- GGTF7. Minimum pinion teeth against a rack $N_{\min}$, against a gear of ratio $m_G$, largest mating gear $N_{g,\max}$, and the no-interference condition
> $$N_{\min} = \frac{2k}{\sin^2\phi}, \qquad N_{p,\min} = \frac{2k}{(1+2m_G)\sin^2\phi}\left[m_G + \sqrt{m_G^2 + (1+2m_G)\sin^2\phi}\right]$$ $$N_{g,\max} = \frac{N_p^2\sin^2\phi - 4k^2}{4k - 2N_p\sin^2\phi}, \qquad r_{a2}^2 \le r_{b2}^2 + C^2\sin^2\phi$$ with $k = a/m$ ($1$ full depth, $0.8$ stub).

> [!question]- GGTF8. Helical gear pitch, pressure angle, diameter, formative teeth, and face contact ratio relations (helix angle $\psi$)
> $$p_n = p_t\cos\psi, \quad P_t = P_n\cos\psi, \quad m_t = \frac{m_n}{\cos\psi}, \quad \tan\phi_t = \frac{\tan\phi_n}{\cos\psi}$$ $$d = \frac{N}{P_n\cos\psi}, \quad p_x = \frac{p_t}{\tan\psi}, \quad N' = \frac{N}{\cos^3\psi}, \quad m_F = \frac{F}{p_x} = \frac{F\sin\psi}{\pi m_n}$$

> [!question]- GGTF9. Bevel gear pitch angles $\gamma$ and $\Gamma$ (general shaft angle $\Sigma$ and $90^\circ$), cone distance $A_0$, face/root angles, and formative teeth $N'$
> $$\tan\gamma = \frac{\sin\Sigma}{N_2/N_1 + \cos\Sigma}, \quad \Gamma = \Sigma - \gamma \quad (\text{at } 90^\circ:\ \tan\gamma = \frac{N_1}{N_2})$$ $$A_0 = \frac{d_1}{2\sin\gamma} = \frac{d_2}{2\sin\Gamma}, \quad \gamma_o = \gamma + \arctan\frac{a}{A_0}, \quad \gamma_R = \gamma - \arctan\frac{b}{A_0}, \quad N' = \frac{N}{\cos\gamma}$$

> [!question]- GGTF10. Worm gear lead $L$, lead angle $\lambda$, gear diameter $d_g$, velocity ratio, efficiency $e$, and self-locking limit
> $$L = N_t p_x, \quad \tan\lambda = \frac{L}{\pi d_w}, \quad d_g = \frac{N_g p_x}{\pi}, \quad \frac{n_w}{n_g} = \frac{N_g}{N_t}$$ $$e = \frac{\tan\lambda(\cos\phi_n - f\tan\lambda)}{\cos\phi_n\tan\lambda + f}, \qquad \text{self-locking if } \tan\lambda \le \frac{f}{\cos\phi_n}$$

> [!question]- GGTF11. Fixed-axis gear train value $e$ and the coaxial condition for a two-stage reverted gear train
> $$e = \frac{\omega_{\text{out}}}{\omega_{\text{in}}} = \frac{n_{\text{out}}}{n_{\text{in}}} = (-1)^k \frac{\prod N_{\text{driver}}}{\prod N_{\text{driven}}}$$ where $k$ is the number of external meshes. Reverted condition: $m_{12}(N_1 + N_2) = m_{34}(N_3 + N_4)$ (equal modules: $N_1 + N_2 = N_3 + N_4$).

> [!question]- GGTF12. Willis epicyclic equation, planetary coaxial and assembly conditions, and automotive differential wheel-speed equations
> $$\frac{n_L - n_a}{n_F - n_a} = e_{\text{arm locked}}, \qquad N_R = N_S + 2N_P, \qquad \frac{N_S + N_R}{k} \in \mathbb{Z}$$ Differential: $n_L + n_R = 2n_c$, and in a turn of radius $R$ and track $T$: $n_o = n_c(1 + T/(2R))$, $n_i = n_c(1 - T/(2R))$.


## Problems with fresh numbers

### GGTP1

A standard $20^\circ$ full-depth external spur gear pair has module $m = 4$ mm, pinion teeth $N_1 = 26$, and gear teeth $N_2 = 40$ ($a = m$, $b = 1.25m$).

> [!question]- Part 1. Find the standard center distance $C$ (mm) and the base pitch $p_b$ (mm).
> **Hint**
>
> $d = mN$, $C = (d_1 + d_2)/2$, and $p_b = \pi m \cos\phi$.
>
> **Work**
>
> $d_1 = (4)(26) = 104.0\text{ mm}$, $d_2 = (4)(40) = 160.0\text{ mm}$, $C = (104.0 + 160.0)/2 = 132.00\text{ mm}$; $p_b = \pi(4)\cos 20^\circ = 11.809\text{ mm}$
>
> **Answer:** $C = 132.00$ mm; $p_b = 11.809$ mm

> [!question]- Part 2. Find the pinion outside diameter $d_{a1}$ (mm) and the gear root diameter $d_{f2}$ (mm).
> **Hint**
>
> $d_a = d + 2a = d + 2m$ and $d_f = d - 2b = d - 2.5m$.
>
> **Work**
>
> $d_{a1} = 104.0 + 2(4) = 112.00\text{ mm}$; $d_{f2} = 160.0 - 2.5(4) = 150.00\text{ mm}$
>
> **Answer:** $d_{a1} = 112.00$ mm; $d_{f2} = 150.00$ mm

> [!question]- Part 3. Find the equivalent diametral pitch $P_d$ (teeth/in).
> **Hint**
>
> $P_d = 25.4/m$.
>
> **Work**
>
> $P_d = 25.4/4 = 6.350\text{ teeth/in}$
>
> **Answer:** $P_d = 6.350$ teeth/in

### GGTP2

A standard $20^\circ$ full-depth spur pinion ($N_1 = 28$ teeth, driver) meshes with a gear ($N_2 = 40$ teeth) at module $m = 6$ mm ($a = m$).

> [!question]- Part 1. Find the path of approach $\overline{AP}$ (mm) and the path of recess $\overline{PB}$ (mm).
> **Hint**
>
> $\overline{AP} = \sqrt{r_{a2}^2 - r_{b2}^2} - r_{b2}\tan\phi$ and $\overline{PB} = \sqrt{r_{a1}^2 - r_{b1}^2} - r_{b1}\tan\phi$.
>
> **Work**
>
> $r_{b1} = 78.934$, $r_{b2} = 112.763$, $r_{a1} = 90.00$, $r_{a2} = 126.00$ mm; $\overline{AP} = 15.176\text{ mm}$, $\overline{PB} = 14.507\text{ mm}$
>
> **Answer:** $AP = 15.176$ mm; $PB = 14.507$ mm

> [!question]- Part 2. Find the total length of action $\overline{AB}$ (mm) and the arc of contact (mm).
> **Hint**
>
> $\overline{AB} = \overline{AP} + \overline{PB}$ and $\text{arc} = \overline{AB}/\cos\phi$.
>
> **Work**
>
> $\overline{AB} = 15.176 + 14.507 = 29.683\text{ mm}$; $\text{arc} = 29.683/\cos 20^\circ = 31.587\text{ mm}$
>
> **Answer:** $AB = 29.683$ mm; $arc = 31.587$ mm

> [!question]- Part 3. Find the contact ratio $m_c$.
> **Hint**
>
> $m_c = \overline{AB}/p_b = \overline{AB}/(\pi m \cos\phi)$.
>
> **Work**
>
> $p_b = \pi(6)\cos 20^\circ = 17.713\text{ mm}$; $m_c = 29.683/17.713 = 1.676$
>
> **Answer:** $m_c = 1.676$

### GGTP3

Two $20^\circ$ involute spur gears have base-circle diameters $d_{b1} = 230$ mm and $d_{b2} = 440$ mm. During assembly, the center distance is increased by $\Delta C = 3.5$ mm above the standard center distance.

> [!question]- Part 1. Find the standard center distance $C$ (mm) and the new operating pressure angle $\phi'$ (degrees).
> **Hint**
>
> Halve the base diameters first: $C = (r_{b1} + r_{b2})/\cos\phi$, $C' = C + \Delta C$, and $\cos\phi' = (r_{b1} + r_{b2})/C'$.
>
> **Work**
>
> $r_{b1}+r_{b2} = 115.0 + 220.0 = 356.50\cos 20^\circ$ mm; $C = 356.50\text{ mm}$, $C' = 360.00\text{ mm}$; $\phi' = \arccos((115.0+220.0)/360.00) = 21.48^\circ$
>
> **Answer:** $C = 356.50$ mm; $phi' = 21.48$ deg

> [!question]- Part 2. Estimate the backlash $B$ (mm) introduced by the center-distance increase.
> **Hint**
>
> $B \approx 2\Delta C\tan\phi$.
>
> **Work**
>
> $B \approx 2(3.5)\tan 20^\circ = 2.548\text{ mm}$
>
> **Answer:** $B = 2.548$ mm

### GGTP4

A full-depth ($k = 1$) external spur gear pair with pressure angle $\phi = 20.0^\circ$ and module $m = 8$ mm has $N_1 = 18$ pinion teeth and $N_2 = 54$ gear teeth.

> [!question]- Part 1. Find the theoretical minimum number of pinion teeth $N_{p,\min}$ to avoid interference at this gear ratio $m_G = N_2/N_1$.
> **Hint**
>
> $N_{p,\min} = \frac{2k}{(1+2m_G)\sin^2\phi}\left[m_G + \sqrt{m_G^2 + (1+2m_G)\sin^2\phi}\right]$.
>
> **Work**
>
> $m_G = 54/18 = 3.000$, $\sin^2(20.0^\circ) = 0.11698$; $N_{p,\min} = 14.98$ teeth
>
> **Answer:** $N_{p,min} = 14.98$ teeth

> [!question]- Part 2. Find the maximum interference-free gear addendum radius $r_{a2,\max}$ (mm) and compare it with the standard gear addendum radius $r_{a2}$ (mm).
> **Hint**
>
> $r_{a2,\max} = \sqrt{r_{b2}^2 + (C\sin\phi)^2}$ and $r_{a2} = r_2 + m$.
>
> **Work**
>
> $C = 288.0\text{ mm}$, $r_{b2} = 202.974\text{ mm}$; $r_{a2,\max} = \sqrt{202.974^2 + (288.0\sin 20.0^\circ)^2} = 225.61\text{ mm}$ vs. $r_{a2} = 224.00\text{ mm}$
>
> **Answer:** $r_{a2,max} = 225.61$ mm; $r_{a2} = 224.00$ mm

### GGTP5

A parallel helical pinion ($N_1 = 26$ teeth) drives a gear ($N_2 = 66$ teeth) with helix angle $\psi = 18^\circ$, normal pressure angle $\phi_n = 14.5^\circ$, and normal diametral pitch $P_{dn} = 6$ teeth/in. The pinion transmits 70 hp at 1800 rpm.

> [!question]- Part 1. Find the center distance $C$ (in) and the transverse pressure angle $\phi_t$ (degrees).
> **Hint**
>
> $P_t = P_n\cos\psi$, $C = (N_1 + N_2)/(2P_t)$, and $\tan\phi_t = \tan\phi_n/\cos\psi$.
>
> **Work**
>
> $P_t = 6\cos 18^\circ = 5.7063$, $C = (26+66)/(2\cdot 5.7063) = 8.061\text{ in}$; $\phi_t = \arctan(\tan 14.5^\circ / \cos 18^\circ) = 15.21^\circ$
>
> **Answer:** $C = 8.061$ in; $phi_t = 15.21$ deg

> [!question]- Part 2. Find the tangential load $W_t$ (lb) and the separating (radial) force $W_r$ (lb).
> **Hint**
>
> $v = \pi d_1 n_1 / 12$ fpm, $W_t = 33000\,\text{hp}/v$, and $W_r = W_t\tan\phi_t$.
>
> **Work**
>
> $d_1 = 4.5563\text{ in}$, $v = 2,147.12\text{ fpm}$; $W_t = 33000(70)/2,147.12 = 1,075.9\text{ lb}$; $W_r = 1,075.9\tan 15.21^\circ = 292.6\text{ lb}$
>
> **Answer:** $W_t = 1,075.9$ lb; $W_r = 292.6$ lb

> [!question]- Part 3. Find the axial thrust force $W_a$ (lb).
> **Hint**
>
> $W_a = W_t\tan\psi$.
>
> **Work**
>
> $W_a = 1,075.9\tan 18^\circ = 349.6\text{ lb}$
>
> **Answer:** $W_a = 349.6$ lb

### GGTP6

A full-depth straight bevel pinion ($N_1 = 20$ teeth, $P_d = 5$ teeth/in, $a = 1/P_d$, $b = 1.25/P_d$) drives a gear ($N_2 = 58$ teeth) on intersecting shafts at a shaft angle $\Sigma = 60^\circ$.

> [!question]- Part 1. Find the pinion pitch angle $\gamma$ (degrees) and gear pitch angle $\Gamma$ (degrees).
> **Hint**
>
> $\tan\gamma = \sin\Sigma/(N_2/N_1 + \cos\Sigma)$ and $\Gamma = \Sigma - \gamma$.
>
> **Work**
>
> $\gamma = \arctan(\sin 60^\circ / (58/20 + \cos 60^\circ)) = 14.29^\circ$; $\Gamma = 60^\circ - 14.29^\circ = 45.71^\circ$
>
> **Answer:** $gamma = 14.29$ deg; $Gamma = 45.71$ deg

> [!question]- Part 2. Find the pitch cone distance $A_0$ (in).
> **Hint**
>
> $d_2 = N_2/P_d$ and $A_0 = d_2/(2\sin\Gamma)$.
>
> **Work**
>
> $d_2 = 58/5 = 11.600\text{ in}$; $A_0 = 11.600/(2\sin 45.71^\circ) = 8.103\text{ in}$
>
> **Answer:** $A_0 = 8.103$ in

> [!question]- Part 3. Find the pinion face angle $\gamma_o$ (degrees) and pinion root angle $\gamma_R$ (degrees).
> **Hint**
>
> $\delta_a = \arctan(a/A_0)$, $\delta_f = \arctan(b/A_0)$, $\gamma_o = \gamma + \delta_a$, and $\gamma_R = \gamma - \delta_f$.
>
> **Work**
>
> $\delta_a = 1.41^\circ$, $\delta_f = 1.77^\circ$; $\gamma_o = 14.29^\circ + 1.41^\circ = 15.70^\circ$, $\gamma_R = 14.29^\circ - 1.77^\circ = 12.52^\circ$
>
> **Answer:** $gamma_o = 15.70$ deg; $gamma_R = 12.52$ deg

### GGTP7

A 2-thread worm (pitch diameter $d_w = 100$ mm, axial pitch $p_x = 20$ mm, normal pressure angle $\phi_n = 20.0^\circ$, friction coefficient $f = 0.090$) transmits 3.00 kW at 1450 rpm to a 36-tooth worm gear.

> [!question]- Part 1. Find the center distance $C$ (mm) and the worm lead angle $\lambda$ (degrees).
> **Hint**
>
> $d_g = N_g p_x/\pi$, $C = (d_w + d_g)/2$, $L = N_t p_x$, and $\tan\lambda = L/(\pi d_w)$.
>
> **Work**
>
> $d_g = (36)(20)/\pi = 229.18\text{ mm}$, $C = (100 + 229.18)/2 = 164.59\text{ mm}$; $L = 40\text{ mm}$, $\lambda = \arctan(40/(\pi\cdot 100)) = 7.26^\circ$
>
> **Answer:** $C = 164.59$ mm; $lambda = 7.256$ deg

> [!question]- Part 2. Find the worm tangential load $W_{wt}$ (N) and the gear tangential load $W_{gt}$ (N).
> **Hint**
>
> $v_w = \pi d_w n_w / 60$ (with $d_w$ in m), $W_{wt} = P/v_w$, and $W_{gt} = W_{wt}\frac{\cos\phi_n\cos\lambda - f\sin\lambda}{\cos\phi_n\sin\lambda + f\cos\lambda}$.
>
> **Work**
>
> $v_w = 7.592\text{ m/s}$, $W_{wt} = 395.1\text{ N}$; $W_{gt} = 1,749.6\text{ N}$
>
> **Answer:** $W_{wt} = 395.1$ N; $W_{gt} = 1,749.6$ N

> [!question]- Part 3. Find the worm drive efficiency $e$ (%).
> **Hint**
>
> $e = \frac{\tan\lambda(\cos\phi_n - f\tan\lambda)}{\cos\phi_n\tan\lambda + f} \times 100\%$.
>
> **Work**
>
> $e = 56.37\%$
>
> **Answer:** $e = 56.37$ %

### GGTP8

In a simple planetary gear train (all equal modules), the sun gear has $N_S = 28$ teeth, each planet gear has $N_P = 14$ teeth, and the internal ring gear is held stationary. The sun gear is driven at $n_S = +1050$ rpm (counterclockwise positive).

> [!question]- Part 1. Find the required ring gear tooth count $N_R$ and the overall speed reduction ratio $n_S/n_a$.
> **Hint**
>
> Coaxial condition $N_R = N_S + 2N_P$; with ring fixed, $n_a/n_S = N_S/(N_S + N_R)$.
>
> **Work**
>
> $N_R = 28 + 2(14) = 56$ teeth; $n_S/n_a = (28 + 56)/28 = 3.000$
>
> **Answer:** $N_R = 56.00$ teeth; $n_S/n_a = 3.000$

> [!question]- Part 2. Find the arm (carrier) speed $n_a$ (rpm).
> **Hint**
>
> $n_a = n_S \frac{N_S}{N_S + N_R}$.
>
> **Work**
>
> $n_a = (1050)\frac{28}{28 + 56} = 350.00\text{ rpm}$
>
> **Answer:** $n_a = 350.00$ rpm

> [!question]- Part 3. Find the absolute planet gear speed $n_P$ (rpm, signed; negative means opposite to the sun).
> **Hint**
>
> $\frac{n_P - n_a}{n_S - n_a} = -\frac{N_S}{N_P}$, so $n_P = n_a - (n_S - n_a)\frac{N_S}{N_P}$.
>
> **Work**
>
> $n_P = 350.00 + (1050 - 350.00)(-\frac{28}{14}) = -1,050.00\text{ rpm}$
>
> **Answer:** $n_P = -1,050.00$ rpm


## Terms

> [!question]- GGTT1. Pitch circle and pitch point ($P$)
> The pitch circle is the imaginary circle on a gear corresponding to the contact surface of an equivalent rolling friction wheel without slip. The pitch point $P$ is the tangency of the two pitch circles where the common normal crosses the line of centers (the instantaneous center of relative motion).

> [!question]- GGTT2. Fundamental law of gearing and conjugate action
> For a constant angular velocity ratio, the common normal at every point of tooth contact must pass through a fixed pitch point $P$ on the line of centers. Tooth profiles that obey this law produce conjugate action (smooth transmission with no speed fluctuation).

> [!question]- GGTT3. Involute profile and base circle
> An involute is the curve traced by a point on a taut string unwrapped from a base cylinder; the base circle (radius $r_b$) is that cylinder's cross-section. The involute exists only outside the base circle.

> [!question]- GGTT4. Line of action (pressure line) and pressure angle ($\phi$)
> The line of action is the common internal tangent to the two base circles along which all contact points travel. The pressure angle $\phi$ is the angle between the line of action and the common tangent to the pitch circles (standards: $14.5^\circ$, $20^\circ$, $25^\circ$).

> [!question]- GGTT5. Module ($m$), diametral pitch ($P_d$), circular pitch ($p$), and base pitch ($p_b$)
> Module $m = d/N$ (mm/tooth, SI) and diametral pitch $P_d = N/d$ (teeth/in, English) measure tooth size. Circular pitch $p$ is the arc spacing between adjacent teeth on the pitch circle, while base pitch $p_b = p\cos\phi$ is the spacing measured along the line of action.

> [!question]- GGTT6. Addendum ($a$), dedendum ($b$), clearance ($c$), whole depth, and working depth
> Addendum $a$ is the radial height from the pitch circle to the tooth tip; dedendum $b$ is the radial depth from the pitch circle to the root. Clearance is $c = b - a$, whole depth is $a + b$, and working depth is $2a$.

> [!question]- GGTT7. Backlash ($B$) and hunting tooth
> Backlash is the excess of tooth space width over mating tooth thickness on the pitch circle, preventing jamming and allowing for lubrication and thermal expansion. A hunting tooth arrangement uses coprime tooth counts so every tooth meets every mating tooth and wear equalizes.

> [!question]- GGTT8. Path of contact, arc of contact, and contact ratio ($m_c$)
> The path of contact $\overline{AB}$ is the straight segment along the line of action from first to last contact (approach $\overline{AP}$ plus recess $\overline{PB}$); the arc of contact is the corresponding pitch-circle arc ($\overline{AB}/\cos\phi$). Contact ratio $m_c = \overline{AB}/p_b$ is the average number of tooth pairs in contact.

> [!question]- GGTT9. Interference and undercutting
> Interference occurs when the tip of one gear extends beyond the mating gear's tangent point on the line of action and digs into the non-involute flank below the base circle. Undercutting is the removal of that interfering root material by a generating cutter, which weakens the tooth root.

> [!question]- GGTT10. Formative (virtual) number of teeth ($N'$) and Tredgold's approximation
> The formative number of teeth is the tooth count of an equivalent spur gear having the same tooth profile curvature: $N' = N/\cos^3\psi$ for helical gears and $N' = N/\cos\gamma$ for bevel gears (Tredgold's back-cone approximation).

> [!question]- GGTT11. Simple, compound, reverted, and epicyclic (planetary) gear trains
> A simple train has one gear per shaft; a compound train has two or more gears fixed on an intermediate shaft; a reverted train is a compound train with coaxial input and output shafts; an epicyclic (planetary) train has planet gears orbiting on a rotating arm (carrier).

> [!question]- GGTT12. Automotive differential (carrier, spider pinions, side gears, and final drive)
> A bevel-gear epicyclic train in which the carrier (cage) holds spider pinions meshing with two equal side gears on the left and right axles, allowing the outer wheel to turn faster in a corner. The final drive ratio is ring-gear teeth divided by drive-pinion teeth.


## Theory check

> [!question]- GGTC1. Why does the involute profile satisfy the fundamental law of gearing at every instant of contact?
> The normal to an involute at any point is tangent to its base circle, so the common normal of two mating involutes is always the fixed common internal tangent of the two base circles. That fixed straight line crosses the line of centers at one fixed pitch point $P$.

> [!question]- GGTC2. When two involute gears are mounted slightly farther apart than the standard center distance ($C' > C$), what stays the same and what changes?
> The velocity ratio stays exactly the same because it depends only on the fixed base-circle radii ($r_{b2}/r_{b1}$). However, the operating pressure angle rises ($\cos\phi' = C\cos\phi/C'$), backlash increases ($B \approx 2\Delta C\tan\phi$), bearing loads rise, and the contact ratio falls.

> [!question]- GGTC3. What is the exact geometric condition for two involute gears to mesh properly, and what are three ways to prevent interference on a small pinion?
> Two involute gears must have equal base pitches ($p_b = p\cos\phi$, i.e., the same module or $P_d$ and pressure angle). Interference on a small pinion can be avoided by increasing the pressure angle (e.g., $20^\circ$ or $25^\circ$), shortening the addendum (stub teeth), or applying a positive profile shift.

> [!question]- GGTC4. How do parallel helical gears and crossed helical gears differ in helix hand, contact geometry, and velocity ratio?
> Parallel helical gears require equal helix angles and opposite hands, giving gradual line contact and high capacity. Crossed helical gears on skew shafts typically have the same hand with $\Sigma = \psi_1 + \psi_2$ and point contact (low capacity), yet their velocity ratio is still $N_2/N_1$ (not $d_2/d_1$).

> [!question]- GGTC5. Why do herringbone gears use double opposite-hand helices, and how do miter, spiral bevel, Zerol, and hypoid gears differ?
> Herringbone gears cancel axial thrust internally ($W_t\tan\psi$ balances out). Miter gears are equal bevel gears at $90^\circ$ ($45^\circ$ each); spiral bevel gears have curved oblique teeth for smooth high-speed running; Zerol gears have curved teeth with zero spiral angle; hypoid gears have an offset (skew) pinion axis.

> [!question]- GGTC6. Why does a worm drive's velocity ratio follow $N_g/N_t$ rather than $d_g/d_w$, and what is the efficiency trade-off of a self-locking worm?
> One full turn of the worm advances the gear by $N_t$ teeth regardless of the worm pitch diameter $d_w$, so the ratio is strictly $N_g/N_t$. A self-locking worm ($\tan\lambda \le f/\cos\phi_n$) prevents back-driving in hoists, but its small lead angle caps efficiency near $50\%$.

> [!question]- GGTC7. How do an idler gear and an internal mesh affect the magnitude and direction of a fixed-axis gear train value $e$?
> An idler gear's tooth count appears in both numerator and denominator, so it leaves $|e|$ unchanged and only reverses direction or bridges center distance. Each external mesh flips the sign by $(-1)$, whereas an internal mesh keeps the same rotational sense.

> [!question]- GGTC8. In an ordinary open automotive differential, how is torque divided, and what happens if one drive wheel is held stationary (or spins on ice)?
> An open differential divides torque equally ($T_c/2$ to each axle), so a wheel on ice limits traction on both sides. Since $n_L + n_R = 2n_c$, if one wheel is stationary ($n_1 = 0$), the free wheel spins at twice the carrier speed ($2n_c$).
