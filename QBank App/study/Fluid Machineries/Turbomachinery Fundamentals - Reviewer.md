---
type: reviewer
area: "Power and Industrial Plant Engineering"
subject: Fluid Machineries
topic: "Pumps"
drill: fmach-turbomachinery-fundamentals
board-subject: PIPE
tags:
  - fluid-machineries
  - turbomachinery
  - reviewer
---

# Turbomachinery Fundamentals - Reviewer

> [!abstract] What this lesson asks for
> - Classify turbomachines vs. positive displacement machines by energy transfer, flow path, and fluid compressibility.
> - Solve velocity triangles and Euler's equation, including slip and hydraulic efficiency.
> - Identify degree of reaction ($R=0$ impulse, $R=0.5$ symmetrical) and blade-angle ($\beta_2$) curve shape.
> - Scale flow, head, power, and $\text{NPSH}_R$ via similarity, affinity laws, and unit quantities.
> - Compute pump and turbine specific speeds (US, metric, SI) and select type, stages, or poles.

Full treatment, derivations and every worked step: [[Turbomachinery Fundamentals]].

## 1. Terms

- **Turbomachine:** Transfers energy continuously between rotating blades and flowing fluid by changing angular momentum. Fixes head ($\approx U^2/g$ at shutoff); pressure stops rising at shutoff head if the discharge valve closes.
- **Positive displacement machine:** Traps a fixed volume per cycle (piston, gear, vane, screw). Flow stays nearly constant against pressure, requiring a relief valve.
- **Absorbing vs. producing:** Absorbing adds energy (pumps, fans, blowers, compressors); producing extracts energy (hydraulic, steam, gas, wind turbines).
- **Flow path:** In the meridional plane, **radial** changes radius sharply ($r_2\gg r_1$, high head, small flow); **mixed** changes moderately (Francis); **axial** keeps radius nearly constant ($r_2\approx r_1$, low head, large flow).

![[5.1-02-flow-paths.png|420]]
*Meridional sections of radial, mixed, and axial rotors. Turbomachinery Fundamentals, Section 1.2.*

- **Velocity triangle:** Closes absolute velocity $\vec V$ (ground), blade velocity $\vec U$ (tangent), and relative velocity $\vec W$ (tangent to blade). Meridional $V_m$ carries flow; whirl $V_u$ carries angular momentum.
- **Outlet blade angle ($\beta_2$):** From tangent opposite $U$. Backward ($\beta_2<90^\circ$) gives falling, stable head and high efficiency; radial ($\beta_2=90^\circ$) is flat; forward ($\beta_2>90^\circ$) rises unstably with high exit kinetic energy.
- **Slip ($\sigma$):** With finite blades $Z$, a passage eddy turns flow backward so actual exit whirl $V_{u2}'<V_{u2\infty}$; $\sigma=V_{u2}'/V_{u2\infty}<1$.
- **Degree of reaction ($R$):** Static-head share of rotor energy transfer. $R=0$ is impulse ($W_1=W_2$, Pelton); $R=0.5$ is symmetrical ($V_1=W_2$, $V_2=W_1$, Parsons and axial compressors).
- **Homologous points:** Points on geometrically similar machines at equal $\phi$, giving equal $\psi$, $\lambda$, and $\eta$ (neglecting Reynolds effects).
- **Specific speed ($N_s$):** Shape number at BEP. Low $N_s$: radial pumps (500 to 4000 US) or Pelton; mid: mixed pumps (4000 to 9000) or Francis; high: axial pumps (>9000) or Kaplan.
- **Unit quantities:** Performance reduced to unit head (1 m or 1 ft) to compare model and prototype turbines.
- **Thoma number ($\sigma$) and suction specific speed ($S$):** Cavitation similarity numbers. Safe when $\sigma=\text{NPSH}_A/H>\sigma_c=\text{NPSH}_R/H$; typical eye design $S=8000$ to 11,000 US.

>
> [!tip] Quick fact Euler head depends only on velocity triangles, not density. Pressure rise scales with $\rho$ ($\Delta p=\rho gH$), so one impeller produces ~800 times more pressure in water than in air.

## 2. Formulas

Constants: $g=9.81\ \text{m/s}^2$, water $\rho=998.2\ \text{kg/m}^3$ at $20^\circ\text{C}$ ($\gamma=9.792\ \text{kN/m}^3$; $9.81\ \text{kN/m}^3$ hydro), $1\ \text{m}^3/\text{s}=15{,}850\ \text{gpm}$, $1\ \text{m}=3.281\ \text{ft}$, $1\ \text{hp}=0.746\ \text{kW}$. Angles $\alpha,\beta$ are from the tangent ($U$).

### Velocity triangles and continuity

