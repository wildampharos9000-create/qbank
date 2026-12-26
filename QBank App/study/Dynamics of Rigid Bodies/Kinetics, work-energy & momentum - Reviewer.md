---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Dynamics of Rigid Bodies
topic: "Kinetics, work-energy & momentum"
drill: dyn-kinetics-work-energy-and-momentum
board-subject: MESL
tags:
  - dynamics-of-rigid-bodies
  - kinetics
  - work-energy-power
  - impulse-momentum
  - mass-moment-of-inertia
  - reviewer
---

# Kinetics, work-energy & momentum - Reviewer

> [!abstract] What this lesson asks for
> - Apply Newton's laws, D'Alembert's reversed effective force (REF), and pulley constraints.
> - Solve $n$-$t$ and polar kinetics: vertical loops, banked curves, and rotating arms.
> - Compute mass moment of inertia, rotational KE, shaft/hoist power, and efficiency.
> - Combine energy conservation with $n$-$t$ kinetics for track normal reactions.
> - Solve direct impact, 2D oblique impact, fluid jets, and central-force angular momentum.

Full treatment, derivations, and all 18 worked examples: [[Kinetics, work-energy & momentum]].

## 1. Terms

- **Kinetics:** Relates unbalanced external forces on a body to its acceleration, velocity, or momentum.
- **Reversed effective force (REF):** Inertia vector $\mathbf{F}_{\text{REF}}=-m\mathbf{a}=-(W/g)\mathbf{a}$ drawn opposite to acceleration for dynamic equilibrium ($\sum\mathbf{F}+\mathbf{F}_{\text{REF}}=\mathbf{0}$).
- **Centripetal vs. centrifugal force:** Centripetal is the real inward net force ($\sum F_n=mv^2/\rho$). Centrifugal ($F_c=mv^2/\rho=mr\omega^2$) is its outward REF.
- **Work ($U_{1\to 2}$):** Scalar integral $\int\mathbf{F}\cdot d\mathbf{r}$; $W$ is reserved for weight ($mg$).
- **Mass moment of inertia ($I$):** Rotational resistance $\int r^2,dm=mk^2$; **radius of gyration** $k=\sqrt{I/m}$.
- **Conservative force:** Path-independent force ($\mathbf{F}=-\nabla V$): gravity ($V_g=mgy$) and linear spring ($V_e=\frac{1}{2}ks^2$).
- **Coefficient of restitution ($e$):** Separation-to-approach speed ratio on the line of impact ($0\le e\le 1$): $e=1$ elastic, $0<e<1$ inelastic, $e=0$ plastic (sticking).
- **Central force:** Force passing through fixed point $O$ ($\sum\mathbf{M}_O=\mathbf{0}$), conserving $\mathbf{H}_O$.

| Method | Given and asked | Core equation |
| :---- | :---- | :---- |
| Force & acceleration | Forces, mass, $a$, instant $N$ or $T$ | $\sum\mathbf{F}=m\mathbf{a}$ |
| Work & energy | Forces, $s$, $h$, spring, $v$ (no time) | $T_1+\sum U_{1\to 2}=T_2$ |
| Impulse & momentum | Forces, $t$, collisions, jets, radii | $m\mathbf{v}_1+\sum\int\mathbf{F},dt=m\mathbf{v}_2$ |

## 2. Formulas

### Equations of motion

$$\sum F_x=ma_x,\quad \sum F_y=ma_y,\quad \sum F_z=ma_z,\quad F_{\text{REF}}=ma=\frac{W}{g}a$$

Units: SI $g=9.81\ \text{m/s}^2$, $\text{N}$, $\text{kg}$; English $g=32.2\ \text{ft/s}^2$, $\text{lb}_f$, $m=W/g$ ($\text{slug}$). System mass center: $\sum\mathbf{F}_{\text{ext}}=m_{\text{tot}}\mathbf{a}_G$.

![[dyn-2-01-fbd-kinetic-diagram-pulley.webp|420]]
*Rough $30^\circ$ incline FBD with REF and coupled two-block pulley-constraint FBD (Examples 2 and 3).*

