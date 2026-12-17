---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Chemistry for Engineers
semester: 1st Year - 1st Semester
topic: "Chemistry"
subtopic:
  - "Gases & formulas"
  - "Solutions, acids & bases"
board-subject: MESL
needs:
  - "[[Chemical Equations, Stoichiometry, Gases, and Solutions]]"
status: draft
---

# Gas Laws, Non-Ideal Gas Chemistry, and Solution Concentrations (Molarity, Molality, Normality)

> [!abstract] Overview
> This pack builds directly on [[Chemical Equations, Stoichiometry, Gases, and Solutions]] to cover the physical chemistry of gases and liquid solutions tested on the Philippine Mechanical Engineering licensure exam (MESL). On the gas side, it derives molecular speeds and Graham's effusion law from kinetic molecular theory, corrects wet-gas stoichiometry for water vapor pressure, and quantifies real-gas deviations through the compressibility factor $Z$, the van der Waals equation, and critical liquefaction limits. On the solution side, it treats Henry's law for dissolved gases, develops a systematic basis method for interconverting molarity ($M$), molality ($m$), mole fraction ($X$), and mass percent, establishes reaction-dependent normality ($N$) for acid-base and redox titrations, and closes with colligative properties and reverse-osmosis pressure.

**Sources**

- [[Chemical Equations, Stoichiometry, Gases, and Solutions]] (prerequisite pack: stoichiometry, ideal-gas fundamentals, and solution basics)
- [[Equations of State; Ideal and Real Gases]] and [[Non-Reacting Gas Mixtures (Dalton and Amagat Laws)]] (thermodynamics companions for generalized $Z$-charts and gas-mixture modeling)
- Capote, R. S., and Mandawe, J. A., *Complete Engineering Mathematics and Sciences*, Ch. 17 (Chemistry)
- Chang, R., and Goldsby, K. A., *Chemistry*, 12th ed., Ch. 5 (Gases) and Ch. 12 (Physical Properties of Solutions)
- Brown, T. L., LeMay, H. E., Bursten, B. E., Murphy, C. J., Woodward, P. M., and Stoltzfus, M. W., *Chemistry: The Central Science*, 14th ed., Ch. 10 and Ch. 13
- NIST Chemistry WebBook and IUPAC Gold Book (physical constants and critical-point data)

**How to read this pack**

Read Sections 1 and 2 together to connect microscopic molecular motion to macroscopic ideal and real gas equations. Read Sections 3 through 6 as a single progression on liquid solutions, moving from gas dissolution into concentration algebra and colligative phase shifts. Work the ten examples with a calculator before attempting the seven self-checks in Section 7, and use the Board-Exam Solving Guide for fast pattern recognition during timed drills.

**Assumed background**

You should be comfortable balancing chemical equations, converting between mass and moles, identifying limiting reactants, and applying $PV = n R_u T$ from [[Chemical Equations, Stoichiometry, Gases, and Solutions]].

---

## 1. Kinetic molecular theory and gas stoichiometry

### 1.1 Why ideal gases obey one universal law

The ideal gas law $PV = n R_u T$ does not contain any chemical identity term. One mole of helium and one mole of sulfur hexafluoride exert the same pressure at the same temperature and volume, even though an $\text{SF}_6$ molecule is 36 times heavier than a $\text{He}$ atom. Kinetic molecular theory (KMT) explains why by modeling an ideal gas as a collection of point masses undergoing perfectly elastic collisions with zero intermolecular forces between collisions.

Under those assumptions, pressure comes solely from momentum transfer as molecules strike the container wall, and absolute temperature $T$ measures the average translational kinetic energy per mole of gas:

$$E_{k,\text{avg}} = \frac{3}{2} R_u T = \frac{1}{2} M u_{\text{rms}}^2$$

where $R_u = 8.3145\ \text{J/mol}\cdot\text{K}$, $T$ is absolute temperature in kelvin, $M$ is molar mass in $\text{kg/mol}$ (not $\text{g/mol}$), and $u_{\text{rms}}$ is the root-mean-square speed in $\text{m/s}$. Because every gas at temperature $T$ carries the same average translational kinetic energy, lighter molecules must move faster to compensate for their smaller mass.

> [!tip] Quick fact
> Always convert molar mass $M$ to $\text{kg/mol}$ (multiply $\text{g/mol}$ by $10^{-3}$) whenever you use $R_u = 8.3145\ \text{J/mol}\cdot\text{K}$ in speed formulas, because $1\ \text{J} = 1\ \text{kg}\cdot\text{m}^2/\text{s}^2$. Leaving $M$ in $\text{g/mol}$ makes your calculated speed too small by a factor of $\sqrt{1000} \approx 31.6$.

### 1.2 Maxwell-Boltzmann speeds and Graham's Law

Individual gas molecules do not share a single speed. Collisions continuously redistribute energy across a skewed Maxwell-Boltzmann distribution characterized by three speeds:

1. **Most probable speed** $u_{\text{mp}}$ (peak of the distribution):
   $$u_{\text{mp}} = \sqrt{\frac{2 R_u T}{M}}$$
2. **Average (mean) speed** $u_{\text{avg}}$:
   $$u_{\text{avg}} = \sqrt{\frac{8 R_u T}{\pi M}}$$
3. **Root-mean-square speed** $u_{\text{rms}}$ (the speed corresponding to average kinetic energy):
   $$u_{\text{rms}} = \sqrt{\frac{3 R_u T}{M}}$$

At any temperature, the ordering is strictly $u_{\text{mp}} < u_{\text{avg}} < u_{\text{rms}}$, with fixed ratios $1 : 1.128 : 1.225$.

![[chem-gas-01-maxwell-boltzmann-speeds.webp|480]]
*Figure 1. Maxwell-Boltzmann molecular speed distributions for $\text{CO}_2$, $\text{N}_2$, and $\text{H}_2$ at $300\ \text{K}$. Lighter molecules shift the peak to higher speeds and flatten the distribution across a wider speed range, while heavier molecules cluster tightly at lower speeds.*

Because molecular effusion through a pinhole (and diffusion through a porous barrier) scales directly with mean molecular speed, two gases at the same temperature and pressure obey **Graham's Law**:

$$\frac{r_1}{r_2} = \frac{u_{\text{rms},1}}{u_{\text{rms},2}} = \sqrt{\frac{M_2}{M_1}}$$

When a problem reports the **time** $t$ required for an equal molar amount (or equal volume) of gas to effuse, rate is inversely proportional to time ($r \propto 1/t$), so the molar mass ratio flips:

$$\frac{t_2}{t_1} = \frac{r_1}{r_2} = \sqrt{\frac{M_2}{M_1}} \implies M_2 = M_1 \left(\frac{t_2}{t_1}\right)^2$$

> [!example] Example 1: Molecular Speeds and Graham's Effusion Identification
> At $25.0{}^\circ\text{C}$, (a) compute $u_{\text{mp}}$, $u_{\text{avg}}$, and $u_{\text{rms}}$ for nitrogen gas ($\text{N}_2$, $M = 28.014\ \text{g/mol}$), and compare $u_{\text{rms}}$ with oxygen ($\text{O}_2$, $M = 31.999\ \text{g/mol}$). (b) In an effusion apparatus at the same temperature and pressure, a fixed volume of $\text{N}_2$ effuses in $32.0\ \text{s}$, while the same volume of an unknown gas takes $48.5\ \text{s}$. Find the molar mass of the unknown gas and identify a likely candidate.
>
> **Solution**
>
> **(a) Characteristic speeds at $T = 25.0 + 273.15 = 298.15\ \text{K}$**
>
> Convert molar masses to $\text{kg/mol}$:
>
> $$M_{\text{N}_2} = 28.014 \times 10^{-3}\ \text{kg/mol}, \quad M_{\text{O}_2} = 31.999 \times 10^{-3}\ \text{kg/mol}$$
>
> Compute the three speeds for $\text{N}_2$:
>
> $$u_{\text{mp}}(\text{N}_2) = \sqrt{\frac{2(8.3145\ \text{J/mol}\cdot\text{K})(298.15\ \text{K})}{28.014 \times 10^{-3}\ \text{kg/mol}}} = 420.69\ \text{m/s}$$
>
> $$u_{\text{avg}}(\text{N}_2) = \sqrt{\frac{8(8.3145\ \text{J/mol}\cdot\text{K})(298.15\ \text{K})}{\pi (28.014 \times 10^{-3}\ \text{kg/mol})}} = 474.70\ \text{m/s}$$
>
> $$u_{\text{rms}}(\text{N}_2) = \sqrt{\frac{3(8.3145\ \text{J/mol}\cdot\text{K})(298.15\ \text{K})}{28.014 \times 10^{-3}\ \text{kg/mol}}} = 515.24\ \text{m/s}$$
>
> For $\text{O}_2$:
>
> $$u_{\text{rms}}(\text{O}_2) = \sqrt{\frac{3(8.3145\ \text{J/mol}\cdot\text{K})(298.15\ \text{K})}{31.999 \times 10^{-3}\ \text{kg/mol}}} = 482.09\ \text{m/s}$$
>
> **(b) Unknown molar mass via Graham's Law**
>
> Since the unknown gas takes longer to effuse ($48.5\ \text{s} > 32.0\ \text{s}$), it must be heavier than $\text{N}_2$:
>
> $$M_{\text{unk}} = M_{\text{N}_2} \left(\frac{t_{\text{unk}}}{t_{\text{N}_2}}\right)^2 = (28.014\ \text{g/mol})\left(\frac{48.5\ \text{s}}{32.0\ \text{s}}\right)^2 = 64.35\ \text{g/mol}$$
>
> This closely matches sulfur dioxide ($\text{SO}_2$, $M = 64.07\ \text{g/mol}$).
>
> > [!success] Answer
> > **(a)** For $\text{N}_2$: $u_{\text{mp}} = 420.7\ \text{m/s}$, $u_{\text{avg}} = 474.7\ \text{m/s}$, $u_{\text{rms}} = 515.2\ \text{m/s}$; for $\text{O}_2$: $u_{\text{rms}} = 482.1\ \text{m/s}$.
> > **(b)** $M_{\text{unk}} = 64.35\ \text{g/mol}$ (consistent with $\text{SO}_2$).

