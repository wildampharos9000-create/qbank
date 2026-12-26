---
type: reviewer
area: "Power and Industrial Plant Engineering"
subject: Fluid Mechanics
topic: "Pipe flow & losses"
drill: fmech-pipe-flow-losses-and-networks
board-subject: PIPE
tags:
  - fluid-mechanics
  - reviewer
  - pipe-flow
  - darcy-weisbach
  - moody-chart
  - pipe-networks
---

# Pipe Flow, Losses and Networks - Reviewer

> [!abstract] What this lesson asks for
> - Reynolds number, flow regimes, and laminar flow limits.
> - Hagen-Poiseuille laminar flow ($f=64/Re$, parabolic profile, wall shear stress).
> - Darcy-Weisbach with Moody chart, Colebrook-White, Swamee-Jain, and Haaland; Hazen-Williams and Manning formulas.
> - Hydraulic radius and diameter for non-circular and partly full conduits.
> - Minor losses ($K$ and equivalent length), EGL/HGL, and single-pipe problems (loss, flow, diameter).
> - Series and parallel pipes, three-reservoir branching, Hardy Cross loops, and pump head and power.

Full treatment, derivations, and all 16 worked examples: [[Pipe Flow, Losses and Networks]].

## 1. Terms

- **Reynolds number ($Re$):** Ratio of inertia to viscous forces. Circular pipe: laminar $Re<2300$ (reviewer: $Re\le2000$), transition $2300$ to $4000$ (reviewer: $2000$ to $4000$), turbulent $Re>4000$.
- **Entrance length ($L_e$):** Distance from inlet to fully developed profile (within 1 to 2% of centerline velocity).
- **Hagen-Poiseuille flow:** Steady, fully developed laminar pipe flow; parabolic profile, $V=u_{\text{max}}/2$, $f=64/Re$, independent of roughness.
- **Darcy vs. Fanning $f$:** Darcy $f$ sits in $h_f=f(L/D)(V^2/2g)$ ($0.008$ to $0.1$ turbulent). Fanning $f_F=f/4$ ($0.002$ to $0.025$).
- **Relative roughness ($\varepsilon/D$):** Mean wall projection $\varepsilon$ over inside diameter $D$; affects turbulent $f$ once it pierces the viscous sublayer.
- **Hydraulic gradient ($S$):** Slope of the HGL in a uniform pipe, $S=h_f/L$.
- **Hydraulic radius ($R_h$) and diameter ($D_h$):** $R_h=A/P_{\text{wetted}}$, $D_h=4R_h$. Exclude any free surface from $P_{\text{wetted}}$.
- **Minor losses:** Concentrated losses at inlets, exits, bends, valves, and area changes, summed with friction loss.
- **Equivalent length ($L_e$):** Straight pipe giving the same loss as a fitting ($KD/f$) or a series pipe at reference diameter $D_0$.
- **Series vs. parallel:** Series pipes share $Q$ and add $h_f$. Parallel pipes share $h_f$ and add $Q$.
- **Hardy Cross method:** Iterative loop balancing until $\sum h_f=0$ per loop and $\sum Q=0$ per node.
- **Total dynamic head ($H_p$):** Static lift plus pressure-head rise plus friction and minor losses. The operating point is where pump and system curves cross.

>
> [!tip] Quick fact Water at $20\ ^\circ\text{C}$: $\rho=1000\text{ kg/m}^3$, $\gamma=9.81\text{ kN/m}^3$, $\nu=1.004\times10^{-6}\text{ m}^2/\text{s}$. Air at $20\ ^\circ\text{C}$: $\rho=1.2\text{ kg/m}^3$, $\mu=1.81\times10^{-5}\text{ Pa}\cdot\text{s}$.

## 2. Formulas

Constants: $g=9.81\text{ m/s}^2$, $1\text{ hp}=0.746\text{ kW}$, $1\text{ St}=10^{-4}\text{ m}^2/\text{s}$, $1\text{ Pa}\cdot\text{s}=10\text{ P}$, $1\text{ gpm}=6.309\times10^{-5}\text{ m}^3/\text{s}$.

### Regimes, entrance, and laminar flow

![[3.5-03-velocity-profiles.png|420]]
*Laminar parabola ($V=u_{\text{max}}/2$) and turbulent profile ($V\approx0.81u_{\text{max}}$). Cengel and Cimbala, Ch. 8.*

$$Re=\frac{VD}{\nu}=\frac{\rho VD}{\mu}=\frac{4Q}{\pi D\nu}=\frac{4\dot{m}}{\pi D\mu}$$

