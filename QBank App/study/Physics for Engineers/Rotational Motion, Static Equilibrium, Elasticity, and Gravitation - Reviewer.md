---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Physics for Engineers
topic: "Rotational motion, equilibrium & gravitation"
drill: phys-rotational-motion-static
board-subject: MESL
tags:
  - physics-for-engineers
  - rotational-motion
  - moment-of-inertia
  - angular-momentum
  - static-equilibrium
  - elasticity
  - universal-gravitation
  - reviewer
---

# Rotational Motion, Static Equilibrium, Elasticity, and Gravitation - Reviewer

> [!abstract] What this lesson asks for
> - Convert rpm to rad/s, solve constant-$\alpha$ kinematics, and compute rim $v$, $a_t$, $a_c$, and total $a$.
> - Find mass moment of inertia ($I$), radius of gyration ($k$), Parallel-Axis shifts, and distinguish mass MOI ($ML^2$) from area MOI ($L^4$).
> - Solve coupled drum-block torque, pure rolling incline races, rotational kinetic energy, and shaft power.
> - Apply angular momentum conservation and steady gyroscopic precession.
> - Solve 2D static equilibrium, stress-strain, Hooke's law, $E$, $G$, $B$, compressibility, and Poisson's ratio.
> - Compute universal gravitation, altitude $g(h)$, exact $U(r)$, escape speed, and circular or elliptical orbits.

Full treatment, derivations, and worked steps: [[Rotational Motion, Static Equilibrium, Elasticity, and Gravitation]].

## 1. Terms

- **Angular variables ($\theta, \omega, \alpha$):** Angle swept, its rate ($\omega=d\theta/dt$), and angular acceleration ($\alpha=d\omega/dt$). Use radians in coupling and energy equations.
- **Mass moment of inertia ($I$):** Resistance to angular acceleration about an axis ($ML^2$). Separate from area MOI ($L^4$), used for beam bending.
- **Radius of gyration ($k$):** Distance where all mass concentrated gives the same $I$ ($I=mk^2$).
- **Parallel-Axis Theorem:** Shifts inertia from CM to a parallel axis at offset $d$ ($I=I_{\text{cm}}+Md^2$); $I_{\text{cm}}$ is the minimum.
- **Torque ($\boldsymbol{\tau}$) and couple:** Rotational effect of a force. A couple is two equal, opposite, parallel forces producing pure moment $M=Fd$ with zero net force.
- **Pure rolling:** Zero contact-point slip ($v_{\text{cm}}=R\omega$, $a_{\text{cm}}=R\alpha$); static friction supplies torque without energy loss.
- **Angular momentum ($\mathbf{L}$) and impulse ($\mathbf{J}_{\text{ang}}$):** $\mathbf{L}=\mathbf{r}\times\mathbf{p}=I\boldsymbol{\omega}$; impulse $\int\boldsymbol{\tau}_{\text{ext}},dt=\Delta\mathbf{L}$.
- **Gyroscopic precession ($\Omega$):** Horizontal sweep of a spinning axle under perpendicular gravity torque. Faster spin gives slower precession.
- **Static equilibrium and supports:** Zero net force and moment. Indeterminate if unknowns exceed equations (3 in 2D, 6 in 3D). Cable: 1 tension; roller: 1 normal; pin: 2 forces; fixed wall: 2 forces and 1 moment.
- **CG, CM, centroid:** CG is where resultant weight acts. Matches CM in uniform $g$, and centroid in uniform density.
- **Elastic moduli and $\nu$:** $E$ (axial), $G$ (shear), $B$ (bulk, compressibility $\beta=1/B$). Poisson's ratio $\nu=-\varepsilon_{\text{lat}}/\varepsilon_{\text{long}}$ obeys $0\le\nu<0.5$ for stable isotropic solids.
- **Stress-strain curve:** Proportional limit ends linearity; elastic limit marks permanent deformation; yield point begins rapid strain; ultimate strength is peak stress.
- **Kepler's laws:** Elliptical orbits with the central mass at one focus; equal areas in equal times (constant $L$); $T^2\propto a^3$. Perigee ($r_p$) is closest; apogee ($r_a$) is farthest.

## 2. Formulas

Constants: $G=6.67430\times10^{-11},\text{N}\cdot\text{m}^2/\text{kg}^2$, $M_E=5.972\times10^{24},\text{kg}$, $R_E=6.371\times10^6,\text{m}$, $g=9.81,\text{m/s}^2=32.174,\text{ft/s}^2$, $1,\text{hp}=746,\text{W}$, $1,\text{rev}=2\pi,\text{rad}=360^\circ=400,\text{grad}=6400,\text{mils}$.

