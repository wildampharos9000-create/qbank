## 5. Microscopy and grain size

### 5.1 Why a microstructure is examined

**Microstructure** is the arrangement of grains, phases and defects visible under a microscope. The properties of a metal depend on it as much as on its composition, so metallography (the examination of polished and etched sections) is the routine test for heat treatment, grain size, decarburization depth, inclusions and failure origin.

![[4.2-11-microscopy-resolution.png|560]]
*Fig. 7. Smallest feature each instrument resolves, against the sizes of the structural features. The eye cannot see grains below about 0.1 mm; the optical microscope sees grains and phases; the SEM sees fracture surfaces and fine precipitates; only the TEM resolves dislocations and atom columns. Representative values. (Callister, Imperfections)*

| Instrument | Principle | Typical limit and use |
|---|---|---|
| **Optical (light) microscope** | reflected light from a polished, etched surface (reflection mode for opaque metals) | magnification to about 2,000 times, resolution about 0.2 micrometre; grains, phases, inclusions, grain size |
| **Scanning electron microscope (SEM)** | a focused electron beam scans the surface; secondary or backscattered electrons form the image | high depth of field; magnification to about 10$^5$; **fracture surfaces**, surface topography, composition by X-ray analysis |
| **Transmission electron microscope (TEM)** | an electron beam passes through a **thin foil** (a few hundred nm); the image is the transmitted, diffracted beam | highest resolution, to atomic scale in high-resolution mode; **dislocations, precipitates, stacking faults, fine phases** |
| Scanning probe (AFM, STM) | a sharp tip senses the surface | atomic-scale topography |

> [!tip] Quick fact
> - **Light microscope:** polished and etched opaque surface, grains and phases. **SEM:** surface and fracture topography. **TEM:** thin foil, sees **dislocations**.
> - An electron microscope's resolution is better than a light microscope's because the **wavelength** of the electrons is far shorter than that of visible light.
> - Optical metallography: the specimen is **cut, mounted, ground, polished, etched** and then viewed.

### 5.2 Etching

A polished metal surface is a featureless mirror. An **etchant** attacks the surface selectively, and the contrast makes the structure visible.

- **Grain boundaries** are attacked faster (higher energy), so they appear as dark lines.
- **Different grains** are attacked at different rates according to their orientation, so they differ in brightness.
- **Different phases** are attacked at different rates or take different colors.

Common etchants for steel are **nital** (2 % nitric acid in ethyl alcohol) and **picral** (5 % picric acid in ethyl alcohol); both are used for medium- and high-carbon steel, pearlitic steel and cast iron, and picral resolves the pearlite lamellae best. Typical appearances under the light microscope: **ferrite is the light phase**, **pearlite** shows a fine lamellar fingerprint pattern in which the thin cementite layers mostly appear dark, **massive cementite** (white cast iron) appears white, and **graphite** in gray cast iron is seen as dark flakes even in the unetched section.[^appearance]

### 5.3 The ASTM grain size number

Grain size is reported as the **ASTM grain size number** $n$ (also written $G$), set by the standard ASTM E112. The definition counts grains on a micrograph.

> [!info] ASTM grain size number
> $$N=2^{\,n-1}$$
>
> $N$ is the number of grains per **square inch** in a micrograph taken at a magnification of **100 times** (100X), of the picture. $n$ is the ASTM grain size number, a whole number for the specification and a decimal when computed from a count.
>
> **A larger $n$ means more, smaller grains.** $n$ runs from 1 (coarse) to about 10 or more (fine).
>
> If the picture is taken at another magnification $M$, the count in 1 in$^2$ of the picture is converted to the 100X count by
>
> $$N_{100}=N_M\left(\frac{M}{100}\right)^2 \qquad\text{then}\qquad n=1+\frac{\ln N_{100}}{\ln 2}=1+3.322\log_{10}N_{100}$$
>
> *(Callister, Imperfections; ASTM E112)*

Each increase of $n$ by one **doubles** the number of grains per unit area. The grain diameter then falls by $\sqrt2$, so a rise of four numbers halves the diameter. Because 1 in$^2$ at 100X is $10^{-4}$ in$^2$ of real specimen, one grain per square inch at 100X is $10^4$ grains per in$^2$ on the specimen or $15.5$ grains/mm$^2$.

![[4.2-06-astm-grain-size.png|480]]
*Fig. 8. ASTM grain size number against the 100X count (left axis) and the approximate mean grain diameter (right axis, $d\approx1/\sqrt{\text{grains per mm}^2}$). Computed.*

