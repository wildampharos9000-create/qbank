---
type: drill-set
generated: drill_to_md
drill: vib-multi-dof-modal-analysis-tuned
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Vibration Engineering
semester: 3rd Year - 1st Semester
topic: "Multi-DOF Modal Analysis, Tuned Vibration Absorbers, and Machinery Fault Diagnostics"
companion: "[[Multi-DOF Modal Analysis, Tuned Vibration Absorbers, and Machinery Fault Diagnostics - Reviewer]]"
tags:
  - drill
---
# Multi-DOF Modal Analysis, Tuned Vibration Absorbers, and Machinery Fault Diagnostics - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Multi-DOF Modal Analysis, Tuned Vibration Absorbers, and Machinery Fault Diagnostics - Reviewer]].

## Formulas from memory

> [!question]- MD1F1. Matrix equation of motion for a damped MDOF system and the undamped generalized eigenvalue problem
> $$[M]\ddot{\mathbf{x}} + [C]\dot{\mathbf{x}} + [K]\mathbf{x} = \mathbf{F}(t), \qquad ([K] - \omega^2[M])\mathbf{X} = \mathbf{0}, \qquad \det([K] - \omega^2[M]) = 0$$ with $[M]$ in kg, $[C]$ in $\text{N}\cdot\text{s/m}$, $[K]$ in $\text{N/m}$, and $\omega$ in rad/s.

> [!question]- MD1F2. Lagrange's equations with Rayleigh's dissipation function $\mathcal{D}$ and quadratic forms for $T$, $V$, and $\mathcal{D}$
> $$\frac{d}{dt}\!\left(\frac{\partial T}{\partial \dot{q}_i}\right) - \frac{\partial T}{\partial q_i} + \frac{\partial \mathcal{D}}{\partial \dot{q}_i} + \frac{\partial V}{\partial q_i} = Q_i$$ with $T = \frac{1}{2}\dot{\mathbf{q}}^T[M]\dot{\mathbf{q}}$, $V = \frac{1}{2}\mathbf{q}^T[K]\mathbf{q}$, and $\mathcal{D} = \frac{1}{2}\dot{\mathbf{q}}^T[C]\dot{\mathbf{q}}$.

> [!question]- MD1F3. Modal orthogonality, $M$-orthonormal modal matrix $[P]$, and modal initial conditions $\mathbf{q}(0)$ and $\dot{\mathbf{q}}(0)$
> $$(\mathbf{X}^{(j)})^T[M]\mathbf{X}^{(i)} = 0, \quad \mathbf{P}^{(i)} = \frac{\mathbf{X}^{(i)}}{\sqrt{(\mathbf{X}^{(i)})^T[M]\mathbf{X}^{(i)}}}, \quad [P]^T[M][P] = [I], \quad [P]^T[K][P] = [\Lambda]$$ and $\mathbf{q}(0) = [P]^T[M]\mathbf{x}(0)$, $\dot{\mathbf{q}}(0) = [P]^T[M]\dot{\mathbf{x}}(0)$ with $\mathbf{x}(t) = [P]\mathbf{q}(t)$.

> [!question]- MD1F4. Natural frequencies and elastic mode-shape ratio of a free-free 2-rotor torsional shaft ($J_1, J_2, k_t$)
> $$\omega_1 = 0 \text{ (rigid-body mode)}, \qquad \omega_2 = \sqrt{k_t\!\left(\frac{1}{J_1} + \frac{1}{J_2}\right)}, \qquad \frac{\Theta_2}{\Theta_1} = -\frac{J_1}{J_2}$$ with $J_i$ in $\text{kg}\cdot\text{m}^2$ and $k_t$ in $\text{N}\cdot\text{m/rad}$.

> [!question]- MD1F5. Modal superposition formula for the MDOF receptance (FRF) matrix entry $H_{rs}(\omega)$
> $$H_{rs}(\omega) = \frac{\bar{X}_r}{F_{0s}} = \sum_{i=1}^{n} \frac{P_{ri} P_{si}}{(\omega_i^2 - \omega^2) + j(2\zeta_i\omega_i\omega)}$$ in $\text{m/N}$, where $r = s$ is a driving-point FRF and $r \neq s$ is a transfer FRF.

> [!question]- MD1F6. Rayleigh proportional damping matrix $[C]$, modal damping ratio $\zeta_i$, and minimum damping $\zeta_{\min}$
> $$[C] = \alpha[M] + \beta[K], \qquad \zeta_i = \frac{\alpha}{2\omega_i} + \frac{\beta\omega_i}{2}, \qquad \zeta_{\min} = \sqrt{\alpha\beta} \text{ at } \omega = \sqrt{\frac{\alpha}{\beta}}$$ with $\alpha$ in $\text{s}^{-1}$ and $\beta$ in s.

> [!question]- MD1F7. Holzer's torsional tabulation recurrence equations and the free-free shaft boundary condition
> $$T_i = T_{i-1} + J_i\omega^2\theta_i, \qquad \theta_{i+1} = \theta_i - \frac{T_i}{k_{ti}}$$ starting with $\theta_1 = 1\text{ rad}$ and $T_0 = 0$; for a free-free shaft, an exact natural frequency satisfies $T_n(\omega) = 0$.

