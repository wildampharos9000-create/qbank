---
type: reviewer
area: Mathematics, Engineering Economics and Basic Engineering Sciences
subject: Chemistry for Engineers
topic: "Chemistry"
drill: chem-gas-laws-non-ideal-gas-chemistry
board-subject: MESL
tags:
  - chemistry-for-engineers
  - gas-laws
  - van-der-waals
  - molarity
  - molality
  - normality
  - colligative-properties
  - reviewer
---

# Gas Laws, Non-Ideal Gas Chemistry, and Solution Concentrations (Molarity, Molality, Normality) - Reviewer

> [!abstract] What this lesson asks for
> - Compute Maxwell-Boltzmann molecular speeds ($u_{\text{mp}}$, $u_{\text{avg}}$, $u_{\text{rms}}$) and find unknown molar masses using Graham's effusion law.
> - Correct wet-gas collection stoichiometry for water vapor pressure and convert between classic STP ($1\ \text{atm}$) and IUPAC STP ($1\ \text{bar}$).
> - Quantify real-gas deviations using compressibility factor $Z$, the van der Waals equation, Boyle temperature $T_B$, critical constants, and reduced properties.
> - Apply Henry's law for dissolved gases and explain why boiler thermal deaerators heat feedwater.
> - Interconvert molarity ($M$), molality ($m$), mole fraction ($X$), mass percent, and ppm using density $\rho$, and solve dilution and stream-mixing problems.
> - Determine reaction-dependent equivalence factors ($z_{\text{eq}}$) and normality ($N$) for acid-base, redox, and ionic-salt titrations.
> - Compute vapor-pressure lowering, boiling-point elevation, freezing-point depression, and osmotic pressure with the van 't Hoff factor $i$.

Full treatment, derivations, and complete worked steps: [[Gas Laws, Non-Ideal Gas Chemistry, and Solution Concentrations (Molarity, Molality, Normality)]].

## 1. Terms

- **Kinetic molecular theory (KMT):** Models an ideal gas as point masses in elastic collisions with zero intermolecular forces; average translational kinetic energy depends only on absolute temperature $T$.
- **Graham's law of effusion:** At equal $T$ and $P$, gas effusion rate through a pinhole is inversely proportional to the square root of molar mass, and effusion time for equal moles is directly proportional to $\sqrt{M}$.
- **Classic STP vs. IUPAC STP:** Classic (board) STP is $0{}^\circ\text{C}$ and $1\ \text{atm}$ ($22.414\ \text{L/mol}$); modern IUPAC STP is $0{}^\circ\text{C}$ and $1\ \text{bar}$ ($22.711\ \text{L/mol}$).
- **Compressibility factor ($Z$):** Ratio $PV/(nR_uT)$ measuring departure from ideality ($Z = 1$ ideal, $Z < 1$ attractive forces dominate, $Z > 1$ finite molecular volume dominates).
- **Boyle temperature ($T_B$):** Temperature at which attractive and excluded-volume effects cancel at low pressure, so $Z$ tracks $1$ over a wide pressure window.
- **Critical point ($T_c, P_c, V_c$):** State where liquid and vapor become indistinguishable; above $T_c$, a gas cannot be liquefied by pressure alone.
- **Henry's law:** At constant $T$, the concentration of a sparingly soluble gas in a liquid is proportional to its partial pressure above the liquid. Gas solubility in water drops as $T$ rises.
- **Molarity ($M$) vs. molality ($m$):** Molarity counts solute moles per liter of total solution (temperature-dependent); molality counts solute moles per kilogram of pure solvent (temperature-independent).
- **Normality ($N$) and equivalent weight ($\text{EW}$):** Equivalents of reactive capacity per liter of solution, tied to a specific reaction via the equivalence factor $z_{\text{eq}}$ ($\text{H}^+/\text{OH}^-$ transferred, $e^-$ transferred in redox, or total ionic charge).
- **Colligative properties and van 't Hoff factor ($i$):** Vapor-pressure lowering, boiling-point elevation, freezing-point depression, and osmotic pressure depend on total dissolved particle count, scaled by $i$ ($i = 1$ for non-electrolytes; ideal $i = 2$ for $\text{NaCl}$, $3$ for $\text{CaCl}_2$).

![[chem-gas-03-henry-solubility-temp.webp|420]]
*Dissolved oxygen saturation vs. temperature (left) and Henry's law linearity at $25{}^\circ\text{C}$ (right). Source pack, Sec. 3.2.*

