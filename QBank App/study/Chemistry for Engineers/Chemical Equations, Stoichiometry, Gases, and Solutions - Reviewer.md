---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Chemistry for Engineers
topic: "Chemistry"
drill: chem-chemical-equations-stoichiometry
board-subject: MESL
tags:
  - chemistry-for-engineers
  - stoichiometry
  - chemical-equations
  - gases
  - solutions
  - reviewer
---

# Chemical Equations, Stoichiometry, Gases, and Solutions - Reviewer

> [!abstract] What this lesson asks for
> - Compute formula weight, moles, particle counts, and solid or liquid volumes via Avogadro's number.
> - Write ionic formulas (criss-cross), balance equations, and classify the five inorganic reaction types using the activity series.
> - Solve percent composition, empirical/molecular formulas, limiting reactants, excess leftovers, and percent yield.
> - Apply ideal gas laws, STP molar volume, gas identification ($R$, $M$), Dalton's law, Graham's law, and compressibility $Z$.
> - Compute and convert $\% \text{w/w}$, $M$, $m$, $N$, $X_i$, dilution, and colligative freezing or boiling shifts.

Full treatment, derivations, and every worked step: [[Chemical Equations, Stoichiometry, Gases, and Solutions]].

## 1. Terms

- **Formula weight (FW) vs. molecular weight (MW):** FW sums atomic weights in an ionic formula unit ($\text{NaCl}$, $\text{Ca(NO}_3)2$); MW applies to discrete covalent molecules ($\text{CO}$, $\text{C}{12}\text{H}_{22}\text{O}_{11}$). Molar mass $M$ ($\text{g/mol}$ or $\text{kg/kmol}$) shares the same number for both.
- **Mole ($\text{mol}$) and $N_A$:** Amount containing $6.022 \times 10^{23}$ entities (exact SI: $6.02214076 \times 10^{23}$; Capote prints $6.02 \times 10^{23}$).[^1] One $\text{g-mol}$ pairs with grams; one $\text{kmol}$ pairs with kilograms.
- **Criss-cross rule:** Swap cation/anion charge magnitudes into partner subscripts, drop signs, omit $1$, bracket multiple polyatomic ions, and divide by the GCD.
- **Common ions and industrial names:** $\text{NH}_4^+$ ($+1$); $\text{OH}^-,\text{NO}_3^-,\text{NO}_2^-,\text{ClO}_3^-,\text{HCO}_3^-$ ($-1$); $\text{SO}_4^{2-},\text{SO}_3^{2-},\text{CO}_3^{2-}$ ($-2$); $\text{PO}_4^{3-}$ ($-3$). Muriatic acid = $\text{HCl}(aq)$; dry ice = $\text{CO}_2(s)$; ozone = $\text{O}_3$; R-12 = $\text{CCl}_2\text{F}_2$; methylene chloride = $\text{CH}_2\text{Cl}_2$; chloroform = $\text{CHCl}_3$.
- **Five inorganic reaction types:** Synthesis ($A+B\to AB$); decomposition ($AB\to A+B$, driven by heat $\Delta$ or electrolysis); single replacement ($A+BC\to AC+B$, governed by activity series); metathesis ($AB+CD\to AD+CB$, driven by precipitate, gas, or water); neutralization (acid/nonmetal oxide + base/metal oxide $\to$ salt + water).
- **Activity series:** Metals: $\text{Li}>\text{K}>\text{Ba}>\text{Ca}>\text{Na}>\text{Mg}>\text{Al}>\text{Zn}>\text{Fe}>\text{Ni}>\text{Sn}>\text{Pb}>[\text{H}]>\text{Cu}>\text{Hg}>\text{Ag}>\text{Au}$.[^2] Halogens: $\text{F}_2>\text{Cl}_2>\text{Br}_2>\text{I}_2$. Higher elements displace lower ones from aqueous salts or acids.
- **Empirical vs. molecular formula:** Empirical is the smallest whole-number atom ratio; molecular is the integer multiple $k$ giving true atom counts.
- **Limiting reactant and yield:** The limiting reactant runs out first and fixes **theoretical yield**; **excess reactant** remains; **actual yield** is measured recovery ($\le$ theoretical).
- **STP conventions:** Classic/board STP is $0^\circ\text{C}$ ($273.15\text{ K}$) and $1\text{ atm}$ ($101.325\text{ kPa}$), $V_m=22.414\text{ L/mol}$. IUPAC STP (1982) uses $1\text{ bar}$ ($100\text{ kPa}$), $V_m=22.711\text{ L/mol}$.
- **Compressibility factor ($Z$):** $Z=PV/(nR_uT)$. Real gases approach $Z=1$ at low $P$, high $T$; attractions give $Z<1$ at moderate $P$, excluded volume gives $Z>1$ at high $P$. Helium stays closest to ideal down to $4.2\text{ K}$.
- **Saturation and colligative properties:** Saturated solutions hold equilibrium solute (excess precipitates); supersaturated solutions are unstable. Vapor-pressure lowering, boiling elevation, freezing depression, and osmotic pressure depend on dissolved particle count via van 't Hoff factor $i$ (non-electrolytes $i=1$; $\text{NaCl}\approx 2$; $\text{CaCl}_2\approx 3$). Ice + $\text{NaCl}$ forms a frigorific mixture (eutectic $-21.1^\circ\text{C}$).

