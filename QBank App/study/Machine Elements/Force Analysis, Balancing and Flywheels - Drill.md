---
type: drill-set
generated: drill_to_md
drill: melem-force-analysis-balancing-and
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Machine Elements
semester: 3rd Year - 2nd Semester
topic: "Force Analysis, Balancing and Flywheels"
companion: "[[Force Analysis, Balancing and Flywheels - Reviewer]]"
tags:
  - drill
---
# Force Analysis, Balancing and Flywheels - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Force Analysis, Balancing and Flywheels - Reviewer]].

## Formulas from memory

> [!question]- FABF1. Torque ratio of a four-bar linkage whose coupler is a two-force member (in terms of moment arms $h_2, h_4$ and angular velocities $\omega_2, \omega_4$)
> $$\frac{T_4}{T_2} = \frac{h_4}{h_2} = \frac{\omega_2}{\omega_4}$$ where $T_2 = F h_2$ and $T_4 = F h_4$ (frictionless power balance).

> [!question]- FABF2. D'Alembert inertia force, inertia torque, and offset distance $h$ of the single equivalent inertia force from mass center $G$
> $$\mathbf{F}_I = -m\mathbf{a}_G, \qquad T_I = -I_G\alpha, \qquad h = \frac{I_G\alpha}{m a_G}$$ with the offset placed to the side whose moment about $G$ opposes $\alpha$.

> [!question]- FABF3. Reciprocating inertia force $F_I$ and piston effort $F_p$ of a slider-crank engine (crank angle $\theta$ from outer dead center, $n = L/r$)
> $$F_I = m_R r \omega^2\left(\cos\theta + \frac{\cos 2\theta}{n}\right), \qquad F_p = F_g - F_I = p\frac{\pi D^2}{4} - F_I$$ where $F_g$ and $F_p$ are positive toward the crank.

> [!question]- FABF4. Two-mass equivalent split of a connecting rod of mass $m_c$ and length $L$ (mass center at $l_A$ from crankpin $A$ and $l_B$ from piston pin $B$)
> $$m_B = m_c\frac{l_A}{L} \text{ (reciprocating at piston)}, \qquad m_A = m_c\frac{l_B}{L} \text{ (rotating at crankpin)}$$

> [!question]- FABF5. Connecting-rod thrust $F_q$, cylinder wall side thrust $N$, crank effort $F_t$, radial crankpin force $F_r$, and crankpin torque $T$
> $$F_q = \frac{F_p}{\cos\phi}, \quad N = F_p\tan\phi, \quad F_t = F_q\sin(\theta + \phi), \quad F_r = F_q\cos(\theta + \phi), \quad T = F_t r = F_p r\frac{\sin(\theta + \phi)}{\cos\phi}$$

> [!question]- FABF6. Vector equilibrium conditions for static balance (one plane) and dynamic balance (several planes), plus the two-plane couple equation for plane $R$
> Static balance: $$\sum m_i \mathbf{r}_i = 0$$ Dynamic balance adds: $$\sum m_i \mathbf{r}_i x_i = 0$$ Taking moments about plane $L$: $$m_R \mathbf{r}_R = -\frac{\sum m_i \mathbf{r}_i x_i}{x_R - x_L}$$

> [!question]- FABF7. Residual primary forces along the stroke ($F_\parallel$) and perpendicular to the stroke ($F_\perp$) when a rotating counterweight balances fraction $c$ of reciprocating mass $m_R$
> $$F_\parallel = (1 - c)m_R r\omega^2\cos\theta, \qquad F_\perp = c\,m_R r\omega^2\sin\theta$$ The secondary force $(m_R r\omega^2/n)\cos 2\theta$ is unchanged.

> [!question]- FABF8. Unbalanced secondary force of a 4-cylinder inline engine ($0, 180, 180, 0^\circ$) and unbalanced primary couple of a 3-cylinder inline engine ($120^\circ$ spacing, cylinder pitch $a$)
> 4-cylinder inline secondary force amplitude: $$F_{\text{sec}} = \frac{4 m_R r\omega^2}{n}$$ 3-cylinder inline primary couple amplitude: $$M_{\text{prim}} = \sqrt{3}\,m_R r\omega^2 a$$

> [!question]- FABF9. Flywheel kinetic energy change between speeds $\omega_1$ and $\omega_2$, and coefficient of fluctuation of speed $C_s$
> $$\Delta E = \frac{1}{2}I(\omega_1^2 - \omega_2^2), \qquad C_s = \frac{\omega_{\max} - \omega_{\min}}{\omega_{\text{mean}}} = \frac{2(N_{\max} - N_{\min})}{N_{\max} + N_{\min}}$$

