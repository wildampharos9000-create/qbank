---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Materials Science and Engineering
topic: "Metals, alloys & steel classification"
drill: mat-ferrous-and-non-ferrous-alloys-aisi
board-subject: MD
tags:
  - materials-science-and-engineering
  - reviewer
  - ferrous-alloys
  - non-ferrous-alloys
---

# Ferrous and Non-Ferrous Alloys - AISI-SAE Steel Numbering, Cast Irons, and Tool Steels - Reviewer

> [!abstract] What this lesson asks for
> - Decode four- and five-digit AISI-SAE steel codes, prefix/suffix letters, and UNS equivalents.
> - Match alloying elements and impurities to eutectoid shifts, hardenability, hot shortness, and cold shortness.
> - Compute steel weldability ($\text{CE}_{\text{IIW}}$), Brinell-to-UTS, cast-iron $\text{CE}_{\text{cast}}$, HSS $\text{W}_{\text{eq}}$, and Schaeffler equivalents ($\text{Cr}_{\text{eq}}, \text{Ni}_{\text{eq}}$).
> - Classify cast irons, tool steels, stainless steels, copper alloys, and AA aluminum grades by microstructure, magnetism, and heat-treatment response.
> - Rank lightweight alloys by specific strength ($\sigma_y / \rho$) and equal-load rod mass.

Full treatment, derivations, and every worked step: [[Ferrous and Non-Ferrous Alloys - AISI-SAE Steel Numbering, Cast Irons, and Tool Steels]].

## 1. Terms

- **Pig iron:** Blast-furnace iron ($3.5\text{ to }4.5\%\text{ C}$, $1\text{ to }3\%\text{ Si}$); refined to steel in a BOF or EAF, or remelted in a cupola or induction furnace for cast iron.
- **Steel vs. cast iron cutoff:** Maximum carbon solubility in FCC austenite is $2.14\text{ wt\% C}$ at $1147^\circ\text{C}$ (older keys use $2.0\%$). Commercial cast irons run $2.5\text{ to }4.0\%\text{ C}$.
- **Wrought iron:** Puddled iron ($<0.08\text{ to }0.10\%\text{ C}$) with $1\text{ to }3\%$ directional iron-silicate slag stringers; ductile, forge-weldable, corrosion-resistant.
- **Plain-carbon brackets:** Low-carbon/mild ($<0.25\text{ to }0.30\%\text{ C}$; `1018`, `1020`, `A36`; cold-worked or carburized); medium-carbon ($0.25\text{ to }0.60\%\text{ C}$; `1040`, `1045`; quench-and-tempered shafts/gears); high-carbon ($0.60\text{ to }1.40\%\text{ C}$; `1080`, `1095`; springs, chisels, files, dies).
- **AISI-SAE code (`XXYY` or `XXYYY`):** First two digits identify the alloy family (`10` plain C, `11`/`12` free-machining, `13` Mn, `23`/`25` Ni, `31`/`33` Ni-Cr, `40` Mo, `41` Cr-Mo, `43` Ni-Cr-Mo, `46`/`48` Ni-Mo, `51`/`52` Cr, `61` Cr-V, `86`/`87` Ni-Cr-Mo, `92` Si-Mn). Last two digits (last three for $\ge 1.00\%\text{ C}$, e.g. `52100`) give nominal carbon in points ($0.01\%\text{ C}$). Prefixes `B`/`C`/`E` mark Bessemer, open-hearth, and electric furnaces; `L`/`B` mark lead and boron; suffix `H` guarantees a Jominy hardenability band.
- **UNS cross-reference:** Letter plus five digits: `G` carbon/alloy steels (`G41400` = `4140`), `H` H-band (`H41400` = `4140H`), `S` stainless, `T` tool steels, `F` cast irons, `A` aluminum, `C` copper, `N` nickel.

![[mse-alloys-02-aisi-sae-decoding-and-properties.webp|420]]
*AISI-SAE and UNS code anatomy paired with annealed plain-carbon steel strength-ductility curves.*

