---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Materials Science and Engineering
topic: "Metals, alloys & steel classification"
drill: mat-engineering-materials-and-corrosion
board-subject: MD
tags:
  - materials-science-and-engineering
  - reviewer
  - ferrous-alloys
  - nonferrous-alloys
  - ceramics
  - polymers
  - composites
  - corrosion
---

# Engineering Materials and Corrosion - Reviewer

> [!abstract] What this lesson asks for
> - Identify ironmaking and steelmaking routes, carbon boundaries, AISI/SAE codes, alloying elements, stainless steels, and cast irons.
> - Classify non-ferrous alloys (Al, Cu, Mg, Ti, Ni superalloys, refractory, noble), ceramics, glasses, polymers, and composites.
> - Compute carbon equivalents, plate weights, Brinell-to-UTS, alloy density, polymer molecular weight and crystallinity, and composite moduli.
> - Calculate Nernst potentials, corrosion penetration rates (mm/yr and mpy), Pilling-Bedworth ratios, and sacrificial anode life.
> - Match the eight corrosion forms and prevention methods to service failures.

Full treatment, derivations, and every worked step: [[Engineering Materials and Corrosion]].

## 1. Terms

- **Ironmaking and refining:** A **blast furnace** reduces iron ore (magnetite $\text{Fe}_3\text{O}_4$, 72.4% Fe; hematite $\text{Fe}_2\text{O}_3$, 70.0% Fe; limonite; siderite) with coke and limestone into **pig iron** (3.5 to 4.5% C). Pig iron becomes steel ($<2.14\text{\% C}$) in a **BOF** or **EAF** (graphite electrodes), cast iron (2.0 to 4.0% C, 1 to 3% Si) in a **cupola**, or **wrought iron** ($<0.10\text{\% C}$, 1 to 3% silicate slag stringers) in a **puddling furnace**.
- **Killed vs. rimmed steel:** **Killed steel** is deoxidized (Si or Al) for blowhole-free ingots; **rimmed steel** is partially deoxidized to leave a low-carbon skin for deep drawing.
- **Plain-carbon steels:** Low-carbon/mild ($<0.25$ to $0.30\text{\% C}$; ASTM A36, $\sigma_y \ge 250\text{ MPa}$); medium-carbon (0.25 to 0.60% C; 1040, 1045; shafts, gears); high-carbon (0.60 to 1.40% C; 1080, 1095; springs, chisels, dies).

![[4.5-01-carbon-ranges-steel-cast-iron.png|420]]
*Iron-carbon boundaries: eutectoid (0.76% C), austenite limit (2.14% C), eutectic (4.3% C), cementite (6.67% C).*

- **AISI/SAE code (`XYZZ` or `XYZZZ`):** First two digits name the family (`10` plain C, `11`/`12` free-machining S/P, `13` Mn, `23`/`25` Ni, `31`/`33` Ni-Cr, `40`/`44` Mo, `41` Cr-Mo, `43` Ni-Cr-Mo, `46`/`48` Ni-Mo, `51`/`52` Cr, `61` Cr-V, `86`/`87` Ni-Cr-Mo, `92` Si-Mn). Last two digits (three for $\ge 1.00\text{\% C}$, e.g., `52100`) give carbon in points ($0.01\text{\% C}$). Prefixes `B`/`C`/`E` mark Bessemer, open-hearth, and electric furnaces; `L` lead; `B` boron; suffix `H` hardenability band.

![[4.5-02-aisi-sae-decoding.png|420]]
*Decoding AISI/SAE four-digit and five-digit steel designations with prefixes and suffixes.*

