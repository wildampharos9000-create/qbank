---
type: reviewer
area: "Power and Industrial Plant Engineering"
subject: Fluid Machineries
topic: "Pumps"
drill: fmach-pump-cavitation-npsh-system-head
board-subject: PIPE
tags:
  - fluid-machineries
  - pumps
  - cavitation
  - npsh
  - reviewer
---

# Pump Cavitation, NPSH, System Head Curves, and Series-Parallel Operation - Reviewer

> [!abstract] What this lesson asks for
> - Explain cavitation, the 3% head-drop criterion ($\text{NPSH}_R$), and how hot water or altitude limits suction lift.
> - Compute $\text{NPSH}_A$ from flange gauges (with datum correction) or source tanks, including saturated vessels and reciprocating pumps.
> - Scale $\text{NPSH}_R$ with speed and diameter; compute Thoma $\sigma$, suction specific speed $S$, and double-suction eye flow.
> - Build system head curves, solve operating points, and compare discharge throttling with VFD control when static head is nonzero.
> - Combine identical and dissimilar pumps in series and parallel, checking capacity limits, single-pump runout, and dead-heading.

Full treatment, derivations and every worked step: [[Pump Cavitation, NPSH, System Head Curves, and Series-Parallel Operation]].

## 1. Terms

- **Cavitation:** Formation of vapor cavities in the impeller eye when local absolute pressure drops to or below $P_v$, followed by violent collapse downstream. Causes gravel-like noise, head drop, vibration, and pitted metal.
- **3% head-drop criterion ($\text{NPSH}_R$):** HI / ISO 9906 test at constant $N$ and $Q$ where suction head is lowered until total head drops 3% below baseline $H_0$. Designs keep a margin ($\text{NPSH}_A/\text{NPSH}_R\ge1.1$ to $1.3$, or $0.6$ to $1.5\text{ m}$).
- **$\text{NPSH}_A$ vs. $\text{NPSH}_R$:** $\text{NPSH}_A$ depends on the installation (tank pressure, elevation, temperature, suction loss). $\text{NPSH}_R$ depends on the impeller and rises roughly as $Q^2$.
- **Thoma number ($\sigma$):** Ratio $\text{NPSH}_A/H$; safe when $\sigma>\sigma_c=\text{NPSH}_R/H$.
- **Suction specific speed ($S$):** Eye cavitation index; commercial pumps run $8{,}000$ to $11{,}000$ in US units (rpm, gpm/eye, ft).
- **System head curve:** Network head demand split into static head ($H_{\text{static,tot}}$) and friction head ($K_{\text{sys}}Q^2$).
- **Operating point and POR:** Intersection of $H_p(Q)$ and $H_{\text{sys}}(Q)$. Preferred Operating Region (POR) is 70% to 120% of BEP flow; far left risks recirculation and radial load, while far right risks runout, cavitation, and motor overload.
- **Flow control:** Discharge throttling steepens the system curve and wastes head; bypass raises pump flow; trimming lowers the curve permanently; a VFD lowers the curve dynamically with the best variable-flow efficiency.
- **Series vs. parallel:** Series adds heads at equal flow (steep, friction-dominated systems); parallel adds flows at equal head (flat, static-dominated systems).
- **Single-pump runout:** When one parallel pump trips, header pressure drops and the surviving pump shifts right to higher flow.
- **Dead-heading:** When header head exceeds a weaker parallel pump's shutoff head $H_{0,2}$, its check valve shuts and it spins at zero flow, overheating trapped water.

![[pump-cav-01-pressure-profile-impeller.webp|420]]
*Impeller pressure profile and 3% head-drop test defining $\text{NPSH}_R$. Pump Cavitation pack, Figure 1.*

> [!tip] Quick fact Water vapor head $P_v/\gamma$ jumps from $0.24\text{ m}$ ($20^\circ\text{C}$) to $4.97\text{ m}$ ($80^\circ\text{C}$) and $10.79\text{ m}$ ($100^\circ\text{C}$). Every $1000\text{ m}$ of altitude strips about $1.0$ to $1.2\text{ m}$ of atmospheric head.

## 2. Formulas

Constants: $g=9.81\text{ m/s}^2$, sea-level $P_{\text{atm}}=101.325\text{ kPa}$. Water: $20^\circ\text{C}$ ($\gamma=9.792\text{ kN/m}^3$, $P_v=2.339\text{ kPa}$); $30^\circ\text{C}$ ($\gamma=9.767\text{ kN/m}^3$, $P_v=4.247\text{ kPa}$); $80^\circ\text{C}$ ($\gamma=9.533\text{ kN/m}^3$, $P_v=47.416\text{ kPa}$).

