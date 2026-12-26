---
type: drill-set
generated: drill_to_md
drill: vib-sdof-mdof-continuous-and-diagnostics
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Vibration Engineering
semester: 3rd Year - 1st Semester
topic: "SDOF, MDOF, continuous & diagnostics"
companion: "[[SDOF, MDOF, continuous & diagnostics - Reviewer]]"
tags:
  - drill
---
# SDOF, MDOF, continuous & diagnostics - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[SDOF, MDOF, continuous & diagnostics - Reviewer]].

## Formulas from memory

> [!question]- SM1F1. Steady-state harmonic amplitude $X_n$ and phase lag $\phi_n$ of the $n$-th Fourier component of a periodic force on a damped SDOF system
> $$X_n = \frac{\sqrt{a_n^2 + b_n^2}}{k\sqrt{(1 - r_n^2)^2 + (2\zeta r_n)^2}}, \qquad \phi_n = \tan^{-1}\!\left(\frac{2\zeta r_n}{1 - r_n^2}\right)$$ where $r_n = n\omega/\omega_n$ and the constant mean displacement is $a_0/(2k)$.

> [!question]- SM1F2. Underdamped unit impulse response function $h(t)$ and Duhamel's convolution integral $x(t)$ for zero initial conditions
> $$h(t) = \frac{1}{m\omega_d}e^{-\zeta\omega_n t}\sin(\omega_d t) \quad (t \ge 0), \qquad x(t) = \int_0^t F(\tau)\,h(t - \tau)\,d\tau$$ with $h(t)$ in $\text{m}/(\text{N}\cdot\text{s}) = \text{s/kg}$.

> [!question]- SM1F3. Dynamic Load Factor ($\text{DLF}_{\text{step}}$) and time to peak $t_p$ for a suddenly applied constant step force $F_0$ on an underdamped SDOF system
> $$\text{DLF}_{\text{step}} = 1 + \exp\!\left(-\frac{\zeta\pi}{\sqrt{1 - \zeta^2}}\right), \qquad t_p = \frac{\pi}{\omega_d}$$ with $x_{\max} = \text{DLF}_{\text{step}}\cdot(F_0/k)$ and undamped limit $\text{DLF} = 2.0$.

> [!question]- SM1F4. Lagrange's equation of motion with Rayleigh's viscous dissipation function $D$
> $$\frac{d}{dt}\!\left(\frac{\partial T}{\partial \dot{q}_i}\right) - \frac{\partial T}{\partial q_i} + \frac{\partial D}{\partial \dot{q}_i} + \frac{\partial V}{\partial q_i} = Q_i, \qquad D = \frac{1}{2}\sum_k c_k(\dot{\Delta}_k)^2$$ for $i = 1, 2, \dots, n$, where $Q_i$ is the generalized external force.

> [!question]- SM1F5. 2-DOF free-vibration mode shape amplitude ratio $r_i = U_2^{(i)}/U_1^{(i)}$ and weakly coupled beat period $T_b$
> $$r_i = \frac{U_2^{(i)}}{U_1^{(i)}} = -\frac{k_{11} - \omega_i^2 m_{11}}{k_{12} - \omega_i^2 m_{12}}, \qquad T_b = \frac{2\pi}{\omega_2 - \omega_1}$$ where $\omega_1 \le \omega_2$ are the two roots of $\det([K] - \omega^2[M]) = 0$.

> [!question]- SM1F6. Undamped Frahm absorber tuning frequency $\omega_a$, steady absorber stroke $|X_2|$, and split resonant frequency ratios $(\Omega_{1,2}/\omega_1)^2$ when $\omega_a = \omega_1$
> $$\omega_a = \sqrt{\frac{k_2}{m_2}} = \omega, \qquad |X_2| = \frac{F_0}{k_2}, \qquad \left(\frac{\Omega_{1,2}}{\omega_1}\right)^2 = \left(1 + \frac{\mu}{2}\right) \mp \sqrt{\mu + \frac{\mu^2}{4}}$$ where $\mu = m_2/m_1$ and primary amplitude $X_1 = 0$ at $\omega = \omega_a$.

> [!question]- SM1F7. Den Hartog optimal damped absorber tuning ratio $f_{\text{opt}}$, optimal damping ratio $\zeta_{\text{opt}}$, and capped peak magnification $|X_1/X_{\text{st}}|_{\max,\text{opt}}$
> $$f_{\text{opt}} = \frac{\omega_a}{\omega_1} = \frac{1}{1 + \mu}, \qquad \zeta_{\text{opt}} = \frac{c_2}{2m_2\omega_1} = \sqrt{\frac{3\mu}{8(1 + \mu)^3}}, \qquad \left|\frac{X_1}{X_{\text{st}}}\right|_{\max,\text{opt}} = \sqrt{1 + \frac{2}{\mu}}$$

