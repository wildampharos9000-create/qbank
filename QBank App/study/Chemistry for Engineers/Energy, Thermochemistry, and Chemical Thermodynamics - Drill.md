---
type: drill-set
generated: drill_to_md
drill: chem-energy-thermochemistry-and-chemical
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Chemistry for Engineers
semester: 1st Year - 1st Semester
topic: "Energy, Thermochemistry, and Chemical Thermodynamics"
companion: "[[Energy, Thermochemistry, and Chemical Thermodynamics - Reviewer]]"
tags:
  - drill
---
# Energy, Thermochemistry, and Chemical Thermodynamics - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Energy, Thermochemistry, and Chemical Thermodynamics - Reviewer]].

## Formulas from memory

> [!question]- ET1F1. First Law of Thermodynamics in the IUPAC chemistry convention and its equivalent in ME thermodynamics
> Chemistry: $$\Delta E = q + w$$ (work ON system is positive). ME Thermodynamics: $$\Delta U = Q - W$$ (work BY system is positive), with $w_{\text{chem}} = -W_{\text{ME}}$ and $E, U, q, w$ in J or kJ.

> [!question]- ET1F2. Constant-pressure $P$-$V$ boundary work in the IUPAC chemistry convention and the $\text{L}\cdot\text{atm}$ to joules conversion factor
> $$w = -P_{\text{ext}}\,\Delta V$$ where $\Delta V = V_f - V_i$ and $1\text{ L}\cdot\text{atm} = 101.325\text{ J}$ (exact).

> [!question]- ET1F3. Definition of enthalpy ($H$) and its relation to heat transfer at constant pressure ($q_p$)
> $$H = E + PV$$ For a constant-pressure process with only $P$-$V$ work, $$\Delta H = \Delta E + P\Delta V = q_p$$ in J or kJ.

> [!question]- ET1F4. Relation between reaction enthalpy ($\Delta H$) and internal energy change ($\Delta E$) for ideal-gas reactions
> $$\Delta H = \Delta E + \Delta n_{\text{gas}}RT$$ where $\Delta n_{\text{gas}} = \sum n_{\text{prod}(g)} - \sum n_{\text{react}(g)}$ (gases only), $R = 8.3145\times 10^{-3}\text{ kJ/(mol}\cdot\text{K)}$, and $T$ is in K.

> [!question]- ET1F5. Constant-pressure (coffee-cup) calorimetry equation for reaction heat and enthalpy change
> $$\Delta H = q_p = q_{\text{rxn}} = -(m_{\text{soln}}c_{\text{soln}} + C_{\text{cal}})\Delta T$$ where $\Delta T = T_f - T_i$ and $c_{\text{water}} = 4.184\text{ J/(g}\cdot\text{K)}$.

> [!question]- ET1F6. Constant-volume (bomb) calorimetry equation for reaction heat and internal energy change
> $$\Delta E = q_v = q_{\text{rxn},v} = -C_{\text{cal}}\,\Delta T$$ with $C_{\text{cal}}$ in kJ/K or J/K. Convert molar $\Delta E_c$ to $\Delta H_c$ via $\Delta H_c = \Delta E_c + \Delta n_{\text{gas}}RT$.

> [!question]- ET1F7. Hess's Law of Heat Summation for a multi-step reaction
> $$\Delta H_{\text{overall}} = \sum \Delta H_i$$ Scaling a step by factor $c$ multiplies its $\Delta H$ by $c$; reversing a step negates its $\Delta H$.

> [!question]- ET1F8. Standard reaction enthalpy ($\Delta H_{\text{rxn}}^\circ$) from standard enthalpies of formation ($\Delta H_f^\circ$)
> $$\Delta H_{\text{rxn}}^\circ = \sum n_{\text{prod}}\,\Delta H_f^\circ(\text{products}) - \sum m_{\text{react}}\,\Delta H_f^\circ(\text{reactants})$$ with $\Delta H_f^\circ = 0$ for elements in their standard reference states.

