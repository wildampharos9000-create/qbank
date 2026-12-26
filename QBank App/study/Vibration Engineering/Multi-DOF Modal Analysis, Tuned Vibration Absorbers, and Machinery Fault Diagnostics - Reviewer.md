---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Vibration Engineering
topic: "SDOF, MDOF, continuous & diagnostics"
drill: vib-multi-dof-modal-analysis-tuned
board-subject: MD
tags:
  - vibration-engineering
  - reviewer
---
# Multi-DOF Modal Analysis, Tuned Vibration Absorbers, and Machinery Fault Diagnostics - Reviewer

> [!abstract] What this lesson asks for
> - Form $[M]$ and $[K]$ for 2-DOF translational, bounce-pitch, or torsional systems; solve for natural frequencies, mode shapes, and nodal points.
> - Mass-normalize mode shapes into $[P]$, decouple initial conditions into modal coordinates, and reconstruct $x_1(t)$ and $x_2(t)$.
> - Calibrate Rayleigh damping constants $\alpha$ and $\beta$, predict $\zeta_3$, and run Holzer's torsional tabulation.
> - Size an undamped Frahm absorber ($m_a, k_a, |X_a|$, split resonant speeds, safe speed band) or a Den Hartog damped absorber ($f_{\text{opt}}, k_{a,\text{opt}}, \zeta_{\text{opt}}, c_{a,\text{opt}}, X_{1,\max}$).
> - Compute FFT settings ($\Delta f, T, f_s, N$), convert peak spectra to RMS velocity, and classify machines under ISO 20816-3:2022.
> - Diagnose rotating machinery faults from FFT lines, phase, gearbox GMF sidebands, and bearing defect frequencies (FTF, BPFO, BPFI, BSF).

Full treatment, derivations and every worked step: [[Multi-DOF Modal Analysis, Tuned Vibration Absorbers, and Machinery Fault Diagnostics]].

## 1. Terms

- **Static (elastic) coupling:** Off-diagonal $[K]$ entries ($k_{ij}\neq0$) with diagonal $[M]$; a static force along one coordinate deflects another.
- **Dynamic (inertial) coupling:** Off-diagonal $[M]$ entries ($m_{ij}\neq0$) with diagonal $[K]$; accelerating along one coordinate induces inertia along another.
- **Principal (modal) coordinates:** Coordinates $q_i(t)$ in which both $[M]$ and $[K]$ are diagonal, uncoupling an $n$-DOF system into $n$ SDOF oscillators.
- **Semidefinite system:** Unconstrained (free-free) system with singular $[K]$ and a rigid-body mode at $\omega_1=0$.
- **Driving-point vs. transfer FRF:** Driving-point receptance $H_{rr}(\omega)$ alternates resonances and antiresonances; transfer receptance $H_{rs}(\omega)$ ($r\neq s$) can skip antiresonances.
- **Rayleigh proportional damping:** $[C]=\alpha[M]+\beta[K]$, which diagonalizes in the undamped modal basis; general non-proportional viscous damping requires $2n$ state-space equations.
- **Frahm absorber:** Undamped secondary mass-spring tuned to $\omega_a=\omega_{\text{op}}$ so its inertia cancels the shaking force on the primary mass, creating two split resonant peaks $\Omega_1<\omega_1<\Omega_2$.
- **Den Hartog damped absorber:** Damped absorber whose FRF curves pass through two damping-invariant fixed points $P$ and $Q$, minimizing peak response across variable speeds.
- **Centrifugal pendulum absorber:** Rotating pendulum whose natural frequency tracks shaft speed ($\omega_p=\Omega\sqrt{R/L}$), cancelling a fixed engine order $n$ at all speeds.
- **Transducers:** Eddy-current proximity probes measure relative shaft displacement ($0\text{ to }10\,\text{kHz}$, journal orbits); velocity pickups measure casing RMS velocity ($10\text{ to }1000\,\text{Hz}$, ISO severity); IEPE accelerometers measure acceleration ($1\,\text{Hz}$ to $15\,\text{kHz}+$, gears and bearings).
- **ISO 20816-3:2022 zones:** Broadband RMS velocity ($10\text{ to }1000\,\text{Hz}$) for machines $>15\,\text{kW}$ ($120\text{ to }30{,}000\,\text{rpm}$). Zone A: newly commissioned; Zone B: unrestricted; Zone C: restricted (plan repair); Zone D: damage imminent.

