---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Fluid Mechanics
topic: "Fluid flow & energy equations"
drill: fmech-fluid-kinematics-bernoulli-energy
board-subject: PIPE
tags:
  - fluid-mechanics
  - reviewer
---

# Fluid Kinematics, Bernoulli, Energy and Momentum - Reviewer

> [!abstract] What this lesson asks for
> - Distinguish Lagrangian vs. Eulerian views, local vs. convective acceleration, streamlines/pathlines/streaklines, and flow classifications.
> - Solve continuity for pipes, junctions, tube banks, tanks, and compressible ducts, with unit conversions.
> - Apply Bernoulli's equation to converging channels, Torricelli jets, siphons, and stagnation points.
> - Solve the general energy equation with pump/turbine head, head loss, HGL/EGL, and power in kW or hp.
> - Compute forces on bends, nozzles, stationary vanes, and moving vanes, plus jet power, thrust, and Euler head.

Full treatment, derivations and every worked step: [[Fluid Kinematics, Bernoulli, Energy and Momentum]].

## 1. Terms

- **Lagrangian description:** Follows one fluid particle (a system) through time and space.
- **Eulerian description:** Watches fixed points in space and records velocity and pressure fields; standard in pipe and machine problems.
- **Material derivative:** Total particle acceleration: local ($\partial\vec{V}/\partial t$, zero if steady) plus convective ($(\vec{V}\cdot\nabla)\vec{V}$, zero if uniform).
- **Streamline, pathline, streakline:** Instantaneous tangent to velocity, single-particle track, and locus of particles released from a fixed point. Identical in steady flow.
- **Control volume (CV):** Fixed region with a control surface crossed by fluid, analysed via the Reynolds transport theorem.
- **Ideal fluid:** Frictionless, inviscid, incompressible fluid. Bernoulli holds along a streamline for steady, incompressible, inviscid flow with no shaft work or heat transfer.
- **Hydraulic radius / diameter:** $R_H=A/P_{\text{wet}}$; $D_h=4R_H$ replaces $D$ in non-circular ducts.
- **Mach number ($Ma$):** $V/a$. Below $Ma\approx0.3$ (102 m/s in 15 °C air), treat gas as incompressible.
- **Stagnation pressure ($p_0$):** Static plus dynamic pressure at rest. Pitot tubes read $p_0$; piezometers read static pressure.
- **EGL / HGL:** EGL is $p/\gamma+V^2/2g+z$; HGL is $p/\gamma+z$, lying $V^2/2g$ below EGL.

| Pair | Key distinction |
| :---- | :---- |
| Steady / unsteady | Point properties constant / vary with time |
| Uniform / non-uniform | Velocity constant / varies along path |
| Laminar / turbulent | Board limit $Re\le2000$ laminar; transition 2300 to 4000 |
| Compressible / incompressible | Density varies / constant |
| Rotational / irrotational | Particles spin / do not spin about own axes |

## 2. Formulas

Constants: $g=9.81\text{ m/s}^2$, $\rho_w=1000\text{ kg/m}^3$, $\gamma_w=9.81\text{ kN/m}^3$, $p_{\text{atm}}=101.325\text{ kPa}$, $1\text{ hp}=746\text{ W}$, $1\text{ US gal}=3.785\text{ L}$, $1\text{ m}^3/\text{s}=15,850\text{ US gpm}$.

**Kinematics** $$a_x=\frac{\partial u}{\partial t}+u\frac{\partial u}{\partial x}+v\frac{\partial u}{\partial y}+w\frac{\partial u}{\partial z},\quad a_n=\frac{V^2}{R},\quad\frac{\partial p}{\partial n}=\rho\frac{V^2}{R}$$ Streamline: $dx/u=dy/v=dz/w$. $Re=\rho VD/\mu=VD/\nu$. $Ma=V/a$, $a=\sqrt{kRT}$ (gas) or $\sqrt{E/\rho}$ (liquid).