- **Alloying roles:** **Mn** binds S as $\text{MnS}$ (stops hot shortness); **Ni** lowers DBTT; **Cr** builds hardenability and passive $\text{Cr}_2\text{O}_3$; **Mo** stops temper embrittlement and chloride pitting; **W** and **Co** give red hardness in HSS (T1 **18-4-1**: 18% W, 4% Cr, 1% V); **V** refines grains; **Si** strengthens springs; **Ti/Nb** stabilize stainless steel; **S, Pb, P, Se** aid machinability.
- **Stainless steels ($\ge 10.5$ to $12\text{\% Cr}$):** **Austenitic** (200/300; FCC, 8 to 20% Ni, non-magnetic, work-hardened only; 302/304 is **18-8**; 316 adds 2 to 3% Mo); **Ferritic** (409, 430; BCC, magnetic, non-hardenable); **Martensitic** (410, 420, 440C; magnetic, heat-treatable); **Duplex** (50/50 ferrite-austenite); **PH** (17-4 PH, aged $>1000\text{ MPa}$).
- **Cast irons:** **Gray** (graphite flakes, high compressive strength and damping); **Ductile/nodular** (graphite spheres via Mg/Ce); **White** (hard, brittle $\text{Fe}_3\text{C}$ from low Si or chilling); **Malleable** (white iron annealed at 800 to $900^\circ\text{C}$ into temper-carbon rosettes); **CGI** (worm-like graphite).
- **Non-ferrous alloys:**
  - *Aluminum* ($\rho=2.70\text{ g/cm}^3$, $T_m=660^\circ\text{C}$, ore: bauxite): heat-treatable **2xxx** (Cu, 2024), **6xxx** (Mg-Si, 6061), **7xxx** (Zn-Mg, 7075); non-heat-treatable **1xxx, 3xxx, 4xxx, 5xxx**. Tempers: `O` annealed, `H` strain-hardened, `T4` natural aging, `T6` artificial aging.
  - *Copper* ($\rho=8.96\text{ g/cm}^3$): **brasses** are Cu-Zn (cartridge 70Cu-30Zn; Muntz 60Cu-40Zn; Admiralty 71Cu-28Zn-1Sn); **bronzes** are Cu-Sn/Al/Si/Be (phosphor bronze, gunmetal 88Cu-10Sn-2Zn).
  - *Other metals:* **Mg** ($1.74\text{ g/cm}^3$, lightest structural metal); **Ti** ($4.51\text{ g/cm}^3$, highest specific strength, Ti-6Al-4V); **Babbitt** (Sn-Sb-Cu bearing); **Monel** (Ni-Cu); **Inconel** (Ni-Cr-Fe); **Invar** (64Fe-36Ni, near-zero expansion); **W** (highest $T_m=3422^\circ\text{C}$); **Ag** (highest conductivity).
- **Ceramics and glasses:** Ionic/covalent $\text{SiO}_4^{4-}$ networks; brittle, ~10x stronger in compression than tension. Amorphous glass freezes at **$T_g$**. **Thermal tempering** air-quenches glass for residual surface compression. **Quartz** is piezoelectric. **Cermets** sinter WC or TiC in Co.
- **Polymers:** **Addition** (no byproduct: PE, PP, PVC, PS, PTFE) vs. **condensation** (eliminates $\text{H}_2\text{O}$/$\text{HCl}$: nylon, PET, phenolics, epoxies). **Thermoplastics** soften reversibly; **thermosets** (3D network) char; **elastomers** (S-vulcanized, above $T_g$) stretch $>200\%$. **Plasticizers** lower $T_g$.
- **Composites:** **Matrix** plus stiffer **dispersed phase**: particle-reinforced (concrete, cermets), fiber-reinforced (E-glass, carbon, Kevlar), structural (laminates, honeycomb sandwich, clad metals).
- **Corrosion and protection:** Needs an **anode** (oxidation), **cathode** (reduction), **electrolyte**, and **metallic path**. Eight forms: **uniform**, **galvanic**, **crevice** ($\text{O}_2$-depleted), **pitting** (chlorides), **intergranular** (weld decay in 304 SS at 500 to $850^\circ\text{C}$), **selective leaching** (dezincification, graphitic), **erosion-corrosion/fretting**, and **SCC** (chlorides on SS, ammonia on brass, caustic on steel). Coatings: **galvanizing** (Zn), **sherardizing** (Zn dust), **parkerizing** (phosphate), **anodizing** (part is anode). **Cathodic protection** uses sacrificial Mg/Zn anodes or impressed-current DC.