> [!question]- FABF10. Flywheel sizing equation for moment of inertia $I$ in terms of $\Delta E$, $C_s$, and $\omega_{\text{mean}}$ (and the rim-speed form)
> $$I = \frac{\Delta E}{C_s \omega_{\text{mean}}^2}$$ For a thin rim ($I = m R^2$, $v = R\omega_{\text{mean}}$): $$\Delta E = m v^2 C_s$$

> [!question]- FABF11. Flywheel rim mass from $I$ (rim fraction $f$), rectangular rim cross-section relation, and centrifugal hoop stress $\sigma$ in SI and English units
> $$m_{\text{rim}} = \frac{f I}{R^2} = \rho b t \pi D, \qquad \sigma = \rho v^2 \text{ (SI)} \quad \text{or} \quad \sigma = \frac{\gamma v^2}{g} \text{ (English, } v \text{ in in./s, } g = 386.4\text{ in./s}^2\text{)}$$

> [!question]- FABF12. Punch-press maximum shearing force $F_{\max}$, work per hole $E$, and final speed $\omega_f$ when clutching a rotating flywheel to a stationary one
> Punch press: $$F_{\max} = \tau_u \pi d t, \qquad E = \frac{1}{2}F_{\max} t$$ Clutching ($\omega_2 = 0$): $$\omega_f = \frac{I_1 \omega_1}{I_1 + I_2}, \qquad E_{\text{lost}} = \frac{1}{2}I_1 \omega_1^2 \frac{I_2}{I_1 + I_2}$$


## Problems with fresh numbers

### FABP1

A single-cylinder reciprocating engine has bore $D = 110$ mm, crank radius $r = 65$ mm, connecting-rod ratio $n = L/r = 4.0$, and reciprocating mass $m_R = 1.8$ kg. At $N = 1650$ rpm and crank angle $\theta = 50^\circ$ past outer dead center on the power stroke, the gas pressure is $p = 3.5$ MPa. Neglect friction and rod-inertia couple.

> [!question]- Part 1. Find the reciprocating inertia force $F_I$ (in N) and the net piston effort $F_p$ (in kN).
> **Hint**
>
> $F_g = p\pi D^2/4$, $F_I = m_R r\omega^2(\cos\theta + \cos 2\theta/n)$, and $F_p = F_g - F_I$.
>
> **Work**
>
> $\omega = 2\pi(1650)/60 = 172.79\text{ rad/s}$. $F_g = (3.5\times 10^6)\frac{\pi}{4}(0.110)^2 = 33,261.6\text{ N}$. $F_I = (1.8)(0.065)(172.79)^2(\cos 50^\circ + \cos 100^\circ/4.0) = 2,093.7\text{ N}$. $F_p = (33,261.6 - 2,093.7)/1000 = 31.17\text{ kN}$.
>
> **Answer:** $F_I = 2,093.7$ N; $F_p = 31.17$ kN

> [!question]- Part 2. Find the connecting-rod thrust $F_q$ (in kN) and the cylinder wall side thrust $N$ (in kN).
> **Hint**
>
> $\sin\phi = \sin\theta/n$, $F_q = F_p/\cos\phi$, and $N = F_p\tan\phi$.
>
> **Work**
>
> $\sin\phi = \sin 50^\circ / 4.0$, giving $F_q = 31.17/\cos\phi = 31.76\text{ kN}$ and $N = 31.17\tan\phi = 6.08\text{ kN}$.
>
> **Answer:** $F_q = 31.76$ kN; $N = 6.082$ kN

> [!question]- Part 3. Find the crankpin torque $T$ (in $\text{N}\cdot\text{m}$).
> **Hint**
>
> $F_t = F_q\sin(\theta + \phi)$ and $T = F_t r$.
>
> **Work**
>
> $F_t = F_q\sin(\theta + \phi) = 27,785.2\text{ N}$, so $T = (27,785.2)(0.065) = 1,806.0\text{ N}\cdot\text{m}$.
>
> **Answer:** $T = 1,806.0$ N*m

### FABP2

