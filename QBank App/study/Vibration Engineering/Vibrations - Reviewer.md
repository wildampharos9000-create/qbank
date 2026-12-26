---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Vibration Engineering
topic: "Vibrations"
drill: vib-vibrations
board-subject: MD
tags:
  - vibration-engineering
  - reviewer
---
# Vibrations - Reviewer

> [!abstract] What this lesson asks for
> - Classify vibrations (free/forced, undamped/damped, linear/nonlinear, discrete/continuous), count DOF, and define stability terms (perturbation, instability, attractor, dynamic seal).
> - Solve SHM period, frequency, circular frequency, peak velocity/acceleration, and accelerating force $F=m\omega^2 x$.
> - Reduce series/parallel springs, elastic members (rods, beams, helical springs, shafts), and equivalent masses to SDOF parameters.
> - Compute undamped natural frequency via $\omega_n=\sqrt{k/m}$, static deflection $\sqrt{g/\delta_{\text{st}}}$ (avoiding partial-load traps), and torsional stiffness $k_t=GJ/L$.
> - Identify viscous damping regimes, find $\delta,\zeta,\omega_d,c$ from free decay, distinguish Coulomb and hysteretic damping, and size recoil springs with critical return dampers.
> - Evaluate forced response $M(r)$, phase lag $\phi$, half-power $Q$, viscous loss per cycle, rotating unbalance amplitude, and shaft critical speed $N_c$.
> - Compute transmissibility $T_r$, size isolators above $r=\sqrt{2}$, and distinguish vibrometers from accelerometers.

Full treatment, derivations and every worked step: [[Vibrations]].

## 1. Terms

- **Degrees of freedom (DOF):** Minimum independent coordinates needed to locate every mass at any instant. An $n$-DOF discrete system has $n$ coupled ODEs and $n$ natural frequencies; continuous members have infinite DOF.
- **Vibration classes:** **Free** (disturbed, no driving force) vs. **forced** (continuous external force or base motion); **undamped** vs. **damped** (energy lost as heat); **linear** ($F_s=kx$, $F_d=c\dot{x}$, superposition holds) vs. **nonlinear**; **discrete** (lumped) vs. **continuous** (distributed mass and elasticity).
- **Perturbation, stability, and instability:** A **perturbation** is a small disturbance from equilibrium. A **stable** system returns to or stays bounded near equilibrium; **instability** means small disturbances grow with time.
- **Attractor:** A point or closed trajectory in phase space that nearby orbits converge toward (static equilibrium in a damped oscillator, or a limit cycle).
- **Oscillation and dynamic seal:** **Oscillation** is repetitive back-and-forth motion about equilibrium. A **dynamic seal** seals parts with relative rotating, reciprocating, or vibratory motion, unlike a static gasket.
- **Simple harmonic motion (SHM):** Motion obeying $\ddot{x}=-\omega^2 x$. **Amplitude $X$** is peak displacement from equilibrium (half of peak-to-peak $2X$). Velocity leads displacement by $90^\circ$; acceleration leads velocity by $90^\circ$ ($180^\circ$ opposite displacement).
- **Viscous damping regimes:** **Underdamped** ($0<\zeta<1$) oscillates with exponential decay $Xe^{-\zeta\omega_n t}$; **critically damped** ($\zeta=1$) returns fastest with zero overshoot; **overdamped** ($\zeta>1$) creeps back without oscillating.
- **Coulomb vs. structural damping:** **Coulomb** dry friction ($F_d=\mu N$) keeps $\omega=\omega_n$, decays amplitude linearly by $4\mu N/k$ per cycle, and stops in the dead zone $|x|\le\mu N/k$. **Structural (hysteretic)** damping dissipates $\pi\eta kX^2$ per cycle independent of $\omega$.
- **Resonance and bands:** **Resonance** ($\omega=\omega_n$, $r=1$) gives $\phi=90^\circ$ and $M(1)=1/(2\zeta)=Q$. Response splits into stiffness-controlled ($r\ll1$, $\phi\approx0^\circ$), damping-controlled ($r\approx1$), and mass-controlled ($r\gg1$, $\phi\to180^\circ$) bands.
- **Critical speed and balancing:** **Critical speed ($N_c$)** matches the shaft's bending natural frequency, causing synchronous whirling. **Stiff shafts** run at $N_{\text{op}}\le0.7N_c$; **flexible shafts** run at $N_{\text{op}}\ge1.4N_c$ and self-center ($\phi\to180^\circ$). **Static balancing** zeroes force ($\sum m_i\mathbf{r}_i=\mathbf{0}$) on thin disks; **dynamic balancing** uses two planes to zero force and rocking couples ($\sum m_i\mathbf{r}_i z_i=\mathbf{0}$).
- **Transmissibility ($T_r$) and isolation:** Force ratio $F_T/F_0$, equal to motion ratio $X/Y$. Isolation ($T_r<1$) requires $r>\sqrt{2}\approx1.414$.
- **Seismic instruments:** **Vibrometer** uses low $\omega_n$ ($r\ge3$) so $Z\approx Y$ reads displacement. **Accelerometer** uses high $\omega_n$ ($r\le0.3$, $\zeta\approx0.70$) so $Z\approx a_{\max}/\omega_n^2$ reads acceleration.

