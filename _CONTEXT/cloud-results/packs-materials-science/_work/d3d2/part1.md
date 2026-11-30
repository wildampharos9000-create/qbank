---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Materials Science and Engineering
topic: "Material properties & testing"
subtopic:
  - Crystal imperfections
  - Microstructure and grain size
  - Diffusion in solids
concepts:
  - Vacancies, self-interstitials, equilibrium vacancy concentration
  - Substitutional and interstitial solid solutions, Hume-Rothery rules
  - Weight percent and atom percent
  - Schottky and Frenkel defects in ionic solids
  - Edge, screw and mixed dislocations, Burgers vector, dislocation density
  - Grain boundaries, twin boundaries, stacking faults, surfaces, bulk defects
  - Optical, scanning electron and transmission electron microscopy, etching
  - ASTM grain size number, N = 2^(n-1)
  - Vacancy and interstitial diffusion mechanisms
  - Fick's first law, steady-state diffusion
  - Fick's second law, error-function solution, carburizing
  - Arrhenius dependence of the diffusion coefficient, D0 and Qd
  - Case hardening by diffusion, carburizing, nitriding, cyaniding, calorizing, decarburization, homogenizing
sources:
  - "Callister and Rethwisch, Materials Science and Engineering: An Introduction, chapters on Imperfections in Solids and on Diffusion (chapter numbers differ between editions)"
  - "Askeland, The Science and Engineering of Materials, chapters on Imperfections in Atomic and Ionic Arrangements and on Atom and Ion Movements in Materials"
  - "Smith and Hashemi, Foundations of Materials Science and Engineering, chapters on Solidification and Solid-State Diffusion and on Crystalline Imperfections"
  - "Faires, Design of Machine Elements, materials chapter (case hardening definitions)"
status: unread
board-subject: MD
tags:
  - materials-science
  - crystal-defects
  - dislocations
  - grain-size
  - diffusion
  - fick
  - carburizing
semester: 3rd Year - 2nd Semester
---

# Imperfections and Diffusion in Solids

> [!abstract] Overview
> - **Section 1:** why real crystals are never perfect, and why the defects, not the ideal lattice, set strength, conductivity and heat-treatment behavior.
> - **Section 2:** point defects: vacancies, self-interstitials, equilibrium vacancy concentration, impurities, substitutional and interstitial solid solutions, the Hume-Rothery rules, ionic defects, and the conversion between weight percent and atom percent.
> - **Section 3:** line defects: edge, screw and mixed dislocations, the Burgers vector and circuit, dislocation density and energy.
> - **Section 4:** interfacial and bulk defects: surfaces, grain boundaries, twin boundaries, stacking faults, voids, cracks, inclusions and precipitates.
> - **Section 5:** microscopy and grain size: optical, scanning and transmission electron microscopes, etching, and the ASTM grain size number.
> - **Sections 6 to 8:** diffusion: mechanisms, steady-state flux (Fick's first law), non-steady-state profiles (Fick's second law and the error function), and the Arrhenius temperature dependence of the diffusion coefficient.
> - **Section 9:** industrial diffusion treatments: carburizing, nitriding, cyaniding, carbonitriding, calorizing, decarburization and homogenizing.
> - **Worked examples:** eleven worked examples (vacancies, composition conversion, solid-solubility screening, Burgers vector and line energy, dislocation length, grain size, steady-state flux, carburizing time, Arrhenius constants, equivalent heat treatments, case depth), every number recomputed in Python.

**Sources.** Callister and Rethwisch, *Materials Science and Engineering: An Introduction*, chapters on imperfections in solids and on diffusion, cited *(Callister, Imperfections)* and *(Callister, Diffusion)*. Askeland, *The Science and Engineering of Materials*, cited *(Askeland, Imperfections)* and *(Askeland, Atom Movements)*. Smith and Hashemi, *Foundations of Materials Science and Engineering*, cited *(Smith and Hashemi)* by chapter title. Faires, *Design of Machine Elements*, materials chapter, cited *(Faires, Materials)* for case-hardening definitions. Chapter numbers and page numbers vary with the edition and are not given. Worked examples are board-style problems built on the relations of the section they sit in; data tables are the commonly printed textbook values and differ in the third digit between editions.

