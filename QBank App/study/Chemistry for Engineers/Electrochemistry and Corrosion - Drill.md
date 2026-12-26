---
type: drill-set
generated: drill_to_md
drill: chem-electrochemistry-and-corrosion
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Chemistry for Engineers
semester: 1st Year - 1st Semester
topic: "Electrochemistry and Corrosion"
companion: "[[Electrochemistry and Corrosion - Reviewer]]"
tags:
  - drill
---
# Electrochemistry and Corrosion - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Electrochemistry and Corrosion - Reviewer]].

## Formulas from memory

> [!question]- EC1F1. Standard cell potential $E^\circ_{\text{cell}}$ from tabulated standard reduction potentials
> $$E^\circ_{\text{cell}} = E^\circ_{\text{cathode}} - E^\circ_{\text{anode}}$$ with both potentials entered as standard reduction potentials in $\text{V}$ vs. SHE (never multiplied by stoichiometric coefficients).

> [!question]- EC1F2. Gibbs free energy change ($\Delta G$ and $\Delta G^\circ$) in terms of cell potential
> $$\Delta G = -n F E_{\text{cell}} \qquad \text{and} \qquad \Delta G^\circ = -n F E^\circ_{\text{cell}}$$ where $n$ is $\text{mol }e^-$, $F = 96,485\text{ C/mol }e^-$, $E$ is in $\text{V}$, and $\Delta G$ is in $\text{J/mol}$.

> [!question]- EC1F3. Relation between standard cell potential $E^\circ_{\text{cell}}$ and equilibrium constant $K$ (general $T$ and $25\ ^\circ\text{C}$)
> $$E^\circ_{\text{cell}} = \frac{R T}{n F}\ln K = \frac{0.05916\text{ V}}{n}\log_{10} K \quad (\text{at } 25\ ^\circ\text{C})$$ with $R = 8.3145\text{ J/(mol}\cdot\text{K)}$, $T$ in $\text{K}$, and $F = 96,485\text{ C/mol }e^-$.

> [!question]- EC1F4. Nernst equation at general temperature $T$
> $$E_{\text{cell}} = E^\circ_{\text{cell}} - \frac{R T}{n F}\ln Q$$ where $Q$ is the dimensionless reaction quotient (aqueous molarities in $\text{M}$ and gas partial pressures in $\text{atm}$ or $\text{bar}$; solids and pure liquid water omitted).

> [!question]- EC1F5. Nernst equation at $25\ ^\circ\text{C}$ ($298.15\text{ K}$)
> $$E_{\text{cell}} = E^\circ_{\text{cell}} - \frac{0.05916\text{ V}}{n}\log_{10} Q$$ valid strictly at $25\ ^\circ\text{C}$ ($298.15\text{ K}$).

> [!question]- EC1F6. Concentration cell potential $E_{\text{cell}}$ at $25\ ^\circ\text{C}$
> $$E_{\text{cell}} = \frac{0.05916\text{ V}}{n}\log_{10}\!\left(\frac{[\text{M}^{n+}]_{\text{cathode}}}{[\text{M}^{n+}]_{\text{anode}}}\right)$$ since $E^\circ_{\text{cell}} = 0\text{ V}$ and the dilute compartment is the anode.

> [!question]- EC1F7. Total electric charge $Q$ passed during constant-current electrolysis
> $$Q = I t$$ with $Q$ in coulombs ($\text{C} = \text{A}\cdot\text{s}$), $I$ in amperes ($\text{A}$), and $t$ in seconds ($\text{s}$).

> [!question]- EC1F8. Faraday's First Law of Electrolysis for deposited mass $m$ (including Faradaic current efficiency $\eta_F$)
> $$m = \eta_F \frac{M Q}{n F} = \eta_F \frac{M I t}{n F}$$ with $m$ in $\text{g}$, molar mass $M$ in $\text{g/mol}$, $n$ in $\text{mol }e^-/\text{mol}$, $F = 96,485\text{ C/mol }e^-$, and $0 < \eta_F \le 1$.

