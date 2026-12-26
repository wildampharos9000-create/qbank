---
type: drill-set
generated: drill_to_md
drill: mat-imperfections-and-diffusion-in
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Materials Science and Engineering
semester: 3rd Year - 2nd Semester
topic: "Imperfections and Diffusion in Solids"
companion: "[[Imperfections and Diffusion in Solids - Reviewer]]"
tags:
  - drill
---
# Imperfections and Diffusion in Solids - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Imperfections and Diffusion in Solids - Reviewer]].

## Formulas from memory

> [!question]- ID1F1. Atomic site density ($N$) and equilibrium vacancy concentration ($N_v$)
> $$N = \frac{N_A \rho}{A}, \qquad N_v = N \exp\left(-\frac{Q_v}{kT}\right)$$ with $N_A = 6.022 \times 10^{23}\text{ mol}^{-1}$, $\rho$ in $\text{g/cm}^3$, $A$ in $\text{g/mol}$ ($N$ in $\text{cm}^{-3}$; multiply by $10^6$ for $\text{m}^{-3}$), $k = 8.62 \times 10^{-5}\text{ eV/(atom}\cdot\text{K)}$ for $Q_v$ in eV/atom (or $R = 8.314\text{ J/(mol}\cdot\text{K)}$ for J/mol), and $T$ in K.

> [!question]- ID1F2. Binary alloy composition conversions: weight percent to atom percent ($C_1'$) and atom percent to weight percent ($C_1$)
> $$C_1' = \frac{C_1 A_2}{C_1 A_2 + C_2 A_1} \times 100, \qquad C_1 = \frac{C_1' A_1}{C_1' A_1 + C_2' A_2} \times 100$$ where $C_1, C_2$ are wt%, $C_1', C_2'$ are at%, and $A_1, A_2$ are atomic weights (g/mol).

> [!question]- ID1F3. Hume-Rothery atomic size factor limit and largest interstitial sphere radii in FCC and BCC lattices
> $$\frac{|r_{\text{solute}} - r_{\text{host}}|}{r_{\text{host}}} < 0.15 \quad (15\%)$$ For hard-sphere host radius $R$: FCC octahedral $= 0.414R$, FCC tetrahedral $= 0.225R$, BCC tetrahedral $= 0.291R$, BCC octahedral $= 0.155R$.

> [!question]- ID1F4. Burgers vector magnitude ($b$) and slip direction for FCC, BCC, and HCP crystals
> FCC: $b = \frac{a}{\sqrt{2}} \approx 0.707a$ along $\frac{a}{2}\langle 110\rangle$. BCC: $b = \frac{a\sqrt{3}}{2} \approx 0.866a$ along $\frac{a}{2}\langle 111\rangle$. HCP: $b = a$ along $\frac{a}{3}\langle 11\bar{2}0\rangle$.

> [!question]- ID1F5. Dislocation density ($\rho_d$), elastic line energy ($E_\ell$), and low-angle tilt boundary dislocation spacing ($D$)
> $$\rho_d = \frac{L}{V}, \qquad E_\ell \approx \frac{1}{2} G b^2, \qquad D \approx \frac{b}{\theta}$$ with $\rho_d$ in $\text{m}^{-2}$, $G$ in Pa, $b$ in m, $E_\ell$ in J/m, and misorientation $\theta$ in radians.

> [!question]- ID1F6. ASTM grain size number ($n$) at 100X and conversion from another magnification ($M$)
> $$N_{100} = 2^{n-1}, \qquad N_{100} = N_M \left(\frac{M}{100}\right)^2, \qquad n = 1 + \frac{\ln N_{100}}{\ln 2} = 1 + 3.322 \log_{10} N_{100}$$ where $N_{100}$ is the grain count per $\text{in}^2$ of a 100X micrograph.

> [!question]- ID1F7. Estimating ASTM grain size number ($n$) from mean grain diameter ($d$ in mm)
> $$\text{grains/mm}^2 = \frac{1}{d^2}, \qquad N_{100} = (\text{grains/mm}^2) \frac{645.16}{10^4}, \qquad n = 1 + \frac{\ln N_{100}}{\ln 2}$$ using $1\text{ in}^2 = 645.16\text{ mm}^2$.

