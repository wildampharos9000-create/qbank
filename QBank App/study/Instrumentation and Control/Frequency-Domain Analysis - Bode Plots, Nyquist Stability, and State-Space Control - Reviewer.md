---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Control Engineering
topic: "Modeling, stability & PID controllers"
drill: ctrl-frequency-domain-analysis-bode
board-subject: PIPE
tags:
  - control-engineering
  - frequency-response
  - bode-plot
  - nyquist
  - state-space
  - reviewer
---

# Frequency-Domain Analysis - Bode Plots, Nyquist Stability, and State-Space Control - Reviewer

> [!abstract] What this lesson asks for
> - Identify System Type $N$, static error constants ($K_p, K_v, K_a$), and $G(s)$ from a Bode magnitude plot.
> - Compute closed-loop $M_r$, $\omega_r$, and $\omega_{BW}$, and bridge them to $\zeta, \omega_n, \%OS$, and $t_s$.
> - Apply Nyquist $Z=N+P$ to unstable plants, poles at $s=0$, and dead time $e^{-Ls}$ to find gain bounds and $L_{\max}$.
> - Design Bode phase-lead and phase-lag compensators for simultaneous $K_v$ and $PM$ targets.
> - Compute state-feedback gain $K$ (Ackermann), pre-gain $\bar{N}$, and observer gain $L$, and apply the Separation Principle and LQR margins.

Full treatment, derivations, and worked steps: [[Frequency-Domain Analysis - Bode Plots, Nyquist Stability, and State-Space Control]].

## 1. Terms

- **Bode system identification:** Extracting a minimum-phase $G(s)$ from swept-sine data using initial slope, breakpoints, slope changes, and quadratic bumps.
- **Resonant peak ($M_r$) and frequency ($\omega_r$):** Maximum closed-loop $|T(j\omega)|$ and its frequency; exists above $0\text{ dB}$ only for $\zeta<0.707$.
- **Closed-loop bandwidth ($\omega_{BW}$):** Frequency where $|T(j\omega)|$ drops $3.01\text{ dB}$ ($0.707$) below DC gain; larger $\omega_{BW}$ shortens $t_s$ but admits more sensor noise.
- **Sensitivity ($S$) and complementary sensitivity ($T$):** $S=1/(1+L)$ governs tracking error and load-disturbance rejection; $T=L/(1+L)$ governs tracking and sensor-noise transmission, bound by $S+T=1$.
- **Constant-$M$ circles and Nichols chart:** Contours of constant $|T(j\omega)|=M$ on the polar or gain-phase plane; the highest $M$-contour tangent to $L(j\omega)$ equals $M_r$.
- **Nyquist $D$-contour indentation:** Tiny CCW RHP semicircle around $s=0$ that maps each integrator into a clockwise $180^\circ$ arc at infinity.
- **Conditionally stable system:** A loop whose Nyquist plot crosses the negative real axis multiple times, remaining stable only inside $K_{\min}<K<K_{\max}$.
- **Non-minimum-phase RHP zero:** A zero $(1-s/z)$ ($z>0$) adding $+20\text{ dB/dec}$ magnitude like a LHP zero but $-90^\circ$ phase lag and inverse step response.
- **Phase-lead vs. phase-lag compensator:** Lead ($\omega_z<\omega_p$) adds phase near $\omega_{gc}$ and raises $\omega_{BW}$ (more noise); lag ($\omega_p<\omega_z$) attenuates high-frequency gain to lower $\omega_{gc}$ (slower, less noise).
- **Similarity transform ($\mathbf{x}=P\bar{\mathbf{x}}$):** Coordinate change leaving eigenvalues, $G(s)$, and controllability/observability ranks invariant.
- **Pre-gain ($\bar{N}$) vs. integral augmentation:** $\bar{N}$ removes nominal step offset without moving poles; adding $\dot{x}_I=r-C\mathbf{x}$ rejects parameter drift and constant disturbances.
- **Luenberger observer and Separation Principle:** Output-error model estimating unmeasured states; combined $2n$ eigenvalues equal $\text{eig}(A-BK)\cup\text{eig}(A-LC)$, so $K$ and $L$ are designed independently.
- **LQR:** Optimal gain $K=R^{-1}B^TP$ minimizing $\int_0^\infty(\mathbf{x}^TQ\mathbf{x}+\mathbf{u}^TR\mathbf{u}),dt$, guaranteeing upward $GM=\infty$ (downward $GM=0.5$) and $PM\ge60^\circ$.