![[4.5-19-cathodic-protection.png|420]]
*Cathodic protection of a buried steel pipe using a sacrificial Mg anode (left) and impressed-current DC rectifier (right).*

## 2. Formulas

**Steels, cast iron, and alloy density** ($\rho_{\text{steel}}=0.2836\text{ lb/in}^3\approx 7850\text{ kg/m}^3$)

$$\text{CE}_{\text{IIW}} = \%\text{C} + \frac{\%\text{Mn}}{6} + \frac{\%\text{Cr}+\%\text{Mo}+\%\text{V}}{5} + \frac{\%\text{Ni}+\%\text{Cu}}{15} \qquad \text{CE}_{\text{cast}} = \%\text{C} + \frac{\%\text{Si}+\%\text{P}}{3}$$

- Weldability: $\text{CE}_{\text{IIW}}\le 0.40\%$ no preheat; $0.40$ to $0.60\%$ preheat; $>0.60\%$ cracking risk.
- Steel UTS: $\text{UTS}(\text{ksi})\approx 0.50,\text{HB}$, $\text{UTS}(\text{MPa})\approx 3.45,\text{HB}$. Alloy density: $\rho_{\text{alloy}}=(\sum w_i/\rho_i)^{-1}$.

**Polymers** ($x_i$ number fraction, $w_i$ weight fraction, $m$ mer weight)

$$\bar{M}_n = \sum x_i M_i \qquad \bar{M}_w = \sum w_i M_i \quad \left(w_i=\frac{x_i M_i}{\bar{M}_n}\right) \qquad \text{PDI}=\frac{\bar{M}_w}{\bar{M}_n} \qquad \text{DP}_n=\frac{\bar{M}_n}{m}$$

$$\%\text{ crystallinity} = \frac{\rho_c(\rho_s-\rho_a)}{\rho_s(\rho_c-\rho_a)}\times 100$$

**Composites** ($V_f+V_m=1$; random fibers $E_{cd}=K E_f V_f+E_m V_m$, $K=0.20$ 3D, $0.375$ 2D)

$$E_{cl} = E_m V_m + E_f V_f \qquad \frac{1}{E_{ct}} = \frac{V_m}{E_m} + \frac{V_f}{E_f} \qquad \frac{F_f}{F_m} = \frac{E_f V_f}{E_m V_m} \qquad l_c = \frac{\sigma_f^* d}{2\tau_c}$$

![[4.5-13-rule-of-mixtures-bounds.png|420]]
*Longitudinal (isostrain) and transverse (isostress) modulus of glass-epoxy versus fiber volume fraction $V_f$.*

**Corrosion and electrochemistry** ($F=96{,}485\text{ C/mol}$, $25^\circ\text{C}$)

$$E^\circ_{\text{cell}} = E^\circ_{\text{cathode}} - E^\circ_{\text{anode}} \qquad \Delta G^\circ = -n F E^\circ_{\text{cell}} \qquad E_{\text{cell}} = E^\circ_{\text{cell}} - \frac{0.05916}{n}\log_{10}!\left(\frac{[\text{anode}]^a}{[\text{cathode}]^c}\right)$$

![[4.5-14-zn-cu-galvanic-cell.png|420]]
*Standard Zn-Cu galvanic cell: oxidation at Zn anode, reduction at Cu cathode, external electron flow.*

$$\text{CPR} = \frac{K W}{\rho A t} \qquad \text{PBR} = \frac{M_{\text{ox}}\rho_m}{n M_m\rho_{\text{ox}}} \qquad Q = \frac{m}{M}n F \qquad t = \frac{\eta Q}{I}$$

- CPR: $W$ mg, $\rho$ $\text{g/cm}^3$, $t$ h; $K=87.6$ ($A$ $\text{cm}^2$) gives **mm/yr**; $K=534$ ($A$ $\text{in}^2$) gives **mpy** ($1\text{ mm/yr}=39.37\text{ mpy}$).
- PBR: $<1$ porous; $1$ to $2$ protective; $>2$ spalls. Area ratio: $i_a = i_c(A_c/A_a)$.