### Kinematics and inertia

![[phys1-5-01-rotational-kinematics-inertia.png|420]]
*Linear-angular coupling at rim point $P$, Parallel-Axis Theorem, and centroidal mass moments of inertia. Reading pack Fig. 1.*

$$\omega=\frac{2\pi N}{60},\quad\omega_f=\omega_0+\alpha t,\quad\theta=\omega_0 t+\frac{1}{2}\alpha t^2,\quad\omega_f^2-\omega_0^2=2\alpha\theta$$ $$s=r\theta,\quad v=r\omega,\quad a_t=r\alpha,\quad a_c=r\omega^2=\frac{v^2}{r},\quad a=\sqrt{a_t^2+a_c^2}$$ $$I=\int r^2,dm=mk^2=\frac{W}{g}k^2,\quad I=I_{\text{cm}}+Md^2$$

Mass MOI ($ML^2$): hoop $mR^2$; solid cylinder $\frac{1}{2}mR^2$; hollow cylinder $\frac{1}{2}m(R^2+r^2)$; solid sphere $\frac{2}{5}mR^2$; hollow sphere $\frac{2}{3}mR^2$; cone $\frac{3}{10}mR^2$; rod $\frac{1}{12}mL^2$ (CM) or $\frac{1}{3}mL^2$ (end). Area MOI ($L^4$): rectangle $bh^3/12$ (CM) or $bh^3/3$ (base); triangle $bh^3/36$ (CM) or $bh^3/12$ (base); circle $\pi d^4/64$, polar $J=\pi r^4/2$.

### Torque, rolling, and shaft power

![[phys1-5-02-rolling-incline-torque.png|420]]
*Coupled drum and falling mass free-body diagrams and pure rolling incline race factors. Reading pack Fig. 2.*

$$\sum\tau=I\alpha,\quad K_{\text{rot}}=\frac{1}{2}I\omega^2,\quad a_{\text{cm}}=\frac{g\sin\theta}{1+c},\quad v_{\text{cm}}=\sqrt{\frac{2gh}{1+c}},\quad\mu_{s,\min}=\frac{\tan\theta}{1+1/c}$$ $$c=\frac{I_{\text{cm}}}{mR^2},\quad P=\tau\omega=\frac{2\pi TN}{60},\text{W},\quad P_{\text{kW}}=\frac{T_{\text{N}\cdot\text{mm}}N}{9.549\times10^6},\quad P_{\text{hp}}=\frac{T_{\text{in.}\cdot\text{lb}_f}N}{63{,}025}$$

### Angular momentum and precession

![[phys1-5-03-angular-momentum-gyroscope.png|420]]
*Zero-torque angular momentum conservation and steady horizontal gyroscopic precession. Reading pack Fig. 3.*

$$\mathbf{L}=\mathbf{r}\times\mathbf{p}=I\boldsymbol{\omega},\quad I_1\omega_1=I_2\omega_2,\quad K_{\text{rot}}=\frac{L^2}{2I},\quad\Omega=\frac{\tau}{L}=\frac{Mgr_{\text{cm}}}{I\omega}$$

### Static equilibrium and elasticity

![[phys1-5-04-equilibrium-stress-strain.png|420]]
*2D hinged boom free-body diagram and ductile metal stress-strain curve. Reading pack Fig. 4.*

$$\sum F_x=0,\quad\sum F_y=0,\quad\sum M_O=0\quad\text{(2D)}$$ $$\sigma=\frac{P}{A},\quad\delta=\frac{PL}{AE},\quad\delta_w=-\nu\frac{PL}{AE}\frac{w}{L},\quad\delta_s=\frac{PL}{A_sG},\quad B=-\frac{\Delta p}{\Delta V/V_0}=\frac{1}{\beta}$$ $$E=2G(1+\nu)=3B(1-2\nu),\quad\delta_{\text{cyl}}=\frac{\rho gL^2}{2E},\quad\delta_{\text{cone}}=\frac{\rho gL^2}{6E},\quad\delta_{\text{rot}}=\frac{\rho\omega^2L^3}{3E}$$

Steel: $E=207,\text{GPa}$ ($30\times10^6,\text{psi}$), $G=80$ to $83,\text{GPa}$, $\nu=0.30$.

### Universal gravitation and orbits

![[phys1-5-05-gravitation-kepler-orbits.png|420]]
*Normalized gravitational field $g(r)$ and potential well $U(r)$, plus elliptical orbit geometry. Reading pack Fig. 5.*