Three masses rotate in the same transverse plane of a shaft: $m_1 = 5.0$ kg at $r_1 = 0.15$ m ($0^\circ$), $m_2 = 3.5$ kg at $r_2 = 0.20$ m ($70^\circ$), and $m_3 = 3.5$ kg at $r_3 = 0.12$ m ($130^\circ$), with angles measured counterclockwise from mass 1. A single balancing mass is placed in the same plane at radius $r_b = 0.15$ m.

> [!question]- Part 1. Find the required balancing mass $m_b$ (in kg) and its angular position $\theta_b$ (in degrees counterclockwise from mass 1).
> **Hint**
>
> Compute $H = \sum m r\cos\theta$ and $V = \sum m r\sin\theta$. Then $m_b = \sqrt{H^2 + V^2}/r_b$ at $180^\circ$ opposite the resultant.
>
> **Work**
>
> $m_1 r_1 = 0.750$, $m_2 r_2 = 0.700$, $m_3 r_3 = 0.420\text{ kg}\cdot\text{m}$. $H = 0.7194$, $V = 0.9795\text{ kg}\cdot\text{m}$, giving $m r_{\text{res}} = 1.2153\text{ kg}\cdot\text{m}$ at $53.70^\circ$. Thus $m_b = 1.2153/0.15 = 8.10\text{ kg}$ at $53.70^\circ + 180^\circ = 233.7^\circ$.
>
> **Answer:** $m_b = 8.102$ kg; $theta_b = 233.7$ deg

> [!question]- Part 2. Find the unbalanced centrifugal force $F$ (in N) at $900$ rpm if no balancing mass is fitted.
> **Hint**
>
> $F = (m r_{\text{res}})\omega^2$ with $\omega = 2\pi N / 60$.
>
> **Work**
>
> $\omega = 2\pi(900)/60 = 94.25\text{ rad/s}$, so $F = (1.2153)(94.25)^2 = 10,795\text{ N}$.
>
> **Answer:** $F = 10,795$ N

### FABP3

A single-cylinder reciprocating engine has reciprocating mass $m_R = 3.2$ kg, crank radius $r = 0.080$ m, connecting-rod ratio $n = L/r = 4.0$, and runs at $N = 1200$ rpm. A rotating counterweight balances fraction $c = 0.70$ of the primary reciprocating mass.

> [!question]- Part 1. Find the maximum residual primary unbalanced force along the line of stroke $F_{\parallel,\max}$ (in N) and perpendicular to the stroke $F_{\perp,\max}$ (in N).
> **Hint**
>
> $F_{\parallel,\max} = (1 - c)m_R r\omega^2$ and $F_{\perp,\max} = c\,m_R r\omega^2$.
>
> **Work**
>
> $\omega = 2\pi(1200)/60 = 125.66\text{ rad/s}$, $m_R r\omega^2 = 4,042.6\text{ N}$. $F_{\parallel,\max} = (1 - 0.70)(4,042.6) = 1,212.8\text{ N}$ and $F_{\perp,\max} = (0.70)(4,042.6) = 2,829.8\text{ N}$.
>
> **Answer:** $F_par = 1,212.8$ N; $F_perp = 2,829.8$ N

> [!question]- Part 2. Find the maximum secondary unbalanced reciprocating force $F_{\text{sec},\max}$ (in N).
> **Hint**
>
> The rotating counterweight does not reduce the secondary force: $F_{\text{sec},\max} = m_R r\omega^2 / n$.
>
> **Work**
>
> $F_{\text{sec},\max} = 4,042.6 / 4.0 = 1,010.6\text{ N}$.
>
> **Answer:** $F_sec = 1,010.6$ N

### FABP4

A rim-type flywheel of mass $m = 700$ kg and mean radius $R = 0.55$ m slows from $N_1 = 300$ rpm to $N_2 = 272$ rpm during a work stroke. Neglect the inertia of the hub and arms.

> [!question]- Part 1. Find the kinetic energy $\Delta E$ released by the flywheel (in kJ) and its coefficient of fluctuation of speed $C_s$.
> **Hint**
>
> $I = m R^2$, $\Delta E = \frac{1}{2}I(\omega_1^2 - \omega_2^2)$, and $C_s = 2(N_1 - N_2)/(N_1 + N_2)$.
>
> **Work**
>
> $I = (700)(0.55)^2 = 211.8\text{ kg}\cdot\text{m}^2$, $\omega_1 = 31.416\text{ rad/s}$, $\omega_2 = 28.484\text{ rad/s}$. $\Delta E = \frac{1}{2}(211.8)(31.416^2 - 28.484^2) = 18,595\text{ J} = 18.60\text{ kJ}$. $C_s = 2(300 - 272)/(300 + 272) = 0.0979$.
>
> **Answer:** $Delta E = 18.60$ kJ; $C_s = 0.09790$

