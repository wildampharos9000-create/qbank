---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Vibration Engineering
topic: "SDOF, MDOF, continuous & diagnostics"
drill: vib-sdof-mdof-continuous-and-diagnostics
board-subject: MD
tags:
  - vibration-engineering
  - reviewer
---
# SDOF, MDOF, continuous & diagnostics - Reviewer

> [!abstract] What this lesson asks for
> - Solve SDOF periodic forcing by Fourier superposition and transient shock or step loads via Duhamel's integral and Dynamic Load Factor (DLF).
> - Assemble 2-DOF $[M]$ and $[K]$ via Lagrange's equations, identify static vs. dynamic coupling, and find natural frequencies, modes, and nodal points.
> - Size an undamped Frahm absorber (stiffness, mass, split resonant speeds) and a Den Hartog damped absorber.
> - Mass-normalize MDOF modes, decouple free response, calibrate Rayleigh damping ($\alpha, \beta$), and bracket $\omega_1$ with Dunkerley and Rayleigh bounds.
> - Compute natural frequencies of 1D wave systems (strings, bars, shafts) and Euler-Bernoulli beams across standard end conditions, plus Rayleigh-quotient estimates.
> - Audit rotating machinery FFT spectra using ISO 20816-3 zones, fault signatures, GMF sidebands, and bearing defect frequencies (FTF, BPFO, BPFI, BSF).

Full treatment, derivations and every worked step: [[SDOF, MDOF, continuous & diagnostics]].

## 1. Terms

- **Unit impulse response $h(t)$:** Displacement of a resting SDOF system to a unit impulse $\delta(t)$ at $t=0$.
- **Dynamic Load Factor (DLF):** Ratio of peak transient displacement to static deflection, $\text{DLF}=x_{\max}/(F_0/k)$. An undamped sudden step gives $\text{DLF}=2.0$.
- **Shock Response Spectrum (SRS):** Peak SDOF response versus pulse-duration ratio $t_d/T_n$. Short pulses ($t_d\ll T_n$) depend only on total impulse $J=\int F\,dt$.
- **Static vs. dynamic coupling:** Static coupling means off-diagonal $[K]$ ($k_{12}\neq 0$); dynamic coupling means off-diagonal $[M]$ ($m_{12}\neq 0$). Coupling depends on coordinate choice; principal coordinates diagonalize both.
- **Normal modes and beating:** Mode 1 ($\omega_1$) moves in phase; Mode 2 ($\omega_2$) moves out of phase with a stationary node. Weak coupling ($k_c\ll k$) swaps energy at beat period $T_b=2\pi/(\omega_2-\omega_1)$.
- **Frahm vs. Den Hartog absorber:** An undamped Frahm absorber tuned to $\omega_a=\omega$ stops primary motion ($X_1=0$) but creates split resonances $\Omega_1<\omega_1<\Omega_2$. A Den Hartog damped absorber caps both peaks via two damping-invariant fixed points $P$ and $Q$.
- **Control strategies:** Passive (springs, isolators, TMDs: no power, fixed tuning); semi-active (MR/ER dampers: low power, variable dissipation); active (sensors, controller, actuators: broadband, requires power, stability risk).
- **Modal orthogonality and Rayleigh damping:** MDOF eigenvectors are orthogonal with respect to $[M]$ and $[K]$, not Euclidean dot products unless $[M]=m[I]$. Proportional damping $[C]=\alpha[M]+\beta[K]$ decouples in the undamped modal basis; non-proportional damping requires $2n$ state-space equations.
- **Approximate MDOF methods:** Dunkerley's formula gives a lower bound on $\omega_1$; Rayleigh's quotient gives an upper bound; Stodola-Vianello iteration on $[D]=[a][M]$ converges to $\omega_1$; Holzer's method marches along free-free torsional shafts until residual torque is zero.
- **1D wave vs. Euler-Bernoulli beam:** Strings, axial bars, and circular shafts obey the second-order wave PDE ($f_n\propto 1/L$); slender beams ($L/h>10$) obey a fourth-order bending PDE ($f_n\propto 1/L^2$).
- **ISO 20816-3:2022 zones:** Broadband RMS velocity ($10$ to $1000\,\text{Hz}$) for machines $>15\,\text{kW}$ ($120$ to $30{,}000\,\text{rpm}$). Zone A: new; Zone B: unrestricted; Zone C: alert (plan repair); Zone D: danger (shut down).