- Entrance length: laminar $L_e\approx0.05ReD$; turbulent $4.4Re^{1/6}D$ (White) or $1.359Re^{1/4}D$ (Cengel).
- Laminar: $u=u_{\text{max}}(1-r^2/R^2)$, local $u=V$ at $r=R/\sqrt{2}$.

$$Q=\frac{\pi D^4\Delta p}{128\mu L},\quad h_f=\frac{32\mu LV}{\gamma D^2},\quad f=\frac{64}{Re},\quad \tau_w=\frac{\Delta pD}{4L}=\frac{f\rho V^2}{8}$$

### Darcy-Weisbach and turbulent friction factor

![[3.5-05-moody-chart.png|420]]
*Moody chart from Colebrook-White and laminar line $f=64/Re$. Cengel and Cimbala, Ch. 8, Figure 8-12.*

$$h_f=f\frac{L}{D}\frac{V^2}{2g}=\frac{8fLQ^2}{\pi^2gD^5},\quad \Delta p=\rho gh_f,\quad S=\frac{h_f}{L},\quad f_F=\frac{f}{4}$$

$$\frac{1}{\sqrt{f}}=-2\log_{10}\left(\frac{\varepsilon/D}{3.7}+\frac{2.51}{Re\sqrt{f}}\right)$$

- Swamee-Jain: $f=0.25\left[\log_{10}\left(\frac{\varepsilon/D}{3.7}+\frac{5.74}{Re^{0.9}}\right)\right]^{-2}$.
- Haaland: $1/\sqrt{f}=-1.8\log_{10}\left[(\varepsilon/3.7D)^{1.11}+6.9/Re\right]$.
- Fully rough: $f=[-2\log_{10}(\varepsilon/3.7D)]^{-2}$. Blasius (smooth, $Re<10^5$): $f=0.316Re^{-0.25}$.

### Empirical formulas and non-circular conduits

![[3.5-09-hydraulic-diameter-shapes.png|420]]
*Hydraulic diameter shapes; free surface is excluded from wetted perimeter.*

- Hazen-Williams (SI): $V=0.849CR_h^{0.63}S^{0.54}$ (English: $1.318$); $h_f=\frac{10.67LQ^{1.852}}{C^{1.852}D^{4.87}}$. Higher $C$ is smoother.
- Manning (SI): $V=\frac{1}{n}R_h^{2/3}S^{1/2}$; $h_f=\frac{10.29n^2Q^2L}{D^{16/3}}$; $f=\frac{8gn^2}{R_h^{1/3}}$.
- Non-circular: rectangle $D_h=\frac{2ab}{a+b}$; annulus $D_o-D_i$; equilateral triangle $a/\sqrt{3}$.

### Minor losses, networks, and pumping power

![[3.5-11-egl-hgl-with-minor-losses.png|420]]
*EGL and HGL for a two-reservoir pipe with fittings and submerged exit.*

$$h_m=K\frac{V^2}{2g},\quad L_e=\frac{KD}{f},\quad H=\left(f\frac{L}{D}+\sum K\right)\frac{V^2}{2g}$$

- Typical $K$: sharp entrance $0.5$ (default), re-entrant $0.8$, exit $1.0$, gate valve $0.2$, check valve $2.0$, globe valve $10$.
- Sudden enlargement: $h_m=(V_1-V_2)^2/2g$. Contraction: $K_c\approx0.5(1-A_2/A_1)^{0.75}$ (on $V_2$).

![[3.5-12-series-parallel.png|420]]
*Series pipes add losses; parallel pipes share head loss. PIPE Reviewer, Day 5, slide 50.*

- Series: $L_{\text{eq}}=\sum L_i(D_0/D_i)^5$ (equal $f$). Parallel: $Q_i\propto\sqrt{D_i^5/(f_iL_i)}$.
- Three reservoirs: $\sum Q=0$ at junction head $h_J$; test $h_J=z_B$ first.
- Hardy Cross ($n=2$, $r=\frac{8fL}{\pi^2gD^5}$): $\Delta Q=-\frac{\sum rQ|Q|}{2\sum r|Q|}$.

![[3.5-15-system-and-pump-curve.png|420]]
*Pump curve intersecting system curve at the operating point. Cengel and Cimbala, Ch. 8.*