| ASTM $n$ | $N$ at 100X (grains/in$^2$) | Grains per mm$^2$ on the specimen | Mean diameter (mm), approx. |
|---|---|---|---|
| 1 | 1 | 15.5 | 0.254 |
| 2 | 2 | 31.0 | 0.180 |
| 3 | 4 | 62.0 | 0.127 |
| 4 | 8 | 124 | 0.090 |
| 5 | 16 | 248 | 0.064 |
| 6 | 32 | 496 | 0.045 |
| 7 | 64 | 992 | 0.032 |
| 8 | 128 | 1,984 | 0.022 |

> [!example] Worked Example 5. ASTM grain size from a count (board-style, definition of ASTM E112 as in Callister, Imperfections)
> (a) A micrograph taken at 100X shows 45 grains in 1 in$^2$. Find the ASTM grain size number. (b) A micrograph at 85X shows 50 grains in 1 in$^2$. Find $n$. (c) A steel has a mean grain diameter of 0.050 mm. Estimate $n$ from the area per grain.
>
> **(a)** $N=2^{n-1}$, so $n=1+\ln 45/\ln 2=1+3.807/0.6931=1+5.492=6.49$.
>
> **(b)** Convert to 100X: $N_{100}=50(85/100)^2=50(0.7225)=36.1$ grains/in$^2$.
>
> $n=1+\ln36.1/\ln2=1+5.175=6.17$
>
> **(c)** Treat each grain as occupying $d^2$: grains per mm$^2$ on the specimen $=1/d^2=1/0.050^2=400$. Convert to the 100X count per in$^2$ of picture: $N_{100}=400\times645.16/10^4=25.8$ (since $1\ \text{in}^2=645.16\ \text{mm}^2$ and the picture is magnified $10^2$ in each direction).
>
> $n=1+\ln25.8/\ln2=1+4.69=5.69$
>
> > [!success] Answer
> > (a) $n=6.5$. (b) $n=6.2$. (c) $n\approx5.7$. The estimate in (c) is approximate; the standard also allows the intercept method (mean number of grains crossed by a test line) and a comparison chart.

> [!warning] Convention check
> The textbook definition counts grains per square **inch** at **100X**. The magnification factor is squared because it acts on both dimensions. A count at 50X in 1 in$^2$ must be **multiplied** by $(50/100)^2=0.25$ to give the 100X count, not divided.

---

## 6. Diffusion: what it is and how atoms move

> [!info] Diffusion
> **Diffusion** is the transport of atoms (or molecules) through a material by thermally activated atomic motion, in solid, liquid or gas. In a solid the net motion is from a region of high concentration to one of low, tending to remove the concentration difference.
>
> - **Self-diffusion:** atoms of a pure metal change places with their own kind (observed with a radioactive tracer). No net mass moves.
> - **Interdiffusion (impurity diffusion):** atoms of one metal diffuse into another; the concentration profile smooths.
>
> *(Callister, Diffusion; Askeland, Atom Movements)*

Diffusion is the mechanism behind carburizing, nitriding, homogenizing of castings, precipitation, creep at high temperature, sintering, and oxidation of metals.

**Two atomic mechanisms** operate in crystals.

> [!info] Vacancy (substitutional) diffusion
> An atom moves from its lattice site into an **adjacent vacancy**. The vacancy moves the other way. Therefore the rate depends on (i) the number of vacancies and (ii) the energy to move an atom, which includes pushing between neighbours. Self-diffusion and the diffusion of **substitutional** impurities in metals take place this way.

> [!info] Interstitial diffusion
> A small atom jumps from one **interstitial site** to a neighbouring one without displacing a host atom and without needing a vacancy. Carbon, nitrogen, hydrogen and oxygen in metals diffuse in this way.
>
> *(Callister, Diffusion)*

![[4.2-07-diffusion-mechanisms.png|620]]
*Fig. 9. (a) Vacancy diffusion: the atom and the vacancy exchange places. (b) Interstitial diffusion: a small atom hops between interstitial sites. Schematic. (Callister, Diffusion)*

**Interstitial diffusion is much faster than vacancy diffusion**, for two reasons. There are many more empty interstitial sites than vacancies, and a small atom needs less energy to move. The effect is large: at 700 deg C in BCC iron the diffusion coefficient of carbon is about **3 million times** that of iron (Section 8, Example 7). That is why carbon can be added to a steel surface in hours (Section 9) while the iron atoms stay where they are.

