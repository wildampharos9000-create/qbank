---
type: reading-pack
area: Power and Industrial Plant Engineering
subject: Refrigeration Systems
topic: "Refrigeration fundamentals & refrigerants"
subtopic:
  - "Refrigerant properties & numbering"
  - "Brines & secondary refrigerants"
semester: 3rd Year - 2nd Semester
board-subject: PIPE
status: unread
concepts:
  - primary vs secondary refrigerants
  - ASHRAE Standard 34 numbering
  - 90-rule for halocarbons
  - CFC HCFC HFC HFO and natural refrigerants
  - normal boiling point and Clausius-Clapeyron slope
  - volumetric refrigerating capacity and suction volume per ton
  - ASHRAE Standard 34 safety groups A1 to B3 and A2L
  - lubricant miscibility mineral oil POE PAG
  - leak detection halide torch and sulfur taper
  - zeotropic vs azeotropic blends and temperature glide
  - brine freezing point depression and eutectic point
  - inhibited ethylene and propylene glycols
  - ODP GWP TEWI
  - Montreal Protocol Kyoto Protocol and Kigali Amendment
sources:
  - "C. P. Arora, Refrigeration and Air Conditioning, 3rd ed. (McGraw-Hill, 2009), Ch. 4, pp. 128-212"
  - "ASHRAE Standard 34, Designation and Safety Classification of Refrigerants"
  - "ASHRAE Handbook: Fundamentals, Thermophysical Properties of Refrigerants and Secondary Coolants"
  - "UNEP Ozone Secretariat, Montreal Protocol and Kigali Amendment (Article 5 Group 1 Schedule)"
  - "PIPE Reviewer Lesson Day 9, Refrigeration, Airconditioning, Cooling Tower and Dryer"
tags:
  - pipe
  - refrigeration-systems
  - refrigerants
  - ashrae-34
  - brines
  - montreal-protocol
  - kigali-amendment
needs:
  - "[[Thermodynamic Bridge to Refrigeration - Refrigerant Tables, p-h Charts, and Subcooling-Superheating]]"
  - "[[Hydrocarbons, Engineering Materials, and Fuels]]"
---

# Refrigerants: ASHRAE Numbering, Properties, Safety Groups, Brines, and Phase-Out Protocols

> [!abstract] Overview
> - **Section 1** separates primary phase-change refrigerants from secondary sensible-heat coolants and maps the six chemical families on the halogenation trade-off triangle.
> - **Section 2** derives the ASHRAE Standard 34 numbering rules (000 through 1200 series) and the 90-rule from carbon tetravalence, with Worked Example 1 on forward and reverse decoding.
> - **Section 3** ties thermodynamic, chemical, and physical selection criteria to the normal boiling point, compressor type, material compatibility, lubricant miscibility, and leak detection, with Worked Example 2.
> - **Section 4** covers the ASHRAE Standard 34 two-by-four safety matrix (A1 through B3, including A2L and B2L), occupational exposure limits, flammability thresholds, and cylinder identification.
> - **Section 5** explains zeotropic (400-series) and azeotropic (500-series) refrigerant blends, bubble-point versus dew-point curves, temperature glide, fractionation, and liquid-phase charging, with Worked Example 3.
> - **Section 6** develops secondary refrigerants, brine phase diagrams, eutectic limits for $\text{CaCl}_2$ and $\text{NaCl}$, corrosion control, inhibited glycols, and pumping trade-offs, with Worked Example 4.
> - **Section 7** presents ODP, GWP, TEWI, stratospheric ozone catalysis, the four refrigerant generations, and the Montreal, Kyoto, and Kigali schedules for the Philippines, with Worked Example 5.
> - **Section 8** provides seven folded self-checks, followed by the Board-Exam Solving Guide (Under 3 Minutes) and Appendices A through C.

**Sources.** C. P. Arora, *Refrigeration and Air Conditioning*, 3rd ed. (McGraw-Hill, 2009), Chapter 4, pp. 128-212 (cited as *Arora Ch. 4*); ASHRAE Standard 34 (*Designation and Safety Classification of Refrigerants*); ASHRAE Handbook: Fundamentals (*Secondary Coolants and Thermophysical Properties*); UNEP Ozone Secretariat (*Montreal Protocol and Kigali Amendment*); PIPE Reviewer Lesson Day 9 (*Refrigeration, Airconditioning, Cooling Tower and Dryer*, cited as *Day 9*).

**How to read this pack.** Sections 1, 2, and 4 establish the vocabulary, chemical decoding rules, and safety groups that recur across every refrigeration course and board exam. Sections 3, 5, 6, and 7 pair physical mechanisms with quantitative calculations (suction volume per ton, blend mole fractions, brine chiller flow rates, and TEWI). Work through Examples 1 to 5 in order before attempting the folded self-checks in Section 8, then use the Board-Exam Solving Guide and Appendices A and B for timed review.

**Assumed background.** You should already know how to read saturation tables, $\log P$-$h$ charts, flash-gas quality, and subcooling-superheating behavior from [[Thermodynamic Bridge to Refrigeration - Refrigerant Tables, p-h Charts, and Subcooling-Superheating]], plus carbon tetravalence, alkane and alkene general formulas, halogenated hydrocarbons, and structural isomerism from [[Hydrocarbons, Engineering Materials, and Fuels]]. Cycle hardware sizing continues in [[Vapor Compression Refrigeration]], multi-pressure systems in [[Multi-Stage, Cascade, and Absorption Refrigeration]], and plant cooling loads in [[Cold Storage, Ice Plants, and Refrigeration Load Estimation]].

## 1. Primary vs. Secondary Refrigerants and Chemical Families

Inside a split-type air conditioner or an industrial ice plant, a closed loop of copper or steel tubing carries a working fluid that boils inside the evaporator to absorb heat and condenses inside the condenser to reject it. In a large cold-storage warehouse or district cooling plant, piping that primary boiling fluid through hundreds of meters of occupied rooms raises two hazards: a massive refrigerant charge and a high risk of toxic or expensive leaks. Engineers solve both problems by keeping the phase-change fluid confined to a central machine room and pumping a separate chilled liquid (water, saltwater brine, or a glycol solution) out to the cooling coils.

> [!info] Primary Refrigerant
> A **primary refrigerant** is a working substance that produces cooling directly by absorbing latent heat during evaporation inside the refrigeration cycle and rejecting heat during condensation.
>
> Common examples include R-134a, R-410A, R-32, R-717 (ammonia), and R-744 (carbon dioxide).
>
> *(Day 9, slide 6; Arora Ch. 4, p. 128)*

> [!info] Secondary Refrigerant (Secondary Coolant)
> A **secondary refrigerant** is a liquid cooled by the primary refrigerant inside a central evaporator (chiller) and pumped to the cooled space to absorb heat purely as sensible heat, without changing phase.
>
> Common examples include chilled water (above $0{}^\circ\text{C}$), aqueous calcium chloride ($\text{CaCl}_2$) or sodium chloride ($\text{NaCl}$) brines, and inhibited ethylene or propylene glycol solutions.
>
> *(Arora Ch. 4, Sec. 4.26, p. 208)*

> [!tip] Quick fact
> Primary refrigerants absorb **latent heat** ($h_{fg}$) at nearly constant temperature; secondary refrigerants absorb **sensible heat** ($c_p \Delta T$) and rise in temperature as they pass through the cooling coils.

Building on the hydrocarbon skeletons from [[Hydrocarbons, Engineering Materials, and Fuels]], modern and historic primary refrigerants fall into six chemical families. Replacing hydrogen atoms on a methane ($\text{CH}_4$), ethane ($\text{C}_2\text{H}_6$), or propane ($\text{C}_3\text{H}_8$) backbone with chlorine and fluorine atoms trades flammability against ozone depletion and global warming:

1. **Chlorofluorocarbons (CFCs):** Fully halogenated alkanes containing carbon, chlorine, and fluorine with **zero hydrogen atoms** (R-11, R-12, R-113, R-114). Complete halogenation makes them non-flammable and chemically inert in the lower atmosphere, so they survive long enough to reach the stratosphere and destroy ozone. They are phased out worldwide *(Arora Ch. 4, Sec. 4.10, p. 153)*.
2. **Hydrochlorofluorocarbons (HCFCs):** Partially halogenated alkanes containing hydrogen, chlorine, and fluorine (R-22, R-123, R-141b). Adding at least one hydrogen atom lets hydroxyl radicals break the molecule down in the troposphere before most of the chlorine reaches the stratosphere, cutting ozone depletion potential by roughly 95% compared with CFCs, though they still carry non-zero ODP and high GWP *(Arora Ch. 4, Sec. 4.11, p. 154)*.
3. **Hydrofluorocarbons (HFCs):** Chlorine-free alkanes containing carbon, hydrogen, and fluorine (R-32, R-125, R-134a, R-143a, R-152a, and blends such as R-404A, R-407C, R-410A, R-507A). With zero chlorine, their ODP is zero, yet strong carbon-fluorine bonds trap infrared radiation, so many HFCs have high GWP *(Arora Ch. 4, Sec. 4.11, p. 154)*.
4. **Hydrofluoroolefins (HFOs):** Unsaturated, chlorine-free compounds containing carbon, hydrogen, fluorine, and a **carbon-carbon double bond** ($\text{C}=\text{C}$), such as R-1234yf and R-1234ze(E). The double bond breaks rapidly in sunlight (atmospheric lifetime of days rather than years), so HFOs have zero ODP and GWP below 1 *(ASHRAE Standard 34)*.
5. **Hydrocarbons (HCs):** Pure carbon-hydrogen compounds with no halogens (R-290 propane, R-600a isobutane, R-170 ethane). They have zero ODP and GWP near 3, combined with high flammability that restricts charge size *(Arora Ch. 4, Sec. 4.8.1, p. 147)*.
6. **Inorganic (Natural) Refrigerants:** Non-carbon or simple inorganic fluids such as ammonia (R-717), water (R-718), carbon dioxide (R-744), and air (R-729). They have zero ODP and zero or unity GWP *(Arora Ch. 4, Sec. 4.2, p. 130)*.

![[ref-prop-01-chemical-families-map.webp|480]]
*Fig. 1. (a) Halogenation trade-off triangle linking H, F, and Cl substitution to ODP, GWP, and flammability; (b) primary phase-change loop versus secondary sensible-heat coolant loop and inorganic 700-series refrigerants (compiled from Arora Ch. 4, Sec. 4.2, 4.10, 4.11, 4.26; ASHRAE Standard 34).*

## 2. ASHRAE Standard 34 Numbering System (The 90-Rule and Series Codes)

Refrigerant chemical names such as *1,1,1,2-tetrafluoroethane* or *chlorodifluoromethane* are awkward on gauges, cylinders, and pressure-enthalpy charts. ASHRAE Standard 34 replaces them with a compact numeric code prefixed by **R-** (or by the family prefix CFC-, HCFC-, HFC-, HFO-, HC-) that directly encodes the molecular formula for pure organic compounds and the molecular mass for inorganic compounds *(Arora Ch. 4, Sec. 4.2, pp. 129-130)*.

### 2.1 Saturated halocarbons and hydrocarbons (000 to 300 series)

As reviewed in [[Hydrocarbons, Engineering Materials, and Fuels]], a saturated open-chain alkane with $m$ carbon atoms has $2m + 2$ single-bond sites around its carbon skeleton. When those sites are occupied by $n$ hydrogen atoms, $p$ fluorine atoms, and $q$ chlorine atoms, the chemical formula is $\text{C}_m\text{H}_n\text{F}_p\text{Cl}_q$ subject to the valence constraint:

$$n + p + q = 2m + 2$$

ASHRAE Standard 34 assigns the three-digit designation $\text{R-}(m-1)(n+1)(p)$, dropping the leading zero when $m = 1$ (methane derivatives) *(Arora Ch. 4, p. 129)*:
- **Hundreds digit:** $m - 1$ (carbon atoms minus one; omitted if zero).
- **Tens digit:** $n + 1$ (hydrogen atoms plus one).
- **Units digit:** $p$ (fluorine atoms).
- **Chlorine count ($q$):** Not printed directly; computed from the remaining valence bonds $q = (2m + 2) - n - p$.

Because adding $90$ to $(m-1)(n+1)(p)$ cancels the $-1$ in the hundreds place ($+100$) and the $+1$ in the tens place ($-10$), decoding reverses in one arithmetic step called the **90-rule**:

$$\text{R-number} + 90 = \text{three digits } [m][n][p]$$

> [!tip] Quick fact
> **The 90-Rule:** Add 90 to any saturated halocarbon or hydrocarbon R-number (000 to 300 series). The three resulting digits give **C, H, F** in exact order, and $\text{Cl} = (2m + 2) - n - p$. Example: $\text{R-22} \to 22 + 90 = 112 \to \text{C}_1\text{H}_1\text{F}_2\text{Cl}_1$ ($\text{CHClF}_2$).

