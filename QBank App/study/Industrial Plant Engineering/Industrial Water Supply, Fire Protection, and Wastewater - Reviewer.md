---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Industrial Plant Engineering
topic: "Plant utilities & water systems"
drill: ipe-water-fire
board-subject: PIPE
tags:
  - industrial-plant-engineering
  - reviewer
  - water-supply
  - fire-protection
  - wastewater
---

# Industrial Water Supply, Fire Protection, and Wastewater - Reviewer

> [!abstract] What this lesson asks for
> - Define aquifer, artesian well, piezometric surface, wet pit, dead storage, and deep-well pump limits.
> - Size hydropneumatic tanks (Boyle's law, absolute pressure) and apply the PME Code $2\times$ rating.
> - Size overhead tanks with dead storage and compute deep-well pump flow, TDH, and power ($P_w, P_b, P_{\text{in}}$).
> - Classify fires (A to D), commodities (1 to 4), storage types (1 to 3), NFPA 13/14/20 systems, and RA 9514 rules.
> - Compute NFPA 22 fire reserve volume and Hazen-Williams fire main loss (SI and NFPA 13).
> - Size storm runoff (Rational Method), API 421 separators, grit chambers, chlorination dosing, and tank weights.

Full treatment, derivations, and every worked step: [[Industrial Water Supply, Fire Protection, and Wastewater]].

## 1. Terms

- **Aquifer / Ground water:** Permeable subsurface stratum yielding usable water; **ground water** comes from a well tapping an aquifer.
- **Artesian well & piezometric surface:** Taps a confined pressurized aquifer (**flowing artesian well** if ground lies below pressure head). Static levels across artesian wells form the **piezometric surface**; unconfined aquifers form a **water table**.
- **Wet pit & dead storage:** A **wet pit** is a screened suction sump fed by a pond, lake, or stream. **Dead storage** is volume below the lowest outlet, trapping silt.

![[ipe-water-01-well-piezometric-storage.png|420]]
*Confined aquifer, piezometric surface, artesian wells, and basin dead vs. active storage.*

- **Deep-well pump limits (Labra, p. 7):** Shallow-well $\le 25\text{ ft}$ ($7.6\text{ m}$); reciprocating/jet $\le 120\text{ ft}$ ($36.6\text{ m}$, reciprocating $\le 190\text{ L/min}$); vertical turbine $\le 300\text{ ft}$ ($91\text{ m}$) common, $305\text{ m}$ multi-stage; submersible for deep/crooked wells; air-lift for sandy/corrosive wells (no downhole moving parts, low efficiency).
- **Water treatment train:** Turbidity, color, and solids are **physical**; **hardness** ($\text{Ca}^{2+}, \text{Mg}^{2+}$) is **chemical**. **Jackson candle turbidimeter** reads in **ppm**. Stages: coagulation (alum/ferric) and flocculation, media/GAC filtration, sodium-zeolite softening (swaps $\text{Ca}^{2+}/\text{Mg}^{2+}$ for $\text{Na}^+$, TDS unchanged), reverse osmosis ($95\text{–}99\%$ salt rejection), demineralization ($\text{H}^+$ cation + $\text{OH}^-$ anion). Pools use **super-chlorination** then **de-chlorination**.

>
> [!tip] Quick fact Per-capita demand: **$150\text{–}300\text{ L/(person}\cdot\text{day)}$**. Heaviest industrial water user per ton: **paper mill**. **Duhring's rule:** aqueous solution boiling point is linear with pure water's boiling point at the same pressure.
> 

- **Fire classes (Labra, p. 31):** **A** ordinary combustibles (water, dry chemical); **B** flammable liquids/gases (foam, $\text{CO}_2$, dry chemical, clean agent); **C** energized electrical (non-conductive $\text{CO}_2$, clean agent, dry chemical); **D** combustible metals (Class D dry powder, never water). **Wet chemical** serves Class K kitchens. Never install **$\text{CO}_2$ flooding** in occupied areas.
- **RA 9514 / PME Code anchors:**[^1] **Fire wall** $\ge 4\text{ h}$. **Non-combustible** resists ignition at $745\ ^\circ\text{C}$ for $5\text{ min}$. **Horizontal channel**: uninterrupted gap $> 1,524\text{ mm}$ ($5\text{ ft}$).[^2] Business buildings $\ge 15\text{ m}$ tall or exit travel $> 46\text{ m}$ ($150\text{ ft}$) need sprinklers. Zone pressure cap: **$175\text{ psi}$ ($1,207\text{ kPa}$)**.
- **Commodities & storage types:** Class 1 non-combustible in cartons; Class 2 slatted wood crates; Class 3 wood/paper/limited plastics; Class 4 appreciable plastics. Type 1: solid $>4,550$ to $6,400\text{ mm}$ (channeled $>3,650$ to $6,400\text{ mm}$); Type 2: solid $\le 4,500\text{ mm}$ (channeled $\le 3,650\text{ mm}$); Type 3: non-combustible.
- **NFPA 13 sprinklers:** **Wet-pipe** (water); **Dry-pipe** (air/$\text{N}_2$, freezing $<4\ ^\circ\text{C}$); **Pre-action** (air, detector AND head fusion, data centers); **Deluge** (empty pipes, open heads, all discharge together).
- **NFPA 14 standpipes & NFPA 20 pumps:** **Class I** ($2\frac{1}{2}\text{ in.}$, BFP); **Class II** ($1\frac{1}{2}\text{ in.}$, occupants); **Class III** (both, multi-storey/underground). Dry standpipes: $<8$ storeys (local boards). Pumps: **jockey** ($\sim 1\%$ flow), **electric main** (ahead of main disconnect), **diesel backup** (day tank, dual batteries).

![[ipe-water-03-fire-pump-nfpa-system.png|420]]
*NFPA 20/13/14 fire pump station and three-point characteristic curve envelope.*

| NFPA 13 Hazard | Density | Area | Hose | Duration |
| :---- | :---- | :---- | :---- | :---- |
| Light | $0.10\text{ gpm/ft}^2$ | $1,500\text{ ft}^2$ | $100\text{ gpm}$ | $30\text{ min}$ |
| OH1 / OH2 | $0.15 / 0.20\text{ gpm/ft}^2$ | $1,500\text{ ft}^2$ | $250\text{ gpm}$ | $60\text{–}90\text{ min}$ |
| EH1 / EH2 | $0.30 / 0.40\text{ gpm/ft}^2$ | $2,500\text{ ft}^2$ | $500\text{ gpm}$ | $90\text{–}120\text{ min}$ |

- **API vs. CPI separators:** **API 421** captures free oil $\ge 150\ \mu\text{m}$. **CPI** uses inclined ($45^\circ\text{–}60^\circ$) plates, cutting area $60\text{–}80\%$ and capturing $40\text{–}60\ \mu\text{m}$. Neither breaks emulsions (use DAF/demulsifiers).
- **Wastewater train:** **Grit chambers** hold $v_h \approx 1\text{ ft/s}$ ($0.30\text{ m/s}$). **Lime** speeds sedimentation. **Saprophytic bacteria** drive activated sludge, trickling filters, and **intermittent sand filters** (oxidize putrescible matter). **Relative stability** = oxygen available / oxygen required. **Anaerobic digesters** produce **methane ($\text{CH}_4$, $65\text{–}70\%$)**; dewatering uses **vacuum filtration**. Sewage **chlorination**: $0\text{–}25\text{ ppm}$; **neutralization**: pH $6\text{–}8$.

![[ipe-water-04-api-separator-wastewater-train.png|420]]
*API 421 separator trajectory and five-stage wastewater treatment train.*

## 2. Formulas

**Pumps, overhead tanks, and hydropneumatic tanks** $$H=(Z_d-Z_s)+\frac{P_d-P_s}{\gamma}+\frac{V_d^2-V_s^2}{2g}+h_f$$ $$P_w=\gamma QH,\qquad P_b=\frac{P_w}{\eta_p},\qquad P_{\text{in}}=\frac{P_b}{\eta_m},\qquad V_{\text{gross}}=\frac{V_{\text{active}}}{1-f_{\text{dead}}}$$ ($\gamma=9.81\text{ kN/m}^3=62.4\text{ lb/ft}^3$, $Q$ in $\text{m}^3/\text{s}$, $H$ in $\text{m}$, $P$ in $\text{kW}$.)

![[ipe-water-02-booster-hydropneumatic-tank.png|420]]
*Hydropneumatic bladder Boyle's law states and drawdown factor vs. cut-out pressure.*

$$V_t=\frac{V_d}{\dfrac{P_{\text{pre,abs}}}{P_{\min,\text{abs}}}-\dfrac{P_{\text{pre,abs}}}{P_{\max,\text{abs}}}},\qquad V_d=Q_{\text{pump}}t_{\text{run}},\qquad P_{\text{design}}=2P_{\max,\text{g}};(\text{PME})$$ Use **absolute** pressure ($+101.325\text{ kPa}$ or $+14.7\text{ psi}$). For $P_{\text{pre}}=P_{\min}$, $\text{DF}=1-P_{\min,\text{abs}}/P_{\max,\text{abs}}$.

**Fire protection and Hazen-Williams** $$V_{\text{reserve}}=(Q_{\text{sprink}}+Q_{\text{hose}})t_{\text{duration}},\qquad H_{\text{churn}}\le 1.40H_{\text{rated}},\qquad H_{150\%}\ge 0.65H_{\text{rated}}$$ $$h_f=\frac{10.67LQ^{1.852}}{C^{1.852}D^{4.87}};(\text{SI: m, m}^3/\text{s}),\qquad p=\frac{4.52Q^{1.85}}{C^{1.85}d^{4.87}};(\text{NFPA: psi/ft, gpm, in.})$$ $C$: $120$ wet steel, $100$ dry/pre-action steel, $140$ cement-lined ductile iron, $150$ copper/CPVC.

**Storm runoff, API 421, grit chamber, and chlorination** $$Q=0.00278CiA_{\text{ha}};(\text{m}^3/\text{s},; i\text{ in mm/h}),\qquad C_{\text{comp}}=\frac{\sum C_jA_j}{\sum A_j},\qquad Q_{\text{US}}=CiA_{\text{acre}};(\text{ft}^3/\text{s})$$ $$v_t=\frac{gd^2(\rho_w-\rho_o)}{18\mu_w},\qquad A_h=BL=F\frac{Q}{v_t}$$ API 421: $d=1.5\times 10^{-4}\text{ m}$, $v_h\le\min(15v_t, 0.914\text{ m/min})$, $d_s=0.9\text{–}2.4\text{ m}$, $d_s/B=0.3\text{–}0.5$, $L\ge 5B$. Grit: $W=Q/(v_hd)$. Chlorine: $\dot{m}_{\text{Cl}*2}=Q*{\text{m}^3/\text{d}}\times\text{ppm}/1,000\text{ kg/day}$. Units: $1\text{ long ton}=2,240\text{ lb}$, $1\text{ gal}=3.78541\times 10^{-3}\text{ m}^3$, $1\text{ psi}=6.89476\text{ kPa}$.

## 3. Worked answers

**1. Hydropneumatic tank & PME rating** Given: $Q=120\text{ L/min}$, $t_{\text{run}}=2.5\text{ min}$, $P_{\min}=280\text{ kPa(g)}$, $P_{\max}=420\text{ kPa(g)}$, $P_{\text{pre}}=265\text{ kPa(g)}$. $$V_d=(120\text{ L/min})(2.5\text{ min})=\boxed{300\text{ L}}$$ $$P_{\text{pre,abs}}=366.325\text{ kPa},; P_{\min,\text{abs}}=381.325\text{ kPa},; P_{\max,\text{abs}}=521.325\text{ kPa}$$ $$\text{DF}=\frac{366.325}{381.325}-\frac{366.325}{521.325}=0.25798$$ $$V_t=\frac{300\text{ L}}{0.25798}=\boxed{1,163\text{ L}\ (1.163\text{ m}^3)}$$ $$V_{t,\text{eq}}=\frac{300\text{ L}}{1-381.325/521.325}=\boxed{1,117\text{ L}}$$ $$P_{\text{design}}=2(420\text{ kPa(g)})=\boxed{840\text{ kPa(g)}\ (121.8\text{ psig})}$$

**2. Overhead tank & deep-well pump** Given: $400$ staff at $200\text{ L/(person}\cdot\text{day)}$, $140\text{ m}^3/\text{day}$ process, $12\text{ h}$ reserve, $15\%$ dead (gross), $8\text{ h}$ pump shift, $42\text{ m}$ lift, $18\text{ m}$ tower, $h_f=6.5\text{ m}$, $\eta_p=0.72$, $\eta_m=0.90$. $$V_{\text{day}}=\frac{400(200)}{1,000}+140=\boxed{220.0\text{ m}^3/\text{day}}$$ $$V_{\text{active}}=220.0(12/24)=\boxed{110.0\text{ m}^3}$$ $$V_{\text{gross}}=\frac{110.0}{0.85}=\boxed{129.4\text{ m}^3},\quad V_{\text{dead}}=\boxed{19.4\text{ m}^3}$$ $$Q=\frac{220.0\text{ m}^3}{8\times 3,600\text{ s}}=\boxed{0.007639\text{ m}^3/\text{s}\ (458.3\text{ L/min})}$$ $$H=42+18+6.5=66.5\text{ m}$$ $$P_w=(9.81\text{ kN/m}^3)(0.007639\text{ m}^3/\text{s})(66.5\text{ m})=\boxed{4.98\text{ kW}}$$ $$P_b=\frac{4.983}{0.72}=\boxed{6.92\text{ kW}\ (9.28\text{ hp})}$$ $$P_{\text{in}}=\frac{6.921}{0.90}=\boxed{7.69\text{ kW}}$$

**3. Fire reserve tank & NFPA 20 envelope** Given: OH2 ($0.20\text{ gpm/ft}^2$, $1,500\text{ ft}^2$, $250\text{ gpm}$ hose, $90\text{ min}$), balanced sprinkler $340\text{ gpm}$, pump $750\text{ gpm}$ @ $100\text{ psi}$. $$Q_{\text{sprink,min}}=(0.20)(1,500)=\boxed{300\text{ gpm}}$$ $$Q_{\text{total}}=340+250=\boxed{590\text{ gpm}}$$ $$V_{\text{reserve}}=(590\text{ gpm})(90\text{ min})=\boxed{53,100\text{ gal}\ (201.0\text{ m}^3)}$$ $$P_{\text{churn,max}}=1.40(100\text{ psi})=\boxed{140\text{ psi}};(<175\text{ psi})$$ $$Q_{\text{ovl}}=1.50(750\text{ gpm})=\boxed{1,125\text{ gpm}},\quad P_{\text{ovl,min}}=0.65(100\text{ psi})=\boxed{65\text{ psi}}$$

**4. Fire main Hazen-Williams loss** Given: Wet black steel ($C=120$), $D_i=0.1023\text{ m}$ ($4.028\text{ in.}$), $Q=500\text{ gpm}$ ($0.03155\text{ m}^3/\text{s}$), $L=120\text{ m}$ ($393.70\text{ ft}$). $$h_f=\frac{10.67(120)(0.03155)^{1.852}}{(120)^{1.852}(0.1023)^{4.87}}=\boxed{19.90\text{ m}}$$ $$\Delta p_{\text{SI}}=(9.81\text{ kN/m}^3)(19.896\text{ m})=\boxed{195.2\text{ kPa}\ (28.31\text{ psi})}$$ $$p=\frac{4.52(500)^{1.85}}{(120)^{1.85}(4.028)^{4.87}}=0.07161\text{ psi/ft}$$ $$\Delta p_{\text{NFPA}}=(0.07161\text{ psi/ft})(393.70\text{ ft})=\boxed{28.19\text{ psi}\ (194.4\text{ kPa})}$$

**5. Storm runoff & API 421 separator** Given: (a) $2.4\text{ ha}$ ($60\%$ at $0.85$, $40\%$ at $0.30$), $i=110\text{ mm/h}$. (b) $Q_w=1.50\text{ m}^3/\text{min}$, $\rho_w=1,000\text{ kg/m}^3$, $SG_o=0.86$, $\mu_w=0.890\times 10^{-3}\text{ Pa}\cdot\text{s}$, $d=1.5\times 10^{-4}\text{ m}$, $F=1.35$. $$C_{\text{comp}}=0.60(0.85)+0.40(0.30)=\boxed{0.630}$$ $$Q_{\text{storm}}=0.00278(0.630)(110)(2.4)=\boxed{0.462\text{ m}^3/\text{s}}$$ $$v_t=\frac{9.81(1.5\times 10^{-4})^2(140)}{18(0.890\times 10^{-3})}=0.001929\text{ m/s}=\boxed{0.1157\text{ m/min}}$$ $$A_{c,\min}=\frac{1.50\text{ m}^3/\text{min}}{0.914\text{ m/min}}=1.641\text{ m}^2\implies\boxed{B=2.0\text{ m},; d_s=0.90\text{ m}}$$ $$A_h=1.35(1.50/0.1157)=17.50\text{ m}^2$$ $$L_{\text{req}}=17.50/2.0=8.75\text{ m}<5B\implies\boxed{L=10.0\text{ m}}$$

**6. Grit chamber, chlorination & conversions** Given: (a) $Q=0.18\text{ m}^3/\text{s}$, $v_h=0.30\text{ m/s}$, $d=0.75\text{ m}$. (b) $2,500\text{ m}^3/\text{day}$, $12\text{ ppm}$, $65\%$ $\text{Ca(OCl)}*2$. (c) $18\times 24\times 4\text{ ft}$ tank; $200\times 300\text{ mm}$ channel at $2.0\text{ m/s}$. $$W=\frac{0.18}{(0.30)(0.75)}=\boxed{0.80\text{ m}}$$ $$\dot{m}*{\text{Cl}*2}=\frac{2,500(12)}{1,000}=\boxed{30.0\text{ kg/day}}$$ $$\dot{m}*{\text{hypo}}=\frac{30.0}{0.65}=\boxed{46.2\text{ kg/day}}$$ $$W_{\text{water}}=\frac{18(24)(4)(62.4)}{2,240}=\boxed{48.14\text{ long tons}}$$ $$Q_{\text{chan}}=\frac{0.20(0.30)(2.0)}{(0.3048)^3}=\boxed{4.24\text{ ft}^3/\text{s}}$$

## 4. Traps

- **Gauge pressure in Boyle's law:** Add $101.325\text{ kPa}$ ($14.7\text{ psi}$); gauge values undersize tanks by $15\text{–}25\%$.
- **PME $2\times$ rule:** Sets vessel design rating ($2P_{\max,\text{g}}$), not operating cut-out pressure.
- **Dead storage basis:** Check if $\%$ is of gross volume ($V_{\text{active}}/(1-f)$) or active volume ($V_{\text{active}}(1+f)$).
- **Long ton vs. short/metric ton:** Tank weights use **long tons ($2,240\text{ lb}$)**, not $2,000\text{ lb}$ or $2,205\text{ lb}$.
- **Physical vs. chemical water properties:** Hardness is **chemical**; turbidity, color, and solids are **physical**.
- **Piezometric surface vs. water table:** Artesian wells define the **piezometric surface**; unconfined aquifers define the **water table**.
- **Jackson turbidimeter:** Reads in **ppm** (JTU), not NTU.
- **PD 1185 vs. RA 9514 & Halon 1301:** Current law is **RA 9514** and **Halon 1301** is phased out; keep PD 1185/Halon only for older recall.
- **Hose stream allowance:** Add $100, 250,$ or $500\text{ gpm}$ before multiplying by duration.
- **Hazen-Williams $D_i$ & exponents:** Use inside diameter $D_i$; pair $10.67$ with $1.852$ (SI) or $4.52$ with $1.85$ (NFPA 13).
- **API 421 diameter & length floor:** Convert $d=0.015\text{ cm}=1.5\times 10^{-4}\text{ m}$ before squaring; enforce $L\ge 5B$.
- **Aeration vs. deaeration:** Raw-water **aeration** adds $\text{O}_2$; boiler-feed **deaeration** strips $\text{O}_2$.
- **Commercial chlorine purity:** Divide pure $\text{Cl}_2$ mass by available fraction (e.g., $0.65$) for hypochlorite.

[^1]: Older sheets (Labra, p. 31) cite PD 1185 and misspell Halon 1301 as "BROMOTROFLOURROMETHANE." RA 9514 repealed PD 1185 in 2008; the chemical name is bromotrifluoromethane ($\text{CBrF}_3$).

[^2]: Labra (p. 31) prints `1524 M` for horizontal channel length and some transcripts print `not under 3,650 mm` for Storage Type 2. The actual limit is **$1,524\text{ mm}$ ($5\text{ ft}$)**, and Storage Type 2 is **not over $3,650\text{ mm}$** for channeled piles.