> [!question]- MD1F8. Undamped Frahm dynamic vibration absorber tuning condition, steady-state stroke $|X_a|$, and minimum sizing formulas
> $$\omega_a = \sqrt{\frac{k_a}{m_a}} = \omega_{\text{op}}, \qquad X_a = -\frac{F_0}{k_a} = -\frac{\delta_{\text{st}}}{\mu}, \qquad k_{a,\min} = \frac{F_0}{|X_a|_{\max}}, \quad m_{a,\min} = \frac{k_{a,\min}}{\omega_{\text{op}}^2}$$ where $\mu = m_a/m_1$ and $\delta_{\text{st}} = F_0/k_1$.

> [!question]- MD1F9. Split-peak natural frequency ratios $\Omega_{1,2}/\omega_1$ for an undamped Frahm absorber tuned to $\omega_a = \omega_1$
> $$\left(\frac{\Omega_{1,2}}{\omega_1}\right)^2 = \left(1 + \frac{\mu}{2}\right) \mp \sqrt{\mu + \frac{\mu^2}{4}}$$ satisfying the identity $(\Omega_1/\omega_1)(\Omega_2/\omega_1) = 1$.

> [!question]- MD1F10. Den Hartog optimal damped absorber tuning ratio $f_{\text{opt}}$, optimal damping ratio $\zeta_{\text{opt}}$, damper $c_{a,\text{opt}}$, and peak amplification
> $$f_{\text{opt}} = \frac{1}{1+\mu}, \quad \zeta_{\text{opt}} = \sqrt{\frac{3\mu}{8(1+\mu)^3}}, \quad c_{a,\text{opt}} = 2\zeta_{\text{opt}}m_a\omega_1, \quad \left|\frac{X_1}{\delta_{\text{st}}}\right|_{\max} = \sqrt{1 + \frac{2}{\mu}}$$ (in absorber-referenced form, $\zeta_{a,\text{opt}} = \sqrt{3\mu/[8(1+\mu)]}$ with $c_{a,\text{opt}} = 2\zeta_{a,\text{opt}}m_a\omega_{a,\text{opt}}$).

> [!question]- MD1F11. Centrifugal pendulum vibration absorber (CPVA) natural frequency $\omega_p$ and geometric tuning condition for engine order $n$
> $$\omega_p = \Omega\sqrt{\frac{R}{L}}, \qquad \frac{R}{L} = n^2$$ where $\Omega$ is shaft speed (rad/s), $R$ is hinge radius (m), and $L$ is pendulum length (m).

> [!question]- MD1F12. FFT setup equations ($\Delta f, T, f_s, N$), harmonic velocity-displacement relations, and Parseval broadband RMS velocity
> $$\Delta f = \frac{F_{\max}}{N_{\text{lines}}} = \frac{1}{T}, \quad f_s = 2.56 F_{\max}, \quad N = 2.56 N_{\text{lines}}$$ and $v_{\text{pk}} = \omega x_{\text{pk}} = \frac{\omega}{2}x_{\text{pp}}$, $v_{\text{rms}} = \frac{v_{\text{pk}}}{\sqrt{2}}$, $v_{\text{rms,total}} = \sqrt{\sum v_{\text{rms},k}^2}$.

> [!question]- MD1F13. Gear mesh frequency (GMF), hunting tooth frequency ($f_{\text{HT}}$), and AC induction motor pole-pass frequency ($f_{pp}$)
> $$\text{GMF} = Z_1 f_{\text{in}} = Z_2 f_{\text{out}}, \qquad f_{\text{HT}} = \frac{\text{GMF}\cdot\gcd(Z_1, Z_2)}{Z_1 Z_2}, \qquad f_{pp} = p\,s\,f_L$$ where $s = (N_s - N)/N_s$ and $N_s = 120 f_L / p$.

> [!question]- MD1F14. Rolling-element bearing kinematic defect frequencies (FTF, BPFO, BPFI, BSF) and their exact sum identity
> $$\text{FTF} = \frac{f_r}{2}(1 - \gamma), \quad \text{BPFO} = n_b\,\text{FTF}, \quad \text{BPFI} = \frac{n_b f_r}{2}(1 + \gamma), \quad \text{BSF} = \frac{D_p f_r}{2 d_b}(1 - \gamma^2)$$ where $\gamma = \frac{d_b}{D_p}\cos\phi$; exact sum check: $\text{BPFO} + \text{BPFI} = n_b f_r$.


## Problems with fresh numbers

### MD1P1

A rigid compressor skid has mass $m = 1600$ kg and centroidal pitch inertia $J_G = 350$ $\text{kg}\cdot\text{m}^2$. It rests on a front isolator bank of stiffness $k_1 = 260$ kN/m at $\ell_1 = 0.60$ m ahead of the CG and a rear isolator bank of stiffness $k_2 = 180$ kN/m at $\ell_2 = 1.30$ m behind the CG (positive $x$ upward, positive $\theta$ lifting the rear end).

