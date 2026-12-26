---
type: drill-set
generated: drill_to_md
drill: ref-refrigerants-ashrae-numbering
area: Power and Industrial Plant Engineering (PIPE)
subject: Refrigeration Systems
semester: 3rd Year - 2nd Semester
topic: "Refrigerants - ASHRAE Numbering, Properties, Safety Groups, Brines, and Phase-Out Protocols"
companion: "[[Refrigerants - ASHRAE Numbering, Properties, Safety Groups, Brines, and Phase-Out Protocols - Reviewer]]"
tags:
  - drill
---
# Refrigerants - ASHRAE Numbering, Properties, Safety Groups, Brines, and Phase-Out Protocols - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Refrigerants - ASHRAE Numbering, Properties, Safety Groups, Brines, and Phase-Out Protocols - Reviewer]].

## Formulas from memory

> [!question]- RF1F1. Valence balance for saturated open-chain halocarbons and hydrocarbons ($\text{C}_m\text{H}_n\text{F}_p\text{Cl}_q$)
> $$n + p + q = 2m + 2$$ where $m$ = carbon, $n$ = hydrogen, $p$ = fluorine, and $q$ = chlorine atoms (so $q = 2m + 2 - n - p$).

> [!question]- RF1F2. Valence balance for mono-unsaturated organics (1000-series HFOs/alkenes) and cyclic C-series compounds
> $$n + p + q = 2m$$ One carbon-carbon double bond or closed ring removes two single-bond sites, so $q = 2m - n - p$.

> [!question]- RF1F3. ASHRAE Standard 34 forward numbering rule for saturated organic compounds (000 to 300 series)
> $$\text{R-}(m-1)(n+1)(p)$$ Drop the leading zero when $m = 1$ (methane series); prefix `1` for one double bond (1000 series) or `C` for a cyclic ring.

> [!question]- RF1F4. ASHRAE Standard 34 reverse decoding rule (the 90-rule)
> $$\text{R-number} + 90 = [m][n][p]$$ Valid for 000 to 300 series (and the last three digits of 1000-series compounds). The three digits give C, H, and F counts in order.

> [!question]- RF1F5. ASHRAE Standard 34 numbering rule for 700-series inorganic refrigerants
> $$\text{R-}(700 + M)$$ where $M$ is the rounded molecular mass in $\text{kg/kmol}$ (e.g., $\text{NH}_3$: R-717, $\text{H}_2\text{O}$: R-718, $\text{CO}_2$: R-744).

> [!question]- RF1F6. Integrated Clausius-Clapeyron vapor-pressure relation between two saturation states
> $$\ln\left(\frac{P_2}{P_1}\right) = \frac{h_{fg}}{R}\left(\frac{1}{T_1} - \frac{1}{T_2}\right)$$ with absolute temperatures $T_1, T_2$ in K, $R = \bar{R}/M$ in $\text{kJ/(kg}\cdot\text{K)}$, and $h_{fg}$ in $\text{kJ/kg}$.

> [!question]- RF1F7. Trouton number (Badylkes thermodynamic similarity parameter) at the normal boiling point $T_s$
> $$q_{\text{Trouton}} = \frac{M(h_{fg})_s}{T_s}$$ where $T_s$ is the absolute normal boiling point in K and $(h_{fg})_s$ is latent heat at 1 atm in $\text{kJ/kg}$.

> [!question]- RF1F8. Volumetric refrigerating capacity (VRC) in terms of refrigerating effect $q_0$ and suction vapor specific volume $v_1$
> $$\text{VRC} = \frac{q_0}{v_1}$$ in $\text{kJ/m}^3$, where $q_0$ is in $\text{kJ/kg}$ and $v_1$ is in $\text{m}^3/\text{kg}$.

> [!question]- RF1F9. Suction vapor volume flow rate per ton of refrigeration ($\dot{V}/\text{TR}$) using $1\text{ TR} = 3.516\text{ kW}$
> $$\frac{\dot{V}}{\text{TR}} = \frac{3.516 \times 3600 \times v_1}{q_0} = \frac{12{,}657.6}{\text{VRC}}$$ in $\text{m}^3/(\text{h}\cdot\text{TR})$.

> [!question]- RF1F10. Component mole fraction $y_i$ and effective molecular mass $M_{\text{eff}}$ of a refrigerant blend from mass fractions $w_i$
> $$y_i = \frac{w_i/M_i}{\sum (w_j/M_j)}, \qquad M_{\text{eff}} = \frac{1}{\sum (w_j/M_j)}$$ with $M_i$ and $M_{\text{eff}}$ in $\text{kg/kmol}$.