- **Eutectoid shifts:** Austenite stabilizers ($\text{Ni}, \text{Mn}, \text{C}, \text{N}$) lower $A_1$ below $727^\circ\text{C}$. Ferrite stabilizers ($\text{Cr}, \text{Mo}, \text{W}, \text{V}, \text{Si}, \text{Ti}$) raise $A_1$ above $727^\circ\text{C}$. Every common alloying element lowers eutectoid carbon below $0.76\%\text{ C}$.
- **Alloying roles:** $\text{Mn}$ binds $\text{S}$ as $\text{MnS}$ (prevents hot shortness); $\text{Ni}$ lowers DBTT; $\text{Cr}$ builds hardenability and passive $\text{Cr}_2\text{O}_3$; $\text{Mo}$ suppresses temper embrittlement and chloride pitting; $\text{V}$ refines grains ($\text{VC}$); $\text{W}$ gives red hardness; $\text{Si}$ deoxidizes steel, raises spring elastic limit, and graphitizes cast iron; $\text{P}$ causes cold shortness.
- **Cast iron families:**
  - **Gray:** Graphite flakes ($1.0\text{ to }2.8\%\text{ Si}$, slow cooling); $<1\%$ elong., compressive strength $3\text{ to }4\times$ tensile, high damping. ASTM A48 `Class 30` = $\ge 30\text{ ksi}$ UTS.
  - **Ductile (nodular / SG):** Graphite spheres formed during solidification via trace $\text{Mg}$ ($0.03\text{ to }0.05\%$) or $\text{Ce}$. ASTM A536 `65-45-12` = $65\text{ ksi}$ UTS, $45\text{ ksi}$ YS, $12\%$ elong.
  - **White:** No free graphite ($\text{Fe}_3\text{C}$ + pearlite from $<1.0\%\text{ Si}$ or chill); $400\text{ to }600\text{ HB}$, wear-resistant, unmachinable.
  - **Malleable:** Cast as white iron, then annealed at $800\text{ to }950^\circ\text{C}$ ($24\text{ to }50\text{ h}$) into temper-carbon rosettes.
  - **Compacted graphite (CGI):** Rounded vermicular worms intermediate between gray and ductile iron.

![[mse-alloys-04-cast-iron-silicon-cooling-map.webp|420]]
*Cast iron C-Si composition map and five commercial graphite/carbide microstructures.*

- **AISI tool steels and red hardness:** `W` water-hardening (softens above $200^\circ\text{C}$), `S` shock-resisting, `O` oil-hardening, `A` air-hardening, `D` high-C/Cr wear (`D2`), `H` hot-work (`H13`), `T` tungsten HSS (`T1` is `18-4-1`: $18\%\text{ W}, 4\%\text{ Cr}, 1\%\text{ V}$), `M` molybdenum HSS (`M2` is `6-5-4-2`: $6\%\text{ W}, 5\%\text{ Mo}, 4\%\text{ Cr}, 2\%\text{ V}$). HSS keeps **red hardness** to $\sim 590^\circ\text{C}$ via **secondary hardening** at $540\text{ to }560^\circ\text{C}$. Stellite (Co-Cr-W) holds to $\sim 800^\circ\text{C}$; cemented carbides (WC-Co) cut above $900\text{ to }1000^\circ\text{C}$.

![[mse-alloys-05-tool-steel-red-hardness-secondary-hardening.webp|420]]
*HSS secondary hardening tempering peak and hot hardness across cutting-tool alloys.*

- **Stainless steels ($\ge 10.5\%\text{ Cr}$, passive $\text{Cr}_2\text{O}_3$):**
  - **Austenitic (`300` series):** FCC, non-magnetic (annealed), work-hardened only. `304` (`18-8`), `316` (+$2\text{ to }3\%\text{ Mo}$), `304L`/`316L` ($\le 0.03\%\text{ C}$ against weld decay), `321`/`347` ($\text{Ti}$/$\text{Nb}$ stabilized).
  - **Ferritic (`409`, `430`, `446`):** BCC, magnetic, non-quench-hardenable, resists chloride SCC.
  - **Martensitic (`410`, `420`, `440C`):** BCT, magnetic, quench-and-temper hardenable.
  - **Duplex (`2205`):** $50\%$ ferrite + $50\%$ austenite, magnetic, nearly $2\times$ yield strength of `304`/`316`.
  - **PH (`17-4 PH`):** Magnetic, age-hardened above $1000\text{ MPa}$.
