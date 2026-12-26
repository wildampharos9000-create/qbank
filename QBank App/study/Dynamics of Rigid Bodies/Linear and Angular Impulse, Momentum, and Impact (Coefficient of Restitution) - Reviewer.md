---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Dynamics of Rigid Bodies
topic: "Kinetics, work-energy & momentum" sub"
drill: dyn-linear-and-angular-impulse-momentum
topic: "Impulse & momentum"
board-subject: MESL
tags:
  - dynamics-of-rigid-bodies
  - impulse-momentum
  - impact
  - coefficient-of-restitution
  - angular-momentum
  - eccentric-impact
  - reviewer
---

# Linear and Angular Impulse, Momentum, and Impact (Coefficient of Restitution) - Reviewer

> [!abstract] What this lesson asks for
> - Linear impulse, average force, $F(t)$ area, and English $g_c=32.2$ conversions.
> - Momentum conservation in recoil, coupling, and two-body center-of-mass shift.
> - Direct central impact: $v_c$, final velocities using $e$, phase impulses, and energy loss.
> - Ballistic pendulum (two stages) and multi-bounce drop series ($h_n$, $S_{\text{total}}$, $t_{\text{total}}$).
> - 2D oblique impact ($n$-$t$ axes) and smooth-floor rebound angle conventions.
> - Fluid jets (stationary, single moving vane, Pelton series), conveyors, and vertical rockets.
> - Angular impulse-momentum, rolling contact about $C$, and eccentric impact with center of percussion $q$.

Full treatment: [[Linear and Angular Impulse, Momentum, and Impact (Coefficient of Restitution)]].

## 1. Terms

- **Linear momentum ($\mathbf{L}$ or $\mathbf{P}$):** Mass times velocity, $\mathbf{L}=m\mathbf{v}$ ($\text{N}\cdot\text{s}$ or $\text{lb}_f\cdot\text{s}$).
- **Linear impulse ($\mathbf{I}$):** Signed area under $F(t)$ over $t_1$ to $t_2$.
- **Impulsive force:** Large, brief force ($\Delta t\approx10^{-3}\text{ s}$) giving finite impulse (contact or explosive force).
- **Non-impulsive force:** Moderate force whose impulse vanishes as $\Delta t\to0$ (weight, light spring, drag).
- **Direct central impact:** Mass centers and initial velocities all lie on the line of impact ($n$-axis).
- **Deformation and restitution:** Compression runs from $t_1$ to shared velocity $v_c$ at $t_c$; recovery runs from $t_c$ to $t_2$.
- **Coefficient of restitution ($e$):** Ratio of restitution impulse to deformation impulse ($0\le e\le1$).
- **Oblique central impact:** Initial velocities meet the $n$-axis at an angle; smooth contact leaves $t$-components unchanged.
- **Angular momentum ($\mathbf{H}_O$):** Moment of linear momentum about $O$, $\mathbf{H}_O=\mathbf{r}\times m\mathbf{v}$ ($\text{kg}\cdot\text{m}^2\text{/s}$).
- **Eccentric impact:** Line of impact misses the mass centers of one or both colliding bodies.
- **Center of percussion ($q$):** Impact point on a pivoted body causing zero pin impulse ($\int O_x,dt=0$).

| Regime | $e$ | Motion after impact | Kinetic energy |
| :---- | :---- | :---- | :---- |
| Perfectly elastic | $1$ | Separation equals approach speed | Conserved |
| Inelastic | $0<e<1$ | Reduced separation speed | Partially lost |
| Perfectly plastic | $0$ | Bodies stick together at $v_c$ | Maximum loss |

## 2. Formulas

### Linear impulse and momentum

$$m\mathbf{v}_1+\sum\int_{t_1}^{t_2}\mathbf{F},dt=m\mathbf{v}_2,\quad \mathbf{I}=\mathbf{F}_{\text{avg}}\Delta t,\quad L=\frac{W}{g}v$$

Divide $\text{lb}_m$ or $\text{lb}f$ by $g_c=32.2\text{ ft/s}^2$ for English momentum. With zero external impulse: $\sum m_i\mathbf{v}{i1}=\sum m_i\mathbf{v}_{i2}$, and from rest $m_1\Delta x_1+m_2\Delta x_2=0$ (weights $W_i$ may replace $m_i$).