![[chem-2-01-mole-conversions.png|420]]
*The mole ($n$) linking mass, particle count, condensed volume, solution volume, and gas volume. Capote & Mandawe pp. 483 to 486.*

![[chem-2-02-activity-series.png|420]]
*Metal and halogen activity series with $\text{Fe}$ restored between $\text{Zn}$ and $\text{Ni}$. Capote & Mandawe pp. 496 to 497.*

## 2. Formulas

**Moles and stoichiometry** ($m$ in $\text{g}$ or $\text{kg}$, $M$ in $\text{g/mol}$ or $\text{kg/kmol}$, $\rho$ in $\text{g/cm}^3$): $$n=\frac{m}{M}=\frac{N}{N_A},\quad V=\frac{m}{\rho},\quad \%E=\frac{n_EM_E}{M_{\text{compound}}}\times 100\%$$ $$k=\frac{M_{\text{molecular}}}{M_{\text{empirical}}},\quad \%\text{Yield}=\frac{\text{Actual}}{\text{Theoretical}}\times 100\%$$ Limiting reactant test: smallest $n_{\text{available}}/\nu_{\text{coeff}}$ limits.

![[chem-2-03-limiting-reactant-bars.png|420]]
*Mole accounting for $2\text{NH}_3+3\text{CuO}$ and theoretical versus actual copper yield. Capote & Mandawe pp. 503 to 505.*

**Ideal and real gases** ($P$ absolute, $T_{\text{K}}=t_{{}^\circ\text{C}}+273.15$, $R_u=8.3145\text{ kJ}/(\text{kmol}\cdot\text{K})=0.08206\text{ L}\cdot\text{atm}/(\text{mol}\cdot\text{K})$): $$PV=nR_uT=mRT,\quad R=\frac{R_u}{M},\quad \frac{P_1V_1}{T_1}=\frac{P_2V_2}{T_2}$$ $$\rho=\frac{PM}{R_uT}\iff M=\frac{\rho R_uT}{P},\quad P_{\text{total}}=\sum_i P_i,\quad P_{\text{dry}}=P_{\text{total}}-P_{\text{H}_2\text{O}}$$ $$\frac{r_1}{r_2}=\sqrt{\frac{M_2}{M_1}}=\sqrt{\frac{\rho_2}{\rho_1}},\quad \left(P+\frac{an^2}{V^2}\right)(V-nb)=nR_uT$$

![[chem-2-04-ideal-gas-molar-volume.png|420]]
*van der Waals compressibility factor $Z$ versus pressure and classic ($1\text{ atm}$) versus IUPAC ($1\text{ bar}$) STP molar volumes.*

**Solutions and colligative properties** (water: $K_f=1.86$, $K_b=0.512\ {}^\circ\text{C}\cdot\text{kg/mol}$):

