---
type: reviewer
area: "Power and Industrial Plant Engineering"
subject: Fluid Mechanics
topic: "Pipe flow & losses"
drill: fmech-dimensional-analysis-and-similitude
board-subject: PIPE
tags:
  - fluid-mechanics
  - dimensional-analysis
  - similitude
  - model-testing
  - affinity-laws
  - reviewer
---

# Dimensional Analysis and Similitude - Reviewer

> [!abstract] What this lesson asks for
> - Write M-L-T dimensions, check homogeneity, and find units of empirical constants.
> - Count dimensionless groups ($k=n-j$) and form them using repeating variables.
> - Pick the governing group (Re, Fr, Eu, We, Ma, St, $\sigma_c$), including "except" items.
> - Scale velocity, discharge, force, pressure drop, time, and power under Reynolds and Froude laws.
> - Apply incomplete similarity (ships, hydraulic models), Mach limits, and cavitation scaling.
> - Use pump and fan affinity laws, trim rules, specific speed, and the Moody step-up.

Full treatment and all 17 worked examples: [[Dimensional Analysis and Similitude]].

## 1. Terms

- **Primary dimensions (M, L, T):** Mass, length, and time; temperature ($\Theta$) enters only in heat-transfer problems. Force (F) can replace M and yields the same groups.
- **Dimensional homogeneity:** Every additive term in a physical equation shares the same dimensions, so it holds in any consistent unit system. Empirical formulas (Manning, Hazen-Williams, Chezy) violate homogeneity and carry unit-dependent constants.
- **Buckingham Pi theorem:** $n$ variables spanning $j$ primary dimensions form $k=n-j$ independent dimensionless groups ($\Pi_1=f(\Pi_2,\dots,\Pi_k)$). Strictly, $j$ is the rank of the dimension matrix.
- **Repeating variables:** $j$ variables chosen to combine with each remaining variable. They must contain every primary dimension, cannot form a dimensionless group together, and exclude the dependent variable. Standard set: one geometric ($D$ or $L$), one kinematic ($V$ or $N$), one mass ($\rho$).
- **Geometric similarity:** One length ratio $L_r=L_p/L_m$, equal angles, and equal roughness ratio $\varepsilon/L$.
- **Kinematic similarity:** Similar streamlines, constant velocity ratio $V_r=V_p/V_m$ at homologous points, and time ratio $T_r=L_r/V_r$.
- **Dynamic similarity:** Matching force ratios at homologous points, giving constant $F_r=F_p/F_m$. Requires geometric and kinematic similarity.
- **Incomplete similarity:** Used when two governing groups cannot both match in one test (such as Fr and Re for a ship). Match the dominant group; correct or distort for the other.
- **Cavitation:** Vapor bubble formation and collapse when local pressure drops to $p_v$. Lower $\sigma_c$ means higher risk.
- **Specific speed ($N_s$):** Shape parameter obtained by eliminating $D$ from $C_Q$ and $C_H$. Low $N_s$: radial pumps; high $N_s$: mixed or axial flow.

![[3.4-01-dimension-chart.png|420]]
*M-L-T dimensions of common fluid quantities. Source pack Fig. 1.*

![[3.4-05-three-similarities.png|420]]
*Geometric, kinematic, and dynamic similarity. Source pack Fig. 6.*

## 2. Formulas

### Dimensions and Pi theorem

$[F]=MLT^{-2}$, $[p]=ML^{-1}T^{-2}$, $[\mu]=ML^{-1}T^{-1}$, $[\nu]=L^2T^{-1}$, $[\sigma]=MT^{-2}$, $[P]=ML^2T^{-3}$, $[N]=[\omega]=T^{-1}$.

$$k=n-j,\qquad \Pi_1=f(\Pi_2,\dots,\Pi_k)$$

![[3.4-02-repeating-variables-flow.png|420]]
*Seven steps of the method of repeating variables. Source pack Fig. 2.*

### Dimensionless groups