> [!tip] Quick fact
> - **Vacancy mechanism:** substitutional atoms, self-diffusion, needs vacancies, slower.
> - **Interstitial mechanism:** small atoms (C, N, H, O), no vacancy needed, **faster**.
> - Vacancy concentration rises exponentially with temperature, so **substitutional diffusion is very strongly temperature dependent**.
> - Diffusion in **BCC** iron is faster than in **FCC** iron for both the host and the solute, because BCC is less densely packed (APF 0.68 against 0.74).

---

## 7. Fick's laws

### 7.1 Fick's first law: steady-state diffusion

> [!info] Diffusion flux and Fick's first law
> The **diffusion flux** $J$ is the mass (or number of atoms) crossing unit area perpendicular to the direction of motion per unit time.
>
> Units: kg/(m$^2\cdot$s) or atoms/(m$^2\cdot$s).
>
> **Steady state** means the flux does not change with time, so the concentration profile does not change either. **Fick's first law:**
>
> $$J=-D\frac{dC}{dx}$$
>
> $D$ is the **diffusion coefficient** (diffusivity), m$^2$/s; $C$ is concentration, kg/m$^3$ or atoms/m$^3$; $dC/dx$ is the **concentration gradient**. The minus sign says the flux runs **down** the gradient, from high to low concentration. For a linear profile between two faces a distance $\Delta x$ apart,
>
> $$J=-D\frac{C_2-C_1}{x_2-x_1}=D\frac{C_1-C_2}{\Delta x}$$
>
> *(Callister, Diffusion; Askeland, Atom Movements)*

The law is the diffusion analogue of heat conduction ($q=-k\,dT/dx$) and of the flow of electric current. A real steady state requires a constant source and sink: gas at fixed pressure on each face of a thin membrane, or a carburizing atmosphere on one side of a pipe wall and a vacuum on the other.

![[4.2-08-steady-state-profile.png|480]]
*Fig. 10. Steady-state diffusion through a wall: a straight concentration profile, a constant flux down the gradient. Numbers of Example 6. Computed.*

> [!example] Worked Example 6. Steady-state flux of carbon through an iron wall (board-style, relation of Callister, Diffusion)
> A 5.0 mm thick wall of BCC ($\alpha$) iron separates a carbon-rich gas from a carbon-poor gas at 500 deg C. The carbon concentration in the iron is 1.2 kg/m$^3$ at one face and 0.8 kg/m$^3$ at the other. At 500 deg C the diffusion coefficient of carbon in $\alpha$-iron is $D=D_0\exp(-Q_d/RT)$ with $D_0=6.2\times10^{-7}$ m$^2$/s and $Q_d=80$ kJ/mol. Find the flux and the mass of carbon passing through 2.0 m$^2$ of wall in one day.
>
> **Basis.** Steady state; linear profile; $T=773$ K; $R=8.314$ J/(mol$\cdot$K).
>
> **Step 1. Diffusion coefficient.**
>
> $D=(6.2\times10^{-7}\ \text{m}^2/\text{s})\exp\left[-\dfrac{80{,}000\ \text{J/mol}}{(8.314\ \text{J/mol}\cdot\text{K})(773\ \text{K})}\right]=(6.2\times10^{-7})\exp(-12.45)$
>
> $D=2.43\times10^{-12}\ \text{m}^2/\text{s}$
>
> **Step 2. Flux.**
>
> $J=D\dfrac{C_1-C_2}{\Delta x}=(2.43\times10^{-12})\dfrac{1.2-0.8\ \text{kg/m}^3}{0.0050\ \text{m}}=1.95\times10^{-10}\ \text{kg/(m}^2\cdot\text{s)}$
>
> **Step 3. Mass in one day through 2.0 m$^2$.**
>
> $m=JAt=(1.95\times10^{-10})(2.0\ \text{m}^2)(86{,}400\ \text{s})=3.37\times10^{-5}\ \text{kg}$
>
> > [!success] Answer
> > $J\approx1.95\times10^{-10}$ kg/(m$^2\cdot$s); about 0.034 g of carbon per day through 2 m$^2$. Doubling the wall thickness halves the flux.

### 7.2 Fick's second law: non-steady-state diffusion

In nearly all practical cases (carburizing a gear, homogenizing a casting) the concentration at a point changes with time. The rate of change of concentration is set by the **second law**:

> [!info] Fick's second law
> $$\frac{\partial C}{\partial t}=D\frac{\partial^2C}{\partial x^2}\qquad\text{(for }D\text{ independent of composition)}$$
>
> It follows from the first law and conservation of mass. Its solution depends on the boundary conditions. For a **semi-infinite solid** whose surface is held at a **constant surface concentration** $C_s$ from $t=0$, with a uniform initial concentration $C_0$, the solution is
>
> $$\frac{C_x-C_0}{C_s-C_0}=1-\operatorname{erf}\left(\frac{x}{2\sqrt{Dt}}\right)$$
>
> $C_x$ is the concentration at depth $x$ after time $t$; $\operatorname{erf}$ is the **Gaussian error function**. Equivalently $\dfrac{C_s-C_x}{C_s-C_0}=\operatorname{erf}\left(\dfrac{x}{2\sqrt{Dt}}\right)$.
>
> *(Callister, Diffusion; Askeland, Atom Movements)*

The conditions: before diffusion starts, the solute is uniform at $C_0$ ($C=C_0$ for $0\le x\le\infty$ at $t=0$); the surface is kept at $C_s$ for $t>0$ ($x=0$); and the solid is thick enough that the far end stays at $C_0$.

**Using the error function.** The function $\operatorname{erf}(z)$ is tabulated; it rises from 0 at $z=0$ to 1 at large $z$ (0.99 at $z=1.8$). The board uses a short table with interpolation.

| $z$ | 0 | 0.10 | 0.20 | 0.30 | 0.35 | 0.40 | 0.50 | 0.60 | 0.70 | 0.80 | 0.90 | 1.0 | 1.5 | 2.0 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| erf $z$ | 0 | 0.1125 | 0.2227 | 0.3286 | 0.3794 | 0.4284 | 0.5205 | 0.6039 | 0.6778 | 0.7421 | 0.7969 | 0.8427 | 0.9661 | 0.9953 |

**The one fact that makes the law useful.** Everything in the solution depends on the single combination $x/(2\sqrt{Dt})$. Therefore **any fixed concentration $C_x$ is found at a depth where $x/(2\sqrt{Dt})$ has a fixed value**, so

$$\frac{x^{2}}{Dt}=\text{constant}\qquad\Rightarrow\qquad x\propto\sqrt{Dt}$$

For a given composition target, the depth of the case grows as the **square root of time**: four times the time doubles the depth, and a case of half the depth needs a quarter of the time (Example 11). The same relation says that to achieve the same result by diffusion, $Dt$ must be the same, which is how one heat treatment is converted into another (Example 10).

![[4.2-09-carburizing-profiles.png|560]]
*Fig. 11. Carbon profiles in a 0.25 wt% C steel carburized at 950 deg C with the surface held at 1.20 wt% C, from the error-function solution with $D=1.10\times10^{-11}$ m$^2$/s. The target of 0.80 wt% at 0.5 mm is reached after 10.3 h (Example 9). Computed.*

> [!tip] Quick fact
> - **Fick's 1st law:** $J=-D\,dC/dx$ (steady state, constant flux). **Fick's 2nd law:** $\partial C/\partial t=D\,\partial^2C/\partial x^2$ (profile changing with time).
> - The error-function solution applies to a **semi-infinite solid with constant surface composition**, the model of carburizing and decarburizing.
> - Depth for a given concentration: **$x\propto\sqrt{Dt}$**. Four times as long gives twice the depth.

---

## 8. Temperature dependence of diffusion

### 8.1 The Arrhenius law

> [!info] Diffusion coefficient and activation energy
> The diffusion coefficient depends exponentially on temperature:
>
> $$D=D_0\exp\left(-\frac{Q_d}{RT}\right)$$
>
> $D_0$ is a temperature-independent **pre-exponential constant** (m$^2$/s); $Q_d$ is the **activation energy for diffusion** (J/mol or eV/atom); $R=8.314$ J/(mol$\cdot$K) (or $k=8.62\times10^{-5}$ eV/(atom$\cdot$K) with $Q_d$ in eV); $T$ is the **absolute** temperature (K).
>
> Taking logarithms gives a straight line in $1/T$:
>
> $$\ln D=\ln D_0-\frac{Q_d}{R}\left(\frac{1}{T}\right)\qquad\log_{10}D=\log_{10}D_0-\frac{Q_d}{2.303R}\left(\frac{1}{T}\right)$$
>
> The slope of $\ln D$ against $1/T$ is $-Q_d/R$; the intercept is $\ln D_0$. From two measurements at $T_1$ and $T_2$:
>
> $$Q_d=R\,\frac{\ln(D_2/D_1)}{1/T_1-1/T_2}$$
>
> *(Callister, Diffusion; Askeland, Atom Movements)*