### Suction side and NPSH

$$\text{NPSH}_A=\frac{P_{s,\text{abs}}-P_v}{\gamma}+\frac{V_s^2}{2g}\quad(\text{flange}),\qquad P_{s,\text{abs}}(\text{CL})=P_{\text{atm}}+P_{s,\text{gauge}}+\gamma\Delta z_g$$

$$\text{NPSH}_A=\frac{P_0-P_v}{\gamma}+z_s-h_{f,s}\quad(\text{tank})$$

- Saturated vessel (deaerator, hotwell): $P_0=P_v$, so $\text{NPSH}_A=z_s-h_{f,s}$.
- Reciprocating pump: subtract acceleration head $h_{a,s}$.
- Ideal max suction lift: $z_{\text{lift,max}}=(P_{\text{atm}}-P_v)/\gamma$.
- Signs: $z_s>0$ flooded, $z_s<0$ lift; vacuum is negative $P_{s,\text{gauge}}$; $\Delta z_g>0$ when water-filled gauge is above centerline.

![[pump-cav-02-npsh-suction-configs.webp|420]]
*Open suction lift, flooded suction, and saturated deaerator layouts. Pump Cavitation pack, Figure 2.*

### $\text{NPSH}_R$ scaling and dimensionless indexes

$$\frac{\text{NPSH}_{R2}}{\text{NPSH}_{R1}}=\left(\frac{N_2}{N_1}\right)^2\left(\frac{D_2}{D_1}\right)^2,\qquad \sigma=\frac{\text{NPSH}_A}{H},\qquad S=\frac{N\sqrt{Q_{\text{eye}}}}{\text{NPSH}_R^{3/4}}$$

- US units for $S$: rpm, gpm per eye ($Q/2$ for double-suction), ft. Divide US $S$ by $2734$ for dimensionless SI ($\omega,Q,g\text{NPSH}_R$).

### System curve, operating point, and VFD control

$$H_{\text{sys}}=(z_2-z_1)+\frac{P_2-P_1}{\gamma}+K_{\text{sys}}Q^2,\qquad K_{\text{sys}}=\left(f\frac{L}{D}+\sum K_L\right)\frac{8}{\pi^2gD^4}$$

- Operating point for $H_p=A-BQ^2$: $Q_{\text{op}}=\sqrt{(A-H_{\text{static,tot}})/(B+K_{\text{sys}})}$.
- Power: $P_w=\gamma QH$ (kW for $\text{kN/m}^3,\text{m}^3/\text{s},\text{m}$), $P_b=P_w/\eta$.
- VFD speed ratio $r=N_2/N_1$ at flow $Q_2$ with static head:

$$r=\sqrt{\frac{H_{\text{sys}}(Q_2)+BQ_2^2}{A}}$$

![[pump-cav-04-system-curve-operating-point.webp|420]]
*Pump and system curves relative to BEP, POR, and runout. Pump Cavitation pack, Figure 4.*

![[pump-cav-05-throttling-vs-vfd.webp|420]]
*Discharge throttling loss versus VFD speed reduction with static head. Pump Cavitation pack, Figure 5.*

### Series and parallel pumps

- Series ($n$ identical, $Q_{\text{ser}}=Q_1$): $H_{\text{ser}}=n(A-BQ^2)$. Dissimilar: $H_{\text{ser}}=(A_1+A_2)-(B_1+B_2)Q^2$, valid for $Q\le\min(Q_{\max,1},Q_{\max,2})$.
- Parallel ($n$ identical, $H_{\text{par}}=H_1$): $H_{\text{par}}=A-(B/n^2)Q_{\text{tot}}^2$. Dissimilar: solve $Q_1(H)+Q_2(H)=Q_{\text{sys}}(H)$ only when $H_{\text{alone}}<H_{0,2}$.

![[pump-cav-06-series-identical-dissimilar.webp|420]]
*Identical and dissimilar pumps in series, capped at $Q_{\max,A}$. Pump Cavitation pack, Figure 6.*

![[pump-cav-07-parallel-dissimilar-runout.webp|420]]
*Parallel single-pump runout and dissimilar dead-heading above $H_{0,2}$. Pump Cavitation pack, Figure 7.*

## 3. Worked answers

**Ex. 1. Flange-gauge $\text{NPSH}_A$** ($Q=0.045\text{ m}^3/\text{s}$, $D_s=0.150\text{ m}$, $P_{\text{atm}}=101.325\text{ kPa}$, $28.0\text{ kPa}$ vac at $\Delta z_g=+0.40\text{ m}$, $\text{NPSH}_R=4.20\text{ m}$)