**Continuity and Bernoulli** $$\dot{m}=\rho AV=\rho Q,\quad A_1V_1=A_2V_2\ (D_1^2V_1=D_2^2V_2),\quad\rho_1A_1V_1=\rho_2A_2V_2$$ $$\frac{p}{\gamma}+\frac{V^2}{2g}+z=\text{const}\ (\text{m}),\qquad p+\frac{1}{2}\rho V^2+\rho gz=\text{const}\ (\text{Pa})$$ Tank: $A,dh/dt=Q_{\text{in}}-Q_{\text{out}}$. Torricelli: $V=\sqrt{2(p_1/\rho+gh)}$. Pitot: $p_0=p+\tfrac{1}{2}\rho V^2$, $V=\sqrt{2g,\Delta h}$. Air ($k=1.4$): $p_0/p=(1+0.2Ma^2)^{3.5}$.

![[3.3-05-bernoulli-egl-hgl-taper.png|420]]
*Frictionless contraction: EGL stays level while velocity head rises and HGL falls.*

![[3.3-06-torricelli-siphon.png|420]]
*Torricelli jet (left) and siphon (right): outlet sets speed; summit has lowest pressure.*

**Energy Equation** $$\frac{p_1}{\gamma}+\alpha_1\frac{V_1^2}{2g}+z_1+h_p=\frac{p_2}{\gamma}+\alpha_2\frac{V_2^2}{2g}+z_2+h_t+h_L$$ Pump: $P_w=\gamma Qh_p$, shaft $=P_w/\eta_p$. Turbine: $P_w=\gamma Qh_t$, shaft $=\eta_tP_w$. Flange gauges: $h_p=(p_d-p_s)/\gamma+(V_d^2-V_s^2)/2g+(z_d-z_s)$. $\alpha=2.0$ (laminar), $\approx1.05$ (turbulent), board sets $\alpha=1$. $h_f=f(L/D)(V^2/2g)$, $h_m=K(V^2/2g)$, $S=h_L/L$.

![[3.3-08-energy-equation-pump-hgl-egl.png|420]]
*Pump between reservoirs: EGL drops with loss, jumps by $h_p$, and falls to B.*

**Momentum and Moment of Momentum** $$\sum\vec{F}=\sum\dot{m}\vec{V}_{\text{out}}-\sum\dot{m}\vec{V}_{\text{in}},\qquad T=\dot{m}(r_2V_{t2}-r_1V_{t1})$$

- Normal plate: $F=\rho QV=\rho AV^2$. Jet power: $P=\tfrac{1}{2}\rho QV^2=\tfrac{1}{2}\rho AV^3$.
- Vane (turn $\theta$): $F_x=\rho QV(1-\cos\theta)$, $F_y=\rho QV\sin\theta$; 180° vane $=2\rho AV^2$.
- Inclined plate (angle $\phi$): $F_n=\rho QV\sin\phi$.
- Single moving vane ($u$): $F=\rho A(V-u)^2(1-\cos\theta)$, $P=Fu$ (peak $u/V=1/3$).
- Series of vanes: $F=\rho AV(V-u)(1-\cos\theta)$, $\eta=2x(1-x)(1-\cos\theta)$, $x=u/V$ (peak $0.5$).
- Thrust: $T=\dot{m}(V_e-V_i)+(p_e-p_a)A_e$; $\eta_p=2V_b/(V_b+V_e)$.
- Sprinkler: $T=\rho Qr(V_r-\omega r)$, $\omega_{\text{free}}=V_r/r$. Euler head: $h=(U_2V_{t2}-U_1V_{t1})/g$.

![[3.3-09-bend-control-volume.png|420]]
*Control volume for a reducing 90-degree bend with pressure and reaction forces.*

![[3.3-10-stationary-vanes.png|420]]
*Normal plate, 180-degree vane, and inclined plate: reversing the jet doubles the force.*