| Group & Support | Zone A/B | Zone B/C | Zone C/D |
|---|---|---|---|
| **Group 2** ($15$ to $300\,\text{kW}$, rigid) | $1.4\,\text{mm/s}$ | $2.8\,\text{mm/s}$ | $4.5\,\text{mm/s}$ |
| **Group 2** (flex) / **Group 1** ($>300\,\text{kW}$, rigid) | $2.3\,\text{mm/s}$ | $4.5\,\text{mm/s}$ | $7.1\,\text{mm/s}$ |
| **Group 1** ($>300\,\text{kW}$, flex) | $3.5\,\text{mm/s}$ | $7.1\,\text{mm/s}$ | $11.0\,\text{mm/s}$ |

- **FFT fault signatures ($1\times=N/60$):**
  - **Unbalance:** Strong $1\times$ radial peak, $90^\circ$ H-to-V phase shift, amplitude $\propto N^2$.
  - **Misalignment:** High $1\times, 2\times$ with strong axial vibration ($\ge 50\%$ of radial) and $180^\circ$ phase shift across the coupling.
  - **Looseness:** Harmonics $1\times$ to $8\times$, half-orders ($0.5\times, 1.5\times$), erratic phase.
  - **Oil whirl / whip:** Journal-bearing sub-synchronous peak at $0.42\times$ to $0.48\times$ (whip locks onto $f_{n1}$).
  - **Gear mesh defect:** $\text{GMF}=Z_pf_p=Z_gf_g$ with sidebands $\text{GMF}\pm kf_{\text{shaft}}$ spaced by the faulty gear's shaft speed.
  - **Bearing failure stages:** Stage 1 ultrasonic ($20$ to $60\,\text{kHz}$); Stage 2 ringing ($500$ to $2000\,\text{Hz}$, envelope demodulation); Stage 3 discrete BPFO/BPFI/BSF peaks in velocity FFT; Stage 4 raised broadband noise floor.

![[vib2-07-fft-fault-diagnostics.webp|420]]
*Annotated FFT velocity spectrum for a 1780 rpm motor, 6208 bearing, and 24-tooth pinion against ISO 20816-3 Zone B/C.*

## 2. Formulas

### General SDOF forcing
- Fourier harmonic ($r_n=n\omega/\omega_n$): $X_n=\dfrac{\sqrt{a_n^2+b_n^2}}{k\sqrt{(1-r_n^2)^2+(2\zeta r_n)^2}}$, $\phi_n=\tan^{-1}\!\left(\dfrac{2\zeta r_n}{1-r_n^2}\right)$.
- Unit impulse response ($\zeta<1$, $F$ in N)[^rao-h] and Duhamel integral ($x_0=\dot{x}_0=0$):
$$h(t)=\frac{1}{m\omega_d}e^{-\zeta\omega_n t}\sin(\omega_d t),\qquad x(t)=\int_0^t F(\tau)h(t-\tau)\,d\tau$$
- Impulse peak: $\tan(\omega_d t_p)=\sqrt{1-\zeta^2}/\zeta$. Sudden step DLF ($t_p=\pi/\omega_d$):
$$\text{DLF}_{\text{step}}=1+\exp\!\left(-\frac{\zeta\pi}{\sqrt{1-\zeta^2}}\right)$$

