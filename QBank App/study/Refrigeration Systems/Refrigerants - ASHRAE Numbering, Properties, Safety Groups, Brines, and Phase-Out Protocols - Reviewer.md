---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Refrigeration Systems
topic: "Refrigeration fundamentals & refrigerants"
drill: ref-refrigerants-ashrae-numbering
board-subject: PIPE
tags:
  - pipe
  - refrigeration-systems
  - reviewer
  - refrigerants
---

# Refrigerants - ASHRAE Numbering, Properties, Safety Groups, Brines, and Phase-Out Protocols - Reviewer

> [!abstract] What this lesson asks for
> - Decode ASHRAE Standard 34 codes (000 to 1000 series) to chemical formulas and families, and encode formulas to R-numbers.
> - Match refrigerants to compressors via normal boiling point (NBP), volumetric refrigerating capacity (VRC), and suction volume per ton ($\dot{V}/\text{TR}$).
> - Classify refrigerants by ASHRAE 34 safety group (A1 to B3, A2L, B2L), compatibility, lubricant, and leak test.
> - Distinguish zeotropic (400-series) from azeotropic (500-series) blends and compute mole fractions and effective molar mass.
> - Select safe $\text{CaCl}_2$ or $\text{NaCl}$ brine concentrations below eutectic and size brine flow rates.
> - Apply ODP/GWP baselines, Montreal, Kyoto, and Kigali dates for the Philippines, and compute lifetime TEWI.

Full treatment, derivations, and self-checks: [[Refrigerants - ASHRAE Numbering, Properties, Safety Groups, Brines, and Phase-Out Protocols]].

## 1. Terms

- **Primary vs. secondary refrigerant:** Primary refrigerants absorb latent heat ($h_{fg}$) by boiling inside the cycle (R-134a, R-410A, R-32, R-717, R-744). Secondary refrigerants absorb sensible heat ($c_p\Delta T$) as chilled liquids without phase change (water above $0{}^\circ\text{C}$, brines, glycols).
- **Chemical families:** **CFCs** (R-11, R-12; C, Cl, F, no H; high ODP, banned); **HCFCs** (R-22, R-123; H, Cl, F; low ODP); **HFCs** (R-32, R-134a, R-404A, R-407C, R-410A, R-507A; no Cl, zero ODP, high GWP); **HFOs** (R-1234yf, R-1234ze(E); $\text{C}=\text{C}$ bond, zero ODP, $\text{GWP}<1$); **HCs** (R-290 propane, R-600a isobutane; zero ODP, $\text{GWP}\approx 3$, A3); **Inorganics** (R-717 $\text{NH}_3$, R-718 $\text{H}_2\text{O}$, R-729 air, R-744 $\text{CO}_2$).
- **ASHRAE 34 series:** 000 methane, 100 ethane, 200 propane, 300 cyclic (`C`), 400 zeotropic blends (uppercase A, B, C = mass-ratio variants), 500 azeotropic blends, 600 misc. organics (R-600 n-butane, R-600a isobutane), 700 inorganics ($700+M$), 1000 unsaturated/HFOs. Lowercase (`a`, `b`, `c`) marks isomers; `B#` replaces Cl with Br.
- **Normal boiling point (NBP):** Saturation temperature at $1\text{ atm}$ ($1.01325\text{ bar}$). Low NBP ($<-25{}^\circ\text{C}$) gives high pressure and small suction volume (reciprocating, scroll, screw); high NBP ($>0{}^\circ\text{C}$, R-123 at $+27.8{}^\circ\text{C}$) gives low/vacuum pressure and large suction volume (centrifugal). Keep NBP below $T_{\text{evap}}$ so $P_e > 1\text{ atm}$.
- **ASHRAE 34 safety groups:** Toxicity **A** ($\text{OEL}\ge 400\text{ ppm}$) or **B** ($\text{OEL}<400\text{ ppm}$). Flammability **1** (no flame propagation), **2L** ($\text{LFL}>0.10\text{ kg/m}^3$, heat of combustion $<19\text{ MJ/kg}$, $v_b\le 10\text{ cm/s}$), **2** ($v_b>10\text{ cm/s}$), **3** ($\text{LFL}\le 0.10\text{ kg/m}^3$ or heat of combustion $\ge 19\text{ MJ/kg}$). Classes: **A1** (R-12, R-22, R-134a, R-410A, R-744), **A2L** (R-32, R-1234yf, R-454B), **A3** (R-290, R-600a), **B1** (R-123, R-245fa[^1]), **B2L** (R-717; B2 in pre-2010 texts).