> [!question]- EC1F9. Faraday's Second Law of Electrolysis for two electrolytic cells connected in series
> $$\frac{m_1}{m_2} = \frac{M_1 / n_1}{M_2 / n_2}$$ where $M_i / n_i$ is the chemical equivalent weight ($\text{g/eq}$) of each deposited species.

> [!question]- EC1F10. Required installed sacrificial anode mass $m_{\text{req}}$ for cathodic protection
> $$m_{\text{req}} = \frac{m_{\text{theor}}}{\eta_a u} = \frac{M I t}{n F \eta_a u}$$ where $\eta_a$ is the anode Faradaic efficiency and $u$ is the utilization factor.

> [!question]- EC1F11. Gas volume $V$ produced by water electrolysis at general $T, P$ and at STP
> $$n_{\text{gas}} = \frac{\eta_F I t}{n F}, \qquad V = \frac{n_{\text{gas}} R T}{P}, \qquad V_{\text{STP}} = 22.414\,n_{\text{gas}}\text{ L}$$ with $n = 2$ for $\text{H}_2$, $n = 4$ for $\text{O}_2$, and $R = 0.08206\text{ L}\cdot\text{atm/(mol}\cdot\text{K)}$.


## Problems with fresh numbers

### EC1P1

A spontaneous galvanic cell operates at $25\ ^\circ\text{C}$ under standard conditions ($1.0\text{ M}$ solutions) with standard reduction potentials $E^\circ_{\text{cathode}} = +0.32\text{ V}$ and $E^\circ_{\text{anode}} = -0.28\text{ V}$. The balanced overall reaction transfers $n = 6\text{ mol }e^-$ ($F = 96,485\text{ C/mol }e^-$).

> [!question]- Part 1. Find the standard cell potential $E^\circ_{\text{cell}}$ in $\text{V}$.
> **Hint**
>
> $E^\circ_{\text{cell}} = E^\circ_{\text{cathode}} - E^\circ_{\text{anode}}$ (never multiply $E^\circ$ by $n$).
>
> **Work**
>
> $E^\circ_{\text{cell}} = (0.32) - (-0.28) = 0.60\text{ V}$
>
> **Answer:** $E°_cell = 0.6000$ V

> [!question]- Part 2. Find the standard Gibbs free energy change $\Delta G^\circ$ in $\text{kJ/mol}$.
> **Hint**
>
> $\Delta G^\circ = -n F E^\circ_{\text{cell}} / 1000$
>
> **Work**
>
> $\Delta G^\circ = -(6)(96,485)(0.60)/1000 = -347.3\text{ kJ/mol}$
>
> **Answer:** $ΔG° = -347.3$ kJ/mol

> [!question]- Part 3. Find $\log_{10} K$ at $25\ ^\circ\text{C}$.
> **Hint**
>
> $\log_{10} K = n E^\circ_{\text{cell}} / 0.05916$
>
> **Work**
>
> $\log_{10} K = (6)(0.60) / 0.05916 = 60.85$
>
> **Answer:** $log10(K) = 60.85$

### EC1P2

A Daniell cell at $25\ ^\circ\text{C}$ is assembled as $\text{Zn}(s) \mid \text{Zn}^{2+}(aq, 1.00\text{ M}) \parallel \text{Cu}^{2+}(aq, 0.54\text{ M}) \mid \text{Cu}(s)$, with $E^\circ(\text{Cu}^{2+}/\text{Cu}) = +0.34\text{ V}$ and $E^\circ(\text{Zn}^{2+}/\text{Zn}) = -0.76\text{ V}$ ($n = 2$).

> [!question]- Part 1. Find the reaction quotient $Q$ for the net cell reaction.
> **Hint**
>
> $Q = [\text{Zn}^{2+}] / [\text{Cu}^{2+}]$ (pure solids omitted).
>
> **Work**
>
> $Q = 1.00 / 0.54 = 1.85$
>
> **Answer:** $Q = 1.852$