> [!question]- ET1F9. Approximate gas-phase reaction enthalpy ($\Delta H_{\text{rxn}}$) from average bond dissociation energies ($D > 0$)
> $$\Delta H_{\text{rxn}} \approx \sum D(\text{bonds broken in reactants}) - \sum D(\text{bonds formed in products})$$ in kJ/mol.

> [!question]- ET1F10. Second Law entropy criterion and standard reaction entropy ($\Delta S_{\text{rxn}}^\circ$) from tabulated $S^\circ$
> $$\Delta S_{\text{univ}} = \Delta S_{\text{sys}} + \Delta S_{\text{surr}} \ge 0$$ and $$\Delta S_{\text{rxn}}^\circ = \sum n_{\text{prod}}\,S^\circ(\text{products}) - \sum m_{\text{react}}\,S^\circ(\text{reactants})$$ in $\text{J/(mol}\cdot\text{K)}$.

> [!question]- ET1F11. Gibbs free energy change ($\Delta G$) at constant $T$ and $P$, and crossover temperature ($T_{\text{eq}}$)
> $$\Delta G = \Delta H - T\Delta S$$ and $$T_{\text{eq}} = \frac{\Delta H}{\Delta S}$$ (valid when $\Delta H$ and $\Delta S$ share the same sign). Convert $\Delta S$ to $\text{kJ/(mol}\cdot\text{K)}$ and use $T$ in K.

> [!question]- ET1F12. Non-standard Gibbs free energy ($\Delta G$) with reaction quotient $Q$, and standard $\Delta G^\circ$ with equilibrium constant $K$
> $$\Delta G = \Delta G^\circ + RT\ln Q$$ and at equilibrium ($\Delta G = 0, Q = K$): $$\Delta G^\circ = -RT\ln K \iff K = \exp\left(-\frac{\Delta G^\circ}{RT}\right)$$ Use $\Delta G^\circ$ in J/mol with $R = 8.3145\text{ J/(mol}\cdot\text{K)}$.


## Problems with fresh numbers

### ET1P1

A gas mixture inside a piston-cylinder expands against a constant external pressure of 2.60 atm from an initial volume of 4.00 L to a final volume of 7.50 L while absorbing 850 J of heat from a water bath ($1\text{ L}\cdot\text{atm} = 101.325\text{ J}$).

> [!question]- Part 1. Find the $P$-$V$ work in kJ under the IUPAC chemistry convention ($w_{\text{chem}}$, work ON system) and under the ME thermodynamics convention ($W_{\text{ME}}$, work BY system).
> **Hint**
>
> $w_{\text{chem}} = -P_{\text{ext}}(V_2 - V_1) \times 101.325 / 1000$, and $W_{\text{ME}} = -w_{\text{chem}}$.
>
> **Work**
>
> $\Delta V = 7.50 - 4.00 = 3.50\text{ L}$; $w_{\text{chem}} = -(2.60)(3.50)(101.325)/1000 = -0.922\text{ kJ}$; $W_{\text{ME}} = +0.922\text{ kJ}$.
>
> **Answer:** $w_chem = -0.9221$ kJ; $W_ME = 0.9221$ kJ

> [!question]- Part 2. Find the internal energy change $\Delta E$ ($\Delta U$) in kJ.
> **Hint**
>
> $\Delta E = q + w_{\text{chem}} = Q - W_{\text{ME}}$ (convert $q$ from J to kJ).
>
> **Work**
>
> $\Delta E = (850/1000) + (-0.922) = -0.0721\text{ kJ}$.
>
> **Answer:** $Delta E = -0.07206$ kJ

### ET1P2

A combustion reaction at 75.0 $^\circ\text{C}$ has $\Delta H = -2,025.0\text{ kJ/mol}$. The balanced equation consumes 5 mol of gaseous reactants and produces 2 mol of gaseous products (alongside liquid water, which does not enter $\Delta n_{\text{gas}}$). Use $R = 8.3145\times 10^{-3}\text{ kJ/(mol}\cdot\text{K)}$.

