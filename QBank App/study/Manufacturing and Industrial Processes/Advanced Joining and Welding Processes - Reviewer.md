---
type: reviewer
area: Machine Design, Materials and Shop Practice
subject: Manufacturing and Industrial Processes
topic: "Welding & joining processes"
drill: mfg-advanced-joining-and-welding
board-subject: MD
tags:
  - manufacturing-and-industrial-processes
  - reviewer
  - welding
  - joining
---

# Advanced Joining and Welding Processes - Reviewer

> [!abstract] What this lesson asks for
> - Classify fusion welding, solid-state welding, brazing, and soldering, plus the five basic joints.
> - Decode AWS SMAW electrode codes (E6010, E7018) and select DCEP, DCEN, or AC polarity.
> - Match arc, chemical, beam, resistance, and solid-state processes to metals and shop limits.
> - Solve oxy-acetylene cutting time, gas consumption, arc time, heat input, spot-weld heating, and Carbon Equivalent ($CE$).
> - Apply the $450^\circ\text{C}$ ($840^\circ\text{F}$) brazing/soldering split, sweating vs. wiping, flux cleanup, weld defects, and NDT limits.

Full treatment, derivations and every worked step: [[Advanced Joining and Welding Processes]].

## 1. Terms

- **Joining families:** **Fusion welding** melts base metals (**autogenous** = no filler). **Solid-state welding** joins below $T_m$ by pressure, friction, or diffusion. **Brazing and soldering** melt only lower-melting filler drawn by capillary action. Five joints: butt, lap, T-joint, corner, edge.
- **SMAW, polarity, and AWS codes:** Flux-coated stick rod ($\sim 5000\text{ to }6000^\circ\text{C}$); coating gives shielding gas, slag, arc stability, and alloying. **DCEP** (electrode $+$, reverse) gives deep SMAW penetration and oxide cleaning; **DCEN** (electrode $-$, straight) protects tungsten in GTAW on steel; **AC** stops DC **arc blow** and cleans $\text{Al}_2\text{O}_3$ ($2050^\circ\text{C}$) in GTAW on Al/Mg. **AWS A5.1 (`EXXYZ`):** `XX` = min UTS ($\text{ksi}$); `Y` = position (`1` all, `2` flat/horizontal fillet); `Z` = flux/current. **E6010:** $60\text{ ksi}$, cellulose sodium, DCEP only, deep root. **E7018:** $70\text{ ksi}$, low-hydrogen iron-powder, AC/DCEP, store in heated oven.

![[d4b-6-arc-welding-processes.png|420]]
*SMAW, GTAW, and SAW comparison with AWS A5.1 E7018 code breakdown. Groover, Ch. 30; AWS Welding Handbook.*

### Arc, chemical, and high-energy processes

| Process | Source / Shielding | Key Limit & Primary Use |
| :---- | :---- | :---- |
| **GMAW (MIG/MAG)** | Solid wire; Ar/He (MIG) or $\text{CO}_2$/mix (MAG); no slag | 4 modes: short-circuit, globular, spray ($\ge 80\%\text{ Ar}$), pulsed; fast sheet/structural |
| **FCAW** | Tubular flux-cored wire; core flux (+ optional gas); slag | `FCAW-S` tolerates outdoor wind; high-deposition structural |
| **GTAW (TIG)** | Non-consumable W; Ar/He; no slag | DCEN on steel, AC on Al/Mg; highest purity, thin/reactive metals |
| **SAW** | Bare wire under granular flux mound; no UV/spatter | $\eta = 90\text{ to }99\%$; flat/horizontal only; thick vessels, hulls |
| **PAW** | Constricted W arc ($20,000\text{ to }30,000^\circ\text{C}$) | Keyhole up to $10\text{ mm}$; deep single-pass precision |
| **ESW** | Wire in resistive molten slag ($\sim 1900^\circ\text{C}$) | Arc at startup only; vertical thick plates ($25\text{ to }300+\text{ mm}$) |
| **Thermit (TW)** | $8\text{Al}+3\text{Fe}_3\text{O}_4 \to 9\text{Fe}+4\text{Al}_2\text{O}_3$ ($\sim 2500\text{ to }3000^\circ\text{C}$) | No electricity; railroad rails, heavy casting repair |
| **EBW** | Electron beam ($25\text{ to }200\text{ kV}$); vacuum ($10^{-3}\text{ to }10^{-5}\text{ torr}$) | Emits X-rays; $20:1$ keyhole; reactive Ti/Zr, deep joints |
| **LBW** | $\text{CO}_2$ ($10.6\ \mu\text{m}$), Nd:YAG/fiber ($1.06\ \mu\text{m}$); open air + gas | No vacuum/X-rays; high reflection on Al, Cu; robotic keyhole |

