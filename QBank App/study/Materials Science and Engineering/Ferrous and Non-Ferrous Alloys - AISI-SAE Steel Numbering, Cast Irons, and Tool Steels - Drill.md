---
type: drill-set
generated: drill_to_md
drill: mat-ferrous-and-non-ferrous-alloys-aisi
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Materials Science and Engineering
semester: 3rd Year - 2nd Semester
topic: "Ferrous and Non-Ferrous Alloys - AISI-SAE Steel Numbering, Cast Irons, and Tool Steels"
companion: "[[Ferrous and Non-Ferrous Alloys - AISI-SAE Steel Numbering, Cast Irons, and Tool Steels - Reviewer]]"
tags:
  - drill
---
# Ferrous and Non-Ferrous Alloys - AISI-SAE Steel Numbering, Cast Irons, and Tool Steels - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Ferrous and Non-Ferrous Alloys - AISI-SAE Steel Numbering, Cast Irons, and Tool Steels - Reviewer]].

## Formulas from memory

> [!question]- FA1F1. IIW Carbon Equivalent ($\text{CE}_{\text{IIW}}$) for steel weldability and its three weldability brackets
> $$\text{CE}_{\text{IIW}} = \%\text{C} + \frac{\%\text{Mn}}{6} + \frac{\%\text{Cr} + \%\text{Mo} + \%\text{V}}{5} + \frac{\%\text{Ni} + \%\text{Cu}}{15}$$ Brackets: $\le 0.35\%$ readily weldable; $0.35\% < \text{CE}_{\text{IIW}} \le 0.45\%$ moderate (preheat thick sections); $> 0.45\%$ poor (strict preheat and PWHT).

> [!question]- FA1F2. Empirical Brinell hardness (HB) to ultimate tensile strength (UTS) correlation for carbon and low-alloy steels
> $$\text{UTS}\;(\text{MPa}) \approx 3.45 \times \text{HB}, \qquad \text{UTS}\;(\text{ksi}) \approx 0.50 \times \text{HB}$$ Valid for carbon and low-alloy steels up to roughly $\text{HB} \le 500$.

> [!question]- FA1F3. Cast Iron Carbon Equivalent ($\text{CE}_{\text{cast}}$) and the eutectic benchmark
> $$\text{CE}_{\text{cast}} = \%\text{C} + \frac{\%\text{Si} + \%\text{P}}{3}$$ Compare to $4.30\%$: $< 4.30\%$ hypoeutectic, $= 4.30\%$ eutectic, $> 4.30\%$ hypereutectic.

> [!question]- FA1F4. Shifted eutectic carbon concentration ($C_{\text{eut}}$) for a cast iron containing silicon and phosphorus
> $$C_{\text{eut}} = 4.30 - \frac{\%\text{Si} + \%\text{P}}{3}$$ in $\text{wt\% C}$.

> [!question]- FA1F5. Tungsten Equivalent ($\text{W}_{\text{eq}}$) used to compare tungsten and molybdenum high-speed steels
> $$\text{W}_{\text{eq}} = \%\text{W} + 2\,\%\text{Mo}$$ in $\text{wt\%}$ equivalent tungsten ($1\text{ wt\% Mo}$ gives roughly the same carbide volume fraction as $2\text{ wt\% W}$).

> [!question]- FA1F6. Schaeffler Chromium Equivalent ($\text{Cr}_{\text{eq}}$) for stainless steels
> $$\text{Cr}_{\text{eq}} = \%\text{Cr} + \%\text{Mo} + 1.5\,\%\text{Si} + 0.5\,\%\text{Nb}$$ in $\text{wt\%}$ (horizontal axis of the Schaeffler constitution diagram).

> [!question]- FA1F7. Schaeffler Nickel Equivalent ($\text{Ni}_{\text{eq}}$) for stainless steels
> $$\text{Ni}_{\text{eq}} = \%\text{Ni} + 30\,\%\text{C} + 0.5\,\%\text{Mn}$$ in $\text{wt\%}$ (vertical axis of the Schaeffler constitution diagram).

> [!question]- FA1F8. Specific yield strength and specific stiffness with standard SI units
> Specific yield strength $= \dfrac{\sigma_y}{\rho}$ in $\text{kN}\cdot\text{m/kg}$ (when $\sigma_y$ is in MPa and $\rho$ in $\text{kg/m}^3$, multiply $\sigma_y/\rho$ by $10^3$); specific stiffness $= \dfrac{E}{\rho}$ in $\text{MN}\cdot\text{m/kg}$.

