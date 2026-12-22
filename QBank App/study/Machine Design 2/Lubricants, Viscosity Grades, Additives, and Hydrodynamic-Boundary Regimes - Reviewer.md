---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Machine Design 2
topic: "Bearings & lubrication"
drill: md2-lubricants-regimes
board-subject: MD
tags:
  - machine-design-2
  - reviewer
  - lubricants
  - bearings
---

# Lubricants, Viscosity Grades, Additives, and Hydrodynamic-Boundary Regimes - Reviewer

> [!abstract] What this lesson asks for
> - Convert dynamic, kinematic, and Saybolt Universal Seconds (SSU) viscosities with temperature-corrected $SG$, and compute viscous shear drag and power loss.
> - Compute ASTM D2270 Viscosity Index (VI) and match ISO VG, SAE J300 crankcase, and SAE J306 gear grades.
> - Define thermal/chemical oil properties (cloud, pour, flash, fire, TAN/TBN, demulsibility, oiliness) and apply the Arrhenius $10^\circ\text{C}$ oxidation rule.
> - Separate API base-oil groups, additive functions, grease thickeners, NLGI grades, and solid lubricants (graphite, $\text{MoS}_2$, PTFE).
> - Classify boundary, mixed, and full-film regimes ($\Lambda$, Stribeck curve) and compute McKee friction, Petroff friction, Sommerfeld number, and safe $3K$/$15K$ limits.

Full treatment, derivations, and every worked step: [[Lubricants, Viscosity Grades, Additives, and Hydrodynamic-Boundary Regimes]].

## 1. Terms

- **Asperities and adhesive wear**: Microscopic surface peaks that carry dry contact loads, weld, and shear apart. Lubricants separate them to cut friction, stop wear, carry heat, block rust/corrosion, and flush debris or seal clearances.
- **Dynamic ($\mu$ or $Z$) vs. kinematic ($\nu$) viscosity**: Dynamic viscosity resists sliding shear; kinematic viscosity ($\nu=\mu/\rho$) governs gravity capillary flow. Heating cuts liquid viscosity by 75% to 90% from $40^\circ\text{C}$ to $90^\circ\text{C}$ (weaker cohesion), while raising gas viscosity (higher molecular momentum exchange).
- **Saybolt Universal Seconds (SSU)**: Drain time $S$ (seconds) for $60\ \text{mL}$ of oil through a standard Saybolt orifice.
- **Viscosity Index (VI)**: Dimensionless measure of viscosity stability with temperature; higher VI means less thinning when hot. Introduced by Dean and Davis (1929) to indicate refining degree ($\text{VI}=100$ Pennsylvania paraffinic, $\text{VI}=0$ Gulf Coast naphthenic).
- **Oil grades**:
  - **ISO VG (ISO 3448)**: Industrial oils graded by midpoint $\nu$ ($\text{cSt}$) at $40^\circ\text{C}$, $\pm 10\%$ band (ISO VG 68: $61.2$ to $74.8\ \text{cSt}$).
  - **SAE J300 (engine)**: Cold "W" cranking rating plus $100^\circ\text{C}$ band; multigrades (e.g., 10W-30) add VI-improver polymers.
  - **SAE J306 (gear)**: Offset scale (75W to 140) to prevent engine-oil mix-ups; SAE 90 gear oil matches SAE 40 to 50 engine oil ($\approx$ ISO VG 150 to 220).

![[lub-03-iso-sae-grade-comparison.webp|420]]
*Kinematic viscosity equivalence at $40^\circ\text{C}$ across ISO VG, SAE J300, and SAE J306. Reading pack Fig. 3.*

- **Thermal and chemical properties**: **Cloud point** (first wax haze); **pour point** (lowest gravity-flow temperature; keep $\ge 10^\circ\text{C}$ below startup); **flash point** (brief vapor ignition, $190$ to $230^\circ\text{C}$); **fire point** (sustained 5 s burning, $20$ to $30^\circ\text{C}$ above flash); **TAN/TBN** ($\text{mg KOH/g}$; rising TAN tracks oxidation, falling TBN tracks detergent depletion); **demulsibility** (water shedding); **oiliness** (polar adsorption for boundary friction).
- **API base oils**: Mineral Groups I (solvent-refined), II (hydrotreated), III (hydrocracked, $\text{VI}>120$); synthetic Groups IV (PAO, $\text{VI}=130$ to $150$, pour $<-40^\circ\text{C}$) and V (esters, PAGs).