> [!question]- Part 1. Calculate the internal energy change $\Delta E$ in kJ/mol.
> **Hint**
>
> $\Delta n_{\text{gas}} = n_{\text{prod}(g)} - n_{\text{react}(g)}$, $T = T_C + 273.15$, and $\Delta E = \Delta H - \Delta n_{\text{gas}}RT$.
>
> **Work**
>
> $\Delta n_{\text{gas}} = 2 - 5 = -3\text{ mol}$; $T = 75.0 + 273.15 = 348.15\text{ K}$; $\Delta n_{\text{gas}}RT = (-3)(0.0083145)(348.15) = -8.684\text{ kJ/mol}$; $\Delta E = -2,025.0 - (-8.684) = -2,016.32\text{ kJ/mol}$.
>
> **Answer:** $Delta E = -2,016.3$ kJ/mol

### ET1P3

In a coffee-cup calorimeter with heat capacity $C_{\text{cal}} = 20.0\text{ J/K}$, 100.0 mL of 1.50 M $\text{HCl}(aq)$ is mixed with 100.0 mL of 1.50 M $\text{NaOH}(aq)$, both initially at 22.50 $^\circ\text{C}$. After mixing, the temperature rises to 31.78 $^\circ\text{C}$. Assume the combined solution has mass $m_{\text{soln}} = 200.0\text{ g}$ and specific heat $c_{\text{soln}} = 4.184\text{ J/(g}\cdot\text{K)}$.

> [!question]- Part 1. Find the reaction heat $q_{\text{rxn}}$ in kJ.
> **Hint**
>
> $q_{\text{rxn}} = -(m_{\text{soln}}c_{\text{soln}} + C_{\text{cal}})\Delta T / 1000$.
>
> **Work**
>
> $\Delta T = 31.78 - 22.50 = 9.28\text{ K}$; $q_{\text{soln}} = (200.0)(4.184)(9.28) = 7,765.50\text{ J}$; $q_{\text{cal}} = (20.0)(9.28) = 185.60\text{ J}$; $q_{\text{rxn}} = -(7,765.50 + 185.60)/1000 = -7.951\text{ kJ}$.
>
> **Answer:** $q_rxn = -7.951$ kJ

> [!question]- Part 2. Find the molar enthalpy of neutralization $\Delta H_{\text{neut}}$ in kJ/mol.
> **Hint**
>
> $n_{\text{H}_2\text{O}} = M_{\text{conc}} V(\text{L})$ and $\Delta H_{\text{neut}} = q_{\text{rxn}} / n_{\text{H}_2\text{O}}$.
>
> **Work**
>
> $n_{\text{H}_2\text{O}} = (100.0/1000)(1.50) = 0.1500\text{ mol}$; $\Delta H_{\text{neut}} = -7.951 / 0.1500 = -53.01\text{ kJ/mol}$.
>
> **Answer:** $Delta H_neut = -53.01$ kJ/mol

### ET1P4

A 1.4060 g sample of liquid benzene ($\text{C}_6\text{H}_6(l)$, $M = 78.11\text{ g/mol}$) is burned completely in excess $\text{O}_2$ at $25.00\ ^\circ\text{C}$ ($298.15\text{ K}$) inside a bomb calorimeter with calibrated heat capacity $C_{\text{cal}} = 10.00\text{ kJ/K}$. The calorimeter temperature increases by $\Delta T = +5.868\text{ K}$. The combustion equation is $\text{C}_6\text{H}_6(l) + \frac{15}{2}\text{O}_2(g) \to 6\text{CO}_2(g) + 3\text{H}_2\text{O}(l)$ ($R = 8.3145\times 10^{-3}\text{ kJ/(mol}\cdot\text{K)}$).

> [!question]- Part 1. Find the molar internal energy of combustion $\Delta E_c$ in kJ/mol.
> **Hint**
>
> $n = m/M$, $q_v = -C_{\text{cal}}\Delta T$, and $\Delta E_c = q_v / n$.
>
> **Work**
>
> $n = 1.4060 / 78.11 = 0.01800\text{ mol}$; $q_v = -(10.00)(5.868) = -58.680\text{ kJ}$; $\Delta E_c = -58.680 / 0.01800 = -3,259.95\text{ kJ/mol}$.
>
> **Answer:** $Delta E_c = -3,260.0$ kJ/mol