- **Sensitization (weld decay):** At $450\text{ to }850^\circ\text{C}$, grain-boundary $\text{Cr}_{23}\text{C}_6$ depletes nearby Cr below $10.5\%$, causing intergranular corrosion.

![[mse-alloys-06-schaeffler-stainless-map.webp|420]]
*Schaeffler constitution diagram plotting AISI 304, 410, 430, and Duplex 2205.*

- **Non-ferrous alloys:**
  - **Copper:** Brasses are $\text{Cu-Zn}$ (Cartridge `70-30`, Muntz `60-40`, Admiralty/Naval +$1\%\text{ Sn}$); bronzes are $\text{Cu-Sn}$ (phosphor, aluminum, silicon, beryllium-copper).
  - **AA aluminum:** `1xxx` pure, `2xxx` Cu (heat-treatable, `2024`), `3xxx` Mn, `4xxx` Si, `5xxx` Mg, `6xxx` Mg-Si (heat-treatable, `6061`), `7xxx` Zn (heat-treatable, `7075`). Tempers: `O` annealed, `F` as-fabricated, `H` strain-hardened, `T4` natural age, `T6` artificial peak age.
  - **Other alloys:** Mg (`AZ91D`, $\rho \approx 1740\text{ to }1810\text{ kg/m}^3$, lightest structural metal); Ti (`Ti-6Al-4V`, $\rho \approx 4430\text{ kg/m}^3$); Ni alloys (Monel `Ni-Cu`, Inconel `Ni-Cr-Fe`, Hastelloy `Ni-Mo-Cr`, Nichrome `80Ni-20Cr`); Babbitt (Sn/Pb + Sb, Cu bearings).

## 2. Formulas

**Steel weldability and workshop relations** (wt%, $\text{HB} \le 500$):

$$\text{CE}_{\text{IIW}} = \%\text{C} + \frac{\%\text{Mn}}{6} + \frac{\%\text{Cr} + \%\text{Mo} + \%\text{V}}{5} + \frac{\%\text{Ni} + \%\text{Cu}}{15}$$

Weldability: $\le 0.35\%$ good; $0.35\text{ to }0.45\%$ moderate (preheat thick sections); $>0.45\%$ poor (preheat and PWHT).

$$\text{UTS};(\text{MPa}) \approx 3.45 \times \text{HB}, \qquad \text{UTS};(\text{ksi}) \approx 0.50 \times \text{HB}$$

Steel constants: $\rho \approx 7850\text{ kg/m}^3$ ($0.284\text{ lb/in}^3$), $E \approx 200\text{ to }207\text{ GPa}$.

**Cast iron solidification** ($<4.30\%$ hypoeutectic, $>4.30\%$ hypereutectic):

$$\text{CE}_{\text{cast}} = \%\text{C} + \frac{\%\text{Si} + \%\text{P}}{3}, \qquad C_{\text{eut}} = 4.30 - \frac{\%\text{Si} + \%\text{P}}{3}$$

**HSS tungsten equivalent** and **Schaeffler equivalents** (wt%):

$$\text{W}_{\text{eq}} = \%\text{W} + 2,\%\text{Mo}$$

$$\text{Cr}_{\text{eq}} = \%\text{Cr} + \%\text{Mo} + 1.5,\%\text{Si} + 0.5,\%\text{Nb}, \qquad \text{Ni}_{\text{eq}} = \%\text{Ni} + 30,\%\text{C} + 0.5,\%\text{Mn}$$

**Lightweight rod sizing and binary conversion** ($F$ in N, $L$ in m, $\sigma_y$ in Pa, $\rho$ in $\text{kg/m}^3$, $w_i$ in wt%, $A_i$ in g/mol):