**How to read this pack.** Sections 1 to 5 are description: what each defect is, how it looks, what it does to properties, and how it is seen. Section 5 ends with the one grain-size calculation the board asks. Sections 6 to 9 are calculation: flux, profile, temperature dependence, and heat treatment times. Every diffusion problem reduces to one of four forms: **Fick's first law** (constant flux), **the error-function profile** (case depth or time), **the two-temperature Arrhenius pair** (find $Q_d$ and $D_0$ or $D$ at a new temperature), and **equal $Dt$** (convert one heat treatment into another). The next pack, [[D3D.3 Mechanical Properties, Dislocations and Strengthening]], uses the dislocation picture of Section 3 for slip and strengthening; the iron-carbon system in which carburizing takes place is in [[D3D.4 Phase Diagrams, Phase Transformations and Heat Treatment]].

**Assumed background.** Atomic bonding, crystal structures, atomic packing and Miller indices ([[D3D.1 Atomic Structure, Bonding and Crystallography]]); atomic mass, moles and Avogadro's number ([[M1C.0 Course Overview]]); the shear-stress idea used for slip ([[D3B.2 Stress, Strain and Mechanical Properties]]).

---

## 1. Why imperfections matter

A **perfect crystal** has every atom on its proper lattice site, with no foreign atoms, from one surface to the other. No real solid is like this. Even the purest metal made contains a number of defects that is fixed by thermodynamics and cannot be reduced to zero, and every engineering metal is purposely alloyed and deformed, which adds more *(Callister, Imperfections)*.

> [!info] Crystalline imperfection
> A **crystalline imperfection** (defect) is a departure from the regular periodic arrangement of atoms in a crystal. Imperfections are classified by their geometry:
>
> | Class | Dimension | Examples |
> |---|---|---|
> | Point defects | 0 | vacancy, self-interstitial, impurity atom (substitutional or interstitial) |
> | Line defects | 1 | dislocations (edge, screw, mixed) |
> | Interfacial (planar) defects | 2 | external surface, grain boundary, twin boundary, stacking fault, phase boundary |
> | Bulk (volume) defects | 3 | voids (pores), cracks, inclusions, precipitates |
>
> *(Callister, Imperfections; Askeland, Imperfections)*

Three facts explain why the subject matters to a mechanical engineer.

1. **Strength is a defect property.** The theoretical shear strength of a perfect metal crystal is roughly one-tenth to one-thirtieth of the shear modulus. The measured yield strength of a pure annealed metal is about a thousand times lower than the shear modulus, because plastic flow occurs by the motion of dislocations, not by the shearing of whole planes. Every strengthening method treated in [[D3D.3 Mechanical Properties, Dislocations and Strengthening]] works by obstructing dislocation motion with other defects: solute atoms, grain boundaries, precipitates, other dislocations.
2. **Heat treatment is controlled diffusion.** Carburizing, nitriding, homogenizing, annealing, precipitation hardening and sintering all rely on atoms moving through a solid. Such motion is possible because defects exist, and its rate follows the temperature law of Section 8.
3. **Terms are board items.** The question "the imperfection in the crystal structure of a metal is known as" has the answer *dislocation*; "an individual crystal in a metal" is a *grain*. Recognition of these terms is as important as the equations.

> [!tip] Quick fact
> - Point defect: 0-dimensional, one or two atom sites. Line defect (dislocation): 1-dimensional. Grain boundary, twin boundary, surface: 2-dimensional. Pore, crack, inclusion: 3-dimensional.
> - The word **dislocation** alone, as a board answer, means the line defect that carries plastic slip.
> - A **grain** is one single crystal inside a polycrystalline metal; the boundary between grains is a **grain boundary**.

---

## 2. Point defects

### 2.1 Vacancies and self-interstitials

> [!info] Vacancy
> A **vacancy** is a lattice site from which an atom is missing.
>
> Every crystalline solid above absolute zero contains vacancies. They are made when atoms near the surface or a grain boundary gain enough thermal energy to leave their sites and the lattice closes up behind them; they are also made during plastic deformation and by rapid cooling from a high temperature.
>
> Symbol: $N_v$, number of vacancies per unit volume. Units: m$^{-3}$ (or cm$^{-3}$).
>
> *(Callister, Imperfections)*

> [!info] Self-interstitial
> A **self-interstitial** is an atom of the crystal itself that sits in a position between normal lattice sites.
>
> In metals the interstitial space is small compared with the atom, so the lattice is strongly distorted around a self-interstitial. Its formation energy is several times that of a vacancy (in copper a few electron-volts against 0.9 eV), so the equilibrium concentration of self-interstitials is negligible compared with that of vacancies *(Callister, Imperfections)*.

