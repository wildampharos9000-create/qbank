---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Physics for Engineers
topic: "Waves, sound, optics & modern physics"
drill: phys-oscillations-mechanical-waves-and
board-subject: MESL
tags:
  - physics-for-engineers
  - reviewer
  - oscillations
  - mechanical-waves
  - sound
---

# Oscillations, Mechanical Waves, and Sound - Reviewer

> [!abstract] What this lesson asks for
> - SHM kinematics, initial conditions, spring combinations, vertical spring deflection, and mechanical energy.
> - Simple, physical, and torsional pendulums; viscous damping regimes, quality factor $Q$, and forced resonance.
> - Traveling wave equations, wave speed vs. particle speed, string wave speed, and transmitted power.
> - Boundary reflection, standing-wave nodes and antinodes, and fixed-string harmonics.
> - Speed of sound (SI and English $g_c$), decibels, pipes, beats, Doppler shifts, and Mach cones.

Full treatment and derivations: [[Oscillations, Mechanical Waves, and Sound]].

## 1. Terms

- **Simple harmonic motion (SHM):** Periodic motion under a linear restoring force directed toward equilibrium ($\ddot{x}+\omega^2 x=0$).
- **Amplitude ($A$) and phase constant ($\phi$):** $A>0$ is peak displacement from equilibrium; $\phi$ sets initial position and velocity at $t=0$.
- **Angular frequency ($\omega$), period ($T$), and frequency ($f$):** $\omega=2\pi f=2\pi/T$. In ideal SHM, $T$ is independent of $A$.
- **Static deflection ($\delta_{\text{st}}$):** Stretch of a vertical spring under hanging weight. It shifts equilibrium down without changing $T$.
- **Physical pendulum:** A rigid body oscillating under gravity about a pivot offset by $d$ from its center of mass; equivalent length is $L_{\text{eq}}=I/(md)$.
- **Torsional pendulum:** A rigid body on an elastic shaft with torsional stiffness $\kappa$ ($\tau=-\kappa\theta$), exact without small-angle approximation.
- **Damping regimes:** Compared against critical damping $b_c=2\sqrt{mk}$ ($\zeta=b/b_c$): **underdamped** ($\zeta<1$, decaying oscillation), **critically damped** ($\zeta=1$, fastest non-oscillatory return), **overdamped** ($\zeta>1$, slow exponential return).
- **Quality factor ($Q$) and resonance:** $Q$ is $2\pi$ times stored energy over energy lost per cycle. Resonance occurs when driving frequency $\omega_d$ nears $\omega_0$.
- **Transverse vs. longitudinal wave:** Particle motion is perpendicular to propagation in transverse waves (strings) and parallel in longitudinal waves (sound).
- **Standing wave:** Stationary pattern from two waves of equal frequency, speed, and amplitude traveling in opposite directions. **Nodes** (zero amplitude) and **antinodes** (peak $2A$) alternate every $\lambda/4$.
- **Harmonics and overtones:** Mode $n=1$ is fundamental. Fixed strings and open-open pipes have all integer $n$ (first overtone $n=2$); stopped pipes have odd $n$ only (first overtone $n=3$).
- **Sound intensity ($I$) and level ($\beta$):** $I$ is acoustic power per unit area ($\text{W/m}^2$); $\beta$ expresses $I$ in decibels relative to $I_0=10^{-12}\text{ W/m}^2$.
- **Beats:** Loudness pulsations from two close frequencies $f_1$ and $f_2$ superposing.
- **Mach cone:** Conical shock front behind a supersonic source ($M=v_s/v>1$).

## 2. Formulas

### SHM, springs, and energy

$$F_x=-kx, \qquad \omega=\sqrt{\frac{k}{m}}=\sqrt{\frac{g}{\delta_{\text{st}}}}, \qquad T=\frac{1}{f}=\frac{2\pi}{\omega}$$

- English ($m$ in $\text{lb}_m$, $k$ in $\text{lb}_f/\text{ft}$): $\omega=\sqrt{kg_c/m}$, $g_c=32.174\text{ lb}_m\cdot\text{ft}/(\text{lb}_f\cdot\text{s}^2)$.
- Kinematics: $x=A\cos(\omega t+\phi)$, $v_{\max}=\omega A$, $a_{\max}=\omega^2 A$.
- Initial state: $A=\sqrt{x_0^2+(v_0/\omega)^2}$, $\tan\phi=-v_0/(\omega x_0)$ ($\cos\phi$ matches sign of $x_0$, $\sin\phi$ matches $-v_0$).
- Springs: parallel $k_{\text{eq}}=\sum k_i$; series $k_{\text{eq}}^{-1}=\sum k_i^{-1}$.
- Energy: $E=\frac{1}{2}mv^2+\frac{1}{2}kx^2=\frac{1}{2}kA^2$, $v=\pm\omega\sqrt{A^2-x^2}$.

