---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Control Engineering
topic: "Modeling, stability & PID controllers"
drill: ctrl-modeling-stability-and-pid
board-subject: PIPE
tags:
  - control-engineering
  - reviewer
---

# Modeling, stability & PID controllers - Reviewer

> [!abstract] What this lesson asks for
> - Write canonical state-space matrices $(A, B, C, D)$, recover $G(s)$, test controllability/observability, and solve pole-placement gains $K$.
> - Build a Routh array (including Special Cases 1 and 2) to find $K_{\max}$ and boundary oscillation frequency $\omega_{\text{osc}}$.
> - Sketch a Root Locus (real-axis segments, asymptotes, breakaway, $j\omega$-crossings) and find $K$ for a target damping ratio $\zeta$.
> - Read Bode slopes and corners, compute Gain Margin ($GM$) and Phase Margin ($PM$), and apply Nyquist ($Z = N + P$).
> - Convert ISA and parallel PID forms, compute Ziegler-Nichols tuning (Methods 1 and 2), and name industrial PID safeguards.
> - Size liquid control valves ($C_v$, $K_v$, equal-percentage lift $x$), choose fail-safe action (FO/FC/FL), and identify self-acting loop parts.

Full treatment, derivations, and every worked step: [[Modeling, stability & PID controllers]].

## 1. Terms

- **State variables ($\mathbf{x}$):** Smallest set of internal variables whose initial values and future inputs determine all future behavior; $n$ equals the count of independent energy-storage elements.
- **State transition matrix ($\Phi(t) = e^{At}$):** Matrix operator propagating the free state from $\mathbf{x}(0)$ with zero input.
- **Internal vs. BIBO stability:** Internal stability requires $\text{Re}(\lambda_i) < 0$ for all eigenvalues of $A$ and implies BIBO stability; BIBO stability can miss an unstable RHP mode hidden by pole-zero cancellation in $G(s)$.
- **Controllability and observability:** Completely controllable iff $\text{rank}(\mathcal{C}) = n$ (input can steer every state); completely observable iff $\text{rank}(\mathcal{O}) = n$ (output reveals every initial state).
- **Routh-Hurwitz criterion:** First-column sign changes in the Routh array equal the number of open RHP roots.
- **Root Locus:** Paths of all closed-loop poles in the $s$-plane as loop gain $K$ runs from $0$ to $+\infty$.
- **Gain Margin ($GM$) and Phase Margin ($PM$):** $GM$ is the gain multiplier tolerated at $\omega_{pc}$ ($\angle L = -180^\circ$); $PM$ is the phase lag tolerated at $\omega_{gc}$ ($|L| = 1$).
- **Closed-loop bandwidth ($\omega_{BW}$):** Frequency where $|T(j\omega)|$ drops $3\text{ dB}$ ($0.707$) below DC; wider bandwidth speeds rise time but admits more noise.
- **PID safeguards:** **Anti-windup** halts integration during actuator saturation; **derivative-on-measurement** ($-K_p T_d \dot{c}$) stops setpoint derivative kick; **derivative filtering** $G_D(s) = K_p T_d s/[1+(T_d/N)s]$ ($N = 8$ to $20$) limits noise gain.
- **Fail-safe valve action:** **Fail-Closed (FC / Air-to-Open)** shuts fuel, steam, or chemical lines on utility loss; **Fail-Open (FO / Air-to-Close)** opens cooling or emergency vent lines; **Fail-Last (FL)** holds position on motor valves.
- **Inherent valve characteristics (constant $\Delta P$):** **Quick-opening** ($f(x) \approx \sqrt{x}$, on-off); **Linear** ($f(x) = x$, constant-$\Delta P$ level loops); **Equal-percentage** ($f(x) = R^{x-1}$, $R = 30$ to $50$, long piping where falling $\Delta P$ yields linear installed flow).
- **Self-acting temperature loop:** Closed liquid-filled loop with four parts: **sensor bulb**, **capillary tube**, **bellows actuator**, and **control valve**. **Over-temperature protection** absorbs excess liquid expansion to protect the bellows and actuator from mechanical damage.