## 2. Formulas

### Bode identification and closed-loop response

- Low-frequency asymptote ($\omega\ll$ lowest corner): $|G(j\omega)|_{\text{dB}}\approx20\log_{10}K_{\text{Bode}}-20N\log_{10}\omega$. Initial slope $-20N\text{ dB/dec}$ gives Type $N$; height at $\omega=1\text{ rad/s}$ gives $K_p$ ($N=0$), $K_v$ ($N=1$), or $K_a$ ($N=2$); $0\text{ dB}$ intercept is $K_v$ (Type 1) or $\sqrt{K_a}$ (Type 2).
- Real pole $(1+j\omega/\omega_c)^{-1}$ exact error: $-1.0\text{ dB}$ ($-26.6^\circ$) at $0.5\omega_c$, $-3.0\text{ dB}$ ($-45^\circ$) at $\omega_c$, $-1.0\text{ dB}$ ($-63.4^\circ$) at $2\omega_c$ (zeros flip signs).
- Quadratic pole bump at $\omega=\omega_n$ (phase $-90^\circ$): $\Delta M_{\text{dB}}=-20\log_{10}(2\zeta)\iff\zeta=\frac{1}{2}\cdot10^{-\Delta M_{\text{dB}}/20}$.

![[ce-fd-01-bode-identification-and-resonance.webp|420]]
*Bode magnitude and phase curves showing $K_v$ intercept, $-3.0\text{ dB}$ corner error, and $+6.0\text{ dB}$ quadratic bump.*

For canonical second-order $T(s)=\omega_n^2/(s^2+2\zeta\omega_n s+\omega_n^2)$:

$$M_r=\frac{1}{2\zeta\sqrt{1-\zeta^2}},\qquad\omega_r=\omega_n\sqrt{1-2\zeta^2}\quad(\zeta<0.707)$$

$$\omega_{BW}=\omega_n\sqrt{(1-2\zeta^2)+\sqrt{4\zeta^4-4\zeta^2+2}},\qquad S(j\omega)+T(j\omega)=1$$

For $\zeta\ge0.707$, $M_r=1$ ($0\text{ dB}$) at $\omega_r=0$. Reverse $M_r$: solve $u^2-u+1/(4M_r^2)=0$ for $u=\zeta^2<0.5$.

![[ce-fd-02-closed-loop-bandwidth-and-sensitivity.webp|420]]
*Closed-loop $|T(j\omega)|_{\text{dB}}$ across five damping ratios and $|S|$ vs. $|T|$ loop-shaping trade-off.*

### Nyquist stability, dead time, and compensators

$$Z=N+P\quad(\text{stable}\iff Z=0\iff N=-P),\qquad L_{\max}=\frac{PM_0\text{ (rad)}}{\omega_{gc}}$$

where $P$ = open-loop RHP poles (excluding $j\omega$-axis), $N>0$ = CW encirclements of $-1+j0$, $|e^{-j\omega L}|=1$, and $\angle e^{-j\omega L}=-\omega L\text{ rad}$.

![[ce-fd-03-nyquist-unstable-and-delay.webp|420]]
*Nyquist plot for open-loop unstable plant ($P=1$) and delay spirals shrinking $PM$ to zero at $L_{\max}$.*