![[4.2-01-point-defects.png|480]]
*Fig. 1. Point defects in a close-packed plane: a vacancy (the neighbours relax toward it), a larger substitutional atom (the neighbours move away), an interstitial impurity (small atom in a hole) and a self-interstitial (host atom squeezed between sites, strong distortion). Schematic. (Callister, Imperfections)*

**Equilibrium concentration of vacancies.** Creating a vacancy costs an energy $Q_v$ (the energy to break the bonds and move the atom), but it raises the entropy of the crystal because the vacancy can occupy any of the $N$ lattice sites. The balance gives an exponential law:

$$N_v = N\exp\left(-\frac{Q_v}{kT}\right)$$

where $N$ is the number of atomic sites per unit volume, $Q_v$ is the energy for vacancy formation (J/atom or eV/atom), $T$ is the absolute temperature (K), and $k$ is Boltzmann's constant. For a mole-based activation energy use $R=8.314$ J/(mol$\cdot$K) with $Q_v$ in J/mol.

$$k = 1.38\times10^{-23}\ \text{J/(atom}\cdot\text{K)} = 8.62\times10^{-5}\ \text{eV/(atom}\cdot\text{K)}$$

The number of sites follows from the density $\rho$ and atomic weight $A$:

$$N = \frac{N_A\,\rho}{A}$$

with $N_A = 6.022\times10^{23}$ atoms/mol. Because the temperature is in the exponent, the vacancy fraction rises steeply with $T$.

![[4.2-02-vacancy-concentration.png|620]]
*Fig. 2. Vacancy fraction of copper from $N_v/N=\exp(-Q_v/kT)$ with $Q_v=0.90$ eV. (a) On linear temperature, (b) as an Arrhenius plot. Computed.*

> [!tip] Quick fact
> - Near the melting point a metal holds about **one vacancy per 10$^4$ sites** (copper at 1000 deg C: 2.7 in 10$^4$).
> - Raising $T$ from 500 to 1000 deg C raises the copper vacancy fraction about 200 times (Example 1).
> - A vacancy is the **point defect that makes substitutional diffusion possible** (Section 6).

> [!example] Worked Example 1. Vacancies in copper at 1000 deg C (board-style, relation of Callister, Imperfections)
> Calculate the equilibrium number of vacancies per cubic metre in copper at 1000 deg C. The energy for vacancy formation is 0.90 eV/atom, the atomic weight is 63.5 g/mol, and the density at 1000 deg C is 8.4 g/cm$^3$. Then compare with 500 deg C.
>
> **Basis.** Copper at 1000 deg C: $T = 1273$ K; $k = 8.62\times10^{-5}$ eV/K.
>
> **Step 1. Number of atom sites per volume.**
>
> $N=\dfrac{N_A\rho}{A}=\dfrac{(6.022\times10^{23}\ \text{atoms/mol})(8.4\ \text{g/cm}^3)}{63.5\ \text{g/mol}}$
>
> $N=7.97\times10^{22}\ \text{atoms/cm}^3=7.97\times10^{28}\ \text{m}^{-3}$
>
> **Step 2. Vacancy fraction.**
>
> $\dfrac{N_v}{N}=\exp\left[-\dfrac{0.90\ \text{eV}}{(8.62\times10^{-5}\ \text{eV/K})(1273\ \text{K})}\right]=\exp(-8.20)=2.73\times10^{-4}$
>
> **Step 3. Number of vacancies.**
>
> $N_v=(7.97\times10^{28}\ \text{m}^{-3})(2.73\times10^{-4})=2.18\times10^{25}\ \text{m}^{-3}$
>
> **Step 4. Comparison with 500 deg C ($T = 773$ K).** The fraction is $\exp[-0.90/(8.62\times10^{-5}\times773)]=8.5\times10^{-10}$, so the ratio of the two fractions is $2.73\times10^{-4}/8.5\times10^{-10}\approx 2\times10^{2}$.
>
> > [!success] Answer
> > $N_v \approx 2.2\times10^{25}$ vacancies/m$^3$ at 1000 deg C (one in about 3,700 sites); about 200 times more than at 500 deg C.

### 2.2 Impurities in solids and solid solutions

No metal is pure. Commercial "pure" metals carry about 0.01 % impurity, and engineering alloys add elements on purpose. Atoms of a second element enter the host lattice in one of two ways.

> [!info] Solid solution
> A **solid solution** is a crystalline phase in which the added (solute) atoms are dispersed in the host (solvent) lattice without changing its crystal structure and without forming a new phase. It is a single phase, homogeneous, like a liquid solution.
>
> - **Substitutional solid solution:** solute atoms replace solvent atoms on lattice sites.
> - **Interstitial solid solution:** solute atoms occupy the holes (interstices) between solvent atoms.
>
> *(Callister, Imperfections; Askeland, Imperfections)*

