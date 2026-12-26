---
type: drill-set
generated: drill_to_md
drill: mat-engineering-materials-and-corrosion
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Materials Science and Engineering
semester: 3rd Year - 2nd Semester
topic: "Engineering Materials and Corrosion"
companion: "[[Engineering Materials and Corrosion - Reviewer]]"
tags:
  - drill
---
# Engineering Materials and Corrosion - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Engineering Materials and Corrosion - Reviewer]].

## Formulas from memory

> [!question]- EMCF1. IIW Carbon Equivalent ($\text{CE}_{\text{IIW}}$) for wrought steel weldability
> $$\text{CE}_{\text{IIW}} = \%\text{C} + \frac{\%\text{Mn}}{6} + \frac{\%\text{Cr} + \%\text{Mo} + \%\text{V}}{5} + \frac{\%\text{Ni} + \%\text{Cu}}{15}$$ Good weldability without preheat requires $\text{CE}_{\text{IIW}} \le 0.40\%$; above $0.60\%$ risks cold cracking.

> [!question]- EMCF2. Cast-iron carbon equivalent ($\text{CE}_{\text{cast}}$) and eutectic carbon shift
> $$\text{CE}_{\text{cast}} = \%\text{C} + \frac{\%\text{Si} + \%\text{P}}{3}$$ Eutectic composition occurs at $\text{CE}_{\text{cast}} = 4.30\%$, so $C_{\text{eutectic}} = 4.30 - (\%\text{Si} + \%\text{P})/3$.

> [!question]- EMCF3. Empirical steel ultimate tensile strength (UTS) from Brinell hardness (HB) in ksi and MPa, plus standard steel density
> $$\text{UTS}\,(\text{ksi}) \approx 0.50\,\text{HB} \qquad \text{UTS}\,(\text{MPa}) \approx 3.45\,\text{HB}$$ Standard steel density: $\rho_{\text{steel}} = 0.2836\text{ lb/in}^3 \approx 490\text{ lb/ft}^3 = 7850\text{ kg/m}^3$.

> [!question]- EMCF4. Binary alloy density from weight fractions ($w_1, w_2$) and pure densities ($\rho_1, \rho_2$)
> $$\rho_{\text{alloy}} = \frac{1}{\dfrac{w_1}{\rho_1} + \dfrac{w_2}{\rho_2}}$$ where $w_1 + w_2 = 1$ are mass fractions.

> [!question]- EMCF5. Polymer number-average molecular weight ($\bar{M}_n$) and degree of polymerization ($\text{DP}_n$)
> $$\bar{M}_n = \sum x_i M_i \qquad \text{DP}_n = \frac{\bar{M}_n}{m}$$ where $x_i$ is number fraction, $M_i$ is chain molecular weight (g/mol), and $m$ is repeat-unit (mer) molecular weight (g/mol).

> [!question]- EMCF6. Polymer weight-average molecular weight ($\bar{M}_w$) and polydispersity index (PDI)
> $$\bar{M}_w = \sum w_i M_i = \frac{\sum x_i M_i^2}{\sum x_i M_i} \qquad \text{PDI} = \frac{\bar{M}_w}{\bar{M}_n} \ge 1$$ with weight fraction $w_i = x_i M_i / \bar{M}_n$.

> [!question]- EMCF7. Percent crystallinity by weight of a semicrystalline polymer from densities $\rho_s$, $\rho_c$, and $\rho_a$
> $$\text{\% crystallinity} = \frac{\rho_c(\rho_s - \rho_a)}{\rho_s(\rho_c - \rho_a)} \times 100$$ where $\rho_s$ is sample density, $\rho_c$ is pure crystalline density, and $\rho_a$ is pure amorphous density.

> [!question]- EMCF8. Composite longitudinal modulus ($E_{cl}$), transverse modulus ($E_{ct}$), and fiber-to-matrix load ratio ($F_f / F_m$)
> $$E_{cl} = E_m V_m + E_f V_f \qquad \frac{1}{E_{ct}} = \frac{V_m}{E_m} + \frac{V_f}{E_f} \qquad \frac{F_f}{F_m} = \frac{E_f V_f}{E_m V_m}$$ where $V_m + V_f = 1$ are volume fractions.