> [!question]- SM1F8. MDOF generalized eigenvalue problem, mass-normalized modal identities, and modal initial conditions $\boldsymbol{\eta}(0)$ and $\dot{\boldsymbol{\eta}}(0)$
> $$([K] - \omega^2[M])\mathbf{X} = \mathbf{0}, \qquad [X]^T[M][X] = [I], \qquad [X]^T[K][X] = \text{diag}(\omega_i^2)$$ with $\mathbf{x}(t) = [X]\boldsymbol{\eta}(t)$, $\boldsymbol{\eta}(0) = [X]^T[M]\mathbf{x}(0)$, and $\dot{\boldsymbol{\eta}}(0) = [X]^T[M]\dot{\mathbf{x}}(0)$.

> [!question]- SM1F9. Rayleigh proportional damping matrix $[C]$ and the resulting modal damping ratio $\zeta_i$ at frequency $\omega_i$
> $$[C] = \alpha[M] + \beta[K], \qquad \zeta_i = \frac{\alpha}{2\omega_i} + \frac{\beta\omega_i}{2}$$ with $\alpha$ in $\text{s}^{-1}$ (damps low modes) and $\beta$ in s (damps high modes).

> [!question]- SM1F10. Dunkerley lower bound and Rayleigh's quotient upper bound bracketing the fundamental MDOF eigenvalue $\omega_1^2$
> $$\frac{1}{\sum_{i=1}^n m_i a_{ii}} \le \omega_1^2 \le \frac{\mathbf{u}^T[K]\mathbf{u}}{\mathbf{u}^T[M]\mathbf{u}}$$ where $a_{ii}$ are diagonal entries of the flexibility matrix $[a] = [K]^{-1}$ and $\mathbf{u}$ is any admissible trial mode vector.

> [!question]- SM1F11. Unified 1D wave PDE and wave propagation speeds $c$ for a taut string, longitudinal bar, and circular torsional shaft
> $$\frac{\partial^2 u}{\partial t^2} = c^2\frac{\partial^2 u}{\partial x^2}$$ with $c = \sqrt{P/\rho_L}$ (taut string), $c = \sqrt{E/\rho}$ (longitudinal bar), and $c = \sqrt{G/\rho}$ (circular torsional shaft).

> [!question]- SM1F12. 1D wave natural frequencies $f_n$ (Hz) for fixed-fixed, free-free, and fixed-free boundary conditions
> $$f_n = \frac{nc}{2L} \text{ (fixed-fixed and free-free, } n = 1, 2, 3, \dots\text{)}, \qquad f_n = \frac{(2n - 1)c}{4L} \text{ (fixed-free, odd harmonics only)}$$ Note that free-free also includes the rigid-body zero mode $f_0 = 0$.

> [!question]- SM1F13. Euler-Bernoulli transverse beam PDE, natural frequency formula $\omega_n$, and fundamental roots $\beta_1 L$ for the four standard boundary conditions
> $$EI\frac{\partial^4 w}{\partial x^4} + \rho A\frac{\partial^2 w}{\partial t^2} = 0, \qquad \omega_n = (\beta_n L)^2\sqrt{\frac{EI}{\rho A L^4}}$$ with $\beta_1 L = \pi$ (simply supported), $1.8751$ (cantilever), $4.7300$ (fixed-fixed and free-free), and $3.9266$ (fixed-pinned).

> [!question]- SM1F14. Rolling-element bearing defect frequencies (FTF, BPFO, BPFI, BSF) for stationary outer race and gear mesh frequency (GMF) with sidebands
> $$\text{FTF} = \frac{f_r}{2}(1 - \gamma), \quad \text{BPFO} = N_b\cdot\text{FTF}, \quad \text{BPFI} = \frac{N_b f_r}{2}(1 + \gamma), \quad \text{BSF} = \frac{P_d}{2B_d}f_r(1 - \gamma^2)$$ where $\gamma = (B_d/P_d)\cos\phi$, $f_r = N/60$, and $\text{GMF} = Z_p f_p = Z_g f_g$ with sidebands at $\text{GMF} \pm k f_{\text{shaft}}$.


## Problems with fresh numbers

### SM1P1

A precision punch table of mass $m = 60$ kg rests on spring-damper mounts with total stiffness $k = 18000$ N/m and viscous damping $c = 380$ N$\cdot$s/m, starting from rest ($x_0 = \dot{x}_0 = 0$).

