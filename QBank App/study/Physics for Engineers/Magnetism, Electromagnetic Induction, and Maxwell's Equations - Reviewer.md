---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Physics for Engineers
topic: "Magnetism, electromagnetism & EM waves"
drill: phys-magnetism-electromagnetic-induction
board-subject: MESL
tags:
  - physics-for-engineers
  - magnetism
  - electromagnetic-induction
  - inductance
  - maxwells-equations
  - reviewer
---

# Magnetism, Electromagnetic Induction, and Maxwell's Equations - Reviewer

> [!abstract] What this lesson asks for
> - Lorentz force, cyclotron orbits, velocity selectors, Hall voltage, and coil torque.
> - Magnetic fields from Biot-Savart and Ampere's law, and parallel-wire forces.
> - Faraday's and Lenz's laws, motional emf, AC generator output, and eddy currents.
> - Self- and mutual inductance, magnetic energy, RL transients, and LC/RLC oscillation.
> - Displacement current, Maxwell's four equations, EM wave intensity, and radiation pressure.

Full treatment, derivations, and every worked step: [[Magnetism, Electromagnetic Induction, and Maxwell's Equations]].

## 1. Terms

- **Lorentz force:** Combined electric and magnetic force on a moving charge. The magnetic part pushes perpendicular to velocity, so static $\mathbf{B}$ does zero work and changes direction only.
- **Magnetic flux ($\Phi_B$):** Magnetic field lines crossing an area, in webers ($\text{Wb}=\text{T}\cdot\text{m}^2$). Net flux through any closed surface is zero because magnetic monopoles do not exist.
- **Cyclotron motion:** Circular orbit of a charge moving perpendicular to uniform $\mathbf{B}$. Frequency $f$ depends on $|q|B/m$, not speed or radius.
- **Velocity selector / mass spectrometer:** Crossed $\mathbf{E}$ and $\mathbf{B}$ pass only speed $v=E/B$ undeflected; a second field separates ions by $m/|q|$.
- **Hall effect:** Transverse voltage across a current-carrying strip in $\mathbf{B}$. Its sign identifies electron or hole carriers, and its magnitude scales with $B$.
- **Magnetic dipole moment ($\boldsymbol{\mu}$):** Vector $NIA\hat{\mathbf{n}}$ of a coil (right-hand rule along current). Uniform $\mathbf{B}$ exerts a torque couple with zero net force.
- **Biot-Savart and Ampere's laws:** Biot-Savart sums fields from current elements; Ampere's law equates the closed-loop integral of $\mathbf{B}$ to $\mu_0 I_{\text{enc}}$ for symmetric geometries.
- **Magnetic materials:**
  - *Diamagnetic* ($\mu_r<1$, $\chi_m\sim -10^{-5}$): Cu, Bi, water; weakly oppose $\mathbf{B}$.
  - *Paramagnetic* ($\mu_r>1$, $\chi_m\sim 10^{-5}$ to $10^{-3}$): Al, $\text{O}_2$, Pt; weakly align ($\chi_m\propto 1/T$).
  - *Ferromagnetic* ($\mu_r\gg 1$): Fe, silicon steel, Ni, Co; domain alignment with hysteresis; paramagnetic above the Curie temperature ($770^\circ\text{C}$ for pure iron).
- **Faraday's and Lenz's laws:** Changing flux induces an emf proportional to $d\Phi_B/dt$. Lenz's law puts the induced field opposite the *change* in flux to conserve energy.
- **Motional emf:** Voltage induced across a conductor sliding or rotating through $\mathbf{B}$.
- **Induced $\mathbf{E}$ and eddy currents:** Changing $\mathbf{B}$ creates a closed, non-conservative electric field. It drives swirling eddy currents in bulk metal, reduced by insulated silicon-steel laminations.
- **Inductance ($L, M$):** Opposition to changing current in the same coil ($L$) or a neighboring coil ($M$), in henrys ($\text{H}=\text{Wb/A}$).
- **Displacement current ($I_d$):** Effective current $\varepsilon_0 d\Phi_E/dt$ inside a changing electric field. Equals conduction current $I_c$ across a charging capacitor gap.
- **Poynting vector ($\mathbf{S}$) and radiation pressure:** Power flux ($\text{W/m}^2$) along wave travel. Wave momentum density $S/c^2$ produces pressure on illuminated surfaces.

## 2. Formulas

Constants: $\mu_0=4\pi\times 10^{-7}\text{ T}\cdot\text{m/A}$, $\mu_0/(2\pi)=2\times 10^{-7}\text{ T}\cdot\text{m/A}$, $\varepsilon_0=8.854\times 10^{-12}\text{ F/m}$, $c=2.998\times 10^8\text{ m/s}$, $1\text{ T}=10^4\text{ G}$.

### Magnetic forces, motion, and torque

![[phys2-9-01-lorentz-cyclotron-loop.webp|420]]
*Cyclotron orbit in uniform $\mathbf{B}$ into the page and torque couple on a current loop. Source: University Physics Ch. 27.*

$$\mathbf{F}=q(\mathbf{E}+\mathbf{v}\times\mathbf{B}),\quad F_B=|q|vB\sin\phi,\quad \Phi_B=BA\cos\theta$$ $$r=\frac{mv}{|q|B},\quad f=\frac{|q|B}{2\pi m},\quad v=\frac{E}{B},\quad V_H=\frac{IB}{n|q|t}$$ $$F=ILB\sin\phi,\quad \mu=NIA,\quad \tau=NIAB\sin\theta,\quad U=-\mu B\cos\theta$$

Symbols: $q$ ($\text{C}$), $m$ ($\text{kg}$), $v$ ($\text{m/s}$), $B$ ($\text{T}$), $E$ ($\text{V/m}$), $A$ ($\text{m}^2$), $\phi$ angle to $\mathbf{B}$, $\theta$ angle from normal $\hat{\mathbf{n}}$ to $\mathbf{B}$, $n$ carrier density ($\text{m}^{-3}$), $t$ thickness ($\text{m}$).

### Sources of magnetic field

![[phys2-9-02-biot-savart-ampere.webp|420]]
*Radial $B(r)$ profile for a solid wire, parallel busbar attraction, and solenoid Amperian loop. Source: Theraja Ch. 6; University Physics Ch. 28.*

$$d\mathbf{B}=\frac{\mu_0}{4\pi}\frac{I,d\mathbf{l}\times\hat{\mathbf{r}}}{r^2},\quad \oint\mathbf{B}\cdot d\mathbf{l}=\mu_0 I_{\text{enc}},\quad \frac{F}{L}=\frac{\mu_0 I_1 I_2}{2\pi d}$$

- Wire ($r\ge R$): $B=\frac{\mu_0 I}{2\pi r}$; inside solid wire ($r\le R$): $B=\frac{\mu_0 I r}{2\pi R^2}$.
- Loop center ($N$ turns): $B=\frac{\mu_0 NI}{2R}$; arc of angle $\alpha$ rad: $B=\frac{\mu_0 I\alpha}{4\pi R}$.
- Solenoid ($n=N/\ell$ turns/m): $B=\mu_0 nI$; toroid: $B=\frac{\mu_0 NI}{2\pi r}$.
- Matter: $B=\mu_0(H+M)=\mu_0\mu_r H$, where $H=nI$ ($\text{A/m}$), $\mu_r=1+\chi_m$.

### Electromagnetic induction

![[phys2-9-03-faraday-motional-emf.webp|420]]
*Motional emf on sliding rails and 90-degree flux-emf shift in an AC generator. Source: Theraja Ch. 7; University Physics Ch. 29.*

$$\mathcal{E}=-N\frac{d\Phi_B}{dt},\quad \oint\mathbf{E}\cdot d\mathbf{l}=-\frac{d\Phi_B}{dt}$$ $$|\mathcal{E}|_{\text{rod}}=BLv,\quad |\mathcal{E}|_{\text{pivot}}=\frac{1}{2}B\omega L^2,\quad \mathcal{E}(t)=NBA\omega\sin(\omega t)$$

Sliding rod closed by $R$: $I=BLv/R$, $F_B=B^2L^2v/R$, $P_{\text{mech}}=F_Bv=I^2R$. Generator: $\omega=2\pi(\text{rpm}/60)$, $\mathcal{E}_{\text{rms}}=\mathcal{E}_{\max}/\sqrt{2}$.

### Inductance, energy, and transients

![[phys2-9-04-rl-transient-lc-oscillation.webp|420]]
*Normalized RL growth/decay curves and LC versus damped RLC oscillations. Source: Theraja Ch. 22; University Physics Ch. 30.*

$$L=\frac{N\Phi_B}{i}=\frac{\mu_0\mu_r N^2 A}{\ell},\quad \mathcal{E}_L=-L\frac{di}{dt},\quad M=k\sqrt{L_1 L_2},\quad L_{\text{eq}}=L_1+L_2\pm 2M$$ $$U_B=\frac{1}{2}LI^2,\quad u_B=\frac{B^2}{2\mu_0\mu_r},\quad \tau=\frac{L}{R}$$ $$i_{\text{growth}}(t)=\frac{\mathcal{E}}{R}(1-e^{-t/\tau}),\quad i_{\text{decay}}(t)=I_0 e^{-t/\tau}$$ $$f_0=\frac{1}{2\pi\sqrt{LC}},\quad R_{\text{crit}}=2\sqrt{\frac{L}{C}},\quad \omega'=\sqrt{\frac{1}{LC}-\left(\frac{R}{2L}\right)^2}$$

At $t=\tau$: $63.2\%$ growth, $36.8\%$ decay. At $t=5\tau$: $99.3\%$ complete. Use $+$ for aiding, $-$ for opposing.

### Maxwell's equations and EM waves

![[phys2-9-05-displacement-current-maxwell.webp|420]]
*Capacitor surfaces $S_1$, $S_2$ reconciled by displacement current, and Maxwell's four equations. Source: University Physics Ch. 29, Ch. 32.*

$$I_d=\varepsilon_0\frac{d\Phi_E}{dt}=\varepsilon_0 A\frac{dE}{dt},\quad \oint\mathbf{B}\cdot d\mathbf{l}=\mu_0\left(I_c+\varepsilon_0\frac{d\Phi_E}{dt}\right)$$

Inside circular capacitor ($R$): $B=\frac{\mu_0 I_d r}{2\pi R^2}$ ($r\le R$); outside: $B=\frac{\mu_0 I_d}{2\pi r}$. Other equations: $\oint\mathbf{E}\cdot d\mathbf{A}=Q_{\text{enc}}/\varepsilon_0$, $\oint\mathbf{B}\cdot d\mathbf{A}=0$, $\oint\mathbf{E}\cdot d\mathbf{l}=-d\Phi_B/dt$.

![[phys2-9-06-em-wave-poynting.webp|420]]
*Transverse in-phase $\mathbf{E}$, $\mathbf{B}$, propagation vector $\mathbf{S}$, and EM spectrum. Source: University Physics Ch. 32.*

$$c=\frac{1}{\sqrt{\mu_0\varepsilon_0}},\quad v=\frac{c}{n},\quad n=\sqrt{K_e K_m},\quad E=cB,\quad c=\lambda f=\frac{\omega}{k}$$ $$\mathbf{S}=\frac{1}{\mu_0}(\mathbf{E}\times\mathbf{B}),\quad I=\frac{E_{\max}B_{\max}}{2\mu_0}=\frac{E_{\max}^2}{2\mu_0 c}=\frac{E_{\text{rms}}^2}{\mu_0 c},\quad u_{\text{avg}}=p_{\text{abs}}=\frac{I}{c},\quad p_{\text{ref}}=\frac{2I}{c}$$

## 3. Worked answers

**1. Mass spectrometer and coil torque.** Given: $q=+1.602\times 10^{-19}\text{ C}$, $m=1.993\times 10^{-26}\text{ kg}$, $E=1.50\times 10^4\text{ V/m}$, $B_1=0.050\text{ T}$, $B_2=0.250\text{ T}$. Coil: $N=80$, $0.12\text{ m}\times 0.08\text{ m}$, $I=4.5\text{ A}$, $B=0.60\text{ T}$, plane angle $30^\circ$.

- $v=(1.50\times 10^4\text{ V/m})/(0.050\text{ T})=\boxed{3.00\times 10^5\text{ m/s}}$
- $r=(1.993\times 10^{-26}\text{ kg})(3.00\times 10^5\text{ m/s})/[(1.602\times 10^{-19}\text{ C})(0.250\text{ T})]=\boxed{14.93\text{ cm}}$[^1]
- $f=(1.602\times 10^{-19}\text{ C})(0.250\text{ T})/[2\pi(1.993\times 10^{-26}\text{ kg})]=\boxed{319.8\text{ kHz}}$[^2]
- $\theta=90^\circ-30^\circ=60^\circ$; $A=0.0096\text{ m}^2$; $\mu=(80)(4.5\text{ A})(0.0096\text{ m}^2)=\boxed{3.456\text{ A}\cdot\text{m}^2}$
- $\tau=(3.456\text{ A}\cdot\text{m}^2)(0.60\text{ T})\sin 60^\circ=\boxed{1.796\text{ N}\cdot\text{m}}$
- $U=-(3.456\text{ A}\cdot\text{m}^2)(0.60\text{ T})\cos 60^\circ=\boxed{-1.037\text{ J}}$

**2. Parallel busbars and solenoid.** Given: $d=0.080\text{ m}$, $I_1=150\text{ A}$, $I_2=220\text{ A}$ (same direction), $L=2.50\text{ m}$. Solenoid: $\ell=0.40\text{ m}$, $N=1{,}200$, $I=3.5\text{ A}$.

- $B_1=(2\times 10^{-7}\text{ T}\cdot\text{m/A})(150\text{ A})/(0.080\text{ m})=\boxed{0.3750\text{ mT}}$
- $B_{\text{mid}}=|(2\times 10^{-7})(220-150)/0.040\text{ m}|=\boxed{0.3500\text{ mT}}$
- $F=[(2\times 10^{-7}\text{ T}\cdot\text{m/A})(150\text{ A})(220\text{ A})/(0.080\text{ m})](2.50\text{ m})=\boxed{0.2062\text{ N (attractive)}}$
- $B_{\text{sol}}=(4\pi\times 10^{-7}\text{ T}\cdot\text{m/A})(1{,}200/0.40\text{ m})(3.5\text{ A})=\boxed{13.19\text{ mT}}$

**3. Sliding rod and AC generator.** Given: $L=0.60\text{ m}$, $v=4.0\text{ m/s}$, $R=1.2\ \Omega$, $B=0.50\text{ T}$. Generator: $N=250$, $A=0.015\text{ m}^2$, $1{,}800\text{ rpm}$, $B=0.35\text{ T}$.

- $|\mathcal{E}|=(0.50\text{ T})(0.60\text{ m})(4.0\text{ m/s})=\boxed{1.200\text{ V}}$
- $I=(1.200\text{ V})/(1.2\ \Omega)=\boxed{1.000\text{ A}}$
- $F_B=(1.000\text{ A})(0.60\text{ m})(0.50\text{ T})=\boxed{0.3000\text{ N}}$; $P=F_Bv=I^2R=\boxed{1.200\text{ W}}$
- $\omega=2\pi(1{,}800/60\text{ s})=188.50\text{ rad/s}$
- $\mathcal{E}_{\max}=(250)(0.35\text{ T})(0.015\text{ m}^2)(188.50\text{ rad/s})=\boxed{247.4\text{ V}}$
- $\mathcal{E}_{\text{rms}}=(247.4\text{ V})/\sqrt{2}=\boxed{174.9\text{ V}}$

**4. Solenoid inductance, RL transient, and RLC damping.** Given: $N=800$, $\ell=0.32\text{ m}$, $a=0.025\text{ m}$, $R=16\ \Omega$, $\mathcal{E}=24\text{ V}$, $t=0.50\text{ ms}$, $C=10\ \mu\text{F}$.

- $A=\pi(0.025\text{ m})^2=1.9635\times 10^{-3}\text{ m}^2$
- $L=(4\pi\times 10^{-7}\text{ H/m})(800)^2(1.9635\times 10^{-3}\text{ m}^2)/(0.32\text{ m})=\boxed{4.935\text{ mH}}$
- $\tau=(4.935\times 10^{-3}\text{ H})/(16\ \Omega)=\boxed{0.3084\text{ ms}}$
- $i(0.50\text{ ms})=(24\text{ V}/16\ \Omega)(1-e^{-0.50/0.3084})=\boxed{1.203\text{ A}}$[^3]
- $U_B=\frac{1}{2}(4.935\times 10^{-3}\text{ H})(1.500\text{ A})^2=\boxed{5.552\text{ mJ}}$; $u_B=U_B/(A\ell)=\boxed{8.836\text{ J/m}^3}$
- $f_0=1/[2\pi\sqrt{(4.935\times 10^{-3}\text{ H})(10\times 10^{-6}\text{ F})}]=\boxed{716.5\text{ Hz}}$
- $R_{\text{crit}}=2\sqrt{(4.935\times 10^{-3}\text{ H})/(10\times 10^{-6}\text{ F})}=\boxed{44.43\ \Omega}$

**5. Displacement current in a charging capacitor.** Given: $R=0.060\text{ m}$, $I_c=1.80\text{ A}$.

- $I_d=I_c=\boxed{1.80\text{ A}}$
- $dE/dt=(1.80\text{ A})/[(8.854\times 10^{-12}\text{ F/m})\pi(0.060\text{ m})^2]=\boxed{1.798\times 10^{13}\text{ V/(m}\cdot\text{s)}}$
- $B(0.030\text{ m})=(2\times 10^{-7})(1.80\text{ A})(0.030\text{ m})/(0.060\text{ m})^2=\boxed{3.000\ \mu\text{T}}$
- $B(0.060\text{ m})=(2\times 10^{-7})(1.80\text{ A})/(0.060\text{ m})=\boxed{6.000\ \mu\text{T}}$
- $B(0.100\text{ m})=(2\times 10^{-7})(1.80\text{ A})/(0.100\text{ m})=\boxed{3.600\ \mu\text{T}}$

**6. Plane EM wave.** Given: $f=100\text{ MHz}$, $E_{\max}=120\text{ V/m}$ ($+y$), travel $+x$.

- $\lambda=(2.998\times 10^8\text{ m/s})/(100\times 10^6\text{ Hz})=\boxed{2.998\text{ m}}$
- $B_{\max}=(120\text{ V/m})/(2.998\times 10^8\text{ m/s})=\boxed{0.4003\ \mu\text{T}}$ ($+z$, since $\hat{\mathbf{j}}\times\hat{\mathbf{k}}=\hat{\mathbf{i}}$)
- $I=(120\text{ V/m})(4.003\times 10^{-7}\text{ T})/[2(4\pi\times 10^{-7}\text{ H/m})]=\boxed{19.11\text{ W/m}^2}$
- $u_{\text{avg}}=p_{\text{abs}}=(19.11\text{ W/m}^2)/(2.998\times 10^8\text{ m/s})=\boxed{6.375\times 10^{-8}\text{ J/m}^3\ (\text{or Pa})}$
- $F_{\text{ref}}=2(6.375\times 10^{-8}\text{ Pa})(2.0\text{ m}^2)=\boxed{2.550\times 10^{-7}\text{ N}}$

## 4. Traps

1. **Static $\mathbf{B}$ changes speed.** Wrong: it changes direction only ($W_B=0$).
2. **Keeping the right-hand rule sign for electrons.** Reverse $\mathbf{v}\times\mathbf{B}$ for negative charges.
3. **Confusing coil-plane angle with normal angle.** Use $\theta=90^\circ-\alpha$ in $\Phi_B=BA\cos\theta$ and $\tau=NIAB\sin\theta$.
4. **Assuming parallel currents repel.** Same-direction currents attract; opposite-direction repel.
5. **Plugging total turns $N$ into $B=\mu_0 nI$.** Divide by solenoid length $\ell$ in meters.
6. **Using $B=\mu_0 I/(2\pi r)$ inside a solid wire.** Inside ($r\le R$), $B=\mu_0 I r/(2\pi R^2)$.
7. **Lenz's law opposing $\mathbf{B}$ itself.** It opposes the *change* $d\Phi_B/dt$.
8. **Dropping $1/2$ for a pivoted rotating bar.** $|\mathcal{E}|=\frac{1}{2}B\omega L^2$.
9. **Writing $\tau=LR$.** Use $\tau=L/R$.
10. **Applying $\sum V=0$ around changing flux.** Induced electric fields are non-conservative.
11. **Inverting the EM ratio.** $E=cB$, so $B=E/c$.
12. **Mixing peak and rms in $I$, or dropping $2$ on reflection.** Peak uses $E_{\max}^2/(2\mu_0 c)$; rms uses $E_{\text{rms}}^2/(\mu_0 c)$; reflection gives $p_{\text{ref}}=2I/c$.

[^1]: Reading pack rounds these to $14.92\text{ cm}$ and $319.9\text{ kHz}$; unrounded inputs give $14.93\text{ cm}$ and $319.8\text{ kHz}$.

[^2]: Reading pack rounds these to $14.92\text{ cm}$ and $319.9\text{ kHz}$; unrounded inputs give $14.93\text{ cm}$ and $319.8\text{ kHz}$.

[^3]: Reading pack rounds this to $1.204\text{ A}$; unrounded $L$ and $\tau$ give $1.203\text{ A}$.
