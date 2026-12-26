---
type: reviewer
area: "Power and Industrial Plant Engineering"
subject: Fluid Mechanics
topic: "Flow measurement"
drill: fmech-open-channel-flow-and-flow
board-subject: PIPE
tags:
  - fluid-mechanics
  - reviewer
  - open-channel
  - flow-measurement
---

# Open Channel Flow and Flow Measurement - Reviewer

> [!abstract] What this lesson asks for
> - Channel geometry ($A$, $P$, $R$, $T$, $D_h$), Chezy and Manning uniform flow, and best hydraulic sections.
> - Specific energy, critical depth, Froude number, flow regimes, and hydraulic jump conjugate depth and energy loss.
> - Flowmeter classification, pitot-static velocity, tank orifices ($C_c$, $C_v$, $C_d$), and tank draining time.
> - Venturi meters, flow nozzles, orifice plates, rotameters, and sharp-crested rectangular, V-notch, and Cipolletti weirs.

Full treatment, derivations, and all worked examples: [[Open Channel Flow and Flow Measurement]].

## 1. Terms

- **Open channel:** A conduit carrying a liquid with a free surface at atmospheric pressure, driven by gravity along the bed slope. A partly full pipe is an open channel; a full pipe is not.
- **Prismatic channel, flume, and culvert:** A prismatic channel has constant cross-section and bed slope. A flume is carried above ground on a structure; a culvert is a short covered channel under a road or embankment.
- **Uniform flow and normal depth ($y_n$):** Steady prismatic flow with constant depth and velocity; the bed, water surface, and energy grade line share the same slope $S$.
- **Hydraulic radius ($R$) and hydraulic depth ($D_h$):** $R=A/P$ governs wall friction; $D_h=A/T$ governs wave speed and Froude number.
- **Best hydraulic section:** The cross-section giving maximum discharge for a fixed area, slope, and roughness by minimizing wetted perimeter $P$; every best section satisfies $R=y/2$.
- **Specific energy ($E$) and flow regimes:** Energy head above the channel bed, $E=y+V^2/(2g)$. Flow is subcritical ($Fr<1$, $y>y_c$), critical ($Fr=1$, $y=y_c$, minimum $E$ for fixed $q$), or supercritical ($Fr>1$, $y<y_c$).
- **Hydraulic jump:** A rapid transition from supercritical ($Fr_1>1$) to subcritical ($Fr_2<1$) flow that conserves momentum while dissipating energy in turbulent rollers.
- **Direct vs. indirect meters:** Direct (primary) meters count volume or mass (positive-displacement: oval-gear, nutating-disc, piston). Indirect (secondary) meters infer flow from pressure drop or physical effects (venturi, nozzle, orifice plate, pitot, rotameter, turbine, electromagnetic, ultrasonic, vortex-shedding, Coriolis, hot-wire).
- **Vena contracta:** The narrowest jet section just downstream of an orifice, where streamlines are parallel and static pressure is minimum.
- **Rotameter and weir:** A rotameter is a vertical variable-area meter with a constant pressure drop across a float. A weir is an open-channel notch or crest whose upstream head $H$ gives the discharge.

>
> [!tip] Quick fact A pitot tube measures local velocity; a venturi meter measures pipe discharge; a tank orifice measures discharge from a vessel. From smallest to largest permanent head loss (and highest to lowest cost): venturi (5 to 15% of $\Delta p$), flow nozzle, orifice plate.

## 2. Formulas

Constants unless stated otherwise: $g=9.81\ \text{m/s}^2$ ($32.2\ \text{ft/s}^2$), water $\rho=1000\ \text{kg/m}^3$ ($\gamma=9.81\ \text{kN/m}^3$), mercury $\text{SG}=13.6$.

### Channel geometry and uniform flow

![[3.7-01-channel-geometry.png|420]]
*Channel elements for a trapezoid (side slope $m$ horizontal to 1 vertical) and a partly full circular pipe. Hibbeler, open-channel chapter; Cengel and Cimbala, Ch. 13.*

$$R=\frac{A}{P}, \qquad D_h=\frac{A}{T}, \qquad V=C\sqrt{RS}, \qquad V=\frac{1}{n}R^{2/3}S^{1/2}\ \text{(SI)}$$