> [!question]- Part 1. Compute the time to peak $t_p$ (s) and peak displacement $x_{\max,\text{imp}}$ (mm) under a sharp hammer impulse $J = 17$ N$\cdot$s.
> **Hint**
>
> Find $\omega_n = \sqrt{k/m}$, $\zeta = c/(2\sqrt{km})$, $\omega_d = \omega_n\sqrt{1-\zeta^2}$, then $t_p = \frac{1}{\omega_d}\tan^{-1}(\sqrt{1-\zeta^2}/\zeta)$ and $x_{\max} = \frac{J}{m\omega_d}e^{-\zeta\omega_n t_p}\sin(\omega_d t_p)$.
>
> **Work**
>
> $\omega_n = \sqrt{18000/60} = 17.32\text{ rad/s}$, $\zeta = 380/(2\sqrt{(18000)(60)}) = 0.183$, $\omega_d = 17.029\text{ rad/s}$. $t_p = \tan^{-1}(\sqrt{1-0.183^2}/0.183)/17.029 = 0.0814\text{ s}$, and $x_{\max,\text{imp}} = 12.64\text{ mm}$.
>
> **Answer:** $t_p = 0.08145$ s; $x_max,imp = 12.64$ mm

> [!question]- Part 2. Compute the Dynamic Load Factor ($\text{DLF}$) and peak displacement $x_{\max,\text{step}}$ (mm) if a constant vertical load $F_0 = 1500$ N is dropped suddenly onto the table.
> **Hint**
>
> $\text{DLF} = 1 + \exp(-\zeta\pi/\sqrt{1-\zeta^2})$ and $x_{\max,\text{step}} = (F_0/k)\cdot\text{DLF}$.
>
> **Work**
>
> $x_{\text{st}} = 1500/18000 = 83.33\text{ mm}$, $\text{DLF} = 1 + \exp(-(0.183)\pi/\sqrt{1-0.183^2}) = 1.558$, $x_{\max,\text{step}} = (83.33)(1.558) = 129.80\text{ mm}$.
>
> **Answer:** $DLF = 1.558$; $x_max,step = 129.80$ mm

### SM1P2

A simplified vehicle chassis of mass $m = 1150$ kg and centroidal radius of gyration $r_G = 0.95$ m rests on front spring $k_1 = 46000$ N/m at $l_1 = 1.1$ m ahead of the CG and rear spring $k_2 = 30000$ N/m at $l_2 = 1.4$ m behind the CG. Use upward CG bounce $x$ and nose-down pitch $\theta$ (lifting the rear) as generalized coordinates.

> [!question]- Part 1. Find the two undamped natural frequencies $f_1$ and $f_2$ in Hz.
> **Hint**
>
> $J_G = mr_G^2$, $k_{11} = k_1 + k_2$, $k_{12} = k_2 l_2 - k_1 l_1$, $k_{22} = k_1 l_1^2 + k_2 l_2^2$; solve $\det([K] - \omega^2[M]) = 0$.
>
> **Work**
>
> $J_G = 1,037.9\text{ kg}\cdot\text{m}^2$, $k_{11} = 76000\text{ N/m}$, $k_{12} = -8,600.0\text{ N}$, $k_{22} = 114,460.0\text{ N}\cdot\text{m}$. Characteristic roots give $\omega_1^2 = 64.73$ and $\omega_2^2 = 111.64\text{ rad}^2/\text{s}^2$, so $f_1 = 1.280\text{ Hz}$ and $f_2 = 1.682\text{ Hz}$.
>
> **Answer:** $f_1 = 1.280$ Hz; $f_2 = 1.682$ Hz

> [!question]- Part 2. Find the nodal locations $s_{\text{node},1}$ and $s_{\text{node},2}$ in m (positive behind the CG, negative ahead of the CG).
> **Hint**
>
> From row 1, $\Theta/X = -(k_{11} - m\omega^2)/k_{12}$, and zero vertical deflection at distance $s$ behind the CG gives $s_{\text{node}} = -X/\Theta$.
>
> **Work**
>
> $\Theta^{(1)}/X^{(1)} = 0.1819\text{ rad/m} \implies s_{\text{node},1} = -5.498\text{ m}$; $\Theta^{(2)}/X^{(2)} = -6.0918\text{ rad/m} \implies s_{\text{node},2} = 0.164\text{ m}$.
>
> **Answer:** $s_node,1 = -5.498$ m; $s_node,2 = 0.1642$ m

### SM1P3

A reciprocating compressor of mass $m_1 = 200$ kg runs at $N = 1200$ rpm directly at resonance ($\omega_1 = \omega$) under a vertical harmonic unbalance force of amplitude $F_0 = 800$ N.

