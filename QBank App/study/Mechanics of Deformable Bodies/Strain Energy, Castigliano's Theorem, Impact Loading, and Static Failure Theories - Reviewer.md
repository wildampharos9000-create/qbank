---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Mechanics of Deformable Bodies
topic: "Columns & combined loading"
drill: def-strain-energy-castigliano-s-theorem
board-subject: MD
tags:
  - mechanics-of-deformable-bodies
  - reviewer
  - strain-energy
  - castigliano
  - impact-loading
  - failure-theories
---

# Strain Energy, Castigliano's Theorem, Impact Loading, and Static Failure Theories - Reviewer

> [!abstract] What this lesson asks for
> - Compute elastic strain energy density ($u$, $u_v$, $u_d$) and axial, torsional, bending, and shear strain energy.
> - Find deflections of trusses, beams, shafts, and 3D cranks by Castigliano's second theorem and dummy loads.
> - Solve statically indeterminate reactions by the theorem of least work.
> - Compute peak impact deflection, stress, and amplification factor ($n$) for drop, horizontal, and torsional shock.
> - Find static factors of safety using ductile (Tresca, von Mises, Haigh, St. Venant) and brittle (Rankine, BCM, Modified Mohr) failure theories.

Full treatment, derivations, and worked steps: [[Strain Energy, Castigliano's Theorem, Impact Loading, and Static Failure Theories]].

## 1. Terms

- **Elastic strain energy ($U$):** Recoverable internal work stored in a linear-elastic body loaded slowly from zero.
- **Modulus of resilience ($u_r$):** Maximum elastic strain energy per unit volume without permanent set, $S_y^2/(2E)$.
- **Modulus of toughness ($u_t$):** Total strain energy per unit volume absorbed up to fracture.
- **Volumetric ($u_v$) and distortional ($u_d$) energy density:** Hydrostatic volume-change energy driven by mean stress $\sigma_m = \frac{1}{3}(\sigma_1+\sigma_2+\sigma_3)$, plus deviatoric shape-change energy driven by stress differences. Ductile yielding depends only on $u_d$.
- **Shear form factor ($\kappa$):** Section factor for transverse shear energy: $6/5$ (solid rectangle), $10/9$ (solid circle), $2.0$ (thin tube), $A/A_{\text{web}}$ (I-beam).
- **Castigliano's second theorem:** For linear-elastic, small-deflection structures on rigid supports at constant temperature, $\Delta_i = \partial U/\partial P_i$ and $\theta_j = \partial U/\partial M_j$ (in radians).
- **Dummy load ($Q$) or couple ($M_0$):** Symbolic load applied where no real load exists, then set to zero immediately after differentiating.
- **Theorem of least work:** True redundant reactions $R_j$ at unyielding supports minimize total strain energy: $\partial U/\partial R_j = 0$.
- **Impact amplification factor ($n$):** Ratio of maximum dynamic deflection, stress, or force to static values under $W = mg$.
- **Reduced-shank principle:** Turning a shock-loaded bolt shank down to the thread root diameter equalizes stress along its length and raises impact energy capacity.
- **Ductile vs. brittle failure:** Ductile metals ($\varepsilon_f \ge 5\%$) yield in shear and resist hydrostatic pressure; brittle materials ($\varepsilon_f < 5\%$, such as gray cast iron) fracture with $S_{uc} > S_{ut}$.

![[se-01-strain-energy-density-split.webp|420]]
*Figure 1. Uniaxial resilience vs. toughness and 3D volumetric-distortional energy split.*

## 2. Formulas

### Strain energy and 3D split

With $\sigma$ and $E$ in $\text{MPa}$, $u$ is directly in $\text{MJ/m}^3$ ($1\text{ MPa} = 1\text{ MJ/m}^3 = 1{,}000\text{ kJ/m}^3$).

$$u = \frac{\sigma^2}{2E}, \qquad u_{\text{shear}} = \frac{\tau^2}{2G}, \qquad u_r = \frac{S_y^2}{2E}$$

$$u = \frac{1}{2E}\left[\sigma_1^2+\sigma_2^2+\sigma_3^2-2\nu(\sigma_1\sigma_2+\sigma_2\sigma_3+\sigma_3\sigma_1)\right] = u_v+u_d$$

$$u_v = \frac{1-2\nu}{6E}(\sigma_1+\sigma_2+\sigma_3)^2, \qquad u_d = \frac{1+\nu}{3E}\sigma_{\text{vm}}^2$$

$$U = \int_0^L\frac{N^2}{2AE}dx + \int_0^L\frac{T^2}{2GJ}dx + \int_0^L\frac{M^2}{2EI}dx + \int_0^L\frac{\kappa V^2}{2GA}dx$$

### Castigliano's second theorem and least work

$$\Delta_i = \sum\frac{NL}{AE}\frac{\partial N}{\partial P_i} + \int_0^L\frac{M}{EI}\frac{\partial M}{\partial P_i}dx + \int_0^L\frac{T}{GJ}\frac{\partial T}{\partial P_i}dx + \int_0^L\frac{\kappa V}{GA}\frac{\partial V}{\partial P_i}dx$$

- Rigid redundant support: $\partial U/\partial R_j = 0$ (or $\pm\delta_s$ for known settlement).
- Close-coiled helical spring ($C = D/d$, $n_c$ active coils): $\delta = \frac{8PD^3n_c}{Gd^4}\left(1+\frac{1}{2C^2}\right)$.

![[se-02-castigliano-truss-frame.webp|420]]
*Figure 2. Pin-jointed truss with dummy load $Q$ and 3D bent cantilever crank.*

### Impact loading

$$n = \frac{\Delta_{\max}}{\Delta_{\text{st}}} = \frac{\sigma_{\max}}{\sigma_{\text{st}}} = \frac{F_{\text{dyn}}}{W} = 1+\sqrt{1+\frac{2h}{\Delta_{\text{st}}}}$$

- Suddenly applied ($h=0$): $n=2$, $\Delta_{\max}=2\Delta_{\text{st}}$, $\sigma_{\max}=2\sigma_{\text{st}}$.
- Horizontal impact at velocity $v$: $\Delta_{\max}=v\sqrt{m/k}$, $n=\sqrt{v^2/(g\Delta_{\text{st}})}$.
- Uniform axial bar under energy $U_0$: $\sigma_{\max}=\sqrt{2EU_0/V}$ ($V=AL$).
- Series cushion spring: $\Delta_{\text{st,total}} = \Delta_{\text{st,member}} + \Delta_{\text{st,spring}}$.
- Torsional flywheel stop ($\omega = 2\pi N/60$, solid circular shaft):

$$\frac{1}{2}I_m\omega^2 = \frac{T_{\max}^2L}{2GJ} = \frac{\tau_{\max}^2}{4G}V_{\text{solid}}, \qquad T_{\max} = \sqrt{\frac{2GJ\cdot\text{KE}}{L}}, \qquad \phi_{\max} = \frac{T_{\max}L}{GJ}$$

![[se-04-impact-stepped-vs-uniform.webp|420]]
*Figure 4. Impact factor $n$ vs. $h/\Delta_{\text{st}}$ and uniform vs. stepped rod shock absorption.*

### Static failure theories

Rank 3D ductile principal stresses as $\sigma_1 \ge \sigma_2 \ge \sigma_3$ (include $\sigma_z = 0$ in plane stress):

| Theory | Plane-stress criterion | Notes |
| :---- | :---- | :---- |
| Tresca (MSST) | $\sigma_1 - \sigma_3 = S_y/N$ | $S_{sy}=0.500,S_y$; conservative by up to $15.5\%$ |
| von Mises (DET) | $\sigma_{\text{vm}}=\sqrt{\sigma_A^2-\sigma_A\sigma_B+\sigma_B^2}=\sqrt{\sigma_x^2-\sigma_x\sigma_y+\sigma_y^2+3\tau_{xy}^2}=S_y/N$ | $S_{sy}=0.577,S_y$; equals $\tau_{\text{oct}}=\frac{\sqrt{2}}{3}\sigma_{\text{vm}}$ |
| Haigh | $\sqrt{\sigma_A^2-2\nu\sigma_A\sigma_B+\sigma_B^2}=S_y/N$ | Historical; fails under hydrostatic pressure |
| St. Venant | $\max(\lvert\sigma_A-\nu\sigma_B\rvert, \lvert\sigma_B-\nu\sigma_A\rvert) = S_y/N$ | Historical; max normal strain theory |

![[se-06-ductile-failure-envelopes.webp|420]]
*Figure 6. Plane-stress ductile yield envelopes ($S_y = 300\text{ MPa}$, $\nu = 0.30$).*

For brittle materials, order $\sigma_A \ge \sigma_B$ with $S_{ut}>0$ and $S_{uc}>0$. In Q I, all three give $N = S_{ut}/\sigma_A$; in Q III, $N = S_{uc}/|\sigma_B|$. In Quadrant IV ($\sigma_A > 0 > \sigma_B$):

- **Rankine (MNS):** $N = \min(S_{ut}/\sigma_A,; S_{uc}/|\sigma_B|)$ (unconservative for cast iron).
- **Brittle Coulomb-Mohr (BCM):** $\frac{\sigma_A}{S_{ut}} - \frac{\sigma_B}{S_{uc}} = \frac{1}{N}$ (conservative).
- **Modified Mohr (MM):** $\frac{\sigma_A}{S_{ut}} = \frac{1}{N}$ if $|\sigma_B/\sigma_A| \le 1$; else $\frac{S_{uc}-S_{ut}}{S_{uc}S_{ut}}\sigma_A - \frac{\sigma_B}{S_{uc}} = \frac{1}{N}$.

![[se-07-brittle-failure-envelopes.webp|420]]
*Figure 7. Asymmetric brittle failure envelopes for gray cast iron ($S_{ut} = 210\text{ MPa}$, $S_{uc} = 750\text{ MPa}$).*

## 3. Worked answers

### 1. 3D strain energy split and von Mises

Given: $E=200\text{ GPa}$, $\nu=0.30$, $S_y=320\text{ MPa}$, $\sigma_1=180\text{ MPa}$, $\sigma_2=60\text{ MPa}$, $\sigma_3=-90\text{ MPa}$.

- $\sigma_m=(180+60-90)/3=50.0\text{ MPa}$
- $u_v=\frac{3(1-0.60)}{2(200{,}000\text{ MPa})}(50.0\text{ MPa})^2=\boxed{7.50\text{ kJ/m}^3}$
- $\sum(\sigma_i-\sigma_j)^2=120^2+150^2+(-270)^2=109{,}800\text{ MPa}^2$
- $u_d=\frac{1.30}{6(200{,}000\text{ MPa})}(109{,}800\text{ MPa}^2)=\boxed{118.95\text{ kJ/m}^3}$, $u=u_v+u_d=\boxed{126.45\text{ kJ/m}^3}$
- $\sigma_{\text{vm}}=\sqrt{109{,}800/2}=\boxed{234.3\text{ MPa}}$, $N_{\text{vm}}=320/234.31=\boxed{1.37}$

### 2. 3D bent cantilever crank by Castigliano

Given: solid steel rod, $d=30\text{ mm}$, $E=200\text{ GPa}$, $G=80\text{ GPa}$, $L_1=0.6\text{ m}$ (AB, fixed at A), $L_2=0.4\text{ m}$ (BC), downward $P=1.2\text{ kN}$ at C.

- $I=\pi(0.030\text{ m})^4/64=3.9761\times10^{-8}\text{ m}^4$, $J=2I=7.9522\times10^{-8}\text{ m}^4$
- $EI=7{,}952.2\text{ N}\cdot\text{m}^2$, $GJ=6{,}361.7\text{ N}\cdot\text{m}^2$
- $\delta_C=\frac{PL_2^3}{3EI}+\frac{PL_1^3}{3EI}+\frac{PL_2^2L_1}{GJ}=3.22+10.87+18.11=\boxed{32.2\text{ mm}\text{ downward}}$

### 3. Propped cantilever by least work

Given: uniform beam $L=4.0\text{ m}$, fixed at A, rigid roller at B, downward midpoint load $P=32\text{ kN}$.

- $x$ from B: $M_1=R_Bx$ ($0\le x\le L/2$), $M_2=R_Bx-P(x-L/2)$ ($L/2\le x\le L$), $\partial M/\partial R_B=x$
- $\frac{\partial U}{\partial R_B}=0 \implies R_B\frac{L^3}{3}=\frac{5}{48}PL^3 \implies R_B=\frac{5}{16}(32\text{ kN})=\boxed{10.0\text{ kN}\text{ upward}}$
- $R_A=32-10.0=\boxed{22.0\text{ kN}\text{ upward}}$, $M_A=32(2.0)-10.0(4.0)=\boxed{24.0\text{ kN}\cdot\text{m}\text{ CCW}}$

### 4. Axial impact: uniform vs. stepped rod

Given: steel ($E=200\text{ GPa}$), $L=1.2\text{ m}$, $m=20\text{ kg}$, $h=150\text{ mm}$, $g=9.81\text{ m/s}^2$. Rod A: $d=20\text{ mm}$. Rod B: $D=30\text{ mm}$ ($0.9\text{ m}$) + $d=20\text{ mm}$ ($0.3\text{ m}$).

- $W=20(9.81)=196.2\text{ N}$, $A_{\text{small}}=314.16\text{ mm}^2$, $A_{\text{large}}=706.86\text{ mm}^2$, $\sigma_{\text{st,neck}}=0.6245\text{ MPa}$
- Rod A: $\Delta_{\text{st},A}=\frac{196.2(1.2)}{(3.1416\times10^{-4})(200\times10^9)}=3.747\times10^{-6}\text{ m}$, $n_A=284.0$, $\sigma_{\max,A}=\boxed{177.3\text{ MPa}}$
- Rod B: $\Delta_{\text{st},B}=\frac{196.2}{200\times10^9}\left(\frac{0.9}{7.0686\times10^{-4}}+\frac{0.3}{3.1416\times10^{-4}}\right)=2.186\times10^{-6}\text{ m}$, $n_B=371.5$, $\sigma_{\max,B}=\boxed{232.0\text{ MPa}}$

### 5. Torsional impact on a suddenly stopped shaft

Given: solid steel shaft $d=40\text{ mm}$, $L=1.5\text{ m}$, $G=80\text{ GPa}$, flywheel $I_m=0.45\text{ kg}\cdot\text{m}^2$ at $N=300\text{ rpm}$.

- $\omega=2\pi(300)/60=31.416\text{ rad/s}$, $\text{KE}=\frac{1}{2}(0.45)(31.416)^2=222.07\text{ J}$, $J=2.5133\times10^{-7}\text{ m}^4$
- $T_{\max}=\sqrt{\frac{2(80\times10^9\text{ Pa})(2.5133\times10^{-7}\text{ m}^4)(222.07\text{ J})}{1.5\text{ m}}}=\boxed{2{,}440\text{ N}\cdot\text{m}}$
- $\tau_{\max}=\frac{(2{,}439.9)(0.020)}{2.5133\times10^{-7}}=\boxed{194.2\text{ MPa}}$, $\phi_{\max}=\frac{(2{,}439.9)(1.5)}{(80\times10^9)(2.5133\times10^{-7})}=0.1820\text{ rad}=\boxed{10.43^\circ}$

### 6. Brittle failure of gray cast iron (Quadrant IV)

Given: $S_{ut}=210\text{ MPa}$, $S_{uc}=750\text{ MPa}$, $\sigma_x=40\text{ MPa}$, $\sigma_y=-180\text{ MPa}$, $\tau_{xy}=75\text{ MPa}$.

- $\sigma_{\text{avg}}=-70.0\text{ MPa}$, $R=\sqrt{110^2+75^2}=133.14\text{ MPa} \implies \sigma_A=+63.14\text{ MPa}$, $\sigma_B=-203.14\text{ MPa}$ ($|\sigma_B/\sigma_A|=3.217>1$)
- Rankine: $N_{\text{MNS}}=\min(210/63.14,;750/203.14)=\boxed{3.33}$
- BCM: $\frac{1}{N_{\text{BCM}}}=\frac{63.14}{210}-\frac{-203.14}{750}=0.5715 \implies N_{\text{BCM}}=\boxed{1.75}$
- Modified Mohr: $\frac{1}{N_{\text{MM}}}=\frac{750-210}{(750)(210)}(63.14)-\frac{-203.14}{750}=0.4873 \implies N_{\text{MM}}=\boxed{2.05}$

## 4. Traps

1. **Superposing strain energy:** $U(P_1+P_2)\ne U(P_1)+U(P_2)$ because $U\propto P^2$. Sum internal forces first, then square and integrate.
2. **Setting $Q=0$ before differentiating:** Always differentiate with $Q$ symbolic, then set $Q=0$.
3. **Dropping torsion on 3D cranks:** Twist in the root segment often causes over half the tip deflection.
4. **Using $\sigma_A-\sigma_B$ for Tresca in Q I:** When both in-plane principals are positive, $\sigma_3=0$, so Tresca uses $\sigma_A$, never $\sigma_A-\sigma_B$.
5. **Dropping the minus sign on $\sigma_B$ in BCM/MM:** In Q IV, $\sigma_B<0$, so $-\sigma_B/S_{uc}$ adds to the tension term. Check $N_{\text{BCM}}\le N_{\text{MM}}\le N_{\text{MNS}}$.
6. **Using Rankine on cast iron in Q IV or pure torsion:** Rankine overpredicts safety; use Modified Mohr or BCM.
7. **Khurmi Art. 5.14 typo and older symbols:** Use $\sigma_{\text{vm}}=\sqrt{\sigma_A^2-\sigma_A\sigma_B+\sigma_B^2}$ and $+3\tau_{xy}^2$; note Khurmi's $C=G$ and $1/m=\nu$.
8. **Thickening part of an impact rod:** Adding material outside the minimum neck lowers $\Delta_{\text{st}}$ and raises peak stress.
9. **Using $2G$ instead of $4G$ in solid-shaft torsional impact:** Solid-shaft torsional energy is $\frac{\tau_{\max}^2}{4G}V$, not $\frac{\tau_{\max}^2}{2G}V$.
10. **Treating suddenly applied load as static:** Releasing a weight from $h=0$ gives $n=2$, doubling stress and deflection.
11. **Using mass $m$ instead of weight $W=mg$:** Multiply mass in $\text{kg}$ by $9.81\text{ m/s}^2$ before computing $\Delta_{\text{st}}$.
12. **Reading Castigliano slope in degrees:** $\partial U/\partial M_0$ always returns radians.