- **OAW flames and OFC:** Primary inner cone ($\text{C}_2\text{H}_2+\text{O}_2 \to 2\text{CO}+\text{H}_2$, $\sim 3100\text{ to }3400^\circ\text{C}$). **Neutral** ($1.0\text{ to }1.1:1$): steel, stainless, cast iron, Cu. **Carburizing** ($<1.0:1$, white feather): high-C steel, hardfacing, Al, Pb. **Oxidizing** ($>1.15:1$, hissing, hottest): embrittles steel; used on brass/bronze ($\text{ZnO}$ barrier). **OFC** oxidizes hot carbon steel ($\sim 870^\circ\text{C}$) into liquid $\text{Fe}_3\text{O}_4$; fails on stainless ($\text{Cr}_2\text{O}_3$) and Al ($\text{Al}_2\text{O}_3$). Free acetylene is unstable above **$15\text{ psig}$ ($103\text{ kPa}$ gauge)**; store dissolved in **acetone**.

![[d4b-6-oxyacetylene-flames.png|420]]
*Neutral, carburizing, and oxidizing oxy-acetylene flames and metal uses. Groover, Ch. 30.*

- **Resistance welding (RW):** Joule heat ($H=I^2Rt$) plus clamping force, no filler/gas. Faying interface $R_f$ is the largest series resistance, melting an internal nugget while copper electrodes cool outer faces. Cycle: **squeeze, weld, hold, off**. Variants: **RSW** (auto sheet spots), **RSEW** (wheel electrodes, leak-tight seams), **RPW** (projections, multi-weld), **FW** (arc flashing cleans ends before upset) vs. **UW** (pressed butt resistance heating).

![[d4b-6-resistance-ebw-lbw.png|420]]
*RSW resistance profile peaking at $R_f$, and arc vs. keyhole (EBW/LBW) cross-sections. Groover, Ch. 30.*

- **Solid-state welding:** **Cold (CW):** room-temp $50\text{ to }90\%$ deformation on Al/Cu; board answer for dissimilar metals without heat. **Roll (ROW):** clad strips/coins. **Friction (RFW):** spin bar against mating part, then upset. **Friction stir (FSW):** rotating shoulder and pin ($0.7\text{ to }0.8,T_m$); welds 2xxx/7xxx Al without hot cracking. **Ultrasonic (USW):** $15\text{ to }60\text{ kHz}$ shear for foils/tabs. **Diffusion (DFW):** $0.5\text{ to }0.8,T_m$ in vacuum. **Explosion (EXW):** oblique blast gives a **wavy interface** for dissimilar plate cladding.
- **Brazing vs. soldering:** AWS boundary is **$450^\circ\text{C}$ ($840^\circ\text{F}$)** filler liquidus (**brazing** $>450^\circ\text{C}$, **soldering** $\le 450^\circ\text{C}$); base metals never melt; capillary clearance $0.025\text{ to }0.20\text{ mm}$. **Sweating:** tin both surfaces, flux, clamp, reheat. **Wiping:** join lead pipes by shaping pasty solder ($30\text{Sn-}70\text{Pb}$) with a cloth pad. **Fluxes:** rosin (non-corrosive, electronics), borax/fluorides (brazing), acid/inorganic ($\text{ZnCl}_2$, **muriatic acid $\text{HCl}$**; must be washed and neutralized thoroughly after soldering so acid does not eat the metal).