$$\sum F_t=m\dot{v},\quad \sum F_n=\frac{mv^2}{\rho},\quad \sum F_r=m(\ddot{r}-r\dot{\theta}^2),\quad \sum F_\theta=m(r\ddot{\theta}+2\dot{r}\dot{\theta})$$

Vertical loop (radius $R$): $T_{\text{top}}=mv^2/R-W$, $T_{\text{bot}}=mv^2/R+W$, $v_{\min}=\sqrt{gR}$.

Highway curves ($\phi=\arctan\mu$): flat $\mu=v^2/(gR)$; ideal bank $\tan\theta=v^2/(gR)$; rough bank max speed $\tan(\theta+\phi)=v^2/(gR)$.

![[dyn-2-02-curvilinear-nt-vertical-loop.webp|420]]
*Vertical circular loop FBDs and polar-coordinate collar on a rotating arm (Examples 5 and 7).*

### Work, energy, moment of inertia, and power

$$T_1+\sum U_{1\to 2}=T_2,\qquad T_1+V_{g1}+V_{e1}+U_{1\to 2}^{\text{nc}}=T_2+V_{g2}+V_{e2}$$

Work forms ($\text{J}$ or $\text{ft}\cdot\text{lb}_f$): constant force $U=Fs\cos\theta$; weight $U_W=-mg\Delta y$; spring $U_s=-\frac{1}{2}k(s_2^2-s_1^2)$; dry friction $U_f=-\mu_k Ns$. Internal cord tensions cancel in connected systems.

Rotational KE: $T_{\text{rot}}=\frac{1}{2}I\omega^2$, $I=I_G+md^2$, $\omega=2\pi N_{\text{rpm}}/60\ \text{rad/s}$.

| Solid | $I_G$ | Solid | $I_G$ |
| :---- | :---- | :---- | :---- |
| Thin ring / shell | $mR^2$ | Solid sphere | $\frac{2}{5}mR^2$ |
| Solid cylinder / disk | $\frac{1}{2}mR^2$ | Thin hollow sphere | $\frac{2}{3}mR^2$ |
| Hollow cylinder ($R,r$) | $\frac{1}{2}m(R^2+r^2)$ | Slender rod (center / end) | $\frac{1}{12}mL^2$ / $\frac{1}{3}mL^2$ |

Power and efficiency: $P=Fv\cos\theta=2\pi\tau N_{\text{rps}}=\gamma QH$, $\eta=P_{\text{out}}/P_{\text{in}}$. Conversions: $1\ \text{hp}=550\ \text{ft}\cdot\text{lb}_f/\text{s}=0.746\ \text{kW}$; $1\ \text{kWh}=3{,}600\ \text{kJ}$.

![[dyn-2-03-mass-moment-inertia-work-energy.webp|420]]
*Standard centroidal mass moments of inertia and connected block-spring-friction system (Example 11).*

![[dyn-2-04-energy-conservation-track.webp|420]]
*Spring-launched collar on a vertical circular track and energy budget (Example 12).*

### Impulse, impact, fluid jets, and angular momentum

$$m\mathbf{v}_1+\sum\int_{t_1}^{t_2}\mathbf{F},dt=m\mathbf{v}_2,\qquad e=\frac{(v_{B2})_n-(v_{A2})_n}{(v_{A1})_n-(v_{B1})_n}$$

Smooth 2D oblique impact: $(v_{A2})_t=(v_{A1})_t$, $(v_{B2})_t=(v_{B1})_t$; apply momentum conservation and $e$ along $n$ only.

Fluid jet on vane: $\mathbf{F}_{\text{on vane}}=\dot{m}(\mathbf{v}_{\text{in}}-\mathbf{v}_{\text{out}})$, with $\dot{m}=\rho A(v_j-u)$ for a single moving vane and $\dot{m}=\rho A v_j$ for a Pelton bucket series.

![[dyn-2-05-oblique-impact-geometry.webp|420]]
*2D oblique impact decomposed along line of impact ($n$) and contact plane ($t$) (Example 15).*