| Group & support | Zone A | Zone B | Zone C | Zone D |
|---|---|---|---|---|
| **Group 2, Rigid** ($15\text{ to }300\,\text{kW}$) | $\le1.4\,\text{mm/s}$ | $1.4\text{ to }2.8$ | $2.8\text{ to }4.5$ | $>4.5\,\text{mm/s}$ |
| **Group 2, Flex / Group 1, Rigid** ($>300\,\text{kW}$) | $\le2.3\,\text{mm/s}$ | $2.3\text{ to }4.5$ | $4.5\text{ to }7.1$ | $>7.1\,\text{mm/s}$ |
| **Group 1, Flexible** ($>300\,\text{kW}$) | $\le3.5\,\text{mm/s}$ | $3.5\text{ to }7.1$ | $7.1\text{ to }11.0$ | $>11.0\,\text{mm/s}$ |

- **FFT fault signatures:**
  - **Unbalance:** Pure $1\times$ radial peak, $90^\circ$ H-to-V phase shift, scales with $N^2$.
  - **Misalignment:** Angular gives high axial $1\times, 2\times$ ($180^\circ$ axial phase across coupling); parallel gives dominant radial $2\times$ ($180^\circ$ radial phase across coupling).
  - **Looseness:** Long harmonic comb ($1\times\text{ to }10\times$) with $0.5\times, 1.5\times, 2.5\times$ sub-harmonics and erratic phase.
  - **Oil whirl / whip:** Journal-bearing sub-synchronous peak at $0.42\times\text{ to }0.48\times$; whip locks onto $\omega_{cr,1}$ once $N>2N_{cr,1}$.
  - **AC motor electrical fault:** $2f_L$ ($120\,\text{Hz}$ on $60\,\text{Hz}$ grid) with $\pm f_{pp}$ sidebands; vanishes instantly when power trips.
  - **Bearing failure stages:** Stage 1: ultrasonic ($>20\,\text{kHz}$); Stage 2: bearing natural frequencies; Stage 3: discrete BPFO/BPFI/BSF/FTF with $\pm1\times$ sidebands; Stage 4: peaks drop into an elevated broadband noise floor ("haystack").

![[mdof-07-machinery-fault-spectra.webp|420]]
*Diagnostic FFT spectra for unbalance, misalignment, looseness, gearbox GMF sidebands, and Stage 3 BPFI bearing defect.*

## 2. Formulas

### MDOF equations, modal decoupling, and damping
- **Matrix EOM:** $[M]\ddot{\mathbf{x}}+[C]\dot{\mathbf{x}}+[K]\mathbf{x}=\mathbf{F}(t)$ ($[M]$ in $\text{kg}$, $[C]$ in $\text{N}\cdot\text{s/m}$, $[K]$ in $\text{N/m}$, $\mathbf{x}$ in $\text{m}$, $\mathbf{F}$ in $\text{N}$).
- **Eigenvalue problem and orthogonality:**
$$\det([K]-\omega^2[M])=0,\qquad ([K]-\omega_i^2[M])\mathbf{X}^{(i)}=\mathbf{0}$$
$$(\mathbf{X}^{(i)})^T[M]\mathbf{X}^{(j)}=0,\qquad (\mathbf{X}^{(i)})^T[K]\mathbf{X}^{(j)}=0\quad (i\neq j)$$
- **Free-free 2-rotor shaft:** $\omega_1=0$, $\omega_2=\sqrt{k_t(1/J_1+1/J_2)}$, $\Theta_2/\Theta_1=-J_1/J_2$.