### 1.3 STP conventions and wet-gas stoichiometry

Gas stoichiometry problems frequently convert moles of gas to volume at standard temperature and pressure (STP). Philippine engineering board reviewers still use the **classic STP** definition ($0{}^\circ\text{C}$ and $1\ \text{atm}$), whereas modern IUPAC references define STP at $1\ \text{bar}$.[^stp-convention]

| Reference State | Temperature $T$ | Pressure $P$ | Ideal Molar Volume $V_m$ | Primary Usage |
| :--- | :--- | :--- | :--- | :--- |
| **Classic / Board STP** | $0{}^\circ\text{C}\ (273.15\ \text{K})$ | $1\ \text{atm}\ (101.325\ \text{kPa})$ | $22.414\ \text{L/mol}$ | Philippine ME board problems, older chemistry texts |
| **Modern IUPAC STP (1982)** | $0{}^\circ\text{C}\ (273.15\ \text{K})$ | $1\ \text{bar}\ (100.000\ \text{kPa})$ | $22.711\ \text{L/mol}$ | Modern IUPAC physical chemistry references |
| **SATP (Standard Ambient)** | $25{}^\circ\text{C}\ (298.15\ \text{K})$ | $1\ \text{bar}\ (100.000\ \text{kPa})$ | $24.789\ \text{L/mol}$ | Thermochemistry and environmental reporting |

When a gas is collected over water in a eudiometer or pneumatic trough, the trapped gas is saturated with water vapor at the bath temperature. By Dalton's Law of Partial Pressures (treated in full for engineering mixtures in [[Non-Reacting Gas Mixtures (Dalton and Amagat Laws)]]), the total barometric pressure equals the sum of the dry gas pressure and the equilibrium vapor pressure of water:

$$P_{\text{dry}} = P_{\text{bar}} - P_{\text{H}_2\text{O}}(T)$$

Only $P_{\text{dry}}$ enters $n = P_{\text{dry}} V / (R_u T)$. Using $P_{\text{bar}}$ directly counts water vapor molecules as product gas and overstates the yield.

> [!example] Example 2: Wet Hydrogen Collection over Water and Zinc Stoichiometry
> Zinc metal reacts completely with excess dilute hydrochloric acid according to $\text{Zn(s)} + 2\text{HCl(aq)} \to \text{ZnCl}_2\text{(aq)} + \text{H}_2\text{(g)}$. The evolved hydrogen is collected over water at $25.0{}^\circ\text{C}$. The wet sample occupies $450.0\ \text{mL}$ at a barometric pressure of $752.0\ \text{mmHg}$. Given $P_{\text{H}_2\text{O}}(25.0{}^\circ\text{C}) = 23.8\ \text{mmHg}$ and $M_{\text{Zn}} = 65.38\ \text{g/mol}$, find (a) the mass of zinc reacted and (b) the dry hydrogen volume at classic STP ($1\ \text{atm}$) and IUPAC STP ($1\ \text{bar}$).
>
> **Solution**
>
> **(a) Dry pressure, moles of $\text{H}_2$, and mass of $\text{Zn}$**
>
> Subtract the water vapor pressure from the barometric pressure:
>
> $$P_{\text{dry}} = 752.0\ \text{mmHg} - 23.8\ \text{mmHg} = 728.2\ \text{mmHg}$$
>
> $$P_{\text{dry}} = \frac{728.2\ \text{mmHg}}{760.0\ \text{mmHg/atm}} = 0.95816\ \text{atm}$$
>
> Convert volume to liters ($V = 0.4500\ \text{L}$) and temperature to kelvin ($T = 298.15\ \text{K}$):
>
> $$n_{\text{H}_2} = \frac{P_{\text{dry}} V}{R_u T} = \frac{(0.95816\ \text{atm})(0.4500\ \text{L})}{(0.082057\ \text{L}\cdot\text{atm/mol}\cdot\text{K})(298.15\ \text{K})} = 0.017624\ \text{mol}$$
>
> From the balanced equation, $1\ \text{mol}\ \text{Zn}$ produces $1\ \text{mol}\ \text{H}_2$:
>
> $$m_{\text{Zn}} = (0.017624\ \text{mol})(65.38\ \text{g/mol}) = 1.1522\ \text{g}$$
>
> **(b) Dry volume at classic STP and IUPAC STP**
>
> $$V_{\text{STP (1 atm)}} = (0.017624\ \text{mol})(22.414\ \text{L/mol}) = 0.39502\ \text{L} = 395.0\ \text{mL}$$
>
> $$V_{\text{STP (1 bar)}} = (0.017624\ \text{mol})(22.711\ \text{L/mol}) = 0.40025\ \text{L} = 400.3\ \text{mL}$$
>
> > [!success] Answer
> > **(a)** $m_{\text{Zn}} = 1.152\ \text{g}$.
> > **(b)** $V_{\text{STP}} = 395.0\ \text{mL}$ at classic STP ($1\ \text{atm}$), or $400.3\ \text{mL}$ at modern IUPAC STP ($1\ \text{bar}$).

---

## 2. Non-ideal gases and the van der Waals equation

### 2.1 Why real gases depart from ideality

Kinetic molecular theory assumes zero molecular volume and zero intermolecular attraction. Both assumptions fail when molecules are forced close together by **high pressure** or slowed down by **low temperature**.

To measure how far a real gas departs from ideal behavior, we define the **compressibility factor** $Z$:

$$Z = \frac{PV}{n R_u T} = \frac{P V_m}{R_u T}$$

An ideal gas satisfies $Z = 1$ identically, which every real gas approaches in the limit $P \to 0$. When $Z < 1$, intermolecular attractions pull molecules inward and reduce wall impact pressure below the ideal prediction; this regime dominates at moderate pressures when temperature is well below the gas's Boyle temperature. When $Z > 1$, short-range repulsions and finite molecular volume restrict the free space available for motion and raise pressure above the ideal prediction; this regime dominates at very high pressures for every gas and at all pressures for light, weakly attracting gases like $\text{H}_2$ and $\text{He}$ at room temperature.

### 2.2 The Van der Waals equation and Boyle temperature

Johannes van der Waals modified $PV = n R_u T$ with two species-specific constants to capture both effects:

$$\left(P + \frac{a n^2}{V^2}\right)(V - n b) = n R_u T \quad \Longleftrightarrow \quad P = \frac{n R_u T}{V - n b} - \frac{a n^2}{V^2}$$

- **Attraction constant $a$** ($\text{L}^2\cdot\text{atm/mol}^2$ or $\text{Pa}\cdot\text{m}^6/\text{mol}^2$): measures intermolecular attractive strength. Because attractions act between pairs of molecules, the pressure reduction scales with number density squared, $(n/V)^2$. Polar and hydrogen-bonding gases ($\text{H}_2\text{O}$, $\text{NH}_3$) and large polarizable gases ($\text{CO}_2$, $\text{Cl}_2$) have large $a$ values.
- **Excluded-volume constant $b$** ($\text{L/mol}$ or $\text{m}^3/\text{mol}$): accounts for the finite volume occupied by $1\ \text{mol}$ of molecules (equal to four times the actual hard-sphere volume of the molecules). Larger molecules have larger $b$ values.

| Gas | $a\ (\text{L}^2\cdot\text{atm/mol}^2)$ | $b\ (\text{L/mol})$ | $T_c\ (\text{K})$ | $P_c\ (\text{atm})$ | $T_B = a/(b R_u)\ (\text{K})$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| $\text{He}$ | $0.0341$ | $0.02370$ | $5.19$ | $2.24$ | $17.5$ |
| $\text{H}_2$ | $0.2444$ | $0.02661$ | $33.2$ | $12.8$ | $112$ |
| $\text{N}_2$ | $1.390$ | $0.03913$ | $126.2$ | $33.5$ | $433$ |
| $\text{CH}_4$ | $2.253$ | $0.04278$ | $190.6$ | $45.4$ | $642$ |
| $\text{CO}_2$ | $3.592$ | $0.04267$ | $304.2$ | $72.8$ | $1026$ |
| $\text{NH}_3$ | $4.170$ | $0.03707$ | $405.5$ | $111.3$ | $1371$ |
| $\text{H}_2\text{O}$ | $5.464$ | $0.03049$ | $647.1$ | $217.7$ | $2184$ |