- US Manning (empirical): replace $1/n$ with $1.486/n$ ($R$ in ft, $V$ in ft/s). Chezy link: $C=\sqrt{8g/f}=R^{1/6}/n$; $Q=AV$; section factor $AR^{2/3}=nQ/\sqrt{S}$.
- Trapezoid ($b$ bottom, $y$ depth, $m$ H : 1 V): $A=(b+my)y$, $P=b+2y\sqrt{1+m^2}$, $T=b+2my$ ($m=0$ rectangle; $b=0$ triangle).
- Partly full circle ($D$ diameter, $\theta$ in rad): $A=\frac{D^2}{8}(\theta-\sin\theta)$, $P=\frac{D\theta}{2}$, $\cos(\theta/2)=1-2y/D$. Full or half-full pipe: $R=D/4$.
- Best sections ($R=y/2$): rectangle $b=2y$; trapezoid $b=2y(\sqrt{1+m^2}-m)$ (best $m=1/\sqrt{3}$, half-hexagon). Circular pipe peak discharge is at $y=0.938D$ ($1.076,Q_{\text{full}}$) and peak velocity at $0.81D$ ($1.14,V_{\text{full}}$).

### Specific energy, critical flow, and hydraulic jump

![[3.7-04-specific-energy-curve.png|420]]
*Specific-energy curve for $q=3\ \text{m}^2/\text{s}$ and discharge curve at fixed $E$ peaking at $y_c=\frac{2}{3}E$. Hibbeler, open-channel chapter.*

$$E=y+\frac{V^2}{2g}=y+\frac{q^2}{2gy^2}, \qquad Fr=\frac{V}{\sqrt{gD_h}}, \qquad \frac{Q^2T}{gA^3}=1\ \text{(critical)}$$

- Rectangle ($q=Q/b$): $y_c=(q^2/g)^{1/3}$, $V_c=\sqrt{gy_c}$, $E_c=\frac{3}{2}y_c$. Triangle: $y_c=(2Q^2/(gm^2))^{1/5}$, $E_c=\frac{5}{4}y_c$.
- Frictionless hump $\Delta z$: $E_2=E_1-\Delta z$, $\Delta z_{\text{max}}=E_1-E_c$. Critical slope: $S_c=(nV_c/R_c^{2/3})^2$.

![[3.7-06-hydraulic-jump.png|420]]
*Hydraulic jump downstream of a sluice gate, with energy drop $\Delta E$ across the roller. Hibbeler, open-channel chapter; Cengel and Cimbala, Ch. 13.*

$$\frac{y_2}{y_1}=\frac{1}{2}\left(\sqrt{1+8Fr_1^2}-1\right), \qquad \Delta E=\frac{(y_2-y_1)^3}{4y_1y_2}, \qquad P=\gamma Q\Delta E, \qquad L_j\approx 6y_2$$

### Pitot tubes, orifices, and tank draining

![[3.7-08-orifice-vena-contracta-jet.png|420]]
*Orifice vena contracta with coefficients and jet trajectories. PIPE Reviewer Day 5, slides 54-57; Hibbeler, Bernoulli-equation chapter.*

- Pitot-static tube: $p_0-p=\frac{1}{2}\rho V^2$; differential manometer $V=C_p\sqrt{2gh(\rho_m/\rho-1)}$ ($C_p\approx 0.98$ to $1.00$); open-stream rise $V=\sqrt{2gh}$.
- Tank orifice ($a_0$ orifice area, $h$ head above center):

$$V=C_v\sqrt{2gh}, \qquad Q=C_da_0\sqrt{2gh}, \qquad C_d=C_cC_v, \qquad C_r=\frac{1}{C_v^2}-1$$

- Jet diameter $d_c=\sqrt{C_c},d_0$; jet trajectory $x=2C_v\sqrt{yh}$; closed pressurized tank $H_e=h+p/\gamma$; submerged orifice $h=\Delta h$.
- Cylindrical tank draining ($A$ tank area, $a$ orifice area): $t=\frac{2A(\sqrt{h_1}-\sqrt{h_2})}{C_da\sqrt{2g}}$. Two connected tanks: replace $A$ with $A_1A_2/(A_1+A_2)$ and heads with $\Delta h_0, \Delta h_1$.

### Obstruction meters, rotameters, and weirs

![[3.7-10-venturi-meter.png|420]]
*Venturi meter with piezometers and axial pressure profile. PIPE Reviewer Day 5, slides 54-57; Hibbeler, Bernoulli-equation chapter.*

$$Q=C_dEA_2\sqrt{\frac{2\Delta p}{\rho}}, \qquad E=\frac{1}{\sqrt{1-\beta^4}}, \qquad \beta=\frac{d_2}{D_1}$$

- Manometer: $\Delta p=(\rho_m-\rho)gh$. Gas mass flow: $\dot{m}=C_dYEA_2\sqrt{2\rho_1\Delta p}$ ($Y$ expansion factor, $\rho_1$ upstream density).
- Rotameter: $Q=C_dA_a\sqrt{\frac{2gV_f(\rho_f-\rho)}{\rho A_f}}$.

![[3.7-13-rectangular-weir.png|420]]
*Sharp-crested rectangular weir in elevation and in plan with two end contractions. Hibbeler, open-channel chapter; Cengel and Cimbala, Ch. 13.*

