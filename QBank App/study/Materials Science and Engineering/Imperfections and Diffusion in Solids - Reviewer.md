---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Materials Science and Engineering
topic: "Material properties & testing"
drill: mat-imperfections-and-diffusion-in
board-subject: MD
tags:
  - materials-science-and-engineering
  - imperfections
  - dislocations
  - diffusion
  - reviewer
---

# Imperfections and Diffusion in Solids - Reviewer

> [!abstract] What this lesson asks for
> - Classify crystal defects (point, line, interfacial, bulk) and match board definitions.
> - Compute equilibrium vacancies, convert wt% and at%, and apply Hume-Rothery rules.
> - Distinguish edge, screw, and mixed dislocations; compute Burgers vectors, line energy, and total length.
> - Match microscopy methods and etchants; compute ASTM grain size number $n$.
> - Solve Fick's first law, carburizing time (error function), Arrhenius pairs, and equal-$Dt$ conversions.
> - Identify carburizing, nitriding, cyaniding, carbonitriding, calorizing, decarburization, and homogenizing.

Full treatment, derivations and every worked step: [[Imperfections and Diffusion in Solids]].

## 1. Terms

- **Crystalline imperfection:** Departure from the periodic lattice. Point (0D): vacancy, self-interstitial, impurity. Line (1D): edge, screw, mixed dislocations. Interfacial (2D): external surface, grain boundary, twin boundary, stacking fault, phase boundary. Bulk (3D): voids, cracks, inclusions, precipitates.
- **Vacancy & self-interstitial:** Missing host atom on a lattice site (fraction $10^{-4}$ to $10^{-3}$ near melting). A self-interstitial squeezes a host atom into an open space with heavy distortion.
- **Solid solutions:** Substitutional replaces a host atom on a lattice site (similar size). Interstitial (H, C, N, O) fills lattice holes; C dissolves up to 2.14 wt% in FCC $\gamma$-Fe vs. 0.022 wt% in BCC $\alpha$-Fe.
- **Hume-Rothery rules:** Complete substitutional solubility needs size difference $<15\%$, same crystal structure, similar electronegativity, and solute valence equal or higher.
- **Schottky & Frenkel defects:** In ionic solids, Schottky is a missing cation-anion pair. Frenkel is a cation moving from a site to an interstitial hole (ion count unchanged).

![[4.2-01-point-defects.png|420]]
*Point defects in a close-packed plane: vacancy, substitutional, interstitial, and self-interstitial. (Callister, Imperfections)*

- **Dislocation:** Severe atomic misfit along a line; motion drives plastic flow far below theoretical shear strength. **Edge:** extra half-plane, $\mathbf{b}\perp$ line. **Screw:** spiraling planes, $\mathbf{b}\parallel$ line. **Mixed:** oblique angle to $\mathbf{b}$.
- **Burgers vector ($\mathbf{b}$):** Closing vector of a Burgers circuit around a dislocation line.

![[4.2-03-edge-dislocation.png|420]]
*Edge dislocation showing the extra half-plane and Burgers circuit closing vector $\mathbf{b}$. (Callister, Imperfections)*

- **Grain & grain boundary:** A grain is one crystal in a polycrystal; the disordered interface is a grain boundary. Fine grains strengthen metals at room temperature but reduce creep resistance.
- **Twin boundary:** Mirror-image lattice across a planar boundary.

![[4.2-05-grain-and-twin-boundaries.png|420]]
*Low-angle tilt boundary, high-angle boundary, and twin boundary. (Callister, Imperfections)*

- **Microscopy & etchants:** Optical microscope resolves grains/phases ($\sim0.2\ \mu\text{m}$); SEM resolves fracture surfaces ($\sim3\ \text{nm}$); TEM resolves dislocations ($\sim0.15\ \text{nm}$). Steel etchants: **nital** (2% $\text{HNO}_3$ in alcohol), **picral** (5% picric acid in alcohol).
- **Diffusion mechanisms:** **Vacancy** (substitutional atoms jump into vacancies; slow, high $Q_d$). **Interstitial** (H, C, N, O hop between open sites; fast).