| Isolator type | Operating band | Typical static deflection |
|---|---|---|
| Cork, felt, or neoprene pads | $>30\,\text{Hz}$ | $1\text{ to }3\,\text{mm}$ |
| Rubber-in-shear mounts | $10\text{ to }30\,\text{Hz}$ | $3\text{ to }12\,\text{mm}$ ($\zeta\approx0.05\text{ to }0.10$) |
| Helical steel coil springs | $3\text{ to }15\,\text{Hz}$ | $15\text{ to }50\,\text{mm}$ (low damping) |
| Air springs / inertia blocks | $1\text{ to }5\,\text{Hz}$ | Lowers CG and amplitude |

## 2. Formulas

### SHM and equivalent elements

$$x(t)=X\cos(\omega t-\phi),\qquad \tau=\frac{1}{f}=\frac{2\pi}{\omega},\qquad \omega=2\pi f=\frac{2\pi N}{60}$$

- Kinematics and force: $v_{\max}=\omega X$, $a_{\max}=\omega^2 X$, $F=m\omega^2 x$ ($x$ from mid-travel).
- Parallel springs: $k_{\text{eq}}=\sum k_i$. Series springs: $\frac{1}{k_{\text{eq}}}=\sum\frac{1}{k_i}$ (two springs: $\frac{k_1k_2}{k_1+k_2}$).
- Equivalent inertia/stiffness: heavy spring $m_{\text{eff}}=m+\frac{1}{3}m_s$; lever (spring at $a$, mass at $b$) $k_{\text{eq}}=k(a/b)^2$; rolling cylinder $m_{\text{eq}}=m+I_G/R^2$.
- Structural stiffness: rod $k=\frac{AE}{L}$; helical spring $k=\frac{Gd^4}{8D^3N_a}$; cantilever $k=\frac{3EI}{L^3}$; simply supported midspan $k=\frac{48EI}{L^3}$; off-center ($L=a+b$) $k=\frac{3EIL}{a^2b^2}$; fixed-fixed $k=\frac{192EI}{L^3}$; shaft torsion $k_t=\frac{GJ}{L}$ ($J=\frac{\pi d^4}{32}$, bending $I=\frac{\pi d^4}{64}$).

![[vib-01-shm-phasor-and-elements.webp|420]]
*SDOF mass-spring-damper free-body diagram and SHM waveforms showing $90^\circ$ phase leads. Rao 2019, Sec. 1.9 and 2.1.*

![[vib-02-spring-combinations-stiffness.webp|420]]
*Equivalent stiffness models for springs, cantilever and off-center beams, and torsional shafts. Rao MV, Sec. 1.7.*

### Free undamped and damped vibration

$$\omega_n=\sqrt{\frac{k}{m}}=\sqrt{\frac{g}{\delta_{\text{st}}}},\qquad f_n\approx\frac{15.76}{\sqrt{\delta_{\text{st}}\,[\text{mm}]}}\,\text{Hz}\approx\frac{3.127}{\sqrt{\delta_{\text{st}}\,[\text{in}]}}\,\text{Hz}$$