> [!question]- Part 1. Find the stiffness matrix entries $k_{xx}$ (kN/m), $k_{x\theta}$ (kN), and $k_{\theta\theta}$ ($\text{kN}\cdot\text{m/rad}$).
> **Hint**
>
> $k_{xx} = k_1 + k_2$, $k_{x\theta} = k_2\ell_2 - k_1\ell_1$, $k_{\theta\theta} = k_1\ell_1^2 + k_2\ell_2^2$.
>
> **Work**
>
> $k_{xx} = 260 + 180 = 440.0\text{ kN/m}$; $k_{x\theta} = (180)(1.30) - (260)(0.60) = 78.0\text{ kN}$; $k_{\theta\theta} = (260)(0.60)^2 + (180)(1.30)^2 = 397.8\text{ kN}\cdot\text{m/rad}$.
>
> **Answer:** $k_xx = 440.0$ kN/m; $k_xtheta = 78.00$ kN; $k_thetatheta = 397.8$ kN*m/rad

> [!question]- Part 2. Find the two natural frequencies $\omega_1$ and $\omega_2$ in rad/s.
> **Hint**
>
> Solve $\lambda^2 - (k_{xx}/m + k_{\theta\theta}/J_G)\lambda + (k_{xx}k_{\theta\theta} - k_{x\theta}^2)/(m J_G) = 0$ in SI units, then take $\omega = \sqrt{\lambda}$.
>
> **Work**
>
> $\lambda_1 = 262.57\text{ rad}^2/\text{s}^2 \Rightarrow \omega_1 = 16.20\text{ rad/s}$; $\lambda_2 = 1,149.00\text{ rad}^2/\text{s}^2 \Rightarrow \omega_2 = 33.90\text{ rad/s}$.
>
> **Answer:** $omega_1 = 16.20$ rad/s; $omega_2 = 33.90$ rad/s

> [!question]- Part 3. For Mode 1, find the pitch-to-bounce ratio $\Theta_1/X_1$ (rad/m) and the nodal point position $s_{\text{node},1} = -X_1/\Theta_1$ (m behind CG).
> **Hint**
>
> From row 1: $\Theta_1/X_1 = -(k_{xx} - m\omega_1^2)/k_{x\theta}$ (using N and m), and $s_{\text{node},1} = -X_1/\Theta_1$.
>
> **Work**
>
> $\Theta_1/X_1 = -(440.0\times 10^3 - 1600\cdot262.57)/(78.0\times 10^3) = -0.255\text{ rad/m}$; $s_{\text{node},1} = -1/(-0.255) = 3.92\text{ m}$.
>
> **Answer:** $Theta_1/X_1 = -0.2550$ rad/m; $s_node,1 = 3.922$ m

### MD1P2

Two masses $m_1 = 2.5$ kg and $m_2 = 6.5$ kg are connected in series between fixed walls by springs $k_1 = 24$ N/m (wall to $m_1$), $k_2 = 16$ N/m (between $m_1$ and $m_2$), and $k_3 = 4$ N/m ($m_2$ to wall). Initial conditions are $x_1(0) = 0.25$ m, $x_2(0) = 0$, $\dot{x}_1(0) = 0$, and $\dot{x}_2(0) = 5.0$ m/s.

> [!question]- Part 1. Find the two natural frequencies $\omega_1$ and $\omega_2$ in rad/s.
> **Hint**
>
> $K_{11} = k_1 + k_2$, $K_{22} = k_2 + k_3$, $K_{12} = -k_2$. Solve $\det([K] - \omega^2[M]) = 0$.
>
> **Work**
>
> $K_{11} = 40$, $K_{22} = 20$; $\omega_1^2 = 1.9552 \Rightarrow \omega_1 = 1.398\text{ rad/s}$; $\omega_2^2 = 17.1217 \Rightarrow \omega_2 = 4.138\text{ rad/s}$.
>
> **Answer:** $omega_1 = 1.398$ rad/s; $omega_2 = 4.138$ rad/s

> [!question]- Part 2. Find the Mode 1 amplitude ratio $r_1 = X_2^{(1)}/X_1^{(1)}$ and the first $M$-orthonormal mode vector entries $P_{11}$ and $P_{21}$ (in $\text{kg}^{-1/2}$, with $P_{11} > 0$).
> **Hint**
>
> $r_1 = (K_{11} - m_1\omega_1^2)/k_2$, generalized mass $M_1 = m_1 + m_2 r_1^2$, and $\mathbf{P}^{(1)} = \{1, r_1\}^T / \sqrt{M_1}$.
>
> **Work**
>
> $r_1 = (40 - 2.5\cdot1.9552)/16 = 2.1945$; $M_1 = 33.8027\text{ kg}$; $P_{11} = 0.1720$, $P_{21} = 0.3774\text{ kg}^{-1/2}$.
>
> **Answer:** $r_1 = 2.1945$; $P_11 = 0.1720$ kg^(-1/2); $P_21 = 0.3774$ kg^(-1/2)

> [!question]- Part 3. Using $\mathbf{q}(0) = [P]^T[M]\mathbf{x}(0)$ and $\dot{\mathbf{q}}(0) = [P]^T[M]\dot{\mathbf{x}}(0)$, find Mode 1 initial modal displacement $q_1(0)$ and initial modal velocity $\dot{q}_1(0)$.
> **Hint**
>
> $q_1(0) = P_{11} m_1 x_1(0)$ and $\dot{q}_1(0) = P_{21} m_2 \dot{x}_2(0)$ since $x_2(0) = 0$ and $\dot{x}_1(0) = 0$.
>
> **Work**
>
> $q_1(0) = (0.1720)(2.5)(0.25) = 0.1075\text{ kg}^{1/2}\cdot\text{m}$; $\dot{q}_1(0) = (0.3774)(6.5)(5.0) = 12.267\text{ kg}^{1/2}\cdot\text{m/s}$.
>
> **Answer:** $q_1(0) = 0.1075$ kg^(1/2)*m; $q_dot_1(0) = 12.267$ kg^(1/2)*m/s

