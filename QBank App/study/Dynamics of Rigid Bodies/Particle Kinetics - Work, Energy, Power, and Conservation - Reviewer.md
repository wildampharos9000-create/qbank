---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Dynamics of Rigid Bodies
topic: "Kinetics, work-energy & momentum"
drill: dyn-particle-kinetics-work-energy-power
board-subject: MESL
tags:
  - dynamics-of-rigid-bodies
  - particle-kinetics
  - work-energy
  - power-efficiency
  - conservation-of-energy
  - reviewer
---

# Particle Kinetics - Work, Energy, Power, and Conservation - Reviewer

> [!abstract] What this lesson asks for
> - Work of constant, variable, weight, pre-stretched spring, and friction forces, plus English-to-SI conversions.
> - Work-energy for single particles and pulley-connected systems using cord-length velocity ratios.
> - Average and instantaneous power (including accelerating loads) and cascaded efficiency.
> - Conservative field curl test, $V(x,y,z)$ construction, and multi-stage friction tracks.
> - Coupled energy conservation and $\sum F_n=mv^2/\rho$ for normal reactions, loop height, and dome separation.

Full treatment and derivations: [[Particle Kinetics - Work, Energy, Power, and Conservation]].

## 1. Terms

- **Work ($U_{1\to 2}$):** Scalar line integral $\int \mathbf{F}\cdot d\mathbf{r}$. Engineering dynamics uses $U$ so weight keeps $W=mg$.
- **Zero-work force:** Any force at a fixed point (pin reaction) or perpendicular to velocity (normal force on a fixed smooth track, centripetal tension).
- **Kinetic energy ($T$):** Nonnegative scalar $\frac{1}{2}mv^2$ from speed alone.
- **Internal cord tension:** Tension in an inextensible cord over massless, frictionless pulleys; total work cancels across one system boundary.
- **Power ($P$):** Rate of doing work ($dU/dt=\mathbf{F}\cdot\mathbf{v}$). Average power divides total work by time.
- **Efficiency ($\eta$):** Ratio $P_{\text{out}}/P_{\text{in}}=U_{\text{out}}/U_{\text{in}}\le 1$.
- **Conservative force:** Work depends only on endpoints ($\oint \mathbf{F}\cdot d\mathbf{r}=0$, $\nabla\times\mathbf{F}=\mathbf{0}$), such as gravity and ideal springs.
- **Potential energy ($V$):** Scalar position function storing conservative work ($U_{1\to 2}^{\text{cons}}=V_1-V_2$).
- **Non-conservative work ($U_{1\to 2}^{\text{nc}}$):** Work of path-dependent or external forces (kinetic friction, drag, motor pulls).
- **One-sided vs. two-sided constraint:** Tracks only push ($N\ge 0$) and lose contact at $N=0$. Collars on guide rods can resist inward or outward ($N$ may flip sign).

![[pkwe-01-curvilinear-work-and-spring.webp|420]]
*Curvilinear projection $\mathbf{F}\cdot d\mathbf{r}$ and pre-stretched spring trapezoid ($k=400\ \text{N/m}$). Hibbeler Sec. 14.1.*

## 2. Formulas

### Work and kinetic energy

Units: $1\ \text{J}=1\ \text{N}\cdot\text{m}$; $1\ \text{ft}\cdot\text{lb}_f=1.35582\ \text{J}$; $g=9.81\ \text{m/s}^2$ or $32.2\ \text{ft/s}^2$.

$$U_{1\to 2}=\int_{\mathbf{r}_1}^{\mathbf{r}_2}\mathbf{F}\cdot d\mathbf{r}=\int F_x,dx+\int F_y,dy+\int F_z,dz=\int_{s_1}^{s_2}F\cos\theta,ds$$

- Constant force: $U_c=F_c\Delta s\cos\theta$; Weight: $U_W=-mg\Delta y$.
- Spring ($s=l-l_0$): $U_s=-\frac{1}{2}k(s_2^2-s_1^2)$; Friction (constant $N$): $U_f=-\mu_k N s\le 0$.