> [!question]- RF1F11. Temperature glide $\Delta T_{\text{glide}}$ of a refrigerant blend at constant pressure, and sensible heat load of a secondary brine loop
> $$\Delta T_{\text{glide}} = t_D - t_B \quad \text{(at constant } P\text{)}, \qquad \dot{Q} = \dot{m} c_p \Delta T = \rho \dot{V} c_p \Delta T$$ with $\dot{Q}$ in kW, $c_p$ in $\text{kJ/(kg}\cdot\text{K)}$, and $\rho = 1000\cdot\text{SG}$ in $\text{kg/m}^3$.

> [!question]- RF1F12. Total Equivalent Warming Impact (TEWI) combining direct refrigerant emissions and indirect electrical emissions
> $$\text{TEWI} = \text{GWP}\cdot m\bigl[L\,n + (1 - \alpha_{\text{rec}})\bigr] + E_{\text{annual}}\,\beta\,n$$ in $\text{kg CO}_2\text{e}$, with charge $m$ in kg, annual leak fraction $L$, recovery fraction $\alpha_{\text{rec}}$, lifetime $n$ in yr, and grid factor $\beta$ in $\text{kg CO}_2/\text{kWh}$.


## Problems with fresh numbers

### RF1P1

A saturated open-chain halocarbon or hydrocarbon refrigerant has the molecular formula $\text{C}_{2}\text{H}_{4}\text{F}_{2}\text{Cl}_{0}$. Use atomic weights $\text{C} = 12.011$, $\text{H} = 1.008$, $\text{F} = 18.998$, and $\text{Cl} = 35.45\text{ kg/kmol}$.

> [!question]- Part 1. Find its numeric ASHRAE Standard 34 R-code (digits only, omitting the R- prefix).
> **Hint**
>
> $\text{R-code} = 100(m-1) + 10(n+1) + p$
>
> **Work**
>
> $\text{R-code} = 100(2 - 1) + 10(4 + 1) + 2 = 152$ (check: $152 + 90$ gives $m=2, n=4, p=2$ and $q = 2(2)+2-4-2 = 0$)
>
> **Answer:** $R-code = 152.0$

> [!question]- Part 2. Find the molar mass $M$ of this compound in $\text{kg/kmol}$.
> **Hint**
>
> $M = 12.011m + 1.008n + 18.998p + 35.45q$
>
> **Work**
>
> $M = 12.011(2) + 1.008(4) + 18.998(2) + 35.45(0) = 66.05\text{ kg/kmol}$
>
> **Answer:** $M = 66.05$ kg/kmol

### RF1P2

A 120 TR refrigeration plant ($1\text{ TR} = 3.516\text{ kW}$) uses a refrigerant with refrigerating effect $q_0 = 200.0\text{ kJ/kg}$ and compressor suction vapor specific volume $v_1 = 0.720\text{ m}^3/\text{kg}$.

> [!question]- Part 1. Find the refrigerant mass flow rate $\dot{m}$ ($\text{kg/s}$) and volumetric refrigerating capacity $\text{VRC}$ ($\text{kJ/m}^3$).
> **Hint**
>
> $\dot{m} = \dot{Q}_L/q_0$ and $\text{VRC} = q_0/v_1$
>
> **Work**
>
> $\dot{Q}_L = (120)(3.516) = 421.92\text{ kW}$; $\dot{m} = 421.92/200.0 = 2.110\text{ kg/s}$; $\text{VRC} = 200.0/0.720 = 277.8\text{ kJ/m}^3$
>
> **Answer:** $mdot = 2.110$ kg/s; $VRC = 277.8$ kJ/m^3

> [!question]- Part 2. Find the total suction volume flow rate $\dot{V}$ ($\text{m}^3/\text{s}$) and suction volume flow per ton $\dot{V}/\text{TR}$ ($\text{m}^3/(\text{h}\cdot\text{TR})$).
> **Hint**
>
> $\dot{V} = \dot{m}v_1$ and $\dot{V}/\text{TR} = 3600\,\dot{V}/\text{TR} = 12{,}657.6/\text{VRC}$
>
> **Work**
>
> $\dot{V} = (2.110)(0.720) = 1.519\text{ m}^3/\text{s}$; $\dot{V}/\text{TR} = (1.519)(3600)/120 = 45.57\text{ m}^3/(\text{h}\cdot\text{TR})$
>
> **Answer:** $Vdot = 1.519$ m^3/s; $Vdot/TR = 45.57$ m^3/(h*TR)