$$\text{Specific strength} = \frac{\sigma_y}{\rho};(\text{kN}\cdot\text{m/kg}), \qquad \text{Specific stiffness} = \frac{E}{\rho};(\text{MN}\cdot\text{m/kg})$$

$$m = \rho A L = (F \cdot \text{FS} \cdot L)\left(\frac{\rho}{\sigma_y}\right), \qquad \text{at\% B} = \frac{w_B / A_B}{w_A / A_A + w_B / A_B} \times 100\%$$

![[mse-alloys-07-nonferrous-specific-strength-comparison.webp|420]]
*Specific yield strength and equal-load tension-rod mass comparison across structural alloys.*

## 3. Worked answers

**1. Weldability, Brinell-to-UTS, and shaft mass**

- Given: `4340` ($0.40\%\text{ C}, 0.70\%\text{ Mn}, 0.80\%\text{ Cr}, 0.25\%\text{ Mo}, 1.80\%\text{ Ni}$); `4140` at $\text{HB}=280$; `4340` shaft ($195\text{ lb}$) remade in `1030`.
- $\text{CE}_{\text{IIW}} = 0.40 + \dfrac{0.70}{6} + \dfrac{0.80+0.25}{5} + \dfrac{1.80}{15} = \boxed{0.847\%\text{ (poor)}}$
- $\text{UTS} = 3.45(280) = \boxed{966\text{ MPa}}$ (or $0.50 \times 280 = \boxed{140\text{ ksi}}$)
- $m = (195\text{ lb})(0.45359\text{ kg/lb}) = \boxed{88.45\text{ kg}}$ (steel $\rho$ unchanged)

**2. Cast iron CE and bed weight**

- Given: Melt A ($3.30\%\text{ C}, 2.10\%\text{ Si}, 0.15\%\text{ P}$); bed $1.50 \times 0.60 \times 0.12\text{ m}$, $\rho=7200\text{ kg/m}^3$.
- $\text{CE}_{\text{cast}} = 3.30 + \dfrac{2.10+0.15}{3} = \boxed{4.05\%\text{ (hypoeutectic)}}$
- $C_{\text{eut}} = 4.30 - 0.75 = \boxed{3.55\%\text{ C}}$
- $V = (1.50\text{ m})(0.60\text{ m})(0.12\text{ m}) = 0.1080\text{ m}^3$
- $m = (7200\text{ kg/m}^3)(0.1080\text{ m}^3) = \boxed{777.6\text{ kg}}$
- $W = (777.6\text{ kg})(9.81\text{ m/s}^2) = \boxed{7.63\text{ kN}}$

**3. HSS tungsten equivalent and Schaeffler (Duplex 2205)**

- Given: `M2` ($6.0\%\text{ W}, 5.0\%\text{ Mo}$), `M42` ($1.5\%\text{ W}, 9.5\%\text{ Mo}$); `2205` ($22.0\%\text{ Cr}, 3.0\%\text{ Mo}, 0.5\%\text{ Si}, 5.5\%\text{ Ni}, 0.025\%\text{ C}, 1.5\%\text{ Mn}$).
- $\text{W}_{\text{eq}}(\text{M2}) = 6.0 + 2(5.0) = \boxed{16.0\%}$
- $\text{W}_{\text{eq}}(\text{M42}) = 1.5 + 2(9.5) = \boxed{20.5\%}$
- $\text{Cr}_{\text{eq}} = 22.0 + 3.0 + 1.5(0.5) = \boxed{25.75\%}$
- $\text{Ni}_{\text{eq}} = 5.5 + 30(0.025) + 0.5(1.5) = \boxed{7.00\%}$ (Duplex A + F)

**4. Equal-load tension rod mass**

