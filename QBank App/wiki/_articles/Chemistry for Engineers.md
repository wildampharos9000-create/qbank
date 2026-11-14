# Chemistry for Engineers

Chemistry explains what materials are and what reactions do — the layer beneath every engineering property. The course covers atomic structure and the periodic table, chemical bonding, stoichiometry and the mole, gases, solutions with acids and bases, and the organic and applied chemistry that surfaces in fuels, corrosion, and water treatment.

The discipline's scaffolding assembled quickly once the pieces existed: Dalton's atoms (1803), Avogadro's number tying mass to count, Mendeleev's periodic table (1869) predicting elements from the gaps, and the electron-shell picture that finally explained *why* the table repeats. For the mechanical engineer the payoff is applied: combustion is stoichiometry, corrosion is electrochemistry, boiler water is acid-base chemistry, and every alloy datasheet assumes the vocabulary.

Board questions live mostly in the mathematics-and-basics subject as recall and short computation: electron configurations, the mole and molar masses, gas-law arithmetic shared with thermodynamics, concentration units, pH, and named applied reactions.

## Chemistry

> [!summary]
> Five clusters carry the exam: the atom and the table, the mole and reactions, gases, solutions and pH, and the applied organic chemistry of fuels. Each is one governing idea plus vocabulary.

### Atomic structure and elements

The atom: protons (charge +1, mass 1 u) and neutrons in the nucleus, electrons in shells around it. **Atomic number** Z counts protons and names the element; **mass number** A counts protons plus neutrons; **isotopes** share Z and differ in A; atomic *weight* averages isotopes by abundance. Electrons fill orbitals in the 2-8-8-18 shell pattern (s, p, d, f subshells; the 2n² capacity rule), and the outermost — **valence** — electrons do all the chemistry. The periodic table organizes the consequences: **groups** (columns) share valence counts and behavior — alkali metals (1), alkaline earths (2), halogens (17), noble gases (18, inert by full shells); **periods** (rows) fill successive shells. Bond types follow electron bookkeeping: **ionic** (transfer — metal to nonmetal, NaCl), **covalent** (sharing — nonmetal pairs), **metallic** (delocalized electron sea — the conductivity and ductility of metals in one picture). Common-element symbols, including the Latin oddities (Fe, Cu, Sn, Pb, Au, Ag, Hg, Na, K, W), are free points on sight, and worth ten minutes of deliberate memorization.

> [!example] Locating an element from its configuration
> An atom's configuration ends in $3s^2 3p^5$. Seven valence electrons place it in group 17 — a halogen — and the third period names it: chlorine, Z = 17. One electron short of a full shell, it bonds by gaining one — the −1 ion, the aggressive oxidizer, the chloride that pits stainless steel. Configuration to column to chemistry is the table's whole design.

> [!info] Metals, nonmetals, metalloids
> The staircase on the table's right divides electron-losers (metals: luster, conductivity, ductility — the majority) from electron-gainers (nonmetals: upper right plus hydrogen) with the metalloids (Si, Ge, As...) straddling it — semiconductors precisely because they sit on the fence.

### Reactions and stoichiometry

The **mole** is chemistry's dozen: $6.022 \times 10^{23}$ particles, weighing the formula mass in grams. Balancing equations enforces atom conservation, and the balanced coefficients convert between species:

$$n = \frac{m}{M} \qquad \text{moles} \to \text{ratio} \to \text{moles} \to \text{mass}$$

Reaction types by pattern: combination, decomposition, single and double displacement, combustion, and **redox** — oxidation is electron loss, reduction gain (OIL RIG), with oxidation numbers as the audit trail. The **limiting reactant** — the one that runs out first — caps the yield; percent yield compares actual to theoretical.

> [!example] Mass-to-mass stoichiometry
> How much CO₂ does burning 10 kg of methane release? $CH_4 + 2O_2 \to CO_2 + 2H_2O$, molar masses 16 and 44.
> $$n_{CH_4} = \frac{10}{16} = 0.625\ \text{kmol} \quad\Rightarrow\quad m_{CO_2} = 0.625 \times 44 = 27.5\ \text{kg}$$
> Mole ratio 1:1 makes it two conversions; every stoichiometry question is this template with different coefficients.

> [!tip] The mole is the exchange rate
> Every stoichiometry path passes through moles: grams to moles by molar mass, moles to moles by balanced coefficients, moles to grams, liters, or particles by the appropriate constant. Problems that look novel — gas volumes produced, air needed, purity percentages — are the same three-step ladder with one extra conversion bolted on either end. Write the ladder before touching the calculator and the setup errors disappear.

### Gases and formulas

The gas laws — Boyle ($pV$ constant), Charles ($V/T$ constant), Gay-Lussac, Avogadro (equal volumes, equal moles) — combine into $pV = nRT$ with $R = 8.314\ \text{J/mol}\cdot \text{K}$, and one molar volume worth memory: **22.4 L/mol at STP** (0°C, 101.325 kPa). **Dalton's law** sums partial pressures; **Graham's law** rates effusion inversely as the square root of molar mass. Formula vocabulary: **empirical** (simplest ratio, from percent composition via moles) versus **molecular** (actual, a whole multiple of empirical) — the classic two-step determination problem.