Expanding the van der Waals equation in a low-pressure virial series gives the initial slope of $Z$ vs. $P$:

$$\left(\frac{\partial Z}{\partial P}\right)_{T, P \to 0} = \frac{1}{R_u T}\left(b - \frac{a}{R_u T}\right)$$

Setting this slope to zero defines the **Boyle temperature** $T_B$:

$$T_B = \frac{a}{b R_u}$$

At $T = T_B$, attractive and excluded-volume effects cancel at low-to-moderate pressures, so the real gas tracks $Z = 1$ over a wide pressure window. For $T < T_B$, the $Z$ curve dips below $1$ first ($\text{CO}_2$, $\text{CH}_4$, $\text{N}_2$ at $300\ \text{K}$). For $T > T_B$, the $Z$ curve rises above $1$ immediately ($\text{H}_2$ and $\text{He}$ at $300\ \text{K}$).

![[chem-gas-02-real-gas-z-and-vdw.webp|480]]
*Figure 2. Left: van der Waals compressibility factor $Z$ at $300\ \text{K}$ showing $\text{H}_2$ rising immediately above $Z = 1$ (since $300\ \text{K} > T_B$) while $\text{N}_2$, $\text{CH}_4$, and $\text{CO}_2$ dip below $Z = 1$. Right: $\text{CO}_2$ pressure-volume isotherms comparing ideal-gas hyperbolas against van der Waals curves near the critical point ($T_c = 304.2\ \text{K}$, $P_c = 72.8\ \text{atm}$).*

> [!example] Example 3: Ideal-Gas Error vs. Van der Waals Pressure for Compressed $\text{CO}_2$
> A rigid $1.00\ \text{L}$ cylinder holds $2.00\ \text{mol}$ of $\text{CO}_2$ at $300.0\ \text{K}$. Using $a = 3.592\ \text{L}^2\cdot\text{atm/mol}^2$ and $b = 0.04267\ \text{L/mol}$, calculate (a) the ideal-gas pressure, (b) the van der Waals pressure, (c) the percentage error of the ideal-gas prediction relative to the van der Waals value, and (d) the compressibility factor $Z$ and Boyle temperature $T_B$.
>
> **Solution**
>
> **(a) Ideal-gas pressure**
>
> $$P_{\text{ideal}} = \frac{n R_u T}{V} = \frac{(2.00\ \text{mol})(0.082057\ \text{L}\cdot\text{atm/mol}\cdot\text{K})(300.0\ \text{K})}{1.00\ \text{L}} = 49.234\ \text{atm}$$
>
> **(b) Van der Waals pressure**
>
> Compute the free volume and attraction correction separately:
>
> $$V - n b = 1.00\ \text{L} - (2.00\ \text{mol})(0.04267\ \text{L/mol}) = 0.91466\ \text{L}$$
>
> $$\frac{a n^2}{V^2} = \frac{(3.592\ \text{L}^2\cdot\text{atm/mol}^2)(2.00\ \text{mol})^2}{(1.00\ \text{L})^2} = 14.368\ \text{atm}$$
>
> $$P_{\text{vdW}} = \frac{(2.00)(0.082057)(300.0)}{0.91466} - 14.368 = 53.828 - 14.368 = 39.460\ \text{atm}$$
>
> **(c) Ideal-gas percentage error**
>
> $$\text{Percent error} = \frac{P_{\text{ideal}} - P_{\text{vdW}}}{P_{\text{vdW}}} \times 100\% = \frac{49.234 - 39.460}{39.460} \times 100\% = +24.77\%$$
>
> **(d) Compressibility factor $Z$ and Boyle temperature $T_B$**
>
> $$Z = \frac{P_{\text{vdW}} V}{n R_u T} = \frac{P_{\text{vdW}}}{P_{\text{ideal}}} = \frac{39.460}{49.234} = 0.8015$$
>
> $$T_B = \frac{a}{b R_u} = \frac{3.592\ \text{L}^2\cdot\text{atm/mol}^2}{(0.04267\ \text{L/mol})(0.082057\ \text{L}\cdot\text{atm/mol}\cdot\text{K})} = 1025.9\ \text{K}$$
>
> Because $300\ \text{K} \ll 1025.9\ \text{K}$, intermolecular attractions dominate and pull the real pressure nearly $20\%$ below the ideal prediction.
>
> > [!success] Answer
> > **(a)** $P_{\text{ideal}} = 49.23\ \text{atm}$; **(b)** $P_{\text{vdW}} = 39.46\ \text{atm}$; **(c)** ideal-gas overprediction $= +24.77\%$; **(d)** $Z = 0.8015$, $T_B = 1026\ \text{K}$.

### 2.3 Critical states and liquefaction

At the **critical point** $(T_c, P_c, V_c)$, the liquid and vapor phases become indistinguishable, and the critical isotherm exhibits a horizontal inflection point: $(\partial P / \partial V_m)_{T_c} = 0$ and $(\partial^2 P / \partial V_m^2)_{T_c} = 0$. Applying these two conditions to the van der Waals equation links $a$ and $b$ directly to measurable critical data:

$$a = \frac{27 R_u^2 T_c^2}{64 P_c}, \qquad b = \frac{R_u T_c}{8 P_c}, \qquad V_c = 3b$$

These relations also establish the fundamental engineering rule of gas liquefaction: **a gas cannot be liquefied by pressure alone if $T > T_c$**. Above $T_c$ and $P_c$, the substance exists as a supercritical fluid. Comparing gases across different substances uses **reduced properties**:

$$T_R = \frac{T}{T_c}, \qquad P_R = \frac{P}{P_c}$$

By the **principle of corresponding states**, different real gases at the same $(T_R, P_R)$ share approximately the same compressibility factor $Z$. For detailed engineering lookup using Nelson-Obert generalized $Z$-charts and thermodynamic property tables, see [[Equations of State; Ideal and Real Gases]].

> [!example] Example 4: Estimating Van der Waals Constants and Liquefaction Limits for Ammonia
> Ammonia ($\text{NH}_3$, a common industrial refrigerant) has critical constants $T_c = 405.5\ \text{K}$ ($132.35{}^\circ\text{C}$) and $P_c = 111.3\ \text{atm}$. (a) Estimate its van der Waals constants $a$ and $b$ from critical data and compute its Boyle temperature $T_B$. (b) Determine whether $\text{NH}_3$ can be liquefied by compression at $25{}^\circ\text{C}$ and at $150{}^\circ\text{C}$, and compute $T_R$ at both temperatures plus $P_R$ at $20\ \text{atm}$.
>
> **Solution**
>
> **(a) Van der Waals constants from critical data**
>
> $$a = \frac{27 R_u^2 T_c^2}{64 P_c} = \frac{27(0.082057\ \text{L}\cdot\text{atm/mol}\cdot\text{K})^2 (405.5\ \text{K})^2}{64(111.3\ \text{atm})} = 4.197\ \text{L}^2\cdot\text{atm/mol}^2$$
>
> $$b = \frac{R_u T_c}{8 P_c} = \frac{(0.082057\ \text{L}\cdot\text{atm/mol}\cdot\text{K})(405.5\ \text{K})}{8(111.3\ \text{atm})} = 0.03737\ \text{L/mol}$$
>
> (Compare with tabulated empirical values $a = 4.170\ \text{L}^2\cdot\text{atm/mol}^2$ and $b = 0.03707\ \text{L/mol}$, within $0.8\%$.)
>
> $$T_B = \frac{a}{b R_u} = \frac{4.197}{(0.03737)(0.082057)} = 1368.6\ \text{K}$$
>
> **(b) Reduced properties and liquefaction feasibility**
>
> At $25{}^\circ\text{C}$ ($298.15\ \text{K}$):
>
> $$T_R = \frac{298.15\ \text{K}}{405.5\ \text{K}} = 0.735 < 1 \quad \text{(liquefiable by compression)}$$
>
> At $150{}^\circ\text{C}$ ($423.15\ \text{K}$):
>
> $$T_R = \frac{423.15\ \text{K}}{405.5\ \text{K}} = 1.044 > 1 \quad \text{(cannot be liquefied by pressure alone)}$$
>
> At $20.0\ \text{atm}$:
>
> $$P_R = \frac{20.0\ \text{atm}}{111.3\ \text{atm}} = 0.1797$$
>
> > [!success] Answer
> > **(a)** $a \approx 4.20\ \text{L}^2\cdot\text{atm/mol}^2$, $b \approx 0.0374\ \text{L/mol}$, $T_B \approx 1369\ \text{K}$.
> > **(b)** At $25{}^\circ\text{C}$ ($T_R = 0.735$), $\text{NH}_3$ can be liquefied by compression; at $150{}^\circ\text{C}$ ($T_R = 1.044$), it cannot. At $20\ \text{atm}$, $P_R = 0.180$.

---

## 3. Solution chemistry and Henry's law

### 3.1 Solution thermodynamics and temperature trends

A **solution** is a homogeneous mixture of a **solute** (minor component) dissolved in a **solvent** (major component, or the component that retains its phase). Whether a solute dissolves depends on the balance of three energetic steps: separating solute-solute interactions (endothermic), separating solvent-solvent interactions (endothermic), and forming solute-solvent interactions (exothermic). Polar and ionic solutes dissolve readily in polar solvents like water because strong ion-dipole or hydrogen-bonding interactions offset the lattice energy ("like dissolves like").