![[vib2-01-duhamel-impulse-step.webp|420]]
*Duhamel impulse slicing and normalized SDOF unit-step response curves showing the DLF = 2 undamped limit. Rao 2019, Sec. 2.1.3.*

### 2-DOF, absorbers, and MDOF modal analysis
- Lagrange's equation ($D=\frac{1}{2}\sum c_k\dot{\Delta}_k^2$):
$$\frac{d}{dt}\!\left(\frac{\partial T}{\partial \dot{q}_i}\right)-\frac{\partial T}{\partial q_i}+\frac{\partial D}{\partial \dot{q}_i}+\frac{\partial V}{\partial q_i}=Q_i$$

![[vib2-02-2dof-modes-and-coupling.webp|420]]
*Three-spring 2-DOF normal modes (in-phase Mode 1 vs. out-of-phase Mode 2) and weakly coupled beat response. Rao 2019, Sec. 2.2.*

- Undamped Frahm absorber ($\omega_a=\sqrt{k_2/m_2}=\omega$, $\mu=m_2/m_1$):
$$|X_2|=\frac{F_0}{k_2}\text{ (at }X_1=0\text{)},\qquad \left(\frac{\Omega_{1,2}}{\omega_1}\right)^2=1+\frac{\mu}{2}\mp\sqrt{\mu+\frac{\mu^2}{4}}$$
- Den Hartog damped absorber ($\zeta_2=c_2/(2m_2\omega_1)$, using primary $\omega_1$):
$$f_{\text{opt}}=\frac{1}{1+\mu},\qquad \zeta_{\text{opt}}=\sqrt{\frac{3\mu}{8(1+\mu)^3}},\qquad \left|\frac{X_1}{X_{\text{st}}}\right|_{\max}=\sqrt{1+\frac{2}{\mu}}$$

![[vib2-03-dynamic-vibration-absorber.webp|420]]
*Primary magnification comparing bare SDOF, undamped Frahm split peaks, and Den Hartog optimal response. Den Hartog, Sec. 3.2 to 3.3.*

- MDOF eigenvalue problem, mass-normalized $[X]$, and modal decoupling ($\mathbf{x}=[X]\boldsymbol{\eta}$):
$$([K]-\omega^2[M])\mathbf{X}=\mathbf{0},\quad [X]^T[M][X]=[I],\quad [X]^T[K][X]=\text{diag}(\omega_i^2)$$
$$\boldsymbol{\eta}(0)=[X]^T[M]\mathbf{x}(0),\quad \dot{\boldsymbol{\eta}}(0)=[X]^T[M]\dot{\mathbf{x}}(0),\quad \ddot{\eta}_i+2\zeta_i\omega_i\dot{\eta}_i+\omega_i^2\eta_i=\mathbf{X}^{(i)T}\mathbf{F}(t)$$
- Rayleigh damping ($[C]=\alpha[M]+\beta[K]$) and Dunkerley/Rayleigh bracket ($[a]=[K]^{-1}$):
$$\zeta_i=\frac{\alpha}{2\omega_i}+\frac{\beta\omega_i}{2},\qquad \frac{1}{\sum m_i a_{ii}}\le\omega_1^2\le\frac{\mathbf{u}^T[K]\mathbf{u}}{\mathbf{u}^T[M]\mathbf{u}}$$

![[vib2-04-mdof-modal-decoupling.webp|420]]
*Modal uncoupling into independent SDOF oscillators and Rayleigh proportional damping curve. Rao 2019, Sec. 2.2.5.*