> [!question]- Part 2. Convert $\Delta E_c$ to the molar enthalpy of combustion $\Delta H_c$ in kJ/mol.
> **Hint**
>
> $\Delta n_{\text{gas}} = 6 - 7.5 = -1.5\text{ mol}$ (exclude liquid species), and $\Delta H_c = \Delta E_c + \Delta n_{\text{gas}}RT$.
>
> **Work**
>
> $\Delta n_{\text{gas}}RT = (-1.5)(0.0083145)(298.15) = -3.718\text{ kJ/mol}$; $\Delta H_c = -3,259.95 + (-3.718) = -3,263.67\text{ kJ/mol}$.
>
> **Answer:** $Delta H_c = -3,263.7$ kJ/mol

### ET1P5

Use Hess's Law to find $\Delta H_{\text{rxn}}^\circ$ for the overall reaction $A + 3B \to C$ given the following three thermochemical steps at $298.15\text{ K}$: (1) $A \to X$, $\Delta H_1^\circ = -1,375.0\text{ kJ}$; (2) $B \to Y$, $\Delta H_2^\circ = -300.0\text{ kJ}$; (3) $C \to X + 3Y$, $\Delta H_3^\circ = -1,700.0\text{ kJ}$.

> [!question]- Part 1. Calculate $\Delta H_{\text{rxn}}^\circ$ in kJ.
> **Hint**
>
> Keep Eq. (1), multiply Eq. (2) by 3, and reverse Eq. (3), then sum.
>
> **Work**
>
> $\Delta H_{\text{rxn}}^\circ = \Delta H_1^\circ + 3\,\Delta H_2^\circ - \Delta H_3^\circ = (-1,375.0) + 3(-300.0) - (-1,700.0) = -575.0\text{ kJ}$.
>
> **Answer:** $Delta H_rxn = -575.0$ kJ

### ET1P6

Part (a): A gaseous hydrocarbon fuel ($\Delta H_f^\circ = -75.0\text{ kJ/mol}$) burns in excess $\text{O}_2(g)$ ($\Delta H_f^\circ = 0$) to produce 1 mol $\text{CO}_2(g)$ ($\Delta H_f^\circ = -393.5\text{ kJ/mol}$) and 4 mol $\text{H}_2\text{O}(g)$ ($\Delta H_f^\circ = -241.8\text{ kJ/mol}$). Part (b): In a separate gas-phase bond-energy estimate, reactants require breaking 6 $\text{C}-\text{H}$ bonds ($413\text{ kJ/mol}$) and 3 $\text{O}=\text{O}$ bonds ($498\text{ kJ/mol}$), while products form 4 $\text{C}=\text{O}$ bonds ($799\text{ kJ/mol}$) and 6 $\text{O}-\text{H}$ bonds ($463\text{ kJ/mol}$).

> [!question]- Part 1. Compute the exact standard reaction enthalpy $\Delta H_{\text{rxn}}^\circ$ in kJ/mol from $\Delta H_f^\circ$ (Part a).
> **Hint**
>
> Products minus Reactants: $n_C(-393.5) + n_W(-241.8) - \Delta H_f^\circ(\text{fuel})$.
>
> **Work**
>
> $\Delta H_{\text{rxn}}^\circ = [1(-393.5) + 4(-241.8)] - (-75.0) = -1,285.7\text{ kJ/mol}$.
>
> **Answer:** $Delta H_rxn (formation) = -1,285.7$ kJ/mol

> [!question]- Part 2. Estimate $\Delta H_{\text{rxn}}$ in kJ/mol using the given bond energies (Part b).
> **Hint**
>
> Broken minus Formed: $\sum D_{\text{broken}} - \sum D_{\text{formed}}$.
>
> **Work**
>
> $\sum D_{\text{broken}} = 6(413) + 3(498) = 3,972.0\text{ kJ}$; $\sum D_{\text{formed}} = 4(799) + 6(463) = 5,974.0\text{ kJ}$; $\Delta H_{\text{rxn}} \approx 3,972.0 - 5,974.0 = -2,002.0\text{ kJ/mol}$.
>
> **Answer:** $Delta H_rxn (bonds) = -2,002.0$ kJ/mol