### MD1P3

A 3-DOF compressor frame has natural frequencies $\omega_1 = 28$ rad/s, $\omega_2 = 80$ rad/s, and $\omega_3 = 130$ rad/s. You calibrate Rayleigh proportional damping $[C] = \alpha[M] + \beta[K]$ to assign $\zeta_1 = 4.0\%$ at $\omega_1$ and $\zeta_2 = 4.0\%$ at $\omega_2$.

> [!question]- Part 1. Find the Rayleigh damping constants $\alpha$ (in $\text{s}^{-1}$) and $\beta$ (in s).
> **Hint**
>
> $\beta = \frac{2(\zeta_2\omega_2 - \zeta_1\omega_1)}{\omega_2^2 - \omega_1^2}$ and $\alpha = 2\omega_1\zeta_1 - \beta\omega_1^2$.
>
> **Work**
>
> $\beta = \frac{2(0.040\cdot80 - 0.040\cdot28)}{80^2 - 28^2} = 0.00074\text{ s}$; $\alpha = 2(28)(0.040) - (0.00074)(28)^2 = 1.6593\text{ s}^{-1}$.
>
> **Answer:** $alpha = 1.659$ s^-1; $beta = 0.0007407$ s

> [!question]- Part 2. Find the resulting third-mode damping ratio $\zeta_3$ (in %) at $\omega_3$ and the minimum damping ratio $\zeta_{\min}$ (in %) along the Rayleigh curve.
> **Hint**
>
> $\zeta_3 = \frac{\alpha}{2\omega_3} + \frac{\beta\omega_3}{2}$ and $\zeta_{\min} = \sqrt{\alpha\beta}$.
>
> **Work**
>
> $\zeta_3 = \frac{1.6593}{2(130)} + \frac{(0.00074)(130)}{2} = 5.45\%$; $\zeta_{\min} = \sqrt{(1.6593)(0.00074)} = 3.51\%$.
>
> **Answer:** $zeta_3 = 5.453$ %; $zeta_min = 3.506$ %

### MD1P4

A symmetric free-free 3-rotor diesel-generator shaft has disk inertias $J_1 = J_3 = 2.0$ $\text{kg}\cdot\text{m}^2$ and center flywheel $J_2 = 4.5$ $\text{kg}\cdot\text{m}^2$, connected by two identical shaft segments of torsional stiffness $k_{t1} = k_{t2} = 4000$ $\text{N}\cdot\text{m/rad}$. You run a Holzer tabulation starting with $\theta_1 = +1.000$ rad at trial frequency $\omega = 47.4$ rad/s.

> [!question]- Part 1. Compute the disk-2 twist amplitude $\theta_2$ (rad) and the cumulative shaft torque $T_2$ ($\text{N}\cdot\text{m}$) after disk 2.
> **Hint**
>
> $T_1 = J_1\omega^2(1)$, $\theta_2 = 1 - T_1/k_{t1}$, and $T_2 = T_1 + J_2\omega^2\theta_2$.
>
> **Work**
>
> $T_1 = (2.0)(47.4)^2 = 4,493.5\text{ N}\cdot\text{m}$; $\theta_2 = 1 - 4,493.5/4000 = -0.1234\text{ rad}$; $T_2 = 4,493.5 + (4.5)(47.4)^2(-0.1234) = 3,246.1\text{ N}\cdot\text{m}$.
>
> **Answer:** $theta_2 = -0.1234$ rad; $T_2 = 3,246.1$ N*m

> [!question]- Part 2. Compute the disk-3 twist amplitude $\theta_3$ (rad) and the final residual torque $T_3$ ($\text{N}\cdot\text{m}$), plus the exact first elastic natural frequency $\omega_{\text{exact}}$ (rad/s) where $\theta_2 = 0$ and $T_3 = 0$.
> **Hint**
>
> $\theta_3 = \theta_2 - T_2/k_{t2}$, $T_3 = T_2 + J_3\omega^2\theta_3$; for a symmetric 3-disk shaft, the first elastic mode has a node at disk 2, giving $\omega_{\text{exact}} = \sqrt{k_t/J_1}$.
>
> **Work**
>
> $\theta_3 = -0.1234 - 3,246.1/4000 = -0.9349\text{ rad}$; $T_3 = 3,246.1 + (2.0)(47.4)^2(-0.9349) = -954.9\text{ N}\cdot\text{m}$; $\omega_{\text{exact}} = \sqrt{4000/2.0} = 44.72\text{ rad/s}$.
>
> **Answer:** $theta_3 = -0.9349$ rad; $T_3 = -954.9$ N*m; $omega_exact = 44.72$ rad/s

### MD1P5