Temperature affects solids and gases in opposite directions:

For most solid solutes in water, dissolution is endothermic, so solubility rises with temperature (notable engineering exceptions are $\text{CaSO}_4$ and $\text{CaCO}_3$, whose inverse solubility drives hard scale inside boiler tubes and heat exchangers). For gases in water, solute-solute attraction is already negligible, so trapping gas molecules inside a liquid cage is exothermic ($\Delta H_{\text{soln}} < 0$); raising temperature therefore drives dissolved gas out of solution and lowers gas solubility.

### 3.2 Henry's Law for dissolved gases

At constant temperature, the equilibrium concentration of a sparingly soluble gas in a liquid is directly proportional to the **partial pressure** of that gas above the liquid surface:

$$C_g = k_H P_g$$

where $C_g$ is the dissolved gas concentration ($\text{mol/L}$), $P_g$ is the gas partial pressure above the liquid ($\text{atm}$), and $k_H$ is the Henry's law constant ($\text{mol/L}\cdot\text{atm}$) at temperature $T$. Note that some thermodynamics texts write the reciprocal form $P_g = H x_g$ using mole fraction $x_g$; always check the units of the given constant before substituting.

Henry's law explains why steam power plants pass boiler feedwater through a **thermal deaerator** near $100{}^\circ\text{C}$: heating water lowers $k_H$, while steam scrubbing lowers $P_{\text{O}_2}$ above the liquid toward zero, driving corrosive dissolved oxygen ($\text{O}_2$) and carbon dioxide ($\text{CO}_2$) out of the feedwater before it enters the economizer and boiler drums.

![[chem-gas-03-henry-solubility-temp.webp|480]]
*Figure 3. Left: Saturation dissolved oxygen in freshwater under $1\ \text{atm}$ air drops from $14.6\ \text{mg/L}$ at $0{}^\circ\text{C}$ to $0\ \text{mg/L}$ at boiling, the operating principle of thermal deaerators. Right: Henry's law linearity at $25{}^\circ\text{C}$ showing $\text{CO}_2$ is roughly 27 times more soluble per atmosphere than $\text{O}_2$.*

> [!example] Example 5: Dissolved Oxygen in Cooling Water and Carbon Dioxide in Pressurized Water
> At $25.0{}^\circ\text{C}$, the Henry's law constants in water are $k_H(\text{O}_2) = 1.28 \times 10^{-3}\ \text{mol/L}\cdot\text{atm}$ and $k_H(\text{CO}_2) = 3.40 \times 10^{-2}\ \text{mol/L}\cdot\text{atm}$. (a) Find the equilibrium dissolved $\text{O}_2$ concentration in $\text{mol/L}$ and $\text{mg/L}$ ($\text{ppm}$) for an open cooling-tower basin exposed to air at $1.00\ \text{atm}$ ($21.0\%\ \text{O}_2$ by mole). (b) Find the dissolved $\text{CO}_2$ concentration in $\text{mol/L}$ and $\text{g/L}$ inside a beverage tank pressurized with pure $\text{CO}_2$ at $3.50\ \text{atm}$.
>
> **Solution**
>
> **(a) Dissolved $\text{O}_2$ in open cooling water**
>
> Partial pressure of $\text{O}_2$ in air:
>
> $$P_{\text{O}_2} = (0.210)(1.00\ \text{atm}) = 0.210\ \text{atm}$$
>
> Apply Henry's law:
>
> $$C_{\text{O}_2} = k_H P_{\text{O}_2} = (1.28 \times 10^{-3}\ \text{mol/L}\cdot\text{atm})(0.210\ \text{atm}) = 2.688 \times 10^{-4}\ \text{mol/L}$$
>
> Convert to $\text{mg/L}$ using $M_{\text{O}_2} = 32.00\ \text{g/mol}$:
>
> $$C_{\text{O}_2} = (2.688 \times 10^{-4}\ \text{mol/L})(32.00\ \text{g/mol})(1000\ \text{mg/g}) = 8.60\ \text{mg/L}$$
>
> **(b) Dissolved $\text{CO}_2$ at $3.50\ \text{atm}$**
>
> $$C_{\text{CO}_2} = (3.40 \times 10^{-2}\ \text{mol/L}\cdot\text{atm})(3.50\ \text{atm}) = 0.1190\ \text{mol/L}$$
>
> Convert to $\text{g/L}$ using $M_{\text{CO}_2} = 44.01\ \text{g/mol}$:
>
> $$C_{\text{CO}_2} = (0.1190\ \text{mol/L})(44.01\ \text{g/mol}) = 5.24\ \text{g/L}$$
>
> > [!success] Answer
> > **(a)** $C_{\text{O}_2} = 2.69 \times 10^{-4}\ \text{M} = 8.60\ \text{mg/L}$ ($\text{ppm}$).
> > **(b)** $C_{\text{CO}_2} = 0.119\ \text{M} = 5.24\ \text{g/L}$.

---

## 4. Molarity and molality conversions

### 4.1 Core concentration definitions

Every concentration unit is a ratio of solute amount to either **total solution** or **pure solvent**. Keeping the denominator straight prevents nearly every board-exam mistake in this chapter.

> [!info] Concentration Definitions
> - **Molarity ($M$, units $\text{mol/L}$):** moles of solute per **liter of total solution**.[^capote-molarity]
>   $$M = \frac{n_{\text{solute}}}{V_{\text{solution (L)}}}$$
> - **Molality ($m$, units $\text{mol/kg}$):** moles of solute per **kilogram of pure solvent** (not solution).
>   $$m = \frac{n_{\text{solute}}}{m_{\text{solvent (kg)}}}$$
> - **Mole fraction ($X_i$, dimensionless):** moles of component $i$ divided by total moles of all components.
>   $$X_i = \frac{n_i}{n_{\text{solute}} + n_{\text{solvent}}}, \qquad \sum X_i = 1$$
> - **Mass percent ($\%\text{ w/w}$):** mass of solute divided by total mass of solution, times $100\%$.
>   $$\%\text{ w/w} = \frac{m_{\text{solute}}}{m_{\text{solute}} + m_{\text{solvent}}} \times 100\%$$
> - **Parts per million ($\text{ppm}$):** milligrams of solute per kilogram of solution; for dilute aqueous solutions ($\rho \approx 1.00\ \text{g/mL}$), $1\ \text{ppm} \approx 1\ \text{mg/L}$.

### 4.2 Temperature dependence of molarity and molality

Liquid volume expands when heated, so the denominator $V_{\text{solution}}$ in molarity increases with temperature and $M$ decreases slightly even though no solute enters or leaves the flask. Mass is invariant under temperature change, so **molality $m$, mole fraction $X_i$, and mass percent $\%\text{ w/w}$ are strictly temperature-independent**. That is why boiling-point elevation and freezing-point depression (processes that span a wide temperature range) use molality rather than molarity.

In dilute aqueous solutions (below roughly $0.5\ \text{M}$ at room temperature), $1\ \text{L}$ of solution contains almost $1\ \text{kg}$ of water, so $m \approx M$. At higher concentrations, solute mass displaces water from each liter of solution, so $m$ climbs well above $M$.

![[chem-gas-04-molarity-molality-bridge.webp|480]]
*Figure 4. Molarity ($M$) versus molality ($m$) for aqueous $\text{H}_2\text{SO}_4$ and $\text{NaCl}$ at $20{}^\circ\text{C}$. Both curves hug the $m = M$ line below $1\ \text{M}$ and bend upward as concentrated solute displaces solvent mass.*

### 4.3 The basis method and closed-form conversion shortcuts

You never need to memorize a dozen conversion formulas if you adopt a **fixed basis**:

- Starting from **$M$**: assume **$1.000\ \text{L}$ of solution** ($m_{\text{soln}} = 1000\rho\ \text{g}$, $n_{\text{solute}} = M\ \text{mol}$, $m_{\text{solute}} = M \cdot M_{\text{solute}}$, and $m_{\text{solvent}} = m_{\text{soln}} - m_{\text{solute}}$).
- Starting from **$\%\text{ w/w}$**: assume **$100.0\ \text{g}$ of solution** (or $1.000\ \text{L}$ if density $\rho$ is given).
- Starting from **$m$**: assume **$1.000\ \text{kg}$ ($1000\ \text{g}$) of pure solvent** ($n_{\text{solute}} = m\ \text{mol}$, $m_{\text{soln}} = 1000 + m \cdot M_{\text{solute}}$).

Density $\rho$ (in $\text{g/mL}$) is the **only bridge** between volume-based $M$ and mass-based ($m$, $\%\text{ w/w}$, $X_i$). Two closed-form shortcuts derived directly from the $1\ \text{L}$ basis save time on exams:

$$M = \frac{10\,(\%\text{ w/w})\,\rho}{M_{\text{solute}}}, \qquad m = \frac{1000\,M}{1000\,\rho - M\,M_{\text{solute}}}$$

where $\%\text{ w/w}$ is entered as a percentage number (e.g., $98.0$ for $98.0\%$), $\rho$ is in $\text{g/mL}$, and $M_{\text{solute}}$ is in $\text{g/mol}$.