$$Q=\frac{2}{3}C_dL\sqrt{2g},H^{3/2}, \qquad Q=1.84(L-0.1nH)H^{3/2}\ \text{(Francis, SI)}$$

- Francis empirical formula: use $3.33$ in US units; $n=2$ for two contractions, $n=0$ suppressed. With approach head $h_a=V_a^2/(2g)$: $Q=1.84L_e[(H+h_a)^{3/2}-h_a^{3/2}]$.
- V-notch: $Q=\frac{8}{15}C_d\sqrt{2g}\tan(\theta/2),H^{5/2}$ ($1.417H^{5/2}$ at $90^\circ$, $C_d=0.60$, SI). Cipolletti (no end deduction): $Q=1.86LH^{3/2}$ (SI).

## 3. Worked answers

**1. Hydraulic radius of a circular segment** *(PIPE Reviewer Day 5, Ex. 14)* Given: $r=1.2\ \text{ft}$, wetted central angle $\theta=140^\circ$. $\theta=140^\circ(\pi/180^\circ)=2.4435\ \text{rad}$, $\sin 140^\circ=0.6428$ $R=\frac{1.2\ \text{ft}}{2}\left(1-\frac{0.6428}{2.4435}\right)=0.442\ \text{ft}$ $$\boxed{R=0.44\ \text{ft}}$$

**2. Uniform discharge in a trapezoidal canal (Manning)** Given: $b=3.0\ \text{m}$, $m=2$, $y=1.20\ \text{m}$, $n=0.015$, $S=0.0009$. $A=(3.0+2\times 1.20)(1.20)=6.48\ \text{m}^2$; $P=3.0+2(1.20)\sqrt{5}=8.367\ \text{m}$; $R=0.7745\ \text{m}$ $T=3.0+4(1.20)=7.80\ \text{m}$; $D_h=6.48/7.80=0.8308\ \text{m}$ $Q=\frac{1}{0.015}(6.48\ \text{m}^2)(0.7745\ \text{m})^{2/3}(0.0009)^{1/2}=10.93\ \text{m}^3/\text{s}$ $V=10.93/6.48=1.687\ \text{m/s}$; $Fr=1.687/\sqrt{9.81(0.8308)}=0.591$ (subcritical) $$\boxed{Q=10.9\ \text{m}^3/\text{s}, \quad V=1.69\ \text{m/s}, \quad Fr=0.59}$$

**3. Best rectangular section** Given: $Q=6.0\ \text{m}^3/\text{s}$, $n=0.014$, $S=0.0008$. $b=2y$, $A=2y^2$, $R=y/2$ $y^{8/3}=\frac{Qn,2^{2/3}}{2\sqrt{S}}=\frac{6.0(0.014)(1.5874)}{2\sqrt{0.0008}}=2.357$ $y=2.357^{3/8}=1.379\ \text{m}$; $b=2(1.379)=2.759\ \text{m}$ $$\boxed{y=1.38\ \text{m}, \quad b=2.76\ \text{m}}$$

**4. Hydraulic jump below a sluice gate** Given: Reservoir depth $3.0\ \text{m}$, vena contracta depth $y_1=0.40\ \text{m}$. $V_1=\sqrt{2(9.81)(3.0-0.40)}=7.142\ \text{m/s}$; $q=(7.142)(0.40)=2.857\ \text{m}^2/\text{s}$ $Fr_1=7.142/\sqrt{9.81(0.40)}=3.606$ $y_2=\frac{0.40}{2}\left(\sqrt{1+8(3.606)^2}-1\right)=1.849\ \text{m}$ $\Delta E=\frac{(1.849-0.40)^3}{4(0.40)(1.849)}=1.029\ \text{m}$; $P/b=(9.81\ \text{kN/m}^3)(2.857\ \text{m}^2/\text{s})(1.029\ \text{m})=28.8\ \text{kW/m}$ $$\boxed{y_2=1.85\ \text{m}, \quad \Delta E=1.03\ \text{m}, \quad P/b=28.8\ \text{kW/m}}$$

**5. Pitot-static tube with mercury manometer** Given: Water pipe, mercury deflection $h=0.100\ \text{m}$, $\text{SG}_{\text{Hg}}=13.6$. $V=\sqrt{2(9.81\ \text{m/s}^2)(0.100\ \text{m})(13.6-1)}=4.972\ \text{m/s}$ $$\boxed{V=4.97\ \text{m/s}}$$

**6. Tank orifice discharge in US units** *(PIPE Reviewer Day 5, Ex. 18)* Given: $a_0=0.5\ \text{ft}^2$, $h=8\ \text{ft}$, $C_c=0.61$, $C_v=0.98$. $C_d=(0.61)(0.98)=0.5978$ $Q=(0.5978)(0.5\ \text{ft}^2)\sqrt{2(32.2\ \text{ft/s}^2)(8\ \text{ft})}=6.784\ \text{ft}^3/\text{s}$ $$\boxed{Q=6.78\ \text{ft}^3/\text{s}}$$