$$F=G\frac{m_1m_2}{r^2},\quad g(h)=g_0\left(\frac{R}{R+h}\right)^2,\quad U(r)=-\frac{GMm}{r},\quad v_e=\sqrt{\frac{2GM}{R}}=\sqrt{2g_0R}$$ $$T^2=\frac{4\pi^2}{GM}a^3,\quad v^2=GM\left(\frac{2}{r}-\frac{1}{a}\right),\quad a=\frac{r_p+r_a}{2},\quad e=\frac{r_a-r_p}{r_a+r_p},\quad r_pv_p=r_av_a$$

## 3. Worked answers

1. **Flywheel kinematics.** $r=0.40,\text{m}$, $N_0=180,\text{rpm}$ to $N_f=720,\text{rpm}$ in $t_1=6.0,\text{s}$, steady $10.0,\text{s}$, stop in $8.0,\text{s}$.

   - $\omega_0=18.850,\text{rad/s}$; $\omega_f=75.398,\text{rad/s}$; $\alpha_1=(75.398-18.850)/6.0=9.425,\text{rad/s}^2$.
   - $\theta_{\text{tot}}=45.00+120.00+48.00=213.0,\text{rev}$.
   - $a_t=0.40(9.425)=3.770,\text{m/s}^2$; $a_c=0.40(75.398)^2=2273.96,\text{m/s}^2$.
   - $\boxed{\alpha_1=9.42,\text{rad/s}^2,\ \theta_{\text{tot}}=213.0,\text{rev},\ a=2274,\text{m/s}^2}$

2. **English flywheel MOI and energy.** $W=1288,\text{lb}_f$, $k=15,\text{in.}$, $N=300,\text{rpm}$.

   - $m=1288/32.174=40.032,\text{slugs}$; $k=1.25,\text{ft}$; $I=40.032(1.25)^2=62.551,\text{slug}\cdot\text{ft}^2$.
   - $\omega=2\pi(300)/60=31.416,\text{rad/s}$; $K=\frac{1}{2}(62.551)(31.416)^2=30{,}867,\text{ft}\cdot\text{lb}_f$.
   - $\boxed{I=62.55,\text{slug}\cdot\text{ft}^2,\ K=30{,}867,\text{ft}\cdot\text{lb}_f}$

3. **Coupled drum and block.** Solid drum $M=10.0,\text{kg}$, $R=0.25,\text{m}$, $\tau_f=1.20,\text{N}\cdot\text{m}$; block $m=4.00,\text{kg}$, $h=2.00,\text{m}$.

   - $I=\frac{1}{2}(10.0)(0.25)^2=0.3125,\text{kg}\cdot\text{m}^2$; $m_{\text{eff}}=4.00+0.3125/0.25^2=9.00,\text{kg}$.
   - $a=(4.00\cdot9.81-1.20/0.25)/9.00=3.827,\text{m/s}^2$; $T=4.00(9.81-3.827)=23.93,\text{N}$.
   - $\omega=\sqrt{2(3.827)(2.00)}/0.25=15.65,\text{rad/s}$.
   - $\boxed{a=3.83,\text{m/s}^2,\ T=23.9,\text{N},\ \omega=15.65,\text{rad/s}}$

4. **Disk drop and precession.** Turntable $I_t=4.50,\text{kg}\cdot\text{m}^2$ at $\omega_1=3.00,\text{rad/s}$; disk $m_d=2.00,\text{kg}$, $R_d=0.50,\text{m}$. Rotor $M_g=1.80,\text{kg}$, $k_g=0.120,\text{m}$, $N=3600,\text{rpm}$, $r_{\text{cm}}=0.150,\text{m}$.

   - $I_d=0.250,\text{kg}\cdot\text{m}^2$; $\omega_2=4.50(3.00)/4.75=2.842,\text{rad/s}$; $\Delta K_{\text{lost}}=1.07,\text{J}$.
   - $L=1.80(0.120)^2(376.99)=9.772,\text{kg}\cdot\text{m}^2/\text{s}$; $\tau=1.80(9.81)(0.150)=2.649,\text{N}\cdot\text{m}$.
   - $\Omega=2.649/9.772=0.2711,\text{rad/s}=2.59,\text{rpm}$.
   - $\boxed{\omega_2=2.84,\text{rad/s},\ \Delta K_{\text{lost}}=1.07,\text{J},\ \Omega=0.271,\text{rad/s}\ (2.59,\text{rpm})}$