$$H_p=\Delta z+\frac{\Delta p}{\gamma}+h_f+\sum h_m,\quad P_{\text{hyd}}=\gamma QH_p,\quad P_{\text{shaft}}=\frac{P_{\text{hyd}}}{\eta_p},\quad P_{\text{motor}}=\frac{P_{\text{shaft}}}{\eta_m}$$

## 3. Worked answers

**1. Reynolds number and laminar limit** (water, $20\ ^\circ\text{C}$; (a) $V=2.0\text{ m/s}$, $D=50\text{ mm}$; (b) max laminar $Q$ in $D=25\text{ mm}$, $Re_c=2000$)

- (a) $Re=(2.0)(0.050)/(1.004\times10^{-6})=\boxed{9.96\times10^4,\ \text{turbulent}}$
- (b) $V_c=2000(1.004\times10^{-6})/0.025=0.08032\text{ m/s}$
- $Q_c=(0.08032)(\pi/4)(0.025)^2=\boxed{3.94\times10^{-5}\text{ m}^3/\text{s}=0.0394\text{ L/s}}$

**2. Laminar oil flow** ($\rho=870\text{ kg/m}^3$, $\mu=0.10\text{ Pa}\cdot\text{s}$, $Q=0.40\text{ L/s}$, $D=25\text{ mm}$, $L=30\text{ m}$)

- $V=(0.40\times10^{-3})/[(\pi/4)(0.025)^2]=0.8149\text{ m/s}$; $Re=870(0.8149)(0.025)/0.10=177.2$
- $\Delta p=128(0.10)(30)(0.40\times10^{-3})/[\pi(0.025)^4]=\boxed{125.2\text{ kPa}}$
- $f=64/177.2=0.3611$; $h_f=0.3611(30/0.025)(0.8149)^2/[2(9.81)]=\boxed{14.67\text{ m}}$
- $\tau_w=(125{,}165)(0.025)/[4(30)]=\boxed{26.1\text{ Pa}}$; $u_{\text{max}}=2V=\boxed{1.63\text{ m/s}}$

**3. Turbulent flow with Colebrook** (water, $Q=30\text{ L/s}$, $L=500\text{ m}$, $D=150\text{ mm}$, $\varepsilon=0.045\text{ mm}$)

- $V=0.030/[(\pi/4)(0.150)^2]=1.6977\text{ m/s}$; $Re=2.536\times10^5$; $\varepsilon/D=0.00030$
- Colebrook iteration: $f=\boxed{0.01726}$
- $h_f=0.017261(500/0.150)(1.6977)^2/[2(9.81)]=\boxed{8.45\text{ m}}$
- $\Delta p=(1000)(9.81)(8.452)=\boxed{82.9\text{ kPa}}$; $\tau_w=(0.017261/8)(1000)(1.6977)^2=\boxed{6.22\text{ Pa}}$

**4. Hazen-Williams and Manning** ((a) $D=300\text{ mm}$, $L=1000\text{ m}$, $Q=0.10\text{ m}^3/\text{s}$, $C=120$; (b) full $600\text{ mm}$, $n=0.013$, $S=0.002$)

- (a) $h_f=10.67(1000)(0.10)^{1.852}/[120^{1.852}(0.30)^{4.87}]=\boxed{7.45\text{ m}}$
- (b) $R_h=0.60/4=0.150\text{ m}$; $A=0.2827\text{ m}^2$
- $Q=(1/0.013)(0.2827)(0.150)^{2/3}(0.002)^{1/2}=\boxed{0.275\text{ m}^3/\text{s}}$

**5. Non-circular duct and partly full pipe** ((a) air $0.40\times0.25\text{ m}$, $L=20\text{ m}$, $V=8\text{ m/s}$, $\varepsilon=0.09\text{ mm}$; (b) $D=0.60\text{ m}$, $y=0.20\text{ m}$)

- (a) $D_h=0.3077\text{ m}$; $Re=1.632\times10^5$; $\varepsilon/D_h=0.000293$; Colebrook $f=0.01813$
- $\Delta p=0.01813(20/0.3077)(1.2)(8)^2/2=\boxed{45.2\text{ Pa}}$
- (b) $\theta=2\arccos[(0.30-0.20)/0.30]=2.4619\text{ rad}$; $A=0.08250\text{ m}^2$; $P=0.7386\text{ m}$
- $R_h=0.08250/0.7386=\boxed{0.112\text{ m}}$

**6. Two reservoirs with minor losses** ($H=12\text{ m}$, $L=80\text{ m}$, $D=75\text{ mm}$, $\varepsilon=0.046\text{ mm}$, $\sum K=3.5$)