### ET1P7

A carbonate decomposition reaction has $\Delta H^\circ = +110.0\text{ kJ/mol}$ and $\Delta S^\circ = +130.0\text{ J/(mol}\cdot\text{K)}$ at $298.15\text{ K}$. Assume $\Delta H^\circ$ and $\Delta S^\circ$ stay nearly constant with temperature.

> [!question]- Part 1. Find $\Delta G^\circ$ at $298.15\text{ K}$ in kJ/mol.
> **Hint**
>
> Divide $\Delta S^\circ$ by $1000$ first, then use $\Delta G^\circ = \Delta H^\circ - T\Delta S^\circ$.
>
> **Work**
>
> $\Delta S^\circ = 130.0/1000 = 0.1300\text{ kJ/(mol}\cdot\text{K)}$; $\Delta G^\circ = 110.0 - (298.15)(0.1300) = 71.24\text{ kJ/mol}$.
>
> **Answer:** $Delta G (298.15 K) = 71.24$ kJ/mol

> [!question]- Part 2. Find the minimum crossover temperature $T_{\text{eq}}$ in K above which the reaction becomes spontaneous.
> **Hint**
>
> Set $\Delta G^\circ = 0$, so $T_{\text{eq}} = \Delta H^\circ / \Delta S^\circ$ (using $\Delta S^\circ$ in kJ/(mol$\cdot$K)).
>
> **Work**
>
> $T_{\text{eq}} = 110.0 / 0.1300 = 846.2\text{ K}$.
>
> **Answer:** $T_eq = 846.2$ K

> [!question]- Part 3. Verify $\Delta G^\circ$ at 1400 K in kJ/mol.
> **Hint**
>
> $\Delta G^\circ(T) = \Delta H^\circ - T\Delta S^\circ$.
>
> **Work**
>
> $\Delta G^\circ(1400\text{ K}) = 110.0 - (1400)(0.1300) = -72.00\text{ kJ/mol}$.
>
> **Answer:** $Delta G (T_high) = -72.00$ kJ/mol

### ET1P8

For the gas-phase synthesis $\text{N}_2(g) + 3\text{H}_2(g) \rightleftharpoons 2\text{NH}_3(g)$ at $298.15\text{ K}$, suppose $\Delta G^\circ = -10.00\text{ kJ/mol}$. The partial pressures in a reactor are $P_{\text{N}_2} = 1.0\text{ bar}$, $P_{\text{H}_2} = 4.0\text{ bar}$, and $P_{\text{NH}_3} = 6.0\text{ bar}$. Use $R = 8.3145\text{ J/(mol}\cdot\text{K)}$.

> [!question]- Part 1. Calculate the equilibrium constant $K_p$ at $298.15\text{ K}$.
> **Hint**
>
> Convert $\Delta G^\circ$ to J/mol first, then compute $K_p = \exp(-\Delta G^\circ / (RT))$.
>
> **Work**
>
> $\ln K_p = -(-10.00\times 1000)/(8.3145\times 298.15) = 4.0339$; $K_p = \exp(4.0339) = 56.5$.
>
> **Answer:** $K_p = 56.48$

> [!question]- Part 2. Find the reaction quotient $Q_p$ and the non-standard free energy change $\Delta G$ in kJ/mol.
> **Hint**
>
> $Q_p = P_{\text{NH}_3}^2 / (P_{\text{N}_2} P_{\text{H}_2}^3)$ and $\Delta G = \Delta G^\circ + RT\ln Q_p$ (with $R = 8.3145\times 10^{-3}\text{ kJ/(mol}\cdot\text{K)}$).
>
> **Work**
>
> $Q_p = (6.0)^2 / [(1.0)(4.0)^3] = 0.5625$; $RT\ln Q_p = (0.0083145)(298.15)\ln(0.5625) = -1.426\text{ kJ/mol}$; $\Delta G = -10.00 + (-1.426) = -11.43\text{ kJ/mol}$.
>
> **Answer:** $Q_p = 0.5625$; $Delta G = -11.43$ kJ/mol