**Interstitial sites.** The holes in a close-packed metal are small. Treating atoms as hard spheres of radius $R$, the largest sphere that fits is $0.414R$ in an octahedral hole, $0.225R$ in a tetrahedral hole of an FCC lattice, $0.155R$ in the octahedral and $0.291R$ in the tetrahedral hole of a BCC lattice.

![[4.2-12-interstitial-holes.png|480]]
*Fig. 3. Hole radii in iron compared with the carbon atom (0.071 nm). Iron radii: 0.1289 nm for FCC $\gamma$-Fe ($a=0.3646$ nm, $R=a\sqrt2/4$) and 0.1241 nm for BCC $\alpha$-Fe. Computed.*

Even the largest hole, the octahedral hole of FCC iron, is 0.053 nm, smaller than a carbon atom, so carbon dissolves by pushing the iron atoms apart. The larger FCC hole explains the large difference in carbon solubility: at most about **2.14 wt% C in austenite (FCC, at 1147 deg C)** against **0.022 wt% C in ferrite (BCC, at 727 deg C)**, a ratio near 100 (see [[D3D.4 Phase Diagrams, Phase Transformations and Heat Treatment]]). Solute atoms that dissolve interstitially are therefore small: **H, C, N, O** (radius below about 0.1 nm). The iron-carbon case is the board's standard example of an interstitial solid solution.

> [!tip] Quick fact
> - **Interstitial solutes** in metals: **H, C, N, O** (small atoms). Carbon in iron is the standard example.
> - **Substitutional solutes:** atoms of similar size, such as Ni, Cr, Mn in iron, or Zn in copper (brass), or Cu with Ni (complete solubility).
> - Carbon in **FCC iron** is about 100 times more soluble than in **BCC iron**, because the FCC octahedral hole (0.053 nm) is bigger than the BCC hole (0.036 nm).

### 2.3 Hume-Rothery rules

Extensive substitutional solid solubility is favoured when four conditions hold. The conditions are empirical guides, not laws; the board asks for them as a list.

> [!info] Hume-Rothery rules for substitutional solid solubility
> 1. **Atomic size factor:** the atomic radii of solute and solvent differ by **less than about 15 %**.
> 2. **Crystal structure:** the two elements have the **same crystal structure**.
> 3. **Electronegativity:** similar electronegativities; a large difference favours a compound, not a solution.
> 4. **Valence:** the solute has the same or a **higher valence** than the solvent; a metal tends to dissolve a metal of higher valence more readily than one of lower valence.
>
> **Complete solubility** (a solution at every composition) needs all four rules to be met. Copper and nickel are the classic pair.
>
> *(Callister, Imperfections; Askeland, Imperfections)*

> [!example] Worked Example 2. Solid-solubility screening of copper (board-style, rules of Callister, Imperfections)
> Which of the following elements should show extensive, perhaps complete, solid solubility in copper: Ag, Al, Co, Cr, Fe, Ni, Pd, Pt, Zn? Use the data table below.
>
> **Basis.** Atomic radii, crystal structures, common valences and electronegativities are the values tabulated in Callister. Copper: $r = 0.128$ nm, FCC, valence +2, electronegativity 1.9.
>
> | Element | Radius (nm) | Size difference from Cu (%) | Structure | Valence | Electroneg. | Verdict |
> |---|---|---|---|---|---|---|
> | Ag | 0.144 | +12.5 | FCC | +1 | 1.9 | size inside 15 %, valence lower: limited |
> | Al | 0.143 | +11.7 | FCC | +3 | 1.5 | electronegativity differs: limited |
> | Co | 0.125 | -2.3 | HCP | +2 | 1.8 | structure differs: limited |
> | Cr | 0.125 | -2.3 | BCC | +3 | 1.6 | structure differs: limited |
> | Fe | 0.124 | -3.1 | BCC | +2 | 1.8 | structure differs: limited |
> | **Ni** | 0.125 | -2.3 | FCC | +2 | 1.8 | **all rules met** |
> | **Pd** | 0.138 | +7.8 | FCC | +2 | 2.2 | **all rules met** |
> | **Pt** | 0.139 | +8.6 | FCC | +2 | 2.2 | **all rules met** |
> | Zn | 0.133 | +3.9 | HCP | +2 | 1.6 | structure differs: limited |
>
> Size difference $=(r-r_{\text{Cu}})/r_{\text{Cu}}\times100$.
>
> > [!success] Answer
> > **Ni, Pd and Pt** satisfy all four rules and are the candidates for complete solubility in copper. The others fail at least one rule: Co, Cr, Fe and Zn on crystal structure, Al on electronegativity, Ag on valence. Cu-Ni is the one commonly cited pair of complete solubility; the Cu-Zn brasses dissolve up to about 35 wt% Zn in the FCC phase, which is extensive but not complete.[^hr-limits]