### Continuous systems (1D wave and beams)
- 1D wave PDE $\partial^2 u/\partial t^2=c^2\partial^2 u/\partial x^2$; wave speeds $c=\sqrt{P/\rho_L}$ (string), $\sqrt{E/\rho}$ (bar), $\sqrt{G/\rho}$ (shaft):
$$f_n=\frac{nc}{2L}\text{ (fixed-fixed, free-free)},\qquad f_n=\frac{(2n-1)c}{4L}\text{ (fixed-free)},\quad n=1,2,3,\dots$$
- Euler-Bernoulli beam ($EI\partial^4 w/\partial x^4+\rho A\partial^2 w/\partial t^2=0$) and Rayleigh quotient:
$$\omega_n=(\beta_n L)^2\sqrt{\frac{EI}{\rho A L^4}},\qquad \omega_1^2\le\frac{\int_0^L EI(W'')^2\,dx}{\int_0^L \rho A W^2\,dx}$$

| End Conditions | $\beta_1 L$ | $\beta_2 L$ | $(\beta_1 L)^2$ | $\omega_2/\omega_1$ |
|---|---|---|---|---|
| Simply supported | $\pi=3.1416$ | $2\pi=6.2832$ | $9.8696$ | $4.000$ |
| Cantilever | $1.8751$ | $4.6941$ | $3.5160$ | $6.267$ |
| Fixed-fixed / Free-free | $4.7300$ | $7.8532$ | $22.373$ | $2.757$ |
| Fixed-pinned | $3.9266$ | $7.0686$ | $15.418$ | $3.241$ |

![[vib2-06-beam-modes-and-roots.webp|420]]
*First three Euler-Bernoulli bending mode shapes and roots for simply supported and cantilever beams. Rao 2019, Sec. 11.5.*

### Machinery FFT diagnostics
- Nyquist and resolution: $f_s>2f_{\max}$ (industrial $\ge 2.56f_{\max}$), $\Delta f=1/T_{\text{rec}}$, $f_r=N/60$.
- Bearing defect frequencies ($\gamma=(B_d/P_d)\cos\phi$, check $\text{BPFO}+\text{BPFI}=N_b f_r$):
$$\text{FTF}=\frac{f_r}{2}(1-\gamma),\quad \text{BPFO}=N_b\cdot\text{FTF},\quad \text{BPFI}=\frac{N_b f_r}{2}(1+\gamma),\quad \text{BSF}=\frac{P_d}{2B_d}f_r(1-\gamma^2)$$

## 3. Worked answers

**1. SDOF impulse and step.** Given $m=50\,\text{kg}$, $k=20{,}000\,\text{N/m}$, $c=200\,\text{N}\cdot\text{s/m}$, $J=15\,\text{N}\cdot\text{s}$, $F_0=1000\,\text{N}$.
$$\omega_n=\sqrt{\frac{20{,}000\,\text{N/m}}{50\,\text{kg}}}=20.00\,\text{rad/s},\quad \zeta=\frac{200}{2\sqrt{(20{,}000)(50)}}=0.100,\quad \omega_d=19.900\,\text{rad/s}$$
$$t_{p,\text{imp}}=\frac{1}{19.900\,\text{rad/s}}\tan^{-1}\!\left(\frac{0.99499}{0.100}\right)=0.07390\,\text{s}$$
$$x_{\max,\text{imp}}=\frac{15\,\text{N}\cdot\text{s}}{(50\,\text{kg})(19.900\,\text{rad/s})}e^{-0.1478}\sin(1.4706)=\boxed{12.94\,\text{mm}}$$
$$x_{\text{st}}=\frac{1000\,\text{N}}{20{,}000\,\text{N/m}}=50.00\,\text{mm},\quad \text{DLF}_{\text{step}}=1+\exp\!\left(-\frac{0.100\pi}{0.99499}\right)=\boxed{1.729}$$
$$x_{\max,\text{step}}=(50.00\,\text{mm})(1.7292)=\boxed{86.46\,\text{mm}}\text{ at }t_p=\frac{\pi}{19.900\,\text{rad/s}}=\boxed{0.1579\,\text{s}}$$