- Phase-lead ($\alpha=\omega_p/\omega_z>1$): $$G_c(s)=\frac{1+\alpha Ts}{1+Ts},\qquad\sin\phi_m=\frac{\alpha-1}{\alpha+1},\qquad\omega_m=\frac{1}{T\sqrt{\alpha}}=\sqrt{\omega_z\omega_p}$$ Boost at $\omega_m$ is $+10\log_{10}\alpha\text{ dB}$; place $\omega_m$ where $|G(j\omega_m)|_{\text{dB}}=-10\log_{10}\alpha\text{ dB}$ ($\phi_m\le60^\circ$ per stage).
- Phase-lag ($\beta=\omega_z/\omega_p>1$): $G_c(s)=\frac{1+Ts}{1+\beta Ts}$, $\beta=10^{|G(j\omega_{gc,\text{new}})|_{\text{dB}}/20}$, $\omega_z=0.1,\omega_{gc,\text{new}}$, $\omega_p=\omega_z/\beta$.

![[ce-fd-04-lead-lag-bode-design.webp|420]]
*Uncompensated vs. phase-lead compensated Bode plot raising $PM$ from $18.0^\circ$ to $50.6^\circ$.*

### State-space pole placement, tracking, and observers

- Similarity transform: $\bar{A}=P^{-1}AP$, $\bar{B}=P^{-1}B$, $\bar{C}=CP$.
- Ackermann feedback ($u=-K\mathbf{x}$, $\text{rank},\mathcal{C}=n$) and pre-gain ($u=-K\mathbf{x}+\bar{N}r$): $$K=[0;\dots;0;1],\mathcal{C}^{-1}\alpha_c(A),\qquad\bar{N}=-\frac{1}{C(A-BK)^{-1}B}$$

![[ce-fd-05-state-feedback-tracking.webp|420]]
*State-feedback tracking diagram and unit-step response with $\bar{N}=5.00$ vs. unscaled $\bar{N}=1$.*

- Luenberger observer ($\text{rank},\mathcal{O}=n$, $\dot{\mathbf{e}}=(A-LC)\mathbf{e}$, poles $2\times$ to $5\times$ faster than $A-BK$): $$\dot{\hat{\mathbf{x}}}=(A-LC)\hat{\mathbf{x}}+Bu+Ly,\qquad L=\alpha_e(A),\mathcal{O}^{-1}[0;\dots;0;1]^T$$
- Separation Principle: $\det(sI-A_{\text{comb}})=\det(sI-(A-BK))\det(sI-(A-LC))$.

![[ce-fd-06-luenberger-observer-separation.webp|420]]
*Combined observer-controller architecture and estimation error $e_2(t)$ decaying to zero.*

## 3. Worked answers

### 1. Bode identification and resonance

Given: Minimum-phase Bode plot; initial slope $-20\text{ dB/dec}$, $+20.0\text{ dB}$ at $\omega=1\text{ rad/s}$; corners at $\omega_1=2\text{ rad/s}$ ($\Delta m=-20\text{ dB/dec}$) and $\omega_2=20\text{ rad/s}$ ($\Delta m=-40\text{ dB/dec}$, $+6.02\text{ dB}$ bump).

- Initial slope $-20\text{ dB/dec}\implies N=1$; $K_v=10^{20.0/20}=\boxed{10\text{ s}^{-1}}$.
- Quadratic bump: $\zeta=\frac{1}{2}\cdot10^{-6.02/20}=0.25\implies\boxed{G(s)=\dfrac{10}{s(1+0.5s)(1+0.025s+0.0025s^2)}}$.
- At $\omega=2\text{ rad/s}$: $|G(j2)|=3.567\implies\boxed{+11.05\text{ dB}}$; $\angle G(j2)=-90^\circ-45^\circ-2.89^\circ=\boxed{-137.9^\circ}$.
- At $\omega=20\text{ rad/s}$: $|G(j20)|=0.09950\implies\boxed{-20.04\text{ dB}}$; $\angle G(j20)=-90^\circ-84.29^\circ-90^\circ=\boxed{-264.3^\circ}$.
- Quadratic factor: $M_r=\dfrac{1}{2(0.25)\sqrt{0.9375}}=\boxed{2.066\ (+6.30\text{ dB})}$; $\omega_r=20\sqrt{0.875}=\boxed{18.71\text{ rad/s}}$.