$$T_1+\sum U_{1\to 2}=T_2,\qquad \sum T_1+\sum U_{1\to 2}=\sum T_2,\qquad T=\frac{1}{2}mv^2=\frac{Wv^2}{2g}$$

Derivatives: $dT/dv=mv$ (momentum); $dT/dt=P$ (net power).

![[pkwe-02-pulley-system-work-energy.webp|420]]
*Two-block pulley constraint $s_A+2s_B=L$ ($\Delta s_A=2\Delta s_B$, $v_A=2v_B$). Hibbeler Sec. 14.3.*

### Power and efficiency

Units: $1\ \text{W}=1\ \text{J/s}$; $1\ \text{mech hp}=550\ \text{ft}\cdot\text{lb}_f/\text{s}=745.7\ \text{W}$; $1\ \text{metric hp}=735.5\ \text{W}$.

$$P=\mathbf{F}\cdot\mathbf{v}=Fv\cos\theta,\qquad P_{\text{avg}}=\frac{U_{1\to 2}}{\Delta t},\qquad \eta=\frac{P_{\text{out}}}{P_{\text{in}}}$$

Series stages: $\eta_{\text{overall}}=\eta_1\eta_2\cdots\eta_n$, $P_{\text{in}}=P_{\text{out}}/\eta_{\text{overall}}$. Accelerating hoist: $F=mg\sin\theta+F_f+ma$.

![[pkwe-03-hoist-power-efficiency-chain.webp|420]]
*Inclined mine hoist FBD and cascaded motor-gearbox power chain. Hibbeler Sec. 14.4 style.*

### Conservative forces and energy conservation

$$\mathbf{F}=-\nabla V,\qquad \nabla\times\mathbf{F}=\mathbf{0};\left(\text{2D: }\frac{\partial F_x}{\partial y}=\frac{\partial F_y}{\partial x}\right)$$

$$V_g=mgy,\qquad V_e=+\frac{1}{2}ks^2\ge 0,\qquad T_1+V_1+U_{1\to 2}^{\text{nc}}=T_2+V_2$$

![[pkwe-04-conservative-potential-energy-stages.webp|420]]
*Multi-stage chute, rough floor, and bumper spring with energy loss per pass. Hibbeler Sec. 14.6 style.*

### Coupled energy and $n$-$t$ kinetics

Find $v_2^2$ from energy, orient $+n$ toward the center of curvature, then substitute into:

$$\sum F_n=\frac{mv_2^2}{\rho}$$

Smooth benchmarks from rest: vertical loop $h_{\min}=2.5R$ ($v_{\text{top}}=\sqrt{gR}$, $v_{\text{bot}}=\sqrt{5gR}$, $N_{\text{bot}}=6mg$); hemispherical dome separation $\theta=\arccos(2/3)=48.2^\circ$.

![[pkwe-05-vertical-loop-dome-separation.webp|420]]
*Dome separation at $\theta=48.2^\circ$ (left) and circular guide-rod collar with spring (right). Meriam & Kraige Sec. 3/7; Hibbeler Sec. 14.6.*

## 3. Worked answers

**1. Inclined force work in joules** *(DAY 20 Takehome Q56)* Given: $F=200\ \text{lb}_f$ at $28^\circ$, horizontal $\Delta s=2\ \text{ft}$. $$U=(200\ \text{lb}_f)(2\ \text{ft})\cos 28^\circ=353.18\ \text{ft}\cdot\text{lb}_f$$ $$U=(353.18)(1.35582)=\boxed{478.8\ \text{J}}\quad(\text{choice: }480\ \text{J})$$