**2. 2-DOF bounce and pitch.** Given $m=1200\,\text{kg}$, $r_G=1.1\,\text{m}$, $k_1=36{,}000\,\text{N/m}$ ($l_1=1.2\,\text{m}$), $k_2=40{,}000\,\text{N/m}$ ($l_2=1.5\,\text{m}$).
$$J_G=1200(1.1)^2=1452\,\text{kg}\cdot\text{m}^2,\quad k_{11}=76{,}000\,\text{N/m},\quad k_{12}=16{,}800\,\text{N},\quad k_{22}=141{,}840\,\text{N}\cdot\text{m}$$
$$\omega^4-161.019\omega^2+6024.8=0\implies \omega_1^2=59.132,\quad \omega_2^2=101.887\,\text{rad}^2/\text{s}^2$$
$$f_1=\boxed{1.224\,\text{Hz}}\ (s_{\text{node},1}=\boxed{+3.33\,\text{m}\text{ behind CG}}),\qquad f_2=\boxed{1.607\,\text{Hz}}\ (s_{\text{node},2}=\boxed{-0.363\,\text{m}\text{ ahead of CG}})$$

**3. Frahm and Den Hartog absorber.** Given $m_1=200\,\text{kg}$, $N=1200\,\text{rpm}$ ($\omega_1=\omega$), $F_0=500\,\text{N}$, $X_{2,\max}=5\,\text{mm}$.
$$\omega=\frac{2\pi(1200)}{60}=125.664\,\text{rad/s},\quad k_2=\frac{500\,\text{N}}{0.005\,\text{m}}=\boxed{100.0\,\text{kN/m}},\quad m_2=\frac{100{,}000}{125.664^2}=\boxed{6.333\,\text{kg}}$$
$$\mu=\frac{6.3326}{200}=0.03166\implies \left(\frac{\Omega_{1,2}}{\omega_1}\right)^2=1.01583\mp 0.17864\implies N_1=\boxed{1098\,\text{rpm}},\quad N_2=\boxed{1312\,\text{rpm}}$$
$$f_{\text{opt}}=0.9693,\quad \zeta_{\text{opt}}=0.1040,\quad k_{2,\text{opt}}=\boxed{93.96\,\text{kN/m}},\quad c_{2,\text{opt}}=\boxed{165.5\,\text{N}\cdot\text{s/m}},\quad \left|\frac{X_1}{X_{\text{st}}}\right|_{\max}=\boxed{8.01}$$

**4. 2-DOF modal analysis.**[^rao-ex22] Given $m_1=2$, $m_2=5\,\text{kg}$; $k_1=10$, $k_2=20$, $k_3=5\,\text{N/m}$; $x_1(0)=0.1\,\text{m}$, $x_2(0)=0$, $\dot{x}_1(0)=0$, $\dot{x}_2(0)=5\,\text{m/s}$.
$$[M]=\text{diag}(2,5)\,\text{kg},\quad [K]=\begin{bmatrix}30&-20\\-20&25\end{bmatrix}\,\text{N/m}\implies \omega_1=\boxed{1.3920\,\text{rad/s}},\quad \omega_2=\boxed{4.2500\,\text{rad/s}}$$
$$[X]=\begin{bmatrix}0.30815&0.63643\\0.40251&-0.19489\end{bmatrix}\,\text{kg}^{-1/2},\quad \boldsymbol{\eta}(0)=\begin{Bmatrix}0.061630\\0.127286\end{Bmatrix},\quad \dot{\boldsymbol{\eta}}(0)=\begin{Bmatrix}10.0628\\-4.8723\end{Bmatrix}$$
$$x_1(t)=\boxed{0.01899\cos(1.3920t)+2.2276\sin(1.3920t)+0.08101\cos(4.2500t)-0.7296\sin(4.2500t)\,\text{m}}$$
$$x_2(t)=\boxed{0.02481\cos(1.3920t)+2.9097\sin(1.3920t)-0.02481\cos(4.2500t)+0.2234\sin(4.2500t)\,\text{m}}$$