- Standard gravity: $g=9.80665\,\text{m/s}^2=9806.65\,\text{mm/s}^2=386.088\,\text{in/s}^2$.
- Torsional pendulum: $\omega_n=\sqrt{\frac{k_t}{I}}=\sqrt{\frac{GJ}{IL}}$, $\tau_n=\frac{2\pi}{\omega_n}$; thin disk $I=\frac{1}{2}mR^2$.
- Viscous damping: $c_c=2m\omega_n=2\sqrt{km}$, $\zeta=\frac{c}{c_c}$, $\omega_d=\omega_n\sqrt{1-\zeta^2}$, $\tau_d=\frac{2\pi}{\omega_d}$.
- Logarithmic decrement ($n$ cycles): $\delta=\frac{1}{n}\ln\!\left(\frac{x_0}{x_n}\right)=\frac{2\pi\zeta}{\sqrt{1-\zeta^2}}\implies\zeta=\frac{\delta}{\sqrt{4\pi^2+\delta^2}}$ (for $\zeta<0.1$, $\delta\approx2\pi\zeta$).
- Non-viscous: Coulomb $\Delta X_{\text{cycle}}=\frac{4\mu N}{k}$, dead zone $|x|\le\frac{\mu N}{k}$; structural $\Delta W_{\text{hyst}}=\pi hX^2=\pi\eta kX^2$, $c_{\text{eq}}=\frac{\eta k}{\omega}$.
- Recoil absorber (undamped recoil, critical return): $k=\frac{mv_0^2}{x_{\max}^2}$, $c_c=2\sqrt{km}=\frac{2mv_0}{x_{\max}}$.

![[vib-03-static-deflection-and-torsional.webp|420]]
*Undamped natural frequency versus static deflection and partial-load vs. full-weight deflection. Rao MV, Sec. 2.2.*

![[vib-04-viscous-vs-coulomb-decay.webp|420]]
*Viscous exponential decay versus Coulomb linear decay and recoil return curves ($\zeta=0.5,1,1.8$). Rao MV, Sec. 2.6 to 2.7.*

### Forced vibration, critical speed, and isolation

$$M(r)=\frac{X}{F_0/k}=\frac{1}{\sqrt{(1-r^2)^2+(2\zeta r)^2}},\qquad \tan\phi=\frac{2\zeta r}{1-r^2},\qquad r=\frac{\omega}{\omega_n}$$

- Half-power bandwidth ($\zeta\le0.1$): $Q=\frac{1}{2\zeta}\approx\frac{\omega_n}{\omega_2-\omega_1}$. Viscous loss: $\Delta W_d=\pi c\omega X^2$, $c_{\text{eq}}=\frac{\Delta W}{\pi\omega X^2}$.
- Rotating unbalance ($F_0=m_0e\omega^2$, total mass $M$): $\frac{MX}{m_0e}=\frac{r^2}{\sqrt{(1-r^2)^2+(2\zeta r)^2}}$; $X_{\text{res}}=\frac{m_0e}{2\zeta M}$; $X_\infty=\frac{m_0e}{M}$.
- Lowest critical speed: $N_c=\frac{30}{\pi}\sqrt{\frac{g}{\delta_{\text{st}}}}\approx\frac{945.8}{\sqrt{\delta_{\text{st}}\,[\text{mm}]}}\,\text{rpm}\approx\frac{187.7}{\sqrt{\delta_{\text{st}}\,[\text{in}]}}\,\text{rpm}$; off-center pulley $\delta_{\text{st}}=\frac{Wa^2b^2}{3EIL}$.
- Dunkerley's lower bound: $\frac{1}{\omega_1^2}\approx\frac{1}{\omega_{00}^2}+\sum\frac{1}{\omega_{ii}^2}$.
- Transmissibility and isolation:
$$T_r=\frac{F_T}{F_0}=\frac{X}{Y}=\sqrt{\frac{1+(2\zeta r)^2}{(1-r^2)^2+(2\zeta r)^2}},\qquad \eta_{\text{iso}}=(1-T_r)\times100\%$$
  Undamped ($r>\sqrt{2}$): $T_r=\frac{1}{r^2-1}\implies r=\sqrt{1+\frac{1}{T_r}}$.
- Seismic instrument relative motion: $\frac{Z}{Y}=\frac{r^2}{\sqrt{(1-r^2)^2+(2\zeta r)^2}}$.