> [!question]- Part 1. Design an undamped Frahm absorber whose steady-state stroke does not exceed $X_2 = 5.5$ mm: find $k_2$ (kN/m), $m_2$ (kg), and the two split resonant speeds $N_1, N_2$ (rpm).
> **Hint**
>
> $\omega = 2\pi N/60$, $k_2 = F_0/X_2$, $m_2 = k_2/\omega^2$, $\mu = m_2/m_1$, and $(N_{1,2}/N)^2 = 1 + \mu/2 \mp \sqrt{\mu + \mu^2/4}$.
>
> **Work**
>
> $\omega = 125.66\text{ rad/s}$, $k_2 = 800/(5.5\times 10^{-3}) = 145.45\text{ kN/m}$, $m_2 = k_2/\omega^2 = 9.211\text{ kg}$ ($\mu = 0.0461$). Split speeds: $N_1 = 1,078.1\text{ rpm}$ and $N_2 = 1,335.7\text{ rpm}$.
>
> **Answer:** $k_2 = 145.45$ kN/m; $m_2 = 9.211$ kg; $N_1 = 1,078.1$ rpm; $N_2 = 1,335.7$ rpm

> [!question]- Part 2. If converted to variable-speed drive with the same absorber mass $m_2$, compute the Den Hartog optimal stiffness $k_{2,\text{opt}}$ (kN/m), damping $c_{2,\text{opt}}$ (N$\cdot$s/m), and capped peak magnification $|X_1/X_{\text{st}}|_{\max}$.
> **Hint**
>
> $f_{\text{opt}} = 1/(1+\mu)$, $\zeta_{\text{opt}} = \sqrt{3\mu/[8(1+\mu)^3]}$, $k_{2,\text{opt}} = m_2(f_{\text{opt}}\omega_1)^2$, $c_{2,\text{opt}} = 2\zeta_{\text{opt}}m_2\omega_1$, and $M_{\max} = \sqrt{1 + 2/\mu}$.
>
> **Work**
>
> $f_{\text{opt}} = 0.9560$, $\zeta_{\text{opt}} = 0.1228$, $k_{2,\text{opt}} = 132.93\text{ kN/m}$, $c_{2,\text{opt}} = 284.4\text{ N}\cdot\text{s/m}$, $|X_1/X_{\text{st}}|_{\max} = 6.67$.
>
> **Answer:** $k_2,opt = 132.93$ kN/m; $c_2,opt = 284.4$ N*s/m; $|X_1/X_st|_max = 6.665$

### SM1P4

An undamped three-spring 2-DOF system (wall-$k_1$-$m_1$-$k_2$-$m_2$-$k_3$-wall) has $m_1 = 2$ kg, $m_2 = 6$ kg, $k_1 = 30$ N/m, $k_2 = 20$ N/m, and $k_3 = 10$ N/m. Initial conditions are $x_1(0) = 0.20$ m, $x_2(0) = 0$, $\dot{x}_1(0) = 0$, and $\dot{x}_2(0) = 8.0$ m/s. Take positive first-mass components ($X_{11} > 0$, $X_{12} > 0$) when mass-normalizing.

> [!question]- Part 1. Find the two natural frequencies $\omega_1$ and $\omega_2$ in rad/s.
> **Hint**
>
> $[K] = \begin{bmatrix} k_1+k_2 & -k_2 \\ -k_2 & k_2+k_3 \end{bmatrix}$; solve $\det([K] - \omega^2[M]) = 0$.
>
> **Work**
>
> $k_{11} = 50$, $k_{22} = 30$ N/m. Characteristic roots give $\omega_1^2 = 3.4530$ and $\omega_2^2 = 26.5470\text{ rad}^2/\text{s}^2$, so $\omega_1 = 1.8582\text{ rad/s}$ and $\omega_2 = 5.1524\text{ rad/s}$.
>
> **Answer:** $omega_1 = 1.8582$ rad/s; $omega_2 = 5.1524$ rad/s

> [!question]- Part 2. Find the initial modal displacements $\eta_1(0), \eta_2(0)$ ($\text{m}\cdot\text{kg}^{1/2}$) and initial modal velocities $\dot{\eta}_1(0), \dot{\eta}_2(0)$ ($\text{m}\cdot\text{kg}^{1/2}/\text{s}$).
> **Hint**
>
> Normalize each mode so $\mathbf{X}^{(i)T}[M]\mathbf{X}^{(i)} = 1$, then compute $\boldsymbol{\eta}(0) = [X]^T[M]\mathbf{x}(0)$ and $\dot{\boldsymbol{\eta}}(0) = [X]^T[M]\dot{\mathbf{x}}(0)$.
>
> **Work**
>
> Mode ratios $r_1 = 2.1547$, $r_2 = -0.1547$ give $X_{11} = 0.18301$, $X_{21} = 0.39434$, $X_{12} = 0.68301$, $X_{22} = -0.10566\text{ kg}^{-1/2}$. Projecting onto $[M]$ yields $\eta_1(0) = 0.07321$, $\eta_2(0) = 0.27321$ and $\dot{\eta}_1(0) = 18.9282$, $\dot{\eta}_2(0) = -5.0718$.
>
> **Answer:** $eta_1(0) = 0.07321$ m*kg^(1/2); $eta_2(0) = 0.27321$ m*kg^(1/2); $etadot_1(0) = 18.9282$ m*kg^(1/2)/s; $etadot_2(0) = -5.0718$ m*kg^(1/2)/s