| Additive (Zone) | Chemistry | Function |
| :---- | :---- | :---- |
| Anti-foam (air-oil) | Dimethyl silicones | Burst air bubbles before pump suction |
| VI improver (bulk) | OCP, PMA polymers | Expand hot to slow thinning; shear-thin in gears |
| Pour depressant (bulk) | Polymethacrylates | Prevent wax gel interlocking when cold |
| Antioxidant (bulk) | Phenols, amines | Slow free-radical oxidation and sludge |
| Dispersant (bulk) | Ashless succinimides | Suspend soot/sludge until filtered |
| Demulsifier (bulk) | Alkoxylated resins | Speed water separation |
| Detergent (metal) | Ca/Mg sulfonates | Clean hot metal and neutralize acids (TBN) |
| Anti-wear, AW (metal) | ZDDP | Sacrificial film for moderate boundary contact |
| Extreme pressure, EP (metal) | Sulfur-phosphorus | React at flash heat to stop scuffing; active S corrodes bronze/brass |
| Friction modifier (metal) | Fatty acids, Mo | Raise oiliness to cut boundary friction |
| Rust / anti-corrosion (metal) | Amines / triazoles | Rust guards ferrous steel; anti-corrosion guards non-ferrous babbitt/bronze |

![[lub-05-additive-mechanisms.webp|420]]
*Spatial zones of additive action: air-oil interface, bulk oil, and metal surface. Reading pack Fig. 5.*

- **Greases**: $70\%$ to $95\%$ base oil in $5\%$ to $20\%$ thickener plus $0\%$ to $10\%$ additives. Stay $30$ to $50^\circ\text{C}$ below **dropping point**: lithium ($180$ to $200^\circ\text{C}$, all-purpose), lithium complex ($>260^\circ\text{C}$), calcium/lime ($80$ to $100^\circ\text{C}$, water-resistant), sodium/soda ($150$ to $175^\circ\text{C}$, water-soluble, dry service)[^1], polyurea ($>240^\circ\text{C}$, motors), clay (non-melting). **NLGI** grades 000 (semi-fluid) to 6 (block) by ASTM D217 worked penetration at $25^\circ\text{C}$ (lower penetration is stiffer; **NLGI 2**, $265$ to $295$, is standard). Fill housings only $30\%$ to $50\%$ to avoid churning heat.
- **Solid lubricants**: **Graphite** works in air up to $\sim 450^\circ\text{C}$ but needs moisture and turns abrasive in vacuum; **$\text{MoS}_2$** works in vacuum and shock loads (oxidizes above $350$ to $400^\circ\text{C}$); **PTFE** gives $\mu\approx 0.04$ to $0.10$ for light dry bushings up to $\sim 260^\circ\text{C}$.
- **Lubrication regimes**: **Boundary ($\Lambda<1$)** has asperity contact through chemical films ($\mu\approx 0.05$ to $0.15$); **mixed ($1\le\Lambda<3$)** shares load between fluid and peaks; **full-film ($\Lambda\ge 3$)** separates surfaces completely ($\mu\approx 0.001$ to $0.01$) via **hydrodynamic (HD)** wedges, **elastohydrodynamic (EHL)** flattening plus piezoviscosity at $1$ to $3\ \text{GPa}$, or **hydrostatic** external pumping at zero speed.

![[lub-01-asperity-film-separation.webp|420]]
*Asperity contact across boundary, mixed, and full-film regimes relative to composite roughness $R_q$. Reading pack Fig. 1.*

> [!tip] Quick fact Keep mineral-oil sumps below $90$ to $105^\circ\text{C}$ (rolling bearings $<150^\circ\text{C}$). On the Stribeck curve, $ZN/p > K$ is thermally self-regulating; $ZN/p < K$ runs away to seizure.

## 2. Formulas

Notation split: Khurmi Ch. 26 uses $Z$ ($\text{kg/m}\cdot\text{s}$) for viscosity and $\mu$ for friction; Faires, AERC Day 34, and Llovido Sec. R use $\mu$ ($\text{reyns}$ or $\text{Pa}\cdot\text{s}$) for viscosity and $f$ for friction.[^2]