## 2. Formulas

Symbols: $R_u = 8.3145\ \text{J/(mol}\cdot\text{K)} = 0.082057\ \text{L}\cdot\text{atm/(mol}\cdot\text{K)}$, $T$ in $\text{K}$, $P$ in $\text{atm}$ (or consistent units), $V$ in $\text{L}$, $n$ in $\text{mol}$, $\rho$ in $\text{g/mL}$, $M_{\text{solute}}$ in $\text{g/mol}$ (use $\text{kg/mol}$ in molecular speed formulas).

### Gas speeds, effusion, and wet gas

$$u_{\text{mp}} = \sqrt{\frac{2 R_u T}{M}}, \qquad u_{\text{avg}} = \sqrt{\frac{8 R_u T}{\pi M}}, \qquad u_{\text{rms}} = \sqrt{\frac{3 R_u T}{M}}$$ $$\frac{r_1}{r_2} = \frac{t_2}{t_1} = \sqrt{\frac{M_2}{M_1}}, \qquad P_{\text{dry}} = P_{\text{bar}} - P_{\text{H}_2\text{O}}(T)$$

![[chem-gas-01-maxwell-boltzmann-speeds.webp|420]]
*Maxwell-Boltzmann molecular speed distributions for $\text{CO}_2$, $\text{N}_2$, and $\text{H}_2$ at $300\ \text{K}$. Source pack, Sec. 1.2.*

### Non-ideal gases and critical states

$$Z = \frac{PV}{n R_u T}, \qquad \left(P + \frac{a n^2}{V^2}\right)(V - n b) = n R_u T$$ $$a = \frac{27 R_u^2 T_c^2}{64 P_c}, \qquad b = \frac{R_u T_c}{8 P_c}, \qquad T_B = \frac{a}{b R_u}, \qquad T_R = \frac{T}{T_c}, \qquad P_R = \frac{P}{P_c}$$

![[chem-gas-02-real-gas-z-and-vdw.webp|420]]
*Van der Waals compressibility factor $Z$ at $300\ \text{K}$ (left) and $\text{CO}_2$ isotherms near $T_c$ (right). Source pack, Sec. 2.2.*

### Solutions, concentrations, and normality

$$C_g = k_H P_g, \qquad M = \frac{n_{\text{solute}}}{V_{\text{soln (L)}}}, \qquad m = \frac{n_{\text{solute}}}{m_{\text{solvent (kg)}}}, \qquad X_i = \frac{n_i}{\sum n}$$ $$M = \frac{10,(\%\text{ w/w}),\rho}{M_{\text{solute}}}, \qquad m = \frac{1000 M}{1000\rho - M M_{\text{solute}}}, \qquad M_1 V_1 = M_2 V_2$$ $$N = z_{\text{eq}} M, \qquad \text{EW} = \frac{M_{\text{solute}}}{z_{\text{eq}}}, \qquad N_1 V_1 = N_2 V_2$$

![[chem-gas-04-molarity-molality-bridge.webp|420]]
*Molarity ($M$) vs. molality ($m$) divergence for aqueous $\text{H}_2\text{SO}_4$ and $\text{NaCl}$ at $20{}^\circ\text{C}$. Source pack, Sec. 4.2.*

![[chem-gas-05-normality-equivalence-map.webp|420]]
*Equivalence factor $z_{\text{eq}}$ across acid-base, redox, and water-hardness species. Source pack, Sec. 5.1.*

### Colligative properties

$$P_{\text{soln}} = X_{\text{solvent}} P^\circ_{\text{solvent}}, \qquad \Delta T_b = i K_b m, \qquad \Delta T_f = i K_f m, \qquad \Pi = i M R_u T$$ Water constants: $K_b = 0.512{}^\circ\text{C/m}$, $K_f = 1.86{}^\circ\text{C/m}$.

![[chem-gas-06-colligative-phase-diagram.webp|420]]
*Pure water vs. aqueous solution phase diagram showing $\Delta T_f$ and $\Delta T_b$. Source pack, Sec. 6.2.*

## 3. Worked answers

### 1. Molecular speeds and Graham's effusion (Ex. 1)