> [!question]- FA1F9. Minimum mass of an equal-load tension rod of length $L$, load $F$, and yield safety factor $\text{FS}$
> $$m = \rho A L = (F \cdot \text{FS} \cdot L)\left(\frac{\rho}{\sigma_y}\right)$$ with $F$ in N, $L$ in m, $\sigma_y$ in Pa, $\rho$ in $\text{kg/m}^3$, and $m$ in kg.

> [!question]- FA1F10. Weight percent ($w_i$) to atomic percent ($\text{at\%}$) conversion for component B in a binary alloy A-B
> $$\text{at\% B} = \frac{w_B / A_B}{w_A / A_A + w_B / A_B} \times 100\%$$ where $w_A, w_B$ are weight percents and $A_A, A_B$ are atomic weights in $\text{g/mol}$.


## Problems with fresh numbers

### FA1P1

An alloy steel plate has the following ladle analysis: 0.46% C, 1.35% Mn, 0.15% Cr, 0.30% Mo, and 1.60% Ni (with negligible V and Cu).

> [!question]- Part 1. Compute the IIW carbon equivalent ($\text{CE}_{\text{IIW}}$) in percent.
> **Hint**
>
> $\text{CE}_{\text{IIW}} = \%\text{C} + \frac{\%\text{Mn}}{6} + \frac{\%\text{Cr} + \%\text{Mo} + \%\text{V}}{5} + \frac{\%\text{Ni} + \%\text{Cu}}{15}$
>
> **Work**
>
> $\text{CE}_{\text{IIW}} = 0.46 + \frac{1.35}{6} + \frac{0.15 + 0.30}{5} + \frac{1.60}{15} = 0.882\%$
>
> **Answer:** $CE_IIW = 0.8817$ %

### FA1P2

A quenched-and-tempered low-alloy steel gear blank has a measured Brinell hardness of $\text{HB} = 170$.

> [!question]- Part 1. Estimate its ultimate tensile strength in MPa.
> **Hint**
>
> $\text{UTS}\;(\text{MPa}) \approx 3.45 \times \text{HB}$
>
> **Work**
>
> $\text{UTS} = 3.45 \times 170 = 586.5\text{ MPa}$
>
> **Answer:** $UTS_MPa = 586.5$ MPa

> [!question]- Part 2. Estimate its ultimate tensile strength in ksi.
> **Hint**
>
> $\text{UTS}\;(\text{ksi}) \approx 0.50 \times \text{HB}$
>
> **Work**
>
> $\text{UTS} = 0.50 \times 170 = 85.0\text{ ksi}$
>
> **Answer:** $UTS_ksi = 85.00$ ksi

### FA1P3

A foundry cast iron melt assays 3.25% C, 1.30% Si, and 0.05% P.

> [!question]- Part 1. Compute the cast iron carbon equivalent ($\text{CE}_{\text{cast}}$) in percent.
> **Hint**
>
> $\text{CE}_{\text{cast}} = \%\text{C} + \frac{\%\text{Si} + \%\text{P}}{3}$
>
> **Work**
>
> $\text{CE}_{\text{cast}} = 3.25 + \frac{1.30 + 0.05}{3} = 3.700\%$
>
> **Answer:** $CE_cast = 3.700$ %

> [!question]- Part 2. Determine the shifted eutectic carbon concentration ($C_{\text{eut}}$) in wt% C.
> **Hint**
>
> $C_{\text{eut}} = 4.30 - \frac{\%\text{Si} + \%\text{P}}{3}$
>
> **Work**
>
> $C_{\text{eut}} = 4.30 - \frac{1.30 + 0.05}{3} = 3.850\text{ wt\% C}$
>
> **Answer:** $C_eut = 3.850$ wt% C

### FA1P4

A solid ASTM Class 30 gray cast iron machine bed measures 2.30 m long by 0.75 m wide by 0.13 m thick. Take the density of gray cast iron as $\rho = 7100\text{ kg/m}^3$ and $g = 9.81\text{ m/s}^2$.

> [!question]- Part 1. Calculate the mass of the machine bed in kg.
> **Hint**
>
> $V = L \times W \times t$, then $m = \rho V$.
>
> **Work**
>
> $V = (2.30)(0.75)(0.13) = 0.2242\text{ m}^3$; $m = (7100)(0.2242) = 1,592.2\text{ kg}$
>
> **Answer:** $m = 1,592.2$ kg

> [!question]- Part 2. Calculate the weight of the machine bed in kN.
> **Hint**
>
> $W = mg / 1000$ for kN.
>
> **Work**
>
> $W = \frac{(1,592.2)(9.81)}{1000} = 15.62\text{ kN}$
>
> **Answer:** $W = 15.62$ kN