The activation energy $Q_d$ is the energy barrier an atom must clear to jump. It is larger for substitutional diffusion than for interstitial diffusion, because a substitutional atom needs both a vacancy (formation energy $Q_v$) and the energy to move into it. A **large $Q_d$ means a steep Arrhenius line**: the coefficient is very sensitive to temperature.

Diffusion data of common systems (values of Callister's table, rounded; other editions differ slightly):

| Diffusing species | Host | $D_0$ (m$^2$/s) | $Q_d$ (kJ/mol) | Temperature (deg C) | $D$ at that temperature (m$^2$/s) |
|---|---|---|---|---|---|
| C | $\alpha$-Fe (BCC) | $6.2\times10^{-7}$ | 80 | 700 | $3.1\times10^{-11}$ |
| C | $\gamma$-Fe (FCC) | $2.3\times10^{-5}$ | 148 | 900 | $5.9\times10^{-12}$ |
| Fe | $\alpha$-Fe (BCC) | $2.8\times10^{-4}$ | 251 | 700 | $9.4\times10^{-18}$ |
| Fe | $\gamma$-Fe (FCC) | $5.0\times10^{-5}$ | 284 | 900 | $1.1\times10^{-17}$ |
| Cu | Cu | $7.8\times10^{-5}$ | 211 | 700 | $3.7\times10^{-16}$ |
| Zn | Cu | $2.4\times10^{-5}$ | 189 | 700 | $1.7\times10^{-15}$ |
| Al | Al | $2.3\times10^{-4}$ | 144 | 500 | $4.3\times10^{-14}$ |
| Cu | Al | $6.5\times10^{-5}$ | 136 | 500 | $4.2\times10^{-14}$ |

The $\alpha$ phase of iron exists below 912 deg C and the $\gamma$ phase between 912 and 1394 deg C, so each iron value is given inside its own range.

![[4.2-10-arrhenius-diffusivity.png|560]]
*Fig. 12. Arrhenius plot of the data above, each system drawn only over the range in which that host phase exists. Computed from the tabulated $D_0$ and $Q_d$. (Callister, Diffusion)*

### 8.2 What the data show

- **Interstitial against substitutional.** Carbon in $\alpha$-iron has $Q_d=80$ kJ/mol, iron in $\alpha$-iron has 251 kJ/mol. At 700 deg C (973 K) the carbon coefficient is about 3 million times larger (Example 7).
- **BCC against FCC.** The same species moves faster in the open BCC lattice: carbon in BCC iron against carbon in FCC iron, and $Q_d=80$ against 148 kJ/mol. Per Fig. 12 the curves for the two phases do not join at 912 deg C, since the lattices are different.
- **Melting temperature.** A material with a high melting point (strong bonds) has a high $Q_d$ for self-diffusion. Aluminium (low melting point) self-diffuses with 144 kJ/mol, copper with 211, $\gamma$-iron with 284.
- **Sensitivity.** Near 900 deg C a rise of 50 K raises $D$ for carbon in $\gamma$-iron by about 86 % (Example 10); carburizing times are therefore very sensitive to furnace temperature.

### 8.3 Other factors that raise the diffusion rate

| Factor | Effect |
|---|---|
| Higher temperature | exponential increase of $D$ (Arrhenius) |
| Small diffusing atom, interstitial mechanism | much larger $D$ |
| Open crystal structure (BCC against FCC) | larger $D$ |
| Lower melting point of the host | larger $D$ at the same temperature |
| Grain boundaries, dislocations, free surfaces ("short-circuit paths") | diffusion is **faster along them** than through the bulk lattice, and relatively important at low temperature |
| Higher solute content, or a steeper gradient | greater flux (not a change in $D$) |

At low temperature, where lattice diffusion is very slow, diffusion along grain boundaries dominates. A fine-grained metal therefore has more fast paths than a coarse one.

> [!example] Worked Example 7. Carbon diffusion coefficients and the interstitial advantage (board-style)
> Compare the diffusion coefficient of carbon with that of iron in BCC iron at 700 deg C, using the data above.
>
> **Basis.** $T=973$ K, $R=8.314$ J/(mol$\cdot$K).
>
> $D_{\text{C}}=6.2\times10^{-7}\exp\left[-\dfrac{80{,}000}{8.314(973)}\right]=6.2\times10^{-7}\exp(-9.889)=3.1\times10^{-11}\ \text{m}^2/\text{s}$
>
> $D_{\text{Fe}}=2.8\times10^{-4}\exp\left[-\dfrac{251{,}000}{8.314(973)}\right]=2.8\times10^{-4}\exp(-31.03)=9.4\times10^{-18}\ \text{m}^2/\text{s}$
>
> Ratio: $D_{\text{C}}/D_{\text{Fe}}=3.1\times10^{-11}/9.4\times10^{-18}=3.4\times10^{6}$.
>
> > [!success] Answer
> > Carbon diffuses about $3.4\times10^{6}$ times faster than iron in BCC iron at 700 deg C. The diffusion of the iron atoms themselves is negligible on the time scale of a heat treatment.

> [!example] Worked Example 8. Activation energy and $D_0$ from two measurements (board-style, Arrhenius relation of Callister, Diffusion)
> The diffusion coefficient of a substitutional solute in a metal is $1.05\times10^{-15}$ m$^2$/s at 1000 K and $5.9\times10^{-14}$ m$^2$/s at 1200 K. Find $Q_d$ and $D_0$, then $D$ at 1100 K and the temperature at which $D=1\times10^{-13}$ m$^2$/s.
>
> **Basis.** $R=8.314$ J/(mol$\cdot$K).
>
> **Step 1. Activation energy.**
>
> $Q_d=R\dfrac{\ln(D_2/D_1)}{1/T_1-1/T_2}=8.314\dfrac{\ln(5.9\times10^{-14}/1.05\times10^{-15})}{1/1000-1/1200}$
>
> $\ln(56.19)=4.029$; $\ 1/1000-1/1200=1.667\times10^{-4}\ \text{K}^{-1}$
>
> $Q_d=8.314\times\dfrac{4.029}{1.667\times10^{-4}}=2.010\times10^{5}\ \text{J/mol}=201\ \text{kJ/mol}\ (2.08\ \text{eV/atom})$
>
> **Step 2. Pre-exponential.**
>
> $D_0=\dfrac{D_1}{\exp(-Q_d/RT_1)}=\dfrac{1.05\times10^{-15}}{\exp\left[-\dfrac{201{,}000}{8.314(1000)}\right]}=\dfrac{1.05\times10^{-15}}{3.18\times10^{-11}}=3.3\times10^{-5}\ \text{m}^2/\text{s}$
>
> **Step 3. $D$ at 1100 K.**
>
> $D=3.3\times10^{-5}\exp\left[-\dfrac{201{,}000}{8.314(1100)}\right]=3.3\times10^{-5}\exp(-21.98)=9.5\times10^{-15}\ \text{m}^2/\text{s}$
>
> **Step 4. Temperature for $D=10^{-13}$ m$^2$/s.**
>
> $T=\dfrac{-Q_d/R}{\ln(D/D_0)}=\dfrac{-24{,}170}{\ln(10^{-13}/3.3\times10^{-5})}=\dfrac{-24{,}170}{-19.61}=1232\ \text{K}=959\ \text{deg C}$
>
> > [!success] Answer
> > $Q_d\approx201$ kJ/mol (2.08 eV), $D_0\approx3.3\times10^{-5}$ m$^2$/s, $D(1100\ \text{K})\approx9.5\times10^{-15}$ m$^2$/s, and $D=10^{-13}$ m$^2$/s at about 1232 K (959 deg C).

---

## 9. Diffusion in industry: case hardening and related treatments

### 9.1 Carburizing

> [!info] Carburizing (case carburizing, cementation)
> **Carburizing** is a case-hardening process in which the **carbon content of the surface layer of a low-carbon steel is increased** by heating it, in the austenite range, in contact with a carbon-rich medium. The part is then quenched and tempered: the high-carbon case becomes hard martensite; the low-carbon core stays tough.
>
> - **Steel:** low-carbon, typically 0.10 to 0.25 % C (and low-alloy carburizing grades such as 8620).
> - **Temperature:** about **900 to 950 deg C (1650 to 1750 deg F)**, above the A$_3$, where the steel is austenite (FCC) and dissolves more than 1 % carbon.
> - **Media:** pack (charcoal and energizer, in a closed box), **gas** (hydrocarbon atmosphere, most common today), **liquid** (molten salt bath, a thinner case than pack or gas; with sodium cyanide the process is cyaniding, Section 9.3).
> - **Case depth:** typically 0.5 to 2 mm, set by time; **case hardness** after quench and temper is about **55 to 60 HRC** (about 550 to 650 HB).
>
> *(Faires, Materials; Callister, Diffusion)*

Carburizing is the textbook application of the error-function solution. The furnace atmosphere fixes the **surface carbon** $C_s$ (typically 0.8 to 1.2 wt%), the steel starts at $C_0$ (the base carbon), and the case profile is $C_x=C_s-(C_s-C_0)\operatorname{erf}[x/(2\sqrt{Dt})]$. **Time and temperature** are the controls: the case depth, defined as the depth at which carbon has fallen to a specified value (often 0.40 wt% C), grows as $\sqrt{Dt}$.

> [!example] Worked Example 9. Carburizing time (board-style, error-function solution of Callister, Diffusion)
> A steel gear with 0.25 wt% C is carburized at 950 deg C in an atmosphere that holds the surface at 1.20 wt% C. How long does it take for the carbon at 0.50 mm depth to reach 0.80 wt%? Use $D_0=2.3\times10^{-5}$ m$^2$/s and $Q_d=148$ kJ/mol for carbon in $\gamma$-iron.
>
> **Basis.** Semi-infinite solid, constant surface concentration; $T=1223$ K; $C_0=0.25$, $C_s=1.20$, $C_x=0.80$ wt% C; $x=0.50\times10^{-3}$ m.
>
> **Step 1. Diffusion coefficient.**
>
> $D=(2.3\times10^{-5})\exp\left[-\dfrac{148{,}000}{8.314(1223.15)}\right]=(2.3\times10^{-5})\exp(-14.555)=1.10\times10^{-11}\ \text{m}^2/\text{s}$
>
> **Step 2. Error-function argument.**
>
> $\dfrac{C_s-C_x}{C_s-C_0}=\dfrac{1.20-0.80}{1.20-0.25}=0.4211=\operatorname{erf}(z)$
>
> Table values bracket $z$:
>
> | $z$ | erf $z$ |
> |---|---|
> | 0.35 | 0.3794 |
> | **$z$** | **0.4211** |
> | 0.40 | 0.4284 |
>
> $z=0.35+\dfrac{0.4211-0.3794}{0.4284-0.3794}(0.40-0.35)=0.35+0.851(0.05)=0.392$
>
> **Step 3. Solve for time.**
>
> $\dfrac{x}{2\sqrt{Dt}}=z\ \Rightarrow\ t=\dfrac{x^2}{4Dz^2}=\dfrac{(0.50\times10^{-3}\ \text{m})^2}{4(1.10\times10^{-11}\ \text{m}^2/\text{s})(0.392)^2}$
>
> $t=\dfrac{2.5\times10^{-7}}{6.76\times10^{-12}}=3.70\times10^{4}\ \text{s}=10.3\ \text{h}$
>
> > [!success] Answer
> > About **10.3 h** at 950 deg C. The sensitivity to temperature is large: at 925 deg C the same case needs 13.9 h, and at 900 deg C 19.1 h.

> [!example] Worked Example 10. Equivalent heat treatments, equal $Dt$ (board-style)
> A carburizing cycle gives the required case in 10 h at 900 deg C. How long at 950 deg C gives the same carbon profile? Use $Q_d=148$ kJ/mol.
>
> **Basis.** The same profile requires the same $x/(2\sqrt{Dt})$, so $D_1t_1=D_2t_2$ and $t_2=t_1D_1/D_2$.
>
> $\dfrac{D_{950}}{D_{900}}=\exp\left[\dfrac{Q_d}{R}\left(\dfrac1{1173.15}-\dfrac1{1223.15}\right)\right]=\exp\left[17{,}802(3.485\times10^{-5})\right]=\exp(0.6204)=1.859$
>
> $t_2=\dfrac{10\ \text{h}}{1.859}=5.38\ \text{h}$
>
> > [!success] Answer
> > 5.4 h at 950 deg C. The 50 K increase raises $D$ by 86 %, so the time falls by 46 %. The case depth in both cases is the same, because $x\propto\sqrt{Dt}$ is unchanged.

> [!example] Worked Example 11. Case depth by the square-root law (board-style)
> For the gear of Example 9 carburized at 925 deg C for 8 h, with the same $C_s=1.20$ and $C_0=0.25$ wt% C, find the depth at which the carbon content is 0.45 wt% C. Then find the depth if the time is increased to 32 h.
>
> **Basis.** $D=2.3\times10^{-5}\exp[-148{,}000/(8.314\times1198.15)]=8.11\times10^{-12}$ m$^2$/s; $t=8\times3600=28{,}800$ s.
>
> **Step 1. Error-function argument.**
>
> $\dfrac{C_s-C_x}{C_s-C_0}=\dfrac{1.20-0.45}{1.20-0.25}=0.7895=\operatorname{erf}(z)\ \Rightarrow\ z=0.885$
>
> **Step 2. Depth.**
>
> $x=2z\sqrt{Dt}=2(0.885)\sqrt{(8.11\times10^{-12})(28{,}800)}=1.771\sqrt{2.336\times10^{-7}}=1.771(4.833\times10^{-4})=8.56\times10^{-4}\ \text{m}$
>
> **Step 3. Four times the time.** $x\propto\sqrt t$, so $x_{32\,\text{h}}=2(0.856)=1.71\ \text{mm}$.
>
> > [!success] Answer
> > 0.86 mm after 8 h; 1.71 mm after 32 h (depth doubles when time quadruples).

### 9.2 Nitriding

> [!info] Nitriding
> **Nitriding** is a case-hardening process in which **nitrogen** is diffused into the surface of a finished steel part at about **500 to 550 deg C (about 930 to 1020 deg F)** in an atmosphere of **ammonia gas** (dissociating on the steel surface). The nitrogen forms very hard **nitrides** with alloying elements, particularly Al, Cr, Mo and V.
>
> - The temperature is **below the A$_1$**: the steel does not transform, so **no quench is needed**. Distortion is therefore small, and the part can be machined and heat-treated to final strength first.
> - The case is thin (about 0.1 to 0.7 mm) and very hard (about 900 to 1100 HV), and it raises fatigue (endurance) strength and wear resistance.
> - Steels developed for nitriding contain about 0.2 to 0.4 % C with 0.9 to 1.5 % Cr, aluminum and molybdenum (the **Nitralloy** grades). Tools for light cuts and high-speed steel are also nitrided.
>
> *(Faires, Materials)*

Nitrogen is an interstitial solute, so its diffusion is fast, but the low temperature and the long time (many hours, up to about 100 h for deep cases) mean the case is shallow.

### 9.3 Other diffusion treatments

| Treatment | What diffuses in | Medium and temperature | Key points |
|---|---|---|---|
| **Cyaniding** | C and N together | molten **cyanide** salt bath (NaCN), about 845 deg C (1550 deg F) | thin, hard case; quenched after; a case-hardening process for low-carbon steel |
| **Carbonitriding** | C and N together | gas atmosphere of carburizing gas and ammonia, about 700 to 900 deg C | carburizing and nitriding at the same time; lower temperature than carburizing; hardens a thin case |
| **Calorizing** | **aluminum** | diffusion of Al into steel, forming a protective alumina scale | resistance to oxidation at high temperature |
| **Chromizing**, **siliconizing** | Cr, Si | diffusion from a pack | corrosion and wear resistance |
| **Decarburization** | carbon **out** of the surface | hot rolling, forging or heat treating in an oxidizing atmosphere | **loss of carbon from the surface**; soft skin, lower fatigue strength; an undesirable diffusion |
| **Homogenizing** | solute atoms within a casting | long hold at high temperature (below the melting point) | **eliminates or reduces chemical segregation (coring) by diffusion** |
| **Stress-relief and recrystallization anneals** | vacancy and dislocation rearrangement | below A$_1$ | diffusion-controlled recovery (see [[D3D.3 Mechanical Properties, Dislocations and Strengthening]]) |
| Sintering | atoms across particle contacts | powder compact below the melting point | diffusion fuses the particles and removes pores |

> [!tip] Quick fact
> - **Carburizing:** carbon, low-carbon steel, 900 to 950 deg C, austenite, **quench after**. **Nitriding:** nitrogen, ammonia, 500 to 550 deg C, **no quench**, nitride-forming alloy steel. **Cyaniding:** cyanide salt bath, carbon plus nitrogen. **Carbonitriding:** gas, carbon plus nitrogen. **Calorizing:** aluminum.
> - **Case hardening** is the general name for making the outer skin of a steel part harder while the core stays soft and tough; the usual case hardness is 55 to 60 HRC (about 550 to 650 HB).
> - **Decarburization** is the opposite of carburizing: carbon is lost from the surface. **Homogenizing** removes segregation by diffusion.

> [!warning] Temperature conventions
> Reviewers quote case-hardening temperatures in degrees Fahrenheit: carburizing 1650 to 1750 deg F is 899 to 954 deg C; nitriding "900 to 1150 deg F" is 482 to 621 deg C and "500 to 550 deg C" is 932 to 1022 deg F; cyaniding at 1550 deg F is 843 deg C. The quantities agree within the range of practice; the choice that matches the unit given in the question is the one intended.

---