![[ref-prop-04-safety-matrix.webp|420]]
*ASHRAE Standard 34 safety matrix with toxicity and flammability limits (ASHRAE Standard 34).*

- **Compatibility, oils, and leak tests:** Moist R-717 attacks copper, brass, and bronze (use steel/iron piping); halocarbons use copper with molecular-sieve filter-driers. Oils: mineral oil (MO) for CFCs/HCs; MO or alkylbenzene (AB) for R-22; hygroscopic POE for stationary HFC/HFO; PAG for automotive open compressors; discharge oil separator for immiscible R-717. Leak tests: halide torch turns bluish-green for chlorinated fluids (CFC/HCFC) only; burning sulfur candle gives white ammonium sulfite fumes for R-717; electronic detectors or soap bubbles for HFC/HFO.
- **Zeotropic vs. azeotropic blends:** Zeotropic (400-series) blends have $\Delta T_{\text{glide}} = t_D - t_B > 0$ (R-407C $\approx 5\text{-}7\text{ K}$; near-azeotropic R-410A $\approx 0.1\text{ K}$), fractionate on vapor leaks, and require liquid-phase charging. Azeotropic (500-series) blends (R-502, R-507A, R-513A) have $\Delta T_{\text{glide}} = 0$ and do not fractionate.

![[ref-prop-05-zeotropic-vs-azeotropic-txy.webp|420]]
*Constant-pressure $T$-$x$-$y$ diagrams for 400-series zeotrope and 500-series azeotrope (Arora Ch. 4, Fig. 4.7).*

- **Brines and glycols:** Eutectic points: $\text{CaCl}_2$ = $29.9\text{ wt\%}$ at $-55.0{}^\circ\text{C}$ (floor $-40{}^\circ\text{C}$, inedible); $\text{NaCl}$ = $23.3\text{ wt\%}$ at $-21.1{}^\circ\text{C}$[^2] (floor $-18{}^\circ\text{C}$, food-safe). Keep pH $7.0\text{-}8.5$ with inhibitors and freeze point $5\text{-}8{}^\circ\text{C}$ below $T_{\text{evap}}$. Inhibited **ethylene glycol** ($c_p\approx 2.35\text{ kJ/(kg}\cdot\text{K)}$ pure[^3]) is toxic (non-food HVAC); **propylene glycol** ($c_p\approx 2.48\text{ kJ/(kg}\cdot\text{K)}$ pure[^4]) is food-grade.

![[ref-prop-06-brine-eutectic-phase-diagram.webp|420]]
*Freezing curves, eutectic points, and $c_p$/SG trade-off for $\text{CaCl}_2$ and $\text{NaCl}$ brines (Arora Tables 4.27-4.28, corrected per ASHRAE Fundamentals).*

- **Metrics and treaties:** **ODP** baseline: R-11 $=1.0$ (R-22 $=0.055$; HFC/HFO/naturals $=0$). **GWP** (100-yr, IPCC AR4) baseline: $\text{CO}_2=1.0$ (R-410A $=2088$; R-32 $=675$). **Montreal (1987)** phases out CFCs (PH: 2010) and HCFCs (PH: freeze 2013, 67.5% cut 2025, 97.5% in 2030, 100% out 2040). **Kyoto (1997)** lists HFCs as GHGs. **Kigali (2016)** phases down HFCs 80-85% (PH Art. 5 Group 1: freeze 2024, 10% in 2029, 30% in 2035, 50% in 2040, 80% in 2045).