## 2. Formulas

### State-space and pole placement

$$\dot{\mathbf{x}}=A\mathbf{x}+B\mathbf{u},\quad \mathbf{y}=C\mathbf{x}+D\mathbf{u},\quad G(s)=C(sI-A)^{-1}B+D$$ $$\Phi(t)=e^{At}=\mathcal{L}^{-1}{(sI-A)^{-1}},\quad \mathbf{x}(t)=e^{At}\mathbf{x}(0)+\int_0^t e^{A(t-\tau)}B\mathbf{u}(\tau),d\tau$$

- **Controllable canonical form** (monic $s^n+a_{n-1}s^{n-1}+\dots+a_0$, numerator $b_{n-1}s^{n-1}+\dots+b_0$, $D=0$): superdiagonal ones in $A$, bottom row $[-a_0,\dots,-a_{n-1}]$, $B=[0,\dots,1]^T$, $C=[b_0,\dots,b_{n-1}]$. Observable dual: $A_{\text{obs}}=A_{\text{ctrl}}^T$, $B_{\text{obs}}=C_{\text{ctrl}}^T$, $C_{\text{obs}}=B_{\text{ctrl}}^T$.
- **Kalman matrices & pole placement:** $\mathcal{C}=[B;AB;\dots;A^{n-1}B]$, $\mathcal{O}=[C^T;(CA)^T;\dots;(CA^{n-1})^T]^T$; full rank ($\det\ne 0$ for SISO) allows placing eigenvalues of $A_{\text{cl}}=A-BK$ via $\det(sI-(A-BK))=0$.

![[ce-pid-01-state-space-architecture.webp|420]]
*Vector state-space block diagram and controllable canonical integrator chain. Section 1.1.*

### Routh-Hurwitz and Root Locus

- **Cubic shortcut** ($a_3s^3+a_2s^2+a_1s+a_0=0$): stable iff all $a_i>0$ and $a_2a_1>a_3a_0$; boundary $\omega_{\text{osc}}=\sqrt{a_1/a_3}=\sqrt{a_0/a_2}$.
- **Special Case 1** (single Col-1 zero): substitute $\varepsilon\to 0^+$. **Special Case 2** (all-zero row): form $A(s)$ from row above, replace zero row with $dA/ds$, solve $A(s)=0$.

![[ce-pid-03-routh-stability-boundary.webp|420]]
*Closed-loop step responses and rightmost pole crossing zero at $K_{\text{crit}} = 48$. Section 3.2.*

$$\angle G(s)H(s)=\pm 180^\circ(2k+1),\quad K=\frac{1}{|G(s)H(s)|},\quad \frac{dK}{ds}=0;\text{for};K(s)=-\frac{1}{G(s)H(s)}$$ $$\sigma_a=\frac{\sum p_j-\sum z_i}{n-m},\quad \theta_a=\frac{(2k+1)180^\circ}{n-m}\quad (k=0,\dots,n-m-1)$$

- Real-axis segments sit left of an **odd** count of real open-loop poles plus zeros ($n$ poles, $m$ finite zeros).

![[ce-pid-04-root-locus-and-design.webp|420]]
*Root Locus of $K/[s(s+2)(s+4)]$ showing asymptotes, breakaway, $j\omega$-crossing, and $\zeta = 0.5$ point. Section 4.2.*

### Frequency response: Bode and Nyquist

$$GM_{\text{dB}}=-20\log_{10}|L(j\omega_{pc})|,\quad PM=180^\circ+\angle L(j\omega_{gc}),\quad Z=N+P$$