### SM1P5

A 3-story shear frame has equal floor masses $m_1 = m_2 = m_3 = 1200$ kg and equal interstory stiffnesses $k_1 = k_2 = k_3 = 2000$ kN/m (so the diagonal flexibility terms are $a_{11} = 1/k$, $a_{22} = 2/k$, $a_{33} = 3/k$). Its exact natural frequencies are $\omega_1 = 18.169$ rad/s, $\omega_2 = 50.908$ rad/s, and $\omega_3 = 73.564$ rad/s.

> [!question]- Part 1. Bracket $\omega_1$ using Dunkerley's lower bound $\omega_{1,D}$ (rad/s) and Rayleigh's upper bound $\omega_{1,R}$ (rad/s) with linear trial vector $\mathbf{u} = \{1, 2, 3\}^T$.
> **Hint**
>
> $1/\omega_{1,D}^2 = \sum m_i a_{ii} = 6m/k$; $\mathbf{u}^T[K]\mathbf{u} = 3k$ and $\mathbf{u}^T[M]\mathbf{u} = 14m$.
>
> **Work**
>
> $\omega_{1,D} = \sqrt{k/(6m)} = 16.67\text{ rad/s}$ and $\omega_{1,R} = \sqrt{3k/(14m)} = 18.90\text{ rad/s}$ (bracketing exact $\omega_1 = 18.169\text{ rad/s}$).
>
> **Answer:** $omega_1,D = 16.67$ rad/s; $omega_1,R = 18.90$ rad/s

> [!question]- Part 2. Find Rayleigh damping constants $\alpha$ ($\text{s}^{-1}$) and $\beta$ (ms) that assign $\zeta_1 = \zeta_2 = 4.50\%$ at $\omega_1$ and $\omega_2$, and compute the resulting $\zeta_3$ (%).
> **Hint**
>
> $\beta = \frac{2(\zeta_2\omega_2 - \zeta_1\omega_1)}{\omega_2^2 - \omega_1^2}$, $\alpha = 2\omega_1\zeta_1 - \beta\omega_1^2$, and $\zeta_3 = \frac{\alpha}{2\omega_3} + \frac{\beta\omega_3}{2}$.
>
> **Work**
>
> $\beta = 1.3029\text{ ms}$, $\alpha = 1.2051\text{ s}^{-1}$, giving $\zeta_3 = 5.61\%$.
>
> **Answer:** $alpha = 1.2051$ 1/s; $beta = 1.3029$ ms; $zeta_3 = 5.611$ %

### SM1P6

A uniform circular metal shaft of length $L = 4.00$ m has elastic modulus $E = 110$ GPa, shear modulus $G = 40$ GPa, and density $\rho = 7850$ kg/m$^3$.

> [!question]- Part 1. Compute the longitudinal wave speed $c_{\text{long}}$ and torsional wave speed $c_{\text{tors}}$ in m/s.
> **Hint**
>
> $c_{\text{long}} = \sqrt{E/\rho}$ and $c_{\text{tors}} = \sqrt{G/\rho}$ with $E, G$ in Pa.
>
> **Work**
>
> $c_{\text{long}} = \sqrt{(110\times 10^9)/7850} = 3,743.4\text{ m/s}$, $c_{\text{tors}} = \sqrt{(40\times 10^9)/7850} = 2,257.3\text{ m/s}$.
>
> **Answer:** $c_long = 3,743.4$ m/s; $c_tors = 2,257.3$ m/s