> [!question]- Part 2. Find the operating cell potential $E_{\text{cell}}$ at $25\ ^\circ\text{C}$ in $\text{V}$.
> **Hint**
>
> $E_{\text{cell}} = E^\circ_{\text{cell}} - (0.05916 / n)\log_{10} Q$ with $E^\circ_{\text{cell}} = 1.10\text{ V}$.
>
> **Work**
>
> $E_{\text{cell}} = 1.10 - (0.05916/2)\log_{10}(1.85) = 1.092\text{ V}$
>
> **Answer:** $E_cell = 1.092$ V

### EC1P3

A copper concentration cell at $25\ ^\circ\text{C}$ uses two identical copper electrodes in equal-volume $\text{CuSO}_4$ compartments: $\text{Cu}(s) \mid \text{Cu}^{2+}(aq, 0.085\text{ M}) \parallel \text{Cu}^{2+}(aq, 1.15\text{ M}) \mid \text{Cu}(s)$ ($n = 2$).

> [!question]- Part 1. Find the initial cell potential $E_{\text{cell}}$ in $\text{V}$.
> **Hint**
>
> $E_{\text{cell}} = (0.05916 / n)\log_{10}([\text{Cu}^{2+}]_{\text{cathode}} / [\text{Cu}^{2+}]_{\text{anode}})$
>
> **Work**
>
> $E_{\text{cell}} = (0.05916/2)\log_{10}(1.15/0.085) = 0.0335\text{ V}$
>
> **Answer:** $E_cell = 0.03346$ V

> [!question]- Part 2. Find the final equilibrium concentration $[\text{Cu}^{2+}]$ in both half-cells when the cell dies ($E_{\text{cell}} = 0$) in $\text{M}$.
> **Hint**
>
> With equal volumes, $C_{\text{eq}} = (C_{\text{anode}} + C_{\text{cathode}}) / 2$.
>
> **Work**
>
> $C_{\text{eq}} = (0.085 + 1.15) / 2 = 0.617\text{ M}$
>
> **Answer:** $C_eq = 0.6175$ M

### EC1P4

Chromium ($\text{Cr}$, $M = 52.00\text{ g/mol}$) is electroplated onto a steel shaft from a $\text{Cr}^{3+}$ bath ($n = 3$) using a steady current of $5.0\text{ A}$ for $15\text{ min}$ at $88\%$ Faradaic current efficiency ($F = 96,485\text{ C/mol }e^-$).

> [!question]- Part 1. Find the total electric charge $Q$ passed in $\text{C}$.
> **Hint**
>
> Convert minutes to seconds first: $Q = I t$.
>
> **Work**
>
> $t = (15)(60) = 900\text{ s}$; $Q = (5.0)(900) = 4,500\text{ C}$
>
> **Answer:** $Q = 4,500$ C

> [!question]- Part 2. Find the mass of chromium plated in $\text{g}$.
> **Hint**
>
> $m = \eta_F M Q / (n F)$
>
> **Work**
>
> $m_{\text{Cr}} = (88/100)(52.00)(4,500) / ((3)(96,485)) = 0.71\text{ g}$
>
> **Answer:** $m_Cr = 0.7114$ g

### EC1P5

An $\text{AgNO}_3$ cell ($\text{Ag}^+$, $M = 107.87\text{ g/mol}$, $n = 1$) and a $\text{CuSO}_4$ cell ($\text{Cu}^{2+}$, $M = 63.55\text{ g/mol}$, $n = 2$) are wired in series at $100\%$ Faradaic efficiency. During a $15\text{-min}$ run, $10.60\text{ g}$ of $\text{Ag}$ plates in the first cell ($F = 96,485\text{ C/mol }e^-$).

> [!question]- Part 1. Find the mass of $\text{Cu}$ plated in the second cell in $\text{g}$.
> **Hint**
>
> Faraday's Second Law: $m_{\text{Cu}} = m_{\text{Ag}} (M_{\text{Cu}}/n_{\text{Cu}}) / (M_{\text{Ag}}/n_{\text{Ag}})$.
>
> **Work**
>
> $m_{\text{Cu}} = (10.60)(31.775 / 107.87) = 3.12\text{ g}$
>
> **Answer:** $m_Cu = 3.122$ g