Angular momentum: $\mathbf{H}_O=\mathbf{r}\times m\mathbf{v}$, $\sum\mathbf{M}_O=\dot{\mathbf{H}}_O$. Central force ($\sum\mathbf{M}_O=\mathbf{0}$): $r_1v_1\sin\phi_1=r_2v_2\sin\phi_2$. Halving $r$ doubles $v$, quadruples KE, and multiplies tension by 8.

![[dyn-2-06-angular-momentum-3d-kinetics.webp|420]]
*Tethered puck central-force shortening and 3D particle vectors (Examples 17 and 18).*

## 3. Worked answers

**1. Elevator cable tension (Ex. 1).** $W_{\text{elev}}=2{,}000\ \text{lb}$, $W_{\text{man}}=180\ \text{lb}$, $a=3\ \text{ft/s}^2$ up. $$W_{\text{tot}}=2{,}000+180=2{,}180\ \text{lb}$$ $$F_{\text{REF}}=\frac{2{,}180\ \text{lb}}{32.2\ \text{ft/s}^2}(3\ \text{ft/s}^2)=203.11\ \text{lb}$$ $$T=2{,}180+203.11=\boxed{2{,}383.1\ \text{lb}}\text{[^1]},\quad N_{\text{man}}=180\left(1+\frac{3}{32.2}\right)=\boxed{196.8\ \text{lb}}$$

**2. Vertical circular loop (Ex. 5).** $m=3.0\ \text{kg}$, $R=1.5\ \text{m}$, $v=6.0\ \text{m/s}$. $$W=(3.0)(9.81)=29.43\ \text{N},\quad F_c=\frac{(3.0)(6.0)^2}{1.5}=72.00\ \text{N}$$ $$T_{\text{top}}=72.00-29.43=\boxed{42.6\ \text{N}},\quad T_{\text{bot}}=72.00+29.43=\boxed{101.4\ \text{N}}$$ $$v_{\min}=\sqrt{(9.81)(1.5)}=\boxed{3.84\ \text{m/s}}$$

**3. Rough banked highway curve (Ex. 6b).** $R=600\ \text{ft}$, $\tan\theta=0.18$, $v=60\ \text{mph}=88.00\ \text{ft/s}$. $$\theta+\phi=\arctan!\left(\frac{88.00^2}{(32.2)(600)}\right)=21.842^\circ$$ $$\theta=\arctan(0.18)=10.204^\circ,\quad \phi=21.842^\circ-10.204^\circ=11.638^\circ$$ $$\mu=\tan(11.638^\circ)=\boxed{0.206}$$

**4. Winch power and energy (Ex. 10).** $m=1{,}600\ \text{kg}$, $h=25\ \text{m}$, $t=30\ \text{s}$, $\eta=0.60$. $$U_{\text{out}}=\frac{(1{,}600)(9.81)(25)}{1{,}000}=392.40\ \text{kJ},\quad P_{\text{out}}=\frac{392.40}{30}=\boxed{13.08\ \text{kW}}$$ $$P_{\text{in}}=\frac{13.080}{0.60}=\boxed{21.80\ \text{kW}},\quad E_{\text{in}}=\frac{392.40}{0.60(3{,}600)}=\boxed{0.1817\ \text{kWh}}$$

**5. Spring-launched collar on loop (Ex. 12).** $m=2.0\ \text{kg}$, $k=800\ \text{N/m}$, $\delta=0.40\ \text{m}$, $R=0.80\ \text{m}$. $$V_{e1}=\frac{1}{2}(800)(0.40)^2=64.00\ \text{J},\quad V_{g2}=(2.0)(9.81)(1.60)=31.392\ \text{J}$$ $$T_2=64.00-31.392=32.608\ \text{J}\implies v_{\text{top}}=\sqrt{\frac{2(32.608)}{2.0}}=\boxed{5.71\ \text{m/s}}$$ $$N_{\text{top}}=\frac{(2.0)(5.710)^2}{0.80}-(2.0)(9.81)=81.52-19.62=\boxed{61.9\ \text{N}}$$

