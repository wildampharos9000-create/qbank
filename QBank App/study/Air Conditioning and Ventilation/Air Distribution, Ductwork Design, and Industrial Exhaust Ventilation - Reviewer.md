---
type: reviewer
area: "Power and Industrial Plant Engineering"
subject: "Air-conditioning and Ventilation Systems"
topic: "Ventilation & air distribution"
drill: acv-air-distribution-ductwork-design
board-subject: PIPE
tags:
  - air-conditioning-and-ventilation
  - reviewer
  - ductwork
  - air-distribution
  - industrial-exhaust
  - PIPE
---

# Air Distribution, Ductwork Design, and Industrial Exhaust Ventilation - Reviewer

> [!abstract] What this lesson asks for
> - Compute static, velocity, and total pressure along a fan-duct system (FTP, FSP, suction/discharge pressures).
> - Solve straight-duct friction (Darcy vs. Fanning, Fritzsche) and rectangular equivalent diameter ($D_e$ vs. $D_h$).
> - Compute fitting losses, Borda-Carnot sudden enlargement loss, and static regain.
> - Size ducts by Velocity Reduction, Equal Friction, and Static Regain; identify the critical path (index run).
> - Solve grille throw, airflow, and entrainment; classify ASHRAE outlet groups A to E and clean rooms.
> - Find fan-duct operating points, apply fan speed/density scaling, and size ACGIH dilution, PSME refrigerant exhaust, and LEV hoods.

Full treatment, derivations, and worked steps: [[Air Distribution, Ductwork Design, and Industrial Exhaust Ventilation]].

## 1. Terms

- **Static ($p_S$), velocity ($p_V$), and total pressure ($p_T$):** $p_S$ acts perpendicular to duct walls (positive on discharge, negative on suction); $p_V$ acts in the flow direction and is always positive; $p_T=p_S+p_V$ drops across every passive component and rises only across a fan.
- **FTP, FSP, and Pitot-static tube:** $\text{FTP}=p_{T,\text{out}}-p_{T,\text{in}}$; $\text{FSP}=\text{FTP}-p_{V,\text{out}}$. A Pitot-static tube reads $p_T$ at the nose tap, $p_S$ at the side taps, and $p_V=p_T-p_S$ across the differential.

![[acv-ad-01-duct-pressure-profiles.webp|420]]
*Total, static, and velocity pressure grade lines across an inlet duct, apparatus, fan, diffuser, and outlet duct (Arora 3e Ex. 21.6).*

- **Huebscher $D_e$ vs. hydraulic $D_h$:** $D_e$ matches a round duct at equal airflow $\dot{Q}_v$ and equal $\Delta p_f/L$; $D_h=4A/P$ matches only at equal velocity $C$. Keep rectangular aspect ratio $AR=a/b\le 4:1$ (54% perimeter penalty at $4:1$).

![[acv-ad-02-aspect-ratio-de.webp|420]]
*Rectangular aspect-ratio sheet-metal penalty and divergence between Huebscher $D_e$ and hydraulic diameter $D_h$ (Arora 3e Sec. 21.3.1).*

- **Static regain (SR):** Static pressure rise $(p_{S2}-p_{S1})$ during deceleration in an enlargement or after a branch take-off. Keep conical diffuser divergence angle $\theta\le 20{}^\circ$ to prevent separation.

![[acv-ad-03-enlargement-static-regain.webp|420]]
*Gradual ($20{}^\circ$, $R=0.55$) vs. sudden enlargement (Borda-Carnot) pressure profiles for deceleration from $20\text{ m/s}$ to $5\text{ m/s}$ (Arora 3e Ex. 21.4a).*