> [!question]- Part 2. Find the steady current $I$ flowing through the series cells in $\text{A}$.
> **Hint**
>
> $I = m_{\text{Cu}} n_{\text{Cu}} F / (M_{\text{Cu}} t)$ with $t$ in seconds.
>
> **Work**
>
> $I = (3.12)(2)(96,485) / ((63.55)(900)) = 10.53\text{ A}$
>
> **Answer:** $I = 10.53$ A

### EC1P6

A water electrolyzer operates at a steady current of $47.5\text{ A}$ for $4.00\text{ h}$ at $100\%$ Faradaic efficiency ($F = 96,485\text{ C/mol }e^-$, $V_{m,\text{STP}} = 22.414\text{ L/mol}$, $R = 0.08206\text{ L}\cdot\text{atm/(mol}\cdot\text{K)}$).

> [!question]- Part 1. Find the dry volumes of $\text{H}_2(g)$ and $\text{O}_2(g)$ produced at STP in $\text{L}$.
> **Hint**
>
> $n_e = It/F$; $n_{\text{H}_2} = n_e/2$ and $n_{\text{O}_2} = n_e/4$; multiply by $22.414\text{ L/mol}$.
>
> **Work**
>
> $n_e = (47.5)(14,400)/96,485 = 7.0892\text{ mol }e^-$; $V_{\text{H}_2,\text{STP}} = (3.5446)(22.414) = 79.45\text{ L}$; $V_{\text{O}_2,\text{STP}} = (1.7723)(22.414) = 39.72\text{ L}$
>
> **Answer:** $V_H2 (STP) = 79.45$ L; $V_O2 (STP) = 39.72$ L

> [!question]- Part 2. Find the dry volume of $\text{H}_2(g)$ at $15\ ^\circ\text{C}$ and $0.95\text{ atm}$ in $\text{L}$.
> **Hint**
>
> $V = n_{\text{H}_2} R T / P$ with $T = T_C + 273.15\text{ K}$.
>
> **Work**
>
> $V_{\text{H}_2} = (3.5446)(0.08206)(288.15) / 0.95 = 88.23\text{ L}$
>
> **Answer:** $V_H2 = 88.23$ L

### EC1P7

A coated buried steel pipeline requires a continuous cathodic protection current of $1.05\text{ A}$ for a design life of $19\text{ years}$ ($1\text{ yr} = 365.25\text{ days}$, $F = 96,485\text{ C/mol }e^-$, utilization factor $u = 0.90$). Compare magnesium ($M = 24.305\text{ g/mol}$, $n = 2$, $\eta_a = 0.55$) and zinc ($M = 65.38\text{ g/mol}$, $n = 2$, $\eta_a = 0.90$) sacrificial anodes.

> [!question]- Part 1. Find the theoretical mass of $\text{Mg}$ consumed over $19\text{ years}$ in $\text{kg}$.
> **Hint**
>
> $m_{\text{theor}} = M I t / (n F \times 1000)$ with $t$ in seconds.
>
> **Work**
>
> $m_{\text{Mg,theor}} = (24.305)(1.05)(19 \times 365.25 \times 86,400) / (2 \times 96,485 \times 1000) = 79.30\text{ kg}$
>
> **Answer:** $m_Mg,theor = 79.30$ kg

> [!question]- Part 2. Find the minimum installed $\text{Mg}$ anode mass in $\text{kg}$.
> **Hint**
>
> Divide theoretical mass by $(\eta_a u)$.
>
> **Work**
>
> $m_{\text{Mg,req}} = 79.30 / ((0.55)(0.90)) = 160.2\text{ kg}$
>
> **Answer:** $m_Mg,req = 160.2$ kg