![[mdof-01-2dof-coupling-modes.webp|420]]
*2-DOF machine skid on asymmetric isolators showing CG coordinates and bounce-dominant vs. pitch-dominant mode shapes.*

- **Mass-normalized modal decoupling** ($[P]^T[M][P]=[I]$, $[P]^T[K][P]=[\Lambda]$):
$$\mathbf{x}(t)=[P]\mathbf{q}(t),\qquad \mathbf{q}(0)=[P]^T[M]\mathbf{x}(0),\qquad \dot{\mathbf{q}}(0)=[P]^T[M]\dot{\mathbf{x}}(0)$$
$$\ddot{q}_i+2\zeta_i\omega_i\dot{q}_i+\omega_i^2 q_i=Q_i(t)=(\mathbf{P}^{(i)})^T\mathbf{F}(t)$$

![[mdof-02-modal-decoupling-response.webp|420]]
*Uncoupled modal coordinates $q_1(t), q_2(t)$ superposed into coupled physical responses $x_1(t), x_2(t)$.*

- **Receptance FRF:** $H_{rs}(\omega)=\sum_{i=1}^n\dfrac{P_{ri}P_{si}}{(\omega_i^2-\omega^2)+j(2\zeta_i\omega_i\omega)}$ ($\text{m/N}$).
- **Rayleigh damping** ($\alpha$ in $\text{s}^{-1}$, $\beta$ in $\text{s}$):
$$\zeta_i=\frac{\alpha}{2\omega_i}+\frac{\beta\omega_i}{2},\qquad \beta=\frac{2(\zeta_2\omega_2-\zeta_1\omega_1)}{\omega_2^2-\omega_1^2},\qquad \alpha=2\omega_1\zeta_1-\beta\omega_1^2$$
- **Holzer torsional recurrence** (free-free condition $T_n(\omega)=0$):
$$T_i=T_{i-1}+J_i\omega^2\theta_i,\qquad \theta_{i+1}=\theta_i-\frac{T_i}{k_{ti}}$$

![[mdof-03-rayleigh-damping-and-frf.webp|420]]
*Rayleigh damping curve pinned at two modes and driving-point vs. transfer receptance FRFs.*

### Tuned vibration absorbers
- **Undamped Frahm absorber** ($\mu=m_a/m_1$, $\delta_{\text{st}}=F_0/k_1$, $\omega_a=\omega_1=\omega_{\text{op}}$):
$$\omega_a=\sqrt{\frac{k_a}{m_a}}=\omega_{\text{op}},\qquad |X_a|=\frac{F_0}{k_a}=\frac{\delta_{\text{st}}}{\mu}$$
$$\left(\frac{\Omega_{1,2}}{\omega_1}\right)^2=\left(1+\frac{\mu}{2}\right)\mp\sqrt{\mu+\frac{\mu^2}{4}},\qquad \Omega_1\Omega_2=\omega_1^2$$

![[mdof-04-frahm-absorber-split-peaks.webp|420]]
*Undamped Frahm absorber schematic and primary mass FRF showing anti-resonance at $r=1$ and split resonant peaks.*

- **Den Hartog optimal damped absorber** (board-standard primary-referenced $\zeta_{\text{opt}}$):
$$f_{\text{opt}}=\frac{\omega_{a,\text{opt}}}{\omega_1}=\frac{1}{1+\mu},\qquad \zeta_{\text{opt}}=\sqrt{\frac{3\mu}{8(1+\mu)^3}},\qquad c_{a,\text{opt}}=2\zeta_{\text{opt}}m_a\omega_1,\qquad \left|\frac{X_1}{\delta_{\text{st}}}\right|_{\max}=\sqrt{1+\frac{2}{\mu}}$$
  *(Absorber-referenced form: $\zeta_{a,\text{opt}}=\sqrt{3\mu/[8(1+\mu)]}$ with $c_{a,\text{opt}}=2\zeta_{a,\text{opt}}m_a\omega_{a,\text{opt}}$.)*