Given: $\text{N}_2$ ($M = 28.014\ \text{g/mol}$), $T = 25.0{}^\circ\text{C} = 298.15\ \text{K}$; $t_{\text{N}_2} = 32.0\ \text{s}$, $t_{\text{unk}} = 48.5\ \text{s}$. $M_{\text{N}_2} = 28.014 \times 10^{-3}\ \text{kg/mol}$ $u_{\text{mp}} = \sqrt{2(8.3145)(298.15)/(28.014 \times 10^{-3})} = 420.69\ \text{m/s}$ $u_{\text{avg}} = \sqrt{8(8.3145)(298.15)/(\pi \cdot 28.014 \times 10^{-3})} = 474.70\ \text{m/s}$ $u_{\text{rms}} = \sqrt{3(8.3145)(298.15)/(28.014 \times 10^{-3})} = 515.24\ \text{m/s}$ $M_{\text{unk}} = (28.014\ \text{g/mol})(48.5/32.0)^2 = \boxed{64.35\ \text{g/mol}}$ ($\text{SO}_2$)

### 2. Wet $\text{H}_2$ collected over water (Ex. 2)

Given: $\text{Zn} + 2\text{HCl} \to \text{ZnCl}_2 + \text{H}2$, $V = 450.0\ \text{mL}$, $T = 298.15\ \text{K}$, $P{\text{bar}} = 752.0\ \text{mmHg}$, $P_{\text{H}_2\text{O}} = 23.8\ \text{mmHg}$, $M_{\text{Zn}} = 65.38\ \text{g/mol}$. $P_{\text{dry}} = (752.0 - 23.8)/760.0 = 0.95816\ \text{atm}$ $n_{\text{H}_2} = (0.95816\ \text{atm})(0.4500\ \text{L})/[(0.082057)(298.15\ \text{K})] = 0.017624\ \text{mol}$ $m_{\text{Zn}} = (0.017624\ \text{mol})(65.38\ \text{g/mol}) = \boxed{1.152\ \text{g}}$ $V_{\text{STP (1 atm)}} = (0.017624)(22.414\ \text{L/mol}) = \boxed{395.0\ \text{mL}}$ ($400.3\ \text{mL}$ at $1\ \text{bar}$)

### 3. Van der Waals $\text{CO}_2$ and compressibility factor (Ex. 3)

Given: $n = 2.00\ \text{mol}$, $V = 1.00\ \text{L}$, $T = 300.0\ \text{K}$, $a = 3.592\ \text{L}^2\cdot\text{atm/mol}^2$, $b = 0.04267\ \text{L/mol}$. $P_{\text{ideal}} = (2.00)(0.082057)(300.0)/1.00 = 49.234\ \text{atm}$ $V - nb = 1.00 - (2.00)(0.04267) = 0.91466\ \text{L}$ $an^2/V^2 = (3.592)(2.00)^2/1.00^2 = 14.368\ \text{atm}$ $P_{\text{vdW}} = 49.234/0.91466 - 14.368 = \boxed{39.46\ \text{atm}}$ $Z = 39.460/49.234 = \boxed{0.8015}$, $\quad T_B = 3.592/[(0.04267)(0.082057)] = \boxed{1026\ \text{K}}$

### 4. Commercial $\text{H}_2\text{SO}_4$ profile and dilution (Ex. 6)

Given: $98.0\%\ \text{w/w}\ \text{H}_2\text{SO}4$, $\rho = 1.84\ \text{g/mL}$, $M{\text{solute}} = 98.08\ \text{g/mol}$; target $500.0\ \text{mL}$ of $2.00\ \text{M}$. Basis $1.000\ \text{L}$: $m_{\text{soln}} = 1840.0\ \text{g}$, $m_{\text{acid}} = 1803.2\ \text{g}$, $m_{\text{H}_2\text{O}} = 36.8\ \text{g} = 0.0368\ \text{kg}$ $n_{\text{acid}} = 1803.2/98.08 = 18.385\ \text{mol}$, $\quad n_{\text{H}_2\text{O}} = 36.8/18.015 = 2.043\ \text{mol}$ $M = \boxed{18.38\ \text{M}}$, $\quad N = 2(18.385) = \boxed{36.77\ \text{N}}$ $m = 18.385/0.0368 = \boxed{499.6\ \text{m}}$, $\quad X_{\text{acid}} = 18.385/(18.385+2.043) = \boxed{0.9000}$ $V_1 = (2.00\ \text{M})(500.0\ \text{mL})/18.385\ \text{M} = \boxed{54.4\ \text{mL}}$

### 5. Acid-base neutralization and $\text{KMnO}_4$ redox normality (Ex. 8 & 9)