| Group | Formula | Force ratio | Governs |
| :---- | :---- | :---- | :---- |
| Reynolds | $Re=\rho VL/\mu=VL/\nu$ | inertia / viscous | pipes, submerged bodies, pumps, fans |
| Froude | $Fr=V/\sqrt{gL}$ | inertia / gravity | ships, weirs, spillways, open channels, jets |
| Euler | $Eu=\Delta p/(\rho V^2)$ | pressure / inertia | pressure drop, pump head |
| Weber | $We=\rho V^2L/\sigma$ | inertia / surface tension | droplets, bubbles, thin films |
| Mach | $Ma=V/a$ | inertia / compressibility | gas flows, $Ma>0.3$ |
| Strouhal | $St=fL/V$ | unsteady / convective | vortex shedding ($St\approx0.2$, cylinder) |
| Cavitation | $\sigma_c=(p-p_v)/(\tfrac{1}{2}\rho V^2)$ | margin / dynamic pressure | valves, inlets, propellers |

![[3.4-03-force-ratios.png|420]]
*The seven dimensionless groups as force ratios. Source pack Fig. 4.*

Pipe flow: laminar $Re<2000$, turbulent $Re>4000$ (non-circular $D=4R_H$). Sound speed: $a=\sqrt{kRT}$ (gas, $T$ in K) or $a=\sqrt{E/\rho}$ (liquid). Isentropic ratio: $\rho_0/\rho=[1+\tfrac{k-1}{2}Ma^2]^{1/(k-1)}$. Gases act incompressible below $Ma\approx0.3$ (4.6% density change). Defaults: $g=9.81\ \text{m/s}^2$; water ($20\ ^\circ\text{C}$): $\rho=998.2\ \text{kg/m}^3$, $\nu=1.004\times10^{-6}\ \text{m}^2/\text{s}$, $\sigma=0.0728\ \text{N/m}$, $p_v=2.339\ \text{kPa}$.

### Model laws (prototype / model)

$$L_r=\frac{L_p}{L_m},\quad V_r=\frac{V_p}{V_m},\quad T_r=\frac{L_r}{V_r},\quad Q_r=L_r^2V_r,\quad F_r=\rho_rL_r^2V_r^2$$

**Reynolds law ($Re_m=Re_p$):** $$V_r=\frac{\nu_r}{L_r},\quad F_p=F_m\frac{\rho_p}{\rho_m}\left(\frac{V_p}{V_m}\right)^2L_r^2,\quad \Delta p_p=\Delta p_m\frac{\rho_p}{\rho_m}\left(\frac{V_p}{V_m}\right)^2$$ Same fluid: $V_m=V_pL_r$ and $F_p=F_m$.

**Froude law ($Fr_m=Fr_p$, same fluid, $g_r=1$):** $$V_r=T_r=L_r^{1/2},\quad Q_r=L_r^{5/2},\quad F_r=L_r^3,\quad p_r=L_r,\quad P_r=L_r^{7/2},\quad n_r=L_r^{1/6}$$ Different fluid: multiply force, pressure, and power ratios by $\rho_r$. Distorted river model: $V_r=\sqrt{L_{r,\text{vertical}}}$.

![[3.4-07-froude-scale-factors.png|420]]
*Froude law scale ratios in the same fluid. Source pack Fig. 7.*

**Drag and ships:** $F_D=C_D\tfrac{1}{2}\rho V^2A$ (Stokes $C_D=24/Re$; Newton range $10^3\lesssim Re\lesssim2\times10^5$, $C_D\approx0.4\text{ to }0.5$). Ship resistance: $C_T=C_F(Re)+C_R(Fr)$, ITTC-1957 $C_F=0.075/(\log_{10}Re-2)^2$.

### Affinity laws and efficiency

$$\frac{Q_2}{Q_1}=\frac{N_2}{N_1}\left(\frac{D_2}{D_1}\right)^3,\quad \frac{H_2}{H_1}=\left(\frac{N_2}{N_1}\right)^2\left(\frac{D_2}{D_1}\right)^2,\quad \frac{P_2}{P_1}=\frac{\rho_2}{\rho_1}\left(\frac{N_2}{N_1}\right)^3\left(\frac{D_2}{D_1}\right)^5$$ Fans: replace $H$ with $\Delta p$. Trim rule (same casing, same $N$): $Q\propto D$, $H\propto D^2$, $P\propto D^3$. Specific speed: $N_s=\omega\sqrt{Q}/(gH)^{3/4}$ ($\omega$ in rad/s). Moody step-up: $(1-\eta_p)/(1-\eta_m)=(D_m/D_p)^{1/4}$.

![[3.4-10-affinity-curves.png|420]]
*Pump curve scaled from 1750 to 1450 rpm along $H\propto Q^2$. Source pack Fig. 10.*