![[4.2-07-diffusion-mechanisms.png|420]]
*Vacancy diffusion (substitutional atoms) and interstitial diffusion (small solutes). (Callister, Diffusion)*

| Treatment | Temperature / medium | Result |
| :---- | :---- | :---- |
| **Carburizing** | 900 to 950 deg C (1650 to 1750 deg F), pack/gas | Adds C in $\gamma$ range; quench; 55 to 60 HRC |
| **Nitriding** | 500 to 550 deg C, ammonia gas | Below $A_1$; no quench; hard thin case |
| **Cyaniding** | ~843 deg C (1550 deg F), molten cyanide bath | Adds C and N; quench |
| **Carbonitriding** | Gas with C and N | Adds C and N; quench |
| **Calorizing** | Diffused aluminum | High-T oxidation resistance |
| **Decarburization** | Hot oxidizing atmosphere | Unwanted surface C loss |
| **Homogenizing** | Below solidus | Removes casting segregation |

## 2. Formulas

**Point defects & composition:** $N=N_A\rho/A$ ($N_A=6.022\times10^{23}\ \text{mol}^{-1}$, $\rho$ in $\text{g/cm}^3$, $A$ in $\text{g/mol}$, $N$ in $\text{cm}^{-3}$; $\times10^6$ for $\text{m}^{-3}$).

$$N_v = N\exp!\left(-\frac{Q_v}{kT}\right)$$

Use $k=8.62\times10^{-5}\ \text{eV/K}$ for $Q_v$ in eV/atom, or $R=8.314\ \text{J/(mol}\cdot\text{K)}$ for J/mol; $T$ in K.

- wt% to at%: $C_1'=\dfrac{C_1A_2}{C_1A_2+C_2A_1}\times100$; at% to wt%: $C_1=\dfrac{C_1'A_1}{C_1'A_1+C_2'A_2}\times100$.
- Size factor: $|r_{\text{solute}}-r_{\text{host}}|/r_{\text{host}}<0.15$.
- Interstitial holes: FCC oct $0.414R$, FCC tet $0.225R$, BCC oct $0.155R$, BCC tet $0.291R$.

**Dislocations & grain size:** FCC $b=a/\sqrt{2}$ ($a=2\sqrt{2}R$); BCC $b=a\sqrt{3}/2$ ($a=4R/\sqrt{3}$); HCP $b=a$. Length $L=\rho_dV$; line energy $E_\ell\approx\frac{1}{2}Gb^2$ ($G$ in Pa, $b$ in m).

$$N_{100}=2^{n-1},\qquad n=1+3.322\log_{10}N_{100}=1+\frac{\ln N_{100}}{\ln 2}$$

At magnification $M$: $N_{100}=N_M(M/100)^2$ (per $\text{in}^2$ at 100X). From diameter $d$ (mm): $N_{100}=(1/d^2)(645.16)/10^4$.

**Diffusion:** Steady-state Fick's first law and mass ($J$ in $\text{kg/(m}^2\cdot\text{s)}$, $D$ in $\text{m}^2/\text{s}$, $C$ in $\text{kg/m}^3$, $\Delta x$ in m):

$$J=D\frac{C_1-C_2}{\Delta x},\qquad m=JAt$$

Non-steady-state Fick's second law (constant $C_s$; $x$ in m, $t$ in s; $x\propto\sqrt{Dt}$):

$$\frac{C_s-C_x}{C_s-C_0}=\operatorname{erf}!\left(\frac{x}{2\sqrt{Dt}}\right)=\operatorname{erf}(z),\qquad t=\frac{x^2}{4Dz^2}$$

Arrhenius diffusivity and equal $Dt$ ($1\ \text{eV}=1.602\times10^{-19}\ \text{J}=96.5\ \text{kJ/mol}$):