Given: $40.0\ \text{mL}$ of $0.150\ \text{M}\ \text{Ca(OH)}_2$ neutralized by $0.250\ \text{N}\ \text{H}2\text{SO}4$; $\text{KMnO}4$ ($M = 158.034\ \text{g/mol}$) for $500.0\ \text{mL}$ of $0.100\ \text{N}$ acidic titrant. $N{\text{base}} = (2)(0.150\ \text{M}) = 0.300\ \text{N}$ $V{\text{acid}} = (0.300\ \text{N})(40.0\ \text{mL})/0.250\ \text{N} = \boxed{48.0\ \text{mL}}$ ($0.125\ \text{M}$) $\text{EW}{\text{acidic}} = 158.034/5 = 31.607\ \text{g/eq}$ $m_{\text{KMnO}_4} = (0.100\ \text{eq/L})(0.5000\ \text{L})(31.607\ \text{g/eq}) = \boxed{1.580\ \text{g}}$ In basic medium ($z_{\text{eq}} = 3$): $M = 0.0200\ \text{M}$, $N_{\text{basic}} = 3(0.0200) = \boxed{0.0600\ \text{N}}$

### 6. Seawater osmotic pressure and molar mass from $\Delta T_f$ (Ex. 10)

Given: $3.50\%\ \text{w/w}\ \text{NaCl}$ ($M = 58.44\ \text{g/mol}$), $\rho = 1.025\ \text{g/mL}$, $T = 298.15\ \text{K}$; $12.0\ \text{g}$ non-electrolyte in $250.0\ \text{g}$ water gives $T_f = -0.930{}^\circ\text{C}$. $M_{\text{NaCl}} = 10(3.50)(1.025)/58.44 = 0.6139\ \text{M}$ $\Pi_{\text{ideal}} = (2.00)(0.6139)(0.082057)(298.15) = \boxed{30.04\ \text{atm}}$ ($3.04\ \text{MPa}$; $27.78\ \text{atm}$ at $i = 1.85$) $m = 0.930/(1 \times 1.86) = 0.500\ \text{mol/kg}$ $n_{\text{unk}} = (0.500\ \text{mol/kg})(0.2500\ \text{kg}) = 0.1250\ \text{mol}$ $M_{\text{unk}} = 12.0\ \text{g}/0.1250\ \text{mol} = \boxed{96.0\ \text{g/mol}}$

## 4. Traps

- **Using $\text{g/mol}$ in speed formulas:** Always multiply molar mass by $10^{-3}$ ($\text{kg/mol}$) with $R_u = 8.3145\ \text{J/(mol}\cdot\text{K)}$; leaving $\text{g/mol}$ shrinks the answer by $\sqrt{1000} \approx 31.6$.
- **Inverting the time ratio in Graham's law:** Heavier gases take longer to effuse, so $t_2/t_1 = \sqrt{M_2/M_1}$, not $t_1/t_2$.
- **Ignoring water vapor pressure:** Subtract $P_{\text{H}_2\text{O}}(T)$ from $P_{\text{bar}}$ before applying $PV = nR_uT$ for gas collected over water.
- **Mixing STP conventions:** Board problems default to $1\ \text{atm}$ ($22.414\ \text{L/mol}$), not modern IUPAC $1\ \text{bar}$ ($22.711\ \text{L/mol}$), unless stated.
- **Dropping the square in van der Waals:** The attraction correction is $an^2/V^2$, not $an/V$.
- **Pressure-liquefying above $T_c$:** No pressure can liquefy a gas when $T > T_c$.
- **Dividing by solution mass in molality:** Subtract solute mass first ($m_{\text{solvent}} = 1000\rho - M M_{\text{solute}}$ on a $1\ \text{L}$ basis).
- **Misprinted molarity box in Capote & Mandawe (Ch. 17, p. 486):** The textbook prints two wrong boxed formulas for molarity (`moles of solute / moles of solution` and `weight / MW`), though the worked example beneath uses the correct definition $M = n_{\text{solute}}/V_{\text{soln (L)}}$.[^1]
- **Using $M_1V_1 = M_2V_2$ on polyprotic titrations or omitting $i$:** Convert to $N_1V_1 = N_2V_2$ for acids/bases/redox (checking the reaction medium for $\text{KMnO}_4$ and $\text{H}_3\text{PO}_4$), and multiply by $i$ for ionic solutes in colligative problems.

[^1]: Capote & Mandawe, *Complete Engineering Mathematics and Sciences*, Ch. 17, p. 486.