> [!question]- Part 3. Find the minimum installed $\text{Zn}$ anode mass (with $\eta_a = 0.90$) in $\text{kg}$.
> **Hint**
>
> $m_{\text{Zn,req}} = m_{\text{Zn,theor}} / (0.90 \times u)$
>
> **Work**
>
> $m_{\text{Zn,theor}} = 213.31\text{ kg}$; $m_{\text{Zn,req}} = 213.31 / ((0.90)(0.90)) = 263.3\text{ kg}$
>
> **Answer:** $m_Zn,req = 263.3$ kg


## Terms

> [!question]- EC1T1. Oxidation and reduction
> Oxidation is the loss of electrons (oxidation number increases); reduction is the gain of electrons (oxidation number decreases). Remember OIL RIG or LEO GER.

> [!question]- EC1T2. Reducing agent vs. oxidizing agent
> The reducing agent (reductant) donates electrons and is itself oxidized. The oxidizing agent (oxidant) accepts electrons and is itself reduced.

> [!question]- EC1T3. Anode and cathode (reaction rule vs. terminal polarity)
> Oxidation always occurs at the anode and reduction always occurs at the cathode. In a galvanic cell the anode is $(-)$ and the cathode is $(+)$; in an electrolytic cell driven by DC power the anode is $(+)$ and the cathode is $(-)$.

> [!question]- EC1T4. Salt bridge
> An inert strong-electrolyte U-tube (such as $\text{KNO}_3$ or $\text{KCl}$) that preserves electrical neutrality in both half-cells: anions migrate to the anode, cations migrate to the cathode, and electrons travel only through the external wire.

> [!question]- EC1T5. Standard Hydrogen Electrode (SHE)
> The reference half-cell $2\text{H}^+(1\text{ M}) + 2e^- \to \text{H}_2(1\text{ bar})$ on an inert $\text{Pt}$ electrode, defined as $E^\circ = 0.00\text{ V}$ at all temperatures.

> [!question]- EC1T6. Concentration cell
> A galvanic cell with identical electrodes and redox couples at different ion concentrations ($E^\circ_{\text{cell}} = 0\text{ V}$). The dilute half-cell acts as the anode and the concentrated half-cell acts as the cathode.

> [!question]- EC1T7. Primary battery, secondary battery, and fuel cell
> Primary batteries are single-use (alkaline, $1.5\text{ V}$). Secondary batteries are rechargeable (lead-acid, NiMH, Li-ion), acting as galvanic on discharge and electrolytic on charge. Fuel cells (PEMFC, SOFC) run continuously as long as external fuel and oxidant are supplied.

> [!question]- EC1T8. Differential aeration corrosion
> Under a water droplet, gasket, or crevice on steel, the oxygen-poor center becomes the anode (iron dissolves and pits) while the oxygen-rich perimeter becomes the cathode ($\text{O}_2$ reduces to $\text{OH}^-$), forming rust ($\text{Fe}_2\text{O}_3\cdot x\text{H}_2\text{O}$).

> [!question]- EC1T9. Pourbaix diagram
> An electrode potential ($E$) versus $p\text{H}$ thermodynamic stability map at $25\ ^\circ\text{C}$ showing three zones: immunity (bare metal stable), corrosion (soluble ions stable), and passivation (protective solid oxide film).

> [!question]- EC1T10. Cathodic protection (SACP vs. ICCP)
> Forces a steel structure to act as a cathode to stop $\text{Fe} \to \text{Fe}^{2+} + 2e^-$. SACP couples active $\text{Mg}$, $\text{Zn}$, or $\text{Al}$ anodes with no external power; ICCP uses an external DC rectifier with inert anodes (graphite, high-Si cast iron, MMO $\text{Ti}$).


## Theory check

> [!question]- EC1C1. Why is labeling the copper terminal of a $\text{Zn}-\text{Cu}$ Daniell battery as the anode (because it is positive) wrong?
> Anode and cathode are defined by half-reaction, never by sign. In a spontaneous galvanic cell, $\text{Zn}$ oxidizes at the negative $(-)$ anode and $\text{Cu}^{2+}$ reduces at the positive $(+)$ cathode; the 'anode is positive' rule applies only to electrolytic cells.

