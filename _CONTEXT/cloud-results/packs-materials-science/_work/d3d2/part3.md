## 10. Self-checks

> [!question]- 1. Copper at 1000 deg C has about one vacant site in 3,700. Why can the equilibrium vacancy concentration never be reduced to zero by careful processing, and what happens to it on slow cooling?
> > [!success]- Answer
> > A vacancy costs energy but raises the entropy, so the free energy of the crystal is lowest at a non-zero concentration $N_v/N=\exp(-Q_v/kT)$ at every temperature above 0 K. On slow cooling the equilibrium value falls with temperature (about $10^{-9}$ at 500 deg C), and the excess vacancies leave at surfaces, grain boundaries and dislocations. Quenching **retains** the high-temperature concentration, which is why quenched metals have a large excess of vacancies.

> [!question]- 2. Carbon dissolves in iron interstitially but nickel dissolves substitutionally. Which Hume-Rothery rule fails for carbon, and which atom size decides the question?
> > [!success]- Answer
> > The **size factor**. Carbon has a radius of 0.071 nm against 0.124 to 0.129 nm for iron, a difference of more than 40 %, far above the 15 % limit. A carbon atom is small enough to enter the holes of iron (the largest is 0.053 nm), so it dissolves interstitially. Nickel (0.125 nm), Cr and Mn are within a few percent of iron and replace it on lattice sites.

> [!question]- 3. A dislocation line has been drawn on a slip plane. A segment is found to lie parallel to the Burgers vector and another perpendicular to it. What type is each, and can the line end inside the crystal?
> > [!success]- Answer
> > The segment parallel to $\mathbf{b}$ is **screw**; the perpendicular one is **edge**; in between the line is **mixed**. A dislocation line cannot end within a perfect crystal. It closes on itself as a loop, branches into other dislocations, or ends at a free surface or a grain boundary.

> [!question]- 4. Why is a fine-grained steel stronger at room temperature, but a coarse-grained or single-crystal alloy preferred for a turbine blade at high temperature?
> > [!success]- Answer
> > At room temperature the grain boundaries block dislocation motion, and the finer the grain, the more boundary there is to cross, so strength and hardness rise. At high temperature the boundaries soften and slide, and diffusion along them accelerates, so **creep** occurs by boundary sliding; fewer or no boundaries gives better creep resistance. Grain refinement therefore costs creep resistance.

> [!question]- 5. Two micrographs of one steel are taken, one at 100X and one at 200X. Each square inch of the 200X picture holds 10 grains. What is the ASTM number?
> > [!success]- Answer
> > Convert to 100X: $N_{100}=N_M(M/100)^2=10(200/100)^2=40$ grains/in$^2$. Then $n=1+\ln40/\ln2=1+5.32=6.32$. At twice the magnification, a square inch shows one quarter as much of the specimen, so the count in it is multiplied by four, not by two.

> [!question]- 6. Which of $\alpha$-iron or $\gamma$-iron has the higher solubility for carbon, and which the higher diffusion coefficient for carbon? Why do the two orders differ?
> > [!success]- Answer
> > $\gamma$-iron (FCC) dissolves far more carbon (2.14 wt% against 0.022 wt%), since its octahedral hole is larger, but $\alpha$-iron (BCC) has the larger $D$ for carbon (lower $Q_d$, 80 against 148 kJ/mol), since the BCC lattice is more open and the path between holes is easier. Solubility depends on **hole size**; diffusion rate depends on **the barrier to a jump**, and the two are not the same property.

> [!question]- 7. A carburizing cycle is to give a case twice as deep as the present one at the same temperature. By what factor must the time change?
> > [!success]- Answer
> > The depth to a given composition is proportional to $\sqrt{Dt}$; at constant $D$ it is proportional to $\sqrt t$. A case twice as deep needs **four times** the time. Raising the temperature instead needs $Dt$ four times larger: the 50 K step from 900 to 950 deg C raises $D$ by only 1.86, so one step is not enough.