### RF1P3

A refrigerant has a normal boiling point of $t_s = -26{}^\circ\text{C}$ at $P_s = 1.01325\text{ bar}$, molar mass $M = 100\text{ kg/kmol}$, and latent heat of vaporization at 1 atm of $(h_{fg})_s = 190\text{ kJ/kg}$. Use $\bar{R} = 8.3145\text{ kJ/(kmol}\cdot\text{K)}$.

> [!question]- Part 1. Find the specific gas constant $R$ in $\text{kJ/(kg}\cdot\text{K)}$.
> **Hint**
>
> $R = \bar{R}/M$
>
> **Work**
>
> $R = 8.3145 / 100 = 0.08315\text{ kJ/(kg}\cdot\text{K)}$
>
> **Answer:** $R = 0.08315$ kJ/(kg*K)

> [!question]- Part 2. Using the integrated Clausius-Clapeyron relation, estimate the standing saturation pressure $P_{\text{est}}$ at an ambient temperature of $38{}^\circ\text{C}$ in bar.
> **Hint**
>
> $P_{\text{est}} = P_s \exp\left[\frac{(h_{fg})_s}{R}\left(\frac{1}{T_s} - \frac{1}{T_{\text{amb}}}\right)\right]$ with $T$ in K
>
> **Work**
>
> $T_s = 247.15\text{ K}$, $T_{\text{amb}} = 311.15\text{ K}$; $P_{\text{est}} = 1.01325\exp\left[\frac{190}{0.08315}\left(\frac{1}{247.15} - \frac{1}{311.15}\right)\right] = 6.79\text{ bar}$
>
> **Answer:** $P_est = 6.787$ bar

### RF1P4

A binary refrigerant blend consists of 37% by mass of Component 1 ($M_1 = 84.040\text{ kg/kmol}$) and 63% by mass of Component 2 ($M_2 = 120.02\text{ kg/kmol}$).

> [!question]- Part 1. Find the mole percentages of Component 1 ($y_1$) and Component 2 ($y_2$).
> **Hint**
>
> Take a 1 kg basis: $n_i = w_i/M_i$ and $y_i = n_i/(n_1 + n_2)$
>
> **Work**
>
> $n_1 = 37/(100 \times 84.040) = 0.004403\text{ kmol}$, $n_2 = 63/(100 \times 120.02) = 0.005249\text{ kmol}$, $n_{\text{tot}} = 0.009652\text{ kmol}$; $y_1 = 45.6\%$, $y_2 = 54.4\%$
>
> **Answer:** $y_1 = 45.62$ %; $y_2 = 54.38$ %

> [!question]- Part 2. Find the effective molecular mass $M_{\text{eff}}$ of the blend in $\text{kg/kmol}$.
> **Hint**
>
> $M_{\text{eff}} = 1 / (n_1 + n_2)$ on a 1 kg basis
>
> **Work**
>
> $M_{\text{eff}} = 1 / 0.009652 = 103.61\text{ kg/kmol}$
>
> **Answer:** $M_eff = 103.61$ kg/kmol

### RF1P5

A ternary R-407-family zeotropic blend contains 24% R-32 ($M = 52.024\text{ kg/kmol}$), 16% R-125 ($M = 120.02\text{ kg/kmol}$), and 60% R-134a ($M = 102.03\text{ kg/kmol}$) by mass.

> [!question]- Part 1. Find the mole percentages of R-32 ($y_{32}$) and R-134a ($y_{134a}$).
> **Hint**
>
> Use a 1 kg basis: $n_i = w_i/M_i$ and $y_i = 100\,n_i/n_{\text{tot}}$
>
> **Work**
>
> $n_{32} = 0.004613$, $n_{125} = 0.001333$, $n_{134a} = 0.005881$, $n_{\text{tot}} = 0.011827\text{ kmol}$; $y_{32} = 39.0\%$, $y_{134a} = 49.7\%$
>
> **Answer:** $y_32 = 39.01$ %; $y_134a = 49.72$ %

> [!question]- Part 2. Find the effective molecular mass $M_{\text{eff}}$ of the ternary blend in $\text{kg/kmol}$.
> **Hint**
>
> $M_{\text{eff}} = 1 / n_{\text{tot}}$
>
> **Work**
>
> $M_{\text{eff}} = 1 / 0.011827 = 84.55\text{ kg/kmol}$
>
> **Answer:** $M_eff = 84.55$ kg/kmol