- **Centrifugal pendulum:** $\omega_p=\Omega\sqrt{R/L}$, tuned order $n=\sqrt{R/L}$.

![[mdof-05-den-hartog-fixed-points.webp|420]]
*Den Hartog fixed points $P$ and $Q$ at $\mu=0.10$ showing the flat minimax peak at $\zeta_{\text{opt}}=0.1679$.*

### FFT, transducers, and fault frequencies
- **Harmonic conversions:** $v_{\text{pk}}=\omega x_{\text{pk}}=(\omega/2)x_{\text{pp}}$, $a_{\text{pk}}=\omega v_{\text{pk}}$, $v_{\text{rms}}=v_{\text{pk}}/\sqrt{2}$, $\omega=2\pi f$.
- **FFT setup & RSS:**
$$\Delta f=\frac{F_{\max}}{N_{\text{lines}}}=\frac{1}{T},\qquad f_s=2.56\,F_{\max},\qquad N=f_s T=2.56\,N_{\text{lines}},\qquad v_{\text{rms}}=\sqrt{\sum v_{\text{rms},k}^2}$$
- **Gearbox & motor:** $\text{GMF}=Z_1 f_{\text{in}}=Z_2 f_{\text{out}}$, $f_{\text{HT}}=\dfrac{\text{GMF}\cdot\gcd(Z_1,Z_2)}{Z_1 Z_2}$, $N_s=120f_L/p$, $s=(N_s-N)/N_s$, $f_{pp}=p\,s\,f_L$.
- **Bearing defects** ($\gamma=(d_b/D_p)\cos\phi$, $f_r$ shaft speed in $\text{Hz}$, $n_b$ balls; check $\text{BPFO}+\text{BPFI}=n_b f_r$):
$$\text{FTF}=\frac{f_r}{2}(1-\gamma),\quad \text{BPFO}=n_b\,\text{FTF},\quad \text{BPFI}=\frac{n_b f_r}{2}(1+\gamma),\quad \text{BSF}=\frac{D_p f_r}{2d_b}(1-\gamma^2)$$

## 3. Worked answers

### Example 1. 2-DOF coupled skid bounce and pitch
Given: $m=1200\,\text{kg}$, $J_G=450\,\text{kg}\cdot\text{m}^2$, $k_1=180\,\text{kN/m}$ ($\ell_1=0.80\,\text{m}$), $k_2=240\,\text{kN/m}$ ($\ell_2=1.00\,\text{m}$).
- $k_{xx}=180+240=420.0\,\text{kN/m}$; $k_{x\theta}=240(1.00)-180(0.80)=96.0\,\text{kN}$; $k_{\theta\theta}=180(0.80)^2+240(1.00)^2=355.2\,\text{kN}\cdot\text{m/rad}$
- $\det([K]-\lambda[M])=0\implies \lambda^2-1139.333\lambda+259{,}200=0$
- $\omega_1^2=314.089\,\text{rad}^2/\text{s}^2\implies\boxed{\omega_1=17.72\,\text{rad/s}\ (2.82\,\text{Hz})}$; $\omega_2^2=825.245\implies\boxed{\omega_2=28.73\,\text{rad/s}\ (4.57\,\text{Hz})}$
- $\Theta_1/X_1=-(420{,}000-1200\times314.089)/96{,}000=-0.449\,\text{rad/m}\implies\boxed{s_{\text{node},1}=+2.23\,\text{m}}$ (bounce-dominant)
- $\Theta_2/X_2=-(420{,}000-1200\times825.245)/96{,}000=+5.941\,\text{rad/m}\implies\boxed{s_{\text{node},2}=-0.168\,\text{m}}$ (pitch-dominant)