>
> [!tip] Quick fact **Cylinder colors:** Historic AHRI Guideline N: R-11 orange, R-12 white, R-22 light green, R-134a light blue, R-404A orange, R-407C brown, R-410A rose/pink, R-502 light purple. Post-2020: uniform light blue-gray (RAL 7044), plus a red shoulder band for A2L/A2/A3.

## 2. Formulas

Symbols: $m,n,p,q$ = C, H, F, Cl atoms; $M$ = molar mass ($\text{kg/kmol}$); $P$ = pressure ($\text{bar}$); $T$ = absolute temp ($\text{K}$); $R=\bar{R}/M$ ($\bar{R}=8.3145\text{ kJ/(kmol}\cdot\text{K)}$); $q_0$ = refrigerating effect ($\text{kJ/kg}$); $v_1$ = suction specific volume ($\text{m}^3/\text{kg}$); $w_i, y_i$ = mass/mole fractions; $\dot{Q}$ = load ($\text{kW}$, $1\text{ TR}=3.516\text{ kW}$); $c_p$ = specific heat ($\text{kJ/(kg}\cdot\text{K)}$); $\rho=1000\cdot\text{SG}$ ($\text{kg/m}^3$); $L$ = leak fraction; $\alpha_{\text{rec}}$ = recovery fraction; $n$ = life ($\text{yr}$); $\beta$ = grid factor ($\text{kg CO}_2/\text{kWh}$).

### ASHRAE 34 numbering

![[ref-prop-02-ashrae34-series-chart.webp|420]]
*90-rule decoding sequence and ASHRAE 34 series directory (Arora Ch. 4, Sec. 4.2; ASHRAE 34).*

$$\text{R-code}=(m-1)(n+1)(p), \qquad \text{R-code}+90=[m][n][p]$$

Saturated (000-300): $q=(2m+2)-n-p$. Unsaturated (1000s, drop leading `1`) or cyclic (`C`): $q=2m-n-p$. Inorganics (700s): $\text{R-}(700+M)$.

### Vapor pressure and compressor sizing

![[ref-prop-03-nbp-suction-volume.webp|420]]
*Saturation curves and suction volume per ton vs. NBP at $30{}^\circ\text{C}/-15{}^\circ\text{C}$ (Arora Tables 4.4-4.5).*

$$\ln\left(\frac{P_2}{P_1}\right)=\frac{h_{fg}}{R}\left(\frac{1}{T_1}-\frac{1}{T_2}\right), \qquad \text{VRC}=\frac{q_0}{v_1};[\text{kJ/m}^3], \qquad \frac{\dot{V}}{\text{TR}}=\frac{12{,}657.6}{\text{VRC}};\left[\frac{\text{m}^3}{\text{h}\cdot\text{TR}}\right]$$

Rule: NBP $>0{}^\circ\text{C}$ ($\dot{V}/\text{TR}>30$) uses centrifugal; NBP $<-25{}^\circ\text{C}$ ($\dot{V}/\text{TR}<12$) uses reciprocating, scroll, or screw.

### Blends, brines, and TEWI

$$\Delta T_{\text{glide}}=t_D-t_B, \qquad y_i=\frac{w_i/M_i}{\sum(w_j/M_j)}, \qquad M_{\text{eff}}=\frac{1}{\sum(w_j/M_j)}, \qquad \dot{Q}=\dot{m}c_p\Delta T=\rho\dot{V}c_p\Delta T$$

$$\text{TEWI}=\text{GWP}\cdot m,[Ln+(1-\alpha_{\text{rec}})]+E_{\text{annual}}\cdot\beta\cdot n, \qquad E_{\text{annual}}=\frac{\dot{Q}}{\text{COP}}\times(\text{h/yr})$$

## 3. Worked answers

### 1. ASHRAE 34 decoding and encoding