![[phys1-7-01-shm-kinematics-energy.png|420]]
*SHM kinematics, energy exchange, and vertical spring deflection $\delta_{\text{st}}$. Reading pack §1.3.*

### Pendulums, damping, and resonance

- Simple ($\theta\lesssim 15^\circ$): $T=2\pi\sqrt{L/g}$. Physical: $T=2\pi\sqrt{I/(mgd)}$, $I=I_{\text{cm}}+md^2$, $d_{\min}=\sqrt{I_{\text{cm}}/m}$. Torsional: $T=2\pi\sqrt{I/\kappa}$.
- Damping: $\gamma=b/(2m)$, $\omega'=\sqrt{\omega_0^2-\gamma^2}$, $A(t)=A_0e^{-\gamma t}$, $b_c=2\sqrt{mk}$, $\zeta=b/b_c$, $Q=\omega_0 m/b=1/(2\zeta)$, $\delta=\ln(x_n/x_{n+1})\approx 2\pi\zeta$. $$A(\omega_d)=\frac{F_0/k}{\sqrt{\left[1-(\omega_d/\omega_0)^2\right]^2+\left[2\zeta(\omega_d/\omega_0)\right]^2}}$$

![[phys1-7-02-pendulums-damping-resonance.png|420]]
*Pendulums, viscous damping regimes, and forced resonance. Reading pack §2.3.*

### Mechanical waves and standing waves

$$y(x,t)=A\cos(kx\mp\omega t+\phi), \qquad k=\frac{2\pi}{\lambda}, \qquad v=\lambda f=\frac{\omega}{k}$$ Minus travels in $+x$; plus travels in $-x$.

- Particle peaks: $v_{y,\max}=\omega A$, $a_{y,\max}=\omega^2 A$.
- String ($\mu=m/L$): $v=\sqrt{T/\mu}$ (SI) or $\sqrt{Tg_c/\mu_{\text{lbm/ft}}}$ (English); $P_{\text{avg}}=\frac{1}{2}\mu\omega^2 A^2 v$.
- Fixed string: $y=(2A\sin kx)\cos\omega t$, $\lambda_n=2L/n$, $f_n=nv/(2L)$ ($n=1,2,3,\dots$). Adjacent nodes are $\lambda/2$ apart.

![[phys1-7-03-traveling-wave-string.png|420]]
*Wave speed $v$ vs. particle velocity $v_y$, and string element tension. Reading pack §3.2.*

![[phys1-7-04-standing-waves-modes.png|420]]
*Boundary reflection phase rules and fixed-string harmonics. Reading pack §4.2.*

### Sound, pipes, beats, and Doppler

- Pressure peak: $\Delta p_{\max}=Bks_{\max}=\rho v\omega s_{\max}$ ($90^\circ$ out of phase with $s$).
- Sound speed: fluid $\sqrt{B/\rho}$; rod $\sqrt{E/\rho}$; ideal gas $\sqrt{kR_{\text{sp}}T_K}$ (SI) or $\sqrt{kg_c R_{\text{sp}}T_R}$ (English); dry air $v\approx 331.3+0.606T_C\text{ m/s}$.
- Intensity and dB: $I=P/(4\pi r^2)$, $\beta=10\log_{10}(I/10^{-12})$, $\beta_2-\beta_1=20\log_{10}(r_1/r_2)$.
- Open pipe: $f_n=nv/(2L)$ (all $n$). Stopped pipe: $f_n=nv/(4L)$ (odd $n$). End correction: $+0.30d$ per open end.
- Beats: $f_{\text{beat}}=|f_1-f_2|$. Doppler: $f'=f\dfrac{v\pm v_o}{v\mp v_s}$ (upper: approach). Mach: $\sin\theta=v/v_s=1/M$.

Constants: $g=9.81\text{ m/s}^2=32.174\text{ ft/s}^2$; $g_c=32.174\text{ lb}_m\cdot\text{ft}/(\text{lb}_f\cdot\text{s}^2)$; air $k=1.40$, $R=287\text{ J/(kg}\cdot\text{K)}=53.342\text{ ft}\cdot\text{lb}_f/(\text{lb}_m\cdot^\circ\text{R})$; steel $E=207\text{ GPa}$, $\rho=7850\text{ kg/m}^3$.