### 2.2 Modifiers: unsaturated compounds, bromine, cyclic rings, and isomers

Four clean extensions cover every remaining pure organic molecule *(Arora Ch. 4, p. 130; ASHRAE Standard 34)*:

- **Unsaturated compounds (1000 series, including HFOs):** A compound with one carbon-carbon double bond ($\text{C}=\text{C}$) has two fewer valence sites, so $n + p + q = 2m$. ASHRAE places the digit **1** in the thousands place to mark one double bond: $\text{R-1}(m-1)(n+1)(p)$. To decode, strip the leading 1, apply the 90-rule to the last three digits, and balance chlorine with $q = 2m - n - p$. For example, ethylene ($\text{C}_2\text{H}_4$) is R-1150, and HFO R-1234yf ($\text{C}_3\text{H}_2\text{F}_4$) decodes via $234 + 90 = 324$ with $q = 2(3) - 2 - 4 = 0$.
- **Brominated compounds (`B` suffix):** Replacing chlorine atoms with bromine appends `B` followed by the number of bromine atoms. Thus R-13 ($\text{CClF}_3$) with one chlorine replaced by bromine becomes **R-13B1** ($\text{CF}_3\text{Br}$, a halon fire-suppressant and ultra-low-temperature refrigerant) *(Arora Ch. 4, p. 130)*.
- **Cyclic compounds (`C` prefix):** A closed carbon ring also has $n + p + q = 2m$ and carries the prefix `C` before the number, as in octafluorocyclobutane **R-C318** ($\text{C}_4\text{F}_8$).
- **Isomer suffixes (lowercase letters):** When multiple structural isomers share the same molecular formula (ethane and propane derivatives), the most symmetric isomer (smallest atomic-weight difference between the two carbon ends) has no letter, and progressively less symmetric isomers receive `a`, `b`, `c`. Thus symmetric $\text{CHF}_2\text{-}\text{CHF}_2$ is R-134, whereas asymmetric $\text{CF}_3\text{-}\text{CH}_2\text{F}$ is **R-134a** *(Arora Ch. 4, Table 4.2, p. 132)*. For unsaturated HFOs, two lowercase letters identify atom placement on the three-carbon chain, and `(E)` or `(Z)` marks *trans* versus *cis* stereoisomers, as in **R-1234ze(E)**.

### 2.3 Series 400, 500, 600, and 700 directory

| Series | Category | Numbering Rule | Representative Refrigerants |
|---|---|---|---|
| **000** | Methane derivatives ($m=1$) | $\text{R-}(n+1)(p)$, 90-rule applies | R-11, R-12, R-22, R-32, R-50 ($\text{CH}_4$) |
| **100** | Ethane derivatives ($m=2$) | $\text{R-1}(n+1)(p)$, 90-rule applies | R-113, R-123, R-125, R-134a, R-152a, R-170 |
| **200** | Propane derivatives ($m=3$) | $\text{R-2}(n+1)(p)$, 90-rule applies | R-245fa, R-290 ($\text{C}_3\text{H}_8$) |
| **300** | Cyclic organics | $\text{R-C}(m-1)(n+1)(p)$ | R-C318 ($\text{C}_4\text{F}_8$) |
| **400** | Zeotropic blends | Assigned sequentially; **uppercase** A, B, C denote different mass proportions | R-404A, R-407C, R-410A, R-454B |
| **500** | Azeotropic blends | Assigned sequentially; behave as a single fluid at one boiling point | R-502, R-507A, R-513A |
| **600** | Miscellaneous organics | Assigned arbitrarily because $n \ge 10$ overflows the tens digit (e.g., butane $\text{C}_4\text{H}_{10}$) | R-600 (n-butane), R-600a (isobutane) |
| **700** | Inorganic compounds | $700 + M$ (rounded molecular weight); letter suffix if two compounds share $M$ | R-717 ($\text{NH}_3$), R-718 ($\text{H}_2\text{O}$), R-729 (air), R-744 ($\text{CO}_2$), R-764 ($\text{SO}_2$) |
| **1000** | Unsaturated organics (HFOs/alkenes) | Leading `1` + 90-rule with $n+p+q=2m$ | R-1150 ($\text{C}_2\text{H}_4$), R-1234yf, R-1234ze(E) |

*(Compiled from Arora Ch. 4, Sec. 4.2, pp. 129-130; ASHRAE Standard 34)*

> [!tip] Quick fact
> **Lowercase vs. uppercase suffixes:** Lowercase letters (`a`, `b`, `c`) mark **molecular isomers** of a pure substance (R-134a, R-600a). Uppercase letters (`A`, `B`, `C`) mark **different blend mass ratios** of the same components in 400- and 500-series mixtures (R-407A vs. R-407C).

![[ref-prop-02-ashrae34-series-chart.webp|480]]
*Fig. 2. (a) Step-by-step 90-rule decoding for saturated halocarbons and hydrocarbons; (b) ASHRAE Standard 34 numeric series directory from 000 through 1000s (Arora Ch. 4, Sec. 4.2, pp. 129-130; ASHRAE Standard 34).*

> [!example] Worked Example 1. Forward and Reverse ASHRAE 34 Decoding
> **(a)** Determine the chemical formulas and chemical families of R-12, R-22, R-134a, R-290, R-13B1, and R-1234yf.
> **(b)** Determine the ASHRAE designations of difluoromethane ($\text{CH}_2\text{F}_2$), ammonia ($\text{NH}_3$), carbon dioxide ($\text{CO}_2$), and water ($\text{H}_2\text{O}$).
>
> **Basis.** ASHRAE Standard 34 rules (*Arora Ch. 4, Sec. 4.2, pp. 129-130*): saturated alkanes satisfy $n + p + q = 2m + 2$; mono-unsaturated alkenes/HFOs satisfy $n + p + q = 2m$; inorganic fluids use $700 + M$.
>
> **Part (a): Decoding R-numbers to chemical formulas.**
>
> **1. R-12 (saturated methane derivative):**
> $$12 + 90 = 102 \implies m = 1,\; n = 0,\; p = 2$$
> $$q = 2(1) + 2 - 0 - 2 = 2 \implies \text{CCl}_2\text{F}_2 \text{ (CFC)}$$
>
> **2. R-22 (saturated methane derivative):**
> $$22 + 90 = 112 \implies m = 1,\; n = 1,\; p = 2$$
> $$q = 2(1) + 2 - 1 - 2 = 1 \implies \text{CHClF}_2 \text{ (HCFC)}$$
>
> **3. R-134a (saturated ethane derivative, asymmetric isomer):**
> $$134 + 90 = 224 \implies m = 2,\; n = 2,\; p = 4$$
> $$q = 2(2) + 2 - 2 - 4 = 0 \implies \text{C}_2\text{H}_2\text{F}_4 \text{ or } \text{CF}_3\text{CH}_2\text{F} \text{ (HFC)}$$
>
> **4. R-290 (saturated propane derivative):**
> $$290 + 90 = 380 \implies m = 3,\; n = 8,\; p = 0$$
> $$q = 2(3) + 2 - 8 - 0 = 0 \implies \text{C}_3\text{H}_8 \text{ (HC, propane)}$$
>
> **5. R-13B1 (brominated methane derivative):**
> Base R-13: $13 + 90 = 103 \implies m = 1,\; n = 0,\; p = 3,\; q = 4 - 0 - 3 = 1$ ($\text{CClF}_3$).
> Suffix `B1` replaces 1 Cl with 1 Br $\implies \text{CF}_3\text{Br}$ (halon/BFC).
>
> **6. R-1234yf (unsaturated 1000-series HFO):**
> Strip leading 1 (one $\text{C}=\text{C}$ double bond): $234 + 90 = 324 \implies m = 3,\; n = 2,\; p = 4$.
> $$q = 2(3) - 2 - 4 = 0 \implies \text{C}_3\text{H}_2\text{F}_4 \text{ or } \text{CF}_3\text{CF}=\text{CH}_2 \text{ (HFO)}$$
>
> **Part (b): Encoding formulas to ASHRAE designations.**
>
> **1. Difluoromethane ($\text{CH}_2\text{F}_2$):**[^r32-typo]
> $m = 1$, $n = 2$, $p = 2 \implies (m-1)(n+1)(p) = (0)(3)(2) \implies \text{R-32}$ (HFC).
>
> **2. Inorganic fluids ($700 + M$):**
> - Ammonia ($\text{NH}_3$): $M = 14.01 + 3(1.008) = 17.03\text{ kg/kmol} \implies 700 + 17 = \text{R-717}$.
> - Water ($\text{H}_2\text{O}$): $M = 2(1.008) + 16.00 = 18.02\text{ kg/kmol} \implies 700 + 18 = \text{R-718}$.
> - Carbon dioxide ($\text{CO}_2$): $M = 12.01 + 2(16.00) = 44.01\text{ kg/kmol} \implies 700 + 44 = \text{R-744}$.
>
> > [!success] Answer
> > **(a)** R-12 = $\text{CCl}_2\text{F}_2$ (CFC); R-22 = $\text{CHClF}_2$ (HCFC); R-134a = $\text{CF}_3\text{CH}_2\text{F}$ (HFC); R-290 = $\text{C}_3\text{H}_8$ (HC); R-13B1 = $\text{CF}_3\text{Br}$ (BFC); R-1234yf = $\text{CF}_3\text{CF}=\text{CH}_2$ (HFO).
> > **(b)** $\text{CH}_2\text{F}_2$ = **R-32**; $\text{NH}_3$ = **R-717**; $\text{H}_2\text{O}$ = **R-718**; $\text{CO}_2$ = **R-744**.

## 3. Thermodynamic, Physical, and Chemical Selection Criteria

No single refrigerant is ideal for every plant. Selecting a refrigerant means matching the fluid's saturation curve, density, chemical reactivity, and oil behavior to the evaporating temperature, condensing ambient, compressor geometry, and safety environment *(Arora Ch. 4, Sec. 4.6, p. 136)*.

### 3.1 Normal boiling point (NBP) as the master thermodynamic parameter

In [[Thermodynamic Bridge to Refrigeration - Refrigerant Tables, p-h Charts, and Subcooling-Superheating]], we used the Clausius-Clapeyron relation to explain why saturation pressure climbs exponentially with temperature. Integrating that relation with constant $h_{fg}$ gives the straight-line vapor-pressure law on $\ln P_{\text{sat}}$ versus $1/T_{\text{sat}}$ coordinates *(Arora Ch. 4, Sec. 4.7.1, pp. 137-141)*:

$$\ln P_{\text{sat}} = a - \frac{b}{T_{\text{sat}}}, \qquad b = \frac{h_{fg}}{R} = \frac{M h_{fg}}{\bar{R}}$$

By **Trouton's rule** (Badylkes thermodynamic similarity), the dimensionless ratio $q_{\text{Trouton}} = M (h_{fg})_s / T_s$ is nearly constant within a given chemical family, where $T_s$ is the absolute **normal boiling point (NBP)** at $1\text{ atm}$ ($1.01325\text{ bar}$) *(Arora Ch. 4, Eq. 4.6, p. 141)*. Because both $b$ and $a = b/T_s$ depend directly on $T_s$, the normal boiling point controls almost every operating property of the cycle:

- **Low-NBP refrigerants** (such as R-410A at $-51.4{}^\circ\text{C}$, R-22 at $-40.8{}^\circ\text{C}$, R-717 at $-33.3{}^\circ\text{C}$, R-744 at $-78.5{}^\circ\text{C}$) are **high-pressure refrigerants**. They maintain positive evaporator pressures even in deep-freeze rooms, have **small suction vapor specific volumes**, and require compact **reciprocating, scroll, or screw compressors**.
- **High-NBP refrigerants** (such as R-123 at $+27.8{}^\circ\text{C}$, R-11 at $+23.7{}^\circ\text{C}$, R-113 at $+47.6{}^\circ\text{C}$, R-718 at $+100{}^\circ\text{C}$) are **low-pressure refrigerants** (often operating under vacuum in the evaporator). Their large suction vapor volume per ton suits **centrifugal (turbo) compressors** in large-tonnage building chillers, where wide impeller passages minimize aerodynamic drag *(Arora Ch. 4, Sec. 4.7.5, p. 145)*.
- **Medium-NBP refrigerants** (R-134a at $-26.1{}^\circ\text{C}$, R-12 at $-29.8{}^\circ\text{C}$, R-600a at $-11.7{}^\circ\text{C}$) operate at moderate pressures and fit small reciprocating, rotary, and screw compressors in domestic refrigerators, automotive AC, and medium-capacity chillers.

> [!tip] Quick fact
> **Positive evaporator pressure rule:** Choose a refrigerant whose NBP is **below** the required evaporating temperature so $P_e > 1\text{ atm}$. Operating under vacuum ($P_e < 1\text{ atm}$) risks drawing air and moisture into the system through shaft seals and joints, which raises condensing pressure and causes moisture choking.

### 3.2 Key thermodynamic benchmarks across major refrigerants