$$U=\frac{\pi DN}{60},\quad \vec V=\vec W+\vec U,\quad V_u=V\cos\alpha=U-V_m\cot\beta,\quad V_m=V\sin\alpha=W\sin\beta$$ $W^2=V^2+U^2-2UV_u$; radial $Q=\pi DbV_m$; axial $Q=\frac{\pi}{4}(D_{\text{tip}}^2-D_{\text{hub}}^2)V_m$.

![[5.1-03-velocity-triangles.png|420]]
*Inlet and outlet velocity triangles of a centrifugal pump impeller. Turbomachinery Fundamentals, Section 2.*

### Euler equation, slip, and reaction

$$H_e=\frac{U_2V_{u2}-U_1V_{u1}}{g}\text{ (pump)},\quad H_e=\frac{U_1V_{u1}-U_2V_{u2}}{g}=\eta_hH\text{ (turbine)},\quad P=\rho gQH_e$$

- $T=\rho Q(r_2V_{u2}-r_1V_{u1})$; $gH_e=\frac{1}{2}(V_2^2-V_1^2)+\frac{1}{2}(U_2^2-U_1^2)+\frac{1}{2}(W_1^2-W_2^2)$.
- Radial pump ($V_{u1}=0$): $H_e=U_2(U_2-V_{m2}\cot\beta_2)/g$; delivered $H=\eta_hH_e$.
- Slip: Stodola $\Delta V_u=\pi U_2\sin\beta_2/Z$; Wiesner $\sigma=1-\sqrt{\sin\beta_2}/Z^{0.7}$ for $D_1/D_2<\exp(-8.16\sin\beta_2/Z)$.
- Reaction: $R=1-(V_2^2-V_1^2)/(2gH_e)$ (pump); $R=1-(V_1^2-V_2^2)/(2gH_e)$ (turbine); axial $R=1-(V_{u1}+V_{u2})/(2U)$ ($V_u$ positive along $U$).

![[5.1-04-euler-head-vs-flow.png|420]]
*Ideal Euler head vs. flow for backward, radial, and forward blades. Turbomachinery Fundamentals, Section 3.3.*

![[5.1-07-reaction-stage-triangles.png|420]]
*Axial velocity triangles for impulse ($R=0$) and 50% reaction ($R=0.5$) stages. Turbomachinery Fundamentals, Section 6.*

### Similarity, affinity laws, and unit quantities

$$\phi=\frac{Q}{\omega D^3},\quad \psi=\frac{gH}{\omega^2D^2},\quad \lambda=\frac{P}{\rho\omega^3D^5},\quad \frac{Q_2}{Q_1}=\frac{N_2}{N_1}\left(\frac{D_2}{D_1}\right)^3,\quad \frac{H_2}{H_1}=\left(\frac{N_2}{N_1}\right)^2\left(\frac{D_2}{D_1}\right)^2,\quad \frac{P_2}{P_1}=\frac{\rho_2}{\rho_1}\left(\frac{N_2}{N_1}\right)^3\left(\frac{D_2}{D_1}\right)^5$$

- Same head: $N_1D_1=N_2D_2$. Same power: $D_2=D_1(N_1/N_2)^{3/5}$. Step-up: $(1-\eta_p)/(1-\eta_m)=(D_m/D_p)^n$ ($n\approx 0.2$ to $0.25$).
- Unit: $N_u=N/\sqrt H$, $Q_u=Q/\sqrt H$, $P_u=P/H^{3/2}$; $N_{11}=ND/\sqrt H$, $Q_{11}=Q/(D^2\sqrt H)$, $P_{11}=P/(D^2H^{3/2})$.
- Synchronous speed: $N=120f/p$ ($7200/p$ rpm at 60 Hz, $p$ even).

### Specific speed and cavitation

- Pump ($Q/2$ double suction; $H/n$ multistage): $$N_s=\frac{N\sqrt Q}{H^{3/4}}\text{ (US: rpm, gpm, ft)},\quad \omega_s=\frac{\omega\sqrt Q}{(gH)^{3/4}}=\frac{N_s^{\text{US}}}{2734},\quad N_s^{\text{metric}}=\frac{N_s^{\text{US}}}{51.65}$$
- Turbine (one unit, one jet/wheel for Pelton): $$N_s=\frac{N\sqrt{\text{hp}}}{h_{\text{ft}}^{5/4}}\text{ (Eng)}=\frac{0.2623N\sqrt{\text{kW}}}{h_{\text{m}}^{5/4}},\quad N_s^{\text{metric}}=\frac{N\sqrt{\text{kW}}}{h_{\text{m}}^{5/4}}=3.81N_s^{\text{Eng}}=165.8\omega_s$$
- Cavitation: $\text{NPSH}_{R,m}=(p_{\text{in}}-p_v)/\gamma+V_{\text{in}}^2/(2g)$; $\text{NPSH}_{R2}/\text{NPSH}_{R1}=(N_2/N_1)^2(D_2/D_1)^2$; $S=N\sqrt Q/\text{NPSH}_R^{3/4}$ (US); turbine $H_{s,\max}=H_b-H_v-\sigma_cH$.
- Atmosphere: $p_b=101.325(1-2.25577\times10^{-5}z)^{5.25588}\ \text{kPa}$ ($z$ in m).