### RF1P6

A 180 TR industrial chiller ($1\text{ TR} = 3.516\text{ kW}$) evaporates ammonia at $-12{}^\circ\text{C}$ and cools a $\text{CaCl}_2$ brine loop across a temperature drop of $\Delta T = 4.0\text{ K}$. The selected brine has $c_p = 3.55\text{ kJ/(kg}\cdot\text{K)}$ and $\text{SG} = 1.21$. A freeze margin of at least $6{}^\circ\text{C}$ below the evaporator temperature is required.

> [!question]- Part 1. Find the maximum allowable brine freezing temperature $T_{\text{freeze,max}}$ in ${}^\circ\text{C}$.
> **Hint**
>
> $T_{\text{freeze,max}} = T_{\text{evap}} - \text{margin}$
>
> **Work**
>
> $T_{\text{freeze,max}} = (-12) - 6 = -18.0{}^\circ\text{C}$
>
> **Answer:** $T_freeze,max = -18.00$ degC

> [!question]- Part 2. Find the required brine mass flow rate $\dot{m}_{\text{brine}}$ ($\text{kg/s}$) and volumetric flow rate $\dot{V}_{\text{brine}}$ ($\text{L/s}$).
> **Hint**
>
> $\dot{m} = \dot{Q}/(c_p\Delta T)$ and $\dot{V} = \dot{m}/\rho$ with $\rho = 1000\cdot\text{SG}$
>
> **Work**
>
> $\dot{Q} = (180)(3.516) = 632.88\text{ kW}$; $\dot{m}_{\text{brine}} = 632.88/(3.55 \times 4.0) = 44.57\text{ kg/s}$; $\dot{V}_{\text{brine}} = 44.57/1.21 = 36.83\text{ L/s}$
>
> **Answer:** $mdot_brine = 44.57$ kg/s; $Vdot_brine = 36.83$ L/s

> [!question]- Part 3. Find the volumetric flow rate in $\text{m}^3/\text{h}$ and the percent increase in mass flow rate compared with chilled water ($c_{p,w} = 4.1868\text{ kJ/(kg}\cdot\text{K)}$) over the same $\Delta T$.
> **Hint**
>
> $\dot{V}_{\text{m}^3/\text{h}} = 3.6\,\dot{V}_{\text{L/s}}$ and $\%\text{ increase} = (c_{p,w}/c_p - 1)\times 100$
>
> **Work**
>
> $\dot{V} = (36.83)(3.6) = 132.60\text{ m}^3/\text{h}$; $\dot{m}_w = 37.79\text{ kg/s}$, increase $= (44.57/37.79 - 1)\times 100 = 17.9\%$
>
> **Answer:** $Vdot (m^3/h) = 132.60$ m^3/h; $Mass flow increase = 17.94$ %

### RF1P7

A 110 kW commercial chiller runs 2250 h/yr over a 20-year service life on a power grid with $\beta = 0.75\text{ kg CO}_2/\text{kWh}$. It holds $m = 16\text{ kg}$ of refrigerant ($\text{GWP} = 675$) at seasonal $\text{COP} = 2.8$, with an annual leak rate $L = 4\%/\text{yr}$ and end-of-life recovery $\alpha_{\text{rec}} = 65\%$.

> [!question]- Part 1. Find the direct refrigerant emissions and indirect electrical emissions in metric tons of $\text{CO}_2\text{e}$ ($\text{t CO}_2\text{e}$).
> **Hint**
>
> $\text{Direct} = \text{GWP}\cdot m[Ln + (1-\alpha_{\text{rec}})]/1000$; $\text{Indirect} = (\dot{Q}/\text{COP})(\text{hrs})\beta n/1000$
>
> **Work**
>
> $\text{Direct} = (675)(16)[(0.04)(20) + (1 - 0.65)]/1000 = 12.42\text{ t CO}_2\text{e}$; $E_{\text{annual}} = (110/2.8)(2250) = 88,392.9\text{ kWh/yr}$; $\text{Indirect} = (88,392.9)(0.75)(20)/1000 = 1,325.9\text{ t CO}_2\text{e}$
>
> **Answer:** $Direct = 12.42$ t CO2e; $Indirect = 1,325.9$ t CO2e