The table below compiles the core thermodynamic benchmarks from Arora Tables 4.3 through 4.7. Notice three engineering patterns: (1) theoretical COPs for nearly all subcritical refrigerants cluster tightly around $4.2$ to $5.0$ at $-15{}^\circ\text{C} / 30{}^\circ\text{C}$ (compared with the reversed Carnot ceiling of $5.73$); (2) **critical temperature $T_c$** must sit well above the condensing temperature (only $\text{CO}_2$ at $T_c = 31.1{}^\circ\text{C}$ falls below typical tropical Philippine condensing temperatures, forcing transcritical gas-cooler operation); and (3) **discharge temperature** climbs steeply with the adiabatic exponent $\gamma = c_p / c_v$, making R-717 ($\gamma = 1.31$) run much hotter at compressor discharge than R-134a ($\gamma = 1.102$) or R-600a ($\gamma = 1.086$) *(Arora Ch. 4, pp. 138-147)*.

| Refrigerant | Formula / Blend | NBP (${}^\circ\text{C}$) | $T_c$ (${}^\circ\text{C}$) | $P_e$ at $5{}^\circ\text{C}$ (bar) | $P_k$ at $40{}^\circ\text{C}$ (bar) | $P_k/P_e$[^ratio-typo] | $\dot{V}/\text{TR}$ ($\text{m}^3/\text{h}\cdot\text{TR}$)\* | $\gamma$ | COP\* |
|---|---|---|---|---|---|---|---|---|---|
| **R-718** | $\text{H}_2\text{O}$ | $+100.0$ | $374.2$ | $0.0087$ | $0.0738$ | $8.45$ | $825.6$ | $1.33$ | - |
| **R-123** | $\text{CHCl}_2\text{CF}_3$ | $+27.8$ | $183.8$ | $0.409$ | $1.545$ | $3.78$ | $79.3$ | - | $4.90$ |
| **R-11** | $\text{CCl}_3\text{F}$ | $+23.7$ | $197.8$ | $0.497$ | $1.748$ | $3.52$ | $65.9$ | $1.11$ | $5.02$ |
| **R-600a** | $\text{CH(CH}_3)_3$ | $-11.7$ | $135.0$ | $1.880$ | $5.361$ | $2.85$ | $21.24$ | $1.086$ | $4.62$ |
| **R-134a** | $\text{CF}_3\text{CH}_2\text{F}$ | $-26.1$ | $101.1$ | $3.500$ | $10.167$ | $2.90$ | $10.87$ | $1.102$ | $4.60$ |
| **R-12** | $\text{CCl}_2\text{F}_2$ | $-29.8$ | $112.0$ | $3.620$ | $9.600$ | $2.65$ | $10.86$ | $1.126$ | $4.70$ |
| **R-717** | $\text{NH}_3$ | $-33.3$ | $133.0$ | $5.160$ | $15.540$ | $3.01$ | $6.12$ | $1.31$ | $4.76$ |
| **R-22** | $\text{CHClF}_2$ | $-40.8$ | $96.0$ | $5.836$ | $15.331$ | $2.63$ | $6.67$ | $1.166$ | $4.66$ |
| **R-290** | $\text{C}_3\text{H}_8$ | $-42.1$ | $96.8$ | $5.478$ | $13.664$ | $2.49$ | $7.74$ | $1.126$ | $4.50$ |
| **R-407C** | R-32/125/134a | $-43.6$ | $86.0$ | $6.660$ | $17.500$ | $2.63$ | $6.24$ | - | $4.50$ |
| **R-404A** | R-125/143a/134a | $-46.2$ | $72.1$ | $7.130$ | $18.300$ | $2.57$ | $5.96$ | - | $4.21$ |
| **R-410A** | R-32/125 (50/50) | $-51.4$ | $71.4$ | $9.250$ | $24.600$ | $2.66$ | $4.11$ | - | $4.41$ |
| **R-744** | $\text{CO}_2$ | $-78.5$ | $31.1$ | $39.7$ | Transcrit. | - | $1.33$ | $1.30$ | - |

*\*Suction volume per ton $\dot{V}/\text{TR}$ and COP evaluated at standard rating cycle $t_k = 30{}^\circ\text{C}$, $t_0 = -15{}^\circ\text{C}$ (water at $t_0 = 5{}^\circ\text{C}$; $\text{CO}_2$ at $t_k = 25{}^\circ\text{C}$). Data from Arora Ch. 4, Tables 4.3-4.7, pp. 138-147.*[^nh3-disch]

Two derived performance quantities govern compressor sizing:
- **Volumetric refrigerating capacity ($\text{VRC}$):** cooling effect per unit suction vapor volume, $\text{VRC} = q_0 / v_1$ ($\text{kJ/m}^3$).
- **Suction volume flow per ton ($\dot{V}/\text{TR}$):** using $1\text{ TR} = 3.516\text{ kW} = 12{,}657.6\text{ kJ/h}$,

$$\frac{\dot{V}}{\text{TR}} = \frac{3.516\text{ kW}}{q_0} \cdot v_1 \cdot 3600\text{ s/h} = \frac{12{,}657.6}{\text{VRC}} \quad \left[\frac{\text{m}^3}{\text{h}\cdot\text{TR}}\right]$$

Notice why ammonia's huge latent heat ($q_0 = 1103\text{ kJ/kg}$, nearly seven times R-22's $163\text{ kJ/kg}$) does not yield a seven-times smaller compressor: ammonia's suction vapor specific volume ($0.512\text{ m}^3/\text{kg}$) is also nearly seven times larger than R-22's ($0.0775\text{ m}^3/\text{kg}$), so their suction volume per ton ($6.12$ vs. $6.67\text{ m}^3/(\text{h}\cdot\text{TR})$) is nearly identical *(Arora Ch. 4, p. 145)*.

![[ref-prop-03-nbp-suction-volume.webp|480]]
*Fig. 3. (a) Saturation pressure curves versus temperature across low-, medium-, and high-pressure refrigerants (Arora Table 4.4); (b) suction vapor volume per ton of refrigeration versus NBP at $t_k = 30{}^\circ\text{C}, t_0 = -15{}^\circ\text{C}$, mapping centrifugal versus positive-displacement compressor regimes (Arora Table 4.5, p. 145).*

### 3.3 Chemical and physical requirements: compatibility, lubricants, and leak detection

Four practical chemical and physical properties decide whether a real plant runs cleanly for twenty years or fails within months *(Arora Ch. 4, Sec. 4.8-4.9, pp. 147-153)*:

1. **Material compatibility:** Ammonia (**R-717**) in the presence of even trace moisture aggressively corrodes **copper, brass, and bronze**; ammonia systems must use **carbon steel or iron** piping, welded or flanged joints, and steel heat-exchanger tubes. Halocarbons (CFCs, HCFCs, HFCs, HFOs) are compatible with **copper and brass**, so standard brazed or flared copper tubing works. Moisture inside halocarbon systems causes **moisture choking** (ice plugs inside the expansion valve below $0{}^\circ\text{C}$) and hydrolyzes into corrosive acids ($\text{HCl}$, $\text{HF}$), prevented by deep vacuum dehydration and a liquid-line **silica-gel or molecular-sieve filter-drier** *(Arora Ch. 4, Sec. 4.8.3 and 4.8.5, pp. 148, 150)*.
2. **Dielectric strength:** In hermetic and semi-hermetic compressors, suction vapor flows directly over the electric motor windings. Fluorocarbons are strong electrical insulators (R-22 has a relative dielectric strength of $1.31$ relative to nitrogen), whereas ammonia ($0.82$) and its reaction with copper windings bar ammonia from standard copper-wound hermetic motors *(Arora Ch. 4, Sec. 4.9.1, p. 151)*.
3. **Lubricant miscibility and oil return:** Oil circulates out of the compressor into the condenser and evaporator; if it traps in the evaporator, heat transfer drops and the compressor starves. Lubricant selection is tied strictly to the refrigerant family *(Arora Ch. 4, Sec. 4.8.4 & 4.25, pp. 148-150, 207-208)*:
   - **Mineral oil (MO, naphthenic/paraffinic):** Completely miscible with CFCs (R-11, R-12) and HCs (R-290, R-600a); partially miscible with R-22 (separates into two layers at low evaporator temperatures); **immiscible** with HFCs (R-134a, R-404A, R-410A), $\text{NH}_3$, and $\text{CO}_2$.
   - **Alkylbenzene (AB):** Synthetic oil with superior low-temperature miscibility for **HCFCs (R-22)**.
   - **Polyol ester (POE):** Synthetic oil required for **HFCs and HFOs** (R-134a, R-404A, R-407C, R-410A, R-32, R-1234yf) in hermetic and commercial systems. POE is strongly **hygroscopic** (absorbs atmospheric moisture rapidly), so containers and open systems must be sealed promptly.
   - **Polyalkylene glycol (PAG):** Synthetic oil used primarily in **automotive air-conditioning** open/belt-driven compressors (R-134a, R-1234yf); not used in hermetic electric compressors because PAG has poor dielectric properties and absorbs water aggressively.
   - **Oil separators for immiscible fluids:** Because $\text{NH}_3$ is immiscible with mineral/synthetic oil and oil is denser than liquid ammonia, an oil separator sits on the discharge line and residual oil drains from the bottom of flooded ammonia evaporators *(Arora Ch. 4, p. 150)*.
4. **Leak detection methods** *(Arora Ch. 4, Sec. 4.9.6, p. 153)*:
   - **Soap-bubble solution:** Universal, inexpensive pinpointing method on pressurized joints for any refrigerant.
   - **Halide torch:** Burns methyl alcohol or propane with a light-blue flame that turns **bluish-green** (or bright green) in the presence of **chlorinated halocarbons** (CFCs, HCFCs like R-12 and R-22). It does **not** detect chlorine-free HFCs (R-134a, R-410A) reliably and must never be used near flammable refrigerants.
   - **Sulfur taper (burning sulfur candle):** Produces dense **white fumes of ammonium sulfite** ($\text{(NH}_4)_2\text{SO}_3$) upon contacting an **ammonia (R-717)** leak; wet litmus paper (turning blue) is also used, and ammonia's pungent odor gives an immediate warning.
   - **Electronic leak detector / ultrasonic / UV dye:** Highest sensitivity for modern HFCs, HFOs, and low-leakage commercial equipment.

> [!tip] Quick fact
> **Classic board-exam matching:** Halide torch flame turns **bluish-green** for chlorinated halocarbons (CFC/HCFC); burning **sulfur candle** makes **white fumes** for ammonia; **POE oil** is mandatory for HFC/HFO hermetic systems; **copper** is prohibited in ammonia plants.