A constant-speed reciprocating compressor of effective mass $m_1 = 350$ kg runs at $N = 2400$ rpm, coinciding with its vertical support natural frequency ($\omega_1 = \omega_{\text{op}}$). The harmonic shaking force amplitude is $F_0 = 1300$ N. You add an undamped Frahm dynamic vibration absorber with mass ratio $\mu = 0.09$ tuned to $\omega_a = \omega_{\text{op}}$.

> [!question]- Part 1. Find the absorber mass $m_a$ (kg) and required spring stiffness $k_a$ (kN/m).
> **Hint**
>
> $m_a = \mu m_1$, $\omega_{\text{op}} = 2\pi N/60$, and $k_a = m_a\omega_{\text{op}}^2$.
>
> **Work**
>
> $\omega_{\text{op}} = 2\pi(2400)/60 = 251.33\text{ rad/s}$; $m_a = (0.09)(350) = 31.5\text{ kg}$; $k_a = (31.5)(251.33)^2/1000 = 1,989.7\text{ kN/m}$.
>
> **Answer:** $m_a = 31.50$ kg; $k_a = 1,989.7$ kN/m

> [!question]- Part 2. Find the steady-state absorber amplitude $|X_a|$ (mm) and minimum peak-to-peak spring clearance $2|X_a|$ (mm).
> **Hint**
>
> At exact tuning ($\omega = \omega_a$), $X_1 = 0$ and $|X_a| = F_0 / k_a$.
>
> **Work**
>
> $|X_a| = 1300 / (1,989.7\times 10^3) = 0.653\text{ mm}$; peak-to-peak travel $= 2(0.653) = 1.307\text{ mm}$.
>
> **Answer:** $|X_a| = 0.6534$ mm; $2|X_a| = 1.307$ mm

> [!question]- Part 3. Find the two new split resonant speeds $N_1$ and $N_2$ in rpm.
> **Hint**
>
> $r_{1,2}^2 = (1 + \mu/2) \mp \sqrt{\mu + \mu^2/4}$, then $N_{1,2} = r_{1,2} N$.
>
> **Work**
>
> $r_1 = 0.8612 \Rightarrow N_1 = 2,066.8\text{ rpm}$; $r_2 = 1.1612 \Rightarrow N_2 = 2,786.8\text{ rpm}$.
>
> **Answer:** $N_1 = 2,066.8$ rpm; $N_2 = 2,786.8$ rpm

### MD1P6

A variable-speed compressor skid of mass $m_1 = 500$ kg has undamped vertical natural frequency $f_1 = 18$ Hz and is excited by a constant-amplitude harmonic force $F_0 = 1600$ N across its operating speed sweep. You design an optimally tuned Den Hartog damped absorber with mass ratio $\mu = 0.08$ ($m_a = 40.0$ kg).

> [!question]- Part 1. Find the optimal absorber natural frequency $f_{a,\text{opt}}$ (Hz) and optimal spring stiffness $k_{a,\text{opt}}$ (kN/m).
> **Hint**
>
> $f_{\text{opt}} = 1/(1+\mu)$, $f_{a,\text{opt}} = f_{\text{opt}} f_1$, and $k_{a,\text{opt}} = m_a (2\pi f_{a,\text{opt}})^2$.
>
> **Work**
>
> $f_{\text{opt}} = 1/(1+0.08) = 0.9259$; $f_{a,\text{opt}} = 16.67\text{ Hz}$; $k_{a,\text{opt}} = (40.0)(104.72)^2/1000 = 438.6\text{ kN/m}$.
>
> **Answer:** $f_a,opt = 16.67$ Hz; $k_a,opt = 438.6$ kN/m

> [!question]- Part 2. Using Den Hartog's primary-referenced convention ($\zeta = c_a/(2 m_a \omega_1)$), find $\zeta_{\text{opt}}$ and the viscous damping coefficient $c_{a,\text{opt}}$ ($\text{N}\cdot\text{s/m}$).
> **Hint**
>
> $\zeta_{\text{opt}} = \sqrt{3\mu/[8(1+\mu)^3]}$ and $c_{a,\text{opt}} = 2\zeta_{\text{opt}} m_a \omega_1$.
>
> **Work**
>
> $\zeta_{\text{opt}} = \sqrt{3(0.08)/[8(1+0.08)^3]} = 0.1543$; $c_{a,\text{opt}} = 2(0.1543)(40.0)(113.10) = 1,396.3\text{ N}\cdot\text{s/m}$.
>
> **Answer:** $zeta_opt = 0.1543$; $c_a,opt = 1,396.3$ N*s/m

> [!question]- Part 3. Find the worst-case primary mass displacement amplitude $X_{1,\max}$ (mm) at the Den Hartog fixed points.
> **Hint**
>
> $\delta_{\text{st}} = F_0 / (m_1\omega_1^2)$ and $X_{1,\max} = \delta_{\text{st}}\sqrt{1 + 2/\mu}$.
>
> **Work**
>
> $\delta_{\text{st}} = 0.2502\text{ mm}$, $|X_1/\delta_{\text{st}}|_{P,Q} = \sqrt{1 + 2/0.08} = 5.099$; $X_{1,\max} = 1.276\text{ mm}$.
>
> **Answer:** $X_1,max = 1.276$ mm

### MD1P7