> [!question]- Part 2. Find the total lifetime TEWI ($\text{t CO}_2\text{e}$) and the indirect share (%).
> **Hint**
>
> $\text{TEWI} = \text{Direct} + \text{Indirect}$ and $\text{Share} = 100\times\text{Indirect}/\text{TEWI}$
>
> **Work**
>
> $\text{TEWI} = 12.42 + 1,325.9 = 1,338.3\text{ t CO}_2\text{e}$; indirect share $= (1,325.9/1,338.3)\times 100 = 99.1\%$
>
> **Answer:** $TEWI = 1,338.3$ t CO2e; $Indirect share = 99.07$ %


## Terms

> [!question]- RF1T1. Primary refrigerant vs. secondary refrigerant (secondary coolant)
> A primary refrigerant absorbs latent heat ($h_{fg}$) by boiling inside the cycle (R-134a, R-717). A secondary refrigerant is cooled in a central chiller and pumped out to absorb sensible heat ($c_p\Delta T$) without changing phase (chilled water, brines, glycols).

> [!question]- RF1T2. Distinction among CFCs, HCFCs, HFCs, and HFOs
> CFCs contain C, Cl, F with no H (high ODP, banned). HCFCs add H (low ODP, transitional). HFCs have no Cl (zero ODP, high GWP). HFOs are unsaturated chlorine-free fluids with a $\text{C}=\text{C}$ double bond (zero ODP, $\text{GWP} < 1$).

> [!question]- RF1T3. Normal boiling point (NBP) of a refrigerant
> The saturation temperature at $1\text{ atm}$ ($1.01325\text{ bar}$). Low NBP ($<-25{}^\circ\text{C}$) gives high pressure and small suction volume; high NBP ($>0{}^\circ\text{C}$) gives low/vacuum pressure and large suction volume.

> [!question]- RF1T4. ASHRAE Standard 34 toxicity classes A and B
> Class A (lower toxicity) has an 8-hour Occupational Exposure Limit $\text{OEL} \ge 400\text{ ppm}$ by volume; Class B (higher toxicity) has $\text{OEL} < 400\text{ ppm}$.

> [!question]- RF1T5. ASHRAE Standard 34 flammability classes 1, 2L, 2, and 3
> Class 1: no flame propagation. Class 2L (mildly flammable): $\text{LFL} > 0.10\text{ kg/m}^3$, heat of combustion $< 19\text{ MJ/kg}$, and burning velocity $v_b \le 10\text{ cm/s}$. Class 2: same LFL and heat limits with $v_b > 10\text{ cm/s}$. Class 3: $\text{LFL} \le 0.10\text{ kg/m}^3$ or heat of combustion $\ge 19\text{ MJ/kg}$.

> [!question]- RF1T6. Zeotropic blend (400-series) vs. azeotropic blend (500-series)
> Zeotropic blends (400-series, e.g., R-407C, R-410A) have $\Delta T_{\text{glide}} = t_D - t_B > 0$ and fractionate on vapor leaks. Azeotropic blends (500-series, e.g., R-502, R-507A, R-513A) have $y_V = x_L$, $\Delta T_{\text{glide}} = 0$, and boil isothermally like a pure fluid.

> [!question]- RF1T7. Fractionation in a refrigerant blend
> The shift in blend composition when the more volatile (lower-boiling) component escapes preferentially during a vapor-phase leak or vapor-phase charging of a zeotropic (400-series) mixture.

> [!question]- RF1T8. Eutectic point of a salt-water brine (with values for $\text{CaCl}_2$ and $\text{NaCl}$)
> The unique salt concentration giving the lowest possible freezing temperature: $29.9\text{ wt\%}$ at $-55.0{}^\circ\text{C}$ for $\text{CaCl}_2$, and $23.3\text{ wt\%}$ at $-21.1{}^\circ\text{C}$ for $\text{NaCl}$.

> [!question]- RF1T9. Ozone Depletion Potential (ODP) and Global Warming Potential (GWP) reference baselines
> ODP measures stratospheric ozone degradation per unit mass relative to R-11 ($\text{ODP} = 1.0$). GWP measures 100-year infrared heat trapping per unit mass relative to carbon dioxide, $\text{CO}_2$ ($\text{GWP} = 1.0$).