![[5.1-09-specific-speed-chart.png|420]]
*Pump and turbine specific-speed ranges on one dimensionless axis. Turbomachinery Fundamentals, Section 8.2.*

## 3. Worked answers

**1. Radial pump & slip (Ex. 1 & 2).** Water, $N=1450\ \text{rpm}$, $Q=0.060\ \text{m}^3/\text{s}$, $D_1=0.16\ \text{m}$, $b_1=0.040\ \text{m}$, $D_2=0.32\ \text{m}$, $b_2=0.025\ \text{m}$, $\beta_2=25^\circ$, $V_{u1}=0$, $\eta_h=0.85$, $Z=8$.

- $U_2=\pi(0.32)(1450)/60=24.29\ \text{m/s}$, $V_{m2}=0.060/[\pi(0.32)(0.025)]=2.387\ \text{m/s}$
- $V_{u2}=24.29-2.387/\tan 25^\circ=19.18\ \text{m/s}$, $H_e=(24.29)(19.18)/9.81=\boxed{47.49\ \text{m}}$
- $P=(998.2)(9.81)(0.060)(47.49)\times10^{-3}=\boxed{27.9\ \text{kW}}$, $H=0.85(47.49)=\boxed{40.37\ \text{m}}$
- Wiesner: $\sigma=1-\sqrt{\sin 25^\circ}/8^{0.7}=\boxed{0.848}$ ($e^{-8.16\sin 25^\circ/8}=0.650>0.50$)
- With slip: $V_{u2}'=16.27\ \text{m/s}$, $H_e'=40.29\ \text{m}$, $H=0.85(40.29)=\boxed{34.24\ \text{m}}$

**2. Francis runner (Ex. 3).** $N=450\ \text{rpm}$, $H=60\ \text{m}$, $Q=4.5\ \text{m}^3/\text{s}$, $D_1=1.00\ \text{m}$, $B_1=0.25\ \text{m}$, $\eta_h=0.92$, $\eta_o=0.89$, $V_{u2}=0$.

- $U_1=\pi(1.00)(450)/60=23.56\ \text{m/s}$, $V_{m1}=4.5/[\pi(1.00)(0.25)]=5.73\ \text{m/s}$
- $V_{u1}=0.92(9.81)(60)/23.56=22.98\ \text{m/s}$, $\alpha_1=\tan^{-1}(5.73/22.98)=\boxed{14.0^\circ}$
- $T=(998.2)(4.5)(0.50)(22.98)\times10^{-3}=\boxed{51.6\ \text{kN}\cdot\text{m}}$, $P_{\text{shaft}}=\boxed{2353\ \text{kW}}$

**3. Similar pumps (Ex. 5).** (a) $D_1=0.25\ \text{m}$, 1450 rpm, $0.080\ \text{m}^3/\text{s}$, 22 m, $\eta=0.82$ scaled to 0.40 m, 1160 rpm. (b) Capote No. 30: 30 cm, 1500 rpm, 6.0 hp scaled to 40 cm, 1750 rpm.

- (a) $P_1=21.02\ \text{kW}$; $N_2/N_1=0.8$, $D_2/D_1=1.6$
- $Q_2=0.080(0.8)(1.6)^3=\boxed{0.2621\ \text{m}^3/\text{s}}$, $H_2=22(0.8)^2(1.6)^2=\boxed{36.04\ \text{m}}$, $P_2=21.02(0.8)^3(1.6)^5=\boxed{112.8\ \text{kW}}$
- (b) $P_2=6.0(1750/1500)^3(40/30)^5=\boxed{40.15\ \text{hp}}$

**4. Pump $N_s$ (Ex. 6).** (a) Double-suction, $3\ \text{m}^3/\text{s}$, 15 m, 1200 rpm. (b) Two-stage, 15,000 kg/h at $110^\circ\text{C}$ ($v=0.001052\ \text{m}^3/\text{kg}$), 76 m total, 3500 rpm.

- (a) $Q=23{,}775\ \text{gpm/eye}$, $H=49.21\ \text{ft}$, $N_s=1200\sqrt{23{,}775}/49.21^{3/4}=\boxed{9958\ \text{rpm}}$
- (b) $Q=69.48\ \text{gpm}$, $H=124.7\ \text{ft/stage}$, $N_s=3500\sqrt{69.48}/124.7^{3/4}=\boxed{782\ \text{rpm}}$ (Capote: 780.39)