- R-12: $12+90=102 \implies q=4-0-2=2 \implies \boxed{\text{CCl}_2\text{F}_2\text{ (CFC)}}$
- R-22: $22+90=112 \implies q=4-1-2=1 \implies \boxed{\text{CHClF}_2\text{ (HCFC)}}$
- R-134a: $134+90=224 \implies q=6-2-4=0 \implies \boxed{\text{CF}_3\text{CH}_2\text{F (HFC)}}$
- R-290: $290+90=380 \implies q=8-8-0=0 \implies \boxed{\text{C}_3\text{H}_8\text{ (HC)}}$
- R-13B1: $13+90=103 \implies \text{CClF}_3$; 1 Cl $\to$ Br $\implies \boxed{\text{CF}_3\text{Br (BFC)}}$
- R-1234yf: drop `1`, $234+90=324 \implies q=2(3)-2-4=0 \implies \boxed{\text{C}_3\text{H}_2\text{F}_4\text{ (HFO)}}$
- Encode: $\text{CH}_2\text{F}_2$[^5] $\to (0)(3)(2)\implies \boxed{\text{R-32}}$; $\text{NH}_3$ ($M=17.03$)$\implies\boxed{\text{R-717}}$; $\text{H}_2\text{O}$ ($18.02$)$\implies\boxed{\text{R-718}}$; $\text{CO}_2$ ($44.01$)$\implies\boxed{\text{R-744}}$.

### 2. 100 TR compressor sizing and R-134a standing pressure

Given: $\dot{Q}_L=100(3.516)=351.6\text{ kW}$ at $30{}^\circ\text{C}/-15{}^\circ\text{C}$.

- R-123 ($q_0=142.3\text{ kJ/kg}$, $v_1=0.8914\text{ m}^3/\text{kg}$): $\dot{m}=2.471\text{ kg/s}$, $\text{VRC}=159.6\text{ kJ/m}^3$, $\dot{V}=2.203\text{ m}^3/\text{s}\implies\boxed{79.3\text{ m}^3/(\text{h}\cdot\text{TR})\text{, centrifugal}}$
- R-134a ($148.0$, $0.1214$): $\dot{m}=2.376\text{ kg/s}$, $\text{VRC}=1219\text{ kJ/m}^3$, $\dot{V}=0.2884\text{ m}^3/\text{s}\implies\boxed{10.38\text{ m}^3/(\text{h}\cdot\text{TR})\text{, screw/recip.}}$[^6]
- R-717 ($1103.1$, $0.512$): $\dot{m}=0.3187\text{ kg/s}$, $\text{VRC}=2155\text{ kJ/m}^3$, $\dot{V}=0.1632\text{ m}^3/\text{s}\implies\boxed{5.87\text{ m}^3/(\text{h}\cdot\text{TR})\text{, recip./screw}}$[^7]
- R-410A ($167.9$, $0.0545$): $\dot{m}=2.094\text{ kg/s}$, $\text{VRC}=3081\text{ kJ/m}^3$, $\dot{V}=0.1141\text{ m}^3/\text{s}\implies\boxed{4.11\text{ m}^3/(\text{h}\cdot\text{TR})\text{, scroll/recip.}}$
- R-134a at $30{}^\circ\text{C}$ ($T_s=247.08\text{ K}$, $T_{\text{amb}}=303.15\text{ K}$, $(h_{fg})_s=217.0\text{ kJ/kg}$, $M=102.03\text{ kg/kmol}$): $R=8.3145/102.03=0.08149\text{ kJ/(kg}\cdot\text{K)}$ $P_{\text{est}}=1.01325\exp!\left[\frac{217.0}{0.08149}\left(\frac{1}{247.08}-\frac{1}{303.15}\right)\right]=\boxed{7.44\text{ bar}}$ ($-3.4\%$ vs. $7.702\text{ bar}$)

### 3. Blend mole fractions and $M_{\text{eff}}$ (basis $1\text{ kg}$)