### FABP5

A flywheel of mass $m_1 = 500$ kg and radius of gyration $k_1 = 0.80$ m rotates at $N_1 = 500$ rpm. It is suddenly clutched to a coaxial second flywheel of mass $m_2 = 400$ kg and radius of gyration $k_2 = 0.40$ m initially at rest.

> [!question]- Part 1. Find the common final speed $N_f$ (in rpm) and the kinetic energy lost in the clutch $E_{\text{lost}}$ (in kJ).
> **Hint**
>
> Angular momentum is conserved: $(I_1 + I_2)\omega_f = I_1\omega_1$. Energy lost is $E_{\text{lost}} = \frac{1}{2}I_1\omega_1^2 - \frac{1}{2}(I_1 + I_2)\omega_f^2$.
>
> **Work**
>
> $I_1 = (500)(0.80)^2 = 320.0\text{ kg}\cdot\text{m}^2$, $I_2 = (400)(0.40)^2 = 64.0\text{ kg}\cdot\text{m}^2$. $N_f = (500)(320.0)/(320.0 + 64.0) = 416.7\text{ rpm}$. $E_{\text{lost}} = (438,649 - 365,541)/1000 = 73.1\text{ kJ}$.
>
> **Answer:** $N_f = 416.7$ rpm; $E_lost = 73.11$ kJ

### FABP6

The signed energy areas between the turning-moment curve and the mean torque line of an engine over one cycle are $+160$, $-300$, $+300$, $-200$, $+420$, and $-380$ J, in order. The mean speed is $N = 300$ rpm and the speed must stay within $\pm 1.0\%$ of the mean. Neglecting hub and arms, size a cast-iron rim ($\rho = 7200\text{ kg/m}^3$) of mean radius $R = 0.60$ m with width $b = 2t$.

> [!question]- Part 1. Find the maximum fluctuation of energy $\Delta E$ (in J) and the required moment of inertia $I$ (in $\text{kg}\cdot\text{m}^2$).
> **Hint**
>
> Track cumulative energy $E - E_0$ after each area; $\Delta E = E_{\max} - E_{\min}$. Remember $\pm p\%$ gives $C_s = 2p/100$, and $I = \Delta E / (C_s\omega^2)$.
>
> **Work**
>
> Cumulative totals $E - E_0$: $0, 160, -140, 160, -40, 380, 0\text{ J}$. Thus $E_{\max} = 380\text{ J}$, $E_{\min} = -140\text{ J}$, and $\Delta E = 380 - (-140) = 520\text{ J}$. With $C_s = 0.020$ and $\omega = 31.416\text{ rad/s}$, $I = 520 / (0.020\times 31.416^2) = 26.34\text{ kg}\cdot\text{m}^2$.
>
> **Answer:** $Delta E = 520.0$ J; $I = 26.34$ kg*m^2

> [!question]- Part 2. Find the rim mass $m$ (in kg) and radial thickness $t$ (in mm).
> **Hint**
>
> $m = I / R^2$, $A = m / (\rho\pi D)$, and $b = 2t$ gives $2t^2 = A$.
>
> **Work**
>
> $m = 26.34/0.60^2 = 73.18\text{ kg}$. $A = 73.18/(7200\pi\times 1.20) = 2,696\text{ mm}^2$, so $t = \sqrt{ 2,696 / 2 } = 36.7\text{ mm}$.
>
> **Answer:** $m = 73.18$ kg; $t = 36.71$ mm

### FABP7

A flywheel rim has mean diameter $D = 1.0$ m, material density $\rho = 7100\text{ kg/m}^3$, and allowable centrifugal hoop stress $\sigma_{\text{all}} = 7.0$ MPa.

> [!question]- Part 1. Find the rim hoop stress $\sigma$ (in MPa) at $N = 550$ rpm.
> **Hint**
>
> $v = \pi D N / 60$ and $\sigma = \rho v^2$.
>
> **Work**
>
> $v = \pi(1.0)(550)/60 = 28.80\text{ m/s}$, so $\sigma = (7100)(28.80)^2 / 10^6 = 5.89\text{ MPa}$.
>
> **Answer:** $sigma = 5.888$ MPa