> [!question]- EMCF9. Critical fiber length ($l_c$) for discontinuous fiber composites and modified modulus ($E_{cd}$)
> $$l_c = \frac{\sigma_f^* d}{2\tau_c} \qquad E_{cd} = K E_f V_f + E_m V_m$$ where $\sigma_f^*$ is fiber tensile strength, $d$ is fiber diameter, $\tau_c$ is fiber-matrix bond (or matrix shear yield) strength, and $K$ is the efficiency factor ($0.2$ for 3D random, $0.375$ for 2D planar random).

> [!question]- EMCF10. Standard cell potential ($E^\circ_{\text{cell}}$), standard Gibbs energy ($\Delta G^\circ$), and Nernst equation at $25^\circ\text{C}$
> $$E^\circ_{\text{cell}} = E^\circ_{\text{cathode}} - E^\circ_{\text{anode}} \qquad \Delta G^\circ = -n F E^\circ_{\text{cell}}$$ $$E_{\text{cell}} = E^\circ_{\text{cell}} - \frac{0.05916}{n} \log_{10}\left(\frac{[\text{anode}]^a}{[\text{cathode}]^c}\right)$$ with $F = 96{,}485\text{ C/mol}$.

> [!question]- EMCF11. Corrosion penetration rate (CPR) formula with constants for mm/yr and mpy
> $$\text{CPR} = \frac{K W}{\rho A t}$$ where $W$ is weight loss in mg, $\rho$ is density in $\text{g/cm}^3$, $t$ is time in hours, $K = 87.6$ for mm/yr ($A$ in $\text{cm}^2$), and $K = 534$ for mpy ($A$ in $\text{in}^2$).

> [!question]- EMCF12. Pilling-Bedworth ratio (PBR) and sacrificial anode charge capacity ($Q$) and service life ($t$)
> $$\text{PBR} = \frac{M_{\text{ox}} \rho_m}{n M_m \rho_{\text{ox}}} \qquad Q = \frac{m}{M} n F \qquad t = \frac{\eta Q}{I}$$ where $n$ in PBR is metal atoms per oxide formula unit, and in Faraday's law is electrons transferred per mole of metal.


## Problems with fresh numbers

### EMCP1

A low-alloy steel contains 0.35% C, 0.85% Mn, 0.95% Cr, and 0.45% Mo (negligible V, Ni, Cu). Separately, a gray cast iron melt contains 2.00% Si and 0.40% P.

> [!question]- Part 1. Compute the IIW carbon equivalent ($\text{CE}_{\text{IIW}}$) of the alloy steel in %.
> **Hint**
>
> $\text{CE}_{\text{IIW}} = \%\text{C} + \%\text{Mn}/6 + (\%\text{Cr} + \%\text{Mo} + \%\text{V})/5 + (\%\text{Ni} + \%\text{Cu})/15$
>
> **Work**
>
> $\text{CE}_{\text{IIW}} = 0.35 + \frac{0.85}{6} + \frac{0.95 + 0.45}{5} = 0.772\%$
>
> **Answer:** $CE_IIW = 0.7717$ %

> [!question]- Part 2. Find the carbon content $C_{\text{eutectic}}$ (wt %) that makes the cast iron melt exactly eutectic ($\text{CE}_{\text{cast}} = 4.30\%$).
> **Hint**
>
> $\text{CE}_{\text{cast}} = \%\text{C} + (\%\text{Si} + \%\text{P})/3 = 4.30\%$
>
> **Work**
>
> $C_{\text{eutectic}} = 4.30 - \frac{2.00 + 0.40}{3} = 3.500\%$
>
> **Answer:** $C_eutectic = 3.500$ %

### EMCP2

A structural steel plate measures 0.7500 in thick by 4 ft wide by 12 ft long (use $\rho_{\text{steel}} = 0.2836\text{ lb/in}^3$ and $1\text{ lb} = 0.45359\text{ kg}$). A separate steel shaft has Brinell hardness $\text{HB} = 230$.