- Iterate $V=\sqrt{2(9.81)(12)/(1066.7f+3.5)}$ with Colebrook ($\varepsilon/D=0.000613$)
- Converged: $f=0.01914$, $V=3.138\text{ m/s}$, $Re=2.344\times10^5$
- $Q=(3.1376)(\pi/4)(0.075)^2=\boxed{13.9\text{ L/s}}$

**7. Series equivalent length and parallel split** ((a) $400\text{ m}/200\text{ mm}$, $300\text{ m}/150\text{ mm}$, $200\text{ m}/100\text{ mm}$, equal $f$; (b) $Q=60\text{ L/s}$, $f=0.02$, $600\text{ m}/200\text{ mm}$ and $900\text{ m}/150\text{ mm}$)

- (a) $L_{\text{eq}}=400(0.5)^5+300(2/3)^5+200=\boxed{252\text{ m}\ (100\text{ mm})}$
- (b) $Q_1/Q_2=\sqrt{0.20^5/600}/\sqrt{0.15^5/900}=2.514$; $Q_1=\boxed{42.9\text{ L/s}}$, $Q_2=\boxed{17.1\text{ L/s}}$, $h_f=\boxed{5.71\text{ m}}$

**8. Pump head and power** ($\Delta z=30\text{ m}$, $Q=0.060\text{ m}^3/\text{s}$, $L=1200\text{ m}$, $D=200\text{ mm}$, $\varepsilon=0.046\text{ mm}$, $\sum K=7.3$, $\eta_p=0.75$, $\eta_m=0.92$)

- $V=1.910\text{ m/s}$; $V^2/2g=0.1859\text{ m}$; $Re=3.805\times10^5$; $f=0.01608$
- $h_f=17.94\text{ m}$; $\sum h_m=1.36\text{ m}$; $H_p=30+17.94+1.36=\boxed{49.3\text{ m}}$
- $P_{\text{hyd}}=9.81(0.060)(49.30)=\boxed{29.0\text{ kW}}$; $P_{\text{shaft}}=29.02/0.75=\boxed{38.7\text{ kW}\ (51.9\text{ hp})}$; $P_{\text{motor}}=\boxed{42.1\text{ kW}}$

## 4. Traps

- **Critical $Re$:** Reviewer uses $2000$ (printing "2000 < Re ≤ 2000" for transition).[^1] Textbooks use $2300$ and $4000$.
- **Darcy vs. Fanning $f$:** Turbulent $f$ between $0.002$ and $0.01$ is likely Fanning; multiply by $4$. Reviewer prints $2fLV^2/(gD)$ as "Morse", which holds only for Fanning $f_F$.[^2]
- **$f=64/Re$ is laminar only:** Reviewer lists it beside the turbulent heading;[^3] using it above $Re=2300$ underpredicts loss badly.
- **Radius vs. diameter:** Check whether radius is given instead of diameter before computing $Re$, $A$, or $h_f$.
- **Entrance and exit losses:** Use $K=0.5$ when unstated, and include $K=1.0$ for a submerged exit.[^4]
- **$D_h$ vs. $R_h$:** $Re$ and Darcy use $D_h=4R_h$; Manning uses $R_h$. Half-full pipe has $R_h=D/4$.
- **Hazen-Williams $C$:** Larger $C$ is smoother; never mix SI ($0.849$, $10.67$) with English ($1.318$).
- **Series vs. parallel:** Never add head losses in parallel or split flow equally by pipe count.
- **Three reservoirs and Hardy Cross:** Test $h_J=z_B$ first. In Hardy Cross, $\Delta Q$ has a minus sign and shared pipes take corrections from both loops.
- **Units:** Convert gpm ($\times6.309\times10^{-5}\text{ m}^3/\text{s}$), match $\varepsilon$ and $D$ units, and keep mechanical hp ($0.746\text{ kW}$) separate from metric hp ($0.7355\text{ kW}$).

[^1]: PIPE Reviewer, Day 5, slide 35 prints transition as "2000 < Re ≤ 2000" (intended 2000 to 4000).

[^2]: PIPE Reviewer, Day 5, slide 48 prints $2fLV^2/(gD)$, valid for Fanning $f_F$ only (off by 4 for Darcy $f$).

[^3]: PIPE Reviewer, Day 5, slide 48 lists $f=64/Re$ under turbulent flow; it is laminar only.

[^4]: PIPE Reviewer, Day 5, slide 49: "If $k$ is not stated, $k=0.5$."
