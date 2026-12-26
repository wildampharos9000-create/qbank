---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Chemistry for Engineers
topic: "Thermochemistry, electrochemistry & nuclear chemistry"
drill: chem-energy-thermochemistry-and-chemical
board-subject: MESL
tags:
  - chemistry-for-engineers
  - thermochemistry
  - calorimetry
  - hess-law
  - chemical-thermodynamics
  - reviewer
---

# Energy, Thermochemistry, and Chemical Thermodynamics - Reviewer

> [!abstract] What this lesson asks for
> - Compute $P$-$V$ work and $\Delta E$ ($\Delta U$) under Chemistry and ME Thermodynamics sign conventions.
> - Convert between $\Delta E$ and $\Delta H$ via $\Delta n_{\text{gas}}RT$; classify exothermic, endothermic, and solution processes.
> - Solve coffee-cup and bomb calorimetry problems, converting $\Delta E_c$ to $\Delta H_c$.
> - Find $\Delta H_{\text{rxn}}^\circ$ via Hess's Law, $\Delta H_f^\circ$, and bond energies ($D$).
> - Compute $\Delta S^\circ$, $\Delta G$, crossover temperature $T_{\text{eq}}$, and equilibrium constant $K$.

Full treatment, derivations, and self-checks: [[Energy, Thermochemistry, and Chemical Thermodynamics]].

## 1. Terms

- **System, surroundings, universe:** System is the region studied; surroundings are everything outside the boundary; universe is their sum. Open exchanges mass and energy; closed exchanges energy only; isolated exchanges neither.
- **State vs. path functions:** State functions ($E$, $H$, $S$, $G$) depend only on initial and final states. Path functions ($q$, $w$) depend on the route.
- **Internal energy ($E$, $U$):** Total microscopic kinetic and potential energy of system particles.
- **Enthalpy ($H$):** $H=E+PV$. At constant pressure with $P$-$V$ work only, $\Delta H=q_p$.
- **Exothermic vs. endothermic:** Exothermic releases heat ($\Delta H<0$, $H_{\text{prod}}<H_{\text{react}}$); endothermic absorbs heat ($\Delta H>0$, $H_{\text{prod}}>H_{\text{react}}$).
- **Heat of solution ($\Delta H_{\text{soln}}$):** Enthalpy change on dissolving. $\text{NH}_4\text{NO}_3$ in water is endothermic; moisture uptake by anhydrous $\text{CaCl}_2$ is exothermic.
- **Heat capacities:** Specific heat $c$ is per unit mass ($\text{J/(g}\cdot\text{K)}$); molar $C_m=cM$; calorimeter constant $C_{\text{cal}}$ is for the whole assembly ($\text{J/K}$ or $\text{kJ/K}$).
- **Standard state and $\Delta H_f^\circ$:** $1\text{ bar}$ (or $1\text{ atm}$), $298.15\text{ K}$, $1\text{ M}$ aqueous ions. Reference elements ($\text{O}_2(g)$, $\text{N}_2(g)$, $\text{C}(\text{graphite})$, $\text{Fe}(s)$, $\text{Br}_2(l)$) have $\Delta H_f^\circ=0$ and $\Delta G_f^\circ=0$.
- **Standard enthalpy of combustion ($\Delta H_c^\circ$):** Enthalpy change for burning $1\text{ mol}$ completely in $\text{O}_2(g)$. $-\Delta H_c^\circ$ is HHV with $\text{H}_2\text{O}(l)$ and LHV with $\text{H}_2\text{O}(g)$.
- **Bond energy ($D$):** Positive energy ($D>0$) needed to break $1\text{ mol}$ of a gas-phase bond.
- **Entropy ($S$), Second and Third Laws:** $S=k_B\ln W$. Second Law: $\Delta S_{\text{univ}}=\Delta S_{\text{sys}}+\Delta S_{\text{surr}}\ge 0$. Third Law: $S^\circ(0\text{ K})=0$ for a perfect crystal, so $S^\circ>0$ at $298.15\text{ K}$.
- **Gibbs free energy ($G$):** $G=H-TS$. At constant $T,P$: $\Delta G<0$ spontaneous, $\Delta G=0$ equilibrium, $\Delta G>0$ non-spontaneous.

![[chem-3-01-sign-conventions.png|420]]
*IUPAC chemistry and ME thermodynamics First Law sign conventions on a closed piston-cylinder.*

