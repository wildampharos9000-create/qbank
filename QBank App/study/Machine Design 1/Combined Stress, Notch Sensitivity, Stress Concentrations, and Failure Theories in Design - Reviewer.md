---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Machine Design 1
topic: "Design stress, factor of safety & fatigue"
drill: md1-combined-stress
board-subject: MD
tags:
  - machine-design-1
  - reviewer
  - combined-stress
  - stress-concentration
  - notch-sensitivity
  - failure-theories
---
# Combined Stress, Notch Sensitivity, Stress Concentrations, and Failure Theories in Design - Reviewer

> [!abstract] What this lesson asks for
> - Screen critical points under combined axial, bending, torsional, and transverse shear loads.
> - Compute net-section nominal stress, $K_t$/$K_{ts}$ (static brittle vs. ductile), and $q$, $q_s$, $K_f$, $K_{fs}$, $K_{fm}$ (fatigue).
> - Find static safety factors and shaft diameters using Tresca, von Mises, DCM, Rankine, BCM, and Modified Mohr.
> - Run fluctuating shaft checks (Goodman, ASME-elliptic, Langer) and the LEFM fracture override.

Full treatment and derivations: [[Combined Stress, Notch Sensitivity, Stress Concentrations, and Failure Theories in Design]].

## 1. Terms

- **Superposition:** Adding linear-elastic stresses on the same face and direction. Bending peaks at the outer fiber (Point A) while transverse shear peaks at the neutral axis (Point B); screen both on short pins ($L/d \le 1$).
- **Theoretical stress concentration ($K_t$, $K_{ts}$):** Ratio of peak local elastic stress to nominal stress on the minimum (net) section; depends only on geometry and loading mode.
- **Localized yielding:** Plastic flow at a ductile notch root ($\varepsilon_f \ge 5\%$) that sheds static load to adjacent fibers. *Shigley* omits $K_t$ in static ductile checks unless first local yielding is asked.
- **Notch sensitivity ($q$, $q_s$):** Scale from $0$ ($K_f=1$) to $1$ ($K_f=K_t$). Rises with $S_{ut}$ and fillet radius $r$; gray cast iron has $q \approx 0.20$.
- **Fatigue stress concentration ($K_f$, $K_{fs}$):** Ratio of smooth to notched endurance limit; always applied in cyclic loading.
- **Mean-stress factor ($K_{fm}$):** Equals $K_f$ if local peak stays below $S_y$, drops after first-cycle yielding, and is $0$ under reversed yielding.
- **Tresca (MSS):** Ductile static yield when absolute 3D maximum shear reaches $S_y/2$ ($S_{sy}=0.500S_y$). Up to $15.5\%$ more conservative than von Mises in pure shear.
- **von Mises (DE):** Ductile static yield when distortion energy reaches uniaxial yield ($S_{sy}=S_y/\sqrt{3}=0.577S_y$); best fit to ductile test data.
- **Ductile Coulomb-Mohr (DCM):** Tresca extension for unequal yield strengths ($S_{yt} \neq S_{yc}$).
- **Brittle theories ($\varepsilon_f < 5\%$, $S_{uc} \gg S_{ut}$):** **Rankine (MNS)** is unsafe in Q2/Q4; **Brittle Coulomb-Mohr (BCM)** is conservative; **Modified Mohr (MM)** is preferred in *Shigley*.
- **LEFM override:** Governs thick, high-strength parts with a crack of half-length $a$ when $K_I$ reaches $K_{Ic}$ below $S_y$.

> [!tip] Quick fact
> For *Khurmi* recognition only: **Saint-Venant** ($\sigma_1-\nu(\sigma_2+\sigma_3)\le S_y/n$) and **Haigh** ($\sqrt{\sigma_1^2+\sigma_2^2+\sigma_3^2-2\nu(\sigma_1\sigma_2+\sigma_2\sigma_3+\sigma_3\sigma_1)}\le S_y/n$) are obsolete because both predict hydrostatic failure.

![[14.2-01-combined-loading-critical-points.webp|420]]
*Cantilever shaft under axial tension, transverse load, and torque showing Point A (top fiber) and Point B (neutral-axis side).*