### 4.4 Dilution and stream mixing

Adding pure solvent changes volume without changing solute moles, giving the **dilution law**:

$$M_1 V_1 = M_2 V_2$$

When two or more solutions of the **same solute** are combined and diluted to final volume $V_{\text{final}}$, total moles are conserved:

$$M_{\text{mix}} V_{\text{final}} = M_1 V_1 + M_2 V_2 + \cdots$$

> [!tip] Quick fact
> When diluting concentrated acids ($\text{H}_2\text{SO}_4$, $\text{HCl}$, $\text{HNO}_3$), always **add acid to water slowly** ("A to W") while stirring. Adding water to concentrated sulfuric acid releases intense heat of hydration inside a small water layer, which can flash-boil and splatter acid.

> [!example] Example 6: Full Concentration Profile and Dilution of Concentrated Sulfuric Acid
> Commercial reagent-grade sulfuric acid ($\text{H}_2\text{SO}_4$, $M_{\text{solute}} = 98.08\ \text{g/mol}$) is labeled $98.0\%\ \text{w/w}$ with density $\rho = 1.84\ \text{g/mL}$. (a) Calculate its molarity $M$, normality $N$ (for complete neutralization), molality $m$, and mole fraction $X_{\text{H}_2\text{SO}_4}$. (b) What volume of this concentrated acid is required to prepare $500.0\ \text{mL}$ of $2.00\ \text{M}\ \text{H}_2\text{SO}_4$?
>
> **Solution**
>
> **(a) Basis: $1.000\ \text{L}$ ($1000\ \text{mL}$) of concentrated solution**
>
> Total mass of solution:
>
> $$m_{\text{soln}} = (1000\ \text{mL})(1.84\ \text{g/mL}) = 1840.0\ \text{g}$$
>
> Mass of solute and mass of water solvent:
>
> $$m_{\text{H}_2\text{SO}_4} = (0.980)(1840.0\ \text{g}) = 1803.2\ \text{g}$$
>
> $$m_{\text{H}_2\text{O}} = 1840.0\ \text{g} - 1803.2\ \text{g} = 36.8\ \text{g} = 0.0368\ \text{kg}$$
>
> Moles of solute and water ($M_{\text{H}_2\text{O}} = 18.015\ \text{g/mol}$):
>
> $$n_{\text{H}_2\text{SO}_4} = \frac{1803.2\ \text{g}}{98.08\ \text{g/mol}} = 18.385\ \text{mol}$$
>
> $$n_{\text{H}_2\text{O}} = \frac{36.8\ \text{g}}{18.015\ \text{g/mol}} = 2.043\ \text{mol}$$
>
> Compute each concentration measure:
>
> $$M = \frac{18.385\ \text{mol}}{1.000\ \text{L}} = 18.38\ \text{M}$$
>
> $$N = z_{\text{eq}} M = (2)(18.385\ \text{M}) = 36.77\ \text{N}$$
>
> $$m = \frac{18.385\ \text{mol}}{0.0368\ \text{kg}} = 499.6\ \text{mol/kg}$$
>
> $$X_{\text{H}_2\text{SO}_4} = \frac{18.385}{18.385 + 2.043} = 0.9000$$
>
> **(b) Volume required for dilution to $500.0\ \text{mL}$ of $2.00\ \text{M}$**
>
> $$V_1 = \frac{M_2 V_2}{M_1} = \frac{(2.00\ \text{M})(500.0\ \text{mL})}{18.385\ \text{M}} = 54.39\ \text{mL}$$
>
> > [!success] Answer
> > **(a)** $M = 18.38\ \text{M}$, $N = 36.77\ \text{N}$, $m = 499.6\ \text{m}$, $X_{\text{H}_2\text{SO}_4} = 0.9000$.
> > **(b)** Measure $54.4\ \text{mL}$ of concentrated $\text{H}_2\text{SO}_4$, add it slowly to water, and bring the total volume to $500.0\ \text{mL}$.

> [!example] Example 7: Mixing Hydrochloric Acid Streams and Converting Molarity to Molality
> (a) A technician mixes $250.0\ \text{mL}$ of $1.50\ \text{M}\ \text{HCl}$ with $400.0\ \text{mL}$ of $0.60\ \text{M}\ \text{HCl}$ and adds deionized water to bring the final volume to $1.000\ \text{L}$. Find the final molarity. (b) An aqueous $3.50\ \text{M}\ \text{NaOH}$ solution ($M_{\text{NaOH}} = 40.00\ \text{g/mol}$) has density $\rho = 1.131\ \text{g/mL}$. Find its molality $m$ and mass percent $\%\text{ w/w}$.
>
> **Solution**
>
> **(a) Mixing $\text{HCl}$ solutions**
>
> $$n_1 = (1.50\ \text{mol/L})(0.2500\ \text{L}) = 0.375\ \text{mol}$$
>
> $$n_2 = (0.60\ \text{mol/L})(0.4000\ \text{L}) = 0.240\ \text{mol}$$
>
> $$M_{\text{mix}} = \frac{0.375 + 0.240\ \text{mol}}{1.000\ \text{L}} = 0.615\ \text{M}$$
>
> **(b) Basis: $1.000\ \text{L}$ of $3.50\ \text{M}\ \text{NaOH}$**
>
> $$m_{\text{soln}} = (1000\ \text{mL})(1.131\ \text{g/mL}) = 1131.0\ \text{g}$$
>
> $$m_{\text{NaOH}} = (3.50\ \text{mol})(40.00\ \text{g/mol}) = 140.0\ \text{g}$$
>
> $$m_{\text{H}_2\text{O}} = 1131.0\ \text{g} - 140.0\ \text{g} = 991.0\ \text{g} = 0.9910\ \text{kg}$$
>
> $$m = \frac{3.50\ \text{mol}}{0.9910\ \text{kg}} = 3.532\ \text{mol/kg}$$
>
> $$\%\text{ w/w} = \frac{140.0\ \text{g}}{1131.0\ \text{g}} \times 100\% = 12.38\%$$
>
> > [!success] Answer
> > **(a)** $M_{\text{mix}} = 0.615\ \text{M}$.
> > **(b)** $m = 3.532\ \text{m}$, $\%\text{ w/w} = 12.38\%$.

---

## 5. Normality and titration stoichiometry

### 5.1 Equivalence factor and reaction dependence

In molarity, $1\ \text{mol}$ of $\text{H}_2\text{SO}_4$ neutralizes $2\ \text{mol}$ of $\text{NaOH}$, so you must always carry the stoichiometric ratio from the balanced equation. **Normality ($N$)** absorbs that ratio into the concentration unit itself by counting **equivalents** of reactive capacity (protons donated/accepted, electrons transferred, or ionic charge equivalents) per liter of solution:

$$N = \frac{\text{equivalents of solute}}{V_{\text{solution (L)}}} = z_{\text{eq}}\,M, \qquad \text{EW} = \frac{M_{\text{solute}}}{z_{\text{eq}}}$$

where $z_{\text{eq}}$ is the **equivalence factor** ($\text{eq/mol}$) and $\text{EW}$ is the **equivalent weight** ($\text{g/eq}$). Because $1\ \text{equivalent}$ of acid always neutralizes exactly $1\ \text{equivalent}$ of base (and $1\ \text{equivalent}$ of oxidant always consumes $1\ \text{equivalent}$ of reductant), every titration at the equivalence point obeys the symmetric identity:

$$N_1 V_1 = N_2 V_2$$

Determine $z_{\text{eq}}$ from the **specific reaction being performed**:

1. **Acid-base reactions:** $z_{\text{eq}}$ equals the number of $\text{H}^+$ donated or $\text{OH}^-$ neutralized **in that reaction** (e.g., $\text{H}_2\text{SO}_4 \to \text{SO}_4^{2-}$ has $z_{\text{eq}} = 2$; $\text{H}_3\text{PO}_4 \to \text{H}_2\text{PO}_4^-$ has $z_{\text{eq}} = 1$, whereas complete neutralization to $\text{PO}_4^{3-}$ has $z_{\text{eq}} = 3$).
2. **Redox reactions:** $z_{\text{eq}}$ equals the number of **electrons gained or lost per formula unit** in the balanced half-reaction (e.g., $\text{MnO}_4^- \to \text{Mn}^{2+}$ in acid transfers $5 e^-$, so $z_{\text{eq}} = 5$; $\text{MnO}_4^- \to \text{MnO}_2$ in neutral/basic medium transfers $3 e^-$, so $z_{\text{eq}} = 3$).
3. **Ionic salts and water hardness:** $z_{\text{eq}}$ equals the total positive (or negative) ionic charge per formula unit (e.g., $\text{CaCO}_3$ has $\text{Ca}^{2+} \implies z_{\text{eq}} = 2$, $\text{EW} = 50.04\ \text{g/eq}$; $\text{Al}_2(\text{SO}_4)_3$ has $2 \times (+3) = 6 \implies z_{\text{eq}} = 6$).

![[chem-gas-05-normality-equivalence-map.webp|480]]
*Figure 5. Equivalence factor $z_{\text{eq}}$ across common acid-base, redox, and water-treatment species. Notice that $\text{KMnO}_4$ changes from $z_{\text{eq}} = 3$ in basic solution to $z_{\text{eq}} = 5$ in acidic solution because normality depends on the reaction, not only on the chemical formula.*