**5. 3-DOF Dunkerley/Rayleigh bracket and Rayleigh damping.** Given $m_i=1000\,\text{kg}$, $k_i=10^6\,\text{N/m}$, $\text{diag}([a])=\{1,2,3\}\times 10^{-6}\,\text{m/N}$, $\mathbf{u}=\{1,2,3\}^T$; exact $\omega=\{14.073,39.433,56.982\}\,\text{rad/s}$, $\zeta_1=\zeta_2=2.0\%$.
$$\omega_{1,D}=\frac{1}{\sqrt{1000(6\times 10^{-6})}}=\boxed{12.91\,\text{rad/s}},\quad \omega_{1,R}=\sqrt{\frac{3.000\times 10^6\,\text{N}\cdot\text{m}}{14{,}000\,\text{kg}\cdot\text{m}^2}}=\boxed{14.64\,\text{rad/s}}$$
$$\beta=\frac{2(0.020)(39.433-14.073)}{39.433^2-14.073^2}=\boxed{7.476\times 10^{-4}\,\text{s}},\quad \alpha=\boxed{0.4149\,\text{s}^{-1}},\quad \zeta_3=\boxed{2.49\%}$$

**6. 1D wave steel shaft.** Given $L=2.0\,\text{m}$, $E=200\,\text{GPa}$, $G=80\,\text{GPa}$, $\rho=7850\,\text{kg/m}^3$.
$$c_{\text{long}}=\sqrt{\frac{200\times 10^9\,\text{Pa}}{7850\,\text{kg/m}^3}}=\boxed{5047.5\,\text{m/s}},\qquad c_{\text{tors}}=\sqrt{\frac{80\times 10^9\,\text{Pa}}{7850\,\text{kg/m}^3}}=\boxed{3192.4\,\text{m/s}}$$
$$\text{Fixed-free: }f_{1,\text{long}}=\boxed{630.9\,\text{Hz}},\quad f_{2,\text{long}}=\boxed{1892.8\,\text{Hz}},\quad f_{1,\text{tors}}=\boxed{399.0\,\text{Hz}}$$
$$\text{Free-free: }f_{1,\text{long}}=\boxed{1261.9\,\text{Hz}},\qquad \text{Lumped }\tfrac{1}{3}\text{-mass: }f_{1,\text{lump}}=\frac{\sqrt{3}(5047.5)}{2\pi(2.0)}=\boxed{695.7\,\text{Hz}}\ (+10.3\%)$$

**7. Cantilever beam exact vs. Rayleigh quotient.** Given $L=1.2\,\text{m}$, $b=50\,\text{mm}$, $h=20\,\text{mm}$, $E=200\,\text{GPa}$, $\rho=7850\,\text{kg/m}^3$, $W(\xi)=6\xi^2-4\xi^3+\xi^4$.
$$A=1.000\times 10^{-3}\,\text{m}^2,\quad I=3.3333\times 10^{-8}\,\text{m}^4,\quad \sqrt{\frac{EI}{\rho A L^4}}=20.238\,\text{rad/s}$$
$$f_1=\frac{1.8751^2(20.238)}{2\pi}=\boxed{11.32\,\text{Hz}},\quad f_2=\frac{4.6941^2(20.238)}{2\pi}=\boxed{70.97\,\text{Hz}},\quad f_{1,R}=\frac{3.5301(20.238)}{2\pi}=\boxed{11.37\,\text{Hz}}\ (+0.40\%)$$