> [!question]- ID1F8. Fick's first law for steady-state diffusion flux ($J$) and total mass transferred ($m$)
> $$J = -D \frac{dC}{dx} = D \frac{C_1 - C_2}{\Delta x}, \qquad m = J A t$$ with $D$ in $\text{m}^2/\text{s}$, $C$ in $\text{kg/m}^3$, $\Delta x$ in m, $J$ in $\text{kg/(m}^2\cdot\text{s)}$, area $A$ in $\text{m}^2$, and time $t$ in s.

> [!question]- ID1F9. Fick's second law and its error-function solution for a semi-infinite solid with constant surface concentration
> $$\frac{\partial C}{\partial t} = D \frac{\partial^2 C}{\partial x^2}, \qquad \frac{C_x - C_0}{C_s - C_0} = 1 - \operatorname{erf}\left(\frac{x}{2\sqrt{Dt}}\right) \iff \frac{C_s - C_x}{C_s - C_0} = \operatorname{erf}\left(\frac{x}{2\sqrt{Dt}}\right)$$

> [!question]- ID1F10. Case depth ($x$) and carburizing time ($t$) from the error-function argument $z = x / (2\sqrt{Dt})$
> $$x = 2 z \sqrt{Dt}, \qquad t = \frac{x^2}{4 D z^2}, \qquad x \propto \sqrt{Dt}$$ with $x$ in m, $D$ in $\text{m}^2/\text{s}$, and $t$ in s.

> [!question]- ID1F11. Arrhenius equation for diffusion coefficient ($D$) and its natural-log and base-10 log forms
> $$D = D_0 \exp\left(-\frac{Q_d}{RT}\right), \qquad \ln D = \ln D_0 - \frac{Q_d}{R}\left(\frac{1}{T}\right), \qquad \log_{10} D = \log_{10} D_0 - \frac{Q_d}{2.303 R}\left(\frac{1}{T}\right)$$ with $R = 8.314\text{ J/(mol}\cdot\text{K)}$, $Q_d$ in J/mol, and $T$ in K.

> [!question]- ID1F12. Activation energy ($Q_d$) from two temperatures and equal-$Dt$ heat-treatment time conversion
> $$Q_d = R \frac{\ln(D_2 / D_1)}{1/T_1 - 1/T_2}, \qquad D_1 t_1 = D_2 t_2 \implies t_2 = t_1 \frac{D_1}{D_2} = t_1 \exp\left[\frac{Q_d}{R}\left(\frac{1}{T_2} - \frac{1}{T_1}\right)\right]$$


## Problems with fresh numbers

### ID1P1

A metal has vacancy formation energy $Q_v = 0.90\text{ eV/atom}$, atomic weight $A = 52.0\text{ g/mol}$, and density $\rho = 8.8\text{ g/cm}^3$ at $950\text{ }^\circ\text{C}$. Use $N_A = 6.022 \times 10^{23}\text{ atoms/mol}$, $k = 8.62 \times 10^{-5}\text{ eV/(atom}\cdot\text{K)}$, and $T = T_C + 273\text{ K}$.

> [!question]- Part 1. Find the number of atomic sites per cubic metre $N$ (in $10^{28}\text{ m}^{-3}$).
> **Hint**
>
> $N = (N_A \rho / A) \times 10^6$
>
> **Work**
>
> $N = \frac{(6.022 \times 10^{23})(8.8)}{52.0} \times 10^6 = 10.19 \times 10^{28}\text{ m}^{-3}$
>
> **Answer:** $N = 10.19$ x 10^28 m^-3

> [!question]- Part 2. Find the equilibrium vacancy fraction $N_v / N$ (in $10^{-4}$) and the equilibrium vacancy concentration $N_v$ (in $10^{25}\text{ m}^{-3}$).
> **Hint**
>
> $N_v / N = \exp(-Q_v / (kT))$, then $N_v = N(N_v / N)$.
>
> **Work**
>
> $T = 1223\text{ K}$; $\frac{N_v}{N} = \exp\left(-\frac{0.90}{8.62 \times 10^{-5}(1223)}\right) = 1.96 \times 10^{-4}$; $N_v = (10.19 \times 10^{28})(1.96 \times 10^{-4}) = 2.00 \times 10^{25}\text{ m}^{-3}$
>
> **Answer:** $N_v/N = 1.961$ x 10^-4; $N_v = 1.998$ x 10^25 m^-3