## 3. Worked answers

**1. Chezy and Manning.** $V=C\sqrt{R_hS}$, $V=(1/n)R_h^{2/3}S^{1/2}$.

- $[C]=(LT^{-1})/L^{1/2}=\boxed{L^{1/2}T^{-1}\ (\text{m}^{1/2}/\text{s})}$
- $[n]=L^{2/3}/(LT^{-1})=\boxed{TL^{-1/3}\ (\text{s/m}^{1/3})}$; US factor $(1/0.3048)^{1/3}=\boxed{1.486}$

**2. Four numbers.** Water pipe: $V=2.5\ \text{m/s}$, $D=0.05\ \text{m}$, $\nu=1.004\times10^{-6}\ \text{m}^2/\text{s}$; droplet: $\rho=1000\ \text{kg/m}^3$, $V=5\ \text{m/s}$, $L=0.002\ \text{m}$, $\sigma=0.0728\ \text{N/m}$; ship: $V=12\ \text{m/s}$, $L=120\ \text{m}$; jet: $V=250\ \text{m/s}$, $T=216.65\ \text{K}$, $k=1.4$, $R=287\ \text{J/(kg}\cdot\text{K)}$.

- $Re=(2.5)(0.05)/(1.004\times10^{-6})=\boxed{1.245\times10^5}$ (turbulent)
- $We=(1000)(5)^2(0.002)/0.0728=\boxed{686.8}$
- $Fr=12/\sqrt{(9.81)(120)}=\boxed{0.350}$
- $a=\sqrt{(1.4)(287)(216.65)}=295.04\ \text{m/s}$; $Ma=250/295.04=\boxed{0.847}$

**3. Reynolds model (air prototype, water model).** $L_r=8$, $V_p=30\ \text{m/s}$, $\nu_p=1.5\times10^{-5}\ \text{m}^2/\text{s}$, $\rho_p=1.2\ \text{kg/m}^3$, $\nu_m=1.0\times10^{-6}\ \text{m}^2/\text{s}$, $\rho_m=998.2\ \text{kg/m}^3$, $F_m=1800\ \text{N}$.

- $V_m=(30)(8)(1.0\times10^{-6}/1.5\times10^{-5})=\boxed{16.0\ \text{m/s}}$
- $F_p=(1800)(1.2/998.2)(30/16)^2(8)^2=\boxed{486.9\ \text{N}}$

**4. Pipeline model (oil prototype, water model).** $D_p=0.6\ \text{m}$, $D_m=0.1\ \text{m}$, $V_p=1.5\ \text{m/s}$, $\rho_p=870\ \text{kg/m}^3$, $\nu_p=2.0\times10^{-5}\ \text{m}^2/\text{s}$, $\rho_m=1000\ \text{kg/m}^3$, $\nu_m=1.0\times10^{-6}\ \text{m}^2/\text{s}$, $\Delta p_m=1.1\ \text{kPa}$.

- $Re_p=(1.5)(0.6)/(2.0\times10^{-5})=4.50\times10^4$
- $V_m=(4.50\times10^4)(1.0\times10^{-6})/0.1=\boxed{0.450\ \text{m/s}}$
- $\Delta p_p=(1.1)(870/1000)(1.5/0.45)^2=\boxed{10.63\ \text{kPa}}$ (over 12 m)

**5. Spillway Froude model (1:36, same fluid).** $Q_p=1200\ \text{m}^3/\text{s}$, $V_m=1.5\ \text{m/s}$, $F_m=25\ \text{N}$, $T_p=60\ \text{min}$.

- $Q_m=1200/36^{2.5}=1200/7776=\boxed{0.154\ \text{m}^3/\text{s}}$
- $V_p=1.5\sqrt{36}=\boxed{9.00\ \text{m/s}}$
- $F_p=25(36)^3=\boxed{1.17\ \text{MN}}$
- $T_m=60/\sqrt{36}=\boxed{10.0\ \text{min}}$

**6. Cavitation.** Water: $\rho=998.2\ \text{kg/m}^3$, $p_v=2.339\ \text{kPa}$, $p_p=150\ \text{kPa abs}$, $V_p=12\ \text{m/s}$, $V_m=8\ \text{m/s}$.

- $\sigma_c=(150{,}000-2339)/[0.5(998.2)(12)^2]=\boxed{2.05}$
- $p_m=2339+(2.0545)(0.5)(998.2)(8)^2=\boxed{68.0\ \text{kPa abs}}$