> [!question]- Part 2. For a fixed-free shaft, find the first two longitudinal frequencies $f_{1,\text{long}}, f_{2,\text{long}}$ and fundamental torsional frequency $f_{1,\text{tors}}$ (Hz), plus the free-free fundamental longitudinal frequency $f_{1,\text{free-free}}$ (Hz).
> **Hint**
>
> Fixed-free uses $f_n = (2n-1)c/(4L)$ (odd harmonics only); free-free elastic fundamental uses $f_1 = c/(2L)$.
>
> **Work**
>
> Fixed-free: $f_{1,\text{long}} = 3,743.4/(4\cdot4.00) = 234.0\text{ Hz}$, $f_{2,\text{long}} = 3f_1 = 701.9\text{ Hz}$, $f_{1,\text{tors}} = 2,257.3/(4\cdot4.00) = 141.1\text{ Hz}$. Free-free: $f_{1,\text{free-free}} = 3,743.4/(2\cdot4.00) = 467.9\text{ Hz}$.
>
> **Answer:** $f_1,long (fixed-free) = 234.0$ Hz; $f_2,long (fixed-free) = 701.9$ Hz; $f_1,tors (fixed-free) = 141.1$ Hz; $f_1,long (free-free) = 467.9$ Hz

### SM1P7

A uniform rectangular cantilever beam of length $L = 1.1$ m has width $b = 35$ mm and height $h = 22$ mm ($E = 210$ GPa, $\rho = 7850$ kg/m$^3$), vibrating transversely about its horizontal neutral axis ($I = bh^3/12$).

> [!question]- Part 1. Compute the first two exact Euler-Bernoulli bending natural frequencies $f_1$ and $f_2$ in Hz.
> **Hint**
>
> $f_n = \frac{(\beta_n L)^2}{2\pi}\sqrt{\frac{EI}{\rho A L^4}}$ with cantilever roots $\beta_1 L = 1.8751$ and $\beta_2 L = 4.6941$.
>
> **Work**
>
> $\sqrt{EI/(\rho A L^4)} = 27.147\text{ rad/s}$. Thus $f_1 = (1.8751)^2(27.147)/(2\pi) = 15.19\text{ Hz}$ and $f_2 = (4.6941)^2(27.147)/(2\pi) = 95.20\text{ Hz}$.
>
> **Answer:** $f_1 = 15.19$ Hz; $f_2 = 95.20$ Hz

> [!question]- Part 2. Estimate $f_{1,R}$ (Hz) using Rayleigh's quotient with the static uniform-load trial shape $W(\xi) = 6\xi^2 - 4\xi^3 + \xi^4$ (which yields $(\beta_{1,R} L)^2 = \sqrt{162/13} \approx 3.5301$).
> **Hint**
>
> $f_{1,R} = \frac{3.5301}{2\pi}\sqrt{\frac{EI}{\rho A L^4}}$ (an upper bound just $0.40\%$ above $f_1$).
>
> **Work**
>
> $f_{1,R} = \sqrt{162/13}\cdot(27.147)/(2\pi) = 15.25\text{ Hz}$.
>
> **Answer:** $f_1,R = 15.25$ Hz

### SM1P8

An induction motor running at $N = 2140$ rpm drives a single-stage spur gearbox (input pinion $Z_p = 28$ teeth, output gear $Z_g = 56$ teeth). The input shaft is supported by ball bearings with $N_b = 10$ balls, ball diameter $B_d = 14.0$ mm, pitch diameter $P_d = 62.0$ mm, and contact angle $\phi = 20^\circ$ (stationary outer race).

> [!question]- Part 1. Compute the input shaft speed $1\times$ ($f_r$) and the four bearing defect frequencies FTF, BPFO, BPFI, and BSF in Hz.
> **Hint**
>
> $f_r = N/60$, $\gamma = (B_d/P_d)\cos\phi$, $\text{FTF} = 0.5 f_r(1-\gamma)$, $\text{BPFO} = N_b\cdot\text{FTF}$, $\text{BPFI} = 0.5 N_b f_r(1+\gamma)$, $\text{BSF} = \frac{P_d}{2B_d}f_r(1-\gamma^2)$.
>
> **Work**
>
> $f_r = 35.67\text{ Hz}$, $\gamma = 0.21219$. $\text{FTF} = 14.05\text{ Hz}$, $\text{BPFO} = 140.49\text{ Hz}$, $\text{BPFI} = 216.17\text{ Hz}$, $\text{BSF} = 75.42\text{ Hz}$.
>
> **Answer:** $1X (f_r) = 35.67$ Hz; $FTF = 14.05$ Hz; $BPFO = 140.49$ Hz; $BPFI = 216.17$ Hz; $BSF = 75.42$ Hz

> [!question]- Part 2. Compute the gear mesh frequency (GMF) and the lower and upper first-order input-shaft sidebands ($\text{GMF} \mp 1\times$) in Hz.
> **Hint**
>
> $\text{GMF} = Z_p f_r$ and input-shaft sidebands sit at $\text{GMF} \pm f_r$.
>
> **Work**
>
> $\text{GMF} = (28)(35.67) = 998.67\text{ Hz}$; sidebands at $998.67 \mp 35.67 = 963.00\text{ Hz}$ and $1,034.33\text{ Hz}$.
>
> **Answer:** $GMF = 998.67$ Hz; $GMF - 1X = 963.00$ Hz; $GMF + 1X = 1,034.33$ Hz