$$D=D_0\exp!\left(-\frac{Q_d}{RT}\right),\qquad Q_d=\frac{R\ln(D_2/D_1)}{1/T_1-1/T_2},\qquad D_1t_1=D_2t_2$$

![[4.2-10-arrhenius-diffusivity.png|420]]
*Arrhenius diffusivity plot: steeper slope means larger activation energy $Q_d$. (Callister, Diffusion)*

## 3. Worked answers

**1. Vacancies in Cu at 1000 deg C** ($Q_v=0.90\ \text{eV}$, $A=63.5\ \text{g/mol}$, $\rho=8.4\ \text{g/cm}^3$; vs. 500 deg C).

- $N=(6.022\times10^{23})(8.4)/63.5=7.97\times10^{22}\ \text{cm}^{-3}=7.97\times10^{28}\ \text{m}^{-3}$
- $N_v/N=\exp[-0.90/(8.62\times10^{-5}\times1273)]=2.74\times10^{-4}$
- $N_v=(7.97\times10^{28})(2.74\times10^{-4})=\boxed{2.18\times10^{25}\ \text{m}^{-3}}$
- At 773 K: $N_v/N=1.36\times10^{-6}$; ratio $=\boxed{201}$

**2. Composition** ($A_{\text{C}}=12.011$, $A_{\text{Fe}}=55.845$, $A_{\text{Cr}}=51.996\ \text{g/mol}$).

- (a) 0.80 wt% C: $n_{\text{C}}=0.80/12.011=0.0666$, $n_{\text{Fe}}=99.20/55.845=1.7763$
- $C'_{\text{C}}=0.0666/(0.0666+1.7763)\times100=\boxed{3.61\ \text{at\% C}}$
- (b) 10 at% Cr: $m_{\text{Cr}}=10(51.996)=519.96$, $m_{\text{Fe}}=90(55.845)=5026.05$
- $C_{\text{Cr}}=519.96/(519.96+5026.05)\times100=\boxed{9.38\ \text{wt\% Cr}}$

**3. Burgers vector, line energy, length** (Cu: FCC, $a=0.3615\ \text{nm}$, $G=48\ \text{GPa}$; Fe: BCC, $a=0.2866\ \text{nm}$; $V=10^{-6}\ \text{m}^3$).

- $b_{\text{Cu}}=0.3615/\sqrt{2}=\boxed{0.256\ \text{nm}}$; $b_{\text{Fe}}=0.2866\sqrt{3}/2=\boxed{0.248\ \text{nm}}$
- $E_\ell=\frac{1}{2}(48\times10^9\ \text{Pa})(0.2556\times10^{-9}\ \text{m})^2=\boxed{1.57\times10^{-9}\ \text{J/m}}$
- $L(\rho_d=10^{10}\ \text{m}^{-2})=\boxed{1.0\times10^4\ \text{m}}$; $L(10^{15}\ \text{m}^{-2})=\boxed{1.0\times10^9\ \text{m}}$

**4. ASTM grain size.**

- (a) 45 grains/in$^2$ at 100X: $n=1+\ln 45/\ln 2=\boxed{6.49}$
- (b) 50 grains/in$^2$ at 85X: $N_{100}=50(0.85)^2=36.12$; $n=\boxed{6.17}$
- (c) $d=0.050\ \text{mm}$: $N_{100}=(1/0.050^2)(645.16/10^4)=25.81$; $n=\boxed{5.69}$

**5. Steady-state C flux** ($\alpha$-Fe, $\Delta x=5.0\ \text{mm}$, $773\ \text{K}$, $C_1=1.2$, $C_2=0.8\ \text{kg/m}^3$, $D_0=6.2\times10^{-7}\ \text{m}^2/\text{s}$, $Q_d=80\ \text{kJ/mol}$, $A=2.0\ \text{m}^2$, $t=86{,}400\ \text{s}$).