- **Bode form:** normalize factors to $(1+j\omega/\omega_c)$. First-order pole adds $-20\text{ dB/dec}$ above $\omega_c$ ($-3.01\text{ dB}$ exact at $\omega_c$) and $-90^\circ$; delay $e^{-j\omega L}$ adds $0\text{ dB}$ and $-\omega L\text{ rad}$ ($-57.3,\omega L\text{ deg}$).
- **Resonant peak** ($\zeta<0.707$): $M_r=\frac{1}{2\zeta\sqrt{1-\zeta^2}}$ at $\omega_r=\omega_n\sqrt{1-2\zeta^2}$.
- **Stability:** minimum-phase requires $GM_{\text{dB}}>0$ and $PM>0^\circ$ ($\omega_{gc}<\omega_{pc}$); rule $PM\approx 100\zeta\text{ deg}$ ($\zeta\le 0.7$). Nyquist requires $Z=0\iff N=-P$ ($N$ CW encirclements of $-1+j0$, $P$ open-loop RHP poles).

![[ce-pid-05-bode-and-margins.webp|420]]
*Bode plots annotating $\omega_{gc}$, $\omega_{pc}$, $GM = +6.02\text{ dB}$, and $PM = +20.0^\circ$. Section 5.2.*

### PID tuning and control valves

$$G_c(s)=K_p!\left(1+\frac{1}{T_i s}+T_d s\right)=K_p+\frac{K_i}{s}+K_d s,\quad K_i=\frac{K_p}{T_i},\quad K_d=K_p T_d,\quad PB=\frac{100\%}{K_p}$$

| Mode | Z-N Method 1 (FOPDT $K,L,T$) | Z-N Method 2 ($K_u,P_u=2\pi/\omega_u$) |
| :---- | :---- | :---- |
| **P** | $K_p=T/(KL)$ | $K_p=0.5,K_u$ |
| **PI** | $K_p=0.9,T/(KL),;T_i=3.33,L$ | $K_p=0.45,K_u,;T_i=P_u/1.2$ |
| **PID** | $K_p=1.2,T/(KL),;T_i=2L,;T_d=0.5L$ | $K_p=0.6,K_u,;T_i=0.5,P_u,;T_d=0.125,P_u$ |

![[ce-pid-07-ziegler-nichols-and-pid-tuning.webp|420]]
*Open-loop FOPDT reaction curve and closed-loop Z-N PID step responses. Section 6.3.*

$$C_v=Q\sqrt{\frac{SG}{\Delta P}},\quad K_v=0.865,C_v,\quad \frac{C_v(x)}{C_{v,\max}}=R^{x-1}$$

- Units: $Q$ (gpm), $\Delta P$ (psi) for $C_v$; $Q$ ($\text{m}^3/\text{h}$), $\Delta P$ (bar) for $K_v$; $SG$ dimensionless; lift $x\in[0,1]$; valve authority $N=\Delta P_{\text{valve}}/\Delta P_{\text{total}}\ge 0.25$ to $0.50$.

![[ce-pid-08-control-valve-and-self-acting-loop.webp|420]]
*Inherent valve characteristics ($R = 50$) and four-component self-acting temperature loop. Section 7.4.*

## 3. Worked answers

**1. State-space controllability and pole placement**

- **Given:** $A=\begin{bmatrix}0&1\-2&-3\end{bmatrix}$, $B=\begin{bmatrix}0\1\end{bmatrix}$, $C=\begin{bmatrix}1&0\end{bmatrix}$, $D=0$; desired poles $s=-4\pm j4$.
- $\mathcal{C}=\begin{bmatrix}0&1\1&-3\end{bmatrix}$ ($\det=-1\ne 0$, controllable); $\mathcal{O}=\begin{bmatrix}1&0\0&1\end{bmatrix}$ ($\det=1\ne 0$, observable).
- Desired polynomial: $(s+4)^2+16=s^2+8s+32$.
- $\det(sI-(A-BK))=s^2+(3+k_2)s+(2+k_1)$.
- $3+k_2=8\implies k_2=5$; $2+k_1=32\implies k_1=30\implies \boxed{K=\begin{bmatrix}30&5\end{bmatrix}}$.