![[vib-05-magnification-phase-qfactor.webp|420]]
*Magnification factor $M(r)$ across bands with half-power bandwidth $\Delta r$, and phase lag $\phi(r)$ crossing $90^\circ$ at $r=1$. Rao 2019, Sec. 2.1.2.*

![[vib-07-transmissibility-isolation.webp|420]]
*Transmissibility $T_r(r)$ crossing $1$ at $r=\sqrt{2}$ and seismic instrument response $Z/Y$ bands. Rao MV, Sec. 3.6 and 10.5.*

## 3. Worked answers

**1. SHM accelerating force:** $m=0.77\,\text{kg}$, $N=175\,\text{osc/min}$, $x=50\,\text{mm}$.
- $f=175/60=2.9167\,\text{Hz}$, $\tau=1/2.9167=\boxed{0.343\,\text{s}}$
- $\omega=2\pi(2.9167\,\text{Hz})=\boxed{18.33\,\text{rad/s}}$
- $F=(0.77\,\text{kg})(18.326\,\text{rad/s})^2(0.050\,\text{m})=\boxed{12.93\,\text{N}}$

**2. Series and parallel springs:** (a) $k_A=2\,\text{kN/m}$, $k_B=1\,\text{kN/m}$ series, $m=50\,\text{kg}$; (b) 7 parallel at $560\,\text{lbf/in}$, $m=300\,\text{kg}$.
- (a) $k_{\text{eq}}=\frac{(2000)(1000)}{3000}=666.67\,\text{N/m}$, $\omega_n=\sqrt{666.67/50}=3.6515\,\text{rad/s}$, $\tau_n=\frac{2\pi}{3.6515}=\boxed{1.72\,\text{s}}$
- (b) $k_{\text{each}}=560\times\frac{4.44822\,\text{N}}{0.0254\,\text{m}}=98{,}071\,\text{N/m}$, $k_{\text{eq}}=7(98{,}071)=686{,}497\,\text{N/m}$
- $\omega_n=\sqrt{686{,}497/300}=47.836\,\text{rad/s}$, $\tau_n=\frac{2\pi}{47.836}=\boxed{0.1313\,\text{s}}$ ($f_n=7.61\,\text{Hz}$)

**3. Static deflection and partial-load truck:** (a) $500\,\text{lb}$ tip load, $\delta_{\text{st}}=2.0\,\text{in}$; (b) $\Delta W=25{,}000\,\text{lb}$ lowers truck $\Delta\delta=5.0\,\text{in}$, $W_{\text{total}}=40{,}000\,\text{lb}$.
- (a) $\omega_n=\sqrt{\frac{386.088\,\text{in/s}^2}{2.0\,\text{in}}}=13.894\,\text{rad/s}$, $f_n=\frac{13.894}{2\pi}=\boxed{2.21\,\text{Hz}}$
- (b) $k=\frac{25{,}000\,\text{lb}}{5.0\,\text{in}}=5000\,\text{lb/in}$, $\delta_{\text{st}}=\frac{40{,}000\,\text{lb}}{5000\,\text{lb/in}}=8.0\,\text{in}$
- $\omega_n=\sqrt{\frac{386.088\,\text{in/s}^2}{8.0\,\text{in}}}=6.947\,\text{rad/s}$, $f_n=\frac{6.947}{2\pi}=\boxed{1.106\,\text{Hz}}$

**4. Torsional pendulum:** Shaft $L=0.50\,\text{m}$, $d=5.0\,\text{mm}$, $G=8.0\times10^4\,\text{MPa}$; disk $m=3.0\,\text{kg}$, $R=0.30\,\text{m}$.
- $J=\frac{\pi(0.0050\,\text{m})^4}{32}=6.1359\times10^{-11}\,\text{m}^4$, $k_t=\frac{(8.0\times10^{10}\,\text{Pa})(6.1359\times10^{-11}\,\text{m}^4)}{0.50\,\text{m}}=\boxed{9.82\,\text{N}\cdot\text{m/rad}}$
- $I=\frac{1}{2}(3.0\,\text{kg})(0.30\,\text{m})^2=\boxed{0.135\,\text{kg}\cdot\text{m}^2}$
- $\omega_n=\sqrt{9.8175/0.135}=\boxed{8.53\,\text{rad/s}}$, $\tau_n=\frac{2\pi}{8.528}=\boxed{0.737\,\text{s}}$