![[dyn-imp-01-impulse-force-time.webp|420]]
*Trapezoidal braking $F(t)$ area versus $F_{\text{avg}}$ (left) and two-barge center-of-mass invariance (right).*

### Direct impact, ballistic pendulum, and bounce series

$$v_c=\frac{m_Av_{A1}+m_Bv_{B1}}{m_A+m_B},\quad e=\frac{\int R,dt}{\int P,dt}=\frac{v_{B2}-v_{A2}}{v_{A1}-v_{B1}}$$

$$\Delta T_{\text{loss}}=\frac{1}{2}\frac{m_Am_B}{m_A+m_B}(1-e^2)(v_{A1}-v_{B1})^2$$

Ballistic pendulum: impact gives $v_f=\frac{W_bv_b}{W_b+W_{\text{blk}}}$; swing gives $h=\frac{v_f^2}{2g}$ and $\cos\theta_{\max}=1-\frac{h}{L}$.

Fixed-floor drop from $h_0$:

$$e=\sqrt{\frac{h_1}{h_0}},\quad h_n=e^{2n}h_0,\quad S_{\text{total}}=h_0\frac{1+e^2}{1-e^2},\quad t_{\text{total}}=\sqrt{\frac{2h_0}{g}}\frac{1+e}{1-e}$$

![[dyn-imp-02-direct-impact-phases.webp|420]]
*Deformation and restitution impulses across $t_c$ (left) and bounce height decay $h_n=e^{2n}h_0$ (right).*

### Oblique impact and wall rebound

Smooth 2D impact: $(v_{A2})_t=(v_{A1})_t$, $(v_{B2})_t=(v_{B1})_t$; apply 1D momentum and restitution along $n$.

Floor rebound: $e=\tan\theta\cot\beta$ for angles from the **floor** (Capote & Mandawe); $e=\tan\alpha_1/\tan\alpha_2$ for angles from the **normal** (Hibbeler).

![[dyn-imp-03-oblique-impact-rebound.webp|420]]
*Oblique impact on $n$-$t$ axes (left) and floor- versus normal-referenced rebound angles (right).*

### Fluid jets, conveyors, and rockets

$$\mathbf{F}_{\text{on vane}}=\dot{m}(\mathbf{v}_{\text{in}}-\mathbf{v}_{\text{out}}),\quad F_x=\dot{m}_{\text{eff}}v_{\text{rel}}(1-\cos\theta_{\text{def}}),\quad F_y=-\dot{m}_{\text{eff}}v_{\text{rel}}\sin\theta_{\text{def}}$$

With $v_{\text{rel}}=v_j-u$: single moving vane uses $\dot{m}_{\text{rel}}=\rho A(v_j-u)$ (max power at $u=v_j/3$); Pelton series uses $\dot{m}=\rho Av_j$ (max power at $u=v_j/2$).

Conveyor accretion: $F=\dot{m}_{\text{in}}v$, $P=\dot{m}_{\text{in}}v^2$ (half becomes kinetic energy, half heat). Rocket ($t_b=(m_0-m_f)/\dot{m}_e$):

$$T=\dot{m}_ev_e,\quad v_{\text{burnout}}=v_0+v_e\ln!\left(\frac{m_0}{m_f}\right)-gt_b$$

![[dyn-imp-04-jet-vane-rocket.webp|420]]
*$150^\circ$ vane control volume (left) and Tsiolkovsky rocket speed ratio with gravity loss (right).*

### Angular momentum and eccentric impact

$$(\mathbf{H}_O)_1+\sum\int_{t_1}^{t_2}\mathbf{M}_O,dt=(\mathbf{H}_O)_2,\quad H_O=mrv\sin\phi$$

Rigid body: $H_G=I_G\omega$; fixed pivot $H_O=I_O\omega$; rolling without slipping about contact $C$, $H_C=I_C\omega=(I_G+mR^2)\omega$.

![[dyn-imp-05-angular-momentum-rigid.webp|420]]
*Particle angular momentum arm $d=r\sin\phi$ (left) and rolling spool about contact point $C$ (right).*

Eccentric impact on a stationary pivoted body struck at distance $d$ from $O$ (end-pivoted uniform rod: $q=\frac{2}{3}L$):