**5. Same $N_s$ (Ex. 6d).** $2.4\ \text{m}^3/\text{s}$, 25 m, 1000 rpm, $D_1=0.50\ \text{m}$ to $7.0\ \text{m}^3/\text{s}$, 880 rpm.

- $H_2=25[880\sqrt{7.0}/(1000\sqrt{2.4})]^{4/3}=\boxed{43.04\ \text{m}}$
- $D_2=0.50(1000/880)\sqrt{43.04/25}=\boxed{0.7455\ \text{m}}$

**6. Turbine $N_s$ and poles (ALCO No. 7, Ex. 10).** (a) 1800 kW, 450 rpm, 30 m. (b) 85 m, $30\ \text{m}^3/\text{s}$, $\eta=0.89$, 3 units, 60 Hz, 24 poles.

- (a) $N_s^{\text{Eng}}=450\sqrt{1800/0.746}/(30/0.3048)^{5/4}=\boxed{71.3}$; $N_s^{\text{metric}}=\boxed{271.9}$ (Francis)
- (b) $P_{\text{unit}}=(9.81)(30)(85)(0.89)/3=7421\ \text{kW}$, $N=7200/24=300\ \text{rpm}$
- $N_s^{\text{metric}}=300\sqrt{7421}/85^{5/4}=\boxed{100.1}$ (26.3 Eng, Francis)

**7. Cavitation and setting (Ex. 8).** (a) Model 2900 rpm, $20^\circ\text{C}$ ($p_v=2.339\ \text{kPa}$, $\gamma=9.792\ \text{kN/m}^3$), $p_{\text{in}}=62\ \text{kPa}$ abs, $V_{\text{in}}=6.5\ \text{m/s}$; prototype $3\times$ larger, 1450 rpm. (b) Francis, $H=120\ \text{m}$, $\sigma_c=0.09$, $20^\circ\text{C}$, $z=800\ \text{m}$.

- (a) $\text{NPSH}_{R,m}=(62-2.339)/9.792+6.5^2/(2\times9.81)=8.246\ \text{m}$
- $\text{NPSH}_{R,p}=8.246(1450/2900)^2(3)^2=\boxed{18.55\ \text{m}}$
- (b) $p_b=92.08\ \text{kPa}$, $H_b=9.403\ \text{m}$, $H_v=0.239\ \text{m}$, $H_{s,\max}=9.403-0.239-0.09(120)=\boxed{-1.64\ \text{m}}$

## 4. Traps

1. **Angle reference:** Pump/steam texts measure $\alpha,\beta$ from the tangent ($U$); gas-turbine/compressor texts measure from axial/radial, swapping $\sin$ and $\cos$.
2. **Euler vs. delivered head:** $H=\eta_hH_e$, and slip lowers $H_e$ itself.
3. **Three meanings of slip:** Impeller deviation, PD volumetric leakage, and two slip factors ($V_{u2}'/V_{u2\infty}$ vs. $V_{u2}'/U_2$).
4. **Trimmed vs. similar pump:** Trim laws use $Q\propto D$, $P\propto D^3$; "geometrically similar" requires $D^3$ and $D^5$.
5. **Same-head scaling:** Constant $H$ gives $ND$ constant; a $4\times$ prototype runs at $1/4$ speed, takes $16\times$ power, and keeps $\text{NPSH}_R$ unchanged.
6. **"Increase" vs. "new":** Subtract the old value when asked for the increase.
7. **Specific speed units:** Values in rpm are not dimensionless. Pump US is $2734\omega_s$ and $51.65\times$ metric; turbine metric is $3.81\times$ English.
8. **Double suction & multistage:** Halve $Q$ for double suction; divide $H$ by stage count.
9. **Turbine $0.2623$ trap:** $0.2623N\sqrt{\text{kW}}/h_{\text{m}}^{5/4}$ returns **English** units, while range tables (Pelton 5 to 70, Francis 60 to 400, Kaplan 300 to 1100) are **metric**.
10. **One unit only:** Use one unit's power (one jet/wheel for Pelton), not the whole station.
11. **Reaction sign:** $R=1-(V_{u1}+V_{u2})/(2U)$ takes both whirls positive along $U$; reversing $V_{u2}$ flips the sign.
12. **Cavitation scaling:** $\text{NPSH}_R\propto N^2D^2$ (+20% speed gives +44% $\text{NPSH}_R$). Use $p_v$ at liquid temperature and absolute inlet pressure.
13. **Even poles:** Round $p=7200/N$ (60 Hz) to the nearest even integer.
