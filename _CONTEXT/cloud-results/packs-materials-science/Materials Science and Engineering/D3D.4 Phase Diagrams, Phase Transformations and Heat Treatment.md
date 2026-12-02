---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Materials Science and Engineering
topic: "Heat treatment"
subtopic:
  - "Structures & phase transformations"
  - "Annealing & normalizing"
  - "Hardening & quenching"
  - "Tempering & case hardening"
concepts:
  - Phases, solubility limit, Gibbs phase rule, lever rule, coring
  - Isomorphous and eutectic systems, invariant reactions
  - Iron-iron carbide diagram, ferrite, austenite, cementite, pearlite, ledeburite, hypoeutectoid and hypereutectoid steel
  - Nucleation and growth, Avrami equation
  - TTT and CCT diagrams, pearlite, bainite, martensite, tempered martensite, spheroidite
  - Annealing, normalizing, hardening, quenching, tempering, martempering, austempering
  - Hardenability and the Jominy end-quench test
  - Carburizing, nitriding, cyaniding, carbonitriding, flame and induction hardening
  - Precipitation (age) hardening, maraging
sources:
  - "Callister and Rethwisch, Materials Science and Engineering: An Introduction, chapters on Phase Diagrams and on Phase Transformations in Metals"
  - "Askeland, The Science and Engineering of Materials, chapters on Phase Diagrams, Dispersion Strengthening and Eutectic, Heat Treatment of Steels and Cast Irons"
  - "Smith and Hashemi, Foundations of Materials Science and Engineering, chapters on Equilibrium Phase Diagrams and Solid-State Heat Treatment"
  - "Faires, Design of Machine Elements, materials chapter"
  - "ASM Handbook, Heat Treating (Volume 4), for process temperatures"
status: unread
board-subject: MD
tags:
  - phase-diagrams
  - iron-carbon
  - heat-treatment
  - ttt
  - hardenability
semester: 3rd Year - 2nd Semester
---

# Phase Diagrams, Phase Transformations and Heat Treatment

> [!abstract] Overview
> - **Sections 1 to 3:** phases and the Gibbs phase rule, the isomorphous (Cu-Ni) and eutectic (Pb-Sn) diagrams, the lever rule, coring, and the invariant reactions.
> - **Section 4:** the iron-iron carbide diagram: its phases, its three invariant reactions, the critical-temperature names, the slow-cooled microstructures and the phase fractions of steels and cast irons.
> - **Section 5:** how a phase change starts and proceeds: nucleation, growth and the Avrami equation.
> - **Section 6:** the TTT and CCT diagrams and every product of austenite: coarse and fine pearlite, bainite, martensite, tempered martensite, spheroidite.
> - **Section 7:** industrial heat treatment: the annealing family, normalizing, hardening and quenching media, tempering, martempering and austempering.
> - **Sections 8 to 10:** hardenability and the Jominy test, surface hardening (carburizing, nitriding, cyaniding, carbonitriding, flame, induction) and precipitation hardening.
> - **Worked examples:** thirteen, every number recomputed in Python. The **Board-Exam Solving Guide** gives the recognition tables (which process, which structure, which temperature) and the calculation patterns.

**Sources.** Callister and Rethwisch, *Materials Science and Engineering: An Introduction*, chapters on phase diagrams and phase transformations, cited *(Callister, Phase Diagrams)* and *(Callister, Transformations)*. Askeland, *The Science and Engineering of Materials*, cited *(Askeland, Phase Diagrams)* and *(Askeland, Heat Treatment)*. Smith and Hashemi, *Foundations of Materials Science and Engineering*, cited *(Smith and Hashemi)* by chapter title. Faires, *Design of Machine Elements*, materials chapter, cited *(Faires, Materials)* for the Philippine-board definitions of the heat-treatment terms. *ASM Handbook*, Volume 4, cited *(ASM, Heat Treating)* for process temperatures. Chapter numbers and page numbers vary with edition and are not given. Worked examples are board-style problems built on the relations of the section they sit in; the diagram coordinates are the commonly printed values and differ in the last digit between books (Appendix B).

**How to read this pack.** Sections 1 to 4 are the equilibrium half: read a diagram, apply the lever rule, name the structure. Sections 5 and 6 are the kinetic half: a diagram says what is stable, a TTT diagram says what actually forms in a given time. Sections 7 to 10 are the industrial processes, each tied back to a diagram. The board asks this topic mostly as **identification**: a one-line definition and a process name, a structure name and the cooling that makes it, a temperature range. Those are collected as tables, and the Solving Guide at the end turns them into a trigger-to-answer list. The calculations are four: **lever rule on a two-phase field**, **phase and microconstituent fractions in steel**, **carbon content from a micrograph**, and the **Avrami** time. The properties that heat treatment changes are in [[D3D.3 Mechanical Properties, Dislocations and Strengthening]]; the steels, cast irons and nonferrous alloys that are heat treated are in [[D3D.5 Engineering Materials and Corrosion]].

**Assumed background.** Crystal structures and packing (BCC, FCC, [[D3D.1 Atomic Structure, Bonding and Crystallography]]), solid solutions, interstitial and substitutional atoms, and diffusion with its Arrhenius temperature dependence ([[D3D.2 Imperfections and Diffusion in Solids]]); weight percent and moles ([[M1C.0 Course Overview]]); stress and strain ([[D3B.2 Stress, Strain and Mechanical Properties]]).

---

## 1. Phase equilibrium

### 1.1 Components, phases and the solubility limit

> [!info] Component
> A **component** is a pure metal or compound that makes up an alloy. In Cu-Ni the components are Cu and Ni; in steel they are Fe and C (or Fe and Fe$_3$C). A **system** is the set of all alloys of the same components, whatever their composition. A **binary** system has two components.
>
> *(Callister, Phase Diagrams)*

> [!info] Phase
> A **phase** is a homogeneous portion of a system with uniform physical and chemical characteristics and a definite boundary against the rest. Liquid water and ice are two phases; so are a liquid metal and its solid solution, or ferrite and cementite in a steel. A single-phase solid can have many grains; they are still one phase.
>
> A **microstructure** is the set of phases present together with their amounts and arrangement, seen under the microscope. A **microconstituent** is a recognizable feature of the microstructure, for example pearlite, which is one constituent but two phases (ferrite and cementite).
>
> *(Callister, Phase Diagrams; Askeland, Phase Diagrams)*

> [!info] Solubility limit and equilibrium
> The **solubility limit** is the maximum concentration of solute that dissolves in the host at a given temperature to give a single phase; any more forms a second phase. A system is in **equilibrium** when its free energy is at a minimum for the given temperature, pressure and composition, so its characteristics do not change with time. A **phase diagram** (equilibrium diagram, constitutional diagram) maps the equilibrium phases against temperature and composition at constant pressure (normally 1 atm).
>
> *(Callister, Phase Diagrams)*

> [!tip] Quick fact
> - Reading a diagram needs only two coordinates, temperature and overall composition. Fix the point, and the diagram gives **which phases** are present, **their compositions** (by the tie line) and **their amounts** (by the lever rule).
> - Alloy diagrams are drawn at constant pressure. Pressure has almost no effect on equilibrium between condensed phases.
> - A real alloy follows the diagram only when it is cooled slowly enough for diffusion to keep up. Fast cooling gives nonequilibrium structures (coring, martensite).

### 1.2 The Gibbs phase rule

For a system at equilibrium, the number of phases $P$, the number of components $C$ and the degrees of freedom $F$ obey the **Gibbs phase rule**. The degrees of freedom are the number of variables (temperature, pressure, composition of a phase) that can be changed independently without changing the number of phases.

$$P + F = C + N$$

Here $N$ is the number of non-compositional variables. With temperature and pressure both free, $N=2$. For condensed alloy systems at constant pressure, $N=1$ and the rule becomes the **condensed phase rule**:

$$P + F = C + 1$$

Written as $F = C - P + 2$ in the thermodynamics form and $F = C - P + 1$ at constant pressure; the three forms are the same statement. A diagram is almost always at fixed pressure, so **use $N=1$ unless the question gives temperature and pressure as both variable**.

> [!example] Worked Example 1. Degrees of freedom on a binary diagram
> **Problem.** A binary alloy is at (a) a point inside a single-phase field, (b) a point inside a two-phase field, (c) the eutectic temperature with liquid, $\alpha$ and $\beta$ all present. Find $F$ at constant pressure. *(board-style, Callister, Phase Diagrams)*
>
> **Basis.** $C=2$, $N=1$ (pressure fixed), so $F=C+1-P=3-P$.
>
> **(a)** $P=1$: $F=3-1=2$. Temperature and composition may both be changed within the field.
>
> **(b)** $P=2$: $F=3-2=1$. Only one variable is free: if the temperature is chosen, the two phase compositions are fixed (they are the ends of the tie line).
>
> **(c)** $P=3$: $F=3-3=0$. Nothing can change: the temperature and all three compositions are fixed. That is why a eutectic reaction happens at **one temperature**, shown as a horizontal line (an **invariant** point).
>
> > [!success] Answer
> > $F=2$, $F=1$, $F=0$. In a single-component system at fixed pressure ($C=1$), $F=0$ in a two-phase region, so pure metals melt at one temperature.

![[4.4-06-cooling-curves.png|640]]
*Fig. 1. Cooling curves: a pure metal and a eutectic composition freeze at a constant temperature (a plateau, $F=0$); a solid-solution alloy freezes over a range, with a slope change at the start and end. Schematic. (Callister, Phase Diagrams)*

> [!tip] Quick fact
> - $F=0$ at a plateau on a cooling curve: pure metal ($C=1$, two phases) and eutectic, eutectoid or peritectic alloy (three phases, $C=2$).
> - Freezing over a **range** of temperature means two phases coexist with $F=1$: the alloy is not at an invariant composition.

---

## 2. Binary isomorphous systems

### 2.1 The Cu-Ni diagram

An **isomorphous** system is one in which the two components are completely soluble in each other in both liquid and solid states: only one solid phase exists. Copper and nickel qualify by the Hume-Rothery rules ([[D3D.2 Imperfections and Diffusion in Solids]]): both FCC, radii 0.128 and 0.125 nm, near-equal electronegativity and valence. The diagram has three regions.

- **Liquid (L)** above the **liquidus**: a homogeneous liquid solution.
- **$\alpha$** below the **solidus**: a substitutional FCC solid solution of Cu and Ni.
- **L + $\alpha$** between the two curves: the liquid and solid solution coexist.

![[4.4-01-isomorphous-cu-ni.png|560]]
*Fig. 2. Cu-Ni isomorphous diagram with the tie line for a 35 wt% Ni alloy at 1250 deg C. Curve shapes are drawn from the commonly printed tie-line data (31.5 and 42.5 wt% Ni at 1250 deg C), not digitized from a source figure. (Callister, Phase Diagrams)*