> [!question]- Part 1. Find the plate weight in lb and its mass in kg.
> **Hint**
>
> Convert width and length from feet to inches ($\times 12$) before multiplying by thickness and $0.2836\text{ lb/in}^3$.
>
> **Work**
>
> $V = (0.7500)(4 \times 12)(12 \times 12) = 5,184.0\text{ in}^3$; $W = (5,184.0)(0.2836) = 1,470.2\text{ lb}$; $m = (1,470.2)(0.45359) = 666.9\text{ kg}$
>
> **Answer:** $Weight = 1,470.2$ lb; $Mass = 666.9$ kg

> [!question]- Part 2. Estimate the ultimate tensile strength (UTS) of the shaft in MPa.
> **Hint**
>
> $\text{UTS}\,(\text{MPa}) \approx 3.45 \times \text{HB}$
>
> **Work**
>
> $\text{UTS} \approx 3.45(230) = 794\text{ MPa}$
>
> **Answer:** $UTS = 793.5$ MPa

### EMCP3

A copper-zinc brass alloy contains 72 wt% Cu ($\rho_{\text{Cu}} = 8.96\text{ g/cm}^3$, $A_{\text{Cu}} = 63.55\text{ g/mol}$) and 28 wt% Zn ($\rho_{\text{Zn}} = 7.13\text{ g/cm}^3$, $A_{\text{Zn}} = 65.38\text{ g/mol}$).

> [!question]- Part 1. Estimate the alloy density in $\text{g/cm}^3$ using the rule of mixtures.
> **Hint**
>
> $\rho_{\text{alloy}} = 1 / (w_{\text{Cu}}/\rho_{\text{Cu}} + w_{\text{Zn}}/\rho_{\text{Zn}})$
>
> **Work**
>
> $\rho_{\text{alloy}} = \frac{1}{(72/100)/8.96 + (28/100)/7.13} = 8.36\text{ g/cm}^3$
>
> **Answer:** $rho_alloy = 8.359$ g/cm^3

> [!question]- Part 2. Calculate the atomic percent of zinc ($\text{at\% Zn}$).
> **Hint**
>
> Use a 100 g basis: $n_{\text{Cu}} = w_{\text{Cu}}/A_{\text{Cu}}$, $n_{\text{Zn}} = w_{\text{Zn}}/A_{\text{Zn}}$, then $\text{at\% Zn} = 100\,n_{\text{Zn}}/(n_{\text{Cu}} + n_{\text{Zn}})$.
>
> **Work**
>
> $n_{\text{Cu}} = 72/63.55 = 1.1330\text{ mol}$, $n_{\text{Zn}} = 28/65.38 = 0.4283\text{ mol}$, $\text{at\% Zn} = \frac{0.4283}{1.1330 + 0.4283} \times 100 = 27.43\%$
>
> **Answer:** $at% Zn = 27.43$ %

### EMCP4

A polyethylene ($\text{C}_2\text{H}_4$, mer weight $m = 28.054\text{ g/mol}$) specimen has measured density $\rho_s = 0.945\text{ g/cm}^3$ and number-average molecular weight $\bar{M}_n = 330\times 10^3\text{ g/mol}$. For polyethylene, $\rho_c = 1.000\text{ g/cm}^3$ and $\rho_a = 0.870\text{ g/cm}^3$.

> [!question]- Part 1. Compute the percent crystallinity by weight.
> **Hint**
>
> $\%\text{ cryst} = 100\,\rho_c(\rho_s - \rho_a)/[\rho_s(\rho_c - \rho_a)]$
>
> **Work**
>
> $\%\text{ cryst} = \frac{1.000(0.945 - 0.870)}{0.945(1.000 - 0.870)} \times 100 = 61.1\%$
>
> **Answer:** $% Crystallinity = 61.05$ %

> [!question]- Part 2. Find the number-average degree of polymerization ($\text{DP}_n$).
> **Hint**
>
> $\text{DP}_n = \bar{M}_n / m$
>
> **Work**
>
> $\text{DP}_n = \frac{330,000}{28.054} = 11,763$
>
> **Answer:** $DP_n = 11,763$ mers

### EMCP5

A continuous aligned fiber-reinforced epoxy composite has fiber volume fraction $V_f = 0.20$, fiber modulus $E_f = 230\text{ GPa}$, and matrix modulus $E_m = 3.8\text{ GPa}$. For discontinuous reinforcement using the same fibers, $\sigma_f^* = 2800\text{ MPa}$, fiber diameter $d = 0.012\text{ mm}$, and interfacial shear strength $\tau_c = 28\text{ MPa}$.