**5. Logarithmic decrement:** $m=25\,\text{kg}$, $k=10{,}000\,\text{N/m}$, $x_0=18.0\,\text{mm}$, $x_5=4.5\,\text{mm}$ ($n=5$).
- $\delta=\frac{1}{5}\ln(18.0/4.5)=\boxed{0.277}$, $\zeta=\frac{0.2773}{\sqrt{4\pi^2+0.2773^2}}=\boxed{0.0441}$
- $\omega_n=\sqrt{10{,}000/25}=20.00\,\text{rad/s}$, $\omega_d=20.00\sqrt{1-0.04408^2}=\boxed{19.98\,\text{rad/s}}$, $\tau_d=\frac{2\pi}{19.98}=\boxed{0.314\,\text{s}}$
- $c_c=2\sqrt{(10{,}000)(25)}=1000\,\text{N}\cdot\text{s/m}$, $c=(0.04408)(1000)=\boxed{44.1\,\text{N}\cdot\text{s/m}}$

**6. Recoil spring and return damper:** $m=4536\,\text{kg}$, $v_0=12.0\,\text{m/s}$, $x_{\max}=3.0\,\text{m}$.
- $k=\frac{(4536\,\text{kg})(12.0\,\text{m/s})^2}{(3.0\,\text{m})^2}=72{,}576\,\text{N/m}=\boxed{72.6\,\text{kN/m}}$
- $c_c=2\sqrt{(72{,}576\,\text{N/m})(4536\,\text{kg})}=36{,}288\,\text{N}\cdot\text{s/m}=\boxed{36.3\,\text{kN}\cdot\text{s/m}}$

**7. Forced damped motor:** $m=40\,\text{kg}$, $k=16{,}000\,\text{N/m}$, $c=160\,\text{N}\cdot\text{s/m}$, $F_0=240\,\text{N}$, $f=2.50\,\text{Hz}$.
- $\omega_n=\sqrt{16{,}000/40}=20.00\,\text{rad/s}$, $c_c=2\sqrt{(16{,}000)(40)}=1600\,\text{N}\cdot\text{s/m}$, $\zeta=160/1600=\boxed{0.100}$
- $\omega=2\pi(2.50)=15.708\,\text{rad/s}$, $r=15.708/20.00=\boxed{0.785}$, $\delta_{\text{st}}=240/16{,}000=15.0\,\text{mm}$
- $M=\frac{1}{\sqrt{(1-0.7854^2)^2+(0.1571)^2}}=2.415$, $X=(15.0\,\text{mm})(2.415)=\boxed{36.2\,\text{mm}}$, $\phi=\tan^{-1}(0.1571/0.3831)=\boxed{22.3^\circ}$
- $X_{\text{res}}=\frac{15.0\,\text{mm}}{2(0.100)}=\boxed{75.0\,\text{mm}}$, $\Delta W_d=\pi(160\,\text{N}\cdot\text{s/m})(15.708\,\text{rad/s})(0.03622\,\text{m})^2=\boxed{10.36\,\text{J/cycle}}$

**8. Off-center pulley critical speed:** $d=1.58\,\text{in}$, $W=800\,\text{lb}$, $a=5.0\,\text{in}$, $b=15.0\,\text{in}$, $L=20.0\,\text{in}$, $E=30\times10^6\,\text{psi}$.
- $I=\frac{\pi(1.58\,\text{in})^4}{64}=0.30591\,\text{in}^4$, $\delta_{\text{st}}=\frac{(800\,\text{lb})(5.0)^2(15.0)^2}{3(30\times10^6\,\text{psi})(0.30591\,\text{in}^4)(20.0\,\text{in})}=0.008172\,\text{in}$
- $\omega_c=\sqrt{\frac{386.088\,\text{in/s}^2}{0.008172\,\text{in}}}=217.36\,\text{rad/s}$, $N_c=\frac{30(217.36)}{\pi}=\boxed{2076\,\text{rpm}}$