### Viscosity, shear drag, SSU, and $SG$ correction

$$\tau=\mu\frac{V}{h},\qquad F=\tau A,\qquad T=F\frac{d}{2},\qquad P=FV,\qquad \nu=\frac{\mu}{\rho},\qquad Z_{\text{cP}}=SG\times\nu_{\text{cSt}}$$

$$\nu_{\text{cSt}}=0.22S-\frac{180}{S}\ (S>100\ \text{s}),\qquad Z_{\text{kg/m}\cdot\text{s}}=SG_t\left(0.00022S-\frac{0.18}{S}\right)$$

$$SG_t=SG_{15.5^\circ\text{C}}-0.000657(t_{^\circ\text{C}}-15.5)\qquad\text{or}\qquad SG_t=SG_{60^\circ\text{F}}-0.00035(t_{^\circ\text{F}}-60)$$

- Conversions: $1\ \text{Pa}\cdot\text{s}=1\ \text{kg/m}\cdot\text{s}=10\ \text{P}=1000\ \text{cP}$; $1\ \text{cSt}=10^{-6}\ \text{m}^2/\text{s}$; $1\ \text{reyn}=6894.76\ \text{Pa}\cdot\text{s}\approx 6.9\times 10^6\ \text{cP}$.
- Concentric journal: $V=\pi dN/60$ ($\text{m/s}$), $A=\pi dL$ ($\text{m}^2$), $h=c_r=c_d/2$ ($\text{m}$).

![[lub-02-viscosity-temperature-sae.webp|420]]
*Dynamic viscosity $Z$ ($\text{kg/m}\cdot\text{s}$) vs. temperature for SAE 10 to 40 oils. Khurmi Table 26.2; Reading pack Fig. 2.*

### Viscosity Index and Arrhenius oxidation life

$$\text{VI}=\frac{L-U}{L-H}\times 100\ (\text{VI}\le 100),\qquad L(T)=L_0\cdot 2^{-(T-T_0)/10}\ (T\gtrsim 60\text{ to }65^\circ\text{C})$$

- $U,L,H$ are in $\text{cSt}$ at $40^\circ\text{C}$ matching the oil's $100^\circ\text{C}$ viscosity $Y$; every $+10^\circ\text{C}$ ($+18^\circ\text{F}$) halves oil life $L_0$.

![[lub-04-thermal-points-oxidation.webp|420]]
*Mineral-oil thermal operating window and Arrhenius $10^\circ\text{C}$ oxidation life curve. Reading pack Fig. 4.*

### Specific film thickness, Petroff, Sommerfeld, and McKee

$$\Lambda=\frac{h_{\min}}{\sqrt{R_{q1}^2+R_{q2}^2}},\qquad T_f=\frac{4\pi^2\mu r^3 L n_s}{c_r},\qquad f=2\pi^2\left(\frac{\mu n_s}{p}\right)\left(\frac{r}{c_r}\right),\qquad S=\left(\frac{r}{c_r}\right)^2\frac{\mu n_s}{p}$$

$$\mu=\frac{33}{10^8}\left(\frac{ZN}{p}\right)\left(\frac{d}{c}\right)+k,\qquad \frac{ZN}{p}\ge 3K\text{ (steady)},\qquad \frac{ZN}{p}\ge 15K\text{ (shock)}$$

- Petroff/Sommerfeld use consistent SI or IPS units: $\mu$ ($\text{Pa}\cdot\text{s}$), $n_s=N/60$ ($\text{rev/s}$), $r,L,c_r$ ($\text{m}$), $p=W/(2rL)$ ($\text{Pa}$).
- McKee uses Khurmi units: $Z$ ($\text{kg/m}\cdot\text{s}$), $N$ ($\text{rpm}$), $p=W/(dl)$ ($\text{N/mm}^2$), diametral $c$, $k=0.002$ ($0.75\le l/d\le 2.8$).

![[lub-07-stribeck-curve-regimes.webp|420]]
*Stribeck curve ($\mu$ vs. $ZN/p$) showing bearing modulus $K$, safe limits ($3K$, $15K$), and $\Lambda$ regimes. Reading pack Fig. 7.*

## 3. Worked answers

### 1. SSU to cSt, cP, kg/m·s, and micro-reyns