> [!question]- Part 1. Compute the longitudinal modulus $E_{cl}$ and transverse modulus $E_{ct}$ in GPa.
> **Hint**
>
> $E_{cl} = E_m V_m + E_f V_f$ and $E_{ct} = (V_m/E_m + V_f/E_f)^{-1}$ with $V_m = 1 - V_f$.
>
> **Work**
>
> $V_m = 0.80$; $E_{cl} = (3.8)(0.80) + (230)(0.20) = 49.04\text{ GPa}$; $E_{ct} = \left(\frac{0.80}{3.8} + \frac{0.20}{230}\right)^{-1} = 4.73\text{ GPa}$
>
> **Answer:** $E_cl = 49.04$ GPa; $E_ct = 4.730$ GPa

> [!question]- Part 2. Compute the fiber-to-matrix load ratio $F_f / F_m$ under longitudinal loading.
> **Hint**
>
> $F_f / F_m = (E_f V_f) / (E_m V_m)$
>
> **Work**
>
> $\frac{F_f}{F_m} = \frac{(230)(0.20)}{(3.8)(0.80)} = 15.13$
>
> **Answer:** $F_f / F_m = 15.13$

> [!question]- Part 3. Find the critical fiber length $l_c$ in mm.
> **Hint**
>
> $l_c = \sigma_f^* d / (2\tau_c)$
>
> **Work**
>
> $l_c = \frac{(2800)(0.012)}{2(28)} = 0.60\text{ mm}$
>
> **Answer:** $l_c = 0.6000$ mm

### EMCP6

A two-electron ($n = 2$) galvanic cell operates at $25^\circ\text{C}$ with standard reduction potentials $E^\circ_{\text{cathode}} = 0.65\text{ V}$ and $E^\circ_{\text{anode}} = -0.35\text{ V}$ (use $F = 96{,}485\text{ C/mol}$). The ion concentrations are $[\text{anode ion}] = 0.10\text{ M}$ and $[\text{cathode ion}] = 0.0010\text{ M}$.

> [!question]- Part 1. Find the standard cell potential $E^\circ_{\text{cell}}$ in V and the standard Gibbs free energy change $\Delta G^\circ$ in kJ/mol.
> **Hint**
>
> $E^\circ_{\text{cell}} = E^\circ_{\text{cathode}} - E^\circ_{\text{anode}}$ and $\Delta G^\circ = -n F E^\circ_{\text{cell}}$ (divide by 1000 for kJ/mol).
>
> **Work**
>
> $E^\circ_{\text{cell}} = 0.65 - (-0.35) = 1.000\text{ V}$; $\Delta G^\circ = -(2)(96{,}485)(1.000)/1000 = -193.0\text{ kJ/mol}$
>
> **Answer:** $E0_cell = 1.000$ V; $Delta G0 = -193.0$ kJ/mol

> [!question]- Part 2. Compute the non-standard cell potential $E_{\text{cell}}$ in V using the Nernst equation.
> **Hint**
>
> $E_{\text{cell}} = E^\circ_{\text{cell}} - (0.05916/n)\log_{10}([\text{anode}]/[\text{cathode}])$
>
> **Work**
>
> $E_{\text{cell}} = 1.000 - \frac{0.05916}{2}\log_{10}\left(\frac{0.10}{0.0010}\right) = 0.941\text{ V}$
>
> **Answer:** $E_cell = 0.9408$ V

### EMCP7

A mild steel plate ($\rho = 7.87\text{ g/cm}^3$, $M = 55.85\text{ g/mol}$, $n = 2$) with exposed area $A = 80\text{ cm}^2$ loses $W = 2000\text{ mg}$ of mass over $t = 2500\text{ h}$ of uniform corrosion (use $1\text{ in}^2 = 6.4516\text{ cm}^2$, $1\text{ yr} = 3.1536\times 10^7\text{ s}$, $F = 96{,}485\text{ C/mol}$).