**2. Routh-Hurwitz stability range and oscillation frequency**

- **Given:** Unity-feedback $G(s)=K/[s(s+2)(s+4)]$, $K>0$.
- Characteristic equation: $s^3+6s^2+8s+K=0$ ($a_3=1,a_2=6,a_1=8,a_0=K$).
- Cubic test: $(6)(8)>(1)(K)\implies \boxed{0<K<48}$.
- At $K=48$: $A(s)=6s^2+48=0\implies \boxed{\omega_{\text{osc}}=2.83\text{ rad/s}}$, $T_{\text{osc}}=2\pi/2.8284\text{ rad/s}=\boxed{2.22\text{ s}}$.

**3. Root Locus asymptotes, breakaway, and $\zeta=0.5$ gain**

- **Given:** $G(s)H(s)=K/[s(s+2)(s+4)]$ ($n=3,m=0$; poles $0,-2,-4$).
- Real-axis segments: $(-2,0)$ and $(-\infty,-4)$.
- Asymptotes: $\sigma_a=(0-2-4)/3=\boxed{-2.00}$; $\theta_a=(2k+1)180^\circ/3=\boxed{60^\circ,180^\circ,300^\circ}$.
- Breakaway: $dK/ds=-(3s^2+12s+8)=0\implies s=-0.8453,-3.1547$; valid segment root $\boxed{s_{\text{ba}}=-0.845}$ ($K_{\text{ba}}=3.08$).
- On $\zeta=0.5$ ray ($s=-a+j\sqrt{3}a$): $\text{Im}[s^3+6s^2+8s]=\sqrt{3}a(-12a+8)=0\implies a=2/3$, $s_{\text{dom}}=-0.667\pm j1.155$.
- Gain: $K=|s_{\text{dom}}||s_{\text{dom}}+2||s_{\text{dom}}+4|=224/27=\boxed{K=8.30}$ ($p_3=-4.67$, ratio $7.0>5$).

**4. Bode margins and $PM=45^\circ$ gain**

- **Given:** Unity-feedback $G(s)=K/[s(s+1)(0.5s+1)]$; (a) $GM,PM$ at $K=1.5$, (b) $K$ for $PM=45^\circ$.
- $\tan^{-1}(\omega_{pc})+\tan^{-1}(0.5\omega_{pc})=90^\circ\implies 0.5\omega_{pc}^2=1\implies \omega_{pc}=\sqrt{2}=1.414\text{ rad/s}$.
- $|G(j\sqrt{2})|=1.5/(\sqrt{2}\sqrt{3}\sqrt{1.5})=0.500\implies GM_{\text{dB}}=-20\log_{10}(0.500)=\boxed{+6.02\text{ dB}}$.
- At $|G(j\omega_{gc})|=1$: $\omega_{gc}=0.969\text{ rad/s}$, $\angle G=-159.96^\circ\implies \boxed{PM=+20.0^\circ}$.
- For $PM=45^\circ$: $1.5\omega_{gc}/(1-0.5\omega_{gc}^2)=1\implies \omega_{gc}^2+3\omega_{gc}-2=0\implies \omega_{gc}=0.5616\text{ rad/s}$.
- Gain: $K=0.5616\sqrt{1+0.5616^2}\sqrt{1+0.2808^2}=\boxed{K=0.669}$.

**5. Ziegler-Nichols PID tuning (Methods 1 and 2)**