> [!example] A combined gas-law problem
> A tire holds gas at 230 kPa absolute and 27°C. After a run, the temperature reaches 57°C at constant volume. New pressure:
> $$\frac{p_2}{p_1} = \frac{T_2}{T_1} = \frac{330}{300} \quad\Rightarrow\quad p_2 = 230 \times 1.10 = 253\ \text{kPa}$$
> Kelvin before ratios — the same absolute-temperature discipline thermodynamics enforces, met here first.

### Solutions, acids and bases

Concentration currencies: **molarity** (mol/L), **normality** (equivalents/L — molarity × valence, the titration unit), molality (mol/kg solvent), percent by mass, ppm for traces; dilution by $C_1V_1 = C_2V_2$. Acids donate protons, bases accept (Brønsted); strength is dissociation, not concentration. The **pH scale**:

$$pH = -\log[H^+], \qquad pH + pOH = 14$$

— each unit a tenfold change; 7 neutral, boiler water kept mildly basic (10-11) because acid attacks steel. Neutralization ($N_1V_1 = N_2V_2$ at the endpoint), buffers resisting pH change, and electrolytes conducting by ions complete the set — with hardness and softening chemistry bridging to plant water treatment. Colligative properties — boiling-point elevation, freezing-point depression, osmotic pressure — depend on particle count rather than identity, which is why brines freeze below zero and why antifreeze is dosed by concentration; the refrigeration chapter's secondary coolants are this paragraph applied.

### Organic and applied chemistry

Organic chemistry is carbon's: the **alkanes** $C_nH_{2n+2}$ (methane, ethane, propane, butane — LPG and natural gas), **alkenes** $C_nH_{2n}$ (double bond, polymer feedstock), **alkynes** (triple — acetylene's welding flame), aromatics on the benzene ring, and the functional groups (alcohols, acids, esters) that name fuels and lubricants. Applied fragments the exam favors: octane and cetane as fuel-quality benchmarks, polymerization behind the plastics chapter of materials, electrochemistry behind batteries and galvanic corrosion (the cell potential logic of the anode dissolving), and cement's hydration as the reaction that cures concrete — exothermic, water-consuming, and the reason fresh pours are kept wet rather than dried.

> [!example] pH arithmetic
> A solution has $[H^+] = 4 \times 10^{-5}$ mol/L.
> $$pH = -\log(4 \times 10^{-5}) = 5 - \log 4 = 5 - 0.60 = 4.40$$
> Acidic (below 7), and a hundred times more acidic than pH 6.4 — the logarithm compresses factors of ten into single units, which is the scale's entire point and its classic trap.

> [!warning] Normality's valence trap
> Sulfuric acid at 1 M is 2 N — two replaceable hydrogens. Titration problems that swap molarity for normality without the valence factor land on the distractor answer every time; the equivalence bookkeeping is what normality exists to simplify.

### Electrochemistry and corrosion, briefly

A **galvanic cell** is a redox reaction split in two: oxidation at the **anode**, reduction at the **cathode**, electrons through the wire, ions through the electrolyte. The electromotive series ranks half-reaction potentials, and the standard cell voltage is their difference — zinc-copper's classic 1.10 V. Batteries harvest the current; **corrosion is the same cell running unwanted**, the less noble metal dissolving as the anode. Faraday's laws price electroplating and refining: 96,485 coulombs deposit one equivalent, so mass follows current and time linearly — the electro-arithmetic that also sizes cathodic-protection rectifiers.

Water chemistry closes the applied loop: **hardness** is dissolved calcium and magnesium (temporary — bicarbonate, removed by boiling; permanent — sulfates and chlorides, removed by softening), measured in ppm as CaCO₃; the lime-soda and ion-exchange reactions of plant water treatment are double-displacement chemistry doing industrial work, and dissolved oxygen's role in boiler corrosion is why deaerators exist. The chemistry course and the plant it serves meet exactly here.

## Further study

Books, in the order a reviewer would reach for them:

- **Chang, *Chemistry*** — the standard general-chemistry text; clear stoichiometry and gas chapters.
- **Brown, LeMay et al., *Chemistry: The Central Science*** — the alternative standard, strongest figures.
- **Schaum's *College Chemistry*** — solved problems in board rhythm.
- **Tiong and Rojas / Capote and Mandawe reviewers** — the chemistry items as the exam actually phrases them.

Video, for topics that resist reading:

- **Tyler DeWitt** — the clearest stoichiometry and mole-concept series anywhere.
- **The Organic Chemistry Tutor** — gas laws, solutions, and pH drilled with worked examples.
- **Professor Dave Explains** — compact topic refreshers across the whole syllabus.
- **NileRed / NurdRage** — applied chemistry that makes the vocabulary stick.

*Curriculum source: CHED Memorandum Order No. 97, s. 2017 — BSME program.*