> [!example] Worked Example 2. Compressor Sizing by Suction Volume per Ton and Standing Pressure Check
> **(a)** A $100\text{ TR}$ refrigeration plant operates at standard rating temperatures ($t_k = 30{}^\circ\text{C}$, $t_0 = -15{}^\circ\text{C}$). Using Arora Table 4.5 properties ($q_0$ and $v_1$ below), compute the refrigerant mass flow rate $\dot{m}$, volumetric refrigerating capacity $\text{VRC}$, and suction volume flow rate $\dot{V}$ (in $\text{m}^3/\text{s}$ and $\text{m}^3/(\text{h}\cdot\text{TR})$) for **R-123**, **R-134a**, **R-717**, and **R-410A**, and select the appropriate compressor type for each.
> **(b)** Estimate the standing pressure of R-134a at $30{}^\circ\text{C}$ ambient temperature from its NBP ($-26.074{}^\circ\text{C}$), molar mass ($102.03\text{ kg/kmol}$), and $(h_{fg})_s = 217.0\text{ kJ/kg}$ using the Clausius-Clapeyron equation, and compare against Arora's tabulated value of $7.702\text{ bar}$.
>
> **Basis.** $1\text{ TR} = 3.516\text{ kW}$, so $\dot{Q}_L = 100 \times 3.516 = 351.6\text{ kW}$. Properties from Arora Table 4.5 (p. 145) and Table 4.7 (p. 147).
>
> **Part (a): Mass flow rate, VRC, and suction volume flow.**
>
> Governing equations:
> $$\dot{m} = \frac{\dot{Q}_L}{q_0}, \qquad \text{VRC} = \frac{q_0}{v_1}, \qquad \dot{V} = \dot{m} v_1, \qquad \frac{\dot{V}}{\text{TR}} = \frac{\dot{V} \times 3600}{100}$$
>
> **1. R-123 ($q_0 = 142.3\text{ kJ/kg}$, $v_1 = 0.8914\text{ m}^3/\text{kg}$):**
> $$\dot{m} = \frac{351.6\text{ kJ/s}}{142.3\text{ kJ/kg}} = 2.471\text{ kg/s}$$
> $$\text{VRC} = \frac{142.3\text{ kJ/kg}}{0.8914\text{ m}^3/\text{kg}} = 159.6\text{ kJ/m}^3$$
> $$\dot{V} = (2.4708\text{ kg/s})(0.8914\text{ m}^3/\text{kg}) = 2.203\text{ m}^3/\text{s} \implies \frac{\dot{V}}{\text{TR}} = 79.3\text{ m}^3/(\text{h}\cdot\text{TR})$$
>
> **2. R-134a ($q_0 = 148.0\text{ kJ/kg}$, $v_1 = 0.1214\text{ m}^3/\text{kg}$):**
> $$\dot{m} = \frac{351.6}{148.0} = 2.376\text{ kg/s}, \qquad \text{VRC} = \frac{148.0}{0.1214} = 1219\text{ kJ/m}^3$$
> $$\dot{V} = (2.3757)(0.1214) = 0.2884\text{ m}^3/\text{s} \implies \frac{\dot{V}}{\text{TR}} = 10.38\text{ m}^3/(\text{h}\cdot\text{TR})$$[^vstar-diff]
>
> **3. R-717 ($q_0 = 1103.1\text{ kJ/kg}$, $v_1 = 0.512\text{ m}^3/\text{kg}$):**
> $$\dot{m} = \frac{351.6}{1103.1} = 0.3187\text{ kg/s}, \qquad \text{VRC} = \frac{1103.1}{0.512} = 2155\text{ kJ/m}^3$$
> $$\dot{V} = (0.3187)(0.512) = 0.1632\text{ m}^3/\text{s} \implies \frac{\dot{V}}{\text{TR}} = 5.87\text{ m}^3/(\text{h}\cdot\text{TR})$$[^vstar-diff]
>
> **4. R-410A ($q_0 = 167.9\text{ kJ/kg}$, $v_1 = 0.0545\text{ m}^3/\text{kg}$):**
> $$\dot{m} = \frac{351.6}{167.9} = 2.094\text{ kg/s}, \qquad \text{VRC} = \frac{167.9}{0.0545} = 3081\text{ kJ/m}^3$$
> $$\dot{V} = (2.0941)(0.0545) = 0.1141\text{ m}^3/\text{s} \implies \frac{\dot{V}}{\text{TR}} = 4.11\text{ m}^3/(\text{h}\cdot\text{TR})$$
>
> **Part (b): Clausius-Clapeyron standing pressure estimate for R-134a at $30{}^\circ\text{C}$.**
>
> $$R = \frac{\bar{R}}{M} = \frac{8.3145\text{ kJ/(kmol}\cdot\text{K)}}{102.03\text{ kg/kmol}} = 0.08149\text{ kJ/(kg}\cdot\text{K)}$$
> $$T_s = 273.15 - 26.074 = 247.08\text{ K}, \qquad T_{\text{amb}} = 273.15 + 30.0 = 303.15\text{ K}$$
> $$P_{\text{est}} = P_s \exp\left[\frac{(h_{fg})_s}{R}\left(\frac{1}{T_s} - \frac{1}{T_{\text{amb}}}\right)\right] = 1.01325 \exp\left[\frac{217.0}{0.08149}\left(\frac{1}{247.08} - \frac{1}{303.15}\right)\right] = 7.439\text{ bar}$$
>
> Relative to Arora's exact saturation value of $7.702\text{ bar}$ (*Arora Ch. 4, p. 143*), the constant-$h_{fg}$ ideal-gas estimate is within $-3.4\%$.
>
> > [!success] Answer
> > **(a)** **R-123** ($\dot{V} = 2.203\text{ m}^3/\text{s}$, $79.3\text{ m}^3/(\text{h}\cdot\text{TR})$) requires a **centrifugal compressor**; **R-134a** ($0.288\text{ m}^3/\text{s}$, $10.38\text{ m}^3/(\text{h}\cdot\text{TR})$) suits **screw or reciprocating** compressors; **R-717** ($0.163\text{ m}^3/\text{s}$, $5.87\text{ m}^3/(\text{h}\cdot\text{TR})$) and **R-410A** ($0.114\text{ m}^3/\text{s}$, $4.11\text{ m}^3/(\text{h}\cdot\text{TR})$) suit compact **reciprocating, scroll, or screw** compressors.
> > **(b)** Estimated standing pressure $P_{\text{est}} = \mathbf{7.44\text{ bar}}$ ($-3.4\%$ from exact $7.702\text{ bar}$).

## 4. ASHRAE Standard 34 Safety Groups (Toxicity and Flammability)

When a refrigerant line ruptures inside a hotel corridor, supermarket aisle, or machinery room, two distinct hazards threaten occupants: poisoning by inhalation (toxicity) and ignition into a flash fire or explosion (flammability). Earlier textbooks cited the old Underwriters Laboratories (UL) Groups 1 through 6 (*Arora Ch. 4, Sec. 4.8.2, p. 147*), but modern engineering codes and the Philippine ME board exam use the two-character **ASHRAE Standard 34 Safety Group** notation combining one toxicity letter (**A** or **B**) with one flammability numeral (**1**, **2L**, **2**, or **3**).

> [!info] ASHRAE Standard 34 Safety Group
> Every refrigerant receives an alphanumeric safety class formed by a **toxicity class** (A or B) followed by a **flammability class** (1, 2L, 2, or 3):
> - **Class A (Lower Toxicity):** Occupational Exposure Limit $\text{OEL} \ge 400\text{ ppm}$ by volume (8-hour time-weighted average).
> - **Class B (Higher Toxicity):** Occupational Exposure Limit $\text{OEL} < 400\text{ ppm}$ by volume.
> - **Class 1:** No flame propagation when tested in air at $60{}^\circ\text{C}$ and $101.3\text{ kPa}$.
> - **Class 2L (Lower Flammability, Mildly Flammable):** Lower flammability limit $\text{LFL} > 0.10\text{ kg/m}^3$, heat of combustion $< 19\text{ MJ/kg}$, and maximum burning velocity $v_b \le 10\text{ cm/s}$.
> - **Class 2 (Lower Flammability):** Same LFL and heat-of-combustion limits as 2L, with burning velocity $v_b > 10\text{ cm/s}$.
> - **Class 3 (Higher Flammability):** $\text{LFL} \le 0.10\text{ kg/m}^3$ or heat of combustion $\ge 19\text{ MJ/kg}$.
>
> *(ASHRAE Standard 34)*

> [!tip] Quick fact
> **Ammonia (R-717) safety class update:** Older reviewers classify R-717 as **B2**. Modern ASHRAE Standard 34 reclassifies R-717 as **B2L** because its burning velocity is only $\approx 7\text{ cm/s}$ ($\le 10\text{ cm/s}$), even though it is explosive in air at $16\text{-}25\%$ by volume (*Arora Ch. 4, p. 147*). Know both for board exams: B2L is the current standard, while B2 appears in pre-2010 MCQs.

![[ref-prop-04-safety-matrix.webp|480]]
*Fig. 4. ASHRAE Standard 34 two-by-four refrigerant safety classification matrix showing toxicity (A/B) and flammability (1/2L/2/3) thresholds with representative refrigerants (ASHRAE Standard 34).*

### 4.1 Safety groups and practical equipment limits

| Safety Group | Hazard Profile | Representative Refrigerants | Engineering & Code Implication |
|---|---|---|---|
| **A1** | Lower toxicity, non-flammable | R-11, R-12, R-22, R-134a, R-404A, R-407C, R-410A, R-507A, R-718, R-744 | Broadest indoor comfort-cooling use; asphyxiation risk in confined spaces (R-744 is denser than air). |
| **A2L** | Lower toxicity, mildly flammable | R-32, R-1234yf, R-1234ze(E), R-454B, R-452B | Dominant low-GWP comfort AC and chiller fluids; hard to ignite, requires A2L-rated leak sensors/ventilation above charge thresholds. |
| **A2** | Lower toxicity, lower flammability | R-152a, R-142b | Restricted charge in occupied spaces; secondary loop preferred for large systems. |
| **A3** | Lower toxicity, higher flammability | R-290 (propane), R-600a (isobutane), R-170 | Tight charge limits (e.g., $\le 150\text{ g}$ in domestic refrigerators and small plug-in cabinets); spark-proof electricals. |
| **B1** | Higher toxicity, non-flammable | R-123, R-245fa[^r245fa-typo] | Machinery room with mechanical ventilation and refrigerant monitor (low-pressure centrifugal chillers, ORC). |
| **B2L** | Higher toxicity, mildly flammable | R-717 (ammonia) | Restricted to industrial machinery rooms, cold storage, and ice plants; never used in direct-expansion comfort AC *(Arora Ch. 4, p. 148)*. |

> [!warning] Cylinder Color Coding Trap (Historic AHRI Guideline N vs. 2020 Standard)
> Philippine board reviewers still ask for historic **AHRI Guideline N** cylinder colors: **R-11** (orange), **R-12** (white), **R-22** (light green), **R-134a** (light blue), **R-404A** (orange), **R-407C** (medium brown), **R-410A** (rose/pink), **R-502** (light purple), and **R-717** (silver/steel with yellow band in industrial practice). Since **2020**, AHRI Guideline N retired individual colors because dozens of new blends made colors indistinguishable; new cylinders are uniformly painted **light blue-gray (RAL 7044)** with prominent printed ASHRAE designations, except flammable refrigerants (A2L/A2/A3) which carry a **red band** around the shoulder.

## 5. Mixed Refrigerants: Zeotropic Blends (400-Series) vs. Azeotropic Blends (500-Series)

When CFCs and HCFCs were phased out, few single-component HFCs matched R-22 or R-502 in both pressure and capacity. Engineers therefore combine two or three pure refrigerants into a **blend**. Unlike a pure substance, whose saturation temperature at a given pressure is a single horizontal line, a binary or ternary mixture introduces composition as a third independent thermodynamic variable *(Arora Ch. 4, Sec. 4.18, p. 174)*.

### 5.1 Bubble point, dew point, and temperature glide

Consider a binary mixture at constant pressure $P$ plotted on a temperature-composition ($T$-$x$-$y$) diagram (*Arora Ch. 4, Fig. 4.7, p. 175*). Two distinct saturation curves enclose the wet two-phase lens:
- **Bubble-point curve ($t_B$):** The locus of saturated liquid states where boiling begins as liquid is heated.
- **Dew-point curve ($t_D$):** The locus of saturated vapor states where condensation begins as vapor is cooled.

> [!info] Temperature Glide ($\Delta T_{\text{glide}}$)
> **Temperature glide** is the difference between the dew-point temperature and the bubble-point temperature of a refrigerant blend at constant pressure:
> $$\Delta T_{\text{glide}} = t_D - t_B \quad \text{at constant } P$$
>
> For a pure fluid or an azeotropic mixture, $\Delta T_{\text{glide}} = 0$. For a zeotropic blend, $\Delta T_{\text{glide}} > 0$ because the more volatile component boils off preferentially first.
>
> *(Arora Ch. 4, Sec. 4.18.2, pp. 175-176; ASHRAE Standard 34)*

### 5.2 Zeotropic (400-series) vs. azeotropic (500-series) blends

1. **Zeotropic (non-azeotropic) blends (400-series):** The bubble and dew curves never touch at intermediate compositions, so the vapor phase is always richer in the more volatile component than the equilibrium liquid phase ($y_V \ne x_L$).
   - **Wide-glide zeotropes** such as **R-407C** (23% R-32 / 25% R-125 / 52% R-134a by mass) have a large glide of $\approx 5\text{-}7\text{ K}$ *(Arora Ch. 4, p. 155)*. If a vapor-phase leak occurs, the lighter R-32 escapes faster than R-134a and shifts the remaining blend composition (**fractionation**).
   - **Near-azeotropic (low-glide) zeotropes** such as **R-410A** (50% R-32 / 50% R-125, glide $\approx 0.1\text{ K}$) and **R-404A** (44% R-125 / 52% R-143a / 4% R-134a, glide $\approx 0.7\text{ K}$) still carry 400-series numbers but behave almost like pure fluids in normal service *(Arora Ch. 4, p. 155)*[^blend-note].
2. **Azeotropic blends (500-series):** At a specific composition and pressure, the bubble and dew curves meet tangentially at a minimum-boiling (or maximum-boiling) point where $y_V = x_L$ and $\Delta T_{\text{glide}} = 0$. Examples include historic **R-502** (48.8% R-22 / 51.2% R-115) and modern **R-507A** (50% R-125 / 50% R-143a) and **R-513A** (44% R-1234yf / 56% R-134a). An azeotrope boils and condenses isothermally like a pure refrigerant and does not fractionate during a vapor leak *(Arora Ch. 4, Sec. 4.21, p. 191)*.

> [!tip] Quick fact
> **Mandatory field charging rule:** Always charge **400-series zeotropic blends in the liquid phase** (invert the cylinder or use a dip-tube cylinder). Vapor-phase charging pulls out the lower-boiling component preferentially and leaves an off-spec mixture in both the system and the cylinder.