- **Pressure classes, GI gauges, and leakage:** Low pressure: $C<600\text{ mpm}$ ($10\text{ m/s}$) and $p_S\le 5\text{ cm H}_2\text{O}$; medium: up to $15\text{ cm H}_2\text{O}$; high: $C>600\text{ mpm}$ or $15$ to $25\text{ cm H}_2\text{O}$. Low-pressure GI gauge by longest side: $\le 30\text{ cm}$ (26 ga), $30$ to $75\text{ cm}$ (24 ga), $75$ to $135\text{ cm}$ (22 ga), $135$ to $210\text{ cm}$ (20 ga), $>210\text{ cm}$ (18 ga). Allow 5% to 10% leakage for unconditioned-space supply ducts.
- **Duct sizing and critical path:** The **critical path (index run)** is the single highest-resistance path setting FTP. **Velocity Reduction** steps velocities down from noise tables (offices $360\text{ mpm}$, theaters $240\text{ mpm}$); **Equal Friction** holds $\Delta p_f/L$ constant ($0.6$ to $1.0\text{ Pa/m}$ or $0.08\text{ mm H}_2\text{O/m}$); **Static Regain** enlarges downstream sections so regain cancels losses and balances branches without dampers.
- **Room air diffusion:** **Occupied zone** spans floor to $1.8\text{ m}$ ($6\text{ ft}$), target $0.15\text{ m/s}$ ($9.1\text{ mpm}$), $\text{ADPI}\ge 80\%$. **Primary air** exits at $\ge 150\text{ fpm}$ ($0.76\text{ m/s}$) and entrains **secondary** room air. **Throw ($L$)** is horizontal distance to $C_x=0.25\text{ m/s}$ ($50\text{ fpm}$), sized near $75\%$ of room length; **drop** is cold-jet fall; **spread** is $19{}^\circ$ (straight vanes) or $60{}^\circ$ ($45{}^\circ$ diverging vanes, halving throw); **Coanda effect** keeps jets within $300\text{ mm}$ of a smooth ceiling attached. A **register** is a **grille** with a damper.
- **ASHRAE outlet groups:** **Group A** ceiling/high-sidewall horizontal (best for cooling); **Group B/C** floor vertical non-spreading/spreading (heating); **Group D** low-sidewall horizontal (pools cold air); **Group E** ceiling vertical downward (troffers, perforated panels).

![[acv-ad-05-room-air-diffusion.webp|420]]
*High-sidewall cooling jet showing Coanda ceiling attachment, entrainment, throw $L$, drop, occupied zone, and low-wall return (Arora 3e Sec. 21.1).*

- **Clean rooms and System Effect:** **HEPA** removes $\ge 99.97\%$ at $0.3\ \mu\text{m}$ (**ULPA** $99.999\%$ at $0.12\ \mu\text{m}$). Conventional clean rooms use 15 to 20 ACH at positive pressure; laminar-flow rooms move parallel streamlines at $0.45\text{ m/s}$ ($90\text{ fpm}$). **System Effect Factor (SEF)** is the unmodeled loss from fittings too close to a fan; keep $2.5$ to $3$ duct diameters of straight discharge duct.
- **Dilution vs. Local Exhaust Ventilation (LEV):** Dilution suits only low-toxicity, scattered sources. Toxic or dusty point sources need a 4-stage LEV system: hood, ductwork above **minimum transport velocity** ($5$ to $10\text{ m/s}$ gases, $13$ to $15$ light dust, $18$ to $20$ grinding dust, $20$ to $23$ heavy/moist dust), air cleaner **upstream** of the fan (clean impeller, negative-pressure ducts), and exhauster fan/stack, plus tempered make-up air.

![[acv-ad-07-lev-hood-capture.webp|420]]
*Four-stage LEV layout (clean-air fan placement) and DallaValle centerline velocity decay for unflanged vs. flanged hoods (ACGIH).*

## 2. Formulas

> [!tip] Quick fact Standard air: $\rho=1.2\text{ kg/m}^3$ ($0.075\text{ lb/ft}^3$) at $20{}^\circ\text{C}$, $101.325\text{ kPa}$. Conversions: $1\text{ mm H}_2\text{O}=9.81\text{ Pa}$, $1\text{ cm H}_2\text{O}=98.1\text{ Pa}$, $1\text{ in. wg}=249.1\text{ Pa}$. GI roughness $\varepsilon=0.15\text{ mm}$.

**Pressures and fan balance** ($C$ in m/s, $V_{\text{fpm}}$ in fpm): $$p_T=p_S+p_V,\quad p_V=\frac{1}{2}\rho C^2=0.6C^2\text{ Pa}=\left(\frac{C}{4.04}\right)^2\text{mm H}_2\text{O}=\left(\frac{V_{\text{fpm}}}{4005}\right)^2\text{in. wg}$$ $$p_{S1}+p_{V1}+\text{FTP}=p_{S2}+p_{V2}+\Delta p_L,\quad \text{FTP}=p_{T,\text{out}}-p_{T,\text{in}},\quad \text{FSP}=\text{FTP}-p_{V,\text{out}}$$