- **Method 2 given:** Unity-feedback $G_p(s)=1/[s(s+1)(s+5)]$.
- $s^3+6s^2+5s+K_p=0\implies K_u=(6)(5)=30.0$; $\omega_u=\sqrt{5}=2.236\text{ rad/s}$; $P_u=2\pi/2.2361=2.810\text{ s}$.
- PID: $K_p=0.6(30.0)=\boxed{18.0}$, $T_i=0.5(2.810\text{ s})=\boxed{1.41\text{ s}}$, $T_d=0.125(2.810\text{ s})=\boxed{0.351\text{ s}}$ ($K_i=12.81\text{ s}^{-1}$, $K_d=6.32\text{ s}$).
- **Method 1 given:** $\Delta u=+10\%$, $\Delta y=20.0\ {}^\circ\text{C}$, $L=12\text{ s}$, $T=60\text{ s}$.
- $K=20.0\ {}^\circ\text{C}/10\%=2.0\ {}^\circ\text{C}/\%$.
- PID: $K_p=1.2(60\text{ s})/[(2.0\ {}^\circ\text{C}/\%)(12\text{ s})]=\boxed{3.00\ \%/{}^\circ\text{C}}$, $T_i=\boxed{24.0\text{ s}}$, $T_d=\boxed{6.0\text{ s}}$, $PB=100\%/3.00=\boxed{33.3\%}$.

**6. Control valve sizing, stem lift, and fail-safe action**

- **Given:** Server-room chilled water, $Q=120\text{ gpm}$, $SG=1.0$, $\Delta P=16\text{ psi}$; equal-percentage $C_{v,\max}=40.0$, $R=50$; $Q_{\min}=24\text{ gpm}$.
- $C_v=(120\text{ gpm})\sqrt{1.0/16\text{ psi}}=\boxed{30.0}$; $K_v=0.865(30.0)=\boxed{25.95\text{ m}^3/\text{h}\cdot\text{bar}^{-1/2}}$.
- Design lift: $x_{\text{design}}=1+\ln(30.0/40.0)/\ln 50=\boxed{92.7\%}$.
- Turndown lift: $C_{v,\min}=24\sqrt{1.0/16}=6.00\implies x_{\min}=1+\ln(6.00/40.0)/\ln 50=\boxed{51.5\%}$.
- Fail-safe: server-room cooling must continue on utility loss $\implies \boxed{\text{Fail-Open (FO / Air-to-Close)}}$.

## 4. Traps

1. **Declaring internal stability from cancelled $G(s)$:** Check all eigenvalues of $A$; an unstable RHP pole-zero cancellation hides a growing internal state.
2. **Non-monic denominator in canonical forms:** Divide by $a_n$ before writing $[-a_0,-a_1,\dots]$ into $A$.
3. **Confusing Routh Special Cases 1 and 2:** Single Col-1 zero uses $\varepsilon\to 0^+$; all-zero row uses $dA/ds$ from the row above.
4. **Negative row scaling in Routh:** Only positive row multipliers preserve the first-column sign count.
5. **Keeping invalid breakaway roots:** Discard $dK/ds=0$ roots outside valid real-axis Root Locus segments.
6. **Skipping Bode normalization:** Factoring $(s+p)=p(1+s/p)$ updates DC gain; omitting it shifts magnitude and ruins $GM$ and $\omega_{gc}$.
7. **Wrong $GM_{\text{dB}}$ sign:** $|L(j\omega_{pc})|=0.5$ ($-6\text{ dB}$) gives $GM=+6\text{ dB}$ (stable), not $-6\text{ dB}$.
8. **Using $PM\approx 100\zeta$ above $\zeta=0.7$:** The linear rule fails for heavily damped loops.
9. **Using $\omega_u$ instead of $P_u$ in Z-N Method 2:** $T_i=0.5P_u$ and $T_d=0.125P_u$ require period $P_u=2\pi/\omega_u$ (s), never rad/s.
10. **Confusing $T_i$ with $K_i$:** Larger $T_i$ weakens integral action ($K_i=K_p/T_i$).
11. **Inverting $SG$ in valve sizing:** $C_v=Q\sqrt{SG/\Delta P}$; denser liquids need a larger $C_v$ for the same $\Delta P$.
12. **Misstating over-temperature protection purpose:** In self-acting loops, it protects the actuator and bellows from expansion damage, not the process fluid.