## 2. Formulas

### Combined stress ($d$ in $\text{mm}$, forces in $\text{N}$, moments in $\text{N}\cdot\text{mm}$)

$$\sigma_a=\frac{4F_a}{\pi d^2},\quad \sigma_b=\frac{32M}{\pi d^3},\quad \tau_t=\frac{16T}{\pi d^3},\quad \tau_{v,\max}=\frac{4}{3}\frac{V}{A}=\frac{16V}{3\pi d^2}$$

Thin-walled cylinder ($r/t\ge 10$): $\sigma_x=\frac{pr}{2t}+\frac{F_x}{2\pi rt}\pm\frac{M}{\pi r^2t}$, $\sigma_y=\frac{pr}{t}$, $\tau_{xy}=\frac{T}{2\pi r^2t}$.

### Stress concentration and notch sensitivity

$$K_t=\frac{\sigma_{\max}}{\sigma_{\text{nom}}},\quad K_{ts}=\frac{\tau_{\max}}{\tau_{\text{nom}}},\quad K_t=1+\frac{2a}{b}=1+2\sqrt{\frac{a}{\rho}}\;(\text{ellipse; }3\text{ for circle})$$

Plate with central hole ($\sigma_{\text{nom}}=F/[(w-d)t]$): $K_t=3.00-3.13(d/w)+3.66(d/w)^2-1.53(d/w)^3$.

![[14.2-02-stress-flow-and-kt-curves.webp|420]]
*Force-flow crowding at a shoulder fillet and theoretical $K_t$ (bending) and $K_{ts}$ (torsion) curves vs. $r/d$.*

$$K_f=1+q(K_t-1),\quad K_{fs}=1+q_s(K_{ts}-1),\quad q=\frac{1}{1+\sqrt{a}/\sqrt{r}}\;(\text{Neuber}),\quad q=\frac{1}{1+\alpha/r}\;(\text{Peterson})$$

Neuber $\sqrt{a}_{\text{in}}$ for steels ($S_{ut}$ in $\text{kpsi}$; multiply by $\sqrt{25.4}=5.0398$ for $\sqrt{\text{mm}}$):
- Bending/axial: $0.246-3.08\times10^{-3}S_{ut}+1.51\times10^{-5}S_{ut}^2-2.67\times10^{-8}S_{ut}^3$
- Torsion: $0.190-2.51\times10^{-3}S_{ut}+1.35\times10^{-5}S_{ut}^2-2.67\times10^{-8}S_{ut}^3$

Dowling local-yield mean factor ($K_f|\sigma_{\max,\text{nom}}|>S_y$): $K_{fm}=(S_y-K_f\sigma_{a,\text{nom}})/|\sigma_{m,\text{nom}}|$.

![[14.2-03-notch-sensitivity-neuber.webp|420]]
*Neuber notch sensitivity $q$ (bending/axial) and $q_s$ (torsion at $S_{ut}=1000\text{ MPa}$) vs. notch radius $r$.*

### Static failure theories ($\sigma_1\ge\sigma_2\ge\sigma_3$; plane stress $\sigma_A\ge\sigma_B$)

$$n_{\text{MSS}}=\frac{S_y}{\sigma_1-\sigma_3},\qquad \sigma'=\sqrt{\sigma_x^2-\sigma_x\sigma_y+\sigma_y^2+3\tau_{xy}^2},\qquad n_{\text{DE}}=\frac{S_y}{\sigma'}$$

For $\sigma_y=0$: $\sigma_{\text{Tresca}}=\sqrt{\sigma_x^2+4\tau_{xy}^2}$, $\sigma'=\sqrt{\sigma_x^2+3\tau_{xy}^2}$. DCM (Q2/Q4): $\sigma_1/S_{yt}-\sigma_3/S_{yc}=1/n$.

![[14.2-04-ductile-failure-envelopes.webp|420]]
*Ductile yield envelopes: Tresca hexagon inside von Mises ellipse, $15.5\%$ pure-shear gap, and load line $n=OB/OA$.*