A horizontal centrifugal pump runs at $N = 3480$ rpm. An FFT analyzer is set to $F_{\max} = 1500$ Hz and $N_{\text{lines}} = 400$ spectral lines (using the industrial $2.56$ anti-aliasing factor). The bearing-housing velocity spectrum shows three dominant zero-to-peak lines: $1\times$ at $2.40$ mm/s pk, $2\times$ at $0.80$ mm/s pk, and vane-pass at $1.80$ mm/s pk (all other bins negligible).

> [!question]- Part 1. Find the frequency resolution $\Delta f$ (Hz), capture time $T$ (s), and sampling rate $f_s$ (Hz).
> **Hint**
>
> $\Delta f = F_{\max}/N_{\text{lines}}$, $T = 1/\Delta f$, and $f_s = 2.56 F_{\max}$.
>
> **Work**
>
> $\Delta f = 1500/400 = 3.750\text{ Hz}$; $T = 1/3.750 = 0.27\text{ s}$; $f_s = 2.56(1500) = 3,840.0\text{ Hz}$.
>
> **Answer:** $Delta f = 3.750$ Hz; $T = 0.2667$ s; $f_s = 3,840.0$ Hz

> [!question]- Part 2. Find the overall broadband RMS velocity $v_{\text{rms}}$ (mm/s) for ISO 20816-3 grading and the $1\times$ peak-to-peak displacement $x_{\text{pp}}$ ($\mu\text{m}$).
> **Hint**
>
> $v_{\text{rms}} = \sqrt{\frac{1}{2}(v_{\text{pk},1}^2 + v_{\text{pk},2}^2 + v_{\text{pk},3}^2)}$ and $x_{\text{pp}} = \frac{2 v_{\text{pk},1\times}}{\omega_{1\times}}\times 1000$ (with $v$ in mm/s giving $\mu\text{m}$).
>
> **Work**
>
> $v_{\text{rms}} = \sqrt{(2.40^2 + 0.80^2 + 1.80^2)/2} = 2.20\text{ mm/s}$; $\omega_{1\times} = 2\pi(3480/60) = 364.42\text{ rad/s} \Rightarrow x_{\text{pp}} = 2(2.40/364.42)(1000) = 13.2\,\mu\text{m}$.
>
> **Answer:** $v_rms = 2.195$ mm/s; $x_pp = 13.17$ um

### MD1P8

A 4-pole, $60$ Hz AC induction motor ($N_s = 1800$ rpm) drives a single-stage spur gearbox (coprime tooth counts $Z_1 = 31$ on input pinion, $Z_2 = 61$ on output gear) at measured input speed $N_{\text{in}} = 1783$ rpm. The input pinion rides on a deep-groove ball bearing ($n_b = 8$ balls, $d_b = 20.64$ mm, $D_p = 72.0$ mm, contact angle $\phi = 0^\circ$, stationary outer race).

> [!question]- Part 1. Find the motor pole-pass frequency $f_{pp}$ (Hz), gear mesh frequency $\text{GMF}$ (Hz), and output shaft frequency $f_{\text{out}}$ (Hz).
> **Hint**
>
> $f_{\text{in}} = N_{\text{in}}/60$, $s = (1800 - N_{\text{in}})/1800$, $f_{pp} = p s f_L$, $\text{GMF} = Z_1 f_{\text{in}}$, and $f_{\text{out}} = f_{\text{in}} Z_1 / Z_2$.
>
> **Work**
>
> $f_{\text{in}} = 29.717\text{ Hz}$, $s = 0.00944$, $f_{pp} = 4(0.00944)(60) = 2.27\text{ Hz}$; $\text{GMF} = (31)(29.717) = 921.22\text{ Hz}$; $f_{\text{out}} = 29.717(31/61) = 15.10\text{ Hz}$.
>
> **Answer:** $f_pp = 2.267$ Hz; $GMF = 921.22$ Hz; $f_out = 15.10$ Hz

> [!question]- Part 2. Find the bearing outer-race defect frequency $\text{BPFO}$ (Hz), inner-race defect frequency $\text{BPFI}$ (Hz), and ball spin frequency $\text{BSF}$ (Hz).
> **Hint**
>
> $\gamma = d_b/D_p$; $\text{BPFO} = \frac{n_b f_{\text{in}}}{2}(1-\gamma)$, $\text{BPFI} = \frac{n_b f_{\text{in}}}{2}(1+\gamma)$, $\text{BSF} = \frac{D_p f_{\text{in}}}{2 d_b}(1-\gamma^2)$.
>
> **Work**
>
> $\gamma = 20.64/72.0 = 0.28667$; $\text{BPFO} = 84.79\text{ Hz}$, $\text{BPFI} = 152.94\text{ Hz}$, $\text{BSF} = 47.57\text{ Hz}$. (Check: $\text{BPFO} + \text{BPFI} = n_b f_{\text{in}}$.)
>
> **Answer:** $BPFO = 84.79$ Hz; $BPFI = 152.94$ Hz; $BSF = 47.57$ Hz


## Terms

> [!question]- MD1T1. Stiffness influence coefficient $k_{ij}$ vs. flexibility influence coefficient $a_{ij}$
> $k_{ij}$ is the static force required at station $i$ to hold a unit displacement $x_j = 1$ with all other coordinates locked; $a_{ij}$ is the static deflection at station $i$ caused by a unit force $F_j = 1$ with all other forces zero. When $[K]$ is nonsingular, $[A] = [K]^{-1}$.