In counter-flow evaporators and condensers, a zeotropic temperature glide can actually **improve COP** if the refrigerant's boiling temperature rises in parallel with the chilled fluid's cooling curve (the **Lorenz cycle** effect, *Arora Ch. 4, Sec. 4.23, p. 195*).

![[ref-prop-05-zeotropic-vs-azeotropic-txy.webp|480]]
*Fig. 5. Constant-pressure $T$-$x$-$y$ phase diagrams comparing (a) a zeotropic 400-series blend showing bubble curve, dew curve, temperature glide $\Delta T_{\text{glide}}$, and fractionation ($y_V > x_L$), against (b) a minimum-boiling 500-series azeotrope where $x_L = y_V$ and $\Delta T_{\text{glide}} = 0$ (Arora Ch. 4, Fig. 4.7 & Sec. 4.21, pp. 175, 191).*

> [!example] Worked Example 3. Blend Mole Fractions and Effective Molecular Mass (R-410A vs. R-407C)
> Compute the component mole fractions and effective molecular mass $M_{\text{eff}}$ of **(a) R-410A** (50% R-32 / 50% R-125 by mass) and **(b) R-407C** (23% R-32 / 25% R-125 / 52% R-134a by mass). Comment on which blend is more susceptible to fractionation during a vapor leak.
>
> **Basis.** Component molar masses from Arora Table 4.3 (pp. 138-139): $M_{\text{R-32}} = 52.024\text{ kg/kmol}$, $M_{\text{R-125}} = 120.02\text{ kg/kmol}$, $M_{\text{R-134a}} = 102.03\text{ kg/kmol}$. Take a basis of $1\text{ kg}$ of blend so $n_i = w_i / M_i$ (*Arora Ch. 4, Sec. 4.18.1, pp. 174-175*).
>
> **Part (a): R-410A (50/50 mass % R-32 / R-125).**
> $$n_{32} = \frac{0.50\text{ kg}}{52.024\text{ kg/kmol}} = 0.009611\text{ kmol}$$
> $$n_{125} = \frac{0.50\text{ kg}}{120.02\text{ kg/kmol}} = 0.004166\text{ kmol}$$
> $$n_{\text{tot}} = 0.009611 + 0.004166 = 0.013777\text{ kmol}$$
> $$y_{32} = \frac{0.009611}{0.013777} = 0.6976\text{ (69.8 mol\%)}, \qquad y_{125} = \frac{0.004166}{0.013777} = 0.3024\text{ (30.2 mol\%)}$$
> $$M_{\text{eff, R-410A}} = \frac{1\text{ kg}}{0.013777\text{ kmol}} = 72.59\text{ kg/kmol}$$
>
> **Part (b): R-407C (23/25/52 mass % R-32 / R-125 / R-134a).**
> $$n_{32} = \frac{0.23}{52.024} = 0.004421\text{ kmol}, \qquad n_{125} = \frac{0.25}{120.02} = 0.002083\text{ kmol}, \qquad n_{134a} = \frac{0.52}{102.03} = 0.005097\text{ kmol}$$
> $$n_{\text{tot}} = 0.004421 + 0.002083 + 0.005097 = 0.011601\text{ kmol}$$
> $$y_{32} = 0.3811\text{ (38.1\%)}, \qquad y_{125} = 0.1796\text{ (18.0\%)}, \qquad y_{134a} = 0.4393\text{ (43.9\%)}$$
> $$M_{\text{eff, R-407C}} = \frac{1\text{ kg}}{0.011601\text{ kmol}} = 86.20\text{ kg/kmol}$$
>
> **Fractionation comparison:** R-410A's two components have close NBPs ($-51.7{}^\circ\text{C}$ and $-48.1{}^\circ\text{C}$), so its glide is only $\approx 0.1\text{ K}$. R-407C mixes low-boiling R-32 ($-51.7{}^\circ\text{C}$) with higher-boiling R-134a ($-26.1{}^\circ\text{C}$), which creates a $\approx 7\text{ K}$ glide and strong vapor-leak fractionation.
>
> > [!success] Answer
> > **R-410A:** $69.8\text{ mol\%}$ R-32, $30.2\text{ mol\%}$ R-125, $M_{\text{eff}} = \mathbf{72.59\text{ kg/kmol}}$.
> > **R-407C:** $38.1\text{ mol\%}$ R-32, $18.0\text{ mol\%}$ R-125, $43.9\text{ mol\%}$ R-134a, $M_{\text{eff}} = \mathbf{86.20\text{ kg/kmol}}$. **R-407C** is far more prone to fractionation.

## 6. Secondary Refrigerants: Brines and Inhibited Glycols

In industrial ice plants, blast freezers, cold-storage warehouses, and skating rinks, chilled water cannot be used below $0{}^\circ\text{C}$ because it freezes solid and bursts chiller tubes. Dissolving a salt or an organic glycol in water depresses the freezing point so the fluid stays pumpable at sub-zero temperatures *(Arora Ch. 4, Sec. 4.26, pp. 208-210)*.

### 6.1 Brine phase diagram and the eutectic point

> [!info] Eutectic Point (Eutectic Temperature and Concentration)
> The **eutectic point** of a salt-water brine is the unique concentration at which the freezing (crystallization) temperature reaches its absolute minimum. At the eutectic composition, the solution freezes completely into a uniform solid at one constant temperature without precipitating pure ice or pure salt first.
>
> *(Arora Ch. 4, Sec. 4.26.1, p. 208)*

Adding salt does **not** lower the freezing point forever. On the temperature-concentration diagram (Fig. 6a), the freezing curve forms a sharp V-shape meeting at the eutectic point:
- **Hypoeutectic brine** (concentration below eutectic): cooling below the curve precipitates pure **ice crystals** (slush) and enriches the remaining liquid in salt until it reaches the eutectic point.
- **Hypereutectic brine** (concentration above eutectic): cooling precipitates solid **salt crystals**, which raise the crystallization temperature back toward $0{}^\circ\text{C}$ and plug valves, strainers, and chiller tubes! Never over-concentrate a brine past its eutectic point *(Arora Ch. 4, pp. 208-209)*.

### 6.2 Calcium chloride ($\text{CaCl}_2$) vs. sodium chloride ($\text{NaCl}$) brines

| Property | $\text{CaCl}_2$ Brine | $\text{NaCl}$ Brine |
|---|---|---|
| **Eutectic concentration** | **$29.9\text{ wt\%}$** ($29.87\%$) | **$23.3\text{ wt\%}$**[^nacl-eutectic] |
| **Eutectic temperature** | **$-55.0{}^\circ\text{C}$** | **$-21.1{}^\circ\text{C}$**[^nacl-eutectic] |
| **Practical operating floor** | Down to $\approx -40{}^\circ\text{C}$ | Down to $\approx -18{}^\circ\text{C}$ |
| **Food-contact suitability** | **No** (bitter taste, toxic in direct contact) | **Yes** (direct fish/meat brine-spray freezing, dairy) |
| **Corrosivity & pH control** | Corrosive to steel/galvanized iron; keep **pH 7.0-8.5** | Corrosive; keep **pH 7.0-8.5**, minimize air contact |
| **Corrosion inhibitor** | Sodium dichromate ($\approx 2\text{ kg/m}^3$ brine); caustic soda if $\text{pH} < 7$ *(Arora p. 210)* | Sodium dichromate or nitrite/molybdate inhibitors |

**Tabulated brine properties (Arora Tables 4.27 and 4.28, p. 209; NaCl eutectic corrected per ASHRAE Fundamentals):**

| Salt Weight % | $\text{CaCl}_2$ Freeze (${}^\circ\text{C}$) | $\text{CaCl}_2$ SG ($15{}^\circ\text{C}$) | $\text{CaCl}_2$ $c_p$ ($\text{kJ/(kg}\cdot\text{K)}$) | $\text{NaCl}$ Freeze (${}^\circ\text{C}$) | $\text{NaCl}$ SG ($15{}^\circ\text{C}$) | $\text{NaCl}$ $c_p$ ($\text{kJ/(kg}\cdot\text{K)}$) |
|---|---|---|---|---|---|---|
| $0\%$ (water) | $0.0$ | $1.000$ | $4.187$ | $0.0$ | $1.000$ | $4.187$ |
| $5\%$ | $-1.8$ | $1.044$ | $3.869$ | $-2.9$ | $1.035$ | $3.930$ |
| $10\%$ | $-5.4$ | $1.087$ | $3.580$ | $-6.6$ | $1.072$ | $3.720$ |
| $15\%$ | $-10.3$ | $1.133$ | $3.320$ | $-10.9$ | $1.111$ | $3.550$ |
| $20\%$ | $-18.0$ | $1.182$ | $3.086$ | $-16.5$ | $1.150$ | $3.400$ |
| $23.3\%$ (NaCl eut.) | - | - | - | **$-21.1$** | $1.178$ | $3.310$ |
| $25\%$ | $-28.3$ | $1.233$ | $2.880$ | $-8.8$ (salt out) | $1.191$ | $3.290$ |
| $29.87\%$ ($\text{CaCl}_2$ eut.) | **$-55.0$** | $1.290$ | $2.740$ | - | - | - |

> [!tip] Quick fact
> **The brine concentration trade-off:** Raising salt concentration lowers the freezing point, but **reduces specific heat $c_p$** and **increases density and viscosity**, which demands higher mass flow rate and pumping power for the same cooling load. Always use the **lowest concentration** that gives a safe freeze margin ($5\text{-}8{}^\circ\text{C}$ below the minimum evaporator temperature).

### 6.3 Inhibited glycols (ethylene glycol vs. propylene glycol)

Where salt corrosion is unacceptable (modern HVAC chillers, breweries, pharmaceutical plants, and supermarket secondary loops), engineers use aqueous **inhibited glycols** *(Arora Ch. 4, Sec. 4.26.2, p. 210; ASHRAE Handbook: Fundamentals)*:

- **Ethylene glycol ($\text{C}_2\text{H}_6\text{O}_2$):** Lower freezing point at equal concentration (e.g., $-37{}^\circ\text{C}$ at $50\text{ wt\%}$), lower viscosity, and better heat transfer than propylene glycol (pure SG $= 1.1155$, $c_p \approx 2.35\text{ kJ/(kg}\cdot\text{K)}$ at $15{}^\circ\text{C}$)[^glycol-cp]. Because ethylene glycol is **toxic**, it is restricted to industrial HVAC and non-food process loops.
- **Propylene glycol ($\text{C}_3\text{H}_8\text{O}_2$):** Food-grade (**GRAS / non-toxic**), making it standard for food processing, beverage chilling, and potable-water-adjacent coils (pure SG $= 1.0381$, $c_p \approx 2.48\text{ kJ/(kg}\cdot\text{K)}$ at $15{}^\circ\text{C}$)[^glycol-cp]. It has higher viscosity at low temperatures, which increases pump power.

![[ref-prop-06-brine-eutectic-phase-diagram.webp|480]]
*Fig. 6. (a) Freezing-point depression curves and eutectic points for $\text{CaCl}_2$ ($29.9\text{ wt\%}, -55.0{}^\circ\text{C}$) and $\text{NaCl}$ ($23.3\text{ wt\%}, -21.1{}^\circ\text{C}$); (b) decline in specific heat $c_p$ and rise in specific gravity as salt concentration increases (Arora Tables 4.27-4.28, p. 209; ASHRAE Fundamentals).*