**2. Variable 2D force plus pre-stretched spring** *(Hibbeler Sec. 14.1 style)* Given: $y=0.25x^2$, $x:0\to 4\ \text{m}$, $\mathbf{F}=(12x\mathbf{i}+6y\mathbf{j})\ \text{N}$, $k=400\ \text{N/m}$, $s_1=0.15\ \text{m}$, $s_2=0.45\ \text{m}$. $$y_1=0,\quad y_2=0.25(4)^2=4\ \text{m}$$ $$U_F=\int_0^4 12x,dx+\int_0^4 6y,dy=96.00+48.00=144.00\ \text{J}$$ $$U_s=-\frac{1}{2}(400\ \text{N/m})(0.45^2-0.15^2)\ \text{m}^2=-36.00\ \text{J}$$ $$\sum U_{1\to 2}=144.00-36.00=\boxed{108.0\ \text{J}}$$

**3. Average resistance driving a nail** *(DAY 20 Lecture Q32)* Given: $W=45\ \text{N}$, $v_1=4.5\ \text{m/s}$, $d=0.015\ \text{m}$, $v_2=0$. $$m=45/9.81=4.587\ \text{kg},\quad T_1=\frac{1}{2}(4.587)(4.5)^2=46.445\ \text{J}$$ $$R_{\text{avg}}=46.445/0.015=\boxed{3{,}096\ \text{N}}\quad(\text{choice: }3{,}100\ \text{N};;3{,}141\ \text{N vertical})$$

**4. Two-block pulley system with friction** *(Hibbeler Sec. 14.3 style)* Given: $m_A=40\ \text{kg}$ ($30^\circ$, $\mu_k=0.20$), $m_B=80\ \text{kg}$, $s_A+2s_B=L$, $\Delta s_B=1.5\ \text{m}$. $$\Delta s_A=2(1.5)=3.0\ \text{m},\quad v_A=2v_B$$ $$F_{f,A}=0.20(40)(9.81)\cos 30^\circ=67.97\ \text{N}$$ $$\sum U_{1\to 2}=(80)(9.81)(1.5)-(40)(9.81)(3.0\sin 30^\circ)-(67.97)(3.0)=384.70\ \text{J}$$ $$384.70=\frac{1}{2}[4(40)+80]v_B^2=120v_B^2\implies v_B=\boxed{1.79\ \text{m/s}},\quad v_A=\boxed{3.58\ \text{m/s}}$$

**5. Rocket average power** *(DAY 20 Takehome Q55)* Given: $m=13{,}000\ \text{slugs}$, $v_1=9{,}020\ \text{ft/s}$, $v_2=5{,}100\ \text{ft/s}$, $\Delta t=48\ \text{s}$. $$|\Delta T|=\frac{1}{2}(13{,}000)(9{,}020^2-5{,}100^2)=3.5978\times 10^{11}\ \text{ft}\cdot\text{lb}_f$$ $$P_{\text{avg}}=\frac{3.5978\times 10^{11}}{(48)(550)}=\boxed{13.6\times 10^6\ \text{hp}}$$