## Terms

> [!question]- ET1T1. System, surroundings, and universe
> The **system** is the specific portion of matter or region chosen for study; the **surroundings** are everything outside the boundary that can exchange energy or mass with it; the **universe** is the sum of system and surroundings.

> [!question]- ET1T2. Open, closed, and isolated systems
> An **open system** exchanges both mass and energy (open beaker); a **closed system** exchanges energy only (sealed piston-cylinder or bomb); an **isolated system** exchanges neither mass nor energy (insulated rigid thermos).

> [!question]- ET1T3. State function vs. path function
> A **state function** (such as $E$, $H$, $S$, $G$) depends only on initial and final states, whereas a **path function** (heat $q$ and work $w$) depends on the specific process taken between states.

> [!question]- ET1T4. Enthalpy ($H$)
> A thermodynamic state function defined as $H = E + PV$. At constant pressure with only $P$-$V$ work, $\Delta H$ equals the heat exchanged ($q_p$).

> [!question]- ET1T5. Exothermic vs. endothermic process
> An **exothermic** change ($\Delta H < 0$) releases energy to the surroundings, warming them; an **endothermic** change ($\Delta H > 0$) absorbs energy from the surroundings, cooling them.

> [!question]- ET1T6. Heat of solution ($\Delta H_{\text{soln}}$)
> The enthalpy change when a solute dissolves in a solvent. It is endothermic ($\Delta H_{\text{soln}} > 0$) when lattice-breaking energy exceeds hydration energy, and exothermic ($\Delta H_{\text{soln}} < 0$) when hydration energy exceeds lattice energy.

> [!question]- ET1T7. Specific heat capacity ($c$), molar heat capacity ($C_m$), and calorimeter heat capacity ($C_{\text{cal}}$)
> $c$ is heat to raise $1\text{ g}$ (or $1\text{ kg}$) by $1\text{ K}$; $C_m = cM$ is heat to raise $1\text{ mol}$ by $1\text{ K}$; $C_{\text{cal}}$ is heat to raise the entire calorimeter assembly by $1\text{ K}$ (in J/K or kJ/K).

> [!question]- ET1T8. Standard enthalpy of formation ($\Delta H_f^\circ$) and reference state
> The enthalpy change to form $1\text{ mol}$ of a substance in its standard state ($1\text{ bar}$ or $1\text{ atm}$, typically $298.15\text{ K}$) from its elements in their most stable reference forms. For any element in its reference state, $\Delta H_f^\circ = 0$.

> [!question]- ET1T9. Standard enthalpy of combustion ($\Delta H_c^\circ$), HHV, and LHV
> $\Delta H_c^\circ$ is the enthalpy change for complete combustion of $1\text{ mol}$ of substance in excess $\text{O}_2(g)$. In ME fuels, $-\Delta H_c^\circ$ equals **HHV** when $\text{H}_2\text{O}(l)$ forms and **LHV** when $\text{H}_2\text{O}(g)$ forms (differing by $\approx 44.0\text{ kJ/mol}$ of water).

> [!question]- ET1T10. Entropy ($S$), Third Law of Thermodynamics, and Gibbs free energy ($G$)
> **Entropy** ($S = k_B \ln W$) measures molecular randomness/accessible microstates. The **Third Law** sets $S^\circ(0\text{ K}) = 0$ for a pure, perfect crystal. **Gibbs free energy** ($G = H - TS$) gives the constant-$T, P$ spontaneity criterion ($\Delta G < 0$ spontaneous).


## Theory check

> [!question]- ET1C1. During gas expansion ($\Delta V > 0$), what is the sign of work in Chemistry vs. ME Thermodynamics, and do they give different $\Delta E$ ($\Delta U$)?
> In IUPAC Chemistry, expansion work ON the system is negative ($w = -P_{\text{ext}}\Delta V < 0$). In ME Thermodynamics, expansion work BY the system is positive ($W = +P_{\text{ext}}\Delta V > 0$). Both conventions yield the exact same $\Delta E$ ($\Delta U$).