![[phys1-7-05-sound-pipes-doppler.png|420]]
*Pipe displacement modes, beat envelope, and Mach cone. Reading pack §5.4.*

## 3. Worked answers

**1. SHM initial conditions.** $m=0.50\text{ kg}$, $k=200\text{ N/m}$, $x_0=+0.040\text{ m}$, $v_0=+0.60\text{ m/s}$. $\omega=\sqrt{200/0.50}=20.0\text{ rad/s}$, $T=2\pi/20.0=0.3142\text{ s}$, $f=3.183\text{ Hz}$ $A=\sqrt{0.040^2+(0.60/20.0)^2}=\boxed{0.0500\text{ m}}$, $\phi=\operatorname{atan2}(-0.030,0.040)=-0.6435\text{ rad}$ $v_{\max}=20.0(0.0500)=1.000\text{ m/s}$, $a_{\max}=20.0^2(0.0500)=20.0\text{ m/s}^2$, $E=\frac{1}{2}(200)(0.0500)^2=\boxed{0.250\text{ J}}$

**2. Vertical series springs (English).** $k_1=12.0\text{ lb}_f/\text{in}$, $k_2=24.0\text{ lb}_f/\text{in}$, $m=16.0\text{ lb}_m$, $A=1.50\text{ in}$. $k_{\text{eq}}=(12.0)(24.0)/(12.0+24.0)=8.00\text{ lb}_f/\text{in}=96.0\text{ lb}f/\text{ft}$ $\delta{\text{st}}=16.0/8.00=2.00\text{ in}=0.1667\text{ ft}$ $\omega=\sqrt{(96.0)(32.174)/16.0}=13.894\text{ rad/s}$, $f=\boxed{2.211\text{ Hz}}$, $T=\boxed{0.4522\text{ s}}$ $v_{\max}=13.894(1.50/12)=\boxed{1.737\text{ ft/s}}$

**3. Physical pendulum.** Rod $m=3.0\text{ kg}$, $L=1.20\text{ m}$, $d=0.40\text{ m}$, $g=9.81\text{ m/s}^2$. $I=\frac{1}{12}(3.0)(1.20)^2+(3.0)(0.40)^2=0.840\text{ kg}\cdot\text{m}^2$ $L_{\text{eq}}=0.840/[(3.0)(0.40)]=0.700\text{ m}$ $T=2\pi\sqrt{0.700/9.81}=\boxed{1.678\text{ s}}$, $d_{\min}=1.20/\sqrt{12}=\boxed{0.3464\text{ m}}$

**4. Damped oscillator.** $m=2.00\text{ kg}$, $k=800\text{ N/m}$, $b=4.00\text{ N}\cdot\text{s/m}$. $\omega_0=\sqrt{800/2.00}=20.00\text{ rad/s}$, $\gamma=4.00/4.00=1.000\text{ s}^{-1}$ $\omega'=\sqrt{20.00^2-1.000^2}=\boxed{19.975\text{ rad/s}}$, $Q=\omega_0 m/b=\boxed{10.00}$ $t_{10\%}=\ln(10)/1.000=\boxed{2.303\text{ s}}$ ($7.32\text{ cycles}$)

**5. Traveling wave.** $\mu=0.00800\text{ kg/m}$, $y=0.0150\cos(12.0x-480t)\text{ m}$. $\lambda=2\pi/12.0=0.5236\text{ m}$, $f=76.39\text{ Hz}$, $v=480/12.0=\boxed{40.00\text{ m/s}}$ ($+x$) $T=(0.00800)(40.00)^2=\boxed{12.80\text{ N}}$, $v_{y,\max}=480(0.0150)=\boxed{7.20\text{ m/s}}$ $P_{\text{avg}}=\frac{1}{2}(0.00800)(480)^2(0.0150)^2(40.00)=\boxed{8.294\text{ W}}$

**6. Fixed-string standing wave.** $L=0.800\text{ m}$, $\mu=4.50\times10^{-3}\text{ kg/m}$, $T=360\text{ N}$, $n=3$, $2A=8.0\text{ mm}$. $v=\sqrt{360/(4.50\times10^{-3})}=282.8\text{ m/s}$, $f_1=282.84/1.600=176.8\text{ Hz}$ $f_3=3(176.78)=\boxed{530.3\text{ Hz}}$, $\Delta x_{\text{node}}=L/3=\boxed{0.2667\text{ m}}$, $A=\boxed{4.0\text{ mm}}$