> [!question]- Part 1. Find the corrosion penetration rate (CPR) in mm/yr and in mpy.
> **Hint**
>
> $\text{CPR} = KW/(\rho A t)$ with $K = 87.6$ ($A$ in $\text{cm}^2$) for mm/yr and $K = 534$ ($A$ in $\text{in}^2$) for mpy.
>
> **Work**
>
> $\text{CPR}_{\text{mm/yr}} = \frac{87.6(2000)}{(7.87)(80)(2500)} = 0.111\text{ mm/yr}$; $A_{\text{in}^2} = 80/6.4516 = 12.40\text{ in}^2$; $\text{CPR}_{\text{mpy}} = \frac{534(2000)}{(7.87)(12.40)(2500)} = 4.38\text{ mpy}$
>
> **Answer:** $CPR (mm/yr) = 0.1113$ mm/yr; $CPR (mpy) = 4.378$ mpy

> [!question]- Part 2. Calculate the equivalent anodic corrosion current density $i$ in $\text{A/m}^2$.
> **Hint**
>
> Convert CPR (mm/yr) to mass flux $\dot{m}''$ in $\text{kg/(m}^2\cdot\text{s)}$, then $i = \dot{m}'' n F / M$ (with $M$ in kg/mol).
>
> **Work**
>
> $\dot{m}'' = \frac{(0.111\times 10^{-3})(7870)}{3.1536\times 10^7}$; $i = \frac{\dot{m}''(2)(96{,}485)}{55.85\times 10^{-3}} = 0.096\text{ A/m}^2$
>
> **Answer:** $i = 0.09598$ A/m^2

### EMCP8

A buried steel pipeline is protected by a 10 kg sacrificial zinc anode ($M_{\text{Zn}} = 65.38\text{ g/mol}$, $n = 2$) supplying a steady protective current of $I = 0.50\text{ A}$ at 80% anode efficiency (use $F = 96{,}485\text{ C/mol}$ and $1\text{ yr} = 3.1536\times 10^7\text{ s}$).

> [!question]- Part 1. Find the total theoretical charge capacity $Q$ in megacoulombs (MC, i.e., $10^6\text{ C}$).
> **Hint**
>
> $Q = (m/M)nF$ with $m$ in grams.
>
> **Work**
>
> $Q = \frac{10\times 1000}{65.38}(2)(96{,}485) = 29.52\times 10^6\text{ C} = 29.52\text{ MC}$
>
> **Answer:** $Q = 29.52$ MC

> [!question]- Part 2. Compute the service life in years at 100% efficiency and at 80% efficiency.
> **Hint**
>
> $t_{100\%} = Q / (I \times 3.1536\times 10^7)$ and $t_{\eta} = \eta\,t_{100\%}$.
>
> **Work**
>
> $t_{100\%} = \frac{29.52\times 10^6}{(0.50)(3.1536\times 10^7)} = 1.87\text{ yr}$; $t_{\eta} = (80/100)(1.87) = 1.50\text{ yr}$
>
> **Answer:** $t_100% = 1.872$ yr; $t_actual = 1.497$ yr


## Terms

> [!question]- EMCT1. Pig iron, cast iron, and wrought iron: primary furnace and carbon content
> Pig iron (~3.5 to 4.5% C) comes from a blast furnace; cast iron (2.0 to 4.0% C, 1 to 3% Si) is remelted in a cupola or induction furnace; wrought iron (<0.08 to 0.10% C with 1 to 3% silicate slag fibers) is refined in a puddling furnace.

> [!question]- EMCT2. Killed steel versus rimmed steel
> Killed steel is strongly deoxidized with silicon or aluminum so no CO gas evolves and ingots solidify without blowholes. Rimmed steel is incompletely deoxidized so CO evolution leaves a clean, low-carbon outer skin for deep drawing.

> [!question]- EMCT3. AISI/SAE steel code `XYZZ` and suffixes `H`, `L`, and `B`
> `X` gives the principal alloy family, `Y` the approximate percent of the main alloying element, and `ZZ` nominal carbon in points (0.ZZ wt% C). Suffix `H` denotes a guaranteed hardenability band, `L` denotes lead for machinability, and `B` denotes boron for hardenability.