> [!tip] Quick fact
> Because $z_{\text{eq}}$ is reaction-dependent, a bottle labeled "$0.10\ \text{M}\ \text{KMnO}_4$" is unambiguous, whereas "$0.50\ \text{N}\ \text{KMnO}_4$" is only valid for acidic titrations where $\text{MnO}_4^-$ reduces to $\text{Mn}^{2+}$. If the same bottle is used in a basic titration ($\text{MnO}_4^- \to \text{MnO}_2$), its normality drops to $0.30\ \text{N}$.

> [!example] Example 8: Acid-Base Neutralization Using Normality
> What volume of $0.250\ \text{N}\ \text{H}_2\text{SO}_4$ is required to completely neutralize $40.0\ \text{mL}$ of $0.150\ \text{M}\ \text{Ca(OH)}_2$? Also state the molarity of the $\text{H}_2\text{SO}_4$ solution.
>
> **Solution**
>
> Convert $\text{Ca(OH)}_2$ ($z_{\text{eq}} = 2$ for complete neutralization) from molarity to normality:
>
> $$N_{\text{base}} = z_{\text{eq}} M_{\text{base}} = (2)(0.150\ \text{M}) = 0.300\ \text{N}$$
>
> Apply $N_{\text{acid}} V_{\text{acid}} = N_{\text{base}} V_{\text{base}}$:
>
> $$V_{\text{acid}} = \frac{N_{\text{base}} V_{\text{base}}}{N_{\text{acid}}} = \frac{(0.300\ \text{N})(40.0\ \text{mL})}{0.250\ \text{N}} = 48.0\ \text{mL}$$
>
> Molarity of the sulfuric acid ($z_{\text{eq}} = 2$):
>
> $$M_{\text{acid}} = \frac{N_{\text{acid}}}{z_{\text{eq}}} = \frac{0.250\ \text{N}}{2} = 0.125\ \text{M}$$
>
> > [!success] Answer
> > $V_{\text{acid}} = 48.0\ \text{mL}$ of $0.250\ \text{N}$ ($0.125\ \text{M}$) $\text{H}_2\text{SO}_4$.

> [!example] Example 9: Reaction-Dependent Normality of Potassium Permanganate
> Potassium permanganate ($\text{KMnO}_4$, $M = 158.034\ \text{g/mol}$) is used as an oxidizing titrant. (a) Compute its equivalent weight in acidic medium ($\text{MnO}_4^- \to \text{Mn}^{2+}$) and in basic medium ($\text{MnO}_4^- \to \text{MnO}_2$). (b) What mass of $\text{KMnO}_4$ is needed to prepare $500.0\ \text{mL}$ of $0.100\ \text{N}$ solution for an acidic $\text{Fe}^{2+}$ titration? (c) What are the molarity of that bottle and its normality if used instead in a basic titration?
>
> **Solution**
>
> **(a) Equivalent weights**
>
> In acidic medium, $\text{Mn}$ drops from $+7$ to $+2$ ($z_{\text{eq}} = 5$):
>
> $$\text{EW}_{\text{acidic}} = \frac{158.034\ \text{g/mol}}{5\ \text{eq/mol}} = 31.607\ \text{g/eq}$$
>
> In basic medium, $\text{Mn}$ drops from $+7$ to $+4$ ($z_{\text{eq}} = 3$):
>
> $$\text{EW}_{\text{basic}} = \frac{158.034\ \text{g/mol}}{3\ \text{eq/mol}} = 52.678\ \text{g/eq}$$
>
> **(b) Mass for $500.0\ \text{mL}$ of $0.100\ \text{N}$ acidic titrant**
>
> $$\text{equivalents} = N V = (0.100\ \text{eq/L})(0.5000\ \text{L}) = 0.0500\ \text{eq}$$
>
> $$m_{\text{KMnO}_4} = (0.0500\ \text{eq})(31.607\ \text{g/eq}) = 1.5803\ \text{g}$$
>
> **(c) Molarity and normality in basic medium**
>
> $$M = \frac{N_{\text{acidic}}}{5} = \frac{0.100\ \text{N}}{5} = 0.0200\ \text{M}$$
>
> $$N_{\text{basic}} = z_{\text{eq,basic}} M = (3)(0.0200\ \text{M}) = 0.0600\ \text{N}$$
>
> > [!success] Answer
> > **(a)** $\text{EW}_{\text{acidic}} = 31.61\ \text{g/eq}$, $\text{EW}_{\text{basic}} = 52.68\ \text{g/eq}$.
> > **(b)** $m_{\text{KMnO}_4} = 1.580\ \text{g}$.
> > **(c)** $M = 0.0200\ \text{M}$; if used in basic medium, $N = 0.0600\ \text{N}$.

---

## 6. Colligative properties and osmotic pressure

### 6.1 Particle count and the van 't Hoff factor $i$

**Colligative properties** depend on the **total concentration of dissolved solute particles**, not on their chemical identity. Dissolving a nonvolatile solute lowers the solvent's escaping tendency (vapor pressure), which widens the liquid phase window on a pressure-temperature diagram: the boiling point rises and the freezing point drops.

For strong electrolytes that dissociate into ions, we multiply the nominal solute concentration by the **van 't Hoff factor $i$**:

- Non-electrolytes (glucose, urea, ethylene glycol): $i = 1$.
- Ideal complete dissociation: $\text{NaCl} \to \text{Na}^+ + \text{Cl}^-$ ($i_{\text{ideal}} = 2$); $\text{CaCl}_2 \to \text{Ca}^{2+} + 2\text{Cl}^-$ ($i_{\text{ideal}} = 3$); $\text{Al}_2(\text{SO}_4)_3$ ($i_{\text{ideal}} = 5$).
- Real concentrated electrolytes: ion pairing pulls the effective $i$ slightly below $i_{\text{ideal}}$ (e.g., seawater $\text{NaCl}$ has $i \approx 1.85$ rather than $2.00$).

### 6.2 The four colligative equations