- Given: $L=1.80\text{ m}$, $F=120\text{ kN}$, $\text{FS}=2.0 \implies F_{\text{des}}=240\text{ kN}$.
- `Ti-6Al-4V` ($\sigma_y=880\text{ MPa}, \rho=4430\text{ kg/m}^3$): $A = \dfrac{2.40\times 10^5\text{ N}}{880\times 10^6\text{ Pa}} = 272.7\text{ mm}^2$
- $m_{\text{Ti}} = (4430\text{ kg/m}^3)(272.7\times 10^{-6}\text{ m}^2)(1.80\text{ m}) = \boxed{2.17\text{ kg}}$
- `Al 7075-T6` ($\sigma_y=503\text{ MPa}, \rho=2810\text{ kg/m}^3$): $A = 477.1\text{ mm}^2 \implies m_{\text{Al}} = \boxed{2.41\text{ kg}}$
- `Mg AZ91D` ($\sigma_y=160\text{ MPa}, \rho=1810\text{ kg/m}^3$): $A = 1500\text{ mm}^2 \implies m_{\text{Mg}} = \boxed{4.89\text{ kg}}$

**5. Weight percent to atomic percent (Muntz `60Cu-40Zn`)**

- Given: $w_{\text{Cu}}=60.0\%$ ($63.55\text{ g/mol}$), $w_{\text{Zn}}=40.0\%$ ($65.38\text{ g/mol}$).
- $n_{\text{Cu}} = \dfrac{60.0\text{ g}}{63.55\text{ g/mol}} = 0.9441\text{ mol}$
- $n_{\text{Zn}} = \dfrac{40.0\text{ g}}{65.38\text{ g/mol}} = 0.6118\text{ mol}$
- $\text{at\% Zn} = \dfrac{0.6118}{0.9441+0.6118}\times 100\% = \boxed{39.32\text{ at\% Zn}}$

## 4. Traps

- **Steel vs. cast iron cutoff ($2.14\%$ vs. $2.0\%$):** Modern diagrams use $2.14\%\text{ C}$; older board keys often list $2.0\%$. Pick $2.0\%$ when $2.14\%$ is absent.
- **Stainless Cr floor ($10.5\%$ vs. $11\text{ to }12\%$):** ASTM/ISO set $\ge 10.5\%\text{ Cr}$; older texts often cite $11\%$ or $12\%$.
- **Stainless magnetism and hardening:** Only annealed austenitic (`300`-series) grades are non-magnetic; ferritic (`430`), martensitic (`410`), and duplex (`2205`) are magnetic. Austenitic grades harden by cold work only, never by quenching.
- **Steel density and modulus invariance:** Changing `1030` to `4340` at fixed geometry keeps weight ($\rho \approx 7850\text{ kg/m}^3$) and stiffness ($E \approx 205\text{ GPa}$) constant.
- **Hot vs. cold shortness:** Sulfur causes hot shortness (liquid $\text{FeS}$ during hot rolling, cured by $\text{Mn}$); phosphorus causes cold shortness (ambient-temperature brittleness).
- **Five-digit AISI codes:** In `52100`, the last three digits give carbon ($1.00\%\text{ C}$), never $0.10\%$.
- **$\text{CE}_{\text{IIW}}$ vs. $\text{CE}_{\text{cast}}$:** Steel welding uses $\text{CE}_{\text{IIW}}$ (cutoffs $0.35\%$, $0.45\%$); cast iron uses $\text{CE}_{\text{cast}}$ (cutoff $4.30\%$).
- **Ductile vs. malleable iron:** Ductile (SG) iron is inoculated with $\text{Mg}$/$\text{Ce}$ in the ladle; malleable iron is cast as white iron and annealed in the solid state.
- **`18-4-1` vs. `18-8`:** `T1` HSS (`18-4-1`) is $18\%\text{ W}, 4\%\text{ Cr}, 1\%\text{ V}$; `304` stainless (`18-8`) is $18\%\text{ Cr}, 8\%\text{ Ni}$.
- **Copper naming traps:** Commercial bronze (`90Cu-10Zn`) and manganese bronze are brasses; German (nickel) silver contains zero silver.
- **Lightest metal vs. lightest rod:** Lithium ($0.53\text{ g/cm}^3$) is the lightest elemental metal; magnesium ($1.74\text{ g/cm}^3$) is the lightest structural metal. For strength-limited rods, rank by $\sigma_y/\rho$: `Ti-6Al-4V` beats `Mg AZ91D`.