> [!question]- EMCT4. Carbon form across the five cast iron families (gray, ductile, white, malleable, CGI)
> Gray iron has graphite flakes; ductile (nodular) iron has graphite spheres (Mg/Ce inoculated); white iron has cementite ($\text{Fe}_3\text{C}$) with no free graphite; malleable iron has temper-carbon rosettes (annealed white iron); CGI has worm-like graphite.

> [!question]- EMCT5. Aluminum wrought alloy series (`1xxx` through `7xxx`) and temper codes `O`, `H`, `T4`, `T6`
> `1xxx` pure Al, `2xxx` Cu, `3xxx` Mn, `4xxx` Si, `5xxx` Mg, `6xxx` Mg+Si, `7xxx` Zn (heat-treatable: `2xxx`, `6xxx`, `7xxx`). Tempers: `O` annealed, `H` strain-hardened, `T4` solution treated + naturally aged, `T6` solution treated + artificially aged.

> [!question]- EMCT6. Brass versus bronze (plus Muntz metal, Admiralty metal, and manganese bronze)
> Brasses are Cu-Zn alloys and bronzes are Cu-Sn (or Cu-Al, Cu-Si, Cu-Be) alloys. Muntz metal is 60Cu-40Zn, Admiralty metal is 71Cu-28Zn-1Sn, and manganese bronze (~60Cu-39Zn-1Mn) is actually a high-strength brass.

> [!question]- EMCT7. Network modifiers in glass and glass transition temperature ($T_g$)
> Network modifiers (such as $\text{Na}_2\text{O}$ soda and $\text{CaO}$ lime) break $\text{Si-O-Si}$ bridges in silica glass to lower melting and working temperatures. $T_g$ is the temperature where an amorphous solid transitions between rigid glassy behavior and viscous/rubbery flow (marked by a slope change in specific volume).

> [!question]- EMCT8. Addition (chain-growth) versus condensation (step-growth) polymerization
> Addition polymerization opens carbon-carbon double bonds via initiation, propagation, and termination with no byproduct (PE, PP, PVC, PS, PTFE). Condensation polymerization reacts two monomers stepwise and eliminates a small byproduct such as $\text{H}_2\text{O}$ or $\text{HCl}$ (nylon, polyester, phenolics, epoxies).

> [!question]- EMCT9. Thermoplastics, thermosets, elastomers, plasticizers, and vulcanization
> Thermoplastics (linear/branched) soften reversibly on heating; thermosets (3D covalent network) cure irreversibly and char rather than melt; elastomers (lightly cross-linked above $T_g$) sustain >200% elastic strain. Plasticizers lower $T_g$ to soften stiff polymers like PVC; vulcanization cross-links rubber with 1 to 5% sulfur.

> [!question]- EMCT10. Cermets, whiskers, laminates, and sandwich panels
> Cermets sinter hard ceramic particles (WC or TiC) in a ductile metal binder (Co). Whiskers are single-crystal filaments with near-theoretical strength. Laminates stack fiber plies at alternating angles to reduce anisotropy; sandwich panels bond thin stiff face sheets to a thick lightweight honeycomb or foam core.

> [!question]- EMCT11. Weld decay (sensitization) and selective leaching (dealloying)
> Weld decay is intergranular corrosion in the HAZ of austenitic stainless steel heated between 500 and $850^\circ\text{C}$, where $\text{Cr}_{23}\text{C}_6$ precipitates deplete grain-boundary Cr below ~12%. Selective leaching preferentially dissolves one element, such as dezincification of brass or graphitic corrosion of gray cast iron.

> [!question]- EMCT12. Galvanizing, sherardizing, parkerizing, and anodizing
> Galvanizing coats steel with zinc (hot-dip or electroplating); sherardizing diffuses zinc into steel by tumbling in zinc dust; parkerizing applies a protective phosphate coating on steel; anodizing makes an Al or Mg part the anode in an acid bath to thicken its protective oxide film.


## Theory check

> [!question]- EMCC1. Why does gray cast iron have much lower tensile strength than ductile cast iron of nearly the same composition, yet excel in vibration damping?
> Gray iron contains sharp-tipped graphite flakes that act as internal stress concentrators under tension, causing brittle fracture at low tensile stress, while those same flakes absorb vibrational energy and carry compression well. Mg or Ce inoculation turns flakes into spheres in ductile iron, removing sharp crack tips.