## Terms

> [!question]- SM1T1. Unit impulse response function $h(t)$
> The displacement response of an initially resting SDOF system ($x_0 = 0, \dot{x}_0 = 0$) to a unit Dirac impulse $F(t) = \delta(t)$ applied at $t = 0$, acting as the kernel of Duhamel's convolution integral.

> [!question]- SM1T2. Dynamic Load Factor (DLF)
> The dimensionless ratio of peak transient dynamic displacement to static displacement under the pulse's peak force, $\text{DLF} = x_{\max}/(F_0/k)$; an undamped sudden step load gives $\text{DLF} = 2.0$.

> [!question]- SM1T3. Shock Response Spectrum (SRS)
> A plot of the peak SDOF oscillator response ($\text{DLF}$ or peak acceleration) against the pulse-duration ratio $t_d/T_n$; very short pulses ($t_d \ll T_n$) are impulse-controlled and depend only on total impulse $J = \int F\,dt$.

> [!question]- SM1T4. Static (elastic) coupling vs. dynamic (inertial) coupling
> Static coupling appears as off-diagonal stiffness entries ($k_{12} \neq 0$), while dynamic coupling appears as off-diagonal mass entries ($m_{12} \neq 0$); both depend on the chosen coordinate system rather than the hardware itself.

> [!question]- SM1T5. Principal (modal) coordinates
> Generalized coordinates $\boldsymbol{\eta}(t)$ that diagonalize both $[M]$ and $[K]$ simultaneously, eliminating both static and dynamic coupling so an $n$-DOF system splits into $n$ independent SDOF oscillators.

> [!question]- SM1T6. Beat phenomenon in a weakly coupled 2-DOF system
> Periodic complete energy transfer back and forth between two identical oscillators linked by a weak spring ($k_c \ll k$), occurring at the beat period $T_b = 2\pi/(\omega_2 - \omega_1)$ when both closely spaced normal modes are excited.

> [!question]- SM1T7. Anti-resonance and split-peak hazard (Frahm absorber)
> At $\omega = \omega_a = \sqrt{k_2/m_2}$, the absorber spring force cancels the external force so primary motion vanishes ($X_1 = 0$, anti-resonance), but adding the second DOF splits the original resonance into two new undamped peaks $\Omega_1 < \omega_1 < \Omega_2$.

> [!question]- SM1T8. Den Hartog fixed points ($P$ and $Q$)
> Two invariant points on the primary magnification curve $|X_1/X_{\text{st}}|$ through which all response curves pass regardless of absorber damping $c_2$; equalizing their heights defines the optimal Den Hartog tuning.

> [!question]- SM1T9. Passive, semi-active, and active vibration control
> Passive uses fixed springs, isolators, or TMDs (no power, unconditionally stable); semi-active uses low-power variable dampers like MR/ER fluids (dissipation only); active uses sensors, controllers, and actuators for broadband suppression (requires power and carries stability risk).

> [!question]- SM1T10. Rayleigh proportional damping vs. non-proportional damping
> Proportional damping $[C] = \alpha[M] + \beta[K]$ decouples cleanly in the undamped modal basis; non-proportional damping (such as a single discrete damper on one floor) leaves modal equations coupled and requires $2n$-dimensional state-space analysis.

> [!question]- SM1T11. Stodola-Vianello matrix iteration and Holzer's method
> Stodola-Vianello iterates a trial vector with $[D] = [a][M]$ to converge to the fundamental mode ($1/\omega_1^2$); Holzer's method marches disk-by-disk along an unrestrained torsional shaft at trial $\omega$ until the residual torque at the last disk vanishes.

> [!question]- SM1T12. ISO 20816-3 vibration severity zones and Nyquist-Shannon sampling criterion
> ISO 20816-3 grades broadband RMS velocity (10 to 1000 Hz) into Zone A (new), Zone B (unrestricted), Zone C (alert, schedule repair), and Zone D (danger, shut down); Nyquist requires $f_s > 2f_{\max}$ (industrial analyzers use $f_s \ge 2.56 f_{\max}$) to prevent aliasing.


## Theory check

> [!question]- SM1C1. A reciprocating pump runs at 600 rpm (10 Hz) while its pipe support has a fundamental natural frequency of 30 Hz. Can the pump excite resonance?
> Yes. A non-sinusoidal periodic pressure pulse decomposes via Fourier series into integer harmonics (10, 20, 30 Hz, ...), so its 3rd harmonic ($3\omega = 30\text{ Hz}$) matches $\omega_n$ ($r_3 = 1$) and excites resonance unless that harmonic coefficient is zero.