> [!question]- Part 2. Find the maximum permissible rim speed $v_{\max}$ (in m/s) and maximum shaft speed $N_{\max}$ (in rpm).
> **Hint**
>
> $v_{\max} = \sqrt{\sigma_{\text{all}}/\rho}$ and $N_{\max} = 60 v_{\max} / (\pi D)$.
>
> **Work**
>
> $v_{\max} = \sqrt{ 7.0\times 10^6 / 7100 } = 31.40\text{ m/s}$ and $N_{\max} = 60(31.40)/(\pi\times 1.0) = 599.7\text{ rpm}$.
>
> **Answer:** $v_max = 31.40$ m/s; $N_max = 599.7$ rpm

### FABP8

A punch press shears a $d = 1.0000$ in. diameter hole in a $t = 0.750$ in. thick steel plate with ultimate shear strength $s_{us} = 55$ ksi. The flywheel is mounted on a shaft turning at $N = 300$ rpm, has a radius of gyration $k = 18$ in., and supplies all the punching energy with coefficient of fluctuation $C_s = 0.10$. Take $g = 386.4\text{ in./s}^2$.

> [!question]- Part 1. Find the maximum punching force $F$ (in kips) and the punching energy per hole $E$ (in in.-kips).
> **Hint**
>
> $F = s_{us}\pi d t$ and $E = \frac{1}{2} F t$.
>
> **Work**
>
> $F = (55)\pi(1.0000)(0.750) = 129.59\text{ kips}$ and $E = \frac{1}{2}(129.59)(0.750) = 48.60\text{ in.-kips}$.
>
> **Answer:** $F = 129.59$ kips; $E = 48.60$ in.-kips

> [!question]- Part 2. Find the required flywheel moment of inertia $I$ (in $\text{in.-lb-s}^2$) and flywheel weight $W$ (in lb).
> **Hint**
>
> $I = \Delta E / (C_s\omega^2)$ with $\Delta E$ in in.-lb, and $W = I g / k^2$.
>
> **Work**
>
> $\omega = 2\pi(300)/60 = 31.42\text{ rad/s}$, $I = 48,597/(0.10\times 31.42^2) = 492.4\text{ in.-lb-s}^2$, and $W = (492.4)(386.4)/18^2 = 587.2\text{ lb}$.
>
> **Answer:** $I = 492.4$ in.-lb-s^2; $W = 587.2$ lb


## Terms

> [!question]- FABT1. Two-force member vs. three-force member
> A two-force member is loaded at two pins only, so its forces are equal, opposite, and collinear along the pin-to-pin line. A three-force member is loaded at three points, so in equilibrium its three lines of action are concurrent (or parallel) and the force triangle closes.

> [!question]- FABT2. D'Alembert's principle
> A formulation of Newton's second law that converts a dynamics problem into static equilibrium by adding an inertia force $\mathbf{F}_I = -m\mathbf{a}_G$ at mass center $G$ and an inertia torque $T_I = -I_G\alpha$ opposing the accelerations.

> [!question]- FABT3. Piston effort ($F_p$)
> The net force along the line of stroke that the piston delivers to the connecting rod, equal to the gas force minus the reciprocating inertia force (both taken positive toward the crank).

> [!question]- FABT4. Crank effort ($F_t$) vs. radial crankpin force ($F_r$)
> Crank effort $F_t$ is the tangential component of the connecting-rod thrust at the crankpin that produces turning torque ($T = F_t r$). The radial component $F_r$ acts along the crank arm, loading the crankpin and main bearings without doing work.

> [!question]- FABT5. Shaking force and shaking moment
> The resultant force and resultant moment that the moving parts of a machine exert on its frame (bearings and mountings). In a reciprocating engine, the shaking force equals the vector sum of all inertia forces, while the shaking moment adds the reaction to the fluctuating crankshaft torque.

> [!question]- FABT6. Static balance vs. dynamic balance
> Static balance requires zero resultant centrifugal force ($\sum m\mathbf{r} = 0$) so the rotor rests in any angular position on knife-edges. Dynamic balance requires both zero resultant force and zero resultant couple ($\sum m\mathbf{r}x = 0$), achieved with two correction planes.

> [!question]- FABT7. Primary and secondary reciprocating forces
> The primary force ($m_R r\omega^2\cos\theta$) oscillates once per crank revolution at crank speed. The secondary force ($(m_R r\omega^2/n)\cos 2\theta$) oscillates at twice crank speed with amplitude reduced by $1/n$ (where $n = L/r$).