**9. Rotating unbalance (fan):** $M=120\,\text{kg}$, $k=48{,}000\,\text{N/m}$, $\zeta=0.15$, $m_0=0.40\,\text{kg}$, $e=0.150\,\text{m}$, $N=900\,\text{rpm}$.
- $\omega_n=\sqrt{48{,}000/120}=20.00\,\text{rad/s}$, $\omega=\frac{2\pi(900)}{60}=94.25\,\text{rad/s}$, $r=94.25/20.00=4.712$
- $\frac{m_0e}{M}=0.500\,\text{mm}$, $X=(0.500\,\text{mm})\frac{4.712^2}{\sqrt{(1-4.712^2)^2+(1.414)^2}}=\boxed{0.522\,\text{mm}}$
- $X_{\text{res}}=\frac{0.500\,\text{mm}}{2(0.15)}=\boxed{1.67\,\text{mm}}$, $X_\infty=\boxed{0.500\,\text{mm}}$

**10. Compressor isolator sizing:** $m=500\,\text{kg}$, $N=1200\,\text{rpm}$, 4 parallel mounts, $\eta_{\text{iso}}=85\%$ ($T_r=0.15$); check $\zeta=0.10$.
- $f=20.00\,\text{Hz}$, $\omega=125.66\,\text{rad/s}$, $r=\sqrt{1+1/0.15}=\boxed{2.77}$, $\omega_n=125.66/2.769=45.38\,\text{rad/s}$, $f_n=\boxed{7.22\,\text{Hz}}$
- $k_{\text{total}}=(500\,\text{kg})(45.384\,\text{rad/s})^2=\boxed{1030\,\text{kN/m}}$, $k_{\text{mount}}=1029.9/4=\boxed{257.5\,\text{kN/m}}$
- $\delta_{\text{st}}=\frac{(500\,\text{kg})(9.80665\,\text{m/s}^2)}{1.0299\times10^6\,\text{N/m}}=\boxed{4.76\,\text{mm}}$
- At $\zeta=0.10$: $T_{r,\text{damped}}=\sqrt{\frac{1+(0.5538)^2}{(1-2.769^2)^2+(0.5538)^2}}=0.1709$, $\eta_{\text{iso}}=\boxed{82.9\%}$

## 4. Traps

- **Gravity unit mismatch:** Using $g=32.2\,\text{ft/s}^2$ with $\delta_{\text{st}}$ or $k$ in inches cuts $\omega_n$ and $f_n$ by $\sqrt{12}=3.464$. Match inches with $386.1\,\text{in/s}^2$ and millimeters with $9807\,\text{mm/s}^2$.
- **Partial-load static deflection:** Never plug an incremental deflection $\Delta\delta$ from an added cargo $\Delta W$ into $\sqrt{g/\delta_{\text{st}}}$. Find $k=\Delta W/\Delta\delta$ first, then $\delta_{\text{st}}=W_{\text{total}}/k$.
- **Series vs. parallel springs:** Springs follow capacitor rules (parallel adds directly, series adds reciprocals). Two springs on opposite sides of a sliding block deflect equally and act in **parallel**.
- **Bending $I$ vs. torsional $J$ vs. disk mass inertia $I$:** Shaft bending and critical speed use $I=\pi d^4/64$; torsion uses $J=\pi d^4/32=2I$. In a torsional pendulum, $J$ ($\text{m}^4$) belongs to the shaft while $I=\frac{1}{2}mR^2$ ($\text{kg}\cdot\text{m}^2$) belongs to the disk.
- **Frequency and amplitude slips:** Convert $\text{Hz}$ or $\text{rpm}$ to $\omega$ ($\text{rad/s}$) before squaring in $m\omega^2 x$ or $m_0e\omega^2$. Amplitude $X$ is from mid-travel, not peak-to-peak ($2X$).
- **Stiffer mounts and heavy damping in isolation:** Stiffer mounts raise $\omega_n$, lower $r$ toward $\sqrt{2}$, and worsen transmitted force. Adding damping in the isolation band ($r>\sqrt{2}$) raises $T_r$ and cuts $\eta_{\text{iso}}$.
- **Isolation efficiency vs. transmissibility:** $85\%$ isolation means $15\%$ transmitted ($T_r=0.15$), not $T_r=0.85$.
- **Vibrometer vs. accelerometer:** Vibrometers need a soft sensor ($\omega_n\ll\omega$, $r\gg1$); accelerometers need a stiff sensor ($\omega_n\gg\omega$, $r\ll1$).