$$\omega_2=\frac{m_sv_{s1}d(1+e)}{I_O+m_sd^2},\quad v_{s2}=d\omega_2-ev_{s1},\quad q=\frac{I_O}{m\bar{r}}=\bar{r}+\frac{k_G^2}{\bar{r}},\quad \frac{\int O_x,dt}{\int F,dt}=\frac{d}{q}-1$$

![[dyn-imp-06-eccentric-impact-percussion.webp|420]]
*Pivoted slender bar with $G$ and $P$ at $q=\frac{2}{3}L$ (left) and pin impulse ratio crossing zero at $d/L=2/3$ (right).*

## 3. Worked answers

**1. Braking impulse and English projectile (Ex. 1)** Given: (a) $1{,}200\text{ kg}$, $18.0\text{ m/s}$, trapezoid $0\to10.0\text{ kN}$ ($0.40\text{ s}$), hold ($0.80\text{ s}$), drop ($0.40\text{ s}$); (b) $40\text{ lb}_m$, $420\text{ mi/h}$, $\Delta t=0.025\text{ s}$.

- $I_{\text{brake}}=\frac{1}{2}(10{,}000)(0.40)+10{,}000(0.80)+\frac{1}{2}(10{,}000)(0.40)=12{,}000\text{ N}\cdot\text{s}$
- $v_2=\frac{1{,}200(18.0)-12{,}000}{1{,}200}=\boxed{8.00\text{ m/s}}$, $F_{\text{avg}}=\frac{12{,}000}{1.60}=\boxed{7.50\text{ kN}}$
- $v=420\times\frac{5{,}280}{3{,}600}=616.0\text{ ft/s}$, $m=\frac{40}{32.2}=1.2422\text{ slug}$
- $L=1.2422(616.0)=\boxed{765.2\text{ lb}_f\cdot\text{s}}$, $F_{\text{avg}}=\frac{765.2}{0.025}=\boxed{30.6\text{ kips}}$

**2. Direct central impact (Ex. 3)** Given: $m_A=4.0\text{ kg}$, $v_{A1}=+8.0\text{ m/s}$; $m_B=6.0\text{ kg}$, $v_{B1}=-2.0\text{ m/s}$; $e=0.65$.

- $v_c=\frac{4.0(8.0)+6.0(-2.0)}{10.0}=\boxed{+2.00\text{ m/s}}$
- $v_{B2}-v_{A2}=0.65[8.0-(-2.0)]=6.50\text{ m/s}$, $4.0v_{A2}+6.0(v_{A2}+6.50)=20.0$
- $v_{A2}=\boxed{-1.90\text{ m/s}}$, $v_{B2}=\boxed{+4.60\text{ m/s}}$
- $I_{\text{def}}=4.0(8.0-2.0)=\boxed{24.0\text{ N}\cdot\text{s}}$, $I_{\text{rest}}=4.0(2.0+1.90)=\boxed{15.6\text{ N}\cdot\text{s}}$
- $\Delta T_{\text{loss}}=\frac{1}{2}\left(\frac{24}{10}\right)(1-0.65^2)(10.0)^2=\boxed{69.3\text{ J}}$ ($49.5\%$)

**3. Ballistic pendulum and bounce series (Ex. 4)** Given: (a) $W_b=5.0\text{ N}$, $v_b=320\text{ m/s}$, $W_{\text{blk}}=500\text{ N}$, $L=1.80\text{ m}$; (b) $h_0=2.50\text{ m}$, $e=0.80$.

- $v_f=\frac{5.0(320)}{505}=3.1683\text{ m/s}$, $h=\frac{3.1683^2}{2(9.81)}=\boxed{51.2\text{ cm}}$
- $\theta_{\max}=\cos^{-1}!\left(1-\frac{0.5116}{1.80}\right)=\boxed{44.3^\circ}$ (KE loss: $99.0\%$)
- $h_1=0.80^2(2.50)=\boxed{1.60\text{ m}}$, $h_3=0.80^6(2.50)=\boxed{0.655\text{ m}}$
- $S_{\text{total}}=2.50\left(\frac{1.64}{0.36}\right)=\boxed{11.39\text{ m}}$, $t_{\text{total}}=\sqrt{\frac{5.00}{9.81}}\left(\frac{1.80}{0.20}\right)=\boxed{6.43\text{ s}}$

**4. Oblique floor rebound (Ex. 5)** Given: $v_1=15.0\text{ m/s}$, $\beta=35^\circ$ from floor, $e=0.75$.