> [!question]- FABT8. Firing order and even four-stroke firing interval
> Firing order is the sequence in which cylinders fire numbered from the front. For even firing in a four-stroke engine with $N_c$ cylinders, the interval is $720^\circ/N_c$: 3-cylinder 1-3-2 ($240^\circ$), 4-cylinder 1-3-4-2 ($180^\circ$), and 6-cylinder 1-5-3-6-2-4 ($120^\circ$).

> [!question]- FABT9. Flywheel vs. governor
> A flywheel is a rotating mass that stores and releases kinetic energy to smooth cyclic speed fluctuations within a cycle without changing the energy supplied. A governor regulates the fuel or energy supply to hold the mean speed over many cycles as the load changes.

> [!question]- FABT10. Maximum fluctuation of energy ($\Delta E$), coefficient of fluctuation of speed ($C_s$), and coefficient of steadiness
> $\Delta E = E_{\max} - E_{\min}$ is the spread between the highest and lowest cumulative running energies on the turning-moment diagram over one cycle. $C_s = (\omega_{\max} - \omega_{\min})/\omega_{\text{mean}}$ is the fractional speed swing, and its reciprocal $1/C_s$ is the coefficient of steadiness.


## Theory check

> [!question]- FABC1. Why is the cylinder gas force absent from the engine shaking force, and why does a force-balanced engine still transmit vibration to its mounts?
> Gas pressure pushes equally and oppositely on the piston and the cylinder head (which is part of the frame), so it is an internal force and cancels out. A force-balanced engine still experiences a shaking moment from the reaction to the fluctuating crankshaft torque (and any unbalanced rocking couple).

> [!question]- FABC2. On the power stroke at outer dead center (ODC), does piston inertia raise or lower the force delivered to the connecting rod? What happens at inner dead center (IDC)?
> At ODC it lowers the piston effort because $F_p = F_g - m_R r\omega^2(1 + 1/n)$. At IDC the inertia force reverses toward the crank ($-m_R r\omega^2(1 - 1/n)$), so it adds to the piston effort.

> [!question]- FABC3. A rotor carrying two equal masses on opposite sides of the shaft in different axial planes rests motionless in every position on knife-edges. Is it balanced for high-speed operation?
> No. It is statically balanced ($\sum m\mathbf{r} = 0$), but because the equal and opposite centrifugal forces are axially separated they form an unbalanced couple that rocks the bearings at speed. Two correction planes are needed for dynamic balance.

> [!question]- FABC4. What happens if you fit a rotating counterweight on the crankshaft to balance 100% of the primary reciprocating force ($c = 1$) of a single-cylinder engine?
> The primary force along the stroke drops to zero, but a perpendicular primary force of full amplitude $m_R r\omega^2\sin\theta$ appears across the engine, and the secondary force is untouched. Partial balancing ($c = 1/2$ to $2/3$) splits the unbalance instead.

> [!question]- FABC5. Contrast the inherent balance of a 4-cylinder inline engine ($0, 180, 180, 0^\circ$) and a 6-cylinder inline engine ($0, 240, 120, 120, 240, 0^\circ$).
> A 4-cylinder inline engine has balanced primary force, primary couple, and secondary couple, but its secondary forces add to $4 m_R r\omega^2/n$ at twice crank speed (often cancelled by twin Lanchester shafts). A 6-cylinder inline engine achieves complete primary and secondary balance of both forces and couples.

> [!question]- FABC6. In a turning-moment diagram, why is the maximum fluctuation of energy $\Delta E$ not simply the largest single area above or below the mean torque line?
> Because consecutive positive or negative net swings accumulate before reversing. You must track the running total of signed areas over the full cycle and take $\Delta E = E_{\max} - E_{\min}$.

> [!question]- FABC7. How does doubling the rim speed affect flywheel rim hoop stress, and does increasing the rim cross-sectional area reduce that stress?
> Since $\sigma = \rho v^2$, doubling the rim speed quadruples the hoop stress. Increasing the rim cross-section does not reduce hoop stress because both the centrifugal load and the resisting area scale proportionally with cross-sectional area.

> [!question]- FABC8. When a rotating flywheel is clutched to a second stationary flywheel, what physical quantity is conserved and what happens to the total kinetic energy?
> Angular momentum is conserved ($I_1\omega_1 = (I_1 + I_2)\omega_f$), but kinetic energy is not: a fraction $I_2/(I_1 + I_2)$ of the initial kinetic energy is dissipated as heat during clutch slip.