### 2. Closed-loop $M_r$, $\omega_{BW}$, and reverse design

Given: (a) $\omega_n=10\text{ rad/s}$, $\zeta=0.35$. (b) Redesign for $M_r\le1.25$, $\omega_{BW}\ge12\text{ rad/s}$.

- (a) $M_r=\dfrac{1}{0.70\sqrt{0.8775}}=\boxed{1.525\ (+3.67\text{ dB})}$; $\omega_r=10\sqrt{0.755}=\boxed{8.69\text{ rad/s}}$.
- (a) $\omega_{BW}=10\sqrt{0.755+\sqrt{1.570}}=\boxed{14.17\text{ rad/s}}$; $\%OS=\boxed{30.9\%}$; $t_s(2\%)=\dfrac{4}{3.5}=\boxed{1.14\text{ s}}$.
- (b) $u^2-u+0.16=0\implies u=\zeta^2=0.20\implies\zeta=\boxed{0.447}$.
- (b) $\omega_{BW}/\omega_n=\sqrt{0.60+\sqrt{1.36}}=1.329\implies\omega_n=\dfrac{12}{1.329}=\boxed{9.03\text{ rad/s}}$ ($\%OS=\boxed{20.8\%}$, $t_s=\boxed{0.99\text{ s}}$).

### 3. Unstable Nyquist stability and dead time

Given: (a) $L(s)=K(s+2)/(s-1)$, $K>0$. (b) $L(s)=2e^{-Ls}/(s+1)$.

- (a) $P=1$ ($s=+1$); $L(j\omega)=K\frac{(-2+\omega^2)-j3\omega}{1+\omega^2}$ traces a CCW circle crossing $-2K$ and $+K$.
- (a) $Z=N+P=0\implies N=-1$ requires $-2K<-1\implies\boxed{K>0.5}$.
- (b) $|L(j\omega_{gc})|=\dfrac{2}{\sqrt{1+\omega_{gc}^2}}=1\implies\omega_{gc}=\sqrt{3}=\boxed{1.732\text{ rad/s}}$.
- (b) $PM_0=180^\circ-60^\circ=120^\circ=\dfrac{2\pi}{3}\text{ rad}\implies L_{\max}=\dfrac{2\pi/3\text{ rad}}{\sqrt{3}\text{ rad/s}}=\boxed{1.21\text{ s}}$.

### 4. Bode phase-lead compensator design

Given: $G(s)=K/[s(s+2)]$; target $K_v=20\text{ s}^{-1}$, $PM\ge50^\circ$.

- $K_v=K/2=20\text{ s}^{-1}\implies\boxed{K=40}$; $\omega_{gc,\text{un}}=6.168\text{ rad/s}$, $PM_{\text{un}}=17.96^\circ$.
- Set $\phi_m=50^\circ-17.96^\circ+6^\circ=38.0^\circ\implies\alpha=\dfrac{1+\sin38^\circ}{1-\sin38^\circ}=4.204$ ($+6.24\text{ dB}$).
- $|G(j\omega_m)|=1/\sqrt{4.204}\implies\omega_m^4+4\omega_m^2-6726.4=0\implies\omega_m=8.946\text{ rad/s}$.
- $T=\dfrac{1}{8.946\sqrt{4.204}}=0.05452\text{ s}$, $\alpha T=0.2292\text{ s}\implies\boxed{G_c(s)=\dfrac{1+0.229s}{1+0.0545s}}$ ($\omega_z=4.36$, $\omega_p=18.34\text{ rad/s}$).
- Check: $PM_{\text{comp}}=180^\circ-90^\circ-77.40^\circ+64.00^\circ-26.00^\circ=\boxed{50.6^\circ\ge50^\circ}$.

### 5. Ackermann pole placement and pre-gain