### ID1P2

Use atomic weights $A_{\text{C}} = 12.011\text{ g/mol}$, $A_{\text{Fe}} = 55.845\text{ g/mol}$, and $A_{\text{Cr}} = 51.996\text{ g/mol}$ to convert two iron-based alloy compositions.

> [!question]- Part 1. Convert a plain carbon steel with $0.95\text{ wt\% C}$ (balance Fe) to atom percent carbon.
> **Hint**
>
> $C_1' = \frac{C_1 A_2}{C_1 A_2 + C_2 A_1} \times 100$
>
> **Work**
>
> $C_{\text{C}}' = \frac{(0.95)(55.845)}{(0.95)(55.845) + (99.05)(12.011)} \times 100 = 4.27\text{ at\%}$
>
> **Answer:** $C'_C = 4.269$ at%

> [!question]- Part 2. Convert an iron-chromium alloy with $19\text{ at\% Cr}$ (balance Fe) to weight percent chromium.
> **Hint**
>
> $C_1 = \frac{C_1' A_1}{C_1' A_1 + C_2' A_2} \times 100$
>
> **Work**
>
> $C_{\text{Cr}} = \frac{(19)(51.996)}{(19)(51.996) + (81)(55.845)} \times 100 = 17.93\text{ wt\%}$
>
> **Answer:** $C_Cr = 17.93$ wt%

### ID1P3

An annealed FCC metal has lattice parameter $a = 0.355\text{ nm}$, shear modulus $G = 80\text{ GPa}$, and dislocation density $\rho_d = 13 \times 10^{10}\text{ m}^{-2}$.

> [!question]- Part 1. Find the magnitude of the Burgers vector $b$ in nm.
> **Hint**
>
> For an FCC crystal, $b = a / \sqrt{2}$.
>
> **Work**
>
> $b = \frac{0.355}{\sqrt{2}} = 0.2510\text{ nm}$
>
> **Answer:** $b = 0.2510$ nm

> [!question]- Part 2. Estimate the elastic energy per unit length of dislocation line $E_\ell = \frac{1}{2} G b^2$ in $\text{nJ/m}$ ($10^{-9}\text{ J/m}$).
> **Hint**
>
> With $G$ in GPa ($10^9\text{ Pa}$) and $b$ in nm ($10^{-9}\text{ m}$), $E_\ell = 0.5 G b^2 \times 10^{-9}\text{ J/m}$.
>
> **Work**
>
> $E_\ell = 0.5(80)(0.2510)^2 = 2.52\text{ nJ/m}$
>
> **Answer:** $E_l = 2.520$ nJ/m

> [!question]- Part 3. Find the total dislocation line length $L$ (in km) inside a $3.5\text{ cm}^3$ specimen.
> **Hint**
>
> $L = \rho_d V$ with $1\text{ cm}^3 = 10^{-6}\text{ m}^3$.
>
> **Work**
>
> $L = (13 \times 10^{10}\text{ m}^{-2})(3.5 \times 10^{-6}\text{ m}^3) = 455.0\text{ km}$
>
> **Answer:** $L = 455.0$ km

### ID1P4

Determine ASTM grain size numbers for two steel samples using $N_{100} = 2^{n-1}$ and $1\text{ in}^2 = 645.16\text{ mm}^2$.

> [!question]- Part 1. Sample A shows $62$ grains per $\text{in}^2$ on a micrograph taken at $100\text{X}$ magnification. Find the equivalent 100X count $N_{100}$ and ASTM grain size number $n$.
> **Hint**
>
> $N_{100} = N_M (M/100)^2$, then $n = 1 + \ln(N_{100})/\ln 2$.
>
> **Work**
>
> $N_{100} = 62(100/100)^2 = 62.00\text{ grains/in}^2$; $n = 1 + \frac{\ln(62.00)}{\ln 2} = 6.95$
>
> **Answer:** $N_100 = 62.00$ grains/in^2; $n = 6.954$

> [!question]- Part 2. Sample B has a mean grain diameter $d = 0.070\text{ mm}$. Estimate its ASTM grain size number $n$ from the area per grain ($1/d^2$).
> **Hint**
>
> Grains/mm$^2 = 1/d^2$; $N_{100} = (\text{grains/mm}^2)(645.16)/10^4$.
>
> **Work**
>
> $\text{grains/mm}^2 = 1/(0.070)^2 = 204.1$; $N_{100} = 204.1(645.16/10^4) = 13.17$; $n = 1 + \frac{\ln(13.17)}{\ln 2} = 4.72$
>
> **Answer:** $n_est = 4.719$

### ID1P5

A $4.5\text{ mm}$ thick wall of BCC ($\alpha$) iron operates at steady state at $470\text{ }^\circ\text{C}$. Carbon concentration is $1.8\text{ kg/m}^3$ on the rich face and $0.2\text{ kg/m}^3$ on the lean face. For carbon in $\alpha$-Fe, $D_0 = 6.2 \times 10^{-7}\text{ m}^2/\text{s}$ and $Q_d = 80\text{ kJ/mol}$ (use $R = 8.314\text{ J/(mol}\cdot\text{K)}$ and $T = T_C + 273\text{ K}$).

> [!question]- Part 1. Find the diffusion coefficient $D$ (in $10^{-12}\text{ m}^2/\text{s}$) at $470\text{ }^\circ\text{C}$.
> **Hint**
>
> $D = D_0 \exp(-Q_d / (RT))$ with $Q_d = 80{,}000\text{ J/mol}$.
>
> **Work**
>
> $T = 743\text{ K}$; $D = (6.2 \times 10^{-7}) \exp\left(-\frac{80{,}000}{8.314(743)}\right) = 1.47 \times 10^{-12}\text{ m}^2/\text{s}$
>
> **Answer:** $D = 1.472$ x 10^-12 m^2/s

> [!question]- Part 2. Find the steady-state diffusion flux $J$ (in $10^{-10}\text{ kg/(m}^2\cdot\text{s)}$).
> **Hint**
>
> $J = D (C_1 - C_2) / \Delta x$ with $\Delta x$ in m.
>
> **Work**
>
> $J = (1.47 \times 10^{-12}) \frac{1.8 - 0.2}{4.5 \times 10^{-3}} = 5.23 \times 10^{-10}\text{ kg/(m}^2\cdot\text{s)}$
>
> **Answer:** $J = 5.235$ x 10^-10 kg/(m^2*s)

> [!question]- Part 3. Find the total mass of carbon (in mg) passing through $2.0\text{ m}^2$ of wall in $5$ day(s).
> **Hint**
>
> $m = J A t$ with $1\text{ day} = 86{,}400\text{ s}$ and $1\text{ kg} = 10^6\text{ mg}$.
>
> **Work**
>
> $m = (5.23 \times 10^{-10})(2.0)(5 \times 86{,}400) \times 10^6 = 452.3\text{ mg}$
>
> **Answer:** $m = 452.3$ mg

### ID1P6

A substitutional solute has diffusivity $D_1 = 1.65 \times 10^{-15}\text{ m}^2/\text{s}$ at $T_1 = 1025\text{ K}$ and $D_2 = 9.5 \times 10^{-14}\text{ m}^2/\text{s}$ at $T_2 = 1225\text{ K}$. Use $R = 8.314\text{ J/(mol}\cdot\text{K)}$.

> [!question]- Part 1. Find the activation energy for diffusion $Q_d$ in kJ/mol.
> **Hint**
>
> $Q_d = R \frac{\ln(D_2 / D_1)}{1/T_1 - 1/T_2}$
>
> **Work**
>
> $Q_d = 8.314 \frac{\ln(9.5 \times 10^{-14} / (1.65 \times 10^{-15}))}{1/1025 - 1/1225} \times 10^{-3} = 211.6\text{ kJ/mol}$
>
> **Answer:** $Q_d = 211.6$ kJ/mol

> [!question]- Part 2. Find the pre-exponential constant $D_0$ (in $10^{-5}\text{ m}^2/\text{s}$).
> **Hint**
>
> $D_0 = D_1 / \exp(-Q_d / (RT_1))$
>
> **Work**
>
> $D_0 = \frac{1.65 \times 10^{-15}}{\exp(-211.6 \times 1000 / (8.314 \times 1025))} = 9.98 \times 10^{-5}\text{ m}^2/\text{s}$
>
> **Answer:** $D_0 = 9.976$ x 10^-5 m^2/s

> [!question]- Part 3. Find the diffusivity $D$ (in $10^{-15}\text{ m}^2/\text{s}$) at the midpoint temperature $T_3 = 1,125.0\text{ K}$.
> **Hint**
>
> $D(T_3) = D_0 \exp(-Q_d / (RT_3))$
>
> **Work**
>
> $D(1,125.0\text{ K}) = (9.98 \times 10^{-5}) \exp\left(-\frac{211.6 \times 1000}{8.314(1,125.0)}\right) = 14.99 \times 10^{-15}\text{ m}^2/\text{s}$
>
> **Answer:** $D(T_3) = 14.99$ x 10^-15 m^2/s

### ID1P7

A steel gear with initial carbon content $C_0 = 0.15\text{ wt\% C}$ is carburized at $950\text{ }^\circ\text{C}$ in an atmosphere holding the surface at $C_s = 1.10\text{ wt\% C}$. For carbon in $\gamma$-Fe, $D_0 = 2.3 \times 10^{-5}\text{ m}^2/\text{s}$ and $Q_d = 148\text{ kJ/mol}$ (use $R = 8.314\text{ J/(mol}\cdot\text{K)}$ and $T = T_C + 273.15\text{ K}$). Table value: $\operatorname{erf}(0.50) = 0.5205$.

> [!question]- Part 1. Find the diffusion coefficient $D$ (in $10^{-11}\text{ m}^2/\text{s}$) at $950\text{ }^\circ\text{C}$.
> **Hint**
>
> $D = D_0 \exp(-Q_d / (RT))$ with $Q_d = 148{,}000\text{ J/mol}$.
>
> **Work**
>
> $T = 1,223.15\text{ K}$; $D = (2.3 \times 10^{-5}) \exp\left(-\frac{148{,}000}{8.314(1,223.15)}\right) = 1.10 \times 10^{-11}\text{ m}^2/\text{s}$
>
> **Answer:** $D = 1.099$ x 10^-11 m^2/s

> [!question]- Part 2. Find the carburizing time $t$ (in hours) required for the carbon content at depth $x = 0.50\text{ mm}$ to reach $C_x = 0.61\text{ wt\% C}$.
> **Hint**
>
> Check $(C_s - C_x)/(C_s - C_0) = \operatorname{erf}(z) = 0.5205$, so $z = 0.50$, then $t = x^2 / (4 D z^2)$.
>
> **Work**
>
> $\frac{1.10 - 0.61}{1.10 - 0.15} = 0.5205 = \operatorname{erf}(0.50)$; $t = \frac{(0.50 \times 10^{-3})^2}{4(1.10 \times 10^{-11})(0.50)^2} \div 3600 = 6.32\text{ h}$
>
> **Answer:** $t = 6.317$ h

### ID1P8

A carburizing cycle produces the required carbon profile in $t_1 = 16\text{ h}$ at $875\text{ }^\circ\text{C}$. The furnace temperature is raised to $950\text{ }^\circ\text{C}$ to shorten the cycle while keeping the exact same case profile. Use $Q_d = 148\text{ kJ/mol}$, $R = 8.314\text{ J/(mol}\cdot\text{K)}$, and $T = T_C + 273.15\text{ K}$.

> [!question]- Part 1. Find the diffusivity ratio $D_2 / D_1$.
> **Hint**
>
> $D_2 / D_1 = \exp[(Q_d / R)(1/T_1 - 1/T_2)]$
>
> **Work**
>
> $\frac{D_2}{D_1} = \exp\left[\frac{148 \times 1000}{8.314}\left(\frac{1}{1,148.15} - \frac{1}{1,223.15}\right)\right] = 2.587$
>
> **Answer:** $D_2/D_1 = 2.587$

> [!question]- Part 2. Find the required carburizing time $t_2$ (in hours) at $950\text{ }^\circ\text{C}$ and the percent change in cycle time.
> **Hint**
>
> Equal profile means $D_1 t_1 = D_2 t_2$, so $t_2 = t_1 / (D_2 / D_1)$.
>
> **Work**
>
> $t_2 = \frac{16}{2.587} = 6.18\text{ h}$; $\%\Delta t = \frac{6.18 - 16}{16} \times 100 = -61.4\%$
>
> **Answer:** $t_2 = 6.184$ h; $% change = -61.35$ %


## Terms

> [!question]- ID1T1. Crystalline imperfection and its four geometric classes (0D, 1D, 2D, 3D)
> A departure from the regular periodic lattice. Point (0D): vacancy, self-interstitial, impurity. Line (1D): edge, screw, mixed dislocations. Interfacial (2D): external surface, grain boundary, twin boundary, stacking fault, phase boundary. Bulk (3D): voids, cracks, inclusions, precipitates.

> [!question]- ID1T2. Vacancy vs. self-interstitial
> A vacancy is a missing host atom on a lattice site (present in all crystals above 0 K). A self-interstitial is a host atom squeezed into an open space between lattice sites, causing severe local distortion and having a much higher formation energy.

> [!question]- ID1T3. Substitutional solid solution vs. interstitial solid solution
> In a substitutional solid solution, solute atoms of similar size replace host atoms on lattice sites (e.g., Cu-Ni, Cu-Zn). In an interstitial solid solution, small atoms (H, C, N, O) sit in the holes between host atoms (e.g., carbon in iron).

> [!question]- ID1T4. Hume-Rothery rules for complete substitutional solid solubility
> Four empirical conditions: (1) atomic radius difference under 15%, (2) same crystal structure, (3) similar electronegativity, and (4) solute valence equal to or higher than the solvent. Classic complete-solubility pair: Cu-Ni.

> [!question]- ID1T5. Schottky defect vs. Frenkel defect (ionic crystals)
> A Schottky defect is a charge-balanced missing cation-anion vacancy pair. A Frenkel defect is a cation vacancy paired with a cation interstitial (a small cation shifts into a nearby hole; total ion count is unchanged).

> [!question]- ID1T6. Dislocation (edge, screw, mixed) and Burgers vector ($\mathbf{b}$)
> A 1D line defect of severe atomic misfit bounding the slipped region of a slip plane. Edge: extra half-plane, $\mathbf{b} \perp$ line. Screw: spiraling planes, $\mathbf{b} \parallel$ line. Mixed: oblique angle. The Burgers vector $\mathbf{b}$ is the closing vector of a Burgers circuit around the line.

> [!question]- ID1T7. Grain, grain boundary, and twin boundary
> A grain is one single crystal inside a polycrystal. A grain boundary is the thin disordered interface between grains of different orientation. A twin boundary is a special planar boundary across which the lattice on one side is the mirror image of the other.

> [!question]- ID1T8. Stacking fault, phase boundary, and bulk (volume) defects
> A stacking fault is an error in the stacking sequence of close-packed planes (e.g., ABCABC in FCC). A phase boundary separates two phases of different structure or composition. Bulk defects are 3D features: harmful pores, cracks, and inclusions, or strengthening precipitates.

> [!question]- ID1T9. Optical microscope, SEM, TEM, and common steel etchants (nital and picral)
> Optical microscope resolves grains and phases (~0.2 micrometre) on polished, etched surfaces; SEM resolves fracture surfaces and topography (~3 nm); TEM passes electrons through a thin foil to resolve dislocations (~0.15 nm). Steel etchants: nital (2% $\text{HNO}_3$ in alcohol) and picral (5% picric acid in alcohol).

> [!question]- ID1T10. Vacancy (substitutional) diffusion vs. interstitial diffusion
> Vacancy diffusion moves substitutional or host atoms by exchanging places with adjacent vacancies (slow, high $Q_d$). Interstitial diffusion moves small atoms (H, C, N, O) directly between open interstitial holes without needing vacancies (much faster, lower $Q_d$).

> [!question]- ID1T11. Carburizing vs. nitriding
> Carburizing diffuses carbon into low-carbon steel (0.10 to 0.25% C) in the austenite range (900 to 950 deg C, pack/gas/liquid) and requires quenching to reach 55 to 60 HRC. Nitriding diffuses nitrogen from ammonia gas at 500 to 550 deg C (below $A_1$) into nitride-forming alloy steels (Nitralloy) with no quench needed.

> [!question]- ID1T12. Cyaniding, carbonitriding, calorizing, decarburization, and homogenizing
> Cyaniding adds C and N from a molten cyanide bath (~845 deg C, quenched). Carbonitriding adds C and N from a gas atmosphere (700 to 900 deg C, quenched). Calorizing diffuses Al for high-temperature oxidation resistance. Decarburization is unwanted surface carbon loss. Homogenizing holds a casting below solidus to remove chemical segregation (coring).


## Theory check

> [!question]- ID1C1. Why can equilibrium vacancies never be reduced to zero in a crystal above 0 K, and what does quenching do?
> Creating a vacancy costs energy $Q_v$ but increases configurational entropy, so free energy is minimized at a non-zero fraction $N_v/N = \exp(-Q_v/kT)$. Slow cooling lets excess vacancies leave at surfaces and grain boundaries, while quenching traps the high-temperature vacancy concentration.

> [!question]- ID1C2. Why does carbon dissolve about 100 times more in FCC $\gamma$-Fe than in BCC $\alpha$-Fe, yet diffuse faster in BCC $\alpha$-Fe?
> Solubility depends on interstitial hole size: the FCC octahedral hole ($0.053\text{ nm}$) is larger than the BCC hole ($0.036\text{ nm}$), giving 2.14 wt% C vs. 0.022 wt% C. Diffusion rate depends on the jump barrier: BCC is a more open lattice with a lower activation energy ($80$ vs. $148\text{ kJ/mol}$).

> [!question]- ID1C3. Why is the measured yield strength of a pure annealed metal roughly 1000 times lower than its theoretical shear strength?
> Plastic deformation does not shear whole atomic planes at once. Instead, dislocations glide step by step across the slip plane, breaking and reforming only one row of atomic bonds at a time under a much smaller shear stress.

> [!question]- ID1C4. How does the Burgers vector orient relative to an edge vs. screw dislocation line, and can a dislocation end inside a perfect crystal?
> For an edge dislocation $\mathbf{b} \perp$ line; for a screw dislocation $\mathbf{b} \parallel$ line; mixed segments lie at oblique angles. A dislocation line cannot end inside a crystal: it must terminate at a free surface or grain boundary, branch into other dislocations, or close as a loop.

> [!question]- ID1C5. Why does grain refinement strengthen metals at room temperature but hurt creep resistance at high temperature?
> At ordinary temperatures, grain boundaries obstruct dislocation slip, raising yield strength, hardness, and toughness. At high temperatures, grain boundaries slide and act as fast diffusion paths, so fine grains creep faster than coarse-grained or single-crystal metals.

> [!question]- ID1C6. How does increasing ASTM grain size number $n$ change grain count and grain diameter?
> Larger $n$ means finer grains. Each increase of $n$ by 1 doubles the number of grains per square inch at 100X ($N_{100} = 2^{n-1}$) and reduces mean grain diameter by $\sqrt{2}$; raising $n$ by 4 halves the grain diameter.

> [!question]- ID1C7. Why is interstitial diffusion much faster than substitutional (vacancy) diffusion?
> Interstitial solutes are small and jump directly into abundant empty interstitial sites with a low activation energy $Q_d$. Substitutional atoms must wait for an adjacent vacancy and overcome a larger energy barrier, making carbon in $\alpha$-Fe at 700 deg C roughly 3 million times faster than iron self-diffusion.

> [!question]- ID1C8. In carburizing under Fick's second law, how much longer does it take to double the case depth at the same temperature?
> Because a fixed target concentration tracks constant $x / (2\sqrt{Dt})$, case depth scales as $x \propto \sqrt{Dt}$ (so $t \propto x^2$). Doubling the case depth requires four times the carburizing time.

> [!question]- ID1C9. Why does nitriding require no quench while carburizing does, and what are short-circuit diffusion paths?
> Nitriding runs at 500 to 550 deg C (below $A_1$), so no austenite forms and hardness comes directly from alloy nitrides with minimal distortion; carburizing adds carbon in the austenite range and needs a quench to form hard martensite. Grain boundaries, dislocations, and free surfaces are short-circuit paths with faster diffusion than the bulk lattice, especially at low temperatures.