> [!question]- MD1T2. Static (elastic) coupling vs. dynamic (inertial) coupling
> Static coupling appears as off-diagonal entries in $[K]$ ($k_{ij} \neq 0$) with diagonal $[M]$, meaning a static force along one coordinate deflects another; dynamic coupling appears as off-diagonal entries in $[M]$ ($m_{ij} \neq 0$) with diagonal $[K]$, meaning acceleration along one coordinate induces inertia along another.

> [!question]- MD1T3. Principal (modal) coordinates $q_i(t)$
> Coordinates obtained via $\mathbf{x}(t) = [P]\mathbf{q}(t)$ in which both $[M]$ and $[K]$ are strictly diagonal, decoupling an $n$-DOF undamped system into $n$ independent SDOF oscillators.

> [!question]- MD1T4. Semidefinite (unrestrained) MDOF system
> An unanchored system (such as a free-free torsional rotor shaft or coupled rail cars) with a singular stiffness matrix ($\det[K] = 0$), yielding at least one zero natural frequency $\omega_1 = 0$ corresponding to a rigid-body mode.

> [!question]- MD1T5. Driving-point FRF vs. transfer (cross-point) FRF
> A driving-point FRF $H_{rr}(\omega)$ places the force and sensor at the same station and strictly alternates resonances and antiresonances; a transfer FRF $H_{rs}(\omega)$ ($r \neq s$) separates force and sensor and can skip antiresonances whenever a nodal point lies between them.

> [!question]- MD1T6. Rayleigh (proportional) damping vs. general viscous damping
> Rayleigh damping sets $[C] = \alpha[M] + \beta[K]$ so the undamped modal matrix $[P]$ diagonalizes $[C]$ directly; general non-proportional viscous damping ($[C][M]^{-1}[K] \neq [K][M]^{-1}[C]$) requires a $2n$ state-space (Duncan) formulation yielding complex eigenvalues and complex mode shapes.

> [!question]- MD1T7. Undamped Frahm dynamic vibration absorber (DVA)
> An auxiliary undamped mass-spring unit ($m_a, k_a$) bolted to a constant-speed machine and tuned to $\omega_a = \omega_{\text{op}}$ so its spring exerts an equal and opposite counter-force $-F_0\cos(\omega t)$, holding primary motion $X_1 = 0$ while creating two split resonant peaks $\Omega_1 < \omega_1 < \Omega_2$.

> [!question]- MD1T8. Den Hartog fixed points $P$ and $Q$
> Two frequencies $g_P$ and $g_Q$ on the primary mass FRF $|X_1/\delta_{\text{st}}|$ through which every damped absorber curve passes identically for all damping ratios from $\zeta = 0$ to $\zeta = \infty$; optimal tuning $f_{\text{opt}} = 1/(1+\mu)$ levels both points to height $\sqrt{1 + 2/\mu}$.

> [!question]- MD1T9. Centrifugal pendulum vibration absorber (CPVA)
> A pendulum of length $L$ hinged at radius $R$ on a rotating crankweb or flywheel whose centrifugal restoring field gives $\omega_p = \Omega\sqrt{R/L}$, canceling a fixed torsional engine order $n = \sqrt{R/L}$ across all shaft speeds.

> [!question]- MD1T10. Eddy-current proximity probe, velocity pickup, and piezoelectric accelerometer (IEPE)
> Proximity probes measure non-contact relative shaft displacement ($0\text{ to }10\text{ kHz}$, journal-bearing orbits); velocity pickups measure casing RMS velocity ($10\text{ to }1000\text{ Hz}$, ISO severity); IEPE accelerometers measure casing acceleration ($1\text{ Hz}$ to $15\text{ kHz}+$, gearboxes and rolling bearings).

> [!question]- MD1T11. Aliasing and spectral leakage in FFT analysis
> Aliasing occurs when high-frequency energy above $f_s/2$ folds back into the spectrum as a false low-frequency peak (prevented by anti-aliasing filters and $f_s = 2.56 F_{\max}$); spectral leakage smears energy into adjacent bins when a sinusoid is non-periodic inside capture window $T$ (suppressed using a Hanning window).

> [!question]- MD1T12. ISO 20816-3:2022 vibration severity zones (Zones A, B, C, and D)
> Broadband casing RMS velocity ($10\text{ to }1000\text{ Hz}$) classification for industrial machines $> 15\text{ kW}$: Zone A (newly commissioned), Zone B (unrestricted long-term operation), Zone C (restricted operation; plan repair), and Zone D (damage imminent; shut down).


## Theory check

> [!question]- MD1C1. Why does a free-free 2-rotor torsional shaft have $\omega_1 = 0$, and how do the two disks move in its elastic mode $\omega_2$?
> Because neither end is fixed to ground, $[K]$ is singular ($\det[K] = 0$), giving a rigid-body spin mode $\omega_1 = 0$ with $\{1, 1\}^T$ (zero twist). In the elastic mode $\omega_2$, the two disks twist in opposite directions with $J_1\Theta_1 + J_2\Theta_2 = 0$ ($\Theta_2/\Theta_1 = -J_1/J_2$), creating a stationary node between them.