> [!question]- RF1T10. Roles of the Montreal Protocol (1987), Kyoto Protocol (1997), and Kigali Amendment (2016)
> Montreal phases out ozone-depleting substances (CFCs and HCFCs). Kyoto lists HFCs among six regulated greenhouse gases. Kigali amends Montreal to phase down high-GWP HFCs by 80% to 85% (Philippine freeze 2024, 80% cut by 2045).


## Theory check

> [!question]- RF1C1. Why should a refrigerant's normal boiling point (NBP) be lower than the required evaporator temperature?
> Having $\text{NBP} < T_{\text{evap}}$ keeps the evaporator pressure above $1\text{ atm}$ ($P_e > 1\text{ atm}$). Operating under vacuum risks drawing air and moisture into the system through seals and joints, which raises head pressure and causes moisture choking.

> [!question]- RF1C2. Ammonia's latent heat ($q_0 \approx 1103\text{ kJ/kg}$) is nearly seven times R-22's ($163\text{ kJ/kg}$). Why does ammonia not need a seven-times smaller compressor?
> Ammonia's suction vapor specific volume ($0.512\text{ m}^3/\text{kg}$) is also nearly seven times larger than R-22's ($0.0775\text{ m}^3/\text{kg}$), so their volumetric refrigerating capacities and suction volumes per ton ($6.12$ vs. $6.67\text{ m}^3/(\text{h}\cdot\text{TR})$) are nearly equal.

> [!question]- RF1C3. Why does a 300 TR R-123 chiller use a centrifugal compressor while a 300 TR R-717 plant uses screw or reciprocating compressors?
> R-123 has a high NBP ($+27.8{}^\circ\text{C}$) and very large suction volume per ton ($79.3\text{ m}^3/(\text{h}\cdot\text{TR})$), matching wide centrifugal impeller passages. R-717 has a low NBP ($-33.3{}^\circ\text{C}$) and compact suction volume ($6.12\text{ m}^3/(\text{h}\cdot\text{TR})$), suited to positive-displacement compressors.

> [!question]- RF1C4. Why is ammonia (R-717) barred from standard hermetic compressors and direct-expansion comfort AC coils?
> First, moist ammonia corrodes copper, brass, and bronze, destroying copper motor windings (ammonia requires steel or iron piping). Second, ammonia is ASHRAE safety class B2L (higher toxicity, mildly flammable), restricting it to industrial machinery rooms.

> [!question]- RF1C5. Match the refrigerant family to its required lubricant: CFCs/HCs, HCFCs (R-22), stationary HFCs/HFOs, automotive HFC/HFO, and R-717.
> CFCs and HCs use mineral oil (MO); R-22 uses MO or alkylbenzene (AB); stationary HFCs/HFOs require hygroscopic polyol ester (POE); automotive open compressors use polyalkylene glycol (PAG); immiscible R-717 requires a discharge oil separator.

> [!question]- RF1C6. How do a halide torch and a burning sulfur candle indicate leaks, and why does a halide torch fail on R-134a?
> A halide torch flame turns bluish-green for chlorinated halocarbons (CFC/HCFC); a burning sulfur candle produces dense white ammonium sulfite fumes for ammonia (R-717). Because R-134a contains no chlorine, it does not trigger the halide torch reaction reliably.

> [!question]- RF1C7. Why must 400-series zeotropic blends such as R-407C always be charged in the liquid phase rather than the vapor phase?
> In a zeotropic blend, the equilibrium vapor is richer in the more volatile component ($y_V \ne x_L$). Drawing vapor preferentially pulls out lighter R-32, causing fractionation and leaving an off-spec mixture in both the cylinder and the system.

> [!question]- RF1C8. What happens if an operator adds extra salt to push an NaCl brine from 20 wt% to 25 wt% hoping for a lower freezing point?
> It crosses the NaCl eutectic point ($23.3\text{ wt\%}$ at $-21.1{}^\circ\text{C}$) into the hypereutectic region, where the crystallization temperature actually rises to $-8.8{}^\circ\text{C}$ and solid salt precipitates out, clogging tubes and valves.

> [!question]- RF1C9. Why does R-744 ($\text{CO}_2$) operate on a transcritical cycle in Philippine ambient temperatures, and why is propylene glycol chosen over ethylene glycol in food plants?
> $\text{CO}_2$ has a critical temperature of only $31.1{}^\circ\text{C}$, below tropical outdoor air ($32\text{-}40{}^\circ\text{C}$), so heat rejection occurs above critical pressure in a gas cooler without condensation. Propylene glycol is food-grade (GRAS/non-toxic), whereas ethylene glycol is toxic.