**8. FFT motor-gearbox-bearing audit.** Given $N=1780\,\text{rpm}$, $Z_p=24$, $Z_g=72$, 6208 bearing ($N_b=9$, $B_d=11.906\,\text{mm}$, $P_d=60.0\,\text{mm}$, $\phi=0^\circ$), radial peaks at $107.0, 214.0, 321.0\,\text{Hz}$, $3.6\,\text{mm/s}$ RMS (Group 2, rigid).
$$f_r=\frac{1780\,\text{rpm}}{60\,\text{s/min}}=\boxed{29.67\,\text{Hz}},\quad \gamma=0.19843,\quad \text{GMF}=(24)(29.667)=\boxed{712.00\,\text{Hz}}\ (\pm 1\times:\boxed{682.33, 741.67\,\text{Hz}})$$
$$\text{FTF}=\boxed{11.89\,\text{Hz}},\quad \text{BPFO}=\boxed{107.01\,\text{Hz}},\quad \text{BPFI}=\boxed{159.99\,\text{Hz}},\quad \text{BSF}=\boxed{71.81\,\text{Hz}}$$
$$\text{Peaks }107.0, 214.0, 321.0\,\text{Hz}=1\times, 2\times, 3\times\text{BPFO}\implies \boxed{\text{Stage 3 outer-race spall, ISO Zone C (Alert)}}$$

## 4. Traps

- **Harmonic resonance below $\omega_n$:** Any nonzero Fourier harmonic $n\omega=\omega_n$ excites resonance, not only $\omega=\omega_n$.
- **Suddenly dropped weight:** Use $\text{DLF}=2$ (undamped step), not $1$. Do not confuse impulse $J$ ($\text{N}\cdot\text{s}$) with force $F_0$ ($\text{N}$).
- **Impulse response $1/m$ factor:** Rao (2019) normalizes $F(t)=f(t)/m$ and omits $1/m$ in $h(t)$; with $F(t)$ in Newtons, keep $1/m$.
- **Static vs. dynamic coupling:** Static coupling sits in off-diagonal $[K]$; dynamic coupling sits in off-diagonal $[M]$. Check matrix symmetry first.
- **Frahm absorber on variable-speed drives:** Undamped absorbers create two split resonances $\Omega_1<\omega_1<\Omega_2$; variable-speed drives need a Den Hartog damped absorber.
- **Den Hartog damping convention:** $c_2=2\zeta_{\text{opt}}m_2\omega_1$ uses primary $\omega_1$, not $\omega_a$, and $f_{\text{opt}}=1/(1+\mu)<1$.
- **MDOF orthogonality:** Check $\mathbf{X}^{(1)T}[M]\mathbf{X}^{(2)}=0$, not $\mathbf{X}^{(1)T}\mathbf{X}^{(2)}=0$, unless $[M]=m[I]$.
- **Dunkerley flexibility vs. stiffness:** Dunkerley uses flexibility $[a]=[K]^{-1}$ ($\text{m/N}$), never $[K]$. Verify $\omega_{1,D}<\omega_{1,R}$.
- **Beam vs. bar length scaling:** Euler-Bernoulli beams scale as $1/L^2$ (halving $L$ quadruples $f_n$); 1D bars and shafts scale as $1/L$.
- **Fixed-free 1D wave factor:** Use $f_1=c/(4L)$ with odd harmonics only ($1, 3, 5,\dots$), not $c/(2L)$.
- **Oil whirl vs. bearing FTF:** Oil whirl ($0.42\times$ to $0.48\times$) occurs only in fluid-film journal bearings; FTF ($\approx 0.40\times$) occurs in rolling-element bearings.
- **GMF sideband shaft speed:** Both gears share one GMF, but sideband spacing equals the running speed of the faulty gear's shaft.

[^rao-h]: Rao (*Vibration of Continuous Systems*, 2e, 2019, Eq. 2.58, p. 42) defines $F=f/m$ and writes $h(t)=\frac{1}{\omega_d}e^{-\zeta\omega_n t}\sin\omega_d t$; board problems with $F(t)$ in Newtons require $1/m$.
[^rao-ex22]: Rao (2019, Example 2.2, Eq. E2.2.14, p. 51) prints $\boldsymbol{\eta}(0)=\{0.61630, 1.27286\}^T$ (off by $10\times$); $\{0.061630, 0.127286\}^T$ matches Rao's final response equations.