Brittle static ($\sigma_A\ge\sigma_B$): Q1 gives $n=S_{ut}/\sigma_A$; Q3 gives $n=-S_{uc}/\sigma_B$; in Q4 ($\sigma_A>0>\sigma_B$):
- **Rankine (unsafe):** $n_{\text{MNS}}=\min(S_{ut}/\sigma_A,\;S_{uc}/|\sigma_B|)$
- **BCM:** $\sigma_A/S_{ut}-\sigma_B/S_{uc}=1/n$
- **Modified Mohr:** $\sigma_A/S_{ut}=1/n$ if $|\sigma_B/\sigma_A|\le1$; $\frac{S_{uc}-S_{ut}}{S_{uc}S_{ut}}\sigma_A-\frac{\sigma_B}{S_{uc}}=\frac{1}{n}$ if $|\sigma_B/\sigma_A|>1$.

![[14.2-05-brittle-failure-envelopes.webp|420]]
*Brittle envelopes for ASTM Class 30 cast iron ($S_{ut}=210\text{ MPa}$, $S_{uc}=750\text{ MPa}$): Rankine, BCM, and Modified Mohr.*

### Sizing, fluctuating fatigue, and LEFM

Steady shaft ($F_a=0$): $d_{\text{DE}}=\left[\frac{32n}{\pi S_y}\sqrt{M^2+\frac{3}{4}T^2}\right]^{1/3}$, $d_{\text{MSS}}=\left[\frac{32n}{\pi S_y}\sqrt{M^2+T^2}\right]^{1/3}$.

Fluctuating ($\sigma'_a=\sqrt{\sigma_a^2+3\tau_a^2}$, $\sigma'_m=\sqrt{\sigma_m^2+3\tau_m^2}$):

$$\frac{1}{n_{f,\text{Goodman}}}=\frac{\sigma'_a}{S_e}+\frac{\sigma'_m}{S_{ut}},\qquad \frac{1}{n_{f,\text{ASME}}}=\sqrt{\left(\frac{\sigma'_a}{S_e}\right)^2+\left(\frac{\sigma'_m}{S_y}\right)^2},\qquad n_{y,\text{Langer}}=\frac{S_y}{\sigma'_a+\sigma'_m}$$

LEFM ($a$ in $\text{m}$, $\beta=1.0$ central, $1.12$ edge): $K_I=\beta\sigma\sqrt{\pi a}\le K_{Ic}/n$.

![[14.2-06-design-decision-and-goodman-langer.webp|420]]
*Failure-theory selection map (left) and Modified Goodman, ASME-elliptic, and Langer lines (right).*

## 3. Worked answers

### 1. Cantilever shaft critical-point screening
Given: $d=40\text{ mm}$, $L=250\text{ mm}$, $F_y=3200\text{ N}$, $F_x=18\,000\text{ N}$, $T=420\times10^3\text{ N}\cdot\text{mm}$.
$A=\pi(40)^2/4=1256.64\text{ mm}^2$; $M=(3200)(250)=800\times10^3\text{ N}\cdot\text{mm}$
$\sigma_a=18\,000/1256.64=14.32\text{ MPa}$; $\sigma_b=32(800\times10^3)/(\pi40^3)=127.32\text{ MPa}$
$\tau_t=16(420\times10^3)/(\pi40^3)=33.42\text{ MPa}$; $\tau_v=\frac{4}{3}(3200/1256.64)=3.40\text{ MPa}$
Point A: $\sigma_{x,A}=141.65\text{ MPa}$, $\tau_A=33.42\text{ MPa} \implies \sigma'_A=\sqrt{141.65^2+3(33.42)^2}=\boxed{153.0\text{ MPa}}$ (governs)
Point B: $\sigma_{x,B}=14.32\text{ MPa}$, $\tau_B=36.82\text{ MPa} \implies \sigma'_B=\sqrt{14.32^2+3(36.82)^2}=\boxed{65.4\text{ MPa}}$