| Property | Equation | Concentration Variable | Key Water Constants |
| :--- | :--- | :---: | :--- |
| **Vapor-pressure lowering (Raoult's Law)** | $P_{\text{soln}} = X_{\text{solvent}} P^\circ_{\text{solvent}}, \quad \Delta P = X_{\text{solute}} P^\circ_{\text{solvent}}$ | Mole fraction $X$ | $P^\circ_{\text{H}_2\text{O}}(25{}^\circ\text{C}) = 23.8\ \text{mmHg}$ |
| **Boiling-point elevation** | $\Delta T_b = T_b - T_b^\circ = i K_b m$ | Molality $m$ | $K_b = 0.512{}^\circ\text{C/m}$, $T_b^\circ = 100.0{}^\circ\text{C}$ |
| **Freezing-point depression** | $\Delta T_f = T_f^\circ - T_f = i K_f m$ | Molality $m$ | $K_f = 1.86{}^\circ\text{C/m}$, $T_f^\circ = 0.0{}^\circ\text{C}$ |
| **Osmotic pressure** | $\Pi = i M R_u T$ | Molarity $M$ | $R_u = 0.082057\ \text{L}\cdot\text{atm/mol}\cdot\text{K}$ |

![[chem-gas-06-colligative-phase-diagram.webp|480]]
*Figure 6. Schematic phase diagram comparing pure water (solid blue) against an aqueous solution (dashed red). Lowering the vapor-pressure curve pulls the $1.0\ \text{atm}$ boiling point up by $\Delta T_b$ and shifts the solid-liquid boundary left by $\Delta T_f$ and widens the liquid phase range.*

Because osmotic pressure scales with $R_u T$, even moderate salt concentrations generate huge pressures. Seawater has an osmotic pressure near $27\text{--}30\ \text{atm}$ ($2.7\text{--}3.0\ \text{MPa}$), which is why industrial reverse-osmosis (RO) desalination pumps must operate at $5.5\text{--}7.0\ \text{MPa}$ to overcome osmotic back-pressure and drive freshwater through the semipermeable membrane.[^ro-pressure]

> [!example] Example 10: Reverse Osmosis Pressure of Seawater and Molar Mass from Freezing-Point Depression
> (a) Model seawater as $3.50\%\ \text{w/w}\ \text{NaCl}$ ($M_{\text{NaCl}} = 58.44\ \text{g/mol}$) with density $\rho = 1.025\ \text{g/mL}$ at $25.0{}^\circ\text{C}$. Calculate its osmotic pressure in $\text{atm}$ and $\text{MPa}$ assuming ideal dissociation ($i = 2.00$) and realistic ion pairing ($i = 1.85$). (b) Dissolving $12.0\ \text{g}$ of an unknown non-electrolyte in $250.0\ \text{g}$ of pure water lowers the freezing point to $-0.930{}^\circ\text{C}$. Find the molar mass of the unknown solute ($K_f = 1.86{}^\circ\text{C/m}$).
>
> **Solution**
>
> **(a) Osmotic pressure of seawater**
>
> Convert $3.50\%\ \text{w/w}\ \text{NaCl}$ to molarity:
>
> $$M_{\text{NaCl}} = \frac{10\,(\%\text{ w/w})\,\rho}{M_{\text{solute}}} = \frac{10(3.50)(1.025)}{58.44} = 0.6139\ \text{M}$$
>
> At $T = 298.15\ \text{K}$, with ideal dissociation ($i = 2.00$):
>
> $$\Pi_{\text{ideal}} = i M R_u T = (2.00)(0.6139\ \text{mol/L})(0.082057\ \text{L}\cdot\text{atm/mol}\cdot\text{K})(298.15\ \text{K}) = 30.04\ \text{atm}$$
>
> $$\Pi_{\text{ideal}} = (30.04\ \text{atm})(0.101325\ \text{MPa/atm}) = 3.04\ \text{MPa}$$
>
> With realistic ion pairing ($i = 1.85$):
>
> $$\Pi_{\text{actual}} = (1.85)(0.6139)(0.082057)(298.15) = 27.78\ \text{atm} = 2.82\ \text{MPa}$$
>
> **(b) Molar mass from freezing-point depression**
>
> Since the solute is a non-electrolyte ($i = 1$) and $\Delta T_f = 0.000 - (-0.930) = 0.930{}^\circ\text{C}$:
>
> $$m = \frac{\Delta T_f}{i K_f} = \frac{0.930{}^\circ\text{C}}{(1)(1.86{}^\circ\text{C/m})} = 0.500\ \text{mol/kg}$$
>
> Compute moles in $0.2500\ \text{kg}$ of water:
>
> $$n_{\text{solute}} = (0.500\ \text{mol/kg})(0.2500\ \text{kg}) = 0.1250\ \text{mol}$$
>
> $$M_{\text{unk}} = \frac{12.0\ \text{g}}{0.1250\ \text{mol}} = 96.0\ \text{g/mol}$$
>
> > [!success] Answer
> > **(a)** $\Pi = 30.0\ \text{atm}$ ($3.04\ \text{MPa}$) for $i = 2.00$, or $27.8\ \text{atm}$ ($2.82\ \text{MPa}$) for $i = 1.85$.
> > **(b)** $M_{\text{unk}} = 96.0\ \text{g/mol}$.

---

## 7. Self-checks

> [!question]- Check 1: Speed ratio of hydrogen vs. oxygen
> At the same temperature, how many times faster is the root-mean-square speed of $\text{H}_2$ ($M = 2.016\ \text{g/mol}$) compared to $\text{O}_2$ ($M = 32.00\ \text{g/mol}$)?
>
> > [!success]- Solution
> > $$\frac{u_{\text{rms}}(\text{H}_2)}{u_{\text{rms}}(\text{O}_2)} = \sqrt{\frac{M_{\text{O}_2}}{M_{\text{H}_2}}} = \sqrt{\frac{32.00}{2.016}} = 3.98$$
> > Hydrogen molecules move nearly **4 times faster** than oxygen molecules at the same temperature.

> [!question]- Check 2: Sign of $Z - 1$ for real gases at $300\ \text{K}$
> Without calculating $Z$ numerically, explain why $\text{CO}_2$ ($T_B = 1026\ \text{K}$) has $Z < 1$ at $300\ \text{K}$ and $40\ \text{atm}$, whereas $\text{H}_2$ ($T_B = 112\ \text{K}$) has $Z > 1$ at the same conditions.
>
> > [!success]- Solution
> > At $300\ \text{K}$, $\text{CO}_2$ is far below its Boyle temperature ($300\ \text{K} < 1026\ \text{K}$), so intermolecular attractions outweigh excluded volume at moderate pressure and pull $Z$ below $1$. Hydrogen is far above its Boyle temperature ($300\ \text{K} > 112\ \text{K}$), so finite molecular volume dominates immediately and pushes $Z$ above $1$.

> [!question]- Check 3: Why thermal deaerators heat feedwater
> Why does heating boiler feedwater from $25{}^\circ\text{C}$ to $100{}^\circ\text{C}$ in a vented deaerator remove dissolved $\text{O}_2$?
>
> > [!success]- Solution
> > Gas dissolution in water is exothermic, so raising temperature lowers the Henry's law constant $k_H$ sharply. At the same time, steam scrubbing lowers the partial pressure $P_{\text{O}_2}$ above the water toward zero. By $C_{\text{O}_2} = k_H P_{\text{O}_2}$, both factors drive dissolved oxygen out of solution.

> [!question]- Check 4: Converting mass percent glucose to $M$ and $m$
> An aqueous glucose solution ($\text{C}_6\text{H}_{12}\text{O}_6$, $M = 180.16\ \text{g/mol}$) is $10.0\%\ \text{w/w}$ with density $\rho = 1.038\ \text{g/mL}$. Compute both its molarity $M$ and molality $m$.
>
> > [!success]- Solution
> > Using the shortcut for molarity:
> > $$M = \frac{10(10.0)(1.038)}{180.16} = 0.576\ \text{M}$$
> > Using a $1000\ \text{g}$ solution basis ($100.0\ \text{g}$ glucose, $900.0\ \text{g} = 0.900\ \text{kg}$ water):
> > $$m = \frac{100.0 / 180.16}{0.900\ \text{kg}} = 0.617\ \text{m}$$
> > Notice that $m > M$ even at a modest $10\%$ concentration because the glucose mass displaces water in each liter.

> [!question]- Check 5: Partial vs. complete neutralization of $\text{H}_3\text{PO}_4$
> A bottle contains $0.20\ \text{M}\ \text{H}_3\text{PO}_4$. What is its normality if it reacts with $\text{NaOH}$ to form (a) $\text{NaH}_2\text{PO}_4$ and (b) $\text{Na}_3\text{PO}_4$?
>
> > [!success]- Solution
> > **(a)** Forming $\text{NaH}_2\text{PO}_4$ replaces only $1\ \text{H}^+$, so $z_{\text{eq}} = 1$ and $N = (1)(0.20) = 0.20\ \text{N}$.
> > **(b)** Forming $\text{Na}_3\text{PO}_4$ replaces all $3\ \text{H}^+$, so $z_{\text{eq}} = 3$ and $N = (3)(0.20) = 0.60\ \text{N}$.

> [!question]- Check 6: Excess reagent normality after mixing acid and base
> If $30.0\ \text{mL}$ of $0.10\ \text{M}\ \text{H}_2\text{SO}_4$ is mixed with $40.0\ \text{mL}$ of $0.10\ \text{M}\ \text{NaOH}$, is the resulting solution acidic or basic, and what is the normality of the excess reagent (assuming additive volumes)?
>
> > [!success]- Solution
> > Acid equivalents ($N_a = 2 \times 0.10 = 0.20\ \text{N}$): $\text{eq}_a = (0.20)(0.0300\ \text{L}) = 0.0060\ \text{eq}$.
> > Base equivalents ($N_b = 1 \times 0.10 = 0.10\ \text{N}$): $\text{eq}_b = (0.10)(0.0400\ \text{L}) = 0.0040\ \text{eq}$.
> > Excess acid $= 0.0060 - 0.0040 = 0.0020\ \text{eq}$ in $0.0700\ \text{L}$ total volume:
> > $$N_{\text{excess acid}} = \frac{0.0020\ \text{eq}}{0.0700\ \text{L}} = 0.0286\ \text{N} \quad \text{(acidic)}$$

> [!question]- Check 7: Ranking freezing points of equimolal solutions
> Rank the following $0.10\ \text{m}$ aqueous solutions from **highest** to **lowest** freezing point: (i) glucose, (ii) $\text{NaCl}$, (iii) $\text{CaCl}_2$.
>
> > [!success]- Solution
> > Effective particle molality $i m$: glucose ($0.10\ \text{m}$, $i = 1$) $<$ $\text{NaCl}$ ($0.20\ \text{m}$, $i = 2$) $<$ $\text{CaCl}_2$ ($0.30\ \text{m}$, $i = 3$). Larger $i m$ gives a larger freezing-point depression $\Delta T_f$ and therefore a **lower** freezing point. Ranking from highest to lowest freezing point: **glucose $>$ $\text{NaCl}$ $>$ $\text{CaCl}_2$**.

---

## Board-exam solving guide (under 3 minutes)

| Pattern | Cue in the problem | Fast solution route | Primary trap |
| :--- | :--- | :--- | :--- |
| **Effusion to molar mass** | "effuses in $t_1$ seconds" or "$k$ times faster" | Use $r_1/r_2 = \sqrt{M_2/M_1}$ for rates or $t_2/t_1 = \sqrt{M_2/M_1}$ for times, then square to isolate $M_2$ | Inverting the time ratio (heavier gases take more time) |
| **Gas collected over water** | "collected over water at $T$" with $P_{\text{bar}}$ and $P_{\text{H}_2\text{O}}$ | Subtract $P_{\text{dry}} = P_{\text{bar}} - P_{\text{H}_2\text{O}}$ first, convert to $\text{atm}$, then solve $n = P_{\text{dry}} V / (R_u T)$ | Adding $P_{\text{H}_2\text{O}}$ or forgetting $\text{mmHg} \to \text{atm}$ |
| **Van der Waals pressure** | High-pressure tank with constants $a$ and $b$ | Match $R_u$ units to $a$ and $b$, compute $V - n b$ and $a n^2 / V^2$ separately, then subtract | Dropping the square on $n$ or $V$ in $a n^2 / V^2$ |
| **Commercial acid/base conversion** | Mass percent $\%\text{ w/w}$ plus density $\rho$ | Use $M = 10(\%\text{ w/w})\rho / M_{\text{solute}}$, then $N = z_{\text{eq}} M$; for $m$, subtract solute mass from $1000\rho$ | Dividing moles by total solution mass instead of pure solvent mass |
| **Titration or colligative molar mass** | "volume to neutralize" or "freezing point lowered to" | Convert both titrants to $N = z_{\text{eq}} M$ and apply $N_1 V_1 = N_2 V_2$; for $\Delta T_f$, find $m$, then $n$, then $M$ | Using $M_1 V_1 = M_2 V_2$ on diprotic species or omitting $i$ |

---

## Appendix A. Formula sheet

| Category | Formula | Units / Notes |
| :--- | :--- | :--- |
| **Molecular speeds** | $u_{\text{mp}} = \sqrt{\frac{2 R_u T}{M}},\quad u_{\text{avg}} = \sqrt{\frac{8 R_u T}{\pi M}},\quad u_{\text{rms}} = \sqrt{\frac{3 R_u T}{M}}$ | $R_u = 8.3145\ \text{J/mol}\cdot\text{K}$, $M$ in $\text{kg/mol}$ |
| **Graham's Law** | $\frac{r_1}{r_2} = \frac{t_2}{t_1} = \sqrt{\frac{M_2}{M_1}}$ | Equal $T, P$ and equal moles/volume |
| **Wet gas correction** | $P_{\text{dry}} = P_{\text{bar}} - P_{\text{H}_2\text{O}}(T)$ | Same pressure units before conversion |
| **Compressibility factor** | $Z = \frac{PV}{n R_u T}$ | $Z = 1$ ideal; $Z < 1$ attractive; $Z > 1$ repulsive |
| **Van der Waals EOS** | $\left(P + \frac{a n^2}{V^2}\right)(V - n b) = n R_u T$ | $a$ in $\text{L}^2\cdot\text{atm/mol}^2$, $b$ in $\text{L/mol}$ |
| **Critical & Boyle relations** | $a = \frac{27 R_u^2 T_c^2}{64 P_c},\quad b = \frac{R_u T_c}{8 P_c},\quad T_B = \frac{a}{b R_u}$ | Liquefaction requires $T < T_c$ |
| **Reduced properties** | $T_R = \frac{T}{T_c},\quad P_R = \frac{P}{P_c}$ | Absolute $T$ ($\text{K}$) and $P$ |
| **Henry's Law** | $C_g = k_H P_g$ | $C_g$ in $\text{mol/L}$, $P_g$ in $\text{atm}$ |
| **Molarity & Molality** | $M = \frac{n_{\text{solute}}}{V_{\text{soln (L)}}},\quad m = \frac{n_{\text{solute}}}{m_{\text{solvent (kg)}}}$ | $M$ is $T$-dependent; $m$ is $T$-independent |
| **Conversion shortcuts** | $M = \frac{10\,(\%\text{ w/w})\,\rho}{M_{\text{solute}}},\quad m = \frac{1000 M}{1000\rho - M M_{\text{solute}}}$ | $\rho$ in $\text{g/mL}$, $\%\text{ w/w}$ as $0\text{--}100$ |
| **Dilution & Mixing** | $M_1 V_1 = M_2 V_2,\quad M_{\text{mix}} V_{\text{final}} = \sum M_i V_i$ | Same solute, conserved moles |
| **Normality & Titration** | $N = z_{\text{eq}} M,\quad \text{EW} = \frac{M_{\text{solute}}}{z_{\text{eq}}},\quad N_1 V_1 = N_2 V_2$ | $z_{\text{eq}}$ depends on the reaction |
| **Colligative properties** | $P_{\text{soln}} = X_{\text{solv}} P^\circ,\quad \Delta T_b = i K_b m,\quad \Delta T_f = i K_f m,\quad \Pi = i M R_u T$ | Water: $K_b = 0.512$, $K_f = 1.86{}^\circ\text{C/m}$ |

---

## Appendix B. Board traps

1. **Using $\text{g/mol}$ instead of $\text{kg/mol}$ in $u_{\text{rms}} = \sqrt{3 R_u T / M}$** understates molecular speed by a factor of $31.6$; always multiply molar mass by $10^{-3}$ when using $R_u = 8.3145\ \text{J/mol}\cdot\text{K}$.
2. **Inverting the time ratio in Graham's Law.** Faster gases take *less* time, so $t_2 / t_1 = \sqrt{M_2 / M_1}$, not $t_1 / t_2$.
3. **Forgetting to subtract $P_{\text{H}_2\text{O}}$ for gas collected over water.** Always compute $P_{\text{dry}} = P_{\text{bar}} - P_{\text{H}_2\text{O}}$ first.
4. **Mixing classic STP ($22.414\ \text{L/mol}$) and IUPAC STP ($22.711\ \text{L/mol}$).** Philippine ME board questions default to $1\ \text{atm}$ ($22.414\ \text{L/mol}$) unless $1\ \text{bar}$ is stated.
5. **Forgetting to square $n$ and $V$ in the van der Waals attraction term.** The correction is $a n^2 / V^2$, not $a n / V$.
6. **Assuming any gas can be liquefied by high enough pressure.** Liquefaction is physically impossible above $T_c$, regardless of pressure.
7. **Assuming gas solubility rises with temperature like solid salts.** Gas solubility in water always *decreases* as temperature rises.
8. **Dividing by solution mass instead of solvent mass for molality.** In a $1\ \text{L}$ basis, $m_{\text{solvent}} = 1000\rho - M M_{\text{solute}}$, never $1000\rho$.
9. **Using the misprinted boxed molarity formulas in Capote & Mandawe (Ch. 17, p. 486).** True molarity is always $n_{\text{solute}} / V_{\text{solution (L)}}$.[^capote-molarity]
10. **Applying $M_1 V_1 = M_2 V_2$ to polyprotic acid-base titrations.** Convert to normality ($N_1 V_1 = N_2 V_2$) or include the stoichiometric factor from the balanced equation.
11. **Treating $\text{KMnO}_4$ or $\text{H}_3\text{PO}_4$ as having one fixed normality.** Check the reaction medium (acidic vs. basic for $\text{KMnO}_4$; partial vs. full proton transfer for $\text{H}_3\text{PO}_4$).
12. **Omitting the van 't Hoff factor $i$ for ionic solutes in colligative problems.** A $0.5\ \text{m}\ \text{NaCl}$ solution depresses the freezing point roughly twice as much as $0.5\ \text{m}$ glucose.

---

## Appendix C. Source index

### Figure manifest

| File | Section | Description |
| :--- | :---: | :--- |
| `chem-gas-01-maxwell-boltzmann-speeds.webp` | 1.2 | Maxwell-Boltzmann speed distributions for $\text{CO}_2$, $\text{N}_2$, and $\text{H}_2$ at $300\ \text{K}$ with $u_{\text{rms}}$ markers |
| `chem-gas-02-real-gas-z-and-vdw.webp` | 2.2 | Van der Waals compressibility $Z$ vs. $P$ at $300\ \text{K}$ and $\text{CO}_2$ ideal vs. real $P$-$V$ isotherms |
| `chem-gas-03-henry-solubility-temp.webp` | 3.2 | Dissolved $\text{O}_2$ saturation vs. temperature and Henry's law linear solubility plots at $25{}^\circ\text{C}$ |
| `chem-gas-04-molarity-molality-bridge.webp` | 4.2 | Molarity vs. molality divergence curves for aqueous $\text{H}_2\text{SO}_4$ and $\text{NaCl}$ at $20{}^\circ\text{C}$ |
| `chem-gas-05-normality-equivalence-map.webp` | 5.1 | Equivalence factor $z_{\text{eq}}$ comparison across acid-base, redox, and water-hardness species |
| `chem-gas-06-colligative-phase-diagram.webp` | 6.2 | Schematic water phase diagram illustrating vapor-pressure lowering, $\Delta T_f$, and $\Delta T_b$ |

### Footnotes

[^stp-convention]: IUPAC redefined standard pressure from $1\ \text{atm}$ ($101.325\ \text{kPa}$) to $1\ \text{bar}$ ($100\ \text{kPa}$) in 1982, which changed the ideal-gas molar volume at $0{}^\circ\text{C}$ from $22.414\ \text{L/mol}$ to $22.711\ \text{L/mol}$. Most Philippine ME board review manuals continue to use $22.4\ \text{L/mol}$.
[^capote-molarity]: Capote & Mandawe (*Complete Engineering Mathematics and Sciences*, Ch. 17, p. 486) prints two erroneous boxed formulas for molarity (`moles of solute / moles of solution` and `weight of solute / molecular weight of solute`), although the worked numerical example immediately beneath ($3.25\ \text{mol} / 0.250\ \text{L} = 13\ \text{M}$) applies the correct definition $M = n_{\text{solute}} / V_{\text{solution (L)}}$.
[^ro-pressure]: Operating pressure in seawater reverse osmosis exceeds the feed osmotic pressure ($\approx 2.8\ \text{MPa}$) because brine concentration rises along the membrane module and additional driving pressure is required to maintain permeate flux across membrane hydraulic resistance.