![[chem-3-02-enthalpy-diagrams.png|420]]
*Exothermic ($\Delta H<0$) and endothermic ($\Delta H>0$) enthalpy diagrams with $E_a$.*

## 2. Formulas

First Law and $P$-$V$ work ($1\text{ L}\cdot\text{atm}=101.325\text{ J}$, $1\text{ cal}=4.184\text{ J}$): $$\Delta E=q+w\ (w=-P_{\text{ext}}\Delta V), \qquad \Delta U=Q-W\ (W=+P_{\text{ext}}\Delta V)$$

Enthalpy link ($\Delta n_{\text{gas}}$: gases only; $R=8.3145\times 10^{-3}\text{ kJ/(mol}\cdot\text{K)}$, $T$ in $\text{K}$): $$H=E+PV, \qquad \Delta H=\Delta E+\Delta n_{\text{gas}}RT$$

Calorimetry ($c_{\text{water}}=4.184\text{ J/(g}\cdot\text{K)}$, $\Delta T=T_f-T_i$): $$\text{Coffee-cup: }\Delta H=q_p=-(m_{\text{soln}}c_{\text{soln}}+C_{\text{cal}})\Delta T$$ $$\text{Bomb: }\Delta E=q_v=-C_{\text{cal}}\Delta T, \qquad \Delta H_c=\Delta E_c+\Delta n_{\text{gas}}RT$$

![[chem-3-03-calorimeters.png|420]]
*Constant-pressure coffee-cup ($q_p=\Delta H$) and constant-volume bomb ($q_v=\Delta E$) calorimeters.*

Hess's Law, $\Delta H_f^\circ$, and bond energies (scaling multiplies $\Delta H$; reversing negates $\Delta H$): $$\Delta H_{\text{overall}}=\sum \Delta H_i, \qquad \Delta H_{\text{rxn}}^\circ=\sum n\Delta H_f^\circ(\text{prod})-\sum m\Delta H_f^\circ(\text{react})$$ $$\Delta H_{\text{rxn}}\approx \sum D(\text{broken})-\sum D(\text{formed})\quad(\text{gas phase})$$

![[chem-3-04-hess-cycle.png|420]]
*Hess's Law cycle for acetylene hydrogenation via $2\text{CO}_2(g)+3\text{H}_2\text{O}(l)$.*

Entropy, Gibbs energy, and equilibrium ($\Delta S$ in $\text{kJ/(mol}\cdot\text{K)}$ in $\Delta G$; $\Delta G^\circ$ in $\text{J/mol}$ with $R=8.3145\text{ J/(mol}\cdot\text{K)}$): $$\Delta S_{\text{rxn}}^\circ=\sum nS^\circ(\text{prod})-\sum mS^\circ(\text{react}), \qquad \Delta G=\Delta H-T\Delta S$$ $$\Delta G_{\text{rxn}}^\circ=\sum n\Delta G_f^\circ(\text{prod})-\sum m\Delta G_f^\circ(\text{react}), \qquad T_{\text{eq}}=\frac{\Delta H}{\Delta S}$$ $$\Delta G=\Delta G^\circ+RT\ln Q, \qquad \Delta G^\circ=-RT\ln K \iff K=\exp!\left(-\frac{\Delta G^\circ}{RT}\right)$$

| Case | $\Delta H$ | $\Delta S$ | Spontaneity ($\Delta G<0$) |
| :---- | :---- | :---- | :---- |
| I | $-$ | + | Always spontaneous |
| II | $-$ | $-$ | Low $T$ ($T<\Delta H/\Delta S$) |
| III | + | + | High $T$ ($T>\Delta H/\Delta S$) |
| IV | + | $-$ | Never spontaneous |

![[chem-3-05-gibbs-spontaneity-quadrants.png|420]]
*Four Gibbs free energy spontaneity quadrants and crossover $T_{\text{eq}}=\Delta H/\Delta S$.*

> [!tip] Quick fact At $298.15\text{ K}$, $RT=2.479\text{ kJ/mol}$. $\Delta G^\circ<0$ gives $K>1$; $\Delta G^\circ>0$ gives $K<1$.

## 3. Worked answers