### Example 2. Free vibration by modal decoupling
Given: $m_1=2\,\text{kg}$, $m_2=5\,\text{kg}$, $k_1=10$, $k_2=20$, $k_3=5\,\text{N/m}$; $\mathbf{x}(0)=\{0.1,0\}^T\,\text{m}$, $\dot{\mathbf{x}}(0)=\{0,5\}^T\,\text{m/s}$.
- $[M]=\text{diag}(2,5)\,\text{kg}$, $[K]=\begin{bmatrix}30&-20\\-20&25\end{bmatrix}\,\text{N/m}\implies \omega^4-20\omega^2+35=0$
- $\omega_1=1.392\,\text{rad/s}$ ($r_1=+1.3062$, $M_1=10.531\,\text{kg}$); $\omega_2=4.250\,\text{rad/s}$ ($r_2=-0.3062$, $M_2=2.469\,\text{kg}$)
- $[P]=\begin{bmatrix}0.3082&0.6364\\0.4025&-0.1949\end{bmatrix}\,\text{kg}^{-1/2}$
- $\mathbf{q}(0)=[P]^T[M]\mathbf{x}(0)=\{0.06163,0.12729\}^T\,\text{kg}^{1/2}\cdot\text{m}$; $\dot{\mathbf{q}}(0)=\{10.063,-4.872\}^T\,\text{kg}^{1/2}\cdot\text{m/s}$
- $q_1(t)=0.06163\cos(1.392t)+7.229\sin(1.392t)$; $q_2(t)=0.12729\cos(4.250t)-1.146\sin(4.250t)$
- $\mathbf{x}(t)=[P]\mathbf{q}(t)\implies\boxed{x_1(t)=0.0190\cos(1.392t)+2.228\sin(1.392t)+0.0810\cos(4.250t)-0.730\sin(4.250t)\,\text{m}}$
- $\boxed{x_2(t)=0.0248\cos(1.392t)+2.910\sin(1.392t)-0.0248\cos(4.250t)+0.223\sin(4.250t)\,\text{m}}$

### Example 3. Rayleigh damping and Holzer verification
Given: (a) $\omega_1=20$, $\omega_2=60$, $\omega_3=110\,\text{rad/s}$; $\zeta_1=0.03$, $\zeta_2=0.05$. (b) Free-free 3-rotor shaft: $J=[2,4,2]\,\text{kg}\cdot\text{m}^2$, $k_{t1}=k_{t2}=8000\,\text{N}\cdot\text{m/rad}$.
- $\beta=2(0.05\times60-0.03\times20)/(60^2-20^2)=\boxed{0.00150\,\text{s}}$; $\alpha=2(20)(0.03)-0.00150(20)^2=\boxed{0.600\,\text{s}^{-1}}$
- $\zeta_3=0.600/(2\times110)+0.00150(110)/2=\boxed{8.52\%}$
- Holzer at $\omega^2=3600\,\text{rad}^2/\text{s}^2$: $\theta=[1.000,0.100,-0.980]\,\text{rad}\implies T_3=+1584\,\text{N}\cdot\text{m}\neq0$
- Holzer at $\omega^2=4000\,\text{rad}^2/\text{s}^2$: $\theta=[1.000,0.000,-1.000]\,\text{rad}\implies T_3=0\implies\boxed{\omega_2=63.25\,\text{rad/s}\ (10.07\,\text{Hz})}$