**7. Sound speed.** Dry air $25.0^\circ\text{C}$ ($77.0^\circ\text{F}$), $k=1.40$; steel $E=207\text{ GPa}$, $\rho=7850\text{ kg/m}^3$. $v_{\text{SI}}=\sqrt{1.40(287)(298.15)}=\boxed{346.1\text{ m/s}}$; $v_{\text{eng}}=\sqrt{1.40(32.174)(53.342)(536.67)}=\boxed{1135.6\text{ ft/s}}$ $v_{\text{steel}}=\sqrt{207\times10^9/7850}=\boxed{5135\text{ m/s}}$

**8. Intensity and dB.** $P=143\text{ W}$, $r_1=12.4\text{ m}$, $r_2=24.8\text{ m}$, $\beta_3=85.0\text{ dB}$. $I_1=143/[4\pi(12.4)^2]=0.07401\text{ W/m}^2$, $\beta_1=\boxed{108.7\text{ dB}}$ $I_2=I_1/4=0.01850\text{ W/m}^2$, $\beta_2=108.69-6.02=\boxed{102.7\text{ dB}}$ $I_3=10^{-12}\times10^{8.5}=3.1623\times10^{-4}\text{ W/m}^2$, $r_3=\sqrt{143/(4\pi I_3)}=\boxed{189.7\text{ m}}$

**9. Pipes and beats.** $L_1=0.850\text{ m}$, $L_2=0.860\text{ m}$, $v=340\text{ m/s}$. Open: $f_1=\boxed{200.0\text{ Hz}}$, $f_2=\boxed{400.0\text{ Hz}}$. Stopped: $f_1=\boxed{100.0\text{ Hz}}$, $f_3=\boxed{300.0\text{ Hz}}$. $f_{\text{beat}}=|200.0-340/(2\times0.860)|=\boxed{2.33\text{ Hz}}$

**10. Doppler and Mach.** $v=343\text{ m/s}$, $f=600\text{ Hz}$, $v_s=30.0\text{ m/s}$, $v_o=15.0\text{ m/s}$, $M=1.60$. Approach: $f'=600(343+15.0)/(343-30.0)=\boxed{686.3\text{ Hz}}$. Recede: $f'=600(343-15.0)/(343+30.0)=\boxed{527.6\text{ Hz}}$. $v_{\text{jet}}=1.60(343)=\boxed{548.8\text{ m/s}}$, $\theta=\arcsin(1/1.60)=\boxed{38.68^\circ}$

## 4. Traps

- **Missing $g_c$:** Multiply by $g_c=32.174$ inside the radical whenever mass is in $\text{lb}_m$, $\mu$ in $\text{lb}_m/\text{ft}$, or $R$ in $\text{ft}\cdot\text{lb}_f/(\text{lb}_m\cdot^\circ\text{R})$.
- **Spring $k$ in $\text{lb}_f/\text{in}$:** Multiply by $12$ to get $\text{lb}_f/\text{ft}$ before combining with $g_c$.
- **Relative temperature in $\sqrt{kRT}$:** Always use $\text{K}$ or $^\circ\text{R}$, never $^\circ\text{C}$ or $^\circ\text{F}$.
- **Wave speed vs. particle speed:** $v=\omega/k$ moves the crest; $v_{y,\max}=\omega A$ moves the particle.
- **Wave sign:** $(kx-\omega t)$ travels in $+x$; $(kx+\omega t)$ travels in $-x$.
- **Node spacing:** Adjacent nodes are $\lambda/2$ apart; node to nearest antinode is $\lambda/4$.
- **Standing-wave distractor:** Identical counter-propagating waves create alternating nodes and antinodes, never "always destructive" interference.
- **Stopped pipe overtones:** Odd harmonics only; first overtone is $3f_1$, not $2f_1$.
- **Closed pipe end:** Displacement node ($s=0$) and pressure antinode (peak $|\Delta p|$).
- **Adding dB directly:** Add intensities, not decibels. Two $80\text{ dB}$ sources give $83.0\text{ dB}$.
- **Doppler signs:** Approach raises $f'$ ($+$ numerator, $-$ denominator); recession lowers $f'$.
- **Boundary crossing:** $v$ and $\lambda$ change together; frequency $f$ stays constant.
- **Standard air speed:** $15^\circ\text{C}$ dry air is $340.3\text{ m/s}$; older board keys sometimes use $336\text{ m/s}$.[^1]
- **$c$ in $E=mc^2$:** Speed of light ($2.998\times10^8\text{ m/s}$), never sound.

[^1]: Older Philippine ME board reviewers occasionally quote $336\text{ m/s}$ ($\approx 1100\text{ ft/s}$). Use $v=331.3+0.606T_C\text{ m/s}$ whenever temperature is stated.