### FA1P5

A high-speed tool steel grade contains 7.5 wt% tungsten (W) and 2.5 wt% molybdenum (Mo), along with 4.0 wt% Cr and 2.0 wt% V.

> [!question]- Part 1. Calculate its tungsten equivalent ($\text{W}_{\text{eq}}$) in percent.
> **Hint**
>
> $\text{W}_{\text{eq}} = \%\text{W} + 2\,\%\text{Mo}$
>
> **Work**
>
> $\text{W}_{\text{eq}} = 7.5 + 2(2.5) = 12.5\%$
>
> **Answer:** $W_eq = 12.50$ %

### FA1P6

A stainless steel weld deposit contains 20.0% Cr, 0.5% Mo, 0.3% Si, 0.0% Nb, 9.0% Ni, 0.05% C, and 1.2% Mn.

> [!question]- Part 1. Compute the Schaeffler chromium equivalent ($\text{Cr}_{\text{eq}}$) in percent.
> **Hint**
>
> $\text{Cr}_{\text{eq}} = \%\text{Cr} + \%\text{Mo} + 1.5\,\%\text{Si} + 0.5\,\%\text{Nb}$
>
> **Work**
>
> $\text{Cr}_{\text{eq}} = 20.0 + 0.5 + 1.5(0.3) + 0.5(0.0) = 20.95\%$
>
> **Answer:** $Cr_eq = 20.95$ %

> [!question]- Part 2. Compute the Schaeffler nickel equivalent ($\text{Ni}_{\text{eq}}$) in percent.
> **Hint**
>
> $\text{Ni}_{\text{eq}} = \%\text{Ni} + 30\,\%\text{C} + 0.5\,\%\text{Mn}$
>
> **Work**
>
> $\text{Ni}_{\text{eq}} = 9.0 + 30(0.05) + 0.5(1.2) = 11.10\%$
>
> **Answer:** $Ni_eq = 11.10$ %

### FA1P7

A 2.60 m long tension tie rod must carry a steady axial load of $F = 130\text{ kN}$ with a safety factor of $\text{FS} = 2.5$ against yielding. The candidate structural alloy has yield strength $\sigma_y = 660\text{ MPa}$ and density $\rho = 7850\text{ kg/m}^3$.

> [!question]- Part 1. Compute the specific yield strength ($\sigma_y / \rho$) in $\text{kN}\cdot\text{m/kg}$.
> **Hint**
>
> $\sigma_y / \rho = (\sigma_y \text{ in MPa}) \times 1000 / (\rho \text{ in kg/m}^3)$
>
> **Work**
>
> $\frac{\sigma_y}{\rho} = \frac{660 \times 1000}{7850} = 84.1\text{ kN}\cdot\text{m/kg}$
>
> **Answer:** $sigma_y/rho = 84.08$ kN*m/kg

> [!question]- Part 2. Find the required cross-sectional area $A$ in $\text{mm}^2$.
> **Hint**
>
> $A = \frac{F \cdot \text{FS}}{\sigma_y}$ (with $F$ in kN and $\sigma_y$ in MPa, $A = 1000 F \cdot \text{FS} / \sigma_y$ in $\text{mm}^2$).
>
> **Work**
>
> $F_{\text{des}} = (130)(2.5) = 325.0\text{ kN}$; $A = \frac{325.0 \times 1000}{660} = 492.4\text{ mm}^2$
>
> **Answer:** $A = 492.4$ mm^2

> [!question]- Part 3. Find the resulting mass $m$ of the tie rod in kg.
> **Hint**
>
> $m = \rho A L$ (convert $A$ from $\text{mm}^2$ to $\text{m}^2$ by dividing by $10^6$).
>
> **Work**
>
> $m = (7850)(492.4 \times 10^{-6})(2.60) = 10.05\text{ kg}$
>
> **Answer:** $m = 10.05$ kg

### FA1P8

A copper-zinc brass alloy contains 58 wt% Cu and 42 wt% Zn. Take atomic weights as $A_{\text{Cu}} = 63.55\text{ g/mol}$ and $A_{\text{Zn}} = 65.38\text{ g/mol}$.