Given: $M_{\text{R-32}}=52.024$, $M_{\text{R-125}}=120.02$, $M_{\text{R-134a}}=102.03\text{ kg/kmol}$.

- R-410A (50/50 wt%): $n_{32}=0.009611$, $n_{125}=0.004166$, $n_{\text{tot}}=0.013777\text{ kmol}$ $y=69.8\%/30.2\text{ mol\%}$, $M_{\text{eff}}=1/0.013777=\boxed{72.59\text{ kg/kmol}}$
- R-407C (23/25/52 wt%): $n_{32}=0.004421$, $n_{125}=0.002083$, $n_{134\text{a}}=0.005097$, $n_{\text{tot}}=0.011601\text{ kmol}$ $y=38.1\%/18.0\%/43.9\text{ mol\%}$, $M_{\text{eff}}=1/0.011601=\boxed{86.20\text{ kg/kmol}}$ (glide $\approx 7\text{ K}$, high fractionation risk)

### 4. 50 TR $\text{CaCl}_2$ brine selection and flow rate

Given: $\dot{Q}=50(3.516)=175.80\text{ kW}$, $\Delta T=4.0\text{ K}$, $T_{\text{evap}}=-15{}^\circ\text{C}$, $5{}^\circ\text{C}$ margin.

- Need $T_{\text{freeze}}\le -20{}^\circ\text{C}$. $20\text{ wt\%}$ gives $-18.0{}^\circ\text{C}$ (fails). Pick $\boxed{25\text{ wt\% }\text{CaCl}_2}$ ($-28.3{}^\circ\text{C}$, $\text{SG}=1.233$, $c_p=2.880\text{ kJ/(kg}\cdot\text{K)}$).
- $\dot{m}_{\text{brine}}=175.80/[(2.880)(4.0)]=\boxed{15.26\text{ kg/s}}$
- $\dot{V}_{\text{brine}}=15.260/1233=0.01238\text{ m}^3/\text{s}=\boxed{12.38\text{ L/s};(44.56\text{ m}^3/\text{h})}$
- Water ($c_p=4.1868$, $\rho=1000$): $10.50\text{ kg/s}$ ($10.50\text{ L/s}$); brine requires $+45.4\%$ mass, $+17.9\%$ volume.

### 5. Lifetime TEWI (R-410A vs. R-32)

Given: $\dot{Q}=100\text{ kW}$, $3{,}000\text{ h/yr}$, $n=15\text{ yr}$, $\beta=0.70\text{ kg CO}_2/\text{kWh}$, $L=0.05$, $\alpha_{\text{rec}}=0.75$.

- R-410A ($\text{GWP}=2088$, $m=25\text{ kg}$, $\text{COP}=3.5$): $\text{Direct}=(2088)(25)[0.05(15)+0.25]=52{,}200\text{ kg CO}_2\text{e}$ $\text{Indirect}=(100/3.5)(3000)(0.70)(15)=900{,}000\text{ kg CO}_2\text{e}\implies\boxed{952.2\text{ t CO}_2\text{e}}$ ($5.5\%$ direct, $94.5\%$ indirect)
- R-32 ($\text{GWP}=675$, $m=18\text{ kg}$, $\text{COP}=3.8$): $\text{Direct}=(675)(18)[0.05(15)+0.25]=12{,}150\text{ kg CO}_2\text{e}$ $\text{Indirect}=(100/3.8)(3000)(0.70)(15)=828{,}947\text{ kg CO}_2\text{e}\implies\boxed{841.1\text{ t CO}_2\text{e}}$ ($-111.1\text{ t CO}_2\text{e}$, $-11.7\%$)

## 4. Traps