- $A_s=\pi(0.150)^2/4=0.017671\text{ m}^2$, $V_s=2.5465\text{ m/s}$, $V_s^2/(2g)=0.3305\text{ m}$
- $30^\circ\text{C}$ ($\gamma=9.7668$): $P_{s,\text{abs}}=101.325-28.0+9.7668(0.40)=77.232\text{ kPa}$
- $\text{NPSH}_A=(77.232-4.247)/9.7668+0.3305=\boxed{7.80\text{ m}}$ (safe, margin $3.60\text{ m}$)
- $80^\circ\text{C}$ ($\gamma=9.5334$): $P_{s,\text{abs}}=101.325-28.0+9.5334(0.40)=77.138\text{ kPa}$
- $\text{NPSH}_A=(77.138-47.416)/9.5334+0.3305=\boxed{3.45\text{ m}}$ ($<4.20\text{ m}$, cavitates)

**Ex. 2. Deaerator elevation** (saturated $150^\circ\text{C}$, $h_{f,s}=1.35\text{ m}$, $\text{NPSH}_R=5.50\text{ m}$, margins $+1.50\text{ m}$ and $1.30\times$)

- $\text{NPSH}_{A,\text{req}}=\max(5.50+1.50,,1.30\times5.50)=7.15\text{ m}$
- $z_{s,\min}=7.15+1.35=\boxed{8.50\text{ m}}$

**Ex. 3. Speed scaling, altitude, double-suction** ($1750\text{ rpm}$, $1200\text{ gpm}$, $160\text{ ft}$, $\text{NPSH}_{R1}=18.0\text{ ft}$; to $2100\text{ rpm}$ at $1200\text{ m}$, $P_{\text{atm}}=87.72\text{ kPa}$, $25^\circ\text{C}$, $h_{f,s}=1.10\text{ m}$, margin $1.00\text{ m}$)

- $\sigma_c=18.0/160=\boxed{0.1125}$, $S=1750\sqrt{1200}/18.0^{0.75}=\boxed{6937\text{ (US)}}$
- $r=1.20$: $Q_2=\boxed{1440\text{ gpm}}$, $H_2=1.20^2(160)=\boxed{230.4\text{ ft}}$, $\text{NPSH}_{R2}=1.20^2(18.0)=25.92\text{ ft}=\boxed{7.90\text{ m}}$
- $(P_{\text{atm}}-P_v)/\gamma=(87.72-3.169)/9.7806=8.645\text{ m}$
- $z_{s,\min}=(7.900+1.00)-8.645+1.10=\boxed{+1.36\text{ m}}$ (flooded required)
- Double-suction ($Q_{\text{eye}}=720\text{ gpm}$, $S=9000$): $\text{NPSH}_{R,\text{ds}}=(2100\sqrt{720}/9000)^{4/3}=\boxed{11.54\text{ ft}\ (3.52\text{ m})}$

**Ex. 4. System curve and operating point** ($z_2=18.0\text{ m}$, $P_2=80.0\text{ kPa g}$, $\gamma=9.792\text{ kN/m}^3$, $L=220\text{ m}$, $D=0.150\text{ m}$, $f=0.020$, $\sum K_L=6.5$, $H_p=52.0-3800Q^2$, $\eta_p=0.78$)

- $H_{\text{static,tot}}=18.0+80.0/9.792=26.170\text{ m}$
- $K_{\text{sys}}=[0.020(220/0.150)+6.5]\frac{8}{\pi^2(9.81)(0.150)^4}=5848.5\text{ s}^2/\text{m}^5$
- $Q_{\text{op}}=\sqrt{(52.0-26.170)/(3800+5848.5)}=0.05174\text{ m}^3/\text{s}=\boxed{51.74\text{ L/s}}$
- $H_{\text{op}}=52.0-3800(0.05174)^2=\boxed{41.83\text{ m}}$
- $P_w=9.792(0.05174)(41.83)=\boxed{21.19\text{ kW}}$, $P_b=21.192/0.78=\boxed{27.17\text{ kW}}$

**Ex. 5. Throttling vs. VFD at 75% flow** ($H_p=45.0-0.004Q^2$, $H_{\text{sys}}=12.0+0.0092Q^2$, $N_1=1800\text{ rpm}$, $Q$ in L/s; $\eta_1=0.80$, $\eta_{\text{throt}}=0.74$, $\eta_{\text{VFD}}=0.77$)