> [!question]- 8. A steel part has lost carbon at the surface during hot forging. Name the process and the diffusion event, and state whether the effect helps or hurts.
> > [!success]- Answer
> > **Decarburization:** carbon in the surface diffuses out and reacts with oxygen or hydrogen in the atmosphere, leaving a soft, low-carbon skin. It hurts: surface hardness and **fatigue strength** fall, and it must be removed by machining or avoided with a controlled atmosphere. It is carburizing in reverse; the same erf solution applies with $C_s$ set low.

---

## Board-Exam Solving Guide (Under 3 Minutes)

The board mixes two kinds of question here. **Identification items** (a term, a process name, a defect type) are the majority and need exact recall; they are in Pattern 9. **Calculation items** are of eight types (Patterns 1 to 8).

**Pattern 1. Vacancy concentration (Arrhenius, $N_v=N\exp(-Q_v/kT)$)**

- **Spot it:** "equilibrium number of vacancies", "energy for vacancy formation", a density and atomic weight, temperature in deg C.
- **3-Minute Steps:**
  1. $T$ in kelvin ($+273$ or $+273.15$).
  2. $N=N_A\rho/A$ (atoms per cm$^3$ if $\rho$ in g/cm$^3$; multiply by $10^6$ for m$^{-3}$).
  3. Use $k=8.62\times10^{-5}$ eV/K if $Q_v$ is in eV, $k=1.38\times10^{-23}$ J/K if in J, or $R=8.314$ J/(mol$\cdot$K) if in J/mol or kJ/mol (divide by $10^3$ carefully).
  4. $N_v/N=\exp(-Q_v/kT)$; multiply by $N$.
- **Traps & conventions:** Celsius in the exponent; mixing eV with $R$; atoms per cm$^3$ against m$^3$; an answer in "per m$^3$" must be $10^6$ times the cm$^3$ value.
- **Sanity check:** near the melting point the fraction is of the order $10^{-4}$ to $10^{-3}$; at room temperature it is below $10^{-12}$. Copper at 1000 deg C: $2.7\times10^{-4}$, $2.2\times10^{25}$ m$^{-3}$.

**Pattern 2. Weight percent against atom percent**

- **Spot it:** "convert to atom percent", an alloy given by weight percent, atomic weights.
- **3-Minute Steps:**
  1. Take 100 g (for wt%) or 100 atoms (for at%).
  2. wt% to at%: moles of each = mass$/A$; $C_1'=n_1/(n_1+n_2)\times100$.
  3. at% to wt%: mass of each = atoms $\times A$; $C_1=m_1/(m_1+m_2)\times100$.
  4. Or use $C_1'=C_1A_2/(C_1A_2+C_2A_1)\times100$.
- **Traps & conventions:** dividing by $A$ twice or not at all; a light solute (C, H) has a large atom percent against a small weight percent: 0.8 wt% C is 3.6 at% C.
- **Sanity check:** the lighter atom's percent rises on conversion to at%; both sets add to 100.

**Pattern 3. Hume-Rothery, solid solubility, interstitial or substitutional**

- **Spot it:** "which element has complete solubility in Cu", radii and valences given, "interstitial or substitutional?".
- **3-Minute Steps:**
  1. Size: $|r-r_{\text{host}}|/r_{\text{host}}<15\,\%$.
  2. Same crystal structure as the host.
  3. Electronegativity close; valence equal to or higher than the host.
  4. All four met: complete (extensive) substitutional solubility. A very small solute (H, C, N, O) that fits the holes of the host, with a radius well below the host's, is interstitial.
- **Traps & conventions:** the rules are guides, not laws; "complete" needs all four; carbon in iron is interstitial, nickel in iron substitutional.
- **Sanity check:** a candidate with a different structure from the host fails the second rule, whatever its size.

**Pattern 4. Burgers vector, dislocation type and density**

- **Spot it:** "magnitude of the Burgers vector", edge, screw, line and $\mathbf{b}$ relationship, dislocation density in m$^{-2}$.
- **3-Minute Steps:**
  1. FCC: $b=a/\sqrt2$; BCC: $b=a\sqrt3/2$; HCP: $b=a$.
  2. Edge: $\mathbf{b}\perp$ line. Screw: $\mathbf{b}\parallel$ line. Mixed: neither.
  3. Line length in a volume: $L=\rho_dV$ (check units: m$^{-2}\times$ m$^3$ = m).
  4. Line energy $\approx\tfrac12Gb^2$ J/m.