| Measure | Formula | Denominator | Temp. dep.? |
| :---- | :---- | :---- | :---- |
| $\%\text{w/w}$ | $(m_{\text{solute}}/m_{\text{soln}})\times 100\%$ | Solution mass | No |
| Molarity ($M$) | $n_{\text{solute}}/V_{\text{soln (L)}}$ | L of solution | Yes |
| Molality ($m$) | $n_{\text{solute}}/m_{\text{solvent (kg)}}$ | kg of solvent | No |
| Normality ($N$) | $M\times z_{\text{eq}}$ | L of solution | Yes |
| Mole fraction ($X_i$) | $n_i/\sum_j n_j$ | Total moles | No |
| $\text{ppm}$ / $\text{ppb}$ | $(m_{\text{solute}}/m_{\text{soln}})\times 10^6$ or $10^9$ | Solution mass | No |

$$M_1V_1=M_2V_2,\quad N_1V_1=N_2V_2,\quad P_{\text{soln}}=X_{\text{solvent}}P_{\text{solvent}}^\circ$$ $$\Delta T_f=T_f^\circ-T_f=iK_fm,\quad \Delta T_b=T_b-T_b^\circ=iK_bm,\quad \Pi=iMR_uT$$

![[chem-2-05-solution-concentration-map.png|420]]
*Concentration unit conversions and freezing-point depression for non-electrolytes ($i=1$) and ideal $\text{NaCl}$ ($i=2$).*

## 3. Worked answers

**1. Molecules in $24.5\text{ g CO}_2$** ($\text{C}=12$, $\text{O}=16$, $N_A=6.02\times 10^{23}\text{ mol}^{-1}$):[^3]

- $M_{\text{CO}_2}=12+2(16)=44\text{ g/mol}$
- $N=(24.5\text{ g})\frac{1\text{ mol}}{44\text{ g}}\frac{6.02\times 10^{23}\text{ molecules}}{1\text{ mol}}=\boxed{3.35\times 10^{23}\text{ molecules}}$

**2. Volume of $3.5\times 10^{26}\text{ Al}$ atoms** ($M=27\text{ g/mol}$, $\rho=2.70\text{ g/cm}^3$):[^4]

- $n_{\text{Al}}=\frac{3.5\times 10^{26}\text{ atoms}}{6.02\times 10^{23}\text{ atoms/mol}}=581.40\text{ mol}$
- $m_{\text{Al}}=(581.40\text{ mol})(27\text{ g/mol})=15{,}697.67\text{ g}$
- $V_{\text{Al}}=\frac{15{,}697.67\text{ g}}{2.70\text{ g/cm}^3}=\boxed{5.81\times 10^3\text{ cm}^3}$

**3. Formulas and balancing:**

- $\text{Sr}^{2+}+\text{F}^-\to\boxed{\text{SrF}_2}$; $\text{Ca}^{2+}+\text{S}^{2-}\to\text{Ca}_2\text{S}_2\to\boxed{\text{CaS}}$; $\boxed{2\text{Na}+\text{Cl}_2\to 2\text{NaCl}}$

**4. Percent composition of $\text{Ca(NO}_3)_2$ and $\text{NaOH}$ moles** ($\text{Ca}=40$, $\text{N}=14$, $\text{O}=16$):[^5]

- $\text{FW}=40+2(14)+6(16)=164\text{ g/mol}$
- $\%\text{Ca}=\frac{40}{164}(100\%)=\boxed{24.39\%}$, $\%\text{N}=\frac{28}{164}(100\%)=\boxed{17.07\%}$, $\%\text{O}=\frac{96}{164}(100\%)=\boxed{58.54\%}$
- $2\text{NaOH}+\text{H}_2\text{SO}_4\to\text{Na}_2\text{SO}_4+2\text{H}_2\text{O}$ for $7.5\text{ mol Na}_2\text{SO}_4$: $n_{\text{NaOH}}=7.5\times\frac{2}{1}=\boxed{15.0\text{ mol}}$

**5. Empirical and molecular formula** ($27.3\text{ g C}$, $4.55\text{ g H}$, $36.4\text{ g O}$, $M=90\text{ g/mol}$):[^6]