![[3.3-11-moving-vane-power.png|420]]
*Power ratio vs. $u/V$ for series (peak 0.5) and single vane (peak 1/3).*

## 3. Worked answers

**1. Tube bank continuity** (12 tubes, $D=25\text{ mm}$, oil $\rho=850\text{ kg/m}^3$, $V=3.0\text{ m/s}$)

- $A_1=\tfrac{\pi}{4}(0.025)^2=4.909\times10^{-4}\text{ m}^2$
- $Q=12A_1V=0.01767\text{ m}^3/\text{s}=17.67\text{ L/s}=280.1\text{ US gpm}$
- $\dot{m}=(850\text{ kg/m}^3)(0.01767\text{ m}^3/\text{s})=15.02\text{ kg/s}$
- Answer: $\boxed{Q=17.7\text{ L/s (280 gpm)},\ \dot{m}=15.0\text{ kg/s}}$

**2. Pressurized tank Torricelli jet** ($h=2.5\text{ m}$, $d=40\text{ mm}$, $p_1=150\text{ kPa g}$)

- $V_2=\sqrt{2(150,000/1000+9.81\times2.5)}=18.683\text{ m/s}$
- $Q=\tfrac{\pi}{4}(0.040)^2(18.683)=0.02348\text{ m}^3/\text{s}=23.48\text{ L/s}$
- Answer: $\boxed{V=18.7\text{ m/s},\ Q=23.5\text{ L/s}}$

**3. Siphon** ($d=50\text{ mm}$, outlet 3.0 m below surface, summit 1.5 m above)

- $V=\sqrt{2(9.81)(3.0)}=7.672\text{ m/s}$; $Q=\tfrac{\pi}{4}(0.050)^2(7.672)=15.06\text{ L/s}$
- $p_s/\gamma=-(1.5+3.0)=-4.5\text{ m}$; $p_s=-4.5(9.81)=-44.15\text{ kPa g}$ (57.18 kPa abs)
- Answer: $\boxed{V=7.67\text{ m/s},\ Q=15.1\text{ L/s},\ p_s=-44.1\text{ kPa g}}$

**4. Pump from flange gauges** ($Q=0.030\text{ m}^3/\text{s}$, $p_s=-30\text{ kPa}$, $p_d=250\text{ kPa}$, $\Delta z=0.80\text{ m}$, $D_s=150\text{ mm}$, $D_d=100\text{ mm}$, $\eta=70\%$)

- $V_s=1.698\text{ m/s}$, $V_d=3.820\text{ m/s}$
- $h_p=(250-(-30))/9.81+(3.820^2-1.698^2)/19.62+0.80=29.94\text{ m}$
- $P_w=9.81(0.030)(29.94)=8.811\text{ kW}$; $P_{\text{motor}}=8.811/0.70=12.59\text{ kW}=16.9\text{ hp}$
- Answer: $\boxed{h_p=29.9\text{ m},\ P_{\text{motor}}=12.6\text{ kW (16.9 hp)}}$

**5. Reducing 90-degree bend** ($Q=0.200\text{ m}^3/\text{s}$, $D_1=300\text{ mm}$, $D_2=150\text{ mm}$, $p_1=200\text{ kPa g}$)

- $V_1=2.829\text{ m/s}$, $V_2=11.318\text{ m/s}$; $p_2=200+0.5(1000)(V_1^2-V_2^2)/1000=139.96\text{ kPa g}$
- $p_1A_1=14.137\text{ kN}$, $p_2A_2=2.473\text{ kN}$, $\dot{m}=200\text{ kg/s}$
- $R_x=-200(2.829)/1000-14.137=-14.703\text{ kN}$; $R_y=200(11.318)/1000+2.473=4.737\text{ kN}$
- $F_{\text{bend}}=(-R_x,-R_y)=(14.70,-4.74)\text{ kN}$; $|F|=15.45\text{ kN}$ at $17.9^\circ$ below $+x$
- Answer: $\boxed{p_2=140\text{ kPa g},\ F=15.45\text{ kN at }17.9^\circ\text{ below }+x}$