> [!question]- Part 1. Compute the atomic percent of zinc ($\text{at\% Zn}$).
> **Hint**
>
> Use a $100\text{ g}$ basis: $n_{\text{Cu}} = w_{\text{Cu}}/A_{\text{Cu}}$, $n_{\text{Zn}} = w_{\text{Zn}}/A_{\text{Zn}}$, then $\text{at\% Zn} = \frac{n_{\text{Zn}}}{n_{\text{Cu}} + n_{\text{Zn}}} \times 100\%$.
>
> **Work**
>
> $n_{\text{Cu}} = \frac{58}{63.55} = 0.9127\text{ mol}$, $n_{\text{Zn}} = \frac{42}{65.38} = 0.6424\text{ mol}$; $\text{at\% Zn} = \frac{0.6424}{0.9127 + 0.6424} \times 100\% = 41.31\text{ at\%}$
>
> **Answer:** $at% Zn = 41.31$ at%


## Terms

> [!question]- FA1T1. Pig iron
> Raw blast-furnace iron saturated with $3.5\text{ to }4.5\text{ wt\% C}$ and $1\text{ to }3\text{ wt\% Si}$; too brittle for direct structural use, it is refined into steel in a BOF/EAF or remelted into cast iron in a cupola or induction furnace.

> [!question]- FA1T2. Wrought iron
> Puddled iron with $< 0.08\text{ to }0.10\text{ wt\% C}$ interlaced with $1\text{ to }3\text{ wt\%}$ mechanically entrained fibrous iron-silicate slag stringers, giving high ductility, easy forge-welding, and good atmospheric corrosion resistance.

> [!question]- FA1T3. Hot shortness (red shortness)
> Cracking and brittleness during hot rolling or forging caused by sulfur forming low-melting iron sulfide ($\text{FeS}$) films at grain boundaries; prevented by adding manganese to bind sulfur as harmless $\text{MnS}$.

> [!question]- FA1T4. Cold shortness
> Brittleness in steel at room or low temperature caused by excess phosphorus dissolved in ferrite; phosphorus is normally held below $0.04\text{ wt\%}$ except in `12xx` free-machining and weathering steels.

> [!question]- FA1T5. Gray cast iron
> Slowly cooled, silicon-rich ($1.0\text{ to }2.8\%\text{ Si}$) cast iron whose carbon precipitates as sharp, interconnected graphite flakes; brittle in tension ($< 1\%$ elongation) but has compressive strength $3\text{ to }4\times$ its tensile strength, high vibration damping, and easy machinability.

> [!question]- FA1T6. Ductile (nodular / SG) cast iron
> Cast iron inoculated with trace magnesium ($0.03\text{ to }0.05\%$) or cerium in a low-sulfur melt just before pouring so graphite forms isolated spheres (nodules), removing flake stress concentrators and delivering steel-like strength and ductility.

> [!question]- FA1T7. Malleable cast iron
> Cast iron first poured as brittle white iron (all carbon in $\text{Fe}_3\text{C}$) and then given a long solid-state graphitizing anneal ($800\text{ to }950^\circ\text{C}$ for $24\text{ to }50\text{ h}$) to convert cementite into irregular temper-carbon rosettes.

> [!question]- FA1T8. Secondary hardening (in high-speed steel)
> Precipitation of fine coherent tungsten, molybdenum, and vanadium alloy carbides ($\text{M}_2\text{C}, \text{MC}$) when HSS is tempered near $540\text{ to }560^\circ\text{C}$, raising hardness back to $64\text{ to }66\text{ HRC}$ and sustaining red (hot) hardness up to $\sim 590^\circ\text{C}$.

> [!question]- FA1T9. Sensitization (weld decay)
> Intergranular corrosion in unstabilized austenitic stainless steel held between $450^\circ\text{C}$ and $850^\circ\text{C}$ (such as a weld HAZ), where $\text{Cr}_{23}\text{C}_6$ precipitates at grain boundaries and depletes adjacent chromium below $10.5\text{ wt\%}$.

> [!question]- FA1T10. Babbitt metal
> Tin-base or lead-base bearing alloy containing antimony and copper whose hard $\text{SbSn}$ cuboids sit inside a soft, conformable matrix that carries journal loads and embeds dirt particles without scoring the steel shaft.


## Theory check

> [!question]- FA1C1. How do you decode an AISI-SAE code like `4140H` or `52100`, and what do UNS prefixes `G` and `H` mean?
> First two digits name the alloy family (`41` = Cr-Mo, `52` = high-Cr bearing steel); last two digits (or last three in five-digit codes) give nominal carbon in points (`40` = $0.40\%\text{ C}$, `100` = $1.00\%\text{ C}$); suffix `H` guarantees Jominy hardenability limits. In UNS, `G` denotes standard AISI-SAE carbon/alloy steel (`UNS G41400`) and `H` denotes the H-band grade (`UNS H41400`).