- $n_{\text{C}}=\frac{27.3}{12.0}=2.275\text{ mol}$, $n_{\text{H}}=\frac{4.55}{1.0}=4.550\text{ mol}$, $n_{\text{O}}=\frac{36.4}{16.0}=2.275\text{ mol}$
- Divide by $2.275$: $1:2:1\implies\boxed{\text{CH}_2\text{O}}$ ($\text{EFW}=30\text{ g/mol}$); $k=\frac{90}{30}=3\implies\boxed{\text{C}_3\text{H}_6\text{O}_3}$

**6. Limiting reactant and yield** ($18.1\text{ g NH}_3$ + $90.4\text{ g CuO}$ in $2\text{NH}_3+3\text{CuO}\to\text{N}_2+3\text{Cu}+3\text{H}_2\text{O}$, actual $\text{Cu}=65.0\text{ g}$):[^7]

- $n_{\text{NH}_3}=\frac{18.1\text{ g}}{17.0\text{ g/mol}}=1.0647\text{ mol}$ ($n/\nu=0.5324$); $n_{\text{CuO}}=\frac{90.4\text{ g}}{79.5\text{ g/mol}}=1.1371\text{ mol}$ ($n/\nu=0.3790$) $\implies$ limiting: $\boxed{\text{CuO}}$
- Excess $\text{NH}_3$: $m=(1.0647-1.1371\times\frac{2}{3})(17.0\text{ g/mol})=\boxed{5.21\text{ g}}$
- Theoretical: $m_{\text{Cu}}=(1.1371\text{ mol})(63.5\text{ g/mol})=\boxed{72.21\text{ g}}$; $m_{\text{N}_2}=\frac{1.1371}{3}(28.0\text{ g/mol})=\boxed{10.61\text{ g}}$
- $\%\text{Yield}=\frac{65.0\text{ g}}{72.21\text{ g}}\times 100\%=\boxed{90.02\%}$

**7. Gas ID** ($V=1.0\text{ m}^3$, $m=2.0\text{ kg}$, $P=200\text{ kPa}$ abs, $t=88^\circ\text{C}$):

- $T=88+273.15=361.15\text{ K}$
- $R=\frac{(200\text{ kPa})(1.0\text{ m}^3)}{(2.0\text{ kg})(361.15\text{ K})}=\boxed{0.2769\text{ kJ}/(\text{kg}\cdot\text{K})}$
- $M=\frac{8.3145}{0.27689}=\boxed{30.03\text{ kg/kmol}}$ (Ethane, $\text{C}_2\text{H}_6$)

**8. Concentrations, dilution, and conversion:**

- $2.8\text{ g NaCl}$ in $75\text{ g}$ soln: $\%\text{w/w}=\frac{2.8}{75}(100\%)=\boxed{3.73\%}$; $3.25\text{ mol}$ in $250\text{ mL}$: $M=\frac{3.25\text{ mol}}{0.250\text{ L}}=\boxed{13.0\text{ M}}$
- $50.0\text{ mL}$ of $2.0\text{ M H}_2\text{SO}_4$ ($z_{\text{eq}}=2$) diluted to $250.0\text{ mL}$: $M_2=\frac{2.0(50.0)}{250.0}=\boxed{0.40\text{ M}}$, $N_2=\boxed{0.80\text{ N}}$
- $20.0\%\text{ w/w NaCl}$ ($\rho=1.148\text{ g/mL}$, $1000\text{ g}$ basis): $V_{\text{soln}}=\frac{1000}{1.148}=0.8711\text{ L}$; $n_{\text{NaCl}}=\frac{200.0}{58.44}=3.4223\text{ mol}$; $n_{\text{H}_2\text{O}}=\frac{800.0}{18.015}=44.407\text{ mol}$
- $M=\frac{3.4223}{0.8711}=\boxed{3.93\text{ M}}$, $m=\frac{3.4223}{0.800\text{ kg}}=\boxed{4.28\text{ m}}$, $X_{\text{NaCl}}=\frac{3.4223}{3.4223+44.407}=\boxed{0.0716}$