> [!question]- EC1C2. Given $E^\circ(\text{Ag}^+/\text{Ag}) = +0.80\text{ V}$ and $E^\circ(\text{Zn}^{2+}/\text{Zn}) = -0.76\text{ V}$, why is $E^\circ_{\text{cell}}$ for $\text{Zn} + 2\text{Ag}^+ \to \text{Zn}^{2+} + 2\text{Ag}$ equal to $+1.56\text{ V}$ and not $+2.36\text{ V}$?
> Standard reduction potential $E^\circ$ is an intensive property ($\text{J/C}$). Doubling the $\text{Ag}^+/\text{Ag}$ half-reaction doubles both $\Delta G^\circ$ and $n$, leaving $E^\circ = -\Delta G^\circ/(nF)$ unchanged at $+0.80\text{ V}$.

> [!question]- EC1C3. In a $\text{Zn}-\text{Cu}$ Daniell cell, what happens to $E_{\text{cell}}$ if you double $[\text{Cu}^{2+}]$ versus if you double the surface area of the solid $\text{Zn}$ bar?
> Doubling $[\text{Cu}^{2+}]$ halves $Q = [\text{Zn}^{2+}]/[\text{Cu}^{2+}]$, so $E_{\text{cell}}$ increases. Doubling the solid $\text{Zn}$ bar area causes zero voltage change because pure solids have unit activity ($1$) and drop out of $Q$ (area raises current capacity, not reversible EMF).

> [!question]- EC1C4. Why does a $12\text{ V}$ automotive lead-acid battery contain six cells in series, and why can a hydrometer check its state of charge?
> Each lead-acid cell produces about $2.05\text{ V}$ ($2.0\text{ V}$ nominal), so six cells in series give $12\text{ V}$. Discharging consumes $\text{H}_2\text{SO}_4$ and forms $\text{H}_2\text{O}$, lowering electrolyte specific gravity from about $1.28$ (charged) toward $1.10$ (discharged).

> [!question]- EC1C5. Why must a PEMFC run on pure $\text{H}_2$, whereas an SOFC can run on $\text{CH}_4$, $\text{CO}$, or $\text{H}_2$?
> A PEMFC operates at $60$ to $80\ ^\circ\text{C}$ using platinum catalysts that are poisoned by $\text{CO}$. An SOFC operates at $600$ to $1000\ ^\circ\text{C}$ with a ceramic YSZ electrolyte conducting $\text{O}^{2-}$ ions, which allows internal reforming and oxidizes $\text{CO}$ directly as fuel.

> [!question]- EC1C6. In water electrolysis, which electrode produces $\text{H}_2$, which produces $\text{O}_2$, and why is the dry volume ratio always $2:1$?
> $\text{H}_2$ evolves by reduction at the negative $(-)$ cathode ($n = 2\text{ mol }e^-/\text{mol }\text{H}_2$), while $\text{O}_2$ evolves by oxidation at the positive $(+)$ anode ($n = 4\text{ mol }e^-/\text{mol }\text{O}_2$). Passing the same charge therefore yields twice as many moles (and ideal-gas volume) of $\text{H}_2$ as $\text{O}_2$.

> [!question]- EC1C7. In seawater, which fails faster: a carbon-steel plate fastened with copper rivets, or a copper sheet fastened with carbon-steel rivets?
> The copper sheet with carbon-steel rivets fails rapidly. Carbon steel is anodic to copper, so cathodic oxygen reduction across the huge copper sheet concentrates intense anodic dissolution onto the small steel rivets (unfavorable large-cathode to small-anode area ratio).

> [!question]- EC1C8. Why do dissolved $\text{O}_2$ and $\text{CO}_2$ together make boiler feedwater and condensate lines strongly corrosive?
> Dissolved $\text{O}_2$ acts as the cathodic depolarizer (electron acceptor) that drives iron oxidation, while dissolved $\text{CO}_2$ forms carbonic acid ($\text{H}_2\text{CO}_3$), lowering water $p\text{H}$ and accelerating both iron dissolution and hydrogen-ion reduction.