### 2. Plate with central hole (ductile vs. brittle)
Given: $w=80\text{ mm}$, $t=12\text{ mm}$, $d=20\text{ mm}$, $F=45\,000\text{ N}$, $S_y=210\text{ MPa}$ (1020 HR), $S_{ut}=214\text{ MPa}$ (Class 30 CI).
$A_{\text{net}}=(80-20)(12)=720.0\text{ mm}^2 \implies \sigma_{\text{nom}}=45\,000/720.0=\boxed{62.50\text{ MPa}}$
$d/w=0.250 \implies K_t=3.00-3.13(0.25)+3.66(0.25)^2-1.53(0.25)^3=\boxed{2.42}$ ($2.422$)
$\sigma_{\max}=(2.422)(62.50\text{ MPa})=\boxed{151.4\text{ MPa}}$
$n_{\text{ductile}}=210/62.50=\boxed{3.36}$ (local $210/151.40=1.39>1$); $n_{\text{brittle}}=214/151.40=\boxed{1.41}$

### 3. Neuber $q$, $K_f$, $K_{fs}$, and $K_{fm}$ on a stepped shaft
Given: $r=3.0\text{ mm}$, $K_t=1.82$, $K_{ts}=1.48$; AISI 4140 ($S_{ut}=950\text{ MPa}=137.79\text{ kpsi}$, $S_y=780\text{ MPa}$, $\sigma_{m,\text{nom}}=260\text{ MPa}$, $\sigma_{a,\text{nom}}=240\text{ MPa}$); AISI 1020 ($S_{ut}=420\text{ MPa}=60.92\text{ kpsi}$).
4140 bending: $\sqrt{a}_b=0.1938\text{ mm}^{1/2}$, $q=1/(1+0.1938/\sqrt{3})=\boxed{0.90}$, $K_f=1+0.8994(0.82)=\boxed{1.74}$
4140 torsion: $\sqrt{a}_t=0.1543\text{ mm}^{1/2}$, $q_s=\boxed{0.92}$, $K_{fs}=1+0.9182(0.48)=\boxed{1.44}$
1020: $q=\boxed{0.76}$, $K_f=\boxed{1.62}$, $q_s=\boxed{0.81}$, $K_{fs}=\boxed{1.39}$
4140 peak: $1.7375(500)=868.8\text{ MPa}>780\text{ MPa} \implies K_{fm}=[780-1.7375(240)]/260=\boxed{1.40}$

### 4. Ductile static check (Tresca vs. von Mises)
Given: $S_y=360\text{ MPa}$. (a) $\sigma_x=140$, $\sigma_y=80$, $\tau_{xy}=45\text{ MPa}$. (b) Pure torsion $\tau_{xy}=110\text{ MPa}$.
(a) $\sigma_{A,B}=110\pm\sqrt{30^2+45^2}=164.08,\;55.92\text{ MPa} \implies (\sigma_1,\sigma_2,\sigma_3)=(164.08,55.92,0)\text{ MPa}$
$n_{\text{MSS}}=360/164.08=\boxed{2.19}$; $\sigma'=\sqrt{164.08^2-(164.08)(55.92)+55.92^2}=144.48\text{ MPa} \implies n_{\text{DE}}=\boxed{2.49}$
(b) $n_{\text{MSS}}=0.500(360)/110=\boxed{1.64}$; $n_{\text{DE}}=(360/\sqrt{3})/110=\boxed{1.89}$ ($15.5\%$ higher)

### 5. Brittle cast-iron housing in Quadrant IV
Given: $S_{ut}=210\text{ MPa}$, $S_{uc}=750\text{ MPa}$, $\sigma_x=60$, $\sigma_y=-180$, $\tau_{xy}=85\text{ MPa}$.
$\sigma_{A,B}=-60\pm\sqrt{120^2+85^2}=+87.05,\;-207.05\text{ MPa}$ (Q4, $|\sigma_B/\sigma_A|=2.38>1$)
$n_{\text{MNS}}=\min(210/87.05,\;750/207.05)=\boxed{2.41}$ (unsafe)
$1/n_{\text{BCM}}=87.05/210-(-207.05)/750=0.6906 \implies n_{\text{BCM}}=\boxed{1.45}$
$1/n_{\text{MM}}=[(750-210)/(750\times210)](87.05)-(-207.05)/750=0.5745 \implies n_{\text{MM}}=\boxed{1.74}$