![[d4b-6-solid-state-brazing.png|420]]
*FSW stir zone, EXW wavy bond, and AWS $450^\circ\text{C}$ brazing/soldering split. Groover, Ch. 30-31.*

- **Metallurgy, defects, and NDT:** **FZ** melts fully (columnar dendrites); **HAZ** stays solid ($T>727^\circ\text{C}$ in steel), with coarse-grained HAZ ($1100\text{ to }1500^\circ\text{C}$) most crack-prone. EBW/LBW give narrowest HAZ; OAW widest. **Hot cracking** tears the FZ centerline during solidification (S/P films). **Cold cracking (HIC)** occurs in the HAZ below $\sim 200^\circ\text{C}$ (martensite + $\text{H}_2$ + tensile stress). Destructive tests: tensile, guided bend, Charpy, macro-etch.

| NDT | Detects | Material / Access Limit |
| :---- | :---- | :---- |
| **VT** | Surface cracks, undercut, profile | Surface only; always first |
| **PT** | Fine surface-breaking cracks | Non-porous (works on Al, Cu, 304/316 SS) |
| **MT** | Surface and shallow subsurface ($\le 3\text{ mm}$) | **Ferromagnetic only** (fails on Al, Cu, austenitic SS) |
| **ET** | Surface/near-surface flaws | Conductive metals only |
| **RT** | **Internal volumetric** (porosity, slag) | Two-sided access; radiation safety |
| **UT** | **Internal planar** (cracks, LOF) + depth | Needs liquid couplant; coarse grains scatter sound |

![[d4b-6-haz-metallurgy-ce.png|420]]
*FZ/HAZ temperature profile and IIW Carbon Equivalent weldability zones. Kalpakjian & Schmid, Ch. 30.*

![[d4b-6-weld-defects-ndt.png|420]]
*Seven weld defect locations and NDT capability limits. Groover, Ch. 29; AWS Welding Handbook.*

## 2. Formulas

- **Cutting/welding time & gas:** $t=L/v$; $V_{\text{tot}}=L_{\text{ft}}(\dot{v}_{\text{O}_2}+\dot{v}_{\text{C}_2\text{H}_2})$. $1\text{ ft}=12\text{ in}=30.48\text{ cm}=304.8\text{ mm}$; $1\text{ m}^3=35.3147\text{ ft}^3$ ($1\text{ ft}^3=0.028317\text{ m}^3$).
- **Arc heat input & weld area (Groover, Ch. 29):** $V$ ($\text{V}$), $I$ ($\text{A}$), $v$ ($\text{mm/s}$), $\eta$ ($0.60\text{ to }0.99$), $\eta_m$ ($0.30\text{ to }0.65$), $u_m$ ($\sim 10.0\text{ J/mm}^3$ steel, $2.9\text{ J/mm}^3$ Al): $$P_{\text{gross}}=VI, \qquad H_{\text{nom}}=\frac{VI}{v}, \qquad H_{\text{net}}=\frac{\eta VI}{v}, \qquad A_w=\frac{\eta_m H_{\text{net}}}{u_m}$$
- **Resistance spot welding (Groover, Ch. 30):** $I$ ($\text{A}$), $R$ ($\Omega$), $t$ ($\text{s}$; $N_{\text{cycles}}/60$ at $60\text{ Hz}$), nugget $d,h$ ($\text{mm}$): $$H=I^2Rt, \qquad V_n=\frac{\pi}{4}d^2h, \qquad H_{\text{melt}}=u_m V_n, \qquad H_{\text{lost}}=H-H_{\text{melt}}$$
- **IIW Carbon Equivalent (wt% directly):** $\le 0.40\%$ good; $0.40\text{ to }0.60\%$ moderate (preheat + low-H); $>0.60\%$ poor (high preheat + low-H + PWHT): $$CE=\%\text{C}+\frac{\%\text{Mn}}{6}+\frac{\%\text{Cr}+\%\text{Mo}+\%\text{V}}{5}+\frac{\%\text{Ni}+\%\text{Cu}}{15}$$