### Example 4. Undamped Frahm absorber
Given: $m_1=400\,\text{kg}$, $N=1500\,\text{rpm}$ ($f_1=f_{\text{op}}=25.0\,\text{Hz}$), $F_0=1200\,\text{N}$, $\mu=0.10$.
- $\omega_{\text{op}}=2\pi(25.0)=157.080\,\text{rad/s}$; $k_1=400(157.080)^2=9.870\,\text{MN/m}$; $\delta_{\text{st}}=1200/(9.870\times10^6)=0.1216\,\text{mm}$
- $\boxed{m_a=40.0\,\text{kg}}$; $\boxed{k_a=40.0(157.080)^2=987.0\,\text{kN/m}}$
- $|X_a|=1200/986{,}960=\boxed{1.22\,\text{mm}}$ ($\boxed{2.43\,\text{mm}\,\text{pk-pk}}$)
- $r_{1,2}^2=1.050\mp\sqrt{0.1025}\implies r_1=0.8543,\,r_2=1.1705\implies\boxed{N_1=1282\,\text{rpm}}$, $\boxed{N_2=1756\,\text{rpm}}$
- Safe band ($|X_1/\delta_{\text{st}}|\le1$): $\boxed{1435\text{ to }1573\,\text{rpm}}$

### Example 5. Den Hartog optimal damped absorber
Given: Same skid ($m_1=400\,\text{kg}$, $\omega_1=157.080\,\text{rad/s}$, $\delta_{\text{st}}=0.1216\,\text{mm}$, $\mu=0.10$, $m_a=40.0\,\text{kg}$) on a VFD ($900\text{ to }1800\,\text{rpm}$).
- $f_{\text{opt}}=1/(1+0.10)=0.9091\implies\omega_{a,\text{opt}}=142.80\,\text{rad/s}\implies\boxed{f_{a,\text{opt}}=22.73\,\text{Hz}}$
- $k_{a,\text{opt}}=40.0(142.80)^2=\boxed{815.7\,\text{kN/m}}$
- $\zeta_{\text{opt}}=\sqrt{0.30/[8(1.10)^3]}=\boxed{0.168}$; $c_{a,\text{opt}}=2(0.1679)(40.0)(157.080)=\boxed{2109\,\text{N}\cdot\text{s/m}}$
- $X_{1,\max}=0.1216\sqrt{1+2/0.10}=0.1216(4.5826)=\boxed{0.557\,\text{mm}}$

### Example 6. FFT setup and ISO 20816-3 audit
Given: $250\,\text{kW}$ rigid-mounted pump at $1780\,\text{rpm}$ ($29.67\,\text{Hz}$); $F_{\max}=1000\,\text{Hz}$, $N_{\text{lines}}=1600$; peaks $3.80$ ($1\times$), $1.60$ ($2\times$), $2.10\,\text{mm/s pk}$ ($5\times$).
- $\boxed{\Delta f=0.625\,\text{Hz}}$; $\boxed{T=1.60\,\text{s}}$; $\boxed{f_s=2.56(1000)=2560\,\text{Hz}}$; $\boxed{N=2560(1.60)=4096\,\text{samples}}$
- $v_{\text{rms}}=\sqrt{(3.80^2+1.60^2+2.10^2)/2}=\boxed{3.27\,\text{mm/s}}$
- $250\,\text{kW}$ rigid foundation $\implies$ Group 2 Rigid ($2.8\text{ to }4.5\,\text{mm/s}$) $\implies\boxed{\text{Zone C}}$
- $x_{\text{pp}}=2(3.80)/[2\pi(29.667)]=\boxed{40.8\,\mu\text{m pk-pk}}$