Given: $A=\begin{bmatrix}-1&2\0&-3\end{bmatrix}$, $B=\begin{bmatrix}1\1\end{bmatrix}$, $C=\begin{bmatrix}1&0\end{bmatrix}$; poles at $-3\pm j4$.

- $\mathcal{C}=\begin{bmatrix}1&1\1&-3\end{bmatrix}$ ($\det=-4\ne0$); bottom row of $\mathcal{C}^{-1}=[1/4,,-1/4]$.
- $\alpha_c(A)=A^2+6A+25I=\begin{bmatrix}20&4\0&16\end{bmatrix}\implies K=[1/4,,-1/4]\alpha_c(A)=\boxed{[5,,-3]}$.
- $A_{\text{cl}}=A-BK=\begin{bmatrix}-6&5\-5&0\end{bmatrix}\implies y_{\text{ss}}|_{\bar{N}=1}=-CA_{\text{cl}}^{-1}B=0.200\implies\bar{N}=\boxed{5.00}$.

### 6. Luenberger observer and Separation Principle

Given: Same $(A,B,C)$ and $K=[5,-3]$; observer poles at $s=-9,-9$.

- $\mathcal{O}=\begin{bmatrix}1&0\-1&2\end{bmatrix}$ ($\det=2\ne0$); last column of $\mathcal{O}^{-1}=[0,,0.5]^T$.
- $\alpha_e(A)=A^2+18A+81I=\begin{bmatrix}64&28\0&36\end{bmatrix}\implies L=\alpha_e(A)[0,,0.5]^T=\boxed{[14,,18]^T}$.
- Combined closed-loop eigenvalues: $\boxed{s=-3\pm j4,,-9,,-9}$.

## 4. Traps

- **Type 2 intercept:** The $-40\text{ dB/dec}$ line crosses $0\text{ dB}$ at $\omega=\sqrt{K_a}$, while its height at $\omega=1\text{ rad/s}$ equals $20\log_{10}K_a$.
- **Resonant peak cutoff:** No peak above $0\text{ dB}$ exists when $\zeta\ge0.707$ ($M_r=1$ at $\omega_r=0$).
- **Decibels in $M_r$:** Convert $M_{r,\text{dB}}$ to linear ratio $10^{\text{dB}/20}$ before solving $1/(2\zeta\sqrt{1-\zeta^2})$.
- **Bode margins when $P>0$:** Positive Bode $GM$ and $PM$ guarantee stability only for open-loop stable ($P=0$), minimum-phase plants; otherwise use $Z=N+P=0$.
- **Origin Nyquist arcs:** Each integrator at $s=0$ adds a $180^\circ$ CW arc at infinity; omitting it corrupts $N$.
- **Degrees vs. radians in $L_{\max}$:** Convert $PM_0$ to radians ($\times\pi/180$) before dividing by $\omega_{gc}$ in rad/s.
- **RHP zero phase:** $(1-s/z)$ adds $+20\text{ dB/dec}$ magnitude like a LHP zero, but subtracts $90^\circ$ of phase lag.
- **Lead $\alpha$ conventions:** Ogata uses $0<\alpha<1$ and Nise uses $\alpha>1$; check corner order ($\omega_z<\omega_p$ is lead; $\omega_p<\omega_z$ is lag).
- **Lead $\omega_m$ placement:** Place $\omega_m$ where uncompensated $|G(j\omega_m)|_{\text{dB}}=-10\log_{10}\alpha\text{ dB}$, not at the old $\omega_{gc}$.
- **Ackermann constant term:** Multiply $\alpha_0$ by $I$ (diagonal entries only), never add $\alpha_0$ to off-diagonal entries of $A$.
- **Unscaled reference:** $u=-K\mathbf{x}+r$ leaves steady-state step offset; include $\bar{N}$ or integral action.
- **Over-fast observer poles:** Placing observer poles $50\times$ faster than controller poles amplifies sensor noise; keep them $2\times$ to $5\times$ faster.