> [!question]- ET1C2. Which physical states are included when computing $\Delta n_{\text{gas}}$ in $\Delta H = \Delta E + \Delta n_{\text{gas}}RT$?
> Count **only gaseous species** labeled $(g)$. Exclude solids $(s)$, liquids $(l)$, and aqueous solutes $(aq)$ because condensed-phase molar volumes are negligible compared to gases.

> [!question]- ET1C3. Why does a bomb calorimeter measure $\Delta E$ instead of $\Delta H$, and why does a temperature rise ($\Delta T > 0$) give a negative reaction heat?
> A rigid steel bomb holds volume constant ($\Delta V = 0$), so boundary work is zero and $q_v = \Delta E$. Because the calorimeter is adiabatic ($q_{\text{rxn}} + q_{\text{cal}} = 0$), a temperature rise means the calorimeter absorbed heat released by an exothermic reaction ($q_{\text{rxn}} = -C_{\text{cal}}\Delta T < 0$).

> [!question]- ET1C4. Why does dissolving $\text{NH}_4\text{NO}_3$ cool water while anhydrous $\text{CaCl}_2$ absorbing moisture warms it?
> $\text{NH}_4\text{NO}_3$ has an endothermic heat of solution ($\Delta H_{\text{soln}} > 0$): breaking the crystal lattice absorbs more energy than ion hydration releases. Anhydrous $\text{CaCl}_2$ has an exothermic heat of solution ($\Delta H_{\text{soln}} < 0$), releasing net hydration energy to the surroundings.

> [!question]- ET1C5. How does the subtraction order in bond-energy estimates differ from standard enthalpies of formation ($\Delta H_f^\circ$)?
> Standard enthalpies of formation use **Products minus Reactants** ($\sum n\Delta H_f^\circ(\text{prod}) - \sum m\Delta H_f^\circ(\text{react})$), whereas bond energies use **Reactants (broken) minus Products (formed)** ($\sum D_{\text{broken}} - \sum D_{\text{formed}}$) because breaking bonds absorbs energy ($+$) and forming bonds releases energy ($-$).

> [!question]- ET1C6. Why is $S^\circ[\text{O}_2(g)] = +205.2\text{ J/(mol}\cdot\text{K)}$ at $298.15\text{ K}$ even though $\Delta H_f^\circ[\text{O}_2(g)] = 0$ and $\Delta G_f^\circ[\text{O}_2(g)] = 0$?
> $\Delta H_f^\circ$ and $\Delta G_f^\circ$ are formation *changes* relative to reference elements (zero for an element in its reference state), whereas $S^\circ$ is an **absolute value** anchored to $S^\circ = 0$ for a perfect crystal at $0\text{ K}$ (Third Law), so every substance above $0\text{ K}$ has $S^\circ > 0$.

> [!question]- ET1C7. Summarize the four Gibbs free energy spontaneity quadrants defined by the signs of $\Delta H$ and $\Delta S$.
> $\Delta H < 0, \Delta S > 0$: spontaneous at all $T$. $\Delta H > 0, \Delta S < 0$: non-spontaneous at all $T$. $\Delta H < 0, \Delta S < 0$: spontaneous at low $T$ ($T < T_{\text{eq}}$). $\Delta H > 0, \Delta S > 0$: spontaneous at high $T$ ($T > T_{\text{eq}}$).

> [!question]- ET1C8. Does $\Delta G < 0$ guarantee a fast reaction, and can a reaction with $\Delta G^\circ > 0$ ever proceed spontaneously in the forward direction?
> No: $\Delta G$ governs thermodynamic direction and equilibrium, while chemical kinetics ($E_a$, temperature, catalysts) governs reaction rate. Yes: even when $\Delta G^\circ > 0$ ($K < 1$), the forward reaction is spontaneous whenever the actual reaction quotient satisfies $Q < K$ (giving $\Delta G = RT\ln(Q/K) < 0$).