> [!question]- SM1C2. A crate of weight $W$ is released from rest just touching an undamped vertical spring platform. What is the maximum spring force developed?
> $2W$. Releasing $W$ suddenly from zero deflection is an undamped step load $F_0 = W$ with $\text{DLF} = 2.0$, giving $x_{\max} = 2W/k$ and $F_{\text{spring},\max} = kx_{\max} = 2W$.

> [!question]- SM1C3. In a 2-DOF vehicle chassis using CG bounce $x$ and pitch $\theta$, what physical condition eliminates static coupling completely?
> $k_1 l_1 = k_2 l_2$. When front and rear spring moments about the CG balance, $k_{12} = k_2 l_2 - k_1 l_1 = 0$ (and $m_{12} = 0$ at the CG), so bounce and pitch uncouple into pure principal coordinates.

> [!question]- SM1C4. Why does an undamped Frahm absorber fail on a variable-speed fan or compressor?
> It cancels vibration only at the single tuned speed $\omega_a$ while introducing two undamped split resonances $\Omega_1 < \omega_1 < \Omega_2$ inside the operating speed range; variable-speed machines require a Den Hartog damped absorber.

> [!question]- SM1C5. Are MDOF eigenvectors $\mathbf{X}^{(i)}$ and $\mathbf{X}^{(j)}$ generally orthogonal under the ordinary Euclidean dot product $\mathbf{X}^{(i)T}\mathbf{X}^{(j)} = 0$?
> No, unless $[M]$ is a scalar multiple of the identity matrix. Distinct MDOF mode shapes satisfy weighted orthogonality with respect to $[M]$ and $[K]$: $\mathbf{X}^{(i)T}[M]\mathbf{X}^{(j)} = 0$ and $\mathbf{X}^{(i)T}[K]\mathbf{X}^{(j)} = 0$.

> [!question]- SM1C6. In which direction do Dunkerley's formula and Rayleigh's quotient err relative to the exact fundamental frequency $\omega_1$?
> Dunkerley always underestimates $\omega_1$ (lower bound) because it drops positive higher-mode terms $1/\omega_2^2, 1/\omega_3^2, \dots$, while Rayleigh always overestimates $\omega_1$ (upper bound) because imposing a trial mode adds artificial constraint.

> [!question]- SM1C7. If you double the length $L$ of a uniform cantilever steel bar, by what factor do (a) its fundamental longitudinal frequency and (b) its fundamental transverse bending frequency change? Does cross-sectional area $A$ affect longitudinal frequency?
> (a) Longitudinal frequency scales as $1/L$, so doubling $L$ cuts it in half (factor $1/2$), and $A$ cancels out completely ($c = \sqrt{E/\rho}$). (b) Euler-Bernoulli bending frequency scales as $1/L^2$, so doubling $L$ cuts it to one-quarter (factor $1/4$).

> [!question]- SM1C8. How do the elastic natural frequencies of a fixed-free 1D bar differ from those of a fixed-fixed or free-free bar of the same length, and what is special about fixed-fixed vs. free-free Euler-Bernoulli beams?
> A fixed-free 1D bar has $f_1 = c/(4L)$ (half of $c/(2L)$) and carries only odd harmonics ($1, 3, 5, \dots$). Fixed-fixed and free-free Euler-Bernoulli beams share the exact same nonzero elastic roots ($\beta_1 L = 4.7300$), with free-free adding two zero-frequency rigid-body modes.

> [!question]- SM1C9. How do FFT spectra distinguish mass unbalance, shaft misalignment, mechanical looseness, and journal-bearing oil whirl?
> Unbalance gives a strong $1\times$ radial peak with $90^\circ$ H-to-V phase shift; misalignment gives $1\times, 2\times$ with high axial vibration ($\ge 50\%$ of radial) and $180^\circ$ phase shift across the coupling; looseness shows rich harmonics ($1\times$ to $8\times$) and half-orders; oil whirl gives a sub-synchronous peak at $0.42\times$ to $0.48\times$.

> [!question]- SM1C10. What are the four diagnostic failure stages of a rolling-element bearing, and what exact sum check verifies BPFO and BPFI?
> Stage 1: ultrasonic emission (20 to 60 kHz); Stage 2: bearing resonance ringing (500 to 2000 Hz, seen via envelope demodulation); Stage 3: discrete BPFO/BPFI/BSF peaks and harmonics in velocity FFT; Stage 4: raised broadband noise floor (imminent seizure). Always check $\text{BPFO} + \text{BPFI} = N_b f_r$.
