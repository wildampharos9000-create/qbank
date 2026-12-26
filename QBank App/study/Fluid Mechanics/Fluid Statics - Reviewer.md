---
type: reviewer
area: "Power and Industrial Plant Engineering"
subject: Fluid Mechanics
topic: "Fluid statics & pressure"
drill: fmech-fluid-statics
board-subject: PIPE
tags:
  - fluid-mechanics
  - reviewer
---

# Fluid Statics - Reviewer

> [!abstract] What this lesson asks for
> - Find hydrostatic pressure, convert gauge, vacuum, and absolute scales, and sum layered liquids.
> - Read piezometers, U-tube, differential, and inclined manometers with vertical heights.
> - Solve hydraulic press ratios, barometric altitude, and trapped-air Boyle's law problems.
> - Compute force, center of pressure, hinge reactions, and latch forces on plane surfaces and dams.
> - Resolve hydrostatic force on curved surfaces into horizontal and vertical components.
> - Evaluate buoyancy, apparent weight, floating draft, and metacentric stability.
> - Calculate tilt, pressure, and paraboloid rise in accelerating and rotating containers.

Full treatment, derivations, and all 24 worked examples: [[Fluid Statics]].

## 1. Terms

- **Pressure ($p$):** Compressive normal force per unit area in a static fluid. With no shear stress at rest, pressure is equal in every direction at a point (Pascal's law).
- **Gauge, absolute, and vacuum pressure:** Gauge is measured above local atmosphere; vacuum is how far pressure sits below local atmosphere. Absolute starts from zero vacuum and is never negative.
- **Pressure head ($h$):** Pressure expressed as a vertical liquid column height, $h=p/\gamma$.
- **Barometer:** Inverted mercury tube closed over vapor space that measures local atmospheric pressure.
- **Manometer:** Liquid-column tube (piezometer, U-tube, differential, inclined) balancing pressure differences across vertical elevations.
- **Center of pressure (CP):** Point on a submerged plane where the resultant force acts; always below the centroid (CG).
- **Buoyant force ($F_B$):** Upward force equal to displaced fluid weight (Archimedes' principle), acting through the center of buoyancy $B$.
- **Metacenter ($M$) and metacentric height ($\overline{GM}$):** When a floating body heels, $M$ is where the vertical through shifted $B'$ meets the centerline. Stable when $\overline{GM}>0$ ($M$ above $G$).
- **Forced vortex:** Fluid rotating as a solid body at constant $\omega$, forming a parabolic surface whose vertex drops below rest level by the same amount the rim rises.

>
> [!tip] Quick fact Defaults unless stated: $g=9.81,\text{m/s}^2$, water $\rho=1000,\text{kg/m}^3$, $\gamma_w=9.81,\text{kN/m}^3$ ($62.4,\text{lbf/ft}^3$), mercury $\text{SG}=13.6$, $1,\text{atm}=101.325,\text{kPa}=760,\text{mm Hg}=29.92,\text{in Hg}=14.696,\text{psi}=10.33,\text{m H}_2\text{O}$.

## 2. Formulas

### Pressure, barometer, and hydraulic press

![[3.2-04-absolute-gauge-vacuum.png|420]]
*Absolute, gauge, and vacuum pressure scales relative to local atmospheric pressure.*

$$p=\frac{F}{A}, \qquad p=p_0+\gamma h, \qquad p=p_0+\gamma_w\sum\text{SG}_ih_i$$

$$p_{\text{abs}}=p_{\text{atm}}+p_g=p_{\text{atm}}-p_{\text{vac}}, \qquad p_{\text{atm}}=\gamma_{\text{Hg}}h$$

With vapor pressure $p_v$: $p_{\text{atm}}=\gamma h+p_v$. Hydraulic press: $F_2=F_1(D_2/D_1)^2$, stroke $s_2=s_1(D_1/D_2)^2$ (add $\gamma\Delta h$ if piston levels differ).

- Constant-density air: $\Delta z=\Delta p/(\rho_{\text{air}}g)$.
- Isothermal atmosphere: $\Delta z=(RT/g)\ln(p_1/p_2)$.
- Standard atmosphere: $p=p_0(1-Bz/T_0)^{g/(RB)}$ ($B=6.5,\text{K/km}$, exponent $5.26$).
- Trapped air (absolute $p$): $p_1V_1=p_2V_2$.

### Manometers

![[3.2-05-u-tube-manometer.png|420]]
*Open U-tube manometer balancing a water pipe against an open mercury leg.*

Walk from one end: down adds $\gamma h$, up subtracts $\gamma h$ (vertical heights only; neglect gas columns). Open U-tube: $p=\gamma_mh_m-\gamma_fh_f$. Inclined tube: $\Delta p=\gamma_mL(\sin\theta+a/A)$ ($a/A=0$ if reservoir drop is negligible).

### Plane surfaces and dams

![[3.2-08-plane-surface-center-of-pressure.png|420]]
*Inclined plane surface showing centroid depth $\bar{h}$, slope distance $\bar{y}$, and center of pressure $y_p$.*

$$F=\gamma\bar{h}A=p_cA, \qquad y_p=\bar{y}+\frac{\bar{I}}{A\bar{y}}, \qquad h_p=\bar{h}+\frac{\bar{I}\sin^2\theta}{A\bar{h}}$$

Centroidal $\bar{I}$ in the plate plane: rectangle $bh^3/12$, triangle $bh^3/36$, circle $\pi D^4/64$, semicircle $0.1098R^4$ ($\bar{y}=4R/3\pi$). Vertical rectangle, top at surface: $F=\tfrac{1}{2}\gamma bh^2$ at $2h/3$. Dam per metre width: $F=\tfrac{1}{2}\gamma H^2$ at $H/3$ above base, $M=\gamma H^3/6$.

### Curved surfaces

![[3.2-11-curved-surface-components.png|420]]
*Quarter-circle gate resolved into horizontal force $F_H$ and vertical force $F_V$ through center O.*

$$F_H=\gamma\bar{h}_{\text{proj}}A_{\text{proj}}, \qquad F_V=\gamma V_{\text{above}}, \qquad F=\sqrt{F_H^2+F_V^2}, \qquad \tan\alpha=\frac{F_V}{F_H}$$

$A_{\text{proj}}$ is the vertical projection; $V_{\text{above}}$ is the real or imaginary fluid volume to the free surface. On a circular arc, $F$ passes through the arc center.

### Buoyancy and stability

![[3.2-13-metacentric-height-stability.png|420]]
*Heeling of a floating rectangular body showing $B$, shifted $B'$, $G$, and metacenter $M$.*

$$F_B=\gamma_fV_{\text{disp}}, \qquad W_{\text{app}}=W-F_B, \qquad \frac{V_{\text{disp}}}{V}=\frac{\text{SG}_b}{\text{SG}_f}$$

Weighed in air/water: $\text{SG}=W_{\text{air}}/(W_{\text{air}}-W_{\text{water}})$. Two liquids (fraction $x$ in liquid 2): $\text{SG}_b=x\text{SG}_2+(1-x)\text{SG}_1$.

$$\overline{BM}=\frac{I_{wl}}{V_{\text{disp}}}, \qquad \overline{GM}=KB+\overline{BM}-KG, \qquad M_R=W\overline{GM}\sin\theta$$

Rectangular barge (beam $b$, draft $d$): $KB=d/2$, $\overline{BM}=b^2/(12d)$. Shifted load $w$ by $x$: $\tan\theta=wx/(W\overline{GM})$.

### Rigid-body motion

$$\nabla p=\rho(\vec{g}-\vec{a}), \qquad \tan\theta=\frac{a_x}{g+a_z}, \qquad p=\rho(g+a_z)h$$

Closed tank: $\Delta p=\rho aL$. Forced vortex ($\omega=2\pi N/60$): $z_s=\omega^2r^2/(2g)$, $p=p_0+\rho(\omega^2r^2/2-gz)$. Open cylinder rim-to-vertex height: $z=\omega^2R^2/(2g)$ (wall $+z/2$, axis $-z/2$). Closed cylinder: $\Delta p=\tfrac{1}{2}\rho\omega^2R^2$.

## 3. Worked answers

**1. Layered liquids** Open tank: $2.0,\text{m}$ oil ($\text{SG}=0.85$) over $3.0,\text{m}$ water, $p_{\text{atm}}=101.325,\text{kPa}$. $$p_g=9.81,\text{kN/m}^3[0.85(2.0,\text{m})+1.00(3.0,\text{m})]=46.11,\text{kPa}$$ $$p_{\text{abs}}=46.11,\text{kPa}+101.325,\text{kPa}=147.43,\text{kPa}$$ $$\boxed{p_g=46.1,\text{kPa},\quad p_{\text{abs}}=147.4,\text{kPa}}$$

**2. Open mercury U-tube** Water pipe A, down $0.30,\text{m}$ water, up $0.50,\text{m}$ mercury ($\text{SG}=13.6$) to atmosphere. $$p_A+(9.81,\text{kN/m}^3)(0.30,\text{m})-13.6(9.81,\text{kN/m}^3)(0.50,\text{m})=0$$ $$p_A=66.71,\text{kPa}-2.94,\text{kPa}=63.77,\text{kPa}$$ $$\boxed{p_A=63.8,\text{kPa gauge}}$$

**3. Inclined gate hinged at bottom** Rectangle $L=1.8,\text{m}$, $b=1.2,\text{m}$, $\theta=60^\circ$, top edge $2.4,\text{m}$ deep; find opening force $P$ at top edge. $$\bar{h}=2.4,\text{m}+0.9,\text{m}\sin60^\circ=3.179,\text{m},\quad A=2.16,\text{m}^2$$ $$F=(9.81,\text{kN/m}^3)(3.179,\text{m})(2.16,\text{m}^2)=67.37,\text{kN}$$ $$\bar{y}=\frac{3.179,\text{m}}{\sin60^\circ}=3.671,\text{m},\quad \bar{I}=\frac{(1.2,\text{m})(1.8,\text{m})^3}{12}=0.5832,\text{m}^4$$ $$y_p=3.671,\text{m}+\frac{0.5832,\text{m}^4}{(2.16,\text{m}^2)(3.671,\text{m})}=3.745,\text{m}$$ $$s_{\text{bot}}=\frac{2.4,\text{m}}{\sin60^\circ}+1.8,\text{m}=4.571,\text{m},\quad \text{arm}=4.571,\text{m}-3.745,\text{m}=0.826,\text{m}$$ $$P=\frac{(67.37,\text{kN})(0.826,\text{m})}{1.8,\text{m}}=30.93,\text{kN}$$ $$\boxed{P=30.9,\text{kN}}$$

**4. Quarter-circle gate** $R=2.0,\text{m}$, $b=3.0,\text{m}$, water level with top edge above the arc. $$F_H=(9.81,\text{kN/m}^3)(1.0,\text{m})(2.0,\text{m}\times3.0,\text{m})=58.86,\text{kN}$$ $$V_{\text{above}}=\frac{\pi(2.0,\text{m})^2(3.0,\text{m})}{4}=9.425,\text{m}^3,\quad F_V=(9.81,\text{kN/m}^3)(9.425,\text{m}^3)=92.46,\text{kN}$$ $$F=\sqrt{(58.86,\text{kN})^2+(92.46,\text{kN})^2}=109.6,\text{kN},\quad \alpha=\tan^{-1}!\left(\frac{92.46}{58.86}\right)=57.5^\circ$$ $$\boxed{F=109.6,\text{kN}\text{ at }57.5^\circ}$$

**5. Barge stability and load shift** Barge $20,\text{m}\times6,\text{m}$, draft $1.2,\text{m}$, $KG=2.0,\text{m}$; find $\overline{GM}$, $M_R$ at $8^\circ$, heel for $80,\text{kN}$ shifted $3.0,\text{m}$. $$V=144,\text{m}^3,\quad W=(9.81,\text{kN/m}^3)(144,\text{m}^3)=1412.6,\text{kN}$$ $$KB=0.60,\text{m},\quad \overline{BM}=\frac{(6,\text{m})^2}{12(1.2,\text{m})}=2.50,\text{m}$$ $$\overline{GM}=0.60,\text{m}+2.50,\text{m}-2.00,\text{m}=1.10,\text{m}\text{ (stable)}$$ $$M_R=(1412.6,\text{kN})(1.10,\text{m})\sin8^\circ=216.3,\text{kN}\cdot\text{m}$$ $$\theta=\tan^{-1}!\left(\frac{(80,\text{kN})(3.0,\text{m})}{(1412.6,\text{kN})(1.10,\text{m})}\right)=8.78^\circ$$ $$\boxed{\overline{GM}=1.10,\text{m},\quad M_R=216,\text{kN}\cdot\text{m},\quad \theta=8.8^\circ}$$

**6. Open cylinder spun to rim** $D=0.60,\text{m}$ ($R=0.30,\text{m}$), $H=0.90,\text{m}$, rest depth $h_0=0.55,\text{m}$. $$z=2(0.90,\text{m}-0.55,\text{m})=0.70,\text{m}$$ $$\omega=\frac{\sqrt{2(9.81,\text{m/s}^2)(0.70,\text{m})}}{0.30,\text{m}}=12.35,\text{rad/s}$$ $$N=\frac{(12.353,\text{rad/s})(60,\text{s/min})}{2\pi,\text{rad/rev}}=118.0,\text{rpm}$$ $$\boxed{\omega=12.35,\text{rad/s}\ (118,\text{rpm})}$$

## 4. Traps

- **Gauge vs. absolute:** Use gauge for gates, walls, and dams (atmosphere cancels); use absolute in Boyle's law and gas equations.
- **Vertical heights only:** Slant lengths never enter pressure terms. On inclined manometers, use $L\sin\theta$.
- **Layer-by-layer SG:** Sum $\gamma_w\sum\text{SG}_ih_i$ for each layer's own thickness.
- **Board constants:** Keys mix $9.81$, $9.807$, and $9.8,\text{m/s}^2$; Hg SG $13.6$ and $13.595$; $p_{\text{atm}}=101.325$, $101.3$, or $101,\text{kPa}$. Use stated values; default to $9.81$, $13.6$, and $101.325$.
- **Slope vs. vertical CP:** $y_p$ runs along the plane; vertical depth is $y_p\sin\theta$.
- **Centroidal inertia:** Use $\bar{I}$ about the horizontal centroidal axis in the plate plane, not about the base or surface.
- **Hinge arm:** Measure from the hinge to the CP, never to the centroid.
- **Triangle orientation:** Apex at surface: CG at $2h/3$, CP at $3h/4$. Base at surface: CG at $h/3$, CP at $h/2$.
- **Curved surface volume:** $F_H$ uses vertical projection; $F_V$ uses the volume to the free surface, even if imaginary.
- **Stability inertia axis:** Cube the beam ($Lb^3/12$) for roll about the long axis.
- **Rotating tanks:** Convert rpm to rad/s before $\omega^2R^2/(2g)$; the wall rises half of $z$ above rest level.
- **Trapped air:** Air pressure equals hydrostatic pressure at the inner water level, not the bell rim.