> [!info] Liquidus, solidus, tie line
> The **liquidus** is the curve above which the alloy is wholly liquid; the **solidus** is the curve below which it is wholly solid. A **tie line** is the horizontal line through the alloy's point across a two-phase field, extended to the phase boundaries on each side. The compositions where it meets the boundaries are the compositions of the two phases at that temperature.
>
> *(Callister, Phase Diagrams)*

### 2.2 Compositions and amounts: the lever rule

At a point inside a two-phase field, draw the tie line at that temperature.

1. **Composition of each phase:** read it where the tie line meets the phase boundary on its own side.
2. **Amount of each phase:** by the **lever rule**. The tie line is a lever with its fulcrum at the alloy composition $C_0$. The fraction of one phase is the length of the **opposite** lever arm divided by the full tie-line length.

$$W_L=\frac{C_\alpha-C_0}{C_\alpha-C_L}\qquad W_\alpha=\frac{C_0-C_L}{C_\alpha-C_L}\qquad W_L+W_\alpha=1$$

The mass fractions come out of a mass balance on the solute: $C_0=W_LC_L+W_\alpha C_\alpha$. **Volume fractions** require densities:

$$V_\alpha=\frac{W_\alpha/\rho_\alpha}{W_\alpha/\rho_\alpha+W_\beta/\rho_\beta}$$

> [!warning] Trap: which arm
> The fraction of a phase is the arm on the **far** side of the alloy point from that phase, over the whole lever. An alloy close to the liquid boundary has mostly liquid, and the long arm is the one touching the **solid** boundary. If your liquid fraction rises as the alloy moves toward the solid side, the arms are swapped.

> [!example] Worked Example 2. Cu-Ni at 1250 deg C
> **Problem.** A Cu-35 wt% Ni alloy is held at 1250 deg C. Find the phases present, their compositions, and their mass fractions. *(Callister, Phase Diagrams)*
>
> **Basis.** The 1250 deg C tie line meets the liquidus at 31.5 wt% Ni and the solidus at 42.5 wt% Ni.
>
> **Phases.** The point (35 wt% Ni, 1250 deg C) lies in the L + $\alpha$ field, so both are present with $C_L=31.5$ wt% Ni and $C_\alpha=42.5$ wt% Ni.
>
> **Fractions.**
>
> $W_L=\dfrac{42.5-35}{42.5-31.5}=\dfrac{7.5}{11.0}=0.682$
>
> $W_\alpha=\dfrac{35-31.5}{42.5-31.5}=\dfrac{3.5}{11.0}=0.318$
>
> **Check.** $0.682(31.5)+0.318(42.5)=21.5+13.5=35.0$ wt% Ni.
>
> > [!success] Answer
> > L (31.5 wt% Ni) 68.2 %, $\alpha$ (42.5 wt% Ni) 31.8 %.

### 2.3 Equilibrium and nonequilibrium solidification

On slow cooling, every grain of $\alpha$ keeps changing composition (it must become richer in the higher-melting element as the temperature falls), and this needs diffusion in the solid. Solid-state diffusion is slow. At practical cooling rates the centre of each grain stays richer in the **higher-melting** component (nickel in Cu-Ni) than the edge, which freezes last. The result is a **cored** structure: a composition gradient from the centre to the edge of each grain, seen as dendritic or banded patterns after etching.

Two consequences matter in practice. First, the **solidus is effectively lowered**: the last liquid is richer in the lower-melting component, so melting begins below the equilibrium solidus on reheating (hot shortness, incipient melting). Second, coring leaves a brittle grain-boundary region. It is removed by **homogenizing** (diffusion annealing), a long hold just below the solidus (section 7.2 and [[D3D.2 Imperfections and Diffusion in Solids]]).

> [!tip] Quick fact
> - **Coring:** nonuniform composition inside each grain from fast cooling, because diffusion in the solid cannot follow the changing equilibrium composition. The grain **core** is rich in the **higher-melting** component.
> - **Cure:** homogenizing anneal (diffusion annealing), 1100 to 1200 deg C for steels, long time, just below the solidus.
> - **Dendrite:** the tree-like crystal of a cast metal that freezes with rejection of solute between its arms.

---

## 3. Eutectic systems and invariant reactions

### 3.1 The Pb-Sn diagram

Most alloy pairs have **limited** solid solubility. A **eutectic** system has a composition at which the liquid freezes at a single, low temperature into a mixture of two solid phases. In lead-tin, the **eutectic point** is at 61.9 wt% Sn and 183 deg C, below the melting points of both lead (327 deg C) and tin (232 deg C), which is why eutectic compositions are used for solders and castings.

![[4.4-02-eutectic-pb-sn.png|600]]
*Fig. 3. Pb-Sn eutectic diagram. $\alpha$ is Sn dissolved in Pb (maximum 18.3 wt% Sn at 183 deg C); $\beta$ is Pb dissolved in Sn (97.8 wt% Sn at 183 deg C). The dotted vertical line marks the 40 wt% Sn alloy of Worked Examples 3 and 4. Curves are schematic, drawn through the quoted invariant points. (Callister, Phase Diagrams)*

The diagram has three single-phase fields (L, $\alpha$, $\beta$) and three two-phase fields (L + $\alpha$, L + $\beta$, $\alpha$ + $\beta$). The line bounding the $\alpha$ field from the $\alpha$ + $\beta$ field is the **solvus**: the solubility limit of the solid solution, which falls with temperature. That falling solubility is what makes precipitation hardening possible (section 10).

> [!info] Eutectic reaction
> On cooling at the eutectic temperature the liquid of eutectic composition transforms isothermally into two solid phases:
>
> $$L(61.9\ \text{wt\%}\ \text{Sn})\ \xrightarrow{\ \text{cool}\ }\ \alpha(18.3)+\beta(97.8)$$
>
> The two phases form side by side as fine **lamellae** (plates) because both must grow together, and short diffusion distances (the solute rejected by one is taken up by the other) favour a fine alternating structure. The mixture is the **eutectic microconstituent**.
>
> *(Callister, Phase Diagrams; Askeland, Phase Diagrams)*

### 3.2 Microstructures on slow cooling

| Alloy (wt% Sn) | Name | Structure just above 183 deg C | Structure below 183 deg C |
|---|---|---|---|
| 0 to 18.3 | solid-solution alloy | $\alpha$ only (after freezing) | $\alpha$, with $\beta$ precipitates if beyond the solvus |
| 18.3 to 61.9 | **hypoeutectic** | proeutectic $\alpha$ + liquid | proeutectic $\alpha$ + eutectic ($\alpha+\beta$) |
| 61.9 | **eutectic** | all liquid | 100 % eutectic |
| 61.9 to 97.8 | **hypereutectic** | proeutectic $\beta$ + liquid | proeutectic $\beta$ + eutectic |
| 97.8 to 100 | solid-solution alloy | $\beta$ only | $\beta$ |

*(Callister, Phase Diagrams)*

> [!info] Hypoeutectic, hypereutectic, proeutectic
> A **hypoeutectic** alloy has a composition to the **left** (lower solute) of the eutectic point; a **hypereutectic** alloy, to the **right**. The **proeutectic** phase (primary phase) is the phase that freezes first, before the eutectic temperature is reached, as relatively large crystals; the remaining liquid then has exactly the eutectic composition and freezes as the eutectic mixture.
>
> *(Callister, Phase Diagrams; reviewer definitions of hypo- and hypereutectic alloy)*

### 3.3 Amounts below the eutectic temperature

Just above 183 deg C the proeutectic $\alpha$ and the liquid (of eutectic composition) coexist. Apply the lever rule on the tie line between $\alpha$ (18.3) and the liquid (61.9). Just below 183 deg C, the same proeutectic $\alpha$ remains, and the liquid has become eutectic. So the fraction of **proeutectic $\alpha$** equals the fraction computed on that line, and the fraction of **eutectic microconstituent** is its complement. The **total** $\alpha$ phase (proeutectic plus that inside the eutectic) is computed on the longer tie line between $\alpha$ (18.3) and $\beta$ (97.8).

> [!example] Worked Example 3. Pb-Sn at 150 deg C
> **Problem.** A 40 wt% Sn-60 wt% Pb alloy is slow cooled to 150 deg C. Find the phases, their compositions, mass fractions and volume fractions. Densities: Pb 11.23 g/cm$^3$, Sn 7.24 g/cm$^3$. *(after Callister, Phase Diagrams)*
>
> **Basis.** At 150 deg C the 40 wt% Sn point lies in the $\alpha+\beta$ field; the tie line meets the $\alpha$ solvus at 11 wt% Sn and the $\beta$ solvus at 99 wt% Sn.
>
> **Mass fractions.**
>
> $W_\alpha=\dfrac{99-40}{99-11}=\dfrac{59}{88}=0.670$
>
> $W_\beta=\dfrac{40-11}{99-11}=\dfrac{29}{88}=0.330$
>
> **Phase densities (rule of mixtures on wt%).**
>
> $\rho_\alpha=\dfrac{100}{11/7.24+89/11.23}=\dfrac{100}{1.519+7.925}=10.59\ \text{g/cm}^3$
>
> $\rho_\beta=\dfrac{100}{99/7.24+1/11.23}=\dfrac{100}{13.674+0.089}=7.27\ \text{g/cm}^3$
>
> **Volume fractions.**
>
> $V_\alpha=\dfrac{0.670/10.59}{0.670/10.59+0.330/7.27}=\dfrac{0.0633}{0.0633+0.0453}=0.583$
>
> $V_\beta=1-0.583=0.417$
>
> > [!success] Answer
> > $\alpha$ (11 wt% Sn) 67.0 % by mass, 58.3 % by volume; $\beta$ (99 wt% Sn) 33.0 % by mass, 41.7 % by volume. The lighter, tin-rich $\beta$ occupies a larger share of the volume than of the mass.