> [!question]- FA1C2. How do austenite stabilizers versus ferrite stabilizers shift the eutectoid temperature ($A_1$) and eutectoid carbon content?
> Austenite stabilizers ($\text{Ni}, \text{Mn}$) lower $A_1$ below $727^\circ\text{C}$, whereas ferrite stabilizers ($\text{Cr}, \text{Mo}, \text{W}, \text{V}, \text{Si}, \text{Ti}$) raise $A_1$ above $727^\circ\text{C}$. Every common alloying element lowers the eutectoid carbon content below $0.76\text{ wt\% C}$.

> [!question]- FA1C3. If a solid AISI 1030 shaft is remachined to the exact same dimensions from quenched-and-tempered AISI 4340, what happens to its mass, elastic stiffness, and yield strength?
> Its mass and elastic stiffness remain virtually unchanged because all plain-carbon and low-alloy steels share essentially the same density ($\rho \approx 7850\text{ kg/m}^3$) and Young's modulus ($E \approx 200\text{ to }207\text{ GPa}$), while its yield strength and hardenability increase sharply.

> [!question]- FA1C4. What is the carbon boundary between steel and cast iron, and what do ASTM A48 `Class 30` and ASTM A536 `65-45-12` specify?
> Modern phase diagrams set the steel/cast iron boundary at $2.14\text{ wt\% C}$ (older handbooks and PRC board keys often use $2.0\text{ wt\% C}$). ASTM A48 `Class 30` gray iron guarantees $30\text{ ksi}$ minimum tensile strength, while ASTM A536 `65-45-12` ductile iron specifies $65\text{ ksi}$ min UTS, $45\text{ ksi}$ min yield strength, and $12\%$ min elongation.

> [!question]- FA1C5. Why does `AISI M2` HSS retain cutting hardness near $550^\circ\text{C}$ while `AISI W1` plain-carbon tool steel softens above $200^\circ\text{C}$, and what is `18-4-1` (`T1`)?
> `W1` relies on $\text{Fe}_3\text{C}$, which coarsens rapidly above $200^\circ\text{C}$ via fast carbon diffusion, whereas `M2` ($6\%\text{ W}, 5\%\text{ Mo}, 4\%\text{ Cr}, 2\%\text{ V}$) forms fine alloy carbides during secondary hardening whose heavy solute atoms diffuse slowly up to $\sim 590^\circ\text{C}$. `18-4-1` (`AISI T1`) is $18\%\text{ W}, 4\%\text{ Cr}, 1\%\text{ V}$.

> [!question]- FA1C6. Which stainless steel families are magnetic or quench-hardenable, and why is `AISI 316L` chosen over `304` for welded coastal brine tanks?
> Only annealed austenitic (`300`-series) stainless steels are non-magnetic, and only martensitic (`410, 420, 440C`) grades harden by quenching (PH grades harden by aging); ferritic (`430`), martensitic, and duplex (`2205`) are all magnetic. `316L` adds $2\text{ to }3\%\text{ Mo}$ to resist chloride pitting and caps carbon at $\le 0.03\%$ (`L`) to prevent weld decay.

> [!question]- FA1C7. Name the three copper-alloy naming traps and distinguish heat-treatable from non-heat-treatable AA wrought aluminum series.
> Commercial bronze ($90\text{Cu}-10\text{Zn}$) and manganese bronze are actually brasses, and German (nickel) silver ($\text{Cu}-\text{Ni}-\text{Zn}$) contains zero silver. Heat-treatable AA aluminum series are `2xxx` (Cu), `6xxx` (Mg-Si), and `7xxx` (Zn) with `T` tempers (`T4`, `T6`); non-heat-treatable series are `1xxx`, `3xxx`, and `5xxx` strengthened by cold work (`H` tempers).

> [!question]- FA1C8. Distinguish the lightest elemental metal from the lightest commercial structural metal, and explain why `Ti-6Al-4V` beats `Mg AZ91D` in equal-load tension-rod mass.
> Lithium ($530\text{ kg/m}^3$) is the lightest elemental metal, whereas magnesium ($1740\text{ kg/m}^3$) is the lightest commercial structural metal. Equal-load tension-rod mass scales with $\rho/\sigma_y$, so `Ti-6Al-4V` ($\sigma_y/\rho \approx 198.6\text{ kN}\cdot\text{m/kg}$) produces a much lighter rod than `Mg AZ91D` ($88.4\text{ kN}\cdot\text{m/kg}$) despite having more than twice the density.