## 3. Worked answers

**1. Carbon equivalent (AISI 4140 and gray iron)**

- Given: 4140 (0.40C, 0.85Mn, 0.95Cr, 0.20Mo %); gray iron (3.40C, 2.00Si, 0.20P %).
- $\text{CE}_{4140} = 0.40+0.85/6+(0.95+0.20)/5 = \boxed{0.772\%}$ (needs preheat).
- $\text{CE}_{\text{cast}} = 3.40+(2.00+0.20)/3 = \boxed{4.13\%}$; $C_{\text{eut}} = 4.30-0.7333 = \boxed{3.57\%\text{ C}}$.

**2. Steel plate weight and Brinell-to-UTS**

- Given: A36 plate $\tfrac{3}{16}\text{ in}\times 6\text{ ft}\times 20\text{ ft}$, $\rho=0.2836\text{ lb/in}^3$; steel $\text{HB}=300$.
- $V = (0.1875\text{ in})(72\text{ in})(240\text{ in}) = 3240\text{ in}^3$; $W = (3240)(0.2836) = \boxed{918.9\text{ lb}}$ ($\boxed{416.8\text{ kg}}$).
- $\text{UTS}\approx 0.50(300) = \boxed{150\text{ ksi}}$; $\text{UTS}\approx 3.45(300) = \boxed{1035\text{ MPa}}$.

**3. 70-30 cartridge brass density and at% Zn**

- Given: 70% Cu ($\rho=8.96\text{ g/cm}^3$, $A=63.55$), 30% Zn ($\rho=7.13\text{ g/cm}^3$, $A=65.38$).
- $\rho_{\text{alloy}} = (0.70/8.96+0.30/7.13)^{-1} = \boxed{8.32\text{ g/cm}^3}$.
- $n_{\text{Cu}} = 70/63.55 = 1.1015\text{ mol}$; $n_{\text{Zn}} = 30/65.38 = 0.4589\text{ mol}$.
- $\text{at\% Zn} = [0.4589/(1.1015+0.4589)]\times 100 = \boxed{29.41\%}$.

**4. PVC molecular weight and HDPE crystallinity**

- Given: PVC ($m=62.496\text{ g/mol}$), $M_i=[10,20,30,40,50,60]\text{ kg/mol}$, $x_i=[0.05,0.15,0.25,0.25,0.20,0.10]$; HDPE $\rho_s=0.965$, $\rho_c=1.000$, $\rho_a=0.870\text{ g/cm}^3$.
- $\bar{M}_n = \sum x_i M_i = \boxed{37{,}000\text{ g/mol}}$; $\bar{M}_w = \sum (x_i M_i/\bar{M}_n)M_i = \boxed{41{,}892\text{ g/mol}}$.
- $\text{PDI} = 41{,}892/37{,}000 = \boxed{1.132}$; $\text{DP}_n = 37{,}000/62.496 = \boxed{592}$.
- $\%\text{ cryst} = [1.000(0.965-0.870)]/[0.965(1.000-0.870)]\times 100 = \boxed{75.7\%}$.

**5. Glass-epoxy composite moduli, load share, and $l_c$**

- Given: $E_f=69.0\text{ GPa}$, $E_m=3.4\text{ GPa}$, $V_f=0.30$ ($V_m=0.70$), $\sigma_f^*=2000\text{ MPa}$, $d=0.010\text{ mm}$, $\tau_c=20\text{ MPa}$.
- $E_{cl} = 3.4(0.70)+69.0(0.30) = \boxed{23.08\text{ GPa}}$; $E_{ct} = (0.70/3.4+0.30/69.0)^{-1} = \boxed{4.76\text{ GPa}}$.
- $F_f/F_m = 69.0(0.30)/[3.4(0.70)] = \boxed{8.70}$ ($\boxed{89.7\%}$ in fibers); $l_c = 2000(0.010)/[2(20)] = \boxed{0.50\text{ mm}}$.

**6. Nernst potential, CPR, PBR, and Zn anode life**