- **Traps & conventions:** $a$ is the lattice parameter, not the atomic radius (FCC $a=2\sqrt2R$, BCC $a=4R/\sqrt3$); dislocations move under shear stress along slip planes.
- **Sanity check:** $b$ is about one atomic spacing (0.25 nm for common metals).

**Pattern 5. ASTM grain size**

- **Spot it:** "ASTM grain size number", grains per square inch at 100X, magnification other than 100.
- **3-Minute Steps:**
  1. Convert the count to 100X: $N_{100}=N_M(M/100)^2$.
  2. $n=1+\log_2N_{100}=1+3.322\log_{10}N_{100}$; or $N=2^{n-1}$ for the count.
  3. From a mean diameter $d$ (mm): grains/mm$^2=1/d^2$, then $N_{100}=(\text{grains/mm}^2)(645.16)/10^4$.
- **Traps & conventions:** a larger $n$ is a **finer** grain; $(M/100)^2$ is squared, so at $M=50$ the factor is 0.25 and the 100X count is a quarter of the count read; some texts count grains per mm$^2$ at 1X instead (15.5 grains/mm$^2$ for $n=1$).
- **Sanity check:** $n$ rises by 1 when the count doubles; $n=5$ is about 16 grains/in$^2$ at 100X and about 0.06 mm.