## 3. Worked answers

### 1. Oxy-acetylene lengthwise cutting time

**Given:** (a) $5\times 10\text{ ft}\times 4\text{ in}$ plate, $v_a=25.4\text{ cm/min}$; (b) $4\times 8\text{ ft}\times 2.5\text{ cm}$ plate, $v_b=3.8\text{ to }4.0\text{ mm/s}$. $$L_a=(10\text{ ft})(30.48\text{ cm/ft})=304.80\text{ cm}, \qquad t_a=\frac{304.80\text{ cm}}{25.4\text{ cm/min}}(60\text{ s/min})=\boxed{720\text{ s}}$$ $$L_b=(8\text{ ft})(304.8\text{ mm/ft})=2,438.40\text{ mm}, \qquad v_{\text{avg}}=\frac{3.8+4.0}{2}=3.90\text{ mm/s}$$ $$t_b=\frac{2,438.40\text{ mm}}{(3.90\text{ mm/s})(60\text{ s/min})}=\boxed{10.42\text{ min}}$$

### 2. Oxy-acetylene gas consumption

**Given:** $\dot{v}_{\text{O}_2}=9$, $\dot{v}_{\text{C}_2\text{H}_2}=7\text{ ft}^3/\text{ft}$; (a) $L_a=5\text{ ft}$; (b) $L_b=42\text{ in}$. $$V_a=(5\text{ ft})(9+7\text{ ft}^3/\text{ft})=\boxed{80.0\text{ ft}^3}$$ $$V_b=\left(\frac{42\text{ in}}{12\text{ in/ft}}\right)(16\text{ ft}^3/\text{ft})(0.0283168\text{ m}^3/\text{ft}^3)=\boxed{1.59\text{ m}^3}$$

### 3. Electric arc welding travel time

**Given:** $v=18\text{ in/min}$ ($\frac{1}{2}\text{ in}$ plate); (a) $L_a=2.5\text{ ft}$; (b) $L_b=3.0\text{ ft}$. $$t_a=\frac{(2.5\text{ ft})(12\text{ in/ft})}{18\text{ in/min}}=\boxed{1.67\text{ min}}\ (100\text{ s}), \qquad t_b=\frac{(3.0\text{ ft})(12\text{ in/ft})}{18\text{ in/min}}=\boxed{2.00\text{ min}}$$

### 4. Arc heat input and weld cross-section

**Given:** $V=24\text{ V}$, $I=220\text{ A}$, $v=8.0\text{ mm/s}$, $\eta=0.85$, $\eta_m=0.65$, $u_m=10.0\text{ J/mm}^3$. $$P_{\text{gross}}=(24\text{ V})(220\text{ A})=\boxed{5.28\text{ kW}}, \qquad H_{\text{nom}}=\frac{5,280\text{ J/s}}{8.0\text{ mm/s}}=\boxed{0.660\text{ kJ/mm}}$$ $$H_{\text{net}}=(0.85)(0.660\text{ kJ/mm})=\boxed{0.561\text{ kJ/mm}}, \qquad A_w=\frac{(0.65)(561.0\text{ J/mm})}{10.0\text{ J/mm}^3}=\boxed{36.5\text{ mm}^2}$$

### 5. Resistance spot welding heat and melting share