### 2.4 Composition: weight percent and atom percent

Alloy composition is given as weight percent (mass fraction) or atom percent (mole fraction). Board problems switch between them, so both conversions are memorized. For a two-element alloy with elements 1 and 2, atomic weights $A_1$, $A_2$:

$$C_1=\frac{m_1}{m_1+m_2}\times100 \qquad C_1'=\frac{n_{m1}}{n_{m1}+n_{m2}}\times100,\quad n_{m1}=\frac{m_1}{A_1}$$

$$C_1'=\frac{C_1A_2}{C_1A_2+C_2A_1}\times100 \qquad C_1=\frac{C_1'A_1}{C_1'A_1+C_2'A_2}\times100$$

> [!example] Worked Example 3. Weight percent to atom percent (board-style)
> (a) Convert a 0.80 wt% C steel (99.20 wt% Fe) to atom percent. (b) Convert a 3.0 wt% Cu, 97.0 wt% Al alloy to atom percent. (c) Convert a Fe-Cr alloy of 10 at% Cr to weight percent.
>
> **Basis.** $A_{\text{C}}=12.011$, $A_{\text{Fe}}=55.845$, $A_{\text{Cu}}=63.546$, $A_{\text{Al}}=26.982$, $A_{\text{Cr}}=51.996$ g/mol.
>
> **(a)** Take 100 g: $n_{\text{C}}=0.80/12.011=0.0666$ mol, $n_{\text{Fe}}=99.20/55.845=1.7764$ mol.
>
> $C'_{\text{C}}=\dfrac{0.0666}{0.0666+1.7764}\times100=3.61\ \text{at\%}$
>
> **(b)** $n_{\text{Cu}}=3.0/63.546=0.04721$ mol, $n_{\text{Al}}=97.0/26.982=3.5950$ mol.
>
> $C'_{\text{Cu}}=\dfrac{0.04721}{0.04721+3.5950}\times100=1.30\ \text{at\%}$
>
> **(c)** Take 100 atoms: 10 Cr and 90 Fe. $m_{\text{Cr}}=10(51.996)=519.96$, $m_{\text{Fe}}=90(55.845)=5026.05$.
>
> $C_{\text{Cr}}=\dfrac{519.96}{519.96+5026.05}\times100=9.38\ \text{wt\%}$
>
> > [!success] Answer
> > (a) 3.61 at% C, so a steel at the eutectoid composition (0.8 wt%) has about 1 carbon atom in 28; (b) 1.30 at% Cu; (c) 9.38 wt% Cr. A light solute has a much larger atom percent than weight percent; a heavy one the opposite.

> [!warning] Weight percent against atom percent
> A light element has a high atom percent for a small weight percent. Carbon at 0.8 wt% is 3.6 at%. A phase diagram or an AISI number gives weight percent; diffusion and solubility arguments use atom percent.

### 2.5 Point defects in ionic solids

In an ionic crystal the defects must keep the crystal electrically neutral, so they come in charge-balanced groups.

> [!info] Frenkel and Schottky defects
> A **Frenkel defect** is a **cation vacancy paired with a cation interstitial**: the cation (the smaller ion) leaves its site and sits in a nearby hole. The total number of ions is unchanged.
>
> A **Schottky defect** is a **vacancy of a cation paired with a vacancy of an anion** (a missing ion pair, in the ratio that preserves neutrality, for example one Na$^+$ and one Cl$^-$ in NaCl). The crystal has fewer ions than lattice sites.
>
> Frenkel defects occur where the cation is much smaller than the anion; Schottky defects where the ions are of similar size.
>
> *(Callister, Imperfections; Askeland, Imperfections)*

An ionic solid that has the exact stoichiometric ratio is called stoichiometric. A departure from the ideal cation-to-anion ratio (for example FeO, written Fe$_{1-x}$O, where some Fe$^{2+}$ ions are replaced by two Fe$^{3+}$ ions per vacancy) produces a **non-stoichiometric** compound with extra defects.

