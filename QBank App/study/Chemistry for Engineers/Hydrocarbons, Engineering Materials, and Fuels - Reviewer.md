---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Chemistry for Engineers
topic: "Chemistry"
drill: chem-hydrocarbons-engineering-materials
board-subject: MESL
tags:
  - chemistry-for-engineers
  - hydrocarbons
  - fuels
  - polymers
  - engineering-materials
  - reviewer
---

# Hydrocarbons, Engineering Materials, and Fuels - Reviewer

> [!abstract] What this lesson asks for
> - Classify hydrocarbons by series, general formula, bonding, and ambient state by carbon count.
> - Identify halocarbons, functional groups, structural isomers, and unknown alkane gases via the ideal-gas law.
> - Solve stoichiometric and excess-air combustion, air-fuel ratios, HHV vs. LHV, and Orsat back-calculations.
> - Compare addition vs. condensation polymers, compute degree of polymerization, and distinguish thermoplastics, thermosets, and vulcanized elastomers.
> - Recall extractive metallurgy stages, Portland cement hydration, $n$-type vs. $p$-type silicon doping, and carbon nanomaterials.

Full treatment, derivations, and self-checks: [[Hydrocarbons, Engineering Materials, and Fuels]].

## 1. Terms

- **Organic chemistry:** Carbon compounds excluding carbonates, cyanides, $\text{CO}$, and $\text{CO}_2$. Carbon is tetravalent (4 covalent bonds). Organic matter is unstable at high temperatures and chars or oxidizes well below ceramic or metal melting points.
- **Hydrocarbon:** Compound of carbon and hydrogen only. Saturated families (alkanes, cycloalkanes) contain only single $\text{C-C}$ bonds; unsaturated families (alkenes, alkynes, diolefins) contain double or triple bonds.

| Family | Synonym | Formula | Bonding | Examples |
| :---- | :---- | :---- | :---- | :---- |
| **Alkanes** | Paraffins | $\text{C}_n\text{H}_{2n+2}$ ($n\ge 1$) | Single ($sp^3$), saturated | $\text{CH}_4$, $\text{C}_2\text{H}_6$, $\text{C}_3\text{H}8$, $\text{C}8\text{H}{18}$, $\text{C}{15}\text{H}_{32}$ |
| **Alkenes** | Olefins | $\text{C}_n\text{H}_{2n}$ ($n\ge 2$) | One $\text{C=C}$ ($sp^2$) | Ethene ($\text{C}_2\text{H}_4$)[^1], propene, hexene |
| **Cycloalkanes** | Naphthenes | $\text{C}_n\text{H}_{2n}$ ($n\ge 3$) | Single-bond ring, saturated | Cyclopropane, cyclohexane ($\text{C}_6\text{H}_{12}$) |
| **Alkynes** | Acetylene series | $\text{C}_n\text{H}_{2n-2}$ ($n\ge 2$) | One $\text{C}\equiv\text{C}$ ($sp$) | Ethyne ($\text{C}_2\text{H}_2$)[^2], propyne ($\text{C}_3\text{H}_4$) |
| **Diolefins** | Alkadienes | $\text{C}_n\text{H}_{2n-2}$ ($n\ge 3$) | Two $\text{C=C}$ bonds | 1,3-Butadiene ($\text{C}_4\text{H}_6$), isoprene |
| **Aromatics** | Benzene series | $\text{C}_n\text{H}_{2n-6}$ ($n\ge 6$) | Conjugated 6-C ring | Benzene ($\text{C}_6\text{H}_6$), toluene ($\text{C}_7\text{H}_8$), xylenes |

![[chem-7-01-hydrocarbon-families.png|420]]
*Hydrocarbon families, general formulas, bonding motifs, and atmospheric state bands by carbon count.*