> [!example] Worked Example 4. Brine Selection and Flow Rate for a 50 TR Industrial Chiller
> A $50\text{ TR}$ ammonia chiller cools a $\text{CaCl}_2$ brine loop from $-6{}^\circ\text{C}$ to $-10{}^\circ\text{C}$ while the ammonia evaporates at $-15{}^\circ\text{C}$.
> **(a)** Select a safe $\text{CaCl}_2$ concentration from Arora Table 4.27 providing at least a $5{}^\circ\text{C}$ freeze margin below the evaporator temperature.
> **(b)** Compute the required brine mass flow rate ($\text{kg/s}$) and volumetric flow rate ($\text{L/s}$ and $\text{m}^3/\text{h}$), and compare both with chilled water carrying the same load over the same $4\text{ K}$ temperature range.
>
> **Basis.** $1\text{ TR} = 3.516\text{ kW}$, so $\dot{Q} = 50 \times 3.516 = 175.80\text{ kW}$. Temperature drop $\Delta T = (-6) - (-10) = 4.0\text{ K}$. Properties from Arora Table 4.27 (p. 209).
>
> **Part (a): Concentration selection.**
> Required crystallization temperature: $T_{\text{freeze}} \le -15{}^\circ\text{C} - 5{}^\circ\text{C} = -20{}^\circ\text{C}$.
> From Arora Table 4.27:
> - $20\text{ wt\%}$ $\text{CaCl}_2$: $T_{\text{freeze}} = -18.0{}^\circ\text{C}$ (only $3{}^\circ\text{C}$ margin; fails the $5{}^\circ\text{C}$ requirement).
> - **$25\text{ wt\%}$ $\text{CaCl}_2$**: $T_{\text{freeze}} = -28.3{}^\circ\text{C}$ ($13.3{}^\circ\text{C}$ margin; safe). Properties: $\text{SG} = 1.233$ ($\rho = 1233\text{ kg/m}^3$), $c_p = 2.880\text{ kJ/(kg}\cdot\text{K)}$.
>
> **Part (b): Mass and volumetric flow rates.**
> $$\dot{m}_{\text{brine}} = \frac{\dot{Q}}{c_p \Delta T} = \frac{175.80\text{ kJ/s}}{(2.880\text{ kJ/(kg}\cdot\text{K)})(4.0\text{ K})} = 15.26\text{ kg/s}$$
> $$\dot{V}_{\text{brine}} = \frac{\dot{m}_{\text{brine}}}{\rho} = \frac{15.260\text{ kg/s}}{1233\text{ kg/m}^3} = 0.01238\text{ m}^3/\text{s} = 12.38\text{ L/s} = 44.56\text{ m}^3/\text{h}$$
>
> **Comparison with chilled water ($c_p = 4.1868\text{ kJ/(kg}\cdot\text{K)}$, $\rho = 1000\text{ kg/m}^3$):**
> $$\dot{m}_{\text{water}} = \frac{175.80}{(4.1868)(4.0)} = 10.50\text{ kg/s}, \qquad \dot{V}_{\text{water}} = 10.50\text{ L/s}$$
> $$\frac{\dot{m}_{\text{brine}}}{\dot{m}_{\text{water}}} = \frac{15.26}{10.50} = 1.454\text{ (+45.4\%)}, \qquad \frac{\dot{V}_{\text{brine}}}{\dot{V}_{\text{water}}} = \frac{12.38}{10.50} = 1.179\text{ (+17.9\%)}$$
>
> > [!success] Answer
> > **(a)** Select **$25\text{ wt\%}$ $\text{CaCl}_2$** ($T_{\text{freeze}} = -28.3{}^\circ\text{C}$).
> > **(b)** $\dot{m}_{\text{brine}} = \mathbf{15.26\text{ kg/s}}$, $\dot{V}_{\text{brine}} = \mathbf{12.38\text{ L/s}}$ ($\mathbf{44.56\text{ m}^3/\text{h}}$). That is **$45.4\%$ more mass flow** and **$17.9\%$ more volumetric flow** than water for the same cooling load.

## 7. Environmental Impact Metrics and International Phase-Out Protocols

Even a refrigerant that is non-toxic, non-flammable, and thermodynamically efficient can be banned if its leaks damage the stratosphere or warm the climate. In 1974, Molina and Rowland showed that chemically stable CFCs diffuse upward into the stratosphere over decades, where ultraviolet (UV) radiation cleaves a free chlorine radical that destroys ozone ($\text{O}_3$) in a catalytic chain reaction *(Arora Ch. 4, Sec. 4.10, p. 154)*:

$$\text{CCl}_2\text{F}_2 \xrightarrow{h\nu\text{ (UV)}} \text{CClF}_2 + \text{Cl}\cdot$$
$$\text{Cl}\cdot + \text{O}_3 \longrightarrow \text{ClO}\cdot + \text{O}_2$$
$$\text{ClO}\cdot + \text{O} \longrightarrow \text{Cl}\cdot + \text{O}_2$$

Because the chlorine radical regenerates at the end of the cycle, **a single chlorine atom can destroy roughly $100{,}000$ ozone molecules** before being removed from the stratosphere *(Arora Ch. 4, p. 154)*.

### 7.1 Environmental metrics: ODP, GWP, and TEWI

> [!info] Ozone Depletion Potential (ODP)
> **ODP** measures the relative amount of stratospheric ozone degradation caused by a unit mass of a substance compared with **R-11 ($\text{ODP} = 1.0$)**.
>
> CFCs have $\text{ODP} \approx 0.6\text{-}1.0$; HCFCs have $\text{ODP} \approx 0.02\text{-}0.055$ (R-22 has $\text{ODP} = 0.055$, roughly $1/20$ of R-11); chlorine-free HFCs, HFOs, hydrocarbons, and natural refrigerants have $\text{ODP} = 0$.
>
> *(Arora Ch. 4, Sec. 4.10-4.11, pp. 153-154; UNEP Ozone Secretariat)*

> [!info] Global Warming Potential (GWP)
> **GWP** measures how much infrared heat a unit mass of gas traps in the atmosphere over a specified time horizon (standard **100-year horizon**, $\text{GWP}_{100}$) relative to **carbon dioxide ($\text{CO}_2$, $\text{GWP} = 1$)**.
>
> Regulatory treaties (including the Kigali Amendment) reference IPCC Fourth Assessment Report (**AR4**) 100-year GWP values; newer engineering tables also report IPCC AR5/AR6 values.

> [!info] Total Equivalent Warming Impact (TEWI)
> **TEWI** combines a refrigeration system's **direct** emissions (refrigerant leaks over service life plus unrecovered charge at disposal) and **indirect** emissions (fossil-fuel $\text{CO}_2$ released to generate the electricity driving the compressor):
> $$\text{TEWI} = \underbrace{\text{GWP}\cdot m \cdot L \cdot n + \text{GWP}\cdot m \cdot (1 - \alpha_{\text{rec}})}_{\text{Direct emissions (kg CO}_2\text{e)}} + \underbrace{E_{\text{annual}} \cdot \beta \cdot n}_{\text{Indirect emissions (kg CO}_2\text{e)}}$$
> where $m$ is charge mass ($\text{kg}$), $L$ is annual leakage fraction, $n$ is system lifetime ($\text{yr}$), $\alpha_{\text{rec}}$ is end-of-life recovery fraction, $E_{\text{annual}}$ is annual electrical energy ($\text{kWh/yr}$), and $\beta$ is the grid emission factor ($\text{kg CO}_2/\text{kWh}$).

### 7.2 International treaties and the Philippine compliance timeline

Three international agreements govern refrigerant phase-outs and phase-downs *(Arora Ch. 4, Sec. 4.10, p. 153; UNEP Ozone Secretariat)*:

1. **Montreal Protocol (signed 1987, effective 1989):** Targets **ozone-depleting substances (CFCs, halons, HCFCs)**.
   - **CFCs (R-11, R-12, R-502):** Phased out in developed (Article 2) countries by **1996** and in developing (Article 5, including the **Philippines**) countries by **2010** (Arora p. 153 notes the year-2000 milestone for major CFC transitions).
   - **HCFCs (R-22, R-123):** For Article 5 countries (Philippines, implemented via DENR-EMB): freeze in **2013**, 10% cut in **2015**, 35% cut in **2020**, **67.5% cut in 2025**, **97.5% cut in 2030**, and complete phase-out (100% cut, eliminating the 2.5% servicing tail) in **2040**.
2. **Kyoto Protocol (signed 1997, effective 2005):** First binding climate treaty classifying **HFCs** among the six regulated greenhouse gases (alongside $\text{CO}_2$, $\text{CH}_4$, $\text{N}_2\text{O}$, PFCs, and $\text{SF}_6$).
3. **Kigali Amendment to the Montreal Protocol (signed 2016, effective 2019):** Phases **down** (cuts by 80-85% in $\text{CO}_2$-equivalent consumption, rather than zeroing out) high-GWP **HFCs**. The **Philippines ratified the Kigali Amendment in November 2022** as an **Article 5, Group 1** country:
   - **Baseline:** 2020-2022 average HFC consumption + 65% of HCFC baseline.
   - **Freeze:** **2024** (100% of baseline).
   - **Step-downs:** **10% cut in 2029**, **30% cut in 2035**, **50% cut in 2040**, and **80% cut in 2045** (20% remaining).

> [!tip] Quick fact
> **Treaty memory hook:** **Montreal (1987)** = Ozone / ODP (phases **out** CFCs and HCFCs); **Kyoto (1997)** = Greenhouse gases (lists HFCs); **Kigali (2016)** = HFC climate amendment to Montreal (phases **down** high-GWP HFCs by 80-85%, Philippine freeze **2024**, 80% cut by **2045**).

### 7.3 Four generations of refrigerants and retrofit substitution map

| Legacy Refrigerant | Typical Application | Transitional (Gen 3, High GWP) | Low-GWP / Gen 4 Alternative | Safety & Lubricant Shift |
|---|---|---|---|---|
| **R-11** (CFC, A1) | Low-P centrifugal chillers | R-123 (HCFC, B1) | **R-1233zd(E)** (HFO, A1), R-514A (B1) | Low-P centrifugal; check elastomers & POE |
| **R-12** (CFC, A1) | Domestic fridges, auto AC | R-134a (HFC, A1) | **R-600a** (A3, fridges), **R-1234yf** (A2L, auto AC), R-513A (A1) | MO $\to$ POE (R-134a) / PAG (auto) / MO (R-600a) |
| **R-22** (HCFC, A1) | Split AC, commercial chillers | R-410A (A1), R-407C (A1) | **R-32** (A2L, GWP 675), **R-454B** (A2L, GWP 466), **R-290** (A3) | MO/AB $\to$ POE; R-410A/R-32 run at $\approx 1.6\times$ R-22 pressure |
| **R-502** (CFC, A1) | Low-T supermarket freezers | R-404A (A1), R-507A (A1) | **R-744** ($\text{CO}_2$, A1), **R-448A / R-449A** (A1, GWP $\approx 1390$), **R-717** (B2L) | MO $\to$ POE (HFC/HFO blends) |

![[ref-prop-07-odp-gwp-kigali-timeline.webp|480]]
*Fig. 7. (a) 100-year GWP (IPCC AR4, log scale) across Generations 2, 3, and 4 refrigerants; (b) Montreal Protocol HCFC phase-out and Kigali Amendment HFC phase-down schedules for Article 5 Group 1 countries including the Philippines (UNEP Ozone Secretariat; IPCC AR4).*

> [!example] Worked Example 5. Lifetime TEWI Comparison: R-410A vs. R-32 Commercial Chiller
> A $100\text{ kW}$ cooling-capacity commercial chiller in the Philippines runs $3{,}000\text{ h/yr}$ for a $15\text{-year}$ service life on a power grid with emission factor $\beta = 0.70\text{ kg CO}_2/\text{kWh}$. Assume an annual leakage rate $L = 5\%/\text{yr}$ and an end-of-life recovery efficiency $\alpha_{\text{rec}} = 75\%$. Compare the direct, indirect, and total TEWI of:
> - **Option A (R-410A):** $\text{GWP} = 2{,}088$, charge $m = 25\text{ kg}$, seasonal $\text{COP} = 3.5$.
> - **Option B (R-32):** $\text{GWP} = 675$, charge $m = 18\text{ kg}$, seasonal $\text{COP} = 3.8$.
>
> **Basis.** Standard TEWI equation with IPCC AR4 $\text{GWP}_{100}$ values; $E_{\text{annual}} = (\dot{Q}_{\text{cool}} / \text{COP}) \times \text{hours/yr}$.
>
> **1. Option A (R-410A):**
> $$\text{Direct}_{\text{leak}} = (2088)(0.05)(25\text{ kg})(15\text{ yr}) = 39{,}150\text{ kg CO}_2\text{e}$$
> $$\text{Direct}_{\text{EOL}} = (2088)(25\text{ kg})(1 - 0.75) = 13{,}050\text{ kg CO}_2\text{e}$$
> $$\text{Direct}_{\text{total}} = 39{,}150 + 13{,}050 = 52{,}200\text{ kg CO}_2\text{e}$$
> $$E_{\text{annual}} = \frac{100\text{ kW}}{3.5} \times 3{,}000\text{ h/yr} = 85{,}714.3\text{ kWh/yr}$$
> $$\text{Indirect} = (85{,}714.3\text{ kWh/yr})(0.70\text{ kg CO}_2/\text{kWh})(15\text{ yr}) = 900{,}000\text{ kg CO}_2\text{e}$$
> $$\text{TEWI}_{\text{R-410A}} = 52{,}200 + 900{,}000 = 952{,}200\text{ kg CO}_2\text{e} = 952.2\text{ t CO}_2\text{e}$$
>
> **2. Option B (R-32):**
> $$\text{Direct}_{\text{leak}} = (675)(0.05)(18\text{ kg})(15\text{ yr}) = 9{,}112.5\text{ kg CO}_2\text{e}$$
> $$\text{Direct}_{\text{EOL}} = (675)(18\text{ kg})(1 - 0.75) = 3{,}037.5\text{ kg CO}_2\text{e}$$
> $$\text{Direct}_{\text{total}} = 9{,}112.5 + 3{,}037.5 = 12{,}150\text{ kg CO}_2\text{e}$$
> $$E_{\text{annual}} = \frac{100\text{ kW}}{3.8} \times 3{,}000\text{ h/yr} = 78{,}947.4\text{ kWh/yr}$$
> $$\text{Indirect} = (78{,}947.4\text{ kWh/yr})(0.70\text{ kg CO}_2/\text{kWh})(15\text{ yr}) = 828{,}947\text{ kg CO}_2\text{e}$$
> $$\text{TEWI}_{\text{R-32}} = 12{,}150 + 828{,}947 = 841{,}097\text{ kg CO}_2\text{e} = 841.1\text{ t CO}_2\text{e}$$
>
> **Engineering interpretation:** Switching from R-410A to R-32 cuts direct refrigerant emissions by **$76.7\%$** ($52.2 \to 12.15\text{ t CO}_2\text{e}$), while the modest COP gain ($3.5 \to 3.8$) saves **$71.1\text{ t CO}_2\text{e}$** in indirect electricity emissions, nearly twice the direct savings. Indirect energy use dominates ($94.5\%$ for R-410A, $98.6\%$ for R-32).
>
> > [!success] Answer
> > **R-410A:** $\text{TEWI} = \mathbf{952.2\text{ t CO}_2\text{e}}$ ($5.5\%$ direct, $94.5\%$ indirect).
> > **R-32:** $\text{TEWI} = \mathbf{841.1\text{ t CO}_2\text{e}}$ ($1.4\%$ direct, $98.6\%$ indirect), a net reduction of **$111.1\text{ t CO}_2\text{e}$** ($-11.7\%$) over 15 years.