> [!tip] Quick fact
> - **Frenkel** = vacancy + interstitial of the same (cation) species. **Schottky** = a pair of cation and anion vacancies.
> - Ion pairs missing are a defect of **ionic** crystals; they have no meaning in a pure metal.

---

## 3. Line defects: dislocations

### 3.1 Edge, screw and mixed dislocations

> [!info] Dislocation
> A **dislocation** is a one-dimensional (linear) defect around which some atoms are misaligned. It is the boundary between the part of a slip plane that has slipped and the part that has not. Dislocations are produced during solidification, during plastic deformation, and by the thermal stresses of rapid cooling.
>
> The dislocation is identified by two vectors: the **dislocation line** direction $\mathbf{t}$ (a line along the core) and the **Burgers vector** $\mathbf{b}$ (the magnitude and direction of the lattice distortion).
>
> *(Callister, Imperfections; Askeland, Imperfections)*

**Edge dislocation.** Imagine an extra half-plane of atoms inserted into the crystal, ending inside it. The edge of the half-plane is the dislocation line. Above the line the lattice is in compression, below it in tension. The symbol is $\perp$ (the vertical stroke points to the extra half-plane). The Burgers vector is **perpendicular to the dislocation line**.

![[4.2-03-edge-dislocation.png|520]]
*Fig. 4. Edge dislocation computed from the isotropic-elasticity displacement field of a dislocation with $b$ equal to one lattice spacing: the extra half-plane enters from above, ending at $\perp$. A Burgers circuit (red, equal number of atom steps on each side) fails to close in the crystal containing the dislocation; the closing vector is $\mathbf{b}$. (Callister, Imperfections)*

**Screw dislocation.** Cut a crystal partway along a plane and shear one side by one lattice vector parallel to the cut edge. The planes spiral around the dislocation line like a ramp. The Burgers vector is **parallel to the dislocation line**.

**Mixed dislocation.** In a real crystal the dislocation line is a curve. Where it is perpendicular to $\mathbf{b}$ the segment is pure edge, where parallel to $\mathbf{b}$ pure screw, and in between **mixed**, with edge and screw components. A dislocation line cannot end inside the crystal; it terminates at a surface, at a grain boundary, at another dislocation, or closes on itself as a loop.

![[4.2-04-dislocation-line-mixed.png|480]]
*Fig. 5. Slip plane from above. The slipped region (shaded) is bounded by one dislocation line, red. At the edge it meets the front face perpendicular to $\mathbf{b}$ (edge character), at the side face parallel to $\mathbf{b}$ (screw character), and between them is mixed. (Callister, Imperfections)*

| | Edge | Screw | Mixed |
|---|---|---|---|
| Line relative to $\mathbf{b}$ | perpendicular | parallel | any angle between |
| Lattice distortion | extra half-plane, compression above, tension below | planes spiral about the line | both |
| Motion by slip | in the direction of $\mathbf{b}$, in the plane containing $\mathbf{b}$ and the line | perpendicular to $\mathbf{b}$, in any plane containing the line (cross-slip) | both |
| Can leave the slip plane by climb | yes (vacancy diffusion adds or removes atoms of the half-plane) | no (cross-slip instead) | the edge part |

> [!tip] Quick fact
> - **Edge:** $\mathbf{b}\perp$ line. **Screw:** $\mathbf{b}\parallel$ line. **Mixed:** neither.
> - In every case the dislocation moves in the plane of slip under a **shear** stress, and the crystal above the plane shifts by $\mathbf{b}$ relative to the crystal below.
> - A dislocation is the board answer for "a crystal imperfection of severe atomic misfit along a line".

### 3.2 The Burgers vector

> [!info] Burgers vector and Burgers circuit
> The **Burgers circuit** is a closed loop of equal numbers of lattice steps in each direction drawn around a dislocation line in the imperfect crystal. Traced in the same way through a perfect crystal it fails to close. The vector joining the end to the start of the circuit is the **Burgers vector** $\mathbf{b}$.
>
> $\mathbf{b}$ is a **lattice vector**: it joins two equivalent atoms. It is the same all along one dislocation line and sets how far the crystal slips each time the dislocation passes. Units: length (nm).
>
> *(Callister, Imperfections; Askeland, Imperfections)*

The slip direction in a metal is the close-packed direction, so $\mathbf{b}$ lies along the shortest lattice vector:

| Structure | Burgers vector | Magnitude $b$ | Slip plane family |
|---|---|---|---|
| FCC | $\dfrac{a}{2}\langle110\rangle$ | $\dfrac{a}{\sqrt2}$ = 0.707$a$ | {111} |
| BCC | $\dfrac{a}{2}\langle111\rangle$ | $\dfrac{a\sqrt3}{2}$ = 0.866$a$ | {110} (also {112}, {123}) |
| HCP | $\dfrac{a}{3}\langle11\bar20\rangle$ | $a$ | basal (0001) |

(The slip systems are treated in [[D3D.3 Mechanical Properties, Dislocations and Strengthening]].)

### 3.3 Dislocation density and energy

> [!info] Dislocation density
> The **dislocation density** $\rho_d$ is the total length of dislocation line per unit volume of crystal, equivalently the number of dislocation lines that intersect a unit area of a random cut.
>
> Units: m/m$^3$ = m$^{-2}$ (also written mm/mm$^3$ or cm$^{-2}$).
>
> Typical values *(Callister, Imperfections)*: carefully solidified metal crystals as low as $10^{3}$ mm$^{-2}$ ($10^{9}$ m$^{-2}$); annealed polycrystalline metals about $10^{10}$ to $10^{12}$ m$^{-2}$ ($10^4$ to $10^6$ mm$^{-2}$); heavily cold-worked metals up to about $10^{14}$ to $10^{16}$ m$^{-2}$ ($10^8$ to $10^{10}$ mm$^{-2}$).

Annealing lowers the density; cold work raises it by several orders of magnitude, which is why the metal gets harder ([[D3D.3 Mechanical Properties, Dislocations and Strengthening]]).

The strain field around the line stores elastic energy per unit length of the order

$$E_{\ell}\approx\frac{1}{2}Gb^{2}\ \text{(to}\ Gb^{2})$$

with $G$ the shear modulus. Because the energy is proportional to $b^2$, a long dislocation tends to split into dislocations with a shorter Burgers vector, and nature keeps $b$ as short as the lattice permits.

> [!example] Worked Example 4. Burgers vectors and line energy (board-style)
> Copper is FCC with $a=0.3615$ nm and shear modulus $G=48$ GPa. Iron (BCC) has $a=0.2866$ nm. (a) Find the magnitude of the Burgers vector of each. (b) Estimate the energy per metre of a dislocation line in copper using $E_\ell=\tfrac12Gb^2$. (c) Find the length of dislocation line in 1 cm$^3$ of a metal at a density of $10^{10}$ m$^{-2}$ and at $10^{15}$ m$^{-2}$.
>
> **(a) Burgers vectors.**
>
> $b_{\text{Cu}}=\dfrac{a}{\sqrt2}=\dfrac{0.3615}{1.4142}=0.2556\ \text{nm}$
>
> $b_{\text{Fe}}=\dfrac{a\sqrt3}{2}=\dfrac{0.2866(1.7321)}{2}=0.2482\ \text{nm}$
>
> **(b) Line energy of copper.**
>
> $E_\ell=\dfrac12(48\times10^{9}\ \text{Pa})(0.2556\times10^{-9}\ \text{m})^2=1.57\times10^{-9}\ \text{J/m}$
>
> Per atom length $b$ this is $E_\ell b=4.0\times10^{-19}$ J $=2.5$ eV: a few electron-volts for each atomic spacing of line.
>
> **(c) Length in 1 cm$^3$ = $10^{-6}$ m$^3$.**
>
> $L=\rho_dV=(10^{10}\ \text{m}^{-2})(10^{-6}\ \text{m}^3)=10^{4}\ \text{m}=10\ \text{km}$ (annealed)
>
> $L=(10^{15}\ \text{m}^{-2})(10^{-6}\ \text{m}^3)=10^{9}\ \text{m}=10^{6}\ \text{km}$ (heavily cold-worked)
>
> > [!success] Answer
> > (a) $b_{\text{Cu}}=0.256$ nm, $b_{\text{Fe}}=0.248$ nm, each about one nearest-neighbour distance. (b) About $1.6\times10^{-9}$ J/m (2.5 eV per $b$). (c) 10 km of line in a cubic centimetre of annealed metal; $10^6$ km after heavy cold work, more than twice the distance to the Moon.

---

## 4. Interfacial and bulk defects

### 4.1 External surfaces

The atoms at a free surface have fewer neighbours than those inside, so they carry a higher energy (the **surface energy**, J/m$^2$). Materials reduce surface area when they can: liquid drops are round, and the small crystals in a sintered compact coarsen and fuse. Surface energy is also why a surface is the favoured place for vacancy formation and for the start of corrosion and fatigue cracks.

### 4.2 Grain boundaries