**Straight-duct friction and equivalent diameter** ($\dot{Q}_v$ in $\text{m}^3/\text{s}$, $D,L,a,b$ in m; Darcy $f=4f_F$): $$\Delta p_f=f\left(\frac{L}{D}\right)\frac{\rho C^2}{2}=4f_F\left(\frac{L}{D}\right)p_V,\quad \frac{\Delta p_f}{L}=0.022243\frac{\dot{Q}_v^{1.852}}{D^{4.973}}\text{ Pa/m}=0.002268\frac{\dot{Q}_v^{1.852}}{D^{4.973}}\text{ mm H}_2\text{O/m}$$ $$D_e=1.30\frac{(ab)^{0.625}}{(a+b)^{0.25}},\quad D_h=\frac{4A}{P}=\frac{2ab}{a+b}$$

**Dynamic losses and static regain** ($R\approx 0.75$ to $0.90$; $K=0.85$ abrupt suction, $0.03$ bell-mouth, $0.50$ abrupt contraction, $1.0$ free exit): $$\Delta p_d=Kp_V,\quad L_{\text{eq}}=\frac{KD}{f},\quad \text{SR}=R(p_{V1}-p_{V2}),\quad \Delta p_L=(1-R)(p_{V1}-p_{V2})$$ $$(\Delta p_L)_{\text{sudden}}=\frac{1}{2}\rho(C_1-C_2)^2,\quad \text{SR}_{\text{sudden}}=\rho C_1^2\frac{A_1}{A_2}\left(1-\frac{A_1}{A_2}\right),\quad R(p_{V1}-p_{V2})=\Delta p_{f2}+\Delta p_{d2}$$