Given: $S=220\ \text{SSU}$ at $60^\circ\text{C}$, $SG_{15.5}=0.895$. $$SG_{60}=0.895-0.000657(60-15.5)=0.8658$$ $$\nu=0.22(220)-180/220=47.58\ \text{cSt}$$ $$Z_{\text{cP}}=0.8658(47.58)=41.19\ \text{cP}\implies Z=0.04119\ \text{kg/m}\cdot\text{s}$$ $$\mu=0.04119/6894.76=5.97\times 10^{-6}\ \text{reyn}$$ $$\boxed{SG_{60}=0.866,\quad\nu=47.6\ \text{cSt},\quad Z=41.2\ \text{cP}=0.0412\ \text{kg/m}\cdot\text{s},\quad\mu=5.97\ \mu\text{reyn}}$$

### 2. Viscous shear drag and power loss (SAE 10 vs. SAE 40)

Given: $d=80\ \text{mm}$, $L=100\ \text{mm}$, $N=1500\ \text{rpm}$, $c_d=0.16\ \text{mm}$ ($h=8.0\times 10^{-5}\ \text{m}$), $60^\circ\text{C}$ ($Z_{10}=0.014$, $Z_{40}=0.046\ \text{Pa}\cdot\text{s}$). $$V=\pi(0.080)(1500)/60=6.2832\ \text{m/s},\qquad A=\pi(0.080)(0.100)=0.025133\ \text{m}^2$$ $$\tau_{10}=(0.014)(6.2832)/(8.0\times 10^{-5})=1099.56\ \text{Pa},\qquad F_{10}=27.63\ \text{N},\qquad T_{10}=1.105\ \text{N}\cdot\text{m},\qquad P_{10}=173.6\ \text{W}$$ $$\tau_{40}=(0.046)(6.2832)/(8.0\times 10^{-5})=3612.83\ \text{Pa},\qquad F_{40}=90.80\ \text{N},\qquad T_{40}=3.632\ \text{N}\cdot\text{m},\qquad P_{40}=570.5\ \text{W}$$ $$\boxed{\text{SAE 10: }F=27.6\ \text{N},\ P=173.6\ \text{W};\qquad\text{SAE 40: }F=90.8\ \text{N},\ P=570.5\ \text{W}\ (3.29\times)}$$

### 3. Viscosity Index and ISO VG 68 check

Given: $U=72.0\ \text{cSt}$ ($40^\circ\text{C}$), $Y=8.60\ \text{cSt}$ ($100^\circ\text{C}$), $L=123.3\ \text{cSt}$, $H=68.78\ \text{cSt}$. $$\text{VI}=\frac{123.3-72.0}{123.3-68.78}\times 100=94.1,\qquad\text{ISO VG 68: }0.90(68)=61.2\text{ to }1.10(68)=74.8\ \text{cSt}$$ $$\boxed{\text{VI}=94.1;\quad\text{passes ISO VG 68}}$$

### 4. ISO VG selection from dynamic viscosity

Given: $Z=0.088\ \text{kg/m}\cdot\text{s}$ at $40^\circ\text{C}$, $SG_{40}=0.875$. $$Z_{\text{cP}}=88.0\ \text{cP},\qquad\nu_{40}=88.0/0.875=100.57\ \text{cSt}\in[90.0,\ 110.0]\ \text{cSt}$$ $$\boxed{\text{ISO VG 100}\ (\nu_{40}=100.6\ \text{cSt};\ \approx\text{SAE 30 engine / SAE 80W-85W gear})}$$

### 5. Arrhenius $10^\circ\text{C}$ oxidation life

Given: $L_0=4000\ \text{h}$ at $T_0=65^\circ\text{C}$, new $T=95^\circ\text{C}$. $$n=(95-65)/10=3\implies L(95^\circ\text{C})=4000\cdot 2^{-3}=500\ \text{h}$$ $$\boxed{L=500\ \text{h}}$$

### 6. Stribeck margins, McKee, Petroff, and Sommerfeld