- Given: Zn-Cu ($E^\circ_{\text{Cu}}=+0.340\text{ V}$, $E^\circ_{\text{Zn}}=-0.763\text{ V}$, $n=2$, $[\text{Zn}^{2+}]=0.10\text{ M}$, $[\text{Cu}^{2+}]=0.0010\text{ M}$); steel ($W=2500\text{ mg}$, $\rho=7.87\text{ g/cm}^3$, $A=100\text{ cm}^2=15.500\text{ in}^2$, $t=1000\text{ h}$); $\text{Al}_2\text{O}3$ ($M=101.96$, $\rho=3.97$, $n=2$, $M{\text{Al}}=26.98$, $\rho_{\text{Al}}=2.70$); 10 kg Zn ($M=65.38$, $n=2$, $I=0.20\text{ A}$, $\eta=0.90$).
- $E^\circ_{\text{cell}} = 0.340-(-0.763) = \boxed{1.103\text{ V}}$; $E_{\text{cell}} = 1.103-(0.05916/2)\log_{10}(0.10/0.0010) = \boxed{1.044\text{ V}}$.
- $\text{CPR} = 87.6(2500)/[(7.87)(100)(1000)] = \boxed{0.278\text{ mm/yr}}$; $\text{CPR} = 534(2500)/[(7.87)(15.500)(1000)] = \boxed{10.94\text{ mpy}}$.
- $\text{PBR}_{\text{Al}} = (101.96)(2.70)/[2(26.98)(3.97)] = \boxed{1.29}$ (protective; Mg $\text{PBR}=0.81$, porous).
- $Q = (10{,}000/65.38)(2)(96{,}485) = 2.9515\times 10^7\text{ C}$.
- $t_{90\%} = 0.90(2.9515\times 10^7)/[(0.20)(3.1536\times 10^7)] = \boxed{4.21\text{ yr}}$ ($4.68\text{ yr}$ at 100%).

## 4. Traps

- **Steel vs. cast-iron cutoff:** Modern $\text{Fe-Fe}_3\text{C}$ uses 2.14% C (eutectoid 0.76% C); older texts (Faires) quote 1.7 or 2.0% C (eutectoid 0.80% C).
- **AISI carbon points:** `ZZ` is hundredths of a percent (`4140` = 0.40% C, `52100` = 1.00% C). Watch decimal slips in older keys (3% Ni in 2317, not 0.03%).
- **Plate units:** Convert width and length from feet to inches ($\times 12$) before multiplying by thickness (in) and $0.2836\text{ lb/in}^3$.
- **Manganese bronze is a brass:** ~60% Cu, ~39% Zn, 1% Mn (zinc-based, not tin-based).
- **White vs. malleable iron:** White iron is unannealed cementite; malleable iron is annealed white iron with temper-carbon rosettes.
- **Austenitic SS:** Non-magnetic and not heat-treatable; only martensitic and PH grades harden by heat treatment. Weld decay hits the HAZ at 500 to $850^\circ\text{C}$ (use `304L`/`316L` or `321`/`347`).
- **EMF vs. galvanic series:** Use the galvanic series (seawater) for real couples. Passive 304/316 SS is noble; active (oxygen-starved) SS drops beside carbon steel.
- **Polymer MW order:** $\bar{M}_w \ge \bar{M}_n$ always ($\text{PDI}\ge 1$); never substitute $x_i$ directly into $\bar{M}_w=\sum w_i M_i$.
- **Composite fractions:** Use volume fraction $V_f$, never weight fraction directly; verify $E_m < E_{ct} < E_{cl} < E_f$.
- **CPR units:** $W$ must be in **mg**; $K=87.6$ pairs with $\text{cm}^2$ (mm/yr), $K=534$ with $\text{in}^2$ (mpy).
- **Anodizing vs. cathodic protection:** The part is the **anode** in anodizing, and the **cathode** in electroplating and cathodic protection.
- **Fastener area rule:** Keep fasteners more noble than the plates; a small anode on a large cathode multiplies attack by $A_c/A_a$.