**Room air diffusion and fan-duct coupling** ($t$ in ${}^\circ\text{C}$, $C$ in mpm in draft eq.; $C_x=0.25\text{ m/s}$ at throw $L$): $$\Delta t_{\text{eff}}=(t-24.4)-0.1276(C-9.1),\quad C_x=\frac{K'\dot{Q}_v}{x\sqrt{A_c R_{fa} C_d}},\quad R_{\text{ent}}=\frac{2C_0}{C_x}$$ $$\Delta p_{\text{sys}}=K\dot{Q}_v^2,\quad K_{\text{ser}}=K_1+K_2,\quad K_{\text{par}}^{-1/2}=K_1^{-1/2}+K_2^{-1/2},\quad \frac{\dot{Q}_2}{\dot{Q}_1}=\frac{N_2}{N_1},;\frac{\Delta p_2}{\Delta p_1}=\left(\frac{N_2}{N_1}\right)^2,;\frac{\text{BP}_2}{\text{BP}_1}=\left(\frac{N_2}{N_1}\right)^3$$

**Industrial dilution, PSME Code, and LEV hoods** ($\dot{V}_{\text{liq}}$ in L/h, TLV in ppm, $K_{\text{mix}}=3$ to $10$): $$\dot{Q}_{\text{air}}(\text{m}^3/\text{h})=\frac{24.45\times 10^6 K_{\text{mix}},\text{SG},\dot{V}_{\text{liq}}}{\text{MW}\cdot\text{TLV}},\quad Q_{\text{PSME}}=100G_{\text{lb}}^{0.5}\text{ cfm},\quad F=\sqrt{G_{\text{lb}}}\text{ ft}^2=0.138\sqrt{G_{\text{kg}}}\text{ m}^2$$ $$\dot{Q}_{\text{unflanged}}=V_x(10x^2+A),\quad \dot{Q}_{\text{flanged}}=0.75V_x(10x^2+A),\quad \dot{Q}_{\text{slot}}=3.7LV_x x;(2.8\text{ flanged})$$ $$SP_h=VP_d(1+F_h),\quad C_e=\sqrt{\frac{VP_d}{SP_h}}=\frac{1}{\sqrt{1+F_h}},\quad \dot{Q}_{\text{new}}=\dot{Q}_{\text{old}}\sqrt{\frac{SP_{\text{gov}}}{SP_{\text{calc}}}}$$

## 3. Worked answers

**1. Fan-duct pressure profile (Arora 3e Ex. 21.6).** Given $\dot{Q}_v=11.5\text{ m}^3/\text{s}$; inlet $D_1=0.90\text{ m}$, $L_1=15\text{ m}$, $f_{F1}=0.004$, entry $0.5p_{V1}$, coil/filter $15\text{ mm H}_2\text{O}$; fan outlet $0.90\times 0.70\text{ m}$; diffuser loss $\frac{1}{3}(p_{V3}-p_{V4})$; outlet $D_4=1.00\text{ m}$, $L_4=60\text{ m}$, $f_{F4}=0.0035$, free exit. $C_1=11.5/(\frac{\pi}{4}0.90^2)=18.08\text{ m/s}$, $p_{V1}=(18.08/4.04)^2=20.02\text{ mm H}_2\text{O}$ $C_3=11.5/(0.90\cdot 0.70)=18.25\text{ m/s}$, $p_{V3}=20.42\text{ mm H}_2\text{O}$; $C_4=14.64\text{ m/s}$, $p_{V4}=13.14\text{ mm H}_2\text{O}$ $\sum\Delta p_L=0.5(20.02)+4(0.004)(15/0.90)(20.02)+15.00+\frac{1}{3}(20.42-13.14)+4(0.0035)(60/1.00)(13.14)=43.81\text{ mm H}_2\text{O}$ $\text{FTP}=43.81+13.14=\boxed{56.95\text{ mm H}_2\text{O};(558.6\text{ Pa})}$, $\text{FSP}=56.95-20.42=\boxed{36.53\text{ mm H}_2\text{O}}$[^1] $p_{T2}=-(10.01+5.34+15.00)=-30.35\text{ mm H}_2\text{O}$, $p_{S2}=-30.35-20.02=\boxed{-50.37\text{ mm H}_2\text{O}}$ $p_{T3}=-30.35+56.95=+26.60\text{ mm H}_2\text{O}$, $p_{S3}=26.60-20.42=\boxed{+6.18\text{ mm H}_2\text{O}}$

**2. Straight-duct friction and velocity (Capote & Mandawe Probs. 15 and 16).** (a) $D=0.30\text{ m}$, $L=15\text{ m}$, $C=8\text{ m/s}$, $f=0.02$, $\rho=1.1644\text{ kg/m}^3$: $\Delta p_f=(0.02)(15/0.30)(1.1644\cdot 8^2/2)=\boxed{37.26\text{ Pa}}$ (b) $\Delta p_f=350\text{ Pa}$, $D=0.450\text{ m}$, $L=25\text{ m}$, $f=0.016$, $\rho=1.204\text{ kg/m}^3$: $C=\sqrt{2(0.450)(350)/[(0.016)(25)(1.204)]}=\boxed{25.57\text{ m/s};(83.91\text{ ft/s})}$

**3. Rectangular replacement and $D_e$ vs. $D_h$ (Arora Sec. 21.3.1; Capote Prob. 18).** (a) Round $D=457\text{ mm}$ at $AR=a/b=4$: $D_e=1.30(4b^2)^{0.625}/(5b)^{0.25}=2.0677b=457\text{ mm}\implies b=221.0\text{ mm}$, $a=884.1\text{ mm}\implies\boxed{884\text{ mm}\times 221\text{ mm}}$ (b) Duct $0.25\text{ m}\times 2.0\text{ m}$: $D_e=1.30(0.50)^{0.625}/(2.25)^{0.25}=\boxed{0.688\text{ m}}$, $D_h=2(2.0)(0.25)/2.25=\boxed{0.444\text{ m}}$

**4. Sudden enlargement static regain (Capote & Mandawe Prob. 20).** Given $D_1=0.20\text{ m}$, $D_2=0.40\text{ m}$, $p_{S1}=150\text{ Pa}$, $p_{S2}=200\text{ Pa}$, $\rho=1.2041\text{ kg/m}^3$. $A_1/A_2=(0.20/0.40)^2=0.25$ $50=(1.2041)C_1^2(0.25)(1-0.25)=0.22577C_1^2\implies C_1=14.88\text{ m/s}$ $\dot{Q}_v=\frac{\pi}{4}(0.20\text{ m})^2(14.88\text{ m/s})=\boxed{0.468\text{ m}^3/\text{s};(\approx 0.47\text{ m}^3/\text{s})}$[^2]

**5. Equal Friction vs. Static Regain (Arora 3e Ex. 21.7).** Given section A: $\dot{Q}_A=4.0\text{ m}^3/\text{s}$, $C_A=7.50\text{ m/s}$; section B: $L_B=11\text{ m}$, $\dot{Q}_B=3.0\text{ m}^3/\text{s}$, $R=0.75$. $D_A=0.824\text{ m}$, $(\Delta p_f/L)_A=0.0774\text{ mm H}2\text{O/m}$, $p{VA}=3.45\text{ mm H}2\text{O}$ Equal Friction: $D{B,\text{EF}}=[0.002268(3.0)^{1.852}/0.0774]^{1/4.973}=\boxed{74.0\text{ cm}}$ Static Regain ($D_B=0.80\text{ m}$): $C_B=5.97\text{ m/s}$, $p_{VB}=2.182\text{ mm H}_2\text{O}$, loss $=0.579+0.25(3.45-2.182)=0.895\le \text{SR}=0.948\text{ mm H}_2\text{O}\implies\boxed{D_{B,\text{SR}}=80.0\text{ cm}}$[^3]

**6. Supply grille throw and entrainment (Arora 3e Ex. 21.1).** Given $A_c=0.3\times 0.5\text{ m}=0.150\text{ m}^2$, $R_{fa}=0.90$, $C_d=0.80$, $K'=5.0$, $L=15\text{ m}$, $C_x=0.25\text{ m/s}$. $A_0=(0.150)(0.90)(0.80)=0.1080\text{ m}^2$, $C_0=(0.25)(15)/(5.0\sqrt{0.1080})=2.282\text{ m/s}$ $C_c=(2.282)(0.90)(0.80)=\boxed{1.64\text{ m/s}}$, $\dot{Q}_v=(1.643)(0.150)=\boxed{0.247\text{ m}^3/\text{s}}$, $R_{\text{ent}}=2(2.282)/0.25=\boxed{18.3}$

**7. Fan-duct operating point and speed scaling (Arora 3e Ex. 22.1 style).** Given duct $\Delta p=531\text{ Pa}$ at $3.0\text{ m}^3/\text{s}$; fan at $N_1=900\text{ rpm}$ has $p_{T,\text{fan}}=650-15\dot{Q}_v^2$, $\eta=0.72$; scale to $\dot{Q}_2=3.60\text{ m}^3/\text{s}$. $K=531/3.0^2=59.0\text{ Pa}/(\text{m}^3/\text{s})^2$; $650-15\dot{Q}_1^2=59.0\dot{Q}_1^2\implies\dot{Q}_1=\boxed{2.96\text{ m}^3/\text{s}}$, $p_{T1}=\boxed{518\text{ Pa}}$, $\text{BP}_1=(2.964)(518.2)/0.72=\boxed{2.13\text{ kW}}$ $N_2=900(3.60/2.964)=\boxed{1093\text{ rpm}}$, $p_{T2}=518.2(1093.2/900)^2=\boxed{765\text{ Pa}}$, $\text{BP}_2=2.133(1093.2/900)^3=\boxed{3.82\text{ kW}}$

**8. Dilution, PSME exhaust, and LEV hood (ACGIH and PSME).** (a) Toluene ($\text{MW}=92.14$, $\text{SG}=0.867$, $\text{TLV}=20\text{ ppm}$), $\dot{V}_{\text{liq}}=0.50\text{ L/h}$, $K_{\text{mix}}=5$: $\dot{Q}_{\text{air}}=\frac{24.45\times 10^6(5)(0.867)(0.50)}{(92.14)(20)}=28{,}758\text{ m}^3/\text{h}=\boxed{7.99\text{ m}^3/\text{s};(16{,}926\text{ cfm})}$ (b) PSME machinery room ($G=16\text{ lb}$; $9\text{ kg}$ metric): $Q=100\sqrt{16}=\boxed{400\text{ cfm}}$, $F=\sqrt{16}=\boxed{4.00\text{ ft}^2}$; $F=0.138\sqrt{9}=\boxed{0.414\text{ m}^2}$ (c) Flanged tapered hood ($F_h=0.25$), $A=0.10\text{ m}^2$, $x=0.35\text{ m}$, $V_x=0.75\text{ m/s}$, grinding dust ($V_d\ge 18\text{ m/s}$), junction $620\text{ Pa}$ vs. $540\text{ Pa}$: $\dot{Q}_{\text{flanged}}=0.75(0.75)[10(0.35)^2+0.10]=\boxed{0.745\text{ m}^3/\text{s}}$ (unflanged $0.994\text{ m}^3/\text{s}$) Pick $D=225\text{ mm}$: $V_d=0.7453/(\frac{\pi}{4}0.225^2)=\boxed{18.74\text{ m/s}}$, $VP_d=0.6(18.74)^2=210.8\text{ Pa}$ $SP_h=210.8(1.25)=\boxed{263.5\text{ Pa}}$, $C_e=1/\sqrt{1.25}=\boxed{0.894}$; rebalance (12.9% mismatch): $\dot{Q}_{\text{new}}=0.7453\sqrt{620/540}=\boxed{0.799\text{ m}^3/\text{s}}$

## 4. Traps

1. **Darcy vs. Fanning $f$ (4x error):** $f\approx 0.015$ to $0.04$ is Darcy ($\Delta p_f=f(L/D)p_V$); $f_F\approx 0.003$ to $0.008$ is Fanning ($\Delta p_f=4f_F(L/D)p_V$, Arora 3e).
2. **Huebscher $D_e$ vs. hydraulic $D_h$:** Use $D_e$ for air-duct sizing; use $D_h=2ab/(a+b)$ only when a stem explicitly asks for hydraulic diameter or gives $R_h=A/P$.
3. **Sudden enlargement regain vs. loss:** Static regain is $\rho C_1^2(A_1/A_2)(1-A_1/A_2)$, not Borda-Carnot head loss $\frac{1}{2}\rho C_1^2(1-A_1/A_2)^2$ (underpredicts flow by ~18%).
4. **Suction-side pressure sign:** Upstream of a fan, $p_S=p_T-p_V$ is more negative than $p_T$ because $p_V>0$.
5. **Exit $p_V$ and FSP vs. FTP:** Free atmospheric discharge requires $\text{FTP}=\sum\Delta p_L+p_{V,\text{exit}}$; $\text{FSP}=\text{FTP}-p_{V,\text{out}}$.
6. **Parallel branch losses:** Fan total pressure equals the single critical path (index run), never the sum of parallel branches.
7. **Density drop at constant speed:** Lower $\rho$ keeps volumetric flow $\dot{Q}_v$ constant on a fixed duct; mass flow, pressure, and brake power drop linearly with $\rho$.
8. **Grille velocity order and hardware:** $C_c<C_{fa}<C_0$ (vena contracta). A register has a damper; a grille does not.
9. **Pressure unit slips:** $1\text{ mm H}_2\text{O}=9.81\text{ Pa}$, $1\text{ cm H}_2\text{O}=98.1\text{ Pa}$, $1\text{ in. wg}=249.1\text{ Pa}$.
10. **LEV flange and transport velocity:** Flanged hoods take $0.75\times$ unflanged flow; always verify $V_{d,\text{act}}\ge V_{\text{transport}}$ after picking a standard duct size.
11. **PSME Code clearances:** $20\text{ ft}$ ($6.1\text{ m}$) exhaust clearance from property lines/openings; $2.10\text{ m}$ window AC exhaust height over corridors; $4\%$ ($8\%$ interior) natural ventilation; $121{}^\circ\text{C}$ max duct temp; 20-minute max mechanical air-change interval.

[^1]: Arora 3e (pp. 735-737) rounds intermediate velocities ($C_1=18.1\text{ m/s}$), printing $\text{FTP}=57.01$, $p_{S2}=-50.51$, $p_{S3}=6.2\text{ mm H}_2\text{O}$ (within $0.3\%$).

[^2]: Capote & Mandawe Ch. 6 Prob. 20 (p. VI-23) mistakenly equates $(200-150)$ to Borda-Carnot head loss and prints $Q=0.38\text{ m}^3/\text{s}$ (with typo $\rho=1.02041$). Exact momentum-Bernoulli static regain gives $0.468\approx 0.47\text{ m}^3/\text{s}$.

[^3]: Arora 3e Ex. 21.7 (p. 739) prints the $D_B=0.78\text{ m}$ trial friction drop as $0.781\text{ mm H}_2\text{O}$ (actual $0.657\text{ mm H}_2\text{O}$); converged $D_B=80.0\text{ cm}$ is unchanged.