- $D=(6.2\times10^{-7})\exp[-80{,}000/(8.314\times773)]=2.43\times10^{-12}\ \text{m}^2/\text{s}$
- $J=(2.43\times10^{-12})(1.2-0.8)/0.0050=\boxed{1.95\times10^{-10}\ \text{kg/(m}^2\cdot\text{s)}}$
- $m=(1.947\times10^{-10})(2.0)(86{,}400)=\boxed{3.36\times10^{-5}\ \text{kg}}$

**6. Arrhenius, carburizing, equal $Dt$.**

- Given $D_1=1.05\times10^{-15}$ (1000 K), $D_2=5.9\times10^{-14}\ \text{m}^2/\text{s}$ (1200 K):
- $Q_d=8.314\ln(5.9\times10^{-14}/1.05\times10^{-15})/(1/1000-1/1200)=\boxed{201\ \text{kJ/mol}}$
- $D_0=1.05\times10^{-15}/\exp[-200{,}970/(8.314\times1000)]=\boxed{3.31\times10^{-5}\ \text{m}^2/\text{s}}$
- $D(1100\ \text{K})=\boxed{9.45\times10^{-15}\ \text{m}^2/\text{s}}$
- Carburize ($C_0=0.25$, $C_s=1.20$, $C_x=0.80\ \text{wt\%}$, $x=0.50\ \text{mm}$, $1223.15\ \text{K}$, $D_0=2.3\times10^{-5}\ \text{m}^2/\text{s}$, $Q_d=148\ \text{kJ/mol}$):
- $D=(2.3\times10^{-5})\exp[-148{,}000/(8.314\times1223.15)]=1.10\times10^{-11}\ \text{m}^2/\text{s}$
- $\operatorname{erf}(z)=(1.20-0.80)/(1.20-0.25)=0.4211\implies z=0.3925$
- $t=(0.50\times10^{-3})^2/[4(1.099\times10^{-11})(0.3925)^2]=3.69\times10^4\ \text{s}=\boxed{10.3\ \text{h}}$
- Equal $Dt$ (10 h at 900 deg C moved to 950 deg C, $Q_d=148\ \text{kJ/mol}$):
- $D_{950}/D_{900}=\exp[(148{,}000/8.314)(1/1173.15-1/1223.15)]=1.859$; $t_2=10/1.859=\boxed{5.38\ \text{h}}$

## 4. Traps

- **Celsius in the exponent:** Use Kelvin in every Arrhenius term ($1000\ \text{deg C}=1273\ \text{K}$).
- **$k$ vs. $R$:** Pair eV with $k=8.62\times10^{-5}\ \text{eV/K}$; multiply kJ/mol by 1000 for $R=8.314\ \text{J/(mol}\cdot\text{K)}$.
- **Volume units:** Density in $\text{g/cm}^3$ gives $N$ in $\text{cm}^{-3}$; multiply by $10^6$ for $\text{m}^{-3}$.
- **Log base:** Arrhenius slope is $-Q_d/R$ with $\ln D$, or $-Q_d/(2.303R)$ with $\log_{10}D$.
- **wt% vs. at%:** Light solutes jump in atom percent ($0.80\ \text{wt\% C}=3.61\ \text{at\% C}$).
- **Schottky vs. Frenkel:** Schottky removes an ion **pair**; Frenkel displaces one ion to an interstitial hole.
- **ASTM grain size:** Larger $n$ is finer grain; square the magnification ratio $(M/100)^2$.
- **Error-function form:** $(C_s-C_x)/(C_s-C_0)$ uses $\operatorname{erf}(z)$; $(C_x-C_0)/(C_s-C_0)$ uses $1-\operatorname{erf}(z)$; convert $x$ to metres.
- **Case-hardening names:** Carburizing runs in austenite (900 to 950 deg C, quench); nitriding below $A_1$ (500 to 550 deg C, no quench); cyaniding uses a salt bath; carbonitriding a gas.
- **Microscope contrast:** Ferrite is light; pearlite cementite lamellae look dark, while massive cementite in white iron looks white.