- Full: $Q_1=\sqrt{33.0/0.0132}=50.00\text{ L/s}$, $H_1=35.00\text{ m}$, $P_{b1}=9.81(0.050)(35.00)/0.80=\boxed{21.46\text{ kW}}$
- Throttle ($Q_2=37.50\text{ L/s}$): $H_{\text{sys}}=24.94\text{ m}$, $H_p=39.38\text{ m}$, $\Delta H_{\text{valve}}=\boxed{14.44\text{ m}}$
- $P_{b,\text{throt}}=9.81(0.0375)(39.375)/0.74=\boxed{19.57\text{ kW}}$
- VFD: $r=\sqrt{[24.9375+0.004(37.50)^2]/45.0}=0.8241$, $N_2=\boxed{1483\text{ rpm}}$
- $P_{b,\text{VFD}}=9.81(0.0375)(24.9375)/0.77=\boxed{11.91\text{ kW}}$ (saves $\boxed{7.66\text{ kW}}$, 39.1% vs. throttling)

**Ex. 6. Dissimilar pumps in series** ($H_A=42.0-0.012Q^2$, $\eta_A=0.78$; $H_B=30.0-0.008Q^2$, $\eta_B=0.75$; $H_{\text{sys}}=26.0+0.014Q^2$, $Q$ in L/s)

- Limits: $Q_{\max,A}=59.16\text{ L/s}$, $Q_{\max,B}=61.24\text{ L/s}$ (capped at $59.16\text{ L/s}$)
- $Q_s=\sqrt{(72.0-26.0)/(0.020+0.014)}=\boxed{36.78\text{ L/s}}$, $H_s=\boxed{44.94\text{ m}}$
- $H_A=25.76\text{ m}$, $H_B=19.18\text{ m}$; $P_{b,\text{tot}}=11.92+9.23=\boxed{21.15\text{ kW}}$

**Ex. 7. Dissimilar pumps in parallel** ($H_1=44.0-0.010Q_1^2$, $H_2=34.0-0.016Q_2^2$, $H_{\text{sys}}=16.0+0.0020Q^2$)

- Pump 1 alone: $Q=48.30\text{ L/s}$, $H=20.67\text{ m}<34.0\text{ m}$ (Pump 2 contributes)
- $Q_1(H)+Q_2(H)=Q_{\text{sys}}(H)$ gives $H_{\text{op}}=\boxed{25.04\text{ m}}$, $Q_1=\boxed{43.55\text{ L/s}}$, $Q_2=\boxed{23.67\text{ L/s}}$, $Q_{\text{tot}}=\boxed{67.22\text{ L/s}}$
- Runout on trip: $(48.30-43.55)/43.55=\boxed{+10.9\%}$
- Throttled ($K=0.025$): $H_{1,\text{alone}}=36.00\text{ m}>34.0\text{ m}$; Pump 2 dead-heads ($Q_2=0$).

## 4. Traps

1. **Adding $V_s^2/(2g)$ to tank $\text{NPSH}_A$:** Velocity head belongs only in the flange-gauge form.
2. **Wrong sign on $z_s$:** Flooded is $+z_s$; lift is $-|z_s|$.
3. **Gauge instead of absolute pressure:** Use $P_{\text{abs}}=P_{\text{atm}}+P_{\text{gauge}}$ before subtracting $P_v$.
4. **Skipping gauge datum correction:** A water-filled gauge $\Delta z_g$ above centerline reads low; add $+\gamma\Delta z_g$.
5. **Sea-level $P_{\text{atm}}$ at altitude:** At $1200\text{ m}$, $P_{\text{atm}}\approx87.7\text{ kPa}$.
6. **Total $Q$ in double-suction $S$:** Use $Q_{\text{eye}}=Q/2$.
7. **Omitting $(P_2-P_1)/\gamma$ in $H_{\text{static,tot}}$:** Pressurized tanks raise the system curve intercept.
8. **Using $H_{\text{sys}}$ for throttled power:** Use pump head $H_p(Q_2)$, not $H_{\text{sys}}(Q_2)$.
9. **Cube law $P\propto Q^3$ with static head:** Valid only when $H_{\text{static}}=0$.
10. **Assuming series or parallel doubles flow:** Rising $KQ^2$ limits both gains.
11. **Dividing $B$ by $n$ instead of $n^2$ in parallel:** Use $H_{\text{par}}=A-(B/n^2)Q_{\text{tot}}^2$.
12. **Skipping dead-head check:** Verify $H_{1,\text{alone}}<H_{0,2}$ for dissimilar parallel pumps.