### 6. Solid shaft sizing with axial thrust
Given: $S_y=530\text{ MPa}$, $n=2.5$, $T=1.8\times10^6\text{ N}\cdot\text{mm}$, $M=1.4\times10^6\text{ N}\cdot\text{mm}$, $F_a=35\,000\text{ N}$.
Trial ($F_a=0$): $d_{\text{DE},0}=46.52\text{ mm}$, $d_{\text{MSS},0}=47.85\text{ mm}$
With $F_a$: $\boxed{d_{\text{DE}}=47.6\text{ mm}}$ (use $48\text{ mm}$, $n_{\text{DE}}=2.57$); $\boxed{d_{\text{MSS}}=48.8\text{ mm}}$ (use $50\text{ mm}$, $n_{\text{MSS}}=2.69$)

### 7. Stepped shaft under reversed bending and steady torsion
Given: $d=35\text{ mm}$, $S_{ut}=625$, $S_y=530$, $S_e=215\text{ MPa}$, $K_f=1.68$, $K_{fs}=1.38$, $M_a=320\times10^3$, $T_m=450\times10^3\text{ N}\cdot\text{mm}$.
$\sigma'_a=\sigma_a=1.68\times32(320\times10^3)/(\pi35^3)=\boxed{127.7\text{ MPa}}$
$\tau_m=1.38\times16(450\times10^3)/(\pi35^3)=73.77\text{ MPa} \implies \sigma'_m=\sqrt{3}(73.77)=\boxed{127.8\text{ MPa}}$
$1/n_{f,\text{Goodman}}=127.72/215+127.77/625=0.7985 \implies n_{f,\text{Goodman}}=\boxed{1.25}$ (governs)
$1/n_{f,\text{ASME}}=\sqrt{(127.72/215)^2+(127.77/530)^2}=0.6411 \implies n_{f,\text{ASME}}=\boxed{1.56}$
$n_{y,\text{Langer}}=530/(127.72+127.77)=\boxed{2.07}$ (exact von Mises $n_y=2.93$)

## 4. Traps

- **Forgetting $\sigma_3=0$ in Tresca for same-sign plane stress.** When $\sigma_A,\sigma_B>0$, $\tau_{\max,\text{abs}}=\sigma_A/2$, not $(\sigma_A-\sigma_B)/2$.
- **Gross vs. net section for $\sigma_{\text{nom}}$.** Plate with hole uses $(w-d)t$; stepped shaft uses smaller diameter $d$.
- **Double-counting $K_f$.** Multiply stress by $K_f$ (*Shigley*) or divide $S_e$ by $K_f$ (*Khurmi*), never both.
- **Using bending $K_t$ on torsion.** Always use $K_{ts}$ and $q_s$ for torsional shear.
- **Omitting $K_t$ on static brittle parts.** Brittle cast iron fractures at $\sigma_{\max}=K_t\sigma_{\text{nom}}$.
- **Using Rankine in Q4 for cast iron.** Pure torsion and tension-compression fall inside Rankine; use Modified Mohr or BCM.
- **Sign error on $\sigma_B<0$ in BCM and Modified Mohr.** In Q4, $-\sigma_B/S_{uc}$ is positive and increases $1/n$.
- **Swapping $3\tau^2$ and $4\tau^2$.** For $\sigma_y=0$, von Mises uses $3\tau^2$ ($0.577S_y$); Tresca uses $4\tau^2$ ($0.500S_y$).
- **Omitting $\sqrt{3}$ on steady torsion in Goodman.** Mean shear enters $\sigma'_m$ as $\sqrt{3}\,\tau_m$.
- **Assuming higher $S_{ut}$ fixes notched fatigue.** Higher $S_{ut}$ pushes $q\to1$ and lowers $k_a$; enlarging $r$ often helps more.
- **Scaling fixed loads in non-proportional loading.** Solve for the multiplier on the varying load only when gravity or preload is fixed.
- **Checking only the top fiber on short pins ($L/d\le1$).** Transverse shear $\tau_v=\frac{4}{3}(V/A)$ adds to $\tau_t$ at the neutral axis.