**7. Time to empty a cylindrical tank** Given: Tank $D=2.0\ \text{m}$, $h_1=4.0\ \text{m}$, bottom orifice $d=0.050\ \text{m}$, $C_d=0.60$. $A=\frac{\pi}{4}(2.0)^2=3.1416\ \text{m}^2$; $a=\frac{\pi}{4}(0.050)^2=1.9635\times 10^{-3}\ \text{m}^2$ $t=\frac{2(3.1416\ \text{m}^2)\sqrt{4.0\ \text{m}}}{(0.60)(1.9635\times 10^{-3}\ \text{m}^2)\sqrt{2(9.81\ \text{m/s}^2)}}=2408\ \text{s}=40.1\ \text{min}$ $$\boxed{t=40.1\ \text{min}}$$

**8. Venturi meter mass flow** *(PIPE Reviewer Day 5, Ex. 16)* Given: Water, $D_1=0.30\ \text{m}$, $p_A=200\ \text{kPa}$, $d_2=0.10\ \text{m}$, $p_B=150\ \text{kPa}$, lossless ($C_d=1$). $\beta=1/3$; $E=1/\sqrt{1-(1/3)^4}=1.00623$; $A_2=\frac{\pi}{4}(0.10)^2=7.854\times 10^{-3}\ \text{m}^2$ $V_2=1.00623\sqrt{2(50{,}000\ \text{Pa})/(1000\ \text{kg/m}^3)}=10.062\ \text{m/s}$ $\dot{m}=(1000\ \text{kg/m}^3)(7.854\times 10^{-3}\ \text{m}^2)(10.062\ \text{m/s})=79.03\ \text{kg/s}$ $$\boxed{\dot{m}=79.0\ \text{kg/s}}$$

**9. Francis rectangular weir and 90-degree V-notch** Given: (a) Rectangular weir, $L=2.5\ \text{m}$, $n=2$, $H=0.35\ \text{m}$; (b) $90^\circ$ V-notch, $C_d=0.60$, $H=0.25\ \text{m}$. (a) $L_e=2.5-0.1(2)(0.35)=2.43\ \text{m}$; $Q=1.84(2.43)(0.35)^{3/2}=0.926\ \text{m}^3/\text{s}$ (b) $Q=\frac{8}{15}(0.60)\sqrt{2(9.81)}(\tan 45^\circ)(0.25)^{5/2}=0.0443\ \text{m}^3/\text{s}=44.3\ \text{L/s}$ $$\boxed{Q_{\text{rect}}=0.926\ \text{m}^3/\text{s}, \quad Q_{\text{V}}=44.3\ \text{L/s}}$$

## 4. Traps

- **Hydraulic radius vs. hydraulic diameter:** $R=A/P$ ($D/4$ for a full pipe), while pipe hydraulic diameter is $4R$. Do not mix the $R$ and $4R$ bases in Reynolds number checks.
- **Manning 1.486 and slope units:** Use $1.486$ only for US units (ft, $\text{ft}^3/\text{s}$); SI uses $1$. Divide slopes in percent by $100$ (or per mille by $1000$).
- **Circular pipe peak flow:** Maximum discharge in a partly full circular pipe occurs at $y=0.938D$ ($1.076,Q_{\text{full}}$), not when full.
- **Non-rectangular Froude number:** Use hydraulic depth $D_h=A/T$, not depth $y$, for trapezoidal, triangular, or circular channels.
- **Hydraulic jump energy loss:** Never apply Bernoulli across a jump; momentum is conserved and energy drops by $\Delta E$. Below a sluice gate, $y_1$ is the vena contracta depth, not the gate opening.
- **Liquid manometer minus-one:** Include $-1$ in $(\rho_m/\rho-1)$ for liquids; omitting it for water with mercury overpredicts velocity by about 4%.
- **Orifice area and head datum:** Use orifice area $a_0$ with $C_d=C_cC_v$. Add $p/\gamma$ for pressurized tanks, use $\Delta h$ for submerged orifices, and measure draining heads from the orifice center.
- **Inclined venturi manometer:** A differential manometer across an inclined venturi already reads $\Delta(p+\gamma z)$, so add no separate elevation correction.
- **Weir constants, exponents, and head location:** Francis uses $1.84$ (SI) or $3.33$ (US) with $-0.1nH$ contractions ($n=2$ free ends; Cipolletti has no deduction). Rectangular weirs scale as $H^{3/2}$ and V-notches as $H^{5/2}$, so head errors amplify 2.5 times in a V-notch. Measure $H$ upstream of the drawdown, not at the crest.