**Given:** $I=10,500\text{ A}$, $R=120\ \mu\Omega$, $t=0.20\text{ s}$, $d=6.0\text{ mm}$, $h=2.4\text{ mm}$, $u_m=10.0\text{ J/mm}^3$. $$H=(10,500\text{ A})^2(120\times 10^{-6}\ \Omega)(0.20\text{ s})=\boxed{2,646\text{ J}}\ (2.65\text{ kJ})$$ $$H_{\text{melt}}=(10.0\text{ J/mm}^3)\frac{\pi}{4}(6.0\text{ mm})^2(2.4\text{ mm})=\boxed{678.6\text{ J}}$$ $$H_{\text{lost}}=2,646.0-678.58=\boxed{1,967\text{ J}}, \qquad \text{Loss}=\frac{1,967.42}{2,646.0}\times 100\%=\boxed{74.35\%}$$

### 6. Carbon equivalent ($CE$) and weldability

**Given:** A36 ($0.22\text{ C}, 0.90\text{ Mn}, 0.05\text{ Cr}, 0.02\text{ Mo}, 0\text{ V}, 0.05\text{ Ni}, 0.04\text{ Cu}$); 4140 ($0.40\text{ C}, 0.85\text{ Mn}, 0.95\text{ Cr}, 0.20\text{ Mo}, 0\text{ V}, 0.10\text{ Ni}, 0.05\text{ Cu}$). $$CE_{\text{A36}}=0.22+\frac{0.90}{6}+\frac{0.05+0.02}{5}+\frac{0.05+0.04}{15}=\boxed{0.390\%}\ (\text{good})$$ $$CE_{4140}=0.40+\frac{0.85}{6}+\frac{0.95+0.20}{5}+\frac{0.10+0.05}{15}=\boxed{0.782\%}\ (\text{poor; high preheat, low-H, PWHT})$$

## 4. Traps

- **Lengthwise cut and thickness:** Lengthwise means the longer side ($L$), not width or perimeter. Ignore thickness in $t=L/v$ once linear speed is given.
- **Gas consumption:** Sum both $\text{O}_2$ and $\text{C}_2\text{H}_2$ rates, convert inches to feet first, and convert $\text{ft}^3$ to $\text{m}^3$ ($\times 0.028317$).
- **Unit slips:** Use $v$ in $\text{mm/s}$ (not $\text{mm/min}$) in $H=\eta VI/v$; square $I$ and use $\mu\Omega=10^{-6}\ \Omega$ in $H=I^2Rt$; use $\frac{\pi}{4}d^2h$ for nugget volume.
- **Nominal vs. net heat input:** AWS codes compare $H_{\text{nom}}=VI/v$; weld-area formulas require $\eta$ ($H_{\text{net}}=\eta VI/v$).
- **CE denominators:** Keep $\text{Mn}/6$, $(\text{Cr}+\text{Mo}+\text{V})/5$, $(\text{Ni}+\text{Cu})/15$, and enter wt% directly ($0.22$, not $0.0022$).
- **Polarity swaps:** DCEP gives deep SMAW penetration; DCEN protects tungsten in GTAW on steel; AC is required for GTAW on Al/Mg.
- **Dissimilar metals:** Board MCQs key **Cold welding (CW)** without melting, though industry also uses RFW, EXW, and USW.
- **Brazing, soldering, and acid flux:** Split is $450^\circ\text{C}$ ($840^\circ\text{F}$), zero base-metal melting. **Wiping** shapes pasty solder on lead pipes with a cloth; **sweating** tins, fluxes, clamps, and reheats. Wash and neutralize **muriatic acid ($\text{HCl}$)** flux after soldering so it does not eat the metal.
- **Acetylene and flames:** Keep free acetylene $\le 15\text{ psig}$ ($103\text{ kPa}$ gauge; stored in acetone). Oxidizing flames embrittle steel yet protect brass/bronze with $\text{ZnO}$.
- **NDT limits:** **MT** fails on non-magnetic metals (Al, Cu, 304/316 SS; use **PT**). **RT** detects volumetric voids (porosity, slag); **UT** detects internal planar flaws (cracks, LOF) and depth.