**Pattern 6. Steady-state diffusion (Fick's first law)**

- **Spot it:** "flux", "steady state", two concentrations on the faces of a plate or tube wall, thickness.
- **3-Minute Steps:**
  1. $D$ is given, or $D=D_0\exp(-Q_d/RT)$ (kelvin).
  2. $J=D(C_1-C_2)/\Delta x$, with units kg/(m$^2$s) if $C$ in kg/m$^3$ and $\Delta x$ in m.
  3. Mass transferred: $m=JAt$.
- **Traps & conventions:** the minus sign only expresses "down the gradient"; use thickness in metres; concentration in kg/m$^3$ or atoms/m$^3$ (not wt%).
- **Sanity check:** halving the thickness doubles the flux; a rise in temperature multiplies $D$ exponentially, not in proportion.

**Pattern 7. Carburizing, error function (Fick's second law)**

- **Spot it:** "carburized", "surface carbon held at", "time to reach ... wt% at ... mm", $D_0$ and $Q_d$ given, case depth.
- **3-Minute Steps:**
  1. $D=D_0\exp(-Q_d/RT)$ at the carburizing temperature in kelvin.
  2. $\dfrac{C_s-C_x}{C_s-C_0}=\operatorname{erf}\left(\dfrac{x}{2\sqrt{Dt}}\right)$; compute the left side.
  3. Interpolate $z$ from the error-function table (erf 0.4211 gives $z=0.392$).
  4. Time: $t=x^2/(4Dz^2)$; depth: $x=2z\sqrt{Dt}$; concentration: $C_x=C_s-(C_s-C_0)\operatorname{erf}(z)$.
- **Traps & conventions:** $x$ in metres and $D$ in m$^2$/s (an $x$ in mm gives an answer off by $10^6$); do not mix $(C_x-C_0)$ and $(C_s-C_x)$ without matching the form of the equation ($C_s-C_x$ goes with erf, $C_x-C_0$ with $1-$erf); time in seconds then convert to hours.
- **Sanity check:** typical $D$ for carbon in austenite at 900 to 950 deg C is $6\times10^{-12}$ to $1\times10^{-11}$ m$^2$/s; case depths of 0.5 to 1 mm take 5 to 20 hours; four times the time gives twice the depth.

**Pattern 8. Arrhenius, activation energy and equal $Dt$**

- **Spot it:** "$D$ at two temperatures, find $Q_d$", "$D_0$", "how long at the higher temperature", "same case depth".
- **3-Minute Steps:**
  1. $Q_d=R\ln(D_2/D_1)/(1/T_1-1/T_2)$ with $T$ in kelvin.
  2. $D_0=D_1/\exp(-Q_d/RT_1)$.
  3. $D$ at a new temperature: $D_2=D_1\exp[(Q_d/R)(1/T_1-1/T_2)]$.
  4. Same profile: $D_1t_1=D_2t_2$, so $t_2=t_1D_1/D_2$.
- **Traps & conventions:** $\ln$ against $\log_{10}$ (the slope of a $\log_{10}D$ plot is $-Q_d/2.303R$); $Q_d$ in J/mol with $R=8.314$ (or in eV with $k$); kelvin throughout; a plot of $\ln D$ against $1/T$ has a negative slope.
- **Sanity check:** the higher temperature always gives the larger $D$ and the shorter time; 50 K near 900 deg C changes $D$ by about 1.9 times for $Q_d=148$ kJ/mol.

**Pattern 9. Recognition of terms (the bulk of the board items)**

| The question describes | The answer is |
|---|---|
| A crystal imperfection of severe atomic misfit along a line | **dislocation** (line defect) |
| A missing atom on a lattice site | **vacancy** |
| Missing cation-anion pair in an ionic crystal | **Schottky defect** |
| Cation leaves site for an interstitial position, ion count unchanged | **Frenkel defect** |
| A small atom (C, N, H, O) in the holes of the host lattice | **interstitial** solid solution |
| Solute replaces host atoms on lattice sites, similar size | **substitutional** solid solution |
| Rules: size within 15 %, same structure, similar electronegativity, valence | **Hume-Rothery rules** |
| An individual crystal in a metal | **grain**; the interface between grains is a **grain boundary** |
| Mirror-image atom arrangement across a plane | **twin boundary** |
| Extra half-plane of atoms; $\mathbf{b}\perp$ line | **edge dislocation** |
| Planes spiral about the line; $\mathbf{b}\parallel$ line | **screw dislocation** |
| Increasing the carbon content of the surface of low-carbon steel, 900 to 950 deg C | **carburizing** (also called cementation, pack or gas) |
| Steel heated in ammonia at 500 to 550 deg C, no quench, very hard thin case | **nitriding** (Nitralloy steels) |
| Carbon and nitrogen absorbed from a molten cyanide bath | **cyaniding** |
| Carbon and nitrogen absorbed from a gas atmosphere | **carbonitriding** |
| Diffusing aluminum into steel for high-temperature oxidation resistance | **calorizing** |
| Loss of carbon from the surface during hot working or heat treatment | **decarburization** |
| High-temperature treatment to remove segregation by diffusion | **homogenizing** |
| Making the outer part of a steel harder, core tough | **case hardening** (case 55 to 60 HRC) |
| Introducing elements into the surface by high-temperature diffusion | **cementation** |
| Microscope: etched metal surface, grains and phases | **optical (light) microscope**; thin foil, dislocations: **TEM**; fracture surface: **SEM** |
| Etchant for steel: 2 % nitric acid in alcohol | **nital** (5 % picric acid in alcohol: **picral**) |
| Property harmed by grain refinement | **creep resistance** |

---

## Appendix A. Formula sheet

**Point defects and composition**

| Quantity | Relation | Symbols and units |
|---|---|---|
| Atom sites per volume | $N=N_A\rho/A$ | $N_A=6.022\times10^{23}$ mol$^{-1}$; $\rho$ g/cm$^3$; $A$ g/mol; $N$ in cm$^{-3}$ |
| Equilibrium vacancies | $N_v=N\exp(-Q_v/kT)$ | $Q_v$ eV/atom with $k=8.62\times10^{-5}$ eV/K; or J/mol with $R=8.314$; $T$ in K |
| wt% to at% | $C_1'=\dfrac{C_1A_2}{C_1A_2+C_2A_1}\times100$ | $C$ wt%, $C'$ at%, $A$ atomic weights |
| at% to wt% | $C_1=\dfrac{C_1'A_1}{C_1'A_1+C_2'A_2}\times100$ | |
| Hume-Rothery size factor | $\dfrac{\lvert r_{\text{solute}}-r_{\text{host}}\rvert}{r_{\text{host}}}<0.15$ | $r$ in nm |
| Largest interstitial sphere | FCC oct $0.414R$, FCC tet $0.225R$, BCC oct $0.155R$, BCC tet $0.291R$ | $R$ host atom radius |

**Dislocations and boundaries**

| Quantity | Relation | Symbols and units |
|---|---|---|
| Burgers vector magnitude | FCC $a/\sqrt2$; BCC $a\sqrt3/2$; HCP $a$ | $a$ lattice parameter, nm |
| Dislocation density | $\rho_d=L/V$ | m$^{-2}$ |
| Line energy | $E_\ell\approx\tfrac12Gb^2$ | $G$ shear modulus, Pa; $b$ m; $E_\ell$ J/m |
| Low-angle boundary spacing | $D\approx b/\theta$ | $\theta$ radians |

**Grain size**

| Quantity | Relation | Symbols and units |
|---|---|---|
| ASTM number | $N=2^{n-1}$ at 100X, per in$^2$ | $n$ grain size number |
| Other magnification | $N_{100}=N_M(M/100)^2$ | $M$ magnification used |
| From mean diameter | grains/mm$^2=1/d^2$; $N_{100}=(\text{grains/mm}^2)\,645.16/10^4$ | $d$ mm |

**Diffusion**

| Quantity | Relation | Symbols and units |
|---|---|---|
| Fick's first law | $J=-D\,dC/dx$; linear: $J=D(C_1-C_2)/\Delta x$ | $J$ kg/(m$^2$s); $D$ m$^2$/s |
| Mass transferred | $m=JAt$ | |
| Fick's second law | $\partial C/\partial t=D\,\partial^2C/\partial x^2$ | |
| Semi-infinite, constant $C_s$ | $\dfrac{C_s-C_x}{C_s-C_0}=\operatorname{erf}\dfrac{x}{2\sqrt{Dt}}$ | $x$ m, $t$ s |
| Case depth, time | $x=2z\sqrt{Dt}$; $t=x^2/(4Dz^2)$; $x\propto\sqrt{Dt}$ | $z$ from erf table |
| Arrhenius | $D=D_0\exp(-Q_d/RT)$; $\ln D=\ln D_0-(Q_d/R)(1/T)$ | $Q_d$ J/mol; $R=8.314$ J/(mol$\cdot$K) |
| Two-point $Q_d$ | $Q_d=R\ln(D_2/D_1)/(1/T_1-1/T_2)$ | |
| Equal treatment | $D_1t_1=D_2t_2$ | |

**Error-function table.** $z$: 0.10, 0.20, 0.30, 0.35, 0.40, 0.50, 0.60, 0.70, 0.80, 0.90, 1.0, 1.5, 2.0 gives erf $z$: 0.1125, 0.2227, 0.3286, 0.3794, 0.4284, 0.5205, 0.6039, 0.6778, 0.7421, 0.7969, 0.8427, 0.9661, 0.9953.

**Constants.** $k=1.38\times10^{-23}$ J/K $=8.62\times10^{-5}$ eV/K; $R=8.314$ J/(mol$\cdot$K); 1 eV $=1.602\times10^{-19}$ J $=96.5$ kJ/mol; 1 in$^2$ $=645.16$ mm$^2$.

---

## Appendix B. Board traps

1. **Celsius in the exponent.** $T$ in every Arrhenius expression is absolute. 1000 deg C is 1273 K, not 1000.
2. **Units of $k$ and $R$.** $Q$ in eV pairs with $k=8.62\times10^{-5}$ eV/K, $Q$ in J/mol with $R=8.314$. A $Q_d$ given in kJ/mol must be multiplied by 1000 before using $R$.
3. **Vacancy count per cm$^3$ against m$^3$.** $N$ from density in g/cm$^3$ is per cm$^3$.
4. **Weight percent against atom percent.** A light solute has a much higher atom percent. Phase diagrams are normally in weight percent.
5. **Interstitial against substitutional.** Interstitial solutes are small (H, C, N, O); the board's standard case is carbon in iron. Carbon dissolves far more in FCC iron (2.14 wt%) than in BCC iron (0.022 wt%).
6. **Hume-Rothery is a rule of thumb.** Meeting all four rules gives complete solubility; failing one gives limited solubility. Cu-Ni is complete; Cu-Zn is extensive but limited.
7. **Edge against screw.** Edge: $\mathbf{b}\perp$ line. Screw: $\mathbf{b}\parallel$ line. Both are produced by shear and both glide on a plane containing the line and $\mathbf{b}$ (a pure screw can leave the plane by cross-slip).
8. **Schottky against Frenkel.** A Schottky defect is a missing ion **pair**; a Frenkel defect is a **vacancy-interstitial** pair of the same ion. The two are not interchangeable.
9. **Grain size number.** Larger $n$ is finer grain; the count is at 100X per square inch; the magnification correction is squared.
10. **Fine grain is not always better.** It raises strength and toughness at room temperature and lowers creep resistance at high temperature.
11. **Error-function form.** $C_s-C_x$ goes with $\operatorname{erf}$; $C_x-C_0$ goes with $1-\operatorname{erf}$. Take $x$ in metres.
12. **Square-root law.** Depth to a fixed concentration grows as $\sqrt t$: double the depth, four times the time. Doubling the temperature in kelvin is not doubling $D$.
13. **Case hardening names.** Carburizing and nitriding are not alternatives in temperature: carburizing is in the austenite range (900 to 950 deg C, quench needed), nitriding below A$_1$ (500 to 550 deg C, no quench). Cyaniding uses a cyanide salt bath; carbonitriding a gas.[^temps]
14. **Microscope appearance.** Ferrite is light; the fine cementite plates of pearlite look dark, and massive cementite in white iron looks white; the answer depends on which picture the question has in mind.
15. **Steady state against non-steady state.** A constant flux with fixed face concentrations uses Fick's first law; a profile that changes with time (carburizing) uses the second.

---

## Appendix C. Source index

No course deck or reviewer pages were available for this lesson. The pack was written from standard materials-science textbooks, cited by chapter title; page numbers were not checked and none is given.

| Source | Part used | Section |
|---|---|---|
| Callister and Rethwisch, chapter on Imperfections in Solids | point defects, solid solutions, composition conversion, dislocations, interfacial defects, microscopy, ASTM grain size | 1 to 5 |
| Callister and Rethwisch, chapter on Diffusion | mechanisms, Fick's laws, error-function solution, Arrhenius dependence, data table | 6 to 9 |
| Askeland, chapter on Imperfections in Atomic and Ionic Arrangements | defect classes, Hume-Rothery rules, Burgers vector, grain boundaries | 1 to 4 |
| Askeland, chapter on Atom and Ion Movements in Materials | diffusion mechanisms, Fick's laws, activation energy | 6 to 8 |
| Smith and Hashemi, chapters on Solidification and Solid-State Diffusion and on Crystalline Imperfections | twins, stacking faults, diffusion | 4, 6 |
| Faires, Design of Machine Elements, materials chapter | case-hardening definitions and temperatures | 9 |
| ASTM E112 | grain size number definition | 5 |

Property and diffusion data are the commonly printed textbook values (atomic radii, electronegativities, $D_0$, $Q_d$, shear modulus), rounded; the three textbooks differ in the third digit. Worked examples are board-style problems built on the relations of the sections, with every number computed in Python.

[^hr-limits]: The "limited" verdicts in the table are the outcome of the rules as listed; they are not exact. Aluminium dissolves up to about 9 wt% in copper (at 565 deg C) and silver in copper is limited to a few weight percent even at the eutectic temperature, so the verdict "limited" means short of complete solubility, not "no solubility". Only the pairs that meet all four rules (Cu with Ni, Pd and Pt) form solutions at every composition in the solid state. *(Callister, Imperfections)*

[^appearance]: The photographic appearance of a phase depends on etchant, illumination and magnification. A standard textbook micrograph of pearlite labels ferrite as the light phase and the thin cementite layers as mostly dark; at high magnification the cementite plates themselves can appear light against a darker ferrite. A question that asks for "the appearance of cementite" is answered from the source the question follows: dark for the lamellae of pearlite, white for the massive cementite of white cast iron. *(Callister, microstructure of iron-carbon alloys; reviewer convention)*

[^temps]: Case-hardening temperatures are quoted by Philippine reviewers in deg F: carburizing 1650 to 1750 deg F (899 to 954 deg C), nitriding about 900 to 1150 deg F (482 to 621 deg C) or 500 to 550 deg C, cyaniding about 1550 deg F (843 deg C). The ranges overlap with the textbook values in deg C. *(Faires, Materials)*