- $(v_2)_t=15.0\cos35^\circ=+12.287\text{ m/s}$, $(v_2)_n=0.75(15.0\sin35^\circ)=+6.453\text{ m/s}$
- $\theta=\tan^{-1}(0.75\tan35^\circ)=\boxed{27.7^\circ}$, $v_2=\sqrt{12.287^2+6.453^2}=\boxed{13.9\text{ m/s}}$

**5. Water jet on $150^\circ$ vane and Pelton wheel (Ex. 7)** Given: $\rho=1{,}000\text{ kg/m}^3$, $d=0.040\text{ m}$, $v_j=30.0\text{ m/s}$, $\theta_{\text{def}}=150^\circ$, $u=12.0\text{ m/s}$.

- $A=\frac{\pi(0.040)^2}{4}=1.2566\times10^{-3}\text{ m}^2$, $\dot{m}=1{,}000Av_j=37.70\text{ kg/s}$
- Stationary: $F_x=37.70(30.0)(1-\cos150^\circ)=\boxed{2.11\text{ kN}}$, $F_y=-37.70(30.0)\sin150^\circ=\boxed{-566\text{ N}}$, $|\mathbf{F}|=\boxed{2.19\text{ kN}}$
- Pelton ($v_{\text{rel}}=18.0\text{ m/s}$): $F_x=37.70(18.0)(1.8660)=\boxed{1.27\text{ kN}}$, $P=1{,}266.3(12.0)=\boxed{15.2\text{ kW}}$

**6. Eccentric impact on pivoted bar (Ex. 11)** Given: $m_b=6.0\text{ kg}$, $L=1.20\text{ m}$, $m_s=0.40\text{ kg}$, $v_{s1}=15.0\text{ m/s}$, $d=1.00\text{ m}$, $e=0.50$.

- $I_O=\frac{1}{3}(6.0)(1.20)^2=2.880\text{ kg}\cdot\text{m}^2$, $q=\frac{2.880}{6.0(0.60)}=\boxed{0.800\text{ m}}$
- $\omega_2=\frac{0.40(15.0)(1.00)(1.50)}{2.880+0.40(1.00)^2}=\boxed{2.74\text{ rad/s}}$ (CCW), $v_{s2}=1.00(2.7439)-0.50(15.0)=\boxed{-4.76\text{ m/s}}$
- $\int F,dt=0.40(15.0+4.756)=\boxed{7.90\text{ N}\cdot\text{s}}$, $\int O_x,dt=6.0(0.60)(2.7439)-7.902=\boxed{+1.98\text{ N}\cdot\text{s}}$

## 4. Traps

1. **Forgetting $g_c=32.2$:** Using $\text{lb}_m$ directly inflates English momentum and force by $32.2$.
2. **Dropping rebound signs:** Going from $-10$ to $+6\text{ m/s}$ gives $\Delta v=+16\text{ m/s}$, not $4\text{ m/s}$.
3. **Conserving KE during embedding:** Plastic impact loses $\frac{M}{m_b+M}$ of KE; use momentum first, then energy for the swing.
4. **Using $e=h_1/h_0$:** Height scales with $v^2$, so $e=\sqrt{h_1/h_0}$.
5. **Mixing angle references:** $e=\tan\theta\cot\beta$ uses floor angles; normal angles invert to $e=\tan\alpha_1/\tan\alpha_2$.
6. **Applying $e$ to total 2D speeds:** Restitution applies only along the normal ($n$-axis).
7. **Sign error above $90^\circ$:** For $150^\circ$, $1-\cos150^\circ=1.866$, not $0.134$.
8. **Swapping single-vane and Pelton flow rates:** Single vane uses $\rho A(v_j-u)$; Pelton series uses $\rho Av_j$.
9. **Conveyor power error:** Belt power is $\dot{m}v^2$, twice the ore KE rate $\frac{1}{2}\dot{m}v^2$.
10. **Conserving KE in clutches or pull-in:** Angular momentum is conserved, not rotational KE.
11. **Conserving linear momentum on a pivoted bar:** Pin reaction $\int O_x,dt$ breaks it; conserve $H_O$.
12. **Using $v_G$ instead of $v_C$ in restitution:** Contact point moves at $v_C=d\omega_2$, not $\bar{r}\omega_2$.