**6. Moving vane vs. series** ($d=40\text{ mm}$, $V=25\text{ m/s}$, $u=10\text{ m/s}$, $\theta=150^\circ$)

- $A=1.2566\times10^{-3}\text{ m}^2$; $1-\cos150^\circ=1.8660$; $P_{\text{jet}}=0.5(1000)A(25)^3=9.817\text{ kW}$
- Single: $F=1000A(15)^2(1.8660)=527.6\text{ N}$; $P=5.276\text{ kW}$ ($\eta=53.7\%$)
- Series: $F=1000A(25)(15)(1.8660)=879.3\text{ N}$; $P=8.793\text{ kW}$ ($\eta=89.6\%$)
- Answer: $\boxed{\text{Single: }528\text{ N, }5.28\text{ kW};\ \text{Series: }879\text{ N, }8.79\text{ kW}}$

**7. Euler pump head** ($N=1450\text{ rpm}$, $r_2=0.150\text{ m}$, $V_{t2}=0.70U_2$, $Q=0.030\text{ m}^3/\text{s}$)

- $\omega=1450(2\pi)/60=151.84\text{ rad/s}$; $U_2=22.78\text{ m/s}$; $V_{t2}=15.94\text{ m/s}$
- $h=U_2V_{t2}/g=37.02\text{ m}$; $T=\rho Qr_2V_{t2}=71.7\text{ N}\cdot\text{m}$; $P=T\omega=10.89\text{ kW}$
- Answer: $\boxed{h=37.0\text{ m},\ T=71.7\text{ N}\cdot\text{m},\ P=10.9\text{ kW}}$

## 4. Traps

1. **Gauge vs. absolute:** Use gauge for free jets and open surfaces; mixing creates a 101.3 kPa (10.3 m) error.
2. **Velocity head:** $V^2/2g$, not $V^2/g$. Energy per unit mass uses $V^2/2$.
3. **Bernoulli with loss:** Whenever $h_L$ is given, use the general energy equation.
4. **Pump and turbine signs:** Add $h_p$ on the inlet side; put $h_t$ and $h_L$ on the outlet side. Negative suction adds to $p_d-p_s$.
5. **Jet power vs. force:** Plate force is $\rho AV^2$; jet power is $\tfrac{1}{2}\rho AV^3$.
6. **Moving vane flow:** Single vane intercepts $\rho A(V-u)$; series of vanes intercepts $\rho AV$.
7. **Bend force direction:** Pipe force opposes fluid force. Outlet pressure $p_2A_2$ pushes against outgoing flow.
8. **Siphon drop:** Measure $h$ from upstream surface to outlet, not summit.
9. **Steady acceleration:** Convective acceleration exists in steady non-uniform flow.
10. **Hydraulic diameter:** $R_H=D/4$ for full circular pipe; $D_h=4R_H$ in $Re$.
11. **Reynolds limits:** Board reviewer lists $Re\le2000$ for laminar (printing 2000 for all rows); textbooks put transition at 2300 to 4000.[^1]
12. **Minor-loss default:** Reviewer's $K=0.5$ applies to sharp entrances only; submerged exit is $K=1.0$.[^2]
13. **Units:** $1\text{ hp}=746\text{ W}$, $1\text{ US gal}=3.785\text{ L}$, $g=9.81\text{ m/s}^2$. Convert mixed units before $\gamma Qh$.
14. **Compressibility:** Incompressible equations hold below $Ma\approx0.3$.

[^1]: PIPE Reviewer prints 2000 for laminar, transition, and turbulent bounds; textbooks and the roadmap take 2300 as critical *(PIPE Reviewer, Day 5 lesson, p. 35)*.

[^2]: PIPE Reviewer gives $k=0.5$ when unspecified, valid for sharp entrances only *(PIPE Reviewer, Day 5 lesson, p. 49)*.