5. **2D boom and steel bar.** Boom $L=4.00,\text{m}$, $M_b=120,\text{kg}$, tip load $400,\text{kg}$, cable at $x_c=3.00,\text{m}$ ($\sin\theta=0.600$, $\cos\theta=0.800$). Bar $40\times40,\text{mm}$, $L=2.50,\text{m}$, $P=180,\text{kN}$, $E=207,\text{GPa}$, $\nu=0.30$.

   - $T=(120\cdot9.81\cdot2+400\cdot9.81\cdot4)/(0.6\cdot3)=10{,}028,\text{N}$; $A_x=8022.4,\text{N}$, $A_y=-915.6,\text{N}$.
   - $R_A=\sqrt{8022.4^2+(-915.6)^2}=8074.5,\text{N}$ at $-6.51^\circ$.
   - $\delta_L=180\times10^3(2500)/(1600\cdot207\times10^3)=1.359,\text{mm}$; $G=79.6,\text{GPa}$; $B=172.5,\text{GPa}$.
   - $\boxed{T=10.03,\text{kN},\ R_A=8.07,\text{kN}\ (-6.51^\circ),\ \delta_L=1.36,\text{mm},\ G=79.6,\text{GPa},\ B=172.5,\text{GPa}}$

6. **Escape speed, launch, and geostationary orbit.** $GM_E=3.9859\times10^{14},\text{m}^3/\text{s}^2$, $R_E=6371,\text{km}$, $v_0=8.00,\text{km/s}$, $T_{\text{geo}}=86{,}164,\text{s}$.

   - $v_e=\sqrt{2(3.9859\times10^{14})/(6.371\times10^6)}=11{,}186,\text{m/s}$.
   - $1/r_{\max}=1/(6.371\times10^6)-8000^2/(2\cdot3.9859\times10^{14})\implies h_{\max}=6671,\text{km}$.
   - $a_{\text{geo}}=[GM_E T_{\text{geo}}^2/(4\pi^2)]^{1/3}=42{,}164,\text{km}$; $h_{\text{geo}}=35{,}793,\text{km}$; $v_{\text{geo}}=3.075,\text{km/s}$.
   - $\boxed{v_e=11.19,\text{km/s},\ h_{\max}=6671,\text{km},\ h_{\text{geo}}=35{,}793,\text{km},\ v_{\text{geo}}=3.075,\text{km/s}}$

## 4. Traps

- **Outdated $G$ and missing unit exponent:** Capote & Mandawe (p. 362) print $6.670\times10^{-11}$; ES Tables (p. 22) drop the exponent on $\text{kg}^2$. Use $G=6.67430\times10^{-11},\text{N}\cdot\text{m}^2/\text{kg}^2$.
- **Capote angular impulse typo (pp. 370-371):** Text prints $J=P\times r=Ir\sin\theta$ and "angular Impluse." Use $\mathbf{J}_{\text{ang}}=\mathbf{r}\times\mathbf{J}_{\text{lin}}=\Delta\mathbf{L}$.
- **Capote single-body momentum wording (p. 371):** Only total system angular momentum is conserved when external torque is zero, not one colliding body's momentum.
- **Capote Hooke's law misprint (p. 383):** $S=EM$ prints $M$ in place of strain $\varepsilon$; read $\sigma=E\varepsilon$.
- **Mass vs. area MOI:** Mass MOI ($ML^2$, $\text{kg}\cdot\text{m}^2$) resists rotation; area MOI ($L^4$, $\text{mm}^4$) resists bending.
- **English mass MOI ($g_c$ trap):** Divide weight $W$ ($\text{lb}_f$) by $g=32.174,\text{ft/s}^2$ for slugs ($I=\frac{W}{g}k^2$) and convert $k$ to feet.
- **Radian rule:** Convert rpm via $\omega=2\pi N/60$ before using $v=r\omega$, $a_c=r\omega^2$, $K=\frac{1}{2}I\omega^2$, or $P=\tau\omega$.
- **Accelerating cord tension:** On a falling block driving a massive drum, $T<mg$.
- **Zero-torque energy changes:** Coaxial disk drops lose $K_{\text{rot}}$ to friction; pulling mass inward raises $K_{\text{rot}}=L^2/(2I)$.
- **Closed force polygon fallacy:** $\sum\mathbf{F}=\mathbf{0}$ ignores couples; check $\sum M=0$.
- **Poisson's ratio limit:** Stable isotropic solids cannot have $\nu\ge0.50$.
- **Altitude vs. orbital radius:** Always use $r=R_E+h$, and use $U=-GMm/r$ instead of $mgh$ for high-altitude launches.