Given: $d=75\ \text{mm}$, $l=100\ \text{mm}$, $c=0.12\ \text{mm}$, $W=12\ \text{kN}$, $N=900\ \text{rpm}$, $Z=0.034\ \text{kg/m}\cdot\text{s}$, $K=1.4$. $$l/d=1.333\ (k=0.002),\qquad p=12000/(75\times 100)=1.60\ \text{N/mm}^2$$ $$ZN/p=(0.034)(900)/1.60=19.125=13.66K\ (\ge 3K=4.2\text{ OK},\ <15K=21.0\text{ fails})$$ $$\mu=(33/10^8)(19.125)(75/0.12)+0.002=0.00394+0.002=0.00594$$ $$n_s=900/60=15.0\ \text{rev/s},\qquad r/c_r=75/0.12=625,\qquad p=1.60\times 10^6\ \text{Pa}$$ $$f=2\pi^2\left(\frac{0.034\times 15.0}{1.60\times 10^6}\right)(625)=0.00393,\qquad S=625^2\left(\frac{0.034\times 15.0}{1.60\times 10^6}\right)=0.1245$$ $$\boxed{ZN/p=19.13\ (\text{steady OK, shock fails});\ \mu=0.00594;\ f=0.00393;\ S=0.1245}$$

### 7. Specific film thickness $\Lambda$ and required $h_{\min}$

Given: $R_{q1}=0.40\ \mu\text{m}$, $R_{q2}=0.80\ \mu\text{m}$, $h_{\min}=1.60\ \mu\text{m}$. $$R_q=\sqrt{0.40^2+0.80^2}=0.8944\ \mu\text{m},\qquad\Lambda=1.60/0.8944=1.79\ (\text{mixed})$$ $$h_{\min,\text{req}}=3.0(0.8944)=2.68\ \mu\text{m}$$ $$\boxed{\Lambda=1.79\ (\text{mixed});\qquad h_{\min,\text{req}}=2.68\ \mu\text{m}}$$

## 4. Traps

- **Reading VI as viscosity**: High VI means a flatter viscosity-temperature slope, not a thicker oil at $40^\circ\text{C}$.
- **Matching dynamic viscosity to ISO VG**: ISO VG is kinematic ($\text{cSt}$) at $40^\circ\text{C}$; convert $\text{Pa}\cdot\text{s}$ to $\text{cP}$ and divide by $SG_{40}$ first.
- **Skipping $SG$ temperature correction**: Correct $SG_{15.5}$ or $SG_{60^\circ\text{F}}$ to test temperature before finding $Z$ from SSU.
- **Mixing $Z/\mu$ and $\mu/f$ conventions**: Check whether $\mu$ is friction or viscosity, and use radial clearance $c_r=c_d/2$ in Petroff's torque formula.
- **Misreading SAE 90 gear oil**: SAE J306 is offset upward; SAE 90 gear oil matches SAE 40 to 50 crankcase oil.
- **Shuffling additive pairs**: Detergents (metallic, neutralize acids) vs. dispersants (ashless, suspend soot); rust (ferrous steel) vs. anti-corrosion (non-ferrous alloys); AW (ZDDP) vs. EP (S-P, active sulfur corrodes yellow metals).
- **Khurmi Ch. 27 grease split**: Modern practice classes calcium soap as water-resistant and sodium soap as water-soluble; Khurmi p. 1018 reverses that pairing.[^3]
- **Operating at minimum friction $K$**: Minimum friction sits at thermal instability; keep $ZN/p\ge 3K$ (steady) or $\ge 15K$ (shock).
- **Over-packing grease**: Filling a bearing housing 100% causes churning heat and seal failure; fill 30% to 50%.

[^1]: Modern tribology handbooks (NLGI, STLE, Shigley) classify calcium soap as water-resistant ($80$ to $100^\circ\text{C}$) and sodium soap as water-soluble ($150$ to $175^\circ\text{C}$). Khurmi Ch. 27 (p. 1018) reverses this pairing.

[^2]: Khurmi Ch. 26 writes viscosity as $Z$ ($\text{kg/m}\cdot\text{s}$) and friction as $\mu$; Faires, AERC Day 34, and Llovido Sec. R write viscosity as $\mu$ ($\text{reyns}$ or $\text{Pa}\cdot\text{s}$) and friction as $f$.

[^3]: Modern tribology handbooks (NLGI, STLE, Shigley) classify calcium soap as water-resistant ($80$ to $100^\circ\text{C}$) and sodium soap as water-soluble ($150$ to $175^\circ\text{C}$). Khurmi Ch. 27 (p. 1018) reverses this pairing.