- **Ambient state by carbon count ($1\text{ atm}$, $20\text{ to }25\ ^\circ\text{C}$):** $\text{C}_1\text{ to }\text{C}4$ gases; $\text{C}5\text{ to }\text{C}{15}$ volatile light oils (gasoline $\text{C}5\text{ to }\text{C}{12}$, kerosene/jet $\text{C}{10}\text{ to }\text{C}_{15}$); $\text{C}_{16}\text{ to }\text{C}_{26}$ heavy oils (diesel, lube oils); above $\text{C}_{26}$ waxes and asphalt.
- **Halocarbons and functional groups:** Methylene chloride is $\text{CH}_2\text{Cl}_2$; R-12 is $\text{CCl}_2\text{F}_2$ (ozone-depleting CFC). Groups: alcohol ($\text{R-OH}$), ether ($\text{R-O-R}'$), aldehyde ($\text{R-CHO}$), ketone ($\text{R-CO-R}'$), carboxylic acid ($\text{R-COOH}$), ester ($\text{R-COO-R}'$), amine ($\text{R-NH}_2$), urea ($(\text{NH}_2)_2\text{CO}$, fertilizers and diesel SCR).
- **Structural isomers:** Same molecular formula, different connectivity and boiling points: $n$-butane ($-0.5\ ^\circ\text{C}$) vs. isobutane ($-11.7\ ^\circ\text{C}$, higher octane); ethanol ($78.4\ ^\circ\text{C}$, H-bonded) vs. dimethyl ether ($-24.8\ ^\circ\text{C}$).
- **Fuels and coal weatherability:** Combustible elements are $\text{C}$, $\text{H}$, and $\text{S}$; fuel-bound $\text{O}$ is non-combustible. Coal rank rises from peat, lignite, sub-bituminous, and bituminous to anthracite. **Weatherability** is coal's resistance to crumbling (slacking) outdoors. Natural gas is $80\text{ to }95\%$ $\text{CH}_4$; LPG is propane and butane. Biomass yields bioethanol, biodiesel (FAME), and biogas ($\text{CH}_4+\text{CO}_2$).
- **Orsat analysis:** Volumetric measurement of $\text{CO}_2$, $\text{O}_2$, and $\text{CO}$ over water ($\text{N}_2$ by difference), strictly on a **dry-gas basis**.
- **HHV vs. LHV:** $\text{HHV}$ (gross) assumes product $\text{H}_2\text{O}$ condenses to liquid; $\text{LHV}$ (net) assumes $\text{H}_2\text{O}$ leaves as vapor.
- **Octane vs. cetane:** Octane measures SI knock resistance ($n$-heptane $=0$, isooctane $=100$). Cetane measures diesel ignition quality ($n$-hexadecane $=100$, $\alpha$-methylnaphthalene $=0$, or heptamethylnonane $=15$). High-octane fuels have low cetane numbers.
- **Polymerization:** **Addition** links $\text{C=C}$ monomers with no byproduct (PE, PP, PVC, PS, PTFE). **Condensation** links bifunctional monomers and eliminates a small molecule such as $\text{H}_2\text{O}$ or $\text{HCl}$ (Nylon 6,6, PET, Bakelite).
- **Thermoplastics, thermosets, and vulcanization:** Thermoplastics have uncross-linked chains and remelt reversibly (PE, PP, PVC, PET, Nylon). Thermosets have dense 3D covalent networks and char instead of melting (epoxy, Bakelite, melamine). Vulcanization heats rubber with sulfur to form sparse $-\text{S}_x-$ cross-links ($1\text{ to }3\%$ $\text{S}$ soft rubber; $>30\%$ $\text{S}$ ebonite).

![[chem-7-03-addition-vs-condensation-polymers.png|420]]
*Addition versus condensation polymerization and thermoplastic, thermoset, and vulcanized chain architectures.*

- **Extractive metallurgy:** Beneficiation removes gangue (crushing, magnetic separation, froth flotation). Reduction/smelting uses $\text{CO}$ in blast furnaces ($\text{Fe}_2\text{O}_3+3\text{CO}\to 2\text{Fe}+3\text{CO}_2$; limestone flux forms $\text{CaSiO}_3$ slag), roasting for sulfide ores, and electrolysis for $\text{Al}$ and $\text{Na}$. Refining removes excess $\text{C}$ and impurities (BOF steelmaking, copper electrorefining).
- **Portland cement hydration:** Exothermic reaction forming C-S-H gel and $\text{Ca(OH)}_2$, not drying. $\text{C}_3\text{S}$ ($50\text{ to }65\%$) gives early strength ($1\text{ to }28\text{ days}$); $\text{C}_2\text{S}$ ($15\text{ to }25\%$) gives long-term strength; $\text{C}_3\text{A}$ ($5\text{ to }10\%$) needs gypsum ($\text{CaSO}_4\cdot 2\text{H}_2\text{O}$) to form ettringite and prevent flash set; $\text{C}_4\text{AF}$ lowers kiln temperature.
- **Semiconductors:** Pure $\text{Si}$ ($E_g\approx 1.12\text{ eV}$) and $\text{Ge}$ ($0.67\text{ eV}$) are intrinsic ($n=p=n_i$). Group VA donors ($\text{P, As, Sb}$) make **$n$-type** (electrons majority); Group IIIA acceptors ($\text{B, Ga, In}$) make **$p$-type** (holes majority).
- **Carbon nanomaterials:** **Graphene** is a 2D $sp^2$ honeycomb sheet ($\sim 130\text{ GPa}$ tensile strength); **CNTs** (SWCNT, MWCNT) are rolled graphene cylinders (metallic or semiconducting by chirality); **fullerenes ($\text{C}_{60}$)** are 0D cages of 12 pentagons and 20 hexagons.

![[chem-7-04-cement-hydration-semiconductor.png|420]]
*Portland cement exothermic hydration stages (left) and $n$-type versus $p$-type silicon doping (right).*

## 2. Formulas

Ideal-gas molar mass ($R_u=8.3145\text{ kJ}/(\text{kmol}\cdot\text{K})$, $T$ in $\text{K}$): $$R=\frac{PV}{mT}, \qquad M=\frac{R_u}{R}$$

Hydrocarbon combustion (dry air $=\text{O}_2+3.76,\text{N}_2$, $M_{\text{air}}=28.97\text{ kg/kmol}$): $$\text{C}_x\text{H}_y+a_{\text{th}}(\text{O}_2+3.76,\text{N}_2)\longrightarrow x,\text{CO}_2+\frac{y}{2},\text{H}_2\text{O}+3.76,a_{\text{th}},\text{N}_2, \qquad a_{\text{th}}=x+\frac{y}{4}$$

Air-fuel ratio and excess air ($\text{EA}=\%\text{EA}/100=\%\text{TA}/100-1$): $$\text{AF}_{\text{mol, th}}=4.76,a_{\text{th}}, \qquad \text{AF}_{\text{mass, th}}=\frac{4.76,a_{\text{th}},M_{\text{air}}}{M_{\text{fuel}}}, \qquad a_{\text{act}}=(1+\text{EA}),a_{\text{th}}$$

![[chem-7-02-combustion-orsat-flow.png|420]]
*Combustion mass balance with atmospheric air, Orsat dry-gas basis, and HHV versus LHV latent-heat split.*

Orsat back-calculation (basis: $100\text{ kmol}$ dry gas, no fuel $\text{O}$ or $\text{N}$): $$x=\%\text{CO}_2+\%\text{CO}, \qquad a=\frac{\%\text{N}_2}{3.76}, \qquad \frac{b}{2}=a-(\%\text{CO}_2+0.5,\%\text{CO}+\%\text{O}_2), \qquad y=2b$$

Heating values ($h_{fg}(25\ ^\circ\text{C})\approx 2442\text{ kJ/kg H}_2\text{O}$, $w_{\text{H}}=$ fuel hydrogen mass fraction): $$\text{LHV}=\text{HHV}-\left(\frac{m_{\text{H}_2\text{O}}}{m_{\text{fuel}}}\right)h_{fg}, \qquad \frac{m_{\text{H}_2\text{O}}}{m_{\text{fuel}}}=\frac{(y/2),M_{\text{H}_2\text{O}}}{M_{\text{fuel}}}\approx 9,w_{\text{H}}$$

Degree of polymerization and $\text{C}_3\text{S}$ hydration ($M_{\text{C}_3\text{S}}=228.314\text{ g/mol}$, $M_{\text{H}_2\text{O}}=18.015\text{ g/mol}$): $$DP=\frac{\overline{M}_n}{M_0}, \qquad 2,\text{Ca}_3\text{SiO}_5+6,\text{H}_2\text{O}\longrightarrow 3,\text{CaO}\cdot 2,\text{SiO}_2\cdot 3,\text{H}_2\text{O}+3,\text{Ca(OH)}_2+\text{heat}$$

## 3. Worked answers

**1. Formulas, molar masses, and tank alkane ID.** Given: heptane, hexene, propyne, toluene ($\text{C}=12.011$, $\text{H}=1.008\text{ g/mol}$); $m=2.00\text{ kg}$ alkane, $V=1.00\text{ m}^3$, $P=200.0\text{ kPa}$, $T=88.0\ ^\circ\text{C}$.

- Heptane $\text{C}_7\text{H}_{16}$: $M=7(12.011)+16(1.008)=\boxed{100.21\text{ g/mol}}$
- Hexene $\text{C}_6\text{H}_{12}$: $M=6(12.011)+12(1.008)=\boxed{84.16\text{ g/mol}}$
- Propyne $\text{C}_3\text{H}_4$: $M=3(12.011)+4(1.008)=\boxed{40.07\text{ g/mol}}$
- Toluene $\text{C}_7\text{H}_8$: $M=7(12.011)+8(1.008)=\boxed{92.14\text{ g/mol}}$
- $T=88.0+273.15=361.15\text{ K}$
- $R=\dfrac{(200.0\text{ kPa})(1.00\text{ m}^3)}{(2.00\text{ kg})(361.15\text{ K})}=0.27689\text{ kJ}/(\text{kg}\cdot\text{K})$
- $M=\dfrac{8.3145}{0.27689}=30.03\text{ kg/kmol}\implies 14.027n+2.016=30.03\implies n\approx 2.00\implies \boxed{\text{Ethane (C}_2\text{H}_6)}$

**2. Stoichiometric $\text{AF}$ of octane ($\text{C}_8\text{H}_{18}$).** Given: $1\text{ kmol }\text{C}_8\text{H}_{18}$ ($M=114.232\text{ kg/kmol}$), $M_{\text{air}}=28.97\text{ kg/kmol}$.

- $a_{\text{th}}=8+18/4=12.5\text{ kmol O}_2/\text{kmol fuel}$
- $\text{AF}_{\text{mol, th}}=4.76(12.5)=\boxed{59.5\text{ kmol air/kmol fuel}}$
- $\text{AF}_{\text{mass, th}}=\dfrac{(59.5\text{ kmol})(28.97\text{ kg/kmol})}{114.232\text{ kg}}=\boxed{15.09\text{ kg air/kg fuel}}$

**3. Methane ($\text{CH}_4$) with $20\%$ excess air.** Given: $1\text{ kmol }\text{CH}_4$ ($M=16.043\text{ kg/kmol}$), $\text{EA}=0.20$.

- $a_{\text{th}}=1+4/4=2.00\text{ kmol O}_2$; $a_{\text{act}}=1.20(2.00)=2.40\text{ kmol O}_2$
- $n_{\text{N}_2}=3.76(2.40)=9.024\text{ kmol}$; $n_{\text{air, act}}=4.76(2.40)=11.424\text{ kmol}$
- $\text{AF}_{\text{mass, act}}=\dfrac{(11.424\text{ kmol})(28.97\text{ kg/kmol})}{16.043\text{ kg}}=\boxed{20.63\text{ kg air/kg CH}_4}$
- $n_{\text{dry}}=1.00+0.40+9.024=10.424\text{ kmol}\implies \boxed{9.59\%\ \text{CO}_2,\ 3.84\%\ \text{O}_2,\ 86.57\%\ \text{N}_2}$

**4. HHV to LHV for propane ($\text{C}_3\text{H}_8$).** Given: $\text{HHV}=50,350\text{ kJ/kg}$, $h_{fg}=2442\text{ kJ/kg}$, $M_{\text{C}_3\text{H}_8}=44.097\text{ kg/kmol}$.

- $m_{\text{H}_2\text{O}}/m_{\text{fuel}}=(4\times 18.015)/44.097=1.6341\text{ kg H}_2\text{O/kg fuel}$
- $\text{LHV}=50,350-(1.6341)(2442)=\boxed{46,360\text{ kJ/kg}}$
- $\overline{\text{LHV}}=(46,359.5\text{ kJ/kg})(44.097\text{ kg/kmol})=\boxed{2.044\times 10^6\text{ kJ/kmol}}$

**5. Orsat back-calculation.** Given: $11.5\%\ \text{CO}_2$, $0.5\%\ \text{CO}$, $4.2\%\ \text{O}_2$, $83.8\%\ \text{N}_2$ ($100\text{ kmol}$ dry gas).

- $x=11.5+0.5=12.0\text{ kmol C}$; $a=83.8/3.76=22.287\text{ kmol O}_2$
- $b/2=22.287-(11.5+0.5(0.5)+4.2)=6.337\implies b=12.674\text{ kmol H}_2\text{O}\implies y=25.349\text{ kmol H}$
- $\text{H/C}=25.349/12.0=\boxed{2.11}$
- $m_{\text{C}}=144.13\text{ kg}$, $m_{\text{H}}=25.55\text{ kg}$, $m_{\text{fuel}}=169.68\text{ kg}\implies \boxed{84.94\%\ \text{C},\ 15.06\%\ \text{H}}$
- $\text{AF}_{\text{act}}=\dfrac{4.76(22.287)(28.97)\text{ kg}}{169.68\text{ kg}}=\boxed{18.11\text{ kg air/kg fuel}}$
- $a_{\text{th}}=12.0+25.349/4=18.337\text{ kmol O}_2\implies \%\text{EA}=\dfrac{22.287-18.337}{18.337}\times 100\%=\boxed{21.54\%}$

**6. Degree of polymerization for HDPE and PVC.** Given: HDPE $\overline{M}_n=140,270\text{ g/mol}$; PVC ($\text{Cl}=35.453\text{ g/mol}$) $DP=1,200$.

- $M_{0,\text{PE}}=28.054\text{ g/mol}\implies DP=\dfrac{140,270}{28.054}=\boxed{5,000}$
- $M_{0,\text{PVC}}=62.499\text{ g/mol}\implies \overline{M}_n=(1,200)(62.499)=\boxed{75,000\text{ g/mol}}$
- $\%\text{Cl}=\dfrac{35.453}{62.499}\times 100\%=\boxed{56.73\%}$

**7. Silicon doping and $\text{C}_3\text{S}$ hydration.** Given: $N_{\text{Si}}=5.00\times 10^{22}\text{ cm}^{-3}$, $N_d=1.00\times 10^{17}\text{ P cm}^{-3}$; $100.0\text{ g }\text{C}_3\text{S}$ ($M=228.314\text{ g/mol}$).

- $\text{ppm}=\dfrac{1.00\times 10^{17}}{5.00\times 10^{22}}\times 10^6=\boxed{2.00\text{ ppm}}$; $\text{P}$ (Group V) $\implies \boxed{n\text{-type, }e^-\text{ majority}}$
- $n_{\text{C}_3\text{S}}=100.0/228.314=0.4380\text{ mol}$; $n_{\text{H}_2\text{O}}=3(0.4380)=1.3140\text{ mol}$
- $m_{\text{H}_2\text{O}}=(1.3140\text{ mol})(18.015\text{ g/mol})=\boxed{23.67\text{ g H}_2\text{O}}$; $w/c=\boxed{0.237}$

## 4. Traps

- **Thermal stability:** Organic matter is unstable at very high temperatures and decomposes well below ceramic or metal melting points.
- **Shared formulas:** Alkenes and cycloalkanes both follow $\text{C}_n\text{H}_{2n}$; alkynes and diolefins both follow $\text{C}_n\text{H}_{2n-2}$. Aromatic $\text{C}_n\text{H}_{2n-6}$ holds only for monocyclic alkylbenzenes ($n\ge 6$), not naphthalene ($\text{C}_{10}\text{H}_8$).
- **Methylene chloride:** Correct formula is $\text{CH}_2\text{Cl}_2$; reject $\text{CH}_2\text{Cl}_3$ (carbon forms 4 bonds, not 5).
- **State cutoffs:** Volatile light oils span $\text{C}_5\text{ to }\text{C}_{15}$; gasoline is the $\text{C}_5\text{ to }\text{C}_{12}$ subset.
- **Excess vs. theoretical air:** $120\%$ theoretical air is $20\%$ excess air ($\text{EA}=0.20$), never $120\%$ excess air.
- **Orsat $\text{CO}$ and dry basis:** One mole of $\text{CO}$ carries $0.5\text{ mol O}_2$, not $1.0$. Restore $b\text{ kmol H}_2\text{O}$ before finding fuel $\text{H/C}$ or wet flue-gas mass.
- **HHV vs. LHV:** $\text{HHV}>\text{LHV}$ (liquid vs. vapor water). Match $\text{kJ/kg}$ and $\text{kJ/kmol}$ units before subtracting $h_{fg}$.
- **Fuel-bound oxygen:** Oxygen inside a fuel is non-combustible; only $\text{C}$, $\text{H}$, and $\text{S}$ release heat.
- **Condensation polymer $M_0$:** Subtract the eliminated small molecule ($\text{H}_2\text{O}=18.015\text{ g/mol}$) before computing $DP=\overline{M}_n/M_0$.
- **Doping and cement:** Group V gives $n$-type ($e^-$); Group III gives $p$-type ($h^+$). Concrete strengthens by exothermic hydration, not drying; gypsum prevents $\text{C}_3\text{A}$ flash set.

[^1]: Capote & Mandawe (p. 507) misprint `Enthene` for Ethene ($\text{C}_2\text{H}_4$) and `Genera Formula` (pp. 506 to 508) for General Formula.

[^2]: Capote & Mandawe (p. 507) misprint `Enthyne` for Ethyne ($\text{C}_2\text{H}_2$).