## 8. Self-checks

> [!question]- 1. Decode the chemical formula and family of R-123 and R-1234ze(E) using the 90-rule.
> > [!success]- Answer
> > - **R-123** (saturated): $123 + 90 = 213 \implies m = 2, n = 1, p = 3$; $q = 2(2)+2-1-3 = 2 \implies \text{C}_2\text{HCl}_2\text{F}_3$ ($\text{CHCl}_2\text{CF}_3$), an **HCFC**.
> > - **R-1234ze(E)** (1000-series unsaturated): strip leading `1`, $234 + 90 = 324 \implies m = 3, n = 2, p = 4$; $q = 2(3)-2-4 = 0 \implies \text{C}_3\text{H}_2\text{F}_4$ ($\text{CHF}=\text{CHCF}_3$, *trans* isomer), an **HFO**.

> [!question]- 2. Why is R-717 (ammonia) rarely used in hermetic compressors or comfort air-conditioning coils inside occupied buildings?
> > [!success]- Answer
> > Two independent reasons: (1) ammonia attacks copper and copper alloys when trace moisture is present, destroying standard copper motor windings inside hermetic compressors; (2) ammonia is ASHRAE safety class **B2L** (higher toxicity, mildly flammable), which bars direct-expansion ammonia coils inside occupied human comfort spaces.

> [!question]- 3. A technician charges a split-type AC system with R-407C from the vapor port of an upright cylinder. What goes wrong?
> > [!success]- Answer
> > R-407C is a wide-glide **400-series zeotropic blend** ($\Delta T_{\text{glide}} \approx 7\text{ K}$). Drawing vapor pulls out the more volatile R-32 preferentially and leaves the remaining blend off-composition (**fractionation**). Zeotropic 400-series blends must always be charged in the **liquid phase**.

> [!question]- 4. Why does a $300\text{ TR}$ building chiller using R-123 employ a centrifugal compressor, whereas a $300\text{ TR}$ R-717 plant uses screw or reciprocating compressors?
> > [!success]- Answer
> > R-123 has a high NBP ($+27.8{}^\circ\text{C}$), producing low evaporator pressure and a very large suction vapor volume per ton ($79.3\text{ m}^3/(\text{h}\cdot\text{TR})$), which fits wide centrifugal impeller passages. R-717 has a low NBP ($-33.3{}^\circ\text{C}$) and compact suction volume ($6.12\text{ m}^3/(\text{h}\cdot\text{TR})$), suited to positive-displacement screw or reciprocating compressors.

> [!question]- 5. A brine plant operator notices the $\text{NaCl}$ brine freezing point is $-16.5{}^\circ\text{C}$ at $20\text{ wt\%}$ and decides to dump extra salt to reach $25\text{ wt\%}$ hoping to get $-25{}^\circ\text{C}$. What actually happens?
> > [!success]- Answer
> > The eutectic point of $\text{NaCl}$ brine is **$23.3\text{ wt\%}$ at $-21.1{}^\circ\text{C}$**. Pushing concentration to $25\text{ wt\%}$ crosses into the **hypereutectic** region, where the crystallization temperature actually **rises** to $-8.8{}^\circ\text{C}$ and solid salt precipitates out, which can clog tubes and valves. For temperatures below $-18{}^\circ\text{C}$, switch to $\text{CaCl}_2$ brine.

> [!question]- 6. Which leak-detection test gives a bluish-green flame, which produces white fumes, and why does the first fail on R-134a?
> > [!success]- Answer
> > A **halide torch** turns from light blue to **bluish-green** for chlorinated halocarbons (CFCs/HCFCs); a **burning sulfur candle** forms **white fumes** of ammonium sulfite for ammonia (R-717). The halide torch relies on chlorine reacting with the heated copper reactor plate, so chlorine-free HFCs like R-134a do not trigger a reliable color change.

> [!question]- 7. Why does R-744 ($\text{CO}_2$) operate on a transcritical cycle in Philippine ambient temperatures, whereas R-134a and R-717 remain subcritical?
> > [!success]- Answer
> > The critical temperature of $\text{CO}_2$ is only **$31.1{}^\circ\text{C}$**, which is below typical tropical Philippine outdoor air and condenser-water temperatures ($32\text{-}40{}^\circ\text{C}$). Heat rejection therefore occurs above the critical pressure ($73.7\text{ bar}$) in a **gas cooler** without condensation, whereas R-134a ($T_c = 101.1{}^\circ\text{C}$) and R-717 ($T_c = 133.0{}^\circ\text{C}$) condense subcritically well below their critical points.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: ASHRAE 34 Formula $\leftrightarrow$ R-Number Decoding

- **Spot it:** Given an R-number (`R-22`, `R-134a`, `R-290`, `R-1234yf`, `R-717`) and asked for its chemical formula or family, or given a chemical formula and asked for the R-number.
- **3-Minute Steps:**
  1. Check the series first: `700s` $\to M = \text{code} - 700$; `600s` $\to$ memorize R-600 (n-butane), R-600a (isobutane); `400s` $\to$ zeotropic blend; `500s` $\to$ azeotropic blend.
  2. For `000-299`: add $90$ to get $[m][n][p]$ (C, H, F), then compute $q = (2m + 2) - n - p$ for Cl.
  3. For `1000s`: drop the leading `1`, add $90$ to get $[m][n][p]$, then compute $q = 2m - n - p$ for Cl.
  4. If `B#` appears, replace that many Cl atoms with Br.
- **Traps & conventions:** Never apply the 90-rule to 400-, 500-, 600-, or 700-series codes. Check if $q = 0$ and $p > 0$ (HFC/HFO, zero ODP) versus $q > 0, n = 0$ (CFC, high ODP) versus $q > 0, n > 0$ (HCFC, low ODP).
- **Sanity check:** Every carbon atom must have 4 total bonds: $n + p + q + \text{Br} = 2m + 2$ (saturated) or $2m$ (one double bond or ring).

### Pattern 2: Refrigerant Selection and Compressor Matching

- **Spot it:** Asked to pick a compressor type (centrifugal vs. reciprocating/scroll/screw) or compute suction volume per ton $\dot{V}/\text{TR}$ from $q_0$ and $v_1$.
- **3-Minute Steps:**
  1. Convert capacity to kW using $1\text{ TR} = 3.516\text{ kW}$ (or $3.517\text{ kW}$).
  2. Compute $\dot{m} = \dot{Q}_L / q_0$ ($\text{kg/s}$) and $\dot{V} = \dot{m} v_1$ ($\text{m}^3/\text{s}$), then multiply by $3600 / \text{TR}$ for $\text{m}^3/(\text{h}\cdot\text{TR})$.
  3. Match NBP to compressor: high NBP ($> 0{}^\circ\text{C}$, $\dot{V}/\text{TR} > 30$) $\to$ **centrifugal**; low NBP ($< -25{}^\circ\text{C}$, $\dot{V}/\text{TR} < 12$) $\to$ **reciprocating, scroll, or screw**.
- **Traps & conventions:** Do not assume high latent heat $h_{fg}$ alone means a tiny compressor; always divide $q_0$ by suction specific volume $v_1$ to check $\text{VRC} = q_0 / v_1$.
- **Sanity check:** For standard cycle ($-15{}^\circ\text{C} / 30{}^\circ\text{C}$), R-410A $\approx 4.1$, R-717 $\approx 6.1$, R-22 $\approx 6.7$, R-134a $\approx 10.9$, R-123 $\approx 79.3\text{ m}^3/(\text{h}\cdot\text{TR})$.

### Pattern 3: Safety Group, Compatibility, Lubricant, and Leak-Detection MCQs

- **Spot it:** Conceptual questions on A1/A2L/A3/B1/B2L, copper corrosion, POE vs. mineral oil, halide torch, or sulfur candle.
- **3-Minute Steps:**
  1. Toxicity boundary: $\text{OEL} \ge 400\text{ ppm} \to$ **A**; $< 400\text{ ppm} \to$ **B**.
  2. Flammability: 1 = none, 2L = $v_b \le 10\text{ cm/s}$ (R-32, R-1234yf, R-717), 2 = lower, 3 = higher (R-290, R-600a).
  3. Oil: CFC/HC $\to$ MO; HCFC (R-22) $\to$ MO or AB; HFC/HFO $\to$ **POE** (stationary) or **PAG** (automotive).
- **Traps & conventions:** R-717 is B2L in current ASHRAE 34 (B2 in pre-2010 texts). R-123 is B1 (not A1).
- **Sanity check:** If the fluid is ammonia, immediately recall: **steel pipes, B2L, sulfur candle white fumes, oil separator at discharge, water absorbs leaks**.

### Pattern 4: Brine Concentration and Sensible Load Sizing

- **Spot it:** Ice plant or cold-storage brine chiller given TR load, brine inlet/outlet temperatures, and salt properties ($\text{CaCl}_2$ or $\text{NaCl}$).
- **3-Minute Steps:**
  1. Check required freeze point: $T_{\text{freeze}} \le T_{\text{evap}} - 5{}^\circ\text{C}$. If $T_{\text{evap}} < -16{}^\circ\text{C}$, $\text{NaCl}$ cannot meet the margin; use $\text{CaCl}_2$.
  2. Read $c_p$ and SG at the selected concentration (never exceed eutectic: $23.3\%$ for $\text{NaCl}$, $29.9\%$ for $\text{CaCl}_2$).
  3. Compute $\dot{m} = \dot{Q} / (c_p \Delta T)$ and $\dot{V} = \dot{m} / (\text{SG} \times 1000)$.
- **Traps & conventions:** Do not use water's $c_p = 4.187\text{ kJ/(kg}\cdot\text{K)}$ for brine! Brine $c_p$ is $20\text{-}35\%$ lower, so $\dot{m}$ is much higher.
- **Sanity check:** Brine mass flow rate is always **larger** than chilled-water mass flow rate for the same TR and $\Delta T$.

### Pattern 5: ODP, GWP, TEWI, and Protocol Dates

- **Spot it:** Questions on Montreal vs. Kyoto vs. Kigali, ODP/GWP baselines, or lifetime $\text{CO}_2\text{e}$ emissions.
- **3-Minute Steps:**
  1. Baselines: $\text{ODP} = 1.0$ for **R-11**; $\text{GWP} = 1.0$ for **$\text{CO}_2$ (R-744)**.
  2. For TEWI: compute $\text{Direct} = \text{GWP}\cdot m [L n + (1 - \alpha_{\text{rec}})]$ and $\text{Indirect} = (\dot{Q}/\text{COP}) \cdot (\text{h/yr}) \cdot \beta \cdot n$, then sum.
- **Traps & conventions:** Keep $L$ and $\alpha_{\text{rec}}$ as decimals (e.g., $5\% = 0.05$, $75\% = 0.75$). Express final TEWI in $\text{kg CO}_2\text{e}$ or metric tons ($\div 1000$).
- **Sanity check:** For continuously running commercial chillers, indirect electrical emissions normally account for $75\text{-}98\%$ of total TEWI.

## Appendix A. Formula sheet