**1. $P$-$V$ work.** $P_{\text{ext}}=1.80\text{ atm}$, $V_1=2.50\text{ L}$, $V_2=8.50\text{ L}$, $q=Q=+950\text{ J}$. $$\Delta V=8.50-2.50=+6.00\text{ L}$$ $$w_{\text{chem}}=-(1.80)(6.00)=-10.80\text{ L}\cdot\text{atm}\times 101.325=-1{,}094.31\text{ J}=\boxed{-1.094\text{ kJ}}$$ $$W_{\text{ME}}=+(1.80)(6.00)=+10.80\text{ L}\cdot\text{atm}=+1{,}094.31\text{ J}=\boxed{+1.094\text{ kJ}}$$ $$\Delta E=\Delta U=+950\text{ J}-1{,}094.31\text{ J}=-144.31\text{ J}=\boxed{-0.1443\text{ kJ}}$$

**2. Propane $\Delta H^\circ$ to $\Delta E^\circ$.** $\text{C}_3\text{H}_8(g)+5\text{O}_2(g)\to 3\text{CO}_2(g)+4\text{H}2\text{O}(l)$, $\Delta H^\circ=-2{,}219.2\text{ kJ/mol}$, $298.15\text{ K}$. $$\Delta n{\text{gas}}=3-(1+5)=-3\text{ mol}$$ $$\Delta n_{\text{gas}}RT=(-3)(8.3145\times 10^{-3})(298.15)=-7.4369\text{ kJ/mol}$$ $$\Delta E^\circ=-2{,}219.2-(-7.4369)=\boxed{-2{,}211.8\text{ kJ/mol}}$$

**3. Coffee-cup neutralization.** $100.0\text{ mL}$ $1.00\text{ M HCl}+100.0\text{ mL}$ $1.00\text{ M NaOH}$, $m=200.0\text{ g}$, $c=4.184\text{ J/(g}\cdot\text{K)}$, $C_{\text{cal}}=24.0\text{ J/K}$, $22.40\to 28.75^\circ\text{C}$. $$\Delta T=28.75-22.40=+6.35\text{ K}$$ $$q_{\text{soln}}=(200.0)(4.184)(6.35)=+5{,}313.68\text{ J}, \quad q_{\text{cal}}=(24.0)(6.35)=+152.40\text{ J}$$ $$q_{\text{rxn}}=-(5{,}313.68+152.40)=-5{,}466.08\text{ J}=-5.4661\text{ kJ}$$ $$n_{\text{H}_2\text{O}}=(0.1000\text{ L})(1.00\text{ M})=0.1000\text{ mol}, \quad \Delta H_{\text{neut}}=\frac{-5.4661\text{ kJ}}{0.1000\text{ mol}}=\boxed{-54.7\text{ kJ/mol}}$$

**4. Bomb calorimetry (benzene).** $1.5622\text{ g}$ $\text{C}_6\text{H}_6(l)$ ($M=78.11\text{ g/mol}$), $C_{\text{cal}}=10.25\text{ kJ/K}$, $\Delta T=+6.368\text{ K}$, $298.15\text{ K}$; $\text{C}_6\text{H}_6(l)+\frac{15}{2}\text{O}_2(g)\to 6\text{CO}_2(g)+3\text{H}2\text{O}(l)$. $$n=\frac{1.5622}{78.11}=0.02000\text{ mol}, \quad q_v=-(10.25)(6.368)=-65.272\text{ kJ}$$ $$\Delta E_c=\frac{-65.272\text{ kJ}}{0.02000\text{ mol}}=\boxed{-3{,}263.6\text{ kJ/mol}}$$ $$\Delta n{\text{gas}}=6-7.5=-1.5\text{ mol}, \quad \Delta n_{\text{gas}}RT=(-1.5)(8.3145\times 10^{-3})(298.15)=-3.7185\text{ kJ/mol}$$ $$\Delta H_c=-3{,}263.60-3.7185=\boxed{-3{,}267.3\text{ kJ/mol}}$$

**5. Hess's Law.** Target: $\text{C}_2\text{H}_2(g)+2\text{H}_2(g)\to \text{C}_2\text{H}_6(g)$. Given: $\Delta H_1^\circ=-1{,}299.6$, $\Delta H_2^\circ=-285.8$, $\Delta H_3^\circ=-1{,}559.7\text{ kJ}$. $$\Delta H_{\text{rxn}}^\circ=\Delta H_1^\circ+2\Delta H_2^\circ-\Delta H_3^\circ=-1{,}299.6+2(-285.8)+1{,}559.7=\boxed{-311.5\text{ kJ}}$$