**6. 2D oblique impact (Ex. 15).** $m_A=2.0\ \text{kg}$, $v_{A1}=6.0\ \text{m/s}$ at $30^\circ$; $m_B=3.0\ \text{kg}$, $v_{B1}=4.0\ \text{m/s}$ at $120^\circ$; $e=0.75$. $$(v_{A1})_n=5.196,\ (v_{A1})_t=3.000,\ (v_{B1})_n=-2.000,\ (v_{B1})_t=3.464\ \text{m/s}$$ $$2(v_{A2})_n+3(v_{B2})_n=4.392,\quad (v_{B2})_n-(v_{A2})_n=0.75[5.196-(-2.000)]=5.397$$ $$(v_{A2})_n=-2.360\ \text{m/s},\quad (v_{B2})_n=+3.037\ \text{m/s}$$ $$v_{A2}=\boxed{3.82\ \text{m/s}\ @\ 128.2^\circ},\quad v_{B2}=\boxed{4.61\ \text{m/s}\ @\ 48.8^\circ}$$ $$T_1=60.00\ \text{J},\ T_2=46.41\ \text{J}\implies\text{loss}=\boxed{13.59\ \text{J}\ (22.7\%)}$$

**7. Water jet on curved vane (Ex. 16).** $\rho=1{,}000\ \text{kg/m}^3$, $A=0.0020\ \text{m}^2$, $v_j=20\ \text{m/s}$, $60^\circ$ up; $u=5.0\ \text{m/s}$. $$\dot{m}=(1{,}000)(0.0020)(20)=40.0\ \text{kg/s}$$ $$F_x=40.0(20-20\cos 60^\circ)=\boxed{400\ \text{N}},\quad F_y=40.0(0-20\sin 60^\circ)=\boxed{-693\ \text{N}}$$ $$v_{\text{rel}}=20-5.0=15.0\ \text{m/s},\quad \dot{m}_{\text{rel}}=(1{,}000)(0.0020)(15.0)=30.0\ \text{kg/s}$$ $$F_{x,\text{moving}}=(30.0)(15.0)(1-\cos 60^\circ)=\boxed{225\ \text{N}},\quad P=(225)(5.0)=\boxed{1.125\ \text{kW}}$$

## 4. Traps

1. **Double-counting inertia:** Never put $\mathbf{F}_{\text{REF}}$ on the left and $ma$ on the right.
2. **Weight as mass (English):** Divide $\text{lb}_f$ by $g=32.2\ \text{ft/s}^2$ for $ma$, $\frac{1}{2}mv^2$, and $mv$.
3. **Passenger omitted in elevators:** Cable tension REF uses $W_{\text{elev}}+W_{\text{man}}$.
4. **Braking REF sign:** $\mathbf{F}_{\text{REF}}$ opposes acceleration, not velocity; braking forward pushes REF forward.
5. **Tangential vs. centrifugal label:** Capote & Mandawe p. 364 mislabels $ma_t$ as centrifugal force; centrifugal is strictly radial outward ($mv^2/r$).
6. **Unconverted $\omega$:** Convert rpm/rps to $\text{rad/s}$ ($\omega=2\pi N_{\text{rpm}}/60$) before squaring.
7. **Inverted efficiency:** $P_{\text{in}}=P_{\text{out}}/\eta>P_{\text{out}}$, never $\eta P_{\text{out}}$.
8. **Pre-stretched spring work:** Use $-\frac{1}{2}k(s_2^2-s_1^2)$, never $-\frac{1}{2}k(s_2-s_1)^2$.
9. **KE conserved in inelastic impact:** When $e<1$, use impulse-momentum across impact.
10. **Restitution on total 2D speed:** Apply $e$ strictly along the line of impact ($n$-axis).
11. **Single moving vane flow rate:** Use $\dot{m}_{\text{rel}}=\rho A(v_j-u)$, not $\rho A v_j$.
12. **Angular momentum and KE:** Halving a tether radius conserves $\mathbf{H}_O$ but pulling work raises KE.

[^1]: AERC Day 23 p. 5 keys `2,366 lb`, which omits the $180\ \text{lb}$ man's upward inertia: $2{,}000(1+3/32.2)+180=2{,}366.3\ \text{lb}$. Exact tension is $2{,}383.1\ \text{lb}$.