> [!question]- EMCC2. Why does sulfur cause hot shortness in steel, and how does manganese counteract it?
> Uncombined sulfur forms low-melting iron sulfide (FeS) films at grain boundaries that melt during hot working and cause cracking (hot shortness). Manganese preferentially binds sulfur as high-melting MnS inclusions, eliminating grain-boundary melting.

> [!question]- EMCC3. Why is austenitic stainless steel (304/316) non-magnetic and non-heat-treatable, and how is weld decay prevented?
> Nickel (8 to 20%) stabilizes FCC austenite down to room temperature, which is non-magnetic and cannot transform to martensite on quenching (only martensitic and PH stainless steels heat-treat). Prevent weld decay with low-carbon grades (304L/316L, $\le 0.03\%\text{ C}$), Ti/Nb-stabilized grades (321/347), or solution annealing and quenching.

> [!question]- EMCC4. How does thermal tempering make soda-lime glass 3 to 4 times stronger in bending without changing its composition?
> Heating above $T_g$ and air-quenching both faces freezes the surfaces first while the hot interior later cools and contracts, locking the surfaces into residual compression balanced by interior tension. Applied bending tension must overcome this surface compression before surface flaws can open.

> [!question]- EMCC5. Why is HDPE denser and stiffer than LDPE at the same $\bar{M}_n$, and why is $\bar{M}_w \ge \bar{M}_n$ always true?
> HDPE has linear chains that pack tightly into high percent crystallinity, whereas LDPE has side branches that push chains apart and lower crystallinity and density. $\bar{M}_w$ weights each chain size by its mass fraction ($w_i \propto x_i M_i$), giving heavier chains greater weight than $\bar{M}_n$, so $\text{PDI} = \bar{M}_w/\bar{M}_n \ge 1$.

> [!question]- EMCC6. For a continuous fiber composite, why is transverse modulus $E_{ct}$ barely higher than the matrix modulus $E_m$, whereas longitudinal modulus $E_{cl}$ is dominated by the fibers?
> Under transverse loading (isostress), load passes in series through matrix and fibers, so the compliant matrix governs total strain and keeps $E_{ct}$ close to $E_m$. Under longitudinal loading (isostrain), fibers and matrix stretch equally, so the much stiffer fibers carry most of the load ($F_f/F_m = E_f V_f / (E_m V_m)$).

> [!question]- EMCC7. Why must you use the seawater galvanic series rather than the standard EMF series when pairing commercial alloys like 304 stainless steel?
> The standard EMF series ranks pure metals in 1 M solutions of their own ions at $25^\circ\text{C}$ and ignores passivation. The galvanic series ranks real alloys in a real electrolyte (seawater), showing passive 304/316 near the noble end while active (film-damaged or crevice-starved) stainless drops beside carbon steel.

> [!question]- EMCC8. What do the three Pilling-Bedworth ratio (PBR) regimes ($< 1$, $1$ to $2$, and $> 2$) predict about a high-temperature oxide scale?
> $\text{PBR} < 1$ (e.g., MgO at 0.81) means the oxide occupies less volume than consumed metal, leaving a porous, cracked, non-protective film. $1 \le \text{PBR} \le 2$ (e.g., $\text{Al}_2\text{O}_3$ at 1.29) produces mild compression that keeps the scale adherent and protective. $\text{PBR} > 2$ builds excessive compressive stress that causes buckling and spalling.

> [!question]- EMCC9. By the galvanic area-ratio effect, why should fasteners always be more noble than the structural plates they join in seawater?
> Total anodic and cathodic currents are equal ($i_a A_a = i_c A_c$), so anodic current density scales as $i_a = i_c (A_c / A_a)$. If small fasteners are anodic to a large plate ($A_c/A_a \gg 1$), corrosion concentrates intensely on the fasteners and causes rapid failure; noble fasteners spread mild anodic attack thinly over the large plate.

> [!question]- EMCC10. What electrical role (anode or cathode) does the metal workpiece play in anodizing, electroplating, and cathodic protection?
> In anodizing, the workpiece is the anode in an acid bath so controlled oxidation thickens its protective oxide layer. In both electroplating and cathodic protection (sacrificial anode or impressed current), the workpiece is forced to act as the cathode so it is protected from oxidation.