1. **90-rule scope:** Never apply the 90-rule to 400-, 500-, 600-, or 700-series codes; use it only on 000-300 series and the last three digits of 1000-series fluids.
2. **HFO valence:** For 1000-series fluids (R-1234yf), use $q=2m-n-p$; using $2m+2$ invents two chlorine atoms.
3. **Suffix case:** Lowercase (`R-134a`, `R-600a`) marks an isomer; uppercase (`R-407C`, `R-410A`) marks a blend composition variant.
4. **Ammonia class and piping:** R-717 is **B2L** (B2 in pre-2010 texts), never A2 or B1. Use steel/iron piping, never copper or copper-wound hermetic motors.
5. **Latent heat vs. compressor size:** High $q_0$ alone does not shrink a compressor; check $\text{VRC}=q_0/v_1$ (R-717 and R-22 have nearly equal $\dot{V}/\text{TR}$).
6. **400-series charging:** Charge zeotropes in the liquid phase; vapor charging causes fractionation.
7. **Oil and leak tests:** HFCs are immiscible with mineral oil (use POE stationary, PAG automotive). Halide torches detect chlorine (CFC/HCFC) only, not HFCs.
8. **Over-concentrating brine:** Exceeding eutectic ($23.3\text{ wt\%}$ $\text{NaCl}$, $29.9\text{ wt\%}$ $\text{CaCl}_2$) raises the freezing point and precipitates solid salt.
9. **Water $c_p$ in brine sizing:** Using $4.187\text{ kJ/(kg}\cdot\text{K)}$ instead of brine $c_p$ ($2.88$ for $25\%$ $\text{CaCl}_2$) underestimates flow by over 30%.
10. **Glycols:** Ethylene glycol is toxic; use propylene glycol for food-contact plants.
11. **ODP/GWP and treaties:** $\text{ODP}=1$ is R-11; $\text{GWP}=1$ is $\text{CO}_2$. Montreal phases **out** CFCs/HCFCs; Kigali phases **down** HFCs by 80-85%.
12. **$\text{CO}_2$ critical point:** R-744 ($T_c=31.1{}^\circ\text{C}$) runs transcritically with a gas cooler in $32\text{-}40{}^\circ\text{C}$ Philippine ambient air.

[^1]: Arora Sec. 4.11 (p. 155) prints `C3H3F3` and marks R-245fa flammable in Table 4.9; the correct formula is $\text{C}_3\text{H}_3\text{F}_5$ and ASHRAE 34 class is B1.

[^2]: Arora Table 4.28 (p. 209) misprints NaCl eutectic at `25.2% / 0°C`; ASHRAE Fundamentals gives $23.3\text{ wt\%}$ at $-21.1{}^\circ\text{C}$.

[^3]: Arora Sec. 4.26.2 (p. 210) prints $9.82$ and $10.38\text{ kJ/(kg}\cdot\text{K)}$ (extra $4.1868\times$ factor); ASHRAE Fundamentals gives $\approx 2.35$ and $2.48\text{ kJ/(kg}\cdot\text{K)}$ at $15{}^\circ\text{C}$.

[^4]: Arora Sec. 4.26.2 (p. 210) prints $9.82$ and $10.38\text{ kJ/(kg}\cdot\text{K)}$ (extra $4.1868\times$ factor); ASHRAE Fundamentals gives $\approx 2.35$ and $2.48\text{ kJ/(kg}\cdot\text{K)}$ at $15{}^\circ\text{C}$.

[^5]: Arora Sec. 4.11 (p. 154) misprints R-32 as `CH2Cl2`; difluoromethane is $\text{CH}_2\text{F}_2$ (Arora Tables 4.1, 4.3).

[^6]: Arora Table 4.5's printed $q_0$ and $v_1$ yield $10.38$ (R-134a) and $5.87\text{ m}^3/(\text{h}\cdot\text{TR})$ (R-717), while its final column prints $10.867$ and $6.124\text{ m}^3/(\text{h}\cdot\text{TR})$ from older tables.

[^7]: Arora Table 4.5's printed $q_0$ and $v_1$ yield $10.38$ (R-134a) and $5.87\text{ m}^3/(\text{h}\cdot\text{TR})$ (R-717), while its final column prints $10.867$ and $6.124\text{ m}^3/(\text{h}\cdot\text{TR})$ from older tables.