**6. Mine hoist with cascaded efficiency** *(Hibbeler Sec. 14.4 style)* Given: $m=1{,}800\ \text{kg}$, $\theta=25^\circ$, $\mu_k=0.12$, $\eta_m=0.85$, $\eta_g=0.88$, $v=2.5\ \text{m/s}$. $$\eta_{\text{overall}}=(0.85)(0.88)=0.7480$$ $$F_{\text{base}}=(1{,}800)(9.81)(\sin 25^\circ+0.12\cos 25^\circ)=9{,}383.0\ \text{N}$$ $$(a);a=0:\quad P_{\text{in}}=\frac{(9{,}383.0)(2.5)}{0.7480}=\boxed{31.4\ \text{kW}}=\boxed{42.1\ \text{hp}}$$ $$(b);a=0.80\ \text{m/s}^2:\quad P_{\text{in}}=\frac{[9{,}383.0+(1{,}800)(0.80)](http://2.5)}{0.7480}=\boxed{36.2\ \text{kW}}$$

**7. Chute, rough flat, and bumper spring** *(Hibbeler Sec. 14.6 style)* Given: $m=10\ \text{kg}$, $h=3.0\ \text{m}$, rough floor $d=4.0\ \text{m}$ ($\mu_k=0.25$), $k=1{,}200\ \text{N/m}$. $$V_{g1}=(10)(9.81)(3.0)=294.30\ \text{J},\quad U_{f,\text{pass}}=-(0.25)(10)(9.81)(4.0)=-98.10\ \text{J}$$ $$(a);294.30-98.10=\frac{1}{2}(1{,}200)\delta_{\max}^2\implies \delta_{\max}=\boxed{0.572\ \text{m}}$$ $$(b);196.20-98.10=(10)(9.81)h_{\text{rebound}}\implies h_{\text{rebound}}=\boxed{1.00\ \text{m}}$$

**8. Dome separation and guide-rod collar** *(Meriam & Kraige Sec. 3/7; Hibbeler Sec. 14.6)* (a) Smooth dome $R=2.4\ \text{m}$, from rest at apex: $$mg\cos\theta=\frac{m[2gR(1-\cos\theta)]}{R}\implies 3\cos\theta=2\implies \theta=\boxed{48.2^\circ}$$ $$v_{\text{sep}}=\sqrt{(9.81)(2.4)(2/3)}=\boxed{3.96\ \text{m/s}}$$ (b) $4.0\ \text{kg}$ collar, $R=0.60\ \text{m}$, spring $k=60\ \text{N/m}$, $l_0=0.45\ \text{m}$ pinned at top, released at A: $$s_1=0.60\sqrt{2}-0.45=0.3985\ \text{m},\quad s_2=1.20-0.45=0.7500\ \text{m}$$ $$T_B=(4.0)(9.81)(0.60)+\frac{1}{2}(60)(0.3985^2-0.7500^2)=11.434\ \text{J}\implies v_B=\boxed{2.39\ \text{m/s}}$$ $$N_B=\frac{(4.0)(2.391)^2}{0.60}+(4.0)(9.81)-(60)(0.7500)=\boxed{32.4\ \text{N upward}}$$

## 4. Traps

- **Pre-stretched spring:** Writing $-\frac{1}{2}k(s_2-s_1)^2$ drops $ks_1(s_2-s_1)$. Use $-\frac{1}{2}k(s_2^2-s_1^2)$ from $l_0$.
- **Double-counting conservative work:** Never put $-mg\Delta y$ or $U_s$ inside $U_{1\to 2}^{\text{nc}}$ when $V_g,V_e$ are in $V_1,V_2$.
- **Negative $V_e$:** Elastic potential energy $+\frac{1}{2}ks^2$ is always $\ge 0$.
- **Unit-system mix:** Multiply $\text{ft}\cdot\text{lb}_f$ by $1.35582$ to convert to joules *(DAY 20 Takehome Q56)*.
- **Weight as mass (English):** Divide $\text{lb}_f$ by $32.2\ \text{ft/s}^2$ for slugs before using $\frac{1}{2}mv^2$.
- **Pulley ratio not squared:** If $v_A=2v_B$, then $\frac{1}{2}m_A v_A^2=\frac{1}{2}(4m_A)v_B^2$, not $2m_A v_B^2$.
- **Efficiency errors:** Multiply series efficiencies ($\eta_1\eta_2$), and divide $P_{\text{out}}/\eta_{\text{overall}}$ so $P_{\text{in}}>P_{\text{out}}$.
- **Missing $ma$:** Add $+ma$ to hoist force whenever acceleration is stated.
- **Setting $v_{\text{top}}=0$ in a loop:** Gives $h=2R$, where contact fails. Use $N_{\text{top}}=0\implies v_{\text{top}}=\sqrt{gR}\implies h_{\min}=2.5R$.
- **Normal force direction:** Use $N=mg\cos\theta$ on an incline. At a loop crest, $N$ and $mg$ both point downward; on a dome, $N$ points outward opposite $+n$.
- **Friction during compression:** Include $-\mu_k N\delta$ if a bumper spring rests on a rough floor.