### Example 7. Gearbox and bearing FFT fault audit
Given: 4-pole, $60\,\text{Hz}$ motor at $1770\,\text{rpm}$ ($29.50\,\text{Hz}$); $Z_1=23$, $Z_2=67$; 6310 bearing ($n_b=8$, $d_b=19.05\,\text{mm}$, $D_p=80.0\,\text{mm}$, $\phi=0^\circ$). Peaks: $116.6,146.1,175.6\,\text{Hz}$ (A) and $668.4,678.5,688.6\,\text{Hz}$ (B).
- $s=(1800-1770)/1800=\boxed{1.67\%}$; $f_{pp}=4(0.01667)(60)=\boxed{4.00\,\text{Hz}}$
- $f_{\text{out}}=29.50(23/67)=\boxed{10.13\,\text{Hz}}$; $\text{GMF}=23(29.50)=\boxed{678.5\,\text{Hz}}$; $f_{\text{HT}}=678.5/(23\times67)=\boxed{0.440\,\text{Hz}}$
- $\gamma=19.05/80.0=0.238125\implies\boxed{\text{FTF}=11.24\,\text{Hz}}$, $\boxed{\text{BPFO}=89.90\,\text{Hz}}$, $\boxed{\text{BPFI}=146.10\,\text{Hz}}$, $\boxed{\text{BSF}=58.43\,\text{Hz}}$
- Cluster A: $146.1\pm29.5=\text{BPFI}\pm f_{\text{in}}\implies\boxed{\text{Stage 3 inner-race spall on input 6310 bearing}}$
- Cluster B: $678.5\pm10.1=\text{GMF}\pm f_{\text{out}}\implies\boxed{\text{damaged tooth on 67-tooth output gear}}$

## 4. Traps

1. **Stopping at $\lambda=\omega^2$.** Take the square root of the eigenvalue before converting to $\text{Hz}$ or $\text{rpm}$.
2. **Omitting the connecting spring on the diagonal of $[K]$.** In a 2-mass chain, $K_{11}=k_1+k_2$, $K_{22}=k_2+k_3$, and $K_{12}=K_{21}=-k_2$.
3. **Treating mode shapes as geometrically perpendicular.** Modes satisfy $(\mathbf{X}^{(1)})^T[M]\mathbf{X}^{(2)}=0$, not $\mathbf{X}^{(1)}\cdot\mathbf{X}^{(2)}=0$, unless $[M]=m[I]$.
4. **Dropping $[M]$ in modal initial conditions.** Use $\mathbf{q}(0)=[P]^T[M]\mathbf{x}(0)$, never $[P]^T\mathbf{x}(0)$ when $[M]\neq[I]$.
5. **Plugging Hz into Rayleigh damping.** $\zeta_i=\alpha/(2\omega_i)+\beta\omega_i/2$ requires $\omega_i$ in $\text{rad/s}$; modes above $\omega_2$ become over-damped.
6. **Using an undamped Frahm absorber on a variable-speed machine.** Speed drifts beyond $\pm5\%$ to $\pm10\%$ drive the machine into $\Omega_1$ or $\Omega_2$.
7. **Confusing Frahm peak amplitude with peak-to-peak clearance.** $|X_a|=F_0/k_a$ is zero-to-peak; total spring travel is $2|X_a|$.
8. **Mixing Den Hartog $\zeta$ conventions.** $\zeta_{\text{opt}}$ uses $\omega_1$ in $c_a=2\zeta_{\text{opt}}m_a\omega_1$, while $\zeta_{a,\text{opt}}$ uses $\omega_{a,\text{opt}}$; mixing them errs by $(1+\mu)$.
9. **Comparing zero-to-peak velocity to ISO 20816-3 limits.** Divide sinusoidal peaks by $\sqrt{2}$ and combine by RSS, never linear addition.
10. **Using $2F_{\max}$ instead of $2.56F_{\max}$ for FFT sampling.** Anti-aliasing filter roll-off requires $f_s=2.56F_{\max}$ and $N=2.56N_{\text{lines}}$.
11. **Blaming the wrong gear from GMF sidebands.** $\text{GMF}\pm f_{\text{in}}$ indicates the pinion; $\text{GMF}\pm f_{\text{out}}$ indicates the output gear.
12. **Expecting taller BPFO/BPFI peaks in Stage 4 bearing failure.** Severe flaking replaces crisp spikes with a wide elevated noise floor while overall vibration and temperature spike.