**9. Coolant colligative shifts** ($150\text{ g}$ glycol, $M=62.07\text{ g/mol}$, $i=1$, in $500\text{ g}$ water):

- $n=\frac{150\text{ g}}{62.07\text{ g/mol}}=2.4166\text{ mol}$; $m=\frac{2.4166\text{ mol}}{0.500\text{ kg}}=\boxed{4.83\text{ mol/kg}}$
- $\Delta T_f=(1)(1.86)(4.833)=8.99^\circ\text{C}\implies T_f=0.00-8.99=\boxed{-8.99^\circ\text{C}}$
- $\Delta T_b=(1)(0.512)(4.833)=2.47^\circ\text{C}\implies T_b=100.00+2.47=\boxed{102.47^\circ\text{C}}$

## 4. Traps

- **Wrong molarity boxes in Capote (p. 486):** Both printed boxes are wrong (`moles solute / moles solution` and `wt / MW`).[^8] Always use $M=n_{\text{solute}}/V_{\text{soln (L)}}$.
- **Molarity vs. molality:** $M$ divides by liters of total solution (drops on warming); $m$ divides by kg of pure solvent (constant with $T$).
- **Gauge $P$ and Celsius $T$ in gas laws:** Convert $P_{\text{abs}}=P_{\text{atm}}+P_{\text{gauge}}$ and $T_{\text{K}}=t_{{}^\circ\text{C}}+273.15$ before substituting into $PV=nRT$ or gas ratios.
- **Classic vs. IUPAC STP:** Use $22.414\text{ L/mol}$ ($1\text{ atm}$) by default unless $1\text{ bar}$ ($22.711\text{ L/mol}$) is specified.
- **Omitted $\text{Fe}$ in Capote's activity chart (p. 496):** Remember $\text{Zn}>\text{Fe}>\text{Ni}>[\text{H}]>\text{Cu}$.
- **Changing subscripts while balancing:** Adjust leading coefficients only; never alter formula subscripts.
- **Comparing raw masses for limiting reactant:** $90.4\text{ g CuO}$ outweighs $18.1\text{ g NH}_3$, yet $\text{CuO}$ limits ($n/\nu=0.379<0.532$).
- **Formula misprints:** Nitrate is $\text{NO}_3^-$ ($\text{Ca(NO}_3)_2$, $\text{FW}=164$); nitrite is $\text{NO}_2^-$ ($\text{FW}=132$). Methylene chloride is $\text{CH}_2\text{Cl}_2$ (never `CH2CL3`); chloroform is $\text{CHCl}_3$.
- **Omitting $i$ or $P_{\text{H}_2\text{O}}$:** Include $i$ for electrolytes ($\text{NaCl}\approx 2$, $\text{CaCl}_2\approx 3$) in $\Delta T=iKm$, and subtract $P_{\text{H}_2\text{O}}(T)$ when gas is collected over water.

[^1]: Capote (p. 483) prints $6.02\times 10^{23}$; 2019 SI exact value is $6.02214076\times 10^{23}\text{ mol}^{-1}$.

[^2]: Capote (p. 496) omits $\text{Fe}$ from the chart, though p. 497 tests $\text{Fe}>\text{Cu}$.

[^3]: Capote (p. 484) prints $3.35\times 10^{23}$ mid-solution but misprints `35 x 10^23` on the final line.

[^4]: Capote (pp. 484 to 485) misprints `g Al` as `gal` in the unit-factor line; $5.81\times 10^3\text{ cm}^3$ is unaffected.

[^5]: Capote (p. 500) asks for "calcium nitrite" but solves $\text{Ca(NO}_3)_2$ ($\text{FW}=164$), rounding to $24\%, 17\%, 59\%$.

[^6]: Capote (p. 502) misprints $4.55\text{ mol H}$ as `4.45 mol H`, then uses $4.55$ in the ratio step.

[^7]: Capote (p. 504) prints `17 g CuO` in the denominator but computes $1.14\text{ mol CuO}$ using $79.5\text{ g/mol}$.

[^8]: Capote (p. 486) prints erroneous molarity boxes but uses $n/V_{\text{L}}$ in the worked example right below.