| Quantity | Formula | Symbols & Units |
|---|---|---|
| Saturated alkane valence balance | $n + p + q = 2m + 2$ | $m$ = C, $n$ = H, $p$ = F, $q$ = Cl atoms |
| Mono-unsaturated / cyclic balance | $n + p + q = 2m$ | Applies to 1000-series (HFOs/alkenes) and cyclic `C`-series |
| ASHRAE 34 forward code | $\text{R-}(m-1)(n+1)(p)$ | Drop leading 0 if $m=1$; prefix `1` for 1 double bond |
| ASHRAE 34 reverse (90-rule) | $\text{R-code} + 90 = [m][n][p]$ | Valid for 000-300 series (and last 3 digits of 1000s) |
| Inorganic 700-series code | $\text{R-}(700 + M)$ | $M$ = rounded molecular mass ($\text{kg/kmol}$) |
| Clausius-Clapeyron vapor pressure | $\ln\left(\frac{P_2}{P_1}\right) = \frac{h_{fg}}{R}\left(\frac{1}{T_1} - \frac{1}{T_2}\right)$ | $P$ in bar/kPa, $T$ in K, $R = \bar{R}/M$ in $\text{kJ/(kg}\cdot\text{K)}$ |
| Trouton number | $q_{\text{Trouton}} = \dfrac{M(h_{fg})_s}{T_s}$ | $T_s$ = NBP in K, $(h_{fg})_s$ in $\text{kJ/kg}$ |
| Volumetric refrigerating capacity | $\text{VRC} = \dfrac{q_0}{v_1}$ | $q_0$ in $\text{kJ/kg}$, $v_1$ in $\text{m}^3/\text{kg}$, $\text{VRC}$ in $\text{kJ/m}^3$ |
| Suction volume flow per ton | $\dfrac{\dot{V}}{\text{TR}} = \dfrac{3.516 \times 3600 \times v_1}{q_0} = \dfrac{12{,}657.6}{\text{VRC}}$ | $\text{m}^3/(\text{h}\cdot\text{TR})$ ($1\text{ TR} = 3.516\text{ kW}$) |
| Blend mole fraction & effective $M$ | $y_i = \dfrac{w_i/M_i}{\sum(w_j/M_j)}, \quad M_{\text{eff}} = \dfrac{1}{\sum(w_j/M_j)}$ | $w_i$ = mass fraction, $M_i$ in $\text{kg/kmol}$ |
| Temperature glide | $\Delta T_{\text{glide}} = t_D - t_B$ | $t_D$ = dew temp, $t_B$ = bubble temp at constant $P$ (${}^\circ\text{C}$ or K) |
| Secondary brine sensible load | $\dot{Q} = \dot{m} c_p \Delta T = \rho \dot{V} c_p \Delta T$ | $\dot{Q}$ in kW, $\dot{m}$ in $\text{kg/s}$, $c_p$ in $\text{kJ/(kg}\cdot\text{K)}$, $\rho = 1000\cdot\text{SG}$ |
| Total Equivalent Warming Impact | $\text{TEWI} = \text{GWP}\cdot m[Ln + (1-\alpha_{\text{rec}})] + E_{\text{annual}}\beta n$ | $\text{kg CO}_2\text{e}$; $L, \alpha_{\text{rec}}$ dimensionless, $\beta$ in $\text{kg CO}_2/\text{kWh}$ |

## Appendix B. Board traps

1. **Applying the 90-rule to 400-, 500-, 600-, or 700-series codes:** Adding 90 to R-410A or R-600a gives nonsense. The 90-rule applies only to pure 000-300 halocarbons/hydrocarbons and the last three digits of 1000-series unsaturated compounds.
2. **Confusing lowercase and uppercase suffixes:** Lowercase (`R-134a`, `R-600a`) marks a **molecular isomer**; uppercase (`R-407C`, `R-410A`) marks a **blend mass-composition variant**.
3. **Forgetting the unsaturated valence formula for HFOs:** For R-1234yf, using $2m+2 = 8$ instead of $2m = 6$ invents 2 phantom chlorine atoms. Always use $q = 2m - n - p$ whenever a leading `1` appears in the thousands place.
4. **Assuming ammonia is A2 or B1:** Ammonia (R-717) is **B2L** in current ASHRAE Standard 34 (formerly **B2** in pre-2010 texts). It is never Class A and never Class 1.
5. **Using copper tubing or hermetic copper motors with ammonia:** Ammonia attacks copper and brass in the presence of moisture; steel or iron is mandatory.
6. **Charging a 400-series blend in the vapor phase:** Vapor charging causes fractionation and ruins the blend composition; always charge 400-series zeotropes as liquid.
7. **Using mineral oil with HFCs (R-134a, R-410A, R-404A):** HFCs are immiscible with mineral oil, which traps oil in the evaporator and starves the compressor. Use **POE** (stationary) or **PAG** (automotive).
8. **Using a halide torch to hunt R-134a leaks:** Halide torches detect chlorine; chlorine-free HFCs and HFOs require an electronic detector, UV dye, or soap bubbles.
9. **Over-concentrating brine past the eutectic point:** Adding salt beyond $23.3\text{ wt\%}$ ($\text{NaCl}$) or $29.9\text{ wt\%}$ ($\text{CaCl}_2$) **raises** the freezing temperature and precipitates solid salt crystals into pipes and valves.
10. **Using water's $c_p = 4.187\text{ kJ/(kg}\cdot\text{K)}$ in brine problems:** Brine specific heat drops sharply with salt concentration ($2.88\text{ kJ/(kg}\cdot\text{K)}$ for $25\%$ $\text{CaCl}_2$); substituting water's $c_p$ underestimates brine flow rate by over $30\%$.
11. **Confusing ethylene glycol with propylene glycol in food plants:** Ethylene glycol is toxic and banned from direct/incidental food contact; **propylene glycol** is the food-grade choice.
12. **Mixing up ODP and GWP reference fluids or Montreal vs. Kigali:** ODP is referenced to **R-11 = 1.0**; GWP is referenced to **$\text{CO}_2 = 1.0$**. Montreal phases **out** ODS (CFCs/HCFCs); Kigali phases **down** high-GWP HFCs by 80-85%.

## Appendix C. Source index

### Text and standards mapping

| Source | Pages / Sections | Used in Reading Pack |
|---|---|---|
| C. P. Arora, *Refrigeration and Air Conditioning*, 3rd ed. (2009), Ch. 4 | Sec. 4.1-4.5 (pp. 128-135), Tables 4.1-4.2 | Sections 1, 2, Worked Example 1 |
| Arora 3rd ed., Ch. 4 | Sec. 4.6-4.7 (pp. 136-147), Tables 4.3-4.7 | Section 3.1-3.2, Worked Example 2 |
| Arora 3rd ed., Ch. 4 | Sec. 4.8-4.9 (pp. 147-153), Table 4.8 | Section 3.3, Section 4 |
| Arora 3rd ed., Ch. 4 | Sec. 4.10-4.16 (pp. 153-173), Tables 4.9-4.10 | Section 7 |
| Arora 3rd ed., Ch. 4 | Sec. 4.17-4.23 (pp. 174-195), Fig. 4.7 | Section 5, Worked Example 3 |
| Arora 3rd ed., Ch. 4 | Sec. 4.25-4.26 (pp. 207-210), Fig. 4.29, Tables 4.27-4.28 | Section 3.3, Section 6, Worked Example 4 |
| PIPE Reviewer Lesson Day 9 | Slides 4, 6, 8-19, 22 | Section 1 (primary refrigerant definition) |
| ASHRAE Standard 34 | Current edition (A1-B3, 2L class, 1000-series HFOs) | Sections 2, 4, 5 |
| ASHRAE Handbook: Fundamentals | Secondary coolants (NaCl eutectic, glycol $c_p$) | Section 6, Footnotes |
| UNEP Ozone Secretariat / IPCC AR4 | Montreal Protocol, Kigali Amendment (Art. 5 Group 1), $\text{GWP}_{100}$ | Section 7, Worked Example 5 |

### Figures in this pack

| Figure | File (`Images/`) | Data / Source Basis |
|---|---|---|
| Fig. 1 | `ref-prop-01-chemical-families-map.webp` | Halogenation trade-off triangle and primary/secondary loop architecture (Arora Ch. 4, Sec. 4.2, 4.10, 4.26; ASHRAE 34) |
| Fig. 2 | `ref-prop-02-ashrae34-series-chart.webp` | 90-rule decoding flowchart and ASHRAE Standard 34 series directory (Arora Sec. 4.2; ASHRAE 34) |
| Fig. 3 | `ref-prop-03-nbp-suction-volume.webp` | Clausius-Clapeyron saturation curves (Arora Table 4.4) and suction volume per ton vs. NBP (Arora Table 4.5) |
| Fig. 4 | `ref-prop-04-safety-matrix.webp` | ASHRAE Standard 34 two-by-four safety classification matrix with OEL/LFL/$v_b$ limits |
| Fig. 5 | `ref-prop-05-zeotropic-vs-azeotropic-txy.webp` | Zeotropic vs. minimum-boiling azeotropic $T$-$x$-$y$ phase diagrams (Arora Fig. 4.7 & Sec. 4.21) |
| Fig. 6 | `ref-prop-06-brine-eutectic-phase-diagram.webp` | $\text{CaCl}_2$ and $\text{NaCl}$ freezing curves, eutectic points, and $c_p$/SG trade-off (Arora Tables 4.27-4.28, corrected per ASHRAE Fundamentals) |
| Fig. 7 | `ref-prop-07-odp-gwp-kigali-timeline.webp` | $\text{GWP}_{100}$ (IPCC AR4) across refrigerant generations and Philippine Art. 5 Group 1 HCFC/HFC schedules (UNEP) |

[^r32-typo]: Arora Ch. 4, Sec. 4.11 (p. 154) prints `HFC R 32 (CH2Cl2), Difluoro methane`, which is a typographical error; $\text{CH}_2\text{Cl}_2$ is methylene chloride (R-30). Difluoromethane is $\text{CH}_2\text{F}_2$, as printed correctly in Arora Tables 4.1 and 4.3.
[^ratio-typo]: Arora Table 4.4 (p. 144) prints $P_k/P_0 = 2.545$ for R-134a and $1.53$ for R-152a. Computing directly from the tabulated pressures in the same row gives $10.167 / 3.500 = 2.905$ for R-134a and $9.092 / 3.149 = 2.887$ for R-152a; the corrected ratios are shown here.
[^nh3-disch]: Arora Table 4.6 (p. 146) prints an isentropic discharge temperature of $39{}^\circ\text{C}$ for ammonia at $t_k = 30{}^\circ\text{C}, t_0 = -15{}^\circ\text{C}$, which is a misprint (likely for $99{}^\circ\text{C}$). Exact ammonia table calculations give an isentropic discharge temperature near $98\text{-}99{}^\circ\text{C}$ because of ammonia's high $\gamma = 1.31$.
[^vstar-diff]: Computing $\dot{V}/\text{TR} = 3.516 \times 3600 \times v_1 / q_0$ directly from Arora Table 4.5's printed $q_0$ and $v_1$ gives $10.38\text{ m}^3/(\text{h}\cdot\text{TR})$ for R-134a and $5.87\text{ m}^3/(\text{h}\cdot\text{TR})$ for R-717, whereas Arora's final column prints $10.867$ and $6.124\text{ m}^3/(\text{h}\cdot\text{TR})$ (a $\approx 4\%$ difference from older property-table editions used when the column was originally tabulated).
[^r245fa-typo]: Arora Ch. 4, Sec. 4.11 (p. 155) prints `HFC R 245fa (C3H3F3)` and marks it `Flammable` in Table 4.9 (p. 156). Pentafluoropropane has five fluorine atoms ($\text{C}_3\text{H}_3\text{F}_5$, $\text{CHF}_2\text{CH}_2\text{CF}_3$) and is classified as **B1** (non-flammable, higher toxicity) by ASHRAE Standard 34.
[^blend-note]: Arora Ch. 4, Sec. 4.11 (p. 155) groups R-404A, R-407C, and R-507A together as "near azeotropic blends." More precisely, R-507A is an **azeotropic** blend (500-series, zero glide), R-404A is a **near-azeotropic** zeotropic blend (glide $\approx 0.7\text{ K}$), and R-407C is a **wide-glide zeotropic** blend (glide $\approx 5\text{-}7\text{ K}$).
[^nacl-eutectic]: Arora Table 4.28 (p. 209) places the `(Eutectic)` label on the `25.2% / 0°C` row, which is a misprint. Per ASHRAE Handbook: Fundamentals, the eutectic point of aqueous $\text{NaCl}$ brine is **$23.3\text{ wt\%}$ at $-21.1{}^\circ\text{C}$**; above $23.3\text{ wt\%}$, salt precipitates and the crystallization temperature rises toward $0{}^\circ\text{C}$.
[^glycol-cp]: Arora Sec. 4.26.2 (p. 210) prints specific heats of $9.82$ and $10.38\text{ kJ/(kg}\cdot\text{K)}$ at $15{}^\circ\text{C}$ for ethylene glycol and propylene glycol (values more than double liquid water), caused by multiplying $\text{kJ/(kg}\cdot\text{K)}$ by $4.1868$ a second time. Per ASHRAE Handbook: Fundamentals, pure specific heats at $15{}^\circ\text{C}$ are $\approx 2.35\text{ kJ/(kg}\cdot\text{K)}$ for ethylene glycol and $\approx 2.48\text{ kJ/(kg}\cdot\text{K)}$ for propylene glycol.