**7. Pump affinity, trim, and Moody step-up.** At $N_1=1750\ \text{rpm}$, $D_1=0.30\ \text{m}$: $Q_1=0.05\ \text{m}^3/\text{s}$, $H_1=30\ \text{m}$, $P_1=18\ \text{kW}$.

- $N_2=1450\ \text{rpm}$ ($r=1450/1750$): $Q_2=\boxed{0.0414\ \text{m}^3/\text{s}}$, $H_2=\boxed{20.6\ \text{m}}$, $P_2=\boxed{10.2\ \text{kW}}$
- Target $H_2=20\ \text{m}$: $N_2=1750\sqrt{20/30}=\boxed{1429\ \text{rpm}}$
- Trimmed to $0.27\ \text{m}$ ($d=0.9$, trim rule): $H_2=\boxed{24.3\ \text{m}}$, $Q_2=\boxed{0.0450\ \text{m}^3/\text{s}}$, $P_2=\boxed{13.1\ \text{kW}}$
- Moody ($D_m=0.20\ \text{m}$, $\eta_m=0.86$, $D_p=0.60\ \text{m}$): $\eta_p=1-0.14(0.20/0.60)^{1/4}=\boxed{89.4\%}$

**8. Fan scaling.** $N_1=900\ \text{rpm}$, $Q_1=4.0\ \text{m}^3/\text{s}$, $\Delta p_1=600\ \text{Pa}$, $P_1=3.2\ \text{kW}$, $\rho_1=1.2\ \text{kg/m}^3$.

- $N_2=1100\ \text{rpm}$ ($r=11/9$): $Q_2=\boxed{4.89\ \text{m}^3/\text{s}}$, $\Delta p_2=\boxed{896\ \text{Pa}}$, $P_2=\boxed{5.84\ \text{kW}}$
- $\rho_2=0.9\ \text{kg/m}^3$ (fixed $N,D$): $Q_2=\boxed{4.0\ \text{m}^3/\text{s}}$, $\Delta p_2=\boxed{450\ \text{Pa}}$, $P_2=\boxed{2.40\ \text{kW}}$

## 4. Traps

- **Inverted scale ratio:** A $1{:}20$ model has $L_r=L_p/L_m=20$. In the same fluid, Reynolds similarity requires a model speed 20 times **higher**.
- **Wrong group on "except" items:** Surface ships and seaplane hulls use **Froude**; closed full pipes and deeply submerged submarines use **Reynolds**.
- **Froude discharge:** $Q_r=L_r^{5/2}$, not $L_r^2$ or $L_r^3$. Time scales as $L_r^{1/2}$.
- **Same-fluid force ratio:** $F_r=L_r^3$ for Froude, but $F_r=1$ for Reynolds.
- **Euler vs. pressure coefficient:** $\Delta p/(\rho V^2)$ and $\Delta p/(\tfrac{1}{2}\rho V^2)$ differ by a factor of 2.
- **Froude length:** Open channel uses depth $y$; ship uses waterline length; weir uses head $H$.
- **Pi counting:** Only L and T gives $j=2$. Already-dimensionless variables (angle, $L/D$, SG) count as groups on their own.
- **Units:** Convert km/h to m/s, $T$ to kelvin in $a=\sqrt{kRT}$, $1\ \text{stoke}=10^{-4}\ \text{m}^2/\text{s}$, $1\ \text{poise}=0.1\ \text{Pa}\cdot\text{s}$, and use diameter ($4R_H$ for non-circular), not radius, in $Re$.
- **Mach bands:** PIPE Reviewer uses subsonic $<0.8$, transonic $0.8\text{ to }1.3$, supersonic $1.3\text{ to }5$, hypersonic $>5$. Other items use subsonic $<1$ and supersonic $1\text{ to }5$; check the choices.
- **Trim vs. similarity:** Trimming uses $Q\propto D$ and $P\propto D^3$; similar machines use $Q\propto D^3$ and $P\propto D^5$ ($H\propto D^2$ in both). Affinity laws require similar operating points. For fans at fixed $N,D$, density scales $\Delta p$ and $P$, not $Q$.
- **Value of $g$:** Using $9.807$ instead of $9.81$ shifts $Fr$ by 0.03% (0.3498 vs. 0.3497 in Example 2).