> [!info] Grain and grain boundary
> A **grain** is one single crystal inside a polycrystalline solid: a region in which the lattice has one orientation. A **grain boundary** is the interface, a few atomic diameters thick, between two grains of different crystallographic orientation. A metal cast from the melt solidifies as many grains, each nucleated separately.
>
> *(Callister, Imperfections)*

Atoms at the boundary are not in a regular lattice relative to either grain: there are fewer bonds, open space and a boundary energy. Three consequences follow.

- **Strength.** A grain boundary is a barrier to dislocation motion, so a **fine-grained** metal is stronger and harder at ordinary temperatures. The quantitative law, the Hall-Petch equation, is in [[D3D.3 Mechanical Properties, Dislocations and Strengthening]].
- **Reactivity.** Boundary atoms are higher in energy, so they dissolve first in an etch, which is how grains are made visible (Section 5), and they favour corrosion and precipitate nucleation.
- **Diffusion.** Atoms migrate faster along a boundary than through the lattice (Section 8.3).

![[4.2-05-grain-and-twin-boundaries.png|640]]
*Fig. 6. (a) Low-angle tilt boundary: a small misorientation, with the lattices on either side of the dashed line joined by an array of edge dislocations. (b) High-angle boundary: a large misorientation, a disordered thin region. (c) Twin boundary: the lattice on one side is the mirror image of the other. Atom positions generated by rotating or mirroring a square lattice; schematic. (Callister, Imperfections)*

- A **low-angle** boundary (misorientation below about 10 degrees) is a wall of edge dislocations. For a tilt boundary of misorientation $\theta$ (radians), the spacing between dislocations is $D\approx b/\theta$.
- A **high-angle** boundary has a larger misorientation, a wider disordered zone, and a higher energy.

At high temperature the boundary slides, so **fine grain is poor for creep** and a coarse-grained or single-crystal material is preferred for turbine blades; this is why the answer to "which property is adversely affected by grain refinement" is **creep resistance** (see [[D3D.3 Mechanical Properties, Dislocations and Strengthening]]).

> [!tip] Quick fact
> - **Fine grain:** higher yield strength and hardness, better toughness, **lower creep resistance**.
> - Heat-treated steel is kept **fine-grained** for strength and toughness; heating well above the A$_3$ line coarsens the grain, and cooling back does **not** make the grains smaller again.
> - Grain boundaries are **2-D defects**; they appear as lines on a polished and etched section.

### 4.3 Twin boundaries

> [!info] Twin boundary
> A **twin boundary** is a special grain boundary across which the atoms on one side are the **mirror image** of those on the other, with respect to the boundary plane. The region between two such boundaries is a **twin**.
>
> - **Annealing twins** form during recrystallization and grain growth of an FCC metal (copper, brass).
> - **Deformation (mechanical) twins** form by shear when a BCC or HCP metal is loaded rapidly or at low temperature; they are lens-shaped.
>
> *(Callister, Imperfections; Smith and Hashemi)*

Twinning also deforms the crystal, as an alternative to slip; the topic belongs to [[D3D.3 Mechanical Properties, Dislocations and Strengthening]].

### 4.4 Stacking faults and phase boundaries

A **stacking fault** is an error in the stacking sequence of close-packed planes: FCC stacks ABCABC; omitting or adding one plane produces a thin HCP-like layer, a planar defect of low energy. Metals with a low stacking-fault energy (brass, austenitic stainless steel) twin readily and work-harden quickly. A **phase boundary** separates two different phases (ferrite and cementite in pearlite, for instance), each with its own structure and composition.

### 4.5 Bulk (volume) defects

Defects of three dimensions are larger than all those above and are introduced during processing.

| Bulk defect | What it is | Typical origin | Effect |
|---|---|---|---|
| Pores and voids | empty regions | gas evolution on solidification, incomplete sintering | stress raisers, lower strength and density |
| Cracks | planar voids of very small tip radius | cooling stresses, forming, fatigue | the starting point of fracture |
| Inclusions | foreign particles (oxides, sulfides, slag) | refining and casting | stress raisers, lower fatigue strength; MnS stringers of free-cutting steel are deliberate |
| Precipitates (second-phase particles) | small regions of a different phase | solid-state reaction on cooling or ageing | **obstruct dislocations**, so they strengthen (age hardening) |

> [!tip] Quick fact
> Not every defect is harmful. **Precipitates** and **solute atoms** are introduced on purpose to strengthen a metal; **voids, cracks and large inclusions** are the harmful ones, because they concentrate stress.

---