> [!example] Worked Example 4. Pb-Sn just below the eutectic temperature
> **Problem.** The same 40 wt% Sn alloy is cooled to just below 183 deg C. Find the fractions of proeutectic $\alpha$, eutectic microconstituent, total $\alpha$ and total $\beta$. *(after Callister, Phase Diagrams)*
>
> **Basis.** $\alpha$ at 18.3, eutectic liquid at 61.9, $\beta$ at 97.8 wt% Sn.
>
> **Proeutectic $\alpha$ (tie line $\alpha$ to liquid just above 183 deg C).**
>
> $W_{\alpha'}=\dfrac{61.9-40}{61.9-18.3}=\dfrac{21.9}{43.6}=0.502$
>
> **Eutectic microconstituent.** $W_e=1-0.502=0.498$.
>
> **Total $\alpha$ and $\beta$ (tie line $\alpha$ to $\beta$ just below 183 deg C).**
>
> $W_\alpha=\dfrac{97.8-40}{97.8-18.3}=\dfrac{57.8}{79.5}=0.727$ $\qquad$ $W_\beta=1-0.727=0.273$
>
> **Check.** $\alpha$ in the eutectic is $0.727-0.502=0.225$ of the alloy, which is $0.225/0.498=0.452$ of the eutectic, equal to $(97.8-61.9)/(97.8-18.3)=0.452$.
>
> > [!success] Answer
> > Proeutectic $\alpha$ 50.2 %, eutectic 49.8 %; total $\alpha$ 72.7 %, $\beta$ 27.3 %.

> [!warning] Trap: phase against microconstituent
> "Fraction of $\alpha$" and "fraction of proeutectic $\alpha$" are different numbers (72.7 % against 50.2 % above). A **phase** is counted wherever it sits, including inside the eutectic; a **microconstituent** is a pattern in the microstructure. The tie line that gives the first is the **full** $\alpha$ to $\beta$ line; for the second, it is the $\alpha$ to eutectic-liquid line.

### 3.4 Invariant reactions

An **invariant reaction** is a three-phase equilibrium in a binary system: $F=0$ at constant pressure, so it takes place at one temperature and one composition for each phase, shown as a horizontal line on the diagram. The board names them by their reaction form.

| Reaction | On cooling | Where it appears |
|---|---|---|
| **Eutectic** | liquid $\to$ solid$_1$ + solid$_2$ | Pb-Sn (183 deg C); Fe-Fe$_3$C (1147 deg C, 4.30 wt% C) |
| **Eutectoid** | solid$_1$ $\to$ solid$_2$ + solid$_3$ | Fe-Fe$_3$C (727 deg C, 0.76 wt% C): $\gamma\to\alpha+\text{Fe}_3\text{C}$ |
| **Peritectic** | liquid + solid$_1$ $\to$ solid$_2$ | Fe-Fe$_3$C (1493 deg C): $L+\delta\to\gamma$ |
| **Peritectoid** | solid$_1$ + solid$_2$ $\to$ solid$_3$ | some Cu alloys |
| **Monotectic** | liquid$_1$ $\to$ solid + liquid$_2$ | Cu-Pb |
| **Syntectic** | liquid$_1$ + liquid$_2$ $\to$ solid | rare |
| **Congruent transformation** | a phase changes to another **without** a change in composition | melting of a pure metal; a compound at a temperature maximum |

*(Callister, Phase Diagrams; Askeland, Phase Diagrams)*

> [!tip] Quick fact
> - **Eutectic:** one liquid gives two solids; shape of the line on the diagram is a V pointing down (a minimum in the liquidus).
> - **Eutectoid:** one **solid** gives two other solids; same geometry, entirely in the solid state. The word means "eutectic-like".
> - **Peritectic:** a liquid and a solid react to form one new solid.
> - The suffix **-oid** means the same reaction in the solid state.
> - A **eutectic alloy** has the lowest melting temperature of its system and freezes like a pure metal, at constant temperature.

---

## 4. The iron-iron carbide ($\text{Fe-Fe}_3\text{C}$) system

### 4.1 Phases and metastable equilibrium

Pure iron is allotropic: below 912 deg C it is **$\alpha$-iron** (BCC); from 912 to 1394 deg C it is **$\gamma$-iron** (FCC); from 1394 to 1538 deg C (melting) it returns to BCC as **$\delta$-iron** ([[D3D.1 Atomic Structure, Bonding and Crystallography]]). Carbon sits interstitially: FCC $\gamma$-iron holds up to **2.14 wt% C** at 1147 deg C, whereas BCC $\alpha$-iron holds at most **0.022 wt% C** at 727 deg C (~0.008 wt% C at 25 deg C).

Above the solubility limit, excess carbon forms **cementite** ($\text{Fe}_3\text{C}$, **6.70 wt% C**). Although $\text{Fe}_3\text{C}$ is **metastable** (true equilibrium is iron plus **graphite**), it persists indefinitely in plain-carbon steels, so engineering diagrams plot 0 to 6.70 wt% C as the **$\text{Fe-Fe}_3\text{C}$ diagram**.[^fe-c-coords]

![[4.4-03-fe-fe3c-diagram.png|660]]
*Fig. 4. The $\text{Fe-Fe}_3\text{C}$ diagram up to 6.70 wt% C, showing the invariant temperatures (1493, 1147, 727 deg C), Curie point (768 deg C), and steel/cast iron ranges. Schematic. (Callister, Phase Diagrams)*

| Phase | Structure | Max C solubility | Properties |
|---|---|---|---|
| **$\alpha$-ferrite** | BCC | 0.022 wt% at 727 deg C | Soft, ductile, magnetic below 768 deg C; ~50–80 HB |
| **$\gamma$-austenite** | FCC | 2.14 wt% at 1147 deg C | Ductile, nonmagnetic, stable above 727 deg C |
| **$\delta$-ferrite** | BCC | 0.09 wt% at 1493 deg C | High-temperature BCC phase |
| **Cementite ($\text{Fe}_3\text{C}$)** | Orthorhombic | 6.70 wt% (fixed) | Very hard, brittle (~800–1400 HB/HV) |

*(Callister, Phase Diagrams; Askeland, Phase Diagrams)*

The dashed line at **768 deg C** (770 deg C / 1414 deg F) is the **Curie temperature** ($A_2$), where $\alpha$-ferrite shifts from **ferromagnetic** to **paramagnetic** with no lattice change.

> [!example] Worked Example 5. Carbon content of cementite ($\text{Fe}_3\text{C}$)
> **Problem.** Verify that stoichiometric cementite ($\text{Fe}_3\text{C}$) contains 6.70 wt% C. Atomic weights: Fe = 55.845 g/mol, C = 12.011 g/mol. *(board-style, Callister, Phase Diagrams)*
>
> **Basis.** One mole of $\text{Fe}_3\text{C}$ contains 3 mol Fe and 1 mol C.
>
> $$\text{wt\% C} = \frac{1 \times 12.011}{3 \times 55.845 + 1 \times 12.011} \times 100 = \frac{12.011}{179.546} \times 100 = 6.690\ \text{wt\%}$$
>
> > [!success] Answer
> > 6.69 wt% C, commonly rounded to **6.70 wt% C** on the $\text{Fe-Fe}_3\text{C}$ diagram.

### 4.2 Three invariant reactions and critical temperatures

The $\text{Fe-Fe}_3\text{C}$ diagram contains three horizontal invariant lines ($F = 0$ at constant pressure):

1. **Peritectic reaction** at **1493 deg C**:
   $$L(0.53\ \text{wt\% C}) + \delta(0.09\ \text{wt\% C}) \xrightarrow{\text{cool}} \gamma(0.17\ \text{wt\% C})$$
2. **Eutectic reaction** at **1147 deg C**:
   $$L(4.30\ \text{wt\% C}) \xrightarrow{\text{cool}} \gamma(2.14\ \text{wt\% C}) + \text{Fe}_3\text{C}(6.70\ \text{wt\% C})$$
   The lamellar eutectic product of austenite and cementite is **ledeburite**. Cast irons (above 2.14 wt% C) cross this line.
3. **Eutectoid reaction** at **727 deg C**:
   $$\gamma(0.76\ \text{wt\% C}) \xrightarrow{\text{cool}} \alpha(0.022\ \text{wt\% C}) + \text{Fe}_3\text{C}(6.70\ \text{wt\% C})$$
   The lamellar eutectoid product of alternating $\alpha$-ferrite and cementite plates is **pearlite**. Every plain-carbon steel (up to 2.14 wt% C) crosses this line on slow cooling.

![[4.4-04-steel-corner-fe-fe3c.png|600]]
*Fig. 5. The steel corner of the $\text{Fe-Fe}_3\text{C}$ diagram (0 to 2.5 wt% C), showing the lower critical line $A_1$ (727 deg C), the upper critical lines $A_3$ and $A_{cm}$, and the slow-cooled microstructures at room temperature. (Callister, Phase Diagrams)*

The letter **A** (*arrêt*, thermal arrest) names the critical lines:
- **$A_1$** (727 deg C; 723 deg C in older books): **lower critical temperature** ($\gamma \leftrightarrow \alpha + \text{Fe}_3\text{C}$).
- **$A_3$** (912 down to 727 deg C): **upper critical temperature** for hypoeutectoid steels ($\gamma \leftrightarrow \alpha + \gamma$).
- **$A_{cm}$** (727 up to 1147 deg C): **upper critical temperature** for hypereutectoid steels ($\gamma \leftrightarrow \gamma + \text{Fe}_3\text{C}$).
- **$A_2$** (768 deg C): Curie temperature of ferrite.

Finite heating/cooling rates shift arrests to $Ac$ (above equilibrium on heating) and $Ar$ (below on cooling). On heating, pearlite-to-austenite absorption causes a pause called **decalescence**; on cooling, pearlite latent heat release causes **recalescence**.

> [!tip] Quick fact
> - **Steel vs. cast iron:** 2.14 wt% C (2.0–2.1% in older texts). Steels lie below 2.14% C; cast irons lie from 2.14 to 6.70% C.
> - **Alloying elements:** Mn, Ni, Cr, Mo, W, Si all **lower** the eutectoid carbon content below 0.76 wt% C. Ti, Mo, Si, W raise $A_1$; Ni and Mn lower $A_1$.

### 4.3 Slow-cooled steels: hypoeutectoid, eutectoid and hypereutectoid

Slow furnace cooling from austenite produces three room-temperature structures:

1. **Eutectoid steel (0.76 wt% C):** 100% **pearlite** (alternating $\alpha$ and $\text{Fe}_3\text{C}$ lamellae). At 726 deg C between $\alpha$ (0.022) and $\text{Fe}_3\text{C}$ (6.70):
   $$W_\alpha = \frac{6.70 - 0.76}{6.70 - 0.022} = 0.889\ (88.9\ \%)\qquad W_{\text{Fe}_3\text{C}} = 0.111\ (11.1\ \%)$$
2. **Hypoeutectoid steel (0.022 to 0.76 wt% C):** **proeutectoid $\alpha$-ferrite** forms at austenite boundaries in $\alpha + \gamma$; at 727 deg C the remaining 0.76% C austenite becomes pearlite. Result: **proeutectoid ferrite + pearlite**.
3. **Hypereutectoid steel (0.76 to 2.14 wt% C):** **proeutectoid cementite** forms a brittle grain-boundary network below $A_{cm}$; at 727 deg C the remaining austenite becomes pearlite. Result: **pearlite + proeutectoid cementite**.

![[4.4-05-slow-cooled-microstructures.png|660]]
*Fig. 6. Schematic slow-cooled steels: hypoeutectoid (proeutectoid ferrite + pearlite), eutectoid (100% pearlite), and hypereutectoid (pearlite + grain-boundary cementite). (Callister, Phase Diagrams)*

Under nital etching (2% $\text{HNO}_3$ in alcohol), **ferrite looks light**, **pearlite looks like a fingerprint**, and thin **cementite lamellae look dark**, while massive cementite in white iron looks white.[^appearance]

> [!example] Worked Example 6. Hypoeutectoid steel (0.40 wt% C)
> **Problem.** An AISI 1040 steel (0.40 wt% C) is cooled slowly from 900 deg C to just below 727 deg C. Find (a) the mass fractions of total $\alpha$-ferrite and total cementite, and (b) the mass fractions of proeutectoid ferrite and pearlite. *(after Callister, Phase Diagrams)*
>
> **Basis.** $C_0 = 0.40$, $C_\alpha = 0.022$, $C_{\text{eutectoid}} = 0.76$, $C_{\text{Fe}_3\text{C}} = 6.70$ wt% C.
>
> **(a) Total phases (tie line $\alpha$ to $\text{Fe}_3\text{C}$ at 726 deg C):**
>
> $$W_\alpha = \frac{6.70 - 0.40}{6.70 - 0.022} = \frac{6.30}{6.678} = 0.943\ (94.3\ \%)$$
>
> $$W_{\text{Fe}_3\text{C}} = 1 - 0.943 = 0.057\ (5.7\ \%)$$
>
> **(b) Microconstituents (tie line $\alpha$ to $\gamma$ at 728 deg C):**
>
> $$W_{\alpha'} = \frac{0.76 - 0.40}{0.76 - 0.022} = \frac{0.36}{0.738} = 0.488\ (48.8\ \%)$$
>
> $$W_p = \frac{0.40 - 0.022}{0.76 - 0.022} = \frac{0.378}{0.738} = 0.512\ (51.2\ \%)$$
>
> **Check.** Ferrite inside the pearlite is $0.512 \times 0.889 = 0.455$; adding proeutectoid ferrite $0.488$ gives $0.943 = W_\alpha$.
>
> > [!success] Answer
> > Total ferrite 94.3%, total cementite 5.7%; proeutectoid ferrite 48.8%, pearlite 51.2%.

> [!example] Worked Example 7. Hypereutectoid steel (1.0 wt% C)
> **Problem.** A 1.0 wt% C plain-carbon steel is slow-cooled to just below 727 deg C. Find the mass fractions of total ferrite, total cementite, proeutectoid cementite, and pearlite. *(after Callister, Phase Diagrams)*
>
> **Basis.** $C_0 = 1.0$, $C_\alpha = 0.022$, $C_{\text{eutectoid}} = 0.76$, $C_{\text{Fe}_3\text{C}} = 6.70$ wt% C.
>
> **Total phases ($\alpha$ to $\text{Fe}_3\text{C}$):**
>
> $$W_\alpha = \frac{6.70 - 1.0}{6.70 - 0.022} = 0.854\ (85.4\ \%)\qquad W_{\text{Fe}_3\text{C}} = 0.146\ (14.6\ \%)$$
>
> **Microconstituents ($\gamma$ to $\text{Fe}_3\text{C}$ at 728 deg C):**
>
> $$W_{\text{Fe}_3\text{C}'} = \frac{1.0 - 0.76}{6.70 - 0.76} = \frac{0.24}{5.94} = 0.0404\ (4.04\ \%)$$
>
> $$W_p = \frac{6.70 - 1.0}{6.70 - 0.76} = \frac{5.70}{5.94} = 0.960\ (96.0\ \%)$$
>
> > [!success] Answer
> > Total ferrite 85.4%, total cementite 14.6%; proeutectoid cementite 4.04%, pearlite 96.0%. Even a small 4% grain-boundary cementite network makes unheat-treated hypereutectoid steel brittle.

> [!example] Worked Example 8. Finding carbon content from a micrograph
> **Problem.** (a) A slow-cooled hypoeutectoid steel shows 25% proeutectoid ferrite by mass (approximated from area fraction). Estimate its carbon content. (b) What carbon content gives 50% pearlite and 50% proeutectoid ferrite? *(board-style, Askeland, Phase Diagrams)*
>
> **Basis.** For a hypoeutectoid steel, $W_{\alpha'} = (0.76 - C_0)/(0.76 - 0.022)$.
>
> **(a)** $C_0 = 0.76 - 0.25(0.76 - 0.022) = 0.76 - 0.1845 = 0.576\ \text{wt\% C}$.
>
> **(b)** $W_p = 0.50 \implies C_0 = 0.022 + 0.50(0.76 - 0.022) = 0.391\ \text{wt\% C}$ (essentially AISI 1040).
>
> > [!success] Answer
> > (a) **0.58 wt% C**; (b) **0.39 wt% C**.

### 4.4 Cast irons on the $\text{Fe-Fe}_3\text{C}$ diagram

Alloys with **2.14 to 6.70 wt% C** (practically 2.5 to 4.5 wt% C) are **cast irons**. Because they cross the **1147 deg C** eutectic (4.30 wt% C), they melt at 1150 to 1300 deg C instead of 1500 deg C and cast easily.
- Hypoeutectic cast iron (2.14 to 4.30 wt% C) freezes primary $\gamma$ dendrites plus eutectic **ledeburite** ($\gamma + \text{Fe}_3\text{C}$); below 727 deg C the austenite transforms to pearlite and proeutectoid cementite.
- Hypereutectic cast iron (4.30 to 6.70 wt% C) freezes primary $\text{Fe}_3\text{C}$ plus ledeburite.

Fast cooling or low silicon (< 1 wt% Si) keeps all carbon as cementite and pearlite; this is hard, brittle **white cast iron**. Adding 1.5 to 3 wt% Si promotes graphite over cementite to yield **gray**, **ductile (nodular)**, or **compacted graphite** irons; annealing white iron produces **malleable cast iron** ([[D3D.5 Engineering Materials and Corrosion]]).

> [!example] Worked Example 9. Hypoeutectic cast iron at 1146 deg C
> **Problem.** A 3.0 wt% C white cast iron is cooled slowly to 1146 deg C (just below the eutectic). Find the fractions of primary austenite and ledeburite, and the fractions of austenite and cementite inside ledeburite itself. *(after Askeland, Phase Diagrams)*
>
> **Basis.** At 1148 deg C (just above eutectic), $\gamma$ is at 2.14 wt% C and eutectic liquid is at 4.30 wt% C.
>
> **Microconstituents:**
>
> $$W_{\gamma'} = \frac{4.30 - 3.0}{4.30 - 2.14} = \frac{1.30}{2.16} = 0.602\ (60.2\ \%)\qquad W_{\text{ledeburite}} = 1 - 0.602 = 0.398\ (39.8\ \%)$$
>
> **Inside ledeburite (at 4.30 wt% C between 2.14 and 6.70):**
>
> $$W_{\gamma,\text{eut}} = \frac{6.70 - 4.30}{6.70 - 2.14} = \frac{2.40}{4.56} = 0.526\ (52.6\ \%)\qquad W_{\text{Fe}_3\text{C,eut}} = 0.474\ (47.4\ \%)$$
>
> > [!success] Answer
> > 60.2% primary austenite and 39.8% ledeburite; ledeburite itself is 52.6% austenite and 47.4% cementite.

---

## 5. Nucleation, growth and the Avrami equation

A phase diagram tells you what is stable if you wait forever; **transformation kinetics** tells you how fast the new phase actually forms. Every diffusional transformation proceeds in two stages: **nucleation** (birth of tiny stable particles of the new phase) and **growth** (atoms diffusing across the interface to enlarge those particles).

### 5.1 Homogeneous and heterogeneous nucleation

When a liquid cools below its melting temperature $T_m$ by an **undercooling** $\Delta T = T_m - T$, forming a spherical solid embryo of radius $r$ changes the Gibbs free energy by two competing terms:

$$\Delta G(r) = \frac{4}{3}\pi r^3 \Delta G_v + 4\pi r^2 \gamma$$

Here $\Delta G_v$ is the volume free energy change (negative below $T_m$, approximately $\Delta G_v \approx -\Delta H_f \Delta T / T_m$), and $\gamma$ is the solid-liquid interfacial energy (always positive). At small $r$, the positive surface term ($r^2$) dominates; at large $r$, the negative volume term ($r^3$) wins. Setting $d(\Delta G)/dr = 0$ gives the **critical radius** $r^*$ and the **activation energy barrier** $\Delta G^*$:

$$r^* = -\frac{2\gamma}{\Delta G_v} = \frac{2\gamma T_m}{\Delta H_f \Delta T}\qquad \Delta G^* = \frac{16\pi \gamma^3}{3(\Delta G_v)^2} = \frac{16\pi \gamma^3 T_m^2}{3(\Delta H_f)^2 (\Delta T)^2}$$

An embryo smaller than $r^*$ shrinks and redissolves; a **nucleus** with $r \ge r^*$ lowers its free energy by growing. Notice the strong effect of undercooling: doubling $\Delta T$ halves $r^*$ and cuts the nucleation barrier $\Delta G^*$ to one-fourth!

In real metals, nucleation is almost always **heterogeneous** on mold walls, inclusions, or grain boundaries. Because the substrate supplies part of the interface, the wetting angle $\theta < 180^\circ$ lowers $\Delta G^*$ by orders of magnitude without changing $r^*$, so solidification begins at small undercooling.

![[4.4-12-nucleation-and-avrami.png|660]]
*Fig. 7. Left: free energy $\Delta G(r)$ of a spherical embryo showing surface energy ($+r^2$) against volume driving force ($-r^3$) to define $r^*$ and $\Delta G^*$. Right: sigmoidal Avrami curves $y = 1 - \exp(-kt^n)$ for $n = 1$ to $4$. (Callister, Transformations)*

> [!example] Worked Example 10. Homogeneous nucleation of copper
> **Problem.** Solid copper has $T_m = 1356\ \text{K}$, latent heat $\Delta H_f = 1.77 \times 10^9\ \text{J/m}^3$, interfacial energy $\gamma = 0.200\ \text{J/m}^2$, and lattice parameter $a = 0.3615\ \text{nm}$ (FCC, 4 atoms per unit cell). At the maximum homogeneous undercooling $\Delta T = 236\ \text{K}$ ($T = 1120\ \text{K}$), find $r^*$, $\Delta G^*$, the number of atoms in a critical nucleus, and $\Delta G^*/(k_B T)$. *(after Callister, Transformations)*
>
> **Basis.** $k_B = 1.3806 \times 10^{-23}\ \text{J/K}$.
>
> **Critical radius:**
>
> $$r^* = \frac{2(0.200)(1356)}{(1.77 \times 10^9)(236)} = 1.298 \times 10^{-9}\ \text{m} = 1.30\ \text{nm}$$
>
> **Activation barrier:**
>
> $$\Delta G^* = \frac{16\pi (0.200)^3 (1356)^2}{3(1.77 \times 10^9)^2 (236)^2} = 1.412 \times 10^{-18}\ \text{J}$$
>
> **Atoms in nucleus:** volume $V = \frac{4}{3}\pi (r^*)^3 = 9.17 \times 10^{-27}\ \text{m}^3$; atomic volume $V_{\text{atom}} = a^3/4 = (0.3615 \times 10^{-9})^3/4 = 1.181 \times 10^{-29}\ \text{m}^3$, so $N = V/V_{\text{atom}} \approx 776$ atoms.
>
> **Dimensionless barrier:** $\Delta G^*/(k_B T) = 1.412 \times 10^{-18} / (1.3806 \times 10^{-23} \times 1120) = 91.3$.
>
> > [!success] Answer
> > $r^* = 1.30\ \text{nm}$ (~776 atoms), $\Delta G^* = 1.41 \times 10^{-18}\ \text{J}$, $\Delta G^*/k_B T = 91.3$.

### 5.2 Growth and the Avrami equation

Once nuclei form, they grow by atomic diffusion and eventually impinge on one another. The fraction transformed $y$ ($0 \le y \le 1$) at constant temperature follows the **Avrami (Johnson-Mehl-Avrami-Kolmogorov) equation**:

$$y = 1 - \exp(-kt^n)$$

where $k$ is a temperature-dependent rate constant and $n$ is the **Avrami exponent** (typically 1 to 4, set by nucleation mode and growth dimensionality). The curve of $y$ against $t$ is **sigmoidal**: slow during incubation, fast during growth, and slow again as grains impinge. By convention, the overall **transformation rate** is the reciprocal of the half-time $t_{0.5}$ (time for $y = 0.5$):

$$\text{rate} = \frac{1}{t_{0.5}} = A\exp\left(-\frac{Q}{RT}\right)$$

Why do isothermal transformation curves have a **C-shape** with a **nose** (fastest rate at an intermediate temperature)? Just below $A_1$, diffusion $D$ is fast, but the undercooling $\Delta T$ is small, so nucleation is slow. At low temperatures, $\Delta T$ is huge, so nucleation is eager, but diffusion $D$ is sluggish. The fastest transformation occurs at the intermediate temperature where both nucleation and growth are moderately fast: the **nose** of the C-curve.

> [!example] Worked Example 11. Avrami kinetics and Arrhenius rate
> **Problem.** (a) An isothermal transformation has $n = 2.0$ and $t_{0.5} = 100\ \text{s}$. Find $k$, the fraction transformed at 50, 150 and 200 s, and $t_{0.90}$. (b) For another alloy, $t_{0.5} = 1000\ \text{s}$ at 500 deg C and $100\ \text{s}$ at 600 deg C. Find the activation energy $Q$ and $t_{0.5}$ at 550 deg C. *(board-style, Callister, Transformations)*
>
> **(a) Avrami:** at $y = 0.5$, $0.5 = \exp(-k \cdot 100^2)$, so
>
> $$k = \frac{-\ln(0.5)}{100^2} = 6.931 \times 10^{-5}\ \text{s}^{-2}$$
>
> At $t = 50\ \text{s}$: $y = 1 - \exp(-6.931 \times 10^{-5} \times 50^2) = 0.159$ (15.9%). At 150 s: $y = 0.790$ (79.0%). At 200 s: $y = 0.9375$ (93.8%). For $y = 0.90$:
>
> $$t_{0.90} = \left(\frac{-\ln(0.10)}{6.931 \times 10^{-5}}\right)^{1/2} = 182.3\ \text{s}$$
>
> **(b) Arrhenius rate:** $T_1 = 773.15\ \text{K}$, $T_2 = 873.15\ \text{K}$, $R = 8.314\ \text{J/(mol}\cdot\text{K)}$. Since rate $= 1/t_{0.5}$:
>
> $$Q = \frac{R\ln(t_{0.5,1}/t_{0.5,2})}{1/T_1 - 1/T_2} = \frac{8.314\ln(1000/100)}{1/773.15 - 1/873.15} = 129.2\ \text{kJ/mol}$$
>
> At $T_3 = 550\ \text{deg C} = 823.15\ \text{K}$:
>
> $$t_{0.5,3} = 1000 \exp\left[\frac{129234}{8.314}\left(\frac{1}{823.15} - \frac{1}{773.15}\right)\right] = 295\ \text{s}$$
>
> > [!success] Answer
> > (a) $k = 6.93 \times 10^{-5}\ \text{s}^{-2}$; $y = 15.9\%,\ 79.0\%,\ 93.8\%$; $t_{0.90} = 182\ \text{s}$. (b) $Q = 129\ \text{kJ/mol}$; $t_{0.5} = 295\ \text{s}$ at 550 deg C.

---

## 6. TTT and CCT diagrams and the austenite products

### 6.1 Reading the TTT diagram

An **Isothermal Transformation (IT) or Time-Temperature-Transformation (TTT) diagram** maps the time required for austenite to transform when it is austenitized, quenched almost instantaneously to a fixed subcritical temperature, and held there. Because time spans seconds to days, the horizontal axis is **logarithmic**.

![[4.4-07-ttt-eutectoid-steel.png|580]]
*Fig. 8. Schematic TTT diagram for a eutectoid plain-carbon steel (0.76 wt% C), showing $A_1$ (727 deg C), the nose (~540 deg C, ~1 s), the pearlite and bainite regions, and the athermal $M_s$ and $M_f$ lines. (Callister, Transformations)*

On the eutectoid TTT diagram, austenite is stable above $A_1 = 727\ \text{deg C}$ and unstable below it. To the left of the start curve is **unstable austenite**; between the start and finish curves, transformation is in progress; to the right of the finish curve, transformation is complete. The products depend on the holding temperature:

| Microconstituent | Formation temperature (eutectoid steel) | Mechanism & structure | Hardness & ductility |
|---|---|---|---|
| **Coarse pearlite** | Just below $A_1$ (650 to 727 deg C) | Diffusion-controlled; thick alternating $\alpha$ and $\text{Fe}_3\text{C}$ plates | Soft, ductile (~15–20 HRC) |
| **Fine pearlite** | Near the nose (~540 to 650 deg C) | Diffusion-controlled; thin, closely spaced $\alpha$ and $\text{Fe}_3\text{C}$ plates | Harder and stronger than coarse pearlite (~25–30 HRC) |
| **Upper bainite** | ~350 to 540 deg C | Diffusion + shear; feathery ferrite laths with $\text{Fe}_3\text{C}$ between laths | Harder than pearlite, moderate toughness |
| **Lower bainite** | ~220 to 350 deg C (about 400 to 800 deg F overall for bainite) | Diffusion + shear; acicular (needle-like) ferrite plates with fine $\text{Fe}_3\text{C}$ inside | Strong and tough (~40–55 HRC), rivaling tempered martensite |
| **Martensite** | Below $M_s$ (~220 deg C; 400 deg F or less) | **Diffusionless** shear; BCT supersaturated solid solution of C in $\alpha$-Fe | Hardest and most brittle (~64–65 HRC at 0.8% C) |

*(Callister, Transformations; Askeland, Heat Treatment)*

> [!warning] Trap: isothermal hold cannot cross finish lines vertically
> Once austenite transforms completely into pearlite or bainite (crossing the finish curve), further cooling to room temperature does **not** form martensite. Only **untransformed** austenite crossing $M_s$ becomes martensite.

### 6.2 Martensite: diffusionless shear transformation

Cooling austenite fast enough to miss the nose (~1 s in 1080 steel) gives carbon no time to diffuse into cementite. Instead, the lattice shears cooperatively by a **diffusionless** transformation into **martensite**, a **body-centered tetragonal (BCT)** **supersaturated solid solution of carbon in ferrite**.

Because the transformation is diffusionless:
1. Martensite forms **almost instantaneously** (at the speed of sound in the crystal).
2. Its fraction depends **only on temperature**, not on time (**athermal** transformation), between the **martensite start ($M_s$)** and finish (**$M_f$**) temperatures.
3. Trapped carbon atoms distort the BCC cell into BCT and block dislocation motion. Thus **martensite is the hardest and most brittle constituent of steel**, and its maximum hardness depends **solely on carbon content** (~65 HRC at 0.6–0.8% C).
4. Converting dense FCC austenite to BCT martensite causes a **volume expansion** (~4% in steel), which combines with thermal gradients to cause **distortion and quench cracking** unless tempered promptly or martempered.

Andrews' empirical equation estimates $M_s$ (in deg C) from weight-percent composition:

$$M_s\ (\text{deg C}) = 539 - 423(\%\text{C}) - 30.4(\%\text{Mn}) - 17.7(\%\text{Ni}) - 12.1(\%\text{Cr}) - 7.5(\%\text{Mo})$$

When $M_f$ lies below room temperature (common in high-carbon and high-alloy steels), some **retained austenite** remains untransformed at 25 deg C; subzero cooling (**cold treatment**, down to $-80$ deg C or liquid nitrogen) converts it to martensite for dimensional stability in gauges and bearings.

### 6.3 Continuous Cooling Transformation (CCT) diagrams

Industrial heat treatment rarely holds parts at constant temperature; parts cool continuously in air, oil, or water. On a **Continuous Cooling Transformation (CCT) diagram**, cooling takes place over a falling temperature range, which delays transformation. Compared to the TTT diagram of the same steel, the **CCT start and finish curves are shifted to longer times (right) and lower temperatures (down)**.

![[4.4-08-cct-cooling-paths.png|580]]
*Fig. 9. Schematic CCT diagram for a eutectoid steel showing four continuous cooling paths: furnace cool (full anneal $\to$ coarse pearlite), air cool (normalizing $\to$ fine pearlite), oil quench (mixed martensite + pearlite/bainite), and water quench (100% martensite). (Callister, Transformations)*

The **critical cooling rate** is the minimum cooling rate whose curve misses the CCT nose to produce 100% martensite. Alloying elements (Cr, Mo, Mn, Ni, B) slow carbon diffusion and shift the nose right, so martensite forms even in oil or air.

### 6.4 Tempered martensite and spheroidite

As-quenched martensite is too brittle for service; reheating it below $A_1$ (**tempering**) precipitates fine $\text{Fe}_3\text{C}$ particles inside a BCC $\alpha$-ferrite matrix to form **tempered martensite**. It keeps high strength while recovering ductility and toughness. (Older Philippine board reviewers use **troostite** for tempering at 200 to 375 deg C, and **sorbite** for 375 to 650 deg C.)

Heating pearlite, bainite, or martensite just below $A_1$ (about 700 deg C) for 15 to 25 hours causes the cementite plates or particles to coalesce into spheres inside a continuous ferrite matrix, driven by a reduction in interfacial area. This structure, **spheroidite**, is the **softest and most ductile** microstructure of a medium- or high-carbon steel, ideal for cold forming and machining.

---

## 7. Industrial heat treatment

### 7.1 Overview of temperature ranges

Every heat treatment of steel is defined by three variables: the **heating temperature** (relative to $A_1$, $A_3$, or $A_{cm}$), the **soaking time**, and the **cooling medium**.

![[4.4-11-heat-treatment-temperature-ranges.png|600]]
*Fig. 10. Standard industrial heat-treatment temperature bands plotted over the steel corner of the $\text{Fe-Fe}_3\text{C}$ diagram. Notice that hypereutectoid steels are normalized above $A_{cm}$ to dissolve grain-boundary cementite, but full-annealed and hardened from just above $A_1$ to retain fine undissolved carbides. (Callister, Transformations; ASM, Heat Treating)*

### 7.2 Annealing family and normalizing

**Annealing** is a general term for heating to a suitable temperature, holding (soaking), and cooling slowly to soften the metal, relieve internal stresses, refine grains, or improve machinability and cold workability.

| Process | Heating temperature | Cooling | Purpose and microstructure |
|---|---|---|---|
| **Full annealing** | $A_3 + 30\text{--}50\ \text{deg C}$ (hypo); $A_1 + 30\text{--}50\ \text{deg C}$ (hyper) | Very slow **furnace cool** | Maximum softness and machinability in low/medium-C steels; coarse pearlite + proeutectoid phase |
| **Normalizing** | $A_3$ or $A_{cm} + 55\text{--}85\ \text{deg C}$ (~100 deg F above critical) | **Still air** | Refines coarse grains (from forging/casting), homogenizes, dissolves $\text{Fe}_3\text{C}$ network; fine pearlite, stronger/harder than full anneal |
| **Process annealing** (recrystallization) | Subcritical, 550 to 650 deg C (below $A_1$) | Air or furnace | Removes cold-work strain hardening in low-C sheet/wire (< 0.25% C) by recrystallization ([[D3D.3 Mechanical Properties, Dislocations and Strengthening]]) |
| **Stress-relief annealing** | Subcritical, 540 to 650 deg C (1100–1300 deg F for steel; 450–550 deg F for cast iron) | Slow cool | Removes residual stresses from welding, machining, or casting without changing microstructure |
| **Spheroidizing** | Just below $A_1$ (~700 deg C) for 15–25 h | Furnace/air | Produces **spheroidite**; softens high-C steels (> 0.6% C) for machining or cold heading |
| **Homogenizing** | 1100 to 1200 deg C (just below solidus) | Slow | Eliminates dendritic **coring** / chemical segregation by diffusion |
| **Isothermal annealing** | Austenitize, then hold just below $A_1$ | Air after transform | Uniform soft pearlite in alloy steels faster than furnace cooling |

*(ASM, Heat Treating; Faires, Materials; Callister, Transformations)*

Other board-vocabulary annealing terms include **graphitizing** / **malleablizing** (decomposing combined $\text{Fe}_3\text{C}$ in white cast iron into free graphite / temper carbon), **black/box annealing** (heating sheet/wire in a sealed container to minimize oxidation), **bright annealing** (protective atmosphere to prevent discoloration), **blue annealing** (open-furnace sheet cooling leaving a blue oxide), **baking** (low-temperature heating to drive out entrained hydrogen/gases), and **patenting** (isothermal pearlite treatment of medium/high-C wire before drawing).

### 7.3 Hardening and quenching media

**Hardening** of steel consists of heating into the austenite range ($A_3 + 30\text{--}50\ \text{deg C}$ for hypoeutectoid, $A_1 + 30\text{--}50\ \text{deg C}$ for hypereutectoid) and **quenching** rapidly enough to form martensite. Plain-carbon steels require at least **0.35 to 0.40 wt% C** (for example, AISI 1040 or 1060) to respond usefully to quench hardening; low-carbon steels such as AISI 1020 do not harden appreciably by bulk quenching and must be case hardened.

![[4.4-15-quench-media-and-stages.png|660]]
*Fig. 11. Left: schematic cooling curves showing higher Grossman quench severity $H$ producing faster cooling (brine > water > oil > still air). Right: the three stages of a liquid quench (vapor blanket, nucleate boiling, liquid convection). (Askeland, Heat Treatment; ASM, Heat Treating)*

Quenching severity is ranked by the **Grossmann quench severity factor $H$**:
- **Brine ($H \approx 2.0$):** fastest; salt disrupts the vapor blanket immediately; highest distortion risk.
- **Water ($H \approx 1.0$ quiet, $1.5\text{--}2.0$ agitated):** standard fast quench for plain-carbon steels.
- **Oil ($H \approx 0.25\text{--}0.50$):** gentler quench for alloy steels and complex parts. An oil's **flash point** is the temperature where its vapor ignites momentarily without sustaining fire.
- **Still air ($H \approx 0.02$):** slowest; for high-alloy air-hardening tool steels (A2, D2).

A liquid quench has three stages: **(A) Vapor blanket** (slow cooling across an insulating steam film), **(B) Nucleate boiling** (fastest cooling via vapor bubbles), and **(C) Liquid cooling** (slow convection). Cooling slower than the critical rate gives incomplete hardening (**slack quenching**); high-hardenability tool steels are **preheated** before austenitizing to avoid thermal shock.

### 7.4 Interrupted quenching: martempering and austempering

Two **interrupted quenching** processes use molten salt or hot oil baths to prevent cracking:

![[4.4-09-martemper-austemper-paths.png|580]]
*Fig. 12. Martempering and austempering cooling paths on the TTT diagram. (Callister, Transformations; ASM, Heat Treating)*

- **Martempering (marquenching):** quench **just above $M_s$**, hold to equalize surface and core temperatures (before bainite starts), then air-cool through $M_s$. **It forms untempered martensite, so the part still requires tempering.**
- **Austempering:** quench to **250 to 400 deg C** (above $M_s$) and hold until **100% lower bainite** forms. **The part requires no subsequent tempering.**

> [!example] Worked Example 12. Martensite start temperature ($M_s$) and volume expansion
> **Problem.** (a) Using Andrews' equation, estimate $M_s$ for a plain-carbon 0.80 wt% C steel and for AISI 4340 (0.40 C, 0.70 Mn, 1.80 Ni, 0.80 Cr, 0.25 Mo). (b) Treating FCC and BCC iron with the same hard-sphere atomic radius $R$, find the volume-per-atom ratio $V_{\text{FCC}}/V_{\text{BCC}}$ to see why the FCC $\to$ BCT transformation expands. *(board-style, Askeland, Heat Treatment)*
>
> **(a) Andrews' equation:**
>
> For 0.80% C steel: $M_s = 539 - 423(0.80) = 539 - 338.4 = 200.6\ \text{deg C}$.
>
> For AISI 4340:
> $$M_s = 539 - 423(0.40) - 30.4(0.70) - 17.7(1.80) - 12.1(0.80) - 7.5(0.25) = 305.1\ \text{deg C}$$
>
> **(b) Atomic volume:** for BCC ($a = 4R/\sqrt{3}$, 2 atoms/cell), $V_{\text{BCC}} = (4/\sqrt{3})^3 R^3 / 2 = 6.158\,R^3$. For FCC ($a = 2\sqrt{2}R$, 4 atoms/cell), $V_{\text{FCC}} = (2\sqrt{2})^3 R^3 / 4 = 5.657\,R^3$. Thus $V_{\text{FCC}}/V_{\text{BCC}} = 0.919$, meaning transforming from close-packed FCC to BCC expands the lattice (about 4% volumetric expansion in real steel after accounting for thermal contraction and carbon distortion).
>
> > [!success] Answer
> > (a) $M_s \approx 201\ \text{deg C}$ (0.80% C) and $305\ \text{deg C}$ (4340). (b) $V_{\text{FCC}}/V_{\text{BCC}} = 0.919$; thus the lattice expands on quenching.

### 7.5 Tempering

**Tempering** (also called **drawing** or **strain drawing**) reheats quench-hardened martensitic steel below $A_1$ (typically 150 to 650 deg C) and cools at any rate. It **relieves internal quenching stresses and reduces brittleness** at the cost of some hardness.

![[4.4-13-hardness-carbon-and-tempering.png|660]]
*Fig. 13. Left: maximum as-quenched hardness depends on carbon content, not alloying elements. Right: hardness of quenched 0.80 wt% C steel falls steadily as tempering temperature rises; the shaded band (260–370 deg C) marks tempered-martensite embrittlement. (Callister, Transformations)*

Key tempering terms on the board:
- **Tempered-martensite embrittlement (500 deg F embrittlement):** loss of impact toughness when certain quenched steels are tempered between **260 and 370 deg C** (500 to 700 deg F); avoid this band.
- **Temper brittleness:** embrittlement when alloy steels (especially Cr-Ni-Mn) are held in or cooled slowly through **375 to 575 deg C**; prevented by adding ~0.25% Mo or quenching from the tempering temperature.
- **Snap temper:** a quick low-temperature temper (~150–200 deg C) applied immediately after quenching high-hardenability steels to prevent delayed cracking before full tempering.
- **Double tempering:** two complete tempering cycles at the same temperature (used for high-speed tool steels to temper fresh martensite formed from retained austenite during the first cool-down).

---

## 8. Hardenability and the Jominy end-quench test

Two properties are often confused on exams:
- **Maximum hardness** (100% martensite) depends **only on carbon content** (Fig. 13, left).
- **Hardenability** is the **depth** of hardening (ability to form martensite at slower cooling rates) and depends on **alloying elements** (Cr, Mo, Mn, Ni, B) and austenite grain size.

The standard measure is the **Jominy end-quench test** (ASTM A255). A cylindrical specimen **25.4 mm (1 in) in diameter and 100 mm (4 in) long** is austenitized, placed vertically in a fixture, and quenched on its **bottom face only** by a **24 deg C water jet** from a **12.5 mm orifice** at a **65 mm free height**. The quenched end cools fastest (~300 deg C/s); cooling rate drops continuously with distance along the bar. After grinding two opposite flats, Rockwell C hardness is measured at intervals from the quenched end and plotted as a **hardenability curve**.

![[4.4-10-jominy-test-and-curves.png|660]]
*Fig. 14. Left: Jominy end-quench apparatus. Right: typical Jominy curves for four 0.40 wt% C steels; all start near 56–58 HRC at the quenched end (same carbon), but alloyed 4340 stays hard deep into the bar while plain-carbon 1040 drops off within 5 mm. (Callister, Transformations)*

Notice that 1040, 8640, 4140, and 4340 all have ~0.40 wt% C, so they reach nearly the same hardness (~56–58 HRC) at 0 mm. However, 1040 drops below 40 HRC by 5 mm, whereas 4340 stays above 49 HRC even at 50 mm because its Ni, Cr, and Mo delay the pearlite nose. High ratios of surface area to mass also produce deeper hardening, and the **ruling section** (or **ideal critical diameter $D_I$**) is the largest bar diameter that hardens to 50% martensite at its center in an ideal quench ($H = \infty$).

---

## 9. Surface and case hardening

Gears, shafts, and cams need a **hard, wear-resistant case (55 to 65 HRC or 550 to 700 HB)** over a **tough core**.

### 9.1 Carburizing

**Carburizing** diffuses carbon into **low-carbon steel (0.10 to 0.25 wt% C)** at **900 to 950 deg C (1650 to 1750 deg F)** via **pack** (charcoal + $\text{BaCO}_3$), **gas** (controlled **carbon potential**), or **liquid** (molten salt) media. Because it only raises surface carbon to ~0.8–1.0 wt% C, **quenching and tempering are required** afterward. Surface carbon loss in oxidizing atmospheres is **decarburization**.

![[4.4-16-carburized-case-profile.png|560]]
*Fig. 15. Carburized carbon profile in 0.20 wt% C steel (Fick's second law); effective case depth (to 0.40 wt% C) scales as $\sqrt{t}$. (Callister, Diffusion; ASM, Heat Treating)*

### 9.2 Nitriding

**Nitriding** diffuses nitrogen into alloy steels containing Al, Cr, Mo, or V (**Nitralloy**, high-speed tool steels) using **ammonia gas ($\text{NH}_3$)** at **500 to 550 deg C (950 to 1050 deg F)**. Because it runs **below $A_1$**, **no quench is needed**, distortion is minimal, hardness reaches 65–70 HRC, and **endurance strength rises by 50% or more**. Nitrided tools are used for **light cuts** so the thin case does not chip.

### 9.3 Cyaniding, carbonitriding and calorizing

- **Cyaniding:** molten **NaCN** bath at ~**845 deg C (1550 deg F)** adding C and N, followed by **quenching**.
- **Carbonitriding:** gas atmosphere ($\text{CH}_4 + \text{NH}_3$) at **750 to 880 deg C**, followed by **quenching**.
- **Calorizing:** diffusing **aluminum** into steel for high-temperature oxidation resistance.

### 9.4 Flame and induction hardening

**Flame** and **induction hardening** use **medium-carbon steel (0.40 to 0.50 wt% C)**, heat only the outer layer above $A_3$, and **quench immediately**. Flame hardening uses an oxy-fuel torch; induction hardening uses a high-frequency AC coil where **skin depth** $\delta$ controls case depth:

$$\delta = \sqrt{\frac{\rho}{\pi f \mu_r \mu_0}}$$

Here $\rho$ is resistivity ($\Omega\cdot\text{m}$), $f$ is frequency (Hz), $\mu_r \approx 1$ above Curie, and $\mu_0 = 4\pi \times 10^{-7}\ \text{H/m}$. Higher frequency gives a shallower case, and for round bars of diameter $D$, required frequency scales as **$f \propto 1/D^2$**.

> [!example] Worked Example 13. Induction skin depth and Al-Cu equilibrium fraction
> **Problem.** (a) Hot nonmagnetic steel ($\mu_r = 1$) has resistivity $\rho = 1.0 \times 10^{-6}\ \Omega\cdot\text{m}$ at 900 deg C. Find the skin depth $\delta$ at 10 kHz and 1 kHz, and the frequency multiplier needed to halve $\delta$. (b) In an Al-4.0 wt% Cu alloy at 25 deg C (where $\alpha$ solubility is ~0 wt% Cu and $\theta\ (\text{CuAl}_2)$ is 54.1 wt% Cu), find the equilibrium mass fraction of $\theta$. *(board-style, ASM, Heat Treating; Callister, Transformations)*
>
> **(a) Skin depth:**
>
> $$\delta_{10\text{kHz}} = \sqrt{\frac{1.0 \times 10^{-6}}{\pi (10^4)(1)(4\pi \times 10^{-7})}} = 5.03 \times 10^{-3}\ \text{m} = 5.03\ \text{mm}$$
>
> At 1 kHz: $\delta_{1\text{kHz}} = 15.9\ \text{mm}$. To halve $\delta$, since $\delta \propto f^{-1/2}$, frequency must increase by $(1/0.5)^2 = 4\times$.
>
> **(b) Equilibrium $\theta$ fraction:** by the lever rule at 25 deg C,
>
> $$W_\theta = \frac{4.0 - 0}{54.1 - 0} = 0.0739\ (7.39\ \%)$$
>
> > [!success] Answer
> > (a) $\delta = 5.03\ \text{mm}$ at 10 kHz and $15.9\ \text{mm}$ at 1 kHz; $4\times$ frequency halves depth. (b) $W_\theta = 7.39\ \%$.

---

## 10. Precipitation (age) hardening and maraging

### 10.1 Precipitation (age) hardening

Nonferrous alloys such as **Duralumin (Al-4 wt% Cu, 2024)**, 6061 and 7075 aluminum, Cu-Be, and precipitation-hardening (PH) stainless steels cannot form martensite by carbon trapping. Instead, they are strengthened by **precipitation hardening (age hardening)**. The essential requirement on the phase diagram is a **solvus line showing decreasing solid solubility with decreasing temperature** (Fig. 16, left).

![[4.4-14-precipitation-hardening.png|660]]
*Fig. 16. Left: Al-rich end of the Al-Cu diagram showing the decreasing solvus below 548 deg C (5.65 wt% Cu max). Right: aging curves at 130, 190 and 260 deg C; higher temperature peaks sooner at a lower peak hardness, then overages. (Callister, Transformations)*

The process has three steps:
1. **Solution heat treatment:** heat into the single-phase $\alpha$ field (500–540 deg C for Al-4% Cu) until all $\theta$ ($\text{CuAl}_2$) dissolves.
2. **Rapid quenching:** quench to room temperature to trap a soft, **supersaturated solid solution ($\alpha_{ss}$)**.
3. **Aging:** hold at room temperature (**natural aging**) or at an elevated temperature such as 130–190 deg C (**artificial aging**) so coherent nanoscale precipitates (GP zones $\to \theta'' \to \theta'$) nucleate and impede dislocations.

Holding too long or too hot coarsens precipitates into incoherent equilibrium $\theta$ ($\text{CuAl}_2$) and lowers strength (**overaging**).

### 10.2 Maraging steels

**Maraging** is a **precipitation-hardening treatment** for ultra-low-carbon (< 0.03% C) high-nickel iron alloys (typically 18% Ni with Co, Mo, Ti). Quenching forms a soft, tough, **essentially carbon-free lath martensite** that machines easily; subsequent **aging** at ~480 deg C precipitates intermetallics ($\text{Ni}_3\text{Ti}$, $\text{Ni}_3\text{Mo}$) and raises yield strength above 1800 MPa with minimal distortion.

---

## Self-checks

> [!question]- 1. Why does a eutectic alloy freeze at one constant temperature while a solid-solution alloy freezes over a range?
> By $P + F = C + 1$ ($C = 2$), a two-phase field ($L + \alpha$, $P = 2$) has $F = 1$: temperature and phase compositions vary together. At the eutectic ($L + \alpha + \beta$, $P = 3$), $F = 0$, so temperature stays constant until freezing finishes.

> [!question]- 2. Find the mass fractions of proeutectoid ferrite, pearlite, total ferrite, and cementite in a slow-cooled 0.50 wt% C steel.
> - Proeutectoid ferrite: $(0.76 - 0.50)/(0.76 - 0.022) = 35.2\\%$; pearlite: $64.8\\%$.
> - Total ferrite: $(6.70 - 0.50)/(6.70 - 0.022) = 92.8\\%$; total cementite: $7.2\\%$.

> [!question]- 3. Why does the TTT diagram have a C-shape, and how does the CCT diagram differ?
> Near $A_1$, diffusion is fast but $\Delta T$ is small (slow nucleation). At low $T$, $\Delta T$ is large but diffusion is slow. The rate peaks at the nose (~540 deg C for 1080 steel). On a CCT diagram, continuous cooling shifts the curves right (longer times) and down (lower temperatures).

> [!question]- 4. Compare martempering and austempering.
> Martempering holds just above $M_s$ to equalize temperature, then air-cools through $M_s$ to form **martensite** (tempering required). Austempering holds at 250–400 deg C until **100% lower bainite** forms (no tempering required).

> [!question]- 5. Why is the bank key "maximum hardenability depends on carbon content" misleading?
> **Maximum hardness** (100% martensite) depends on **carbon content**. **Hardenability** (depth of hardening) depends on **alloying elements** (Cr, Mo, Mn, Ni, B) and austenite grain size.

> [!question]- 6. Which case-hardening process needs no quench and boosts endurance strength by 50% or more?
> **Nitriding**: heating alloy steels (e.g., Nitralloy) in **ammonia gas** at **500 to 550 deg C** (below $A_1$). Hard nitrides form directly without quenching.

> [!question]- 7. What phase-diagram feature is required for precipitation hardening, and what is overaging?
> A **solvus line with decreasing solubility as temperature falls** (e.g., Al-Cu). **Overaging** occurs when precipitates coarsen into equilibrium $\theta$ ($\text{CuAl}_2$) and strength drops.

---

## Board-Exam Solving Guide (Under 3 Minutes)

**Calculation Patterns (Patterns 1 to 6)**

**Pattern 1. Lever rule on any two-phase field**
- **Spot it:** "mass fraction of liquid/alpha/beta", temperature and overall composition $C_0$ given.
- **3-Minute Steps:**
  1. Read tie-line ends $C_a$ (left) and $C_b$ (right) at the given temperature.
  2. Fraction of left phase $= (C_b - C_0)/(C_b - C_a)$; fraction of right phase $= (C_0 - C_a)/(C_b - C_a)$.
  3. If volume fraction is asked, compute $\rho_\alpha, \rho_\beta$ from wt%, then $V_\alpha = (W_\alpha/\rho_\alpha) / (W_\alpha/\rho_\alpha + W_\beta/\rho_\beta)$.
- **Trap:** using the near arm instead of the opposite arm. Check that the two fractions sum to 1.

**Pattern 2. Steel phases vs. microconstituents (just below 727 deg C)**
- **Spot it:** "proeutectoid ferrite/cementite", "pearlite", "total ferrite/cementite", steel carbon $C_0$ given.
- **3-Minute Steps:**
  1. Total $\alpha$ and $\text{Fe}_3\text{C}$ always use the **full tie line** ($0.022$ to $6.70$): $W_\alpha = (6.70 - C_0)/(6.70 - 0.022)$.
  2. Microconstituents use the **sub-tie line** ending at $0.76$:
     - Hypoeutectoid ($C_0 < 0.76$): $W_{\alpha'} = (0.76 - C_0)/(0.76 - 0.022)$, $W_p = 1 - W_{\alpha'}$.
     - Hypereutectoid ($C_0 > 0.76$): $W_{\text{Fe}_3\text{C}'} = (C_0 - 0.76)/(6.70 - 0.76)$, $W_p = 1 - W_{\text{Fe}_3\text{C}'}$.
- **Sanity check:** pearlite itself is 88.9% ferrite and 11.1% cementite.

**Pattern 3. Carbon content from a micrograph**
- **Spot it:** "microstructure shows X% proeutectoid ferrite (or pearlite), find wt% C".
- **3-Minute Steps:** invert the hypoeutectoid lever rule: $C_0 = 0.76 - W_{\alpha'}(0.76 - 0.022) = 0.022 + W_p(0.76 - 0.022)$.

**Pattern 4. Avrami kinetics and Arrhenius rate**
- **Spot it:** "$y = 1 - \exp(-kt^n)$", "$t_{0.5}$", "activation energy $Q$ from transformation times".
- **3-Minute Steps:**
  1. Find $k = -\ln(1 - y)/t^n$; solve $t = (-\ln(1 - y)/k)^{1/n}$.
  2. For two temperatures $T_1, T_2$ (in **K**), use $Q = R\ln(t_{0.5,1}/t_{0.5,2})/(1/T_1 - 1/T_2)$.

**Pattern 5. Andrews $M_s$ and induction skin depth**
- **Spot it:** "martensite start temperature" with alloy wt%, or "induction hardening frequency / depth".
- **3-Minute Steps:**
  1. $M_s = 539 - 423\text{C} - 30.4\text{Mn} - 17.7\text{Ni} - 12.1\text{Cr} - 7.5\text{Mo}$ (deg C).
  2. Skin depth $\delta = \sqrt{\rho/(\pi f \mu_r \mu_0)}$; halving $\delta$ needs $4\times$ frequency ($f \propto 1/D^2$).

**Pattern 6. Recognition of board terms (the bulk of the bank)**

| The question describes | The answer is |
|---|---|
| Ability of a substance to exist in more than one lattice form | **allotropy** (or polymorphism) |
| BCC iron below 912 deg C, softest constituent (~50 HB) | **$\alpha$-ferrite** (ferromagnetic below 768 deg C) |
| FCC iron, 912 to 1394 deg C, nonmagnetic, max 2.14% C | **$\gamma$-austenite** |
| Hard, brittle compound $\text{Fe}_3\text{C}$ (6.70% C) | **cementite** |
| Eutectoid lamellar mixture of ferrite and cementite (0.76–0.8% C) | **pearlite** (fingerprint under microscope) |
| Eutectic mixture of austenite and cementite (4.30% C, 1147 deg C) | **ledeburite** |
| Supersaturated solid solution of C in ferrite (BCT); hardest constituent | **martensite** (quenched to $\le 400$ deg F / $M_s$) |
| Austenite transformed at 400 to 800 deg F (220–400 deg C) | **bainite** (product of **austempering**) |
| Interrupted quench: hold just above $M_s$, equalize, cool through $M_s$ | **martempering** (follow with tempering) |
| Slow furnace cool from above $A_3$/$A_1$ to soften and improve machinability | **full annealing** |
| Cool in still air from ~100 deg F ($55\text{--}85$ deg C) above $A_3$/$A_{cm}$ | **normalizing** |
| Subcritical anneal (1100–1300 deg F / 540–650 deg C) to remove internal stress | **stress relieving** (or **process annealing** for cold work) |
| Long hold just below $A_1$ to make globular carbides for machinability | **spheroidizing** (makes **spheroidite**) |
| Reheating hardened steel below $A_1$ to reduce brittleness (**strain drawing**) | **tempering** |
| Depth of hardened zone induced by quenching | **hardenability** (tested by **Jominy end-quench**) |
| Steel carbon range that responds readily to bulk quench hardening | **0.35 to 0.40% C** (e.g., SAE 1040, 1060; not 1020) |
| Diffusing carbon into low-C steel at 900–950 deg C (1650–1750 deg F) + quench | **carburizing** (case 55–60 HRC / 550–700 HB) |
| Heating alloy steel in **ammonia gas** at 500–550 deg C (950 deg F), **no quench** | **nitriding** (+50% endurance strength; light-cut tools) |
| Molten **NaCN** bath (~1550 deg F) adding C and N + quench | **cyaniding** (gas version: **carbonitriding**) |
| Selective surface heating by torch or coil + rapid quench | **flame hardening** / **induction hardening** ($f \propto 1/D^2$) |
| Solution treat, quench, age (requires decreasing solvus); e.g., **Duralumin** | **precipitation (age) hardening** (intermetallics in C-free martensite: **maraging**) |

---

## Appendix A. Formula sheet

| Quantity | Relation | Notes and units |
|---|---|---|
| Condensed Gibbs phase rule | $P + F = C + 1$ | Constant pressure ($N=1$); full rule $P + F = C + N$ |
| Lever rule (mass fraction) | $W_L = \dfrac{C_\alpha - C_0}{C_\alpha - C_L}$, $W_\alpha = \dfrac{C_0 - C_L}{C_\alpha - C_L}$ | Opposite arm over full tie-line length |
| Volume fraction | $V_\alpha = \dfrac{W_\alpha/\rho_\alpha}{W_\alpha/\rho_\alpha + W_\beta/\rho_\beta}$ | $\rho$ in g/cm$^3$ |
| Critical nucleus radius | $r^* = \dfrac{2\gamma T_m}{\Delta H_f \Delta T}$ | $\Delta T = T_m - T$ (undercooling, K); $\gamma$ J/m$^2$; $\Delta H_f$ J/m$^3$ |
| Nucleation barrier | $\Delta G^* = \dfrac{16\pi \gamma^3 T_m^2}{3(\Delta H_f)^2 (\Delta T)^2}$ | Homogeneous spherical nucleus |
| Avrami equation | $y = 1 - \exp(-kt^n)$ | $y$ fraction transformed; $n$ Avrami exponent |
| Transformation rate | $\text{rate} = \dfrac{1}{t_{0.5}} = A\exp\left(-\dfrac{Q}{RT}\right)$ | $T$ in K; $R = 8.314\ \text{J/(mol}\cdot\text{K)}$ |
| Andrews $M_s$ estimate | $M_s = 539 - 423\text{C} - 30.4\text{Mn} - 17.7\text{Ni} - 12.1\text{Cr} - 7.5\text{Mo}$ | $M_s$ in deg C; compositions in wt% |
| Induction skin depth | $\delta = \sqrt{\dfrac{\rho}{\pi f \mu_r \mu_0}}$ | $\mu_0 = 4\pi \times 10^{-7}\ \text{H/m}$; $f \propto 1/D^2$ |

---

## Appendix B. Board traps

1. **Opposite arm on the lever rule.** A phase's fraction equals the **far** arm divided by the full tie-line length.
2. **Phase vs. microconstituent.** Total $\alpha$-ferrite (using $0.022$ to $6.70$) includes both proeutectoid ferrite and the ferrite inside pearlite; proeutectoid ferrite (using $0.022$ to $0.76$) excludes pearlite.
3. **Hardness vs. hardenability.** Maximum as-quenched hardness depends on **carbon content**; hardenability (depth of hardening) depends on **alloying elements** and grain size. Two legacy bank items (`MD Elements & MCQ #891`, `MDSP IBONG #493`) ask for "maximum hardenability" and key "carbon content" by conflating the two terms.
4. **Martempering vs. austempering.** Martempering forms **martensite** (needs tempering); austempering forms **bainite** (no tempering needed).
5. **Carburizing vs. nitriding.** Carburizing runs in austenite (900–950 deg C) and **requires quenching**; nitriding runs below $A_1$ (500–550 deg C) in ammonia gas and **needs no quench**.
6. **Normalizing vs. annealing in hypereutectoid steel.** Normalizing heats above $A_{cm}$ to dissolve the brittle grain-boundary cementite network; full annealing and hardening heat only above $A_1$ ($A_1 + 30\text{--}50$ deg C) to avoid grain coarsening.
7. **Curie temperature ($A_2 = 768$ deg C).** Ferromagnetic $\to$ paramagnetic transition of $\alpha$-ferrite; the BCC crystal lattice does not change.
8. **Celsius in Arrhenius.** Always convert temperatures to kelvin in $Q$ and $t_{0.5}$ calculations.

---

## Appendix C. Source index

The pack was written from standard materials-science textbooks, cited by chapter title. Page numbers were not checked in the cloud and none is given.

| Source | Part used | Section |
|---|---|---|
| Callister and Rethwisch, Phase Diagrams | Gibbs rule, Cu-Ni, Pb-Sn, lever rule, coring, invariant reactions, $\text{Fe-Fe}_3\text{C}$ | 1 to 4 |
| Callister and Rethwisch, Phase Transformations in Metals | nucleation, Avrami, TTT/CCT, pearlite/bainite/martensite, Jominy, precipitation hardening | 5 to 8, 10 |
| Askeland, Phase Diagrams; Heat Treatment of Steels and Cast Irons | invariant reactions, cast irons, $M_s$, quench severity | 3, 4, 6, 7 |
| Smith and Hashemi, Equilibrium Phase Diagrams; Solid-State Heat Treatment | lever rule, critical temperatures, annealing types | 2, 4, 7 |
| Faires, Design of Machine Elements, materials chapter | Philippine-board heat-treatment definitions and deg F ranges | 4, 7, 9 |
| ASM Handbook, Volume 4, Heat Treating | process temperatures, quench stages, induction hardening | 7, 9 |

[^fe-c-coords]: Different textbook editions print slightly different $\text{Fe-Fe}_3\text{C}$ coordinates: $A_1$ is 727 deg C in Callister and Askeland (723 deg C / 1333 deg F in older Faires and reviewer banks); the eutectoid is 0.76 wt% C in Callister (0.77 or 0.80 wt% C in older texts); maximum carbon in austenite is 2.14 wt% C (2.0 or 2.11 wt% C in older texts); $A_3$ starts at 912 deg C (910 deg C in older banks). Calculations in this pack use Callister's 0.022, 0.76, 2.14, 4.30, 6.70 wt% C and 727, 912, 1147, 1394, 1493, 1538 deg C.

[^appearance]: Under standard nital etching and optical microscopy, proeutectoid ferrite appears **light** (white), pearlite appears as alternating light and **dark** lamellae ("fingerprint"), and massive cementite in white cast iron appears **white**.