**6. Methane combustion.** $\text{CH}_4(g)+2\text{O}2(g)\to \text{CO}2(g)+2\text{H}2\text{O}(g)$. $$\text{(a) }\Delta H{\text{rxn}}^\circ=[(-393.5)+2(-241.8)]-[(-74.8)+0]=\boxed{-802.3\text{ kJ/mol}}$$ $$\text{(b) }D{\text{broken}}=4(413)+2(498)=2{,}648\text{ kJ}, \quad D{\text{formed}}=2(799)+4(463)=3{,}450\text{ kJ}$$ $$\Delta H_{\text{rxn}}\approx 2{,}648-3{,}450=\boxed{-802.0\text{ kJ/mol}}$$

**7. Limestone calcination.** $\Delta H^\circ=+178.3\text{ kJ/mol}$, $\Delta S^\circ=+160.5\text{ J/(mol}\cdot\text{K)}=+0.1605\text{ kJ/(mol}\cdot\text{K)}$. $$\text{(a) }\Delta G^\circ(298.15\text{ K})=178.3-(298.15)(0.1605)=\boxed{+130.45\text{ kJ/mol}}$$ $$\text{(b) }T_{\text{eq}}=\frac{178.3}{0.1605}=\boxed{1{,}110.9\text{ K}}=\boxed{837.8^\circ\text{C}}\quad(\text{spontaneous above }T_{\text{eq}})$$ $$\text{(c) }\Delta G^\circ(1{,}200\text{ K})=178.3-(1{,}200)(0.1605)=\boxed{-14.30\text{ kJ/mol}}$$

**8. Ammonia $K_p$ and $\Delta G$.** $\text{N}_2(g)+3\text{H}_2(g)\rightleftharpoons 2\text{NH}_3(g)$, $\Delta G^\circ=-32.90\text{ kJ/mol}$, $298.15\text{ K}$; $P_{\text{N}_2}=1.0$, $P_{\text{H}_2}=3.0$, $P_{\text{NH}_3}=10.0\text{ bar}$. $$\text{(a) }\ln K_p=-\frac{-32{,}900}{(8.3145)(298.15)}=13.2717, \quad K_p=e^{13.2717}=\boxed{5.81\times 10^5}$$ $$\text{(b) }Q_p=\frac{10.0^2}{(1.0)(3.0^3)}=3.7037, \quad RT\ln Q_p=(8.3145\times 10^{-3})(298.15)\ln(3.7037)=+3.2458\text{ kJ/mol}$$ $$\Delta G=-32.90+3.2458=\boxed{-29.65\text{ kJ/mol}}\quad(Q_p<K_p,\text{ forward spontaneous})$$

## 4. Traps

1. **Work sign flip:** Chemistry: $\Delta E=q+w$, $w=-P_{\text{ext}}\Delta V$. ME Thermo: $\Delta U=Q-W$, $W=+P_{\text{ext}}\Delta V$.
2. **$\text{L}\cdot\text{atm}$ factor:** Multiply by $101.325$ for $\text{J}$, then divide by $1{,}000$ for $\text{kJ}$.
3. **Phases in $\Delta n_{\text{gas}}$:** Count $(g)$ only; exclude $(s)$, $(l)$, $(aq)$.
4. **Bomb calorimeter gives $\Delta E$:** Add $\Delta n_{\text{gas}}RT$ to obtain $\Delta H_c$.
5. **Calorimetry sign:** $\Delta T>0$ means $q_{\text{rxn}}<0$ (exothermic). Match $\text{J}$ and $\text{kJ}$.
6. **$\text{H}_2\text{O}(l)$ vs. $\text{H}_2\text{O}(g)$:** $-285.8$ (HHV) vs. $-241.8\text{ kJ/mol}$ (LHV); $44.0\text{ kJ/mol}$ difference.
7. **Bond-energy order:** $\sum D(\text{broken})-\sum D(\text{formed})$, opposite to $\Delta H_f^\circ$ (products minus reactants).
8. **Element entropy:** $\Delta H_f^\circ=0$ and $\Delta G_f^\circ=0$ for reference elements, but $S^\circ>0$ at $298.15\text{ K}$.
9. **$\text{kJ}$ vs. $\text{J}$:** Divide $\Delta S$ by $1{,}000$ in $\Delta G=\Delta H-T\Delta S$; multiply $\Delta G^\circ$ by $1{,}000$ in $-\Delta G^\circ/(RT)$.
10. **Temperature unit:** Always use $\text{K}$ in $RT$ and $T\Delta S$; only $\Delta T$ matches ${}^\circ\text{C}$.
11. **Spontaneous vs. fast:** $\Delta G<0$ gives direction, not rate ($E_a$, $T$, catalyst).