> [!question]- MD1C2. Why are two distinct normal mode shapes $\mathbf{X}^{(1)}$ and $\mathbf{X}^{(2)}$ generally not geometrically perpendicular ($\mathbf{X}^{(1)}\cdot\mathbf{X}^{(2)} \neq 0$)?
> Normal modes are weighted-orthogonal through the mass and stiffness matrices, satisfying $(\mathbf{X}^{(1)})^T[M]\mathbf{X}^{(2)} = 0$ and $(\mathbf{X}^{(1)})^T[K]\mathbf{X}^{(2)} = 0$; ordinary geometric orthogonality holds only when $[M]$ is a scalar multiple of the identity matrix $[I]$.

> [!question]- MD1C3. What happens if a harmonic external force is applied directly at a nodal point of mode $k$?
> Because the mode shape entry at the node is zero ($P_{jk} = 0$), the modal generalized force $Q_k(t) = (\mathbf{P}^{(k)})^T\mathbf{F}(t)$ vanishes identically, so mode $k$ cannot be excited even when the forcing frequency matches $\omega_k$.

> [!question]- MD1C4. Why does a driving-point FRF $H_{rr}(\omega)$ always show an antiresonance valley between consecutive modes, whereas a transfer FRF $H_{rs}(\omega)$ can skip it?
> In $H_{rr}(\omega)$, every modal numerator $P_{ri}^2 \ge 0$ is positive, so the real parts of adjacent modes have opposite signs between $\omega_i$ and $\omega_{i+1}$ and must cancel to zero; in $H_{rs}(\omega)$, $P_{ri} P_{si}$ can flip sign across a node so adjacent modes add instead of canceling.

> [!question]- MD1C5. Why does Stodola-Vianello matrix iteration with the dynamical matrix $[D] = [A][M]$ converge to the fundamental mode $\omega_1$?
> Rewriting $[K]\mathbf{X} = \omega^2[M]\mathbf{X}$ as $[D]\mathbf{X} = (1/\omega^2)\mathbf{X}$ makes the lowest natural frequency $\omega_1$ correspond to the largest eigenvalue $1/\omega_1^2$, which dominates repeated matrix multiplications $\mathbf{X}_{k+1} = [D]\mathbf{X}_k$.

> [!question]- MD1C6. Why is an undamped Frahm absorber limited to constant-speed machines, and why is a Den Hartog damped absorber detuned below $\omega_1$ ($f_{\text{opt}} = 1/(1+\mu) < 1$)?
> A Frahm absorber creates two undamped split peaks $\Omega_1 < \omega_1 < \Omega_2$, so speed drifts beyond roughly $\pm 5\%$ to $\pm 10\%$ hit resonance. In a Den Hartog absorber, infinite damping locks $m_a$ onto $m_1$ and lowers the resonance to $\omega_1/\sqrt{1+\mu}$; detuning to $f_{\text{opt}} = 1/(1+\mu)$ balances fixed points $P$ and $Q$ at the same minimum height.

> [!question]- MD1C7. How do you distinguish an AC motor electrical fault at $2f_L$ ($120\text{ Hz}$) from mechanical misalignment at $2\times$ ($\approx 119\text{ Hz}$) on a 2-pole induction motor?
> Run a power-off coast-down test: an electrical $2f_L$ peak vanishes instantaneously the moment the breaker opens, whereas a mechanical $2\times$ peak decays gradually as the rotor coasts down. (High-resolution FFT with $\Delta f \le 0.3\text{ Hz}$ also separates the two lines and reveals $\pm f_{pp}$ sidebands.)

> [!question]- MD1C8. How do FFT peaks and phase separate mass unbalance, angular misalignment, parallel misalignment, and mechanical looseness?
> Unbalance gives pure radial $1\times$ ($90^\circ$ H-to-V phase shift, scales as $N^2$); angular misalignment gives high axial $1\times, 2\times$ ($180^\circ$ axial phase across coupling); parallel misalignment gives dominant radial $2\times$ ($180^\circ$ radial phase across coupling); looseness produces a long harmonic comb ($1\times$ to $10\times$) with $0.5\times, 1.5\times$ sub-harmonics and erratic phase.

> [!question]- MD1C9. What distinguishes oil whirl from oil whip in a fluid-film journal bearing?
> Oil whirl is a sub-synchronous forward-precessing instability at $0.42\times$ to $0.48\times$ that tracks shaft speed as rpm rises; once shaft speed exceeds twice the first critical speed ($N > 2 N_{cr,1}$), the instability locks onto $\omega_{cr,1}$ and grows violently as destructive oil whip.

> [!question]- MD1C10. How do sidebands separate outer-race (BPFO) from inner-race (BPFI) bearing defects, and why do discrete peaks drop in Stage 4 bearing failure?
> A stationary outer-race defect (BPFO) stays fixed in the load zone and shows clean harmonics without $1\times$ sidebands, while a rotating inner-race defect (BPFI) sweeps through the load zone every revolution and produces $\pm 1\times$ sidebands. In Stage 4, severe raceway flaking replaces crisp periodic impacts with broadband random noise (a raised haystack floor) while overall vibration and temperature spike.
