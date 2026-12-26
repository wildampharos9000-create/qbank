---
type: drill-set
generated: drill_to_md
drill: mat-mechanical-properties-dislocations
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Materials Science and Engineering
semester: 3rd Year - 2nd Semester
topic: "Mechanical Properties, Dislocations and Strengthening"
companion: "[[Mechanical Properties, Dislocations and Strengthening - Reviewer]]"
tags:
  - drill
---
# Mechanical Properties, Dislocations and Strengthening - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Mechanical Properties, Dislocations and Strengthening - Reviewer]].

## Formulas from memory

> [!question]- MPD1F1. True stress $\sigma_T$, true strain $\varepsilon_T$ (before necking), Hollomon's power law, and the necking condition
> $$\sigma_T = \frac{F}{A} = \sigma(1+e), \qquad \varepsilon_T = \ln\frac{L}{L_0} = \ln(1+e)$$ Before necking, $\sigma_T = K\varepsilon_T^n$, and necking begins at $\varepsilon_T = n$ (giving $\sigma_{\text{UTS}} = K n^n / e^n$).

> [!question]- MPD1F2. Percent elongation ($\%EL$), percent reduction of area ($\%RA$), and modulus of resilience ($U_r$)
> $$\%EL = \frac{L_f - L_0}{L_0}\times 100, \qquad \%RA = \frac{A_0 - A_f}{A_0}\times 100, \qquad U_r = \frac{\sigma_y^2}{2E}$$ with $U_r$ in $\text{MJ/m}^3$ when $\sigma_y$ and $E$ are in MPa.

> [!question]- MPD1F3. Brinell hardness number ($HB$) and the empirical steel tensile strength relation
> $$HB = \frac{2P}{\pi D\left(D - \sqrt{D^2 - d^2}\right)}$$ with $P$ in kgf, $D$ and $d$ in mm ($0.25 \le d/D \le 0.50$). For steels, $\text{UTS (MPa)} \approx 3.45\,HB$ and $\text{UTS (psi)} \approx 500\,HB$.

> [!question]- MPD1F4. Vickers ($HV$), Knoop ($HK$), and Rockwell ($HRC$, $HRB$) hardness formulas
> $$HV = \frac{1.854\,P}{d^2}, \qquad HK = \frac{14.229\,P}{L^2}, \qquad HRC = 100 - \frac{t}{0.002}, \qquad HRB = 130 - \frac{t}{0.002}$$ with $P$ in kgf and $d, L, t$ in mm.

> [!question]- MPD1F5. Absorbed impact energy ($E_{\text{abs}}$) of a Charpy or Izod swinging pendulum
> $$E_{\text{abs}} = m g L (\cos\beta - \cos\alpha)$$ with $m$ in kg, $g = 9.81\text{ m/s}^2$, $L$ in m, release angle $\alpha$, and follow-through angle $\beta$.

> [!question]- MPD1F6. Elliptical flaw stress concentration factor ($K_t$) and Griffith brittle fracture stress ($\sigma_f$)
> $$K_t = 1 + 2\sqrt{\frac{a}{\rho_t}}, \qquad \sigma_f = \sqrt{\frac{2E\gamma_s}{\pi a}}$$ where $a$ is crack half-length (or edge length), $\rho_t$ is tip radius, and $\gamma_s$ is specific surface energy.

> [!question]- MPD1F7. Mode I stress intensity factor ($K_I$), critical crack length ($a_c$), and plane-strain thickness criterion ($B$)
> $$K_I = Y\sigma\sqrt{\pi a}, \qquad a_c = \frac{1}{\pi}\left(\frac{K_{Ic}}{Y\sigma}\right)^2, \qquad B \ge 2.5\left(\frac{K_{Ic}}{\sigma_y}\right)^2$$ with $a$ in m, $\sigma$ in MPa, and $K_{Ic}$ in $\text{MPa}\sqrt{\text{m}}$.

> [!question]- MPD1F8. Cyclic fatigue stress parameters ($\sigma_m, \sigma_a, R$) and the Modified Goodman, Soderberg, and Gerber equations
> $$\sigma_m = \frac{\sigma_{\max}+\sigma_{\min}}{2}, \quad \sigma_a = \frac{\sigma_{\max}-\sigma_{\min}}{2}, \quad R = \frac{\sigma_{\min}}{\sigma_{\max}}$$ Goodman: $\frac{\sigma_a}{S_e} + \frac{\sigma_m}{S_{ut}} = \frac{1}{n}$; Soderberg: $\frac{\sigma_a}{S_e} + \frac{\sigma_m}{S_y} = \frac{1}{n}$; Gerber: $\frac{n\sigma_a}{S_e} + \left(\frac{n\sigma_m}{S_{ut}}\right)^2 = 1$.

> [!question]- MPD1F9. Paris's law for fatigue crack propagation rate and integrated fatigue life $N_f$ (constant $Y$, $m \ne 2$)
> $$\frac{da}{dN} = A(\Delta K)^m, \qquad N_f = \frac{a_f^{1-m/2} - a_0^{1-m/2}}{(1 - m/2)\,A\,(Y\Delta\sigma\sqrt{\pi})^m}$$ where $\Delta K = Y\Delta\sigma\sqrt{\pi a}$.

> [!question]- MPD1F10. Steady-state creep rate ($\dot{\varepsilon}_s$) and the Larson-Miller parameter ($\text{LMP}$)
> $$\dot{\varepsilon}_s = K_2\,\sigma^n\exp\left(-\frac{Q_c}{RT}\right), \qquad \text{LMP} = T(C + \log_{10} t_r)$$ with $R = 8.314\text{ J/(mol}\cdot\text{K)}$, $T$ in K, $t_r$ in hours, and $C \approx 20$.

> [!question]- MPD1F11. Schmid's law for resolved shear stress ($\tau_R$) and single-crystal yield stress ($\sigma_y$)
> $$\tau_R = \sigma\cos\phi\cos\lambda = m\sigma, \qquad \sigma_y = \frac{\tau_{\text{crss}} }{(\cos\phi\cos\lambda)_{\max}}$$ with maximum Schmid factor $m_{\max} = 0.5$ at $\phi = \lambda = 45^\circ$.

> [!question]- MPD1F12. Hall-Petch grain-size relation, percent cold work to true strain, and parabolic grain growth law
> $$\sigma_y = \sigma_0 + k_y d^{-1/2}, \qquad \%CW = \frac{A_0 - A_d}{A_0}\times 100, \qquad \varepsilon_T = \ln\left(\frac{1}{1 - CW}\right), \qquad d^n - d_0^n = Kt$$ with $d$ in m for Hall-Petch and $n \approx 2$ for ideal pure metals.


## Problems with fresh numbers

### MPD1P1

A round steel bar ($E = 207$ GPa) of diameter 10.0 mm and gauge length 60.0 mm carries an axial load of 45 kN. The gauge length increases to 62.0 mm before necking begins.

> [!question]- Part 1. Find the engineering stress $\sigma$ (MPa) and engineering strain $e$.
> **Hint**
>
> $A_0 = (\pi/4)d_0^2$, $\sigma = F/A_0$, $e = (L - L_0)/L_0$.
>
> **Work**
>
> $A_0 = (\pi/4)(10.0)^2 = 78.54\text{ mm}^2$, $\sigma = (45\times 10^3)/78.54 = 573.0\text{ MPa}$, $e = (62.0 - 60.0)/60.0 = 0.0333$.
>
> **Answer:** $sigma = 573.0$ MPa; $e = 0.03333$

> [!question]- Part 2. Find the true stress $\sigma_T$ (MPa) and true strain $\varepsilon_T$.
> **Hint**
>
> Before necking, $\sigma_T = \sigma(1+e)$ and $\varepsilon_T = \ln(1+e)$.
>
> **Work**
>
> $\sigma_T = 573.0(1 + 0.0333) = 592.1\text{ MPa}$, $\varepsilon_T = \ln(1 + 0.0333) = 0.0328$.
>
> **Answer:** $sigma_T = 592.1$ MPa; $eps_T = 0.03279$

> [!question]- Part 3. Find the elastic strain recovered on unloading (in %).
> **Hint**
>
> $\varepsilon_{el} = \sigma/E$, then multiply by 100 for percent.
>
> **Work**
>
> $\varepsilon_{el} = (573.0/207000)\times 100 = 0.277\%$.
>
> **Answer:** $eps_el = 0.2768$ %

### MPD1P2

A ductile steel ($E = 207$ GPa) obeys Hollomon's law $\sigma_T = K\varepsilon_T^n$ with strength coefficient $K = 650$ MPa, strain-hardening exponent $n = 0.25$, and yield strength $\sigma_y = 275$ MPa.

> [!question]- Part 1. Find the engineering strain at the onset of necking (in %).
> **Hint**
>
> Necking starts at $\varepsilon_T = n$, and $e = e^{\varepsilon_T} - 1$.
>
> **Work**
>
> $e_{\text{UTS}} = (e^{ 0.25 } - 1)\times 100 = 28.4\%$.
>
> **Answer:** $e_UTS = 28.40$ %

> [!question]- Part 2. Find the engineering ultimate tensile strength $\sigma_{\text{UTS}}$ (MPa).
> **Hint**
>
> $\sigma_{T,\text{UTS}} = K n^n$, then $\sigma_{\text{UTS}} = \sigma_{T,\text{UTS}}/(1 + e_{\text{UTS}})$.
>
> **Work**
>
> $\sigma_{T,\text{UTS}} = 650(0.25)^{ 0.25 } = 459.6\text{ MPa}$, $\sigma_{\text{UTS}} = 459.6/(1 + 0.2840) = 358.0\text{ MPa}$.
>
> **Answer:** $sigma_UTS = 358.0$ MPa

> [!question]- Part 3. Find the modulus of resilience $U_r$ ($\text{MJ/m}^3$).
> **Hint**
>
> $U_r = \sigma_y^2 / (2E)$ with $\sigma_y$ and $E$ in MPa.
>
> **Work**
>
> $U_r = (275)^2 / (2\times 207000) = 0.183\text{ MJ/m}^3$.
>
> **Answer:** $U_r = 0.1827$ MJ/m^3

### MPD1P3

A standard Brinell test uses a 10 mm hardened steel ball under a 3000 kgf load on a carbon steel part, leaving an impression of diameter 3.80 mm.

> [!question]- Part 1. Find the Brinell hardness number $HB$.
> **Hint**
>
> $HB = 2P / [\pi D(D - \sqrt{D^2 - d^2})]$ with $P$ in kgf and $D, d$ in mm.
>
> **Work**
>
> $HB = 2(3000) / [\pi(10)(10 - \sqrt{10^2 - 3.80^2})] = 254.6$.
>
> **Answer:** $HB = 254.6$

> [!question]- Part 2. Estimate the steel's ultimate tensile strength in MPa.
> **Hint**
>
> For steels, $\text{UTS (MPa)} \approx 3.45\,HB$.
>
> **Work**
>
> $\text{UTS} \approx 3.45(254.6) = 878.4\text{ MPa}$.
>
> **Answer:** $UTS = 878.4$ MPa

### MPD1P4

A Charpy impact pendulum ($m = 30.0$ kg, arm length $L = 0.75$ m) is released from $\alpha = 135^\circ$ and swings to $\beta = 60^\circ$ after fracturing a notched steel bar. Separately, a steel's transition curve rises linearly from 30 J at -20 deg C to 78 J at 0 deg C.

> [!question]- Part 1. Find the impact energy absorbed by the specimen $E_{\text{abs}}$ (J).
> **Hint**
>
> $E_{\text{abs}} = m g L (\cos\beta - \cos\alpha)$ with $g = 9.81\text{ m/s}^2$.
>
> **Work**
>
> $E_{\text{abs}} = (30.0)(9.81)(0.75)(\cos 60^\circ - \cos 135^\circ) = 266.4\text{ J}$.
>
> **Answer:** $E_abs = 266.4$ J

> [!question]- Part 2. Interpolate the transition temperature (in deg C) at an absorbed energy of 48.0 J.
> **Hint**
>
> $T = T_1 + \frac{E - E_1}{E_2 - E_1}(T_2 - T_1)$.
>
> **Work**
>
> $T = -20 + \frac{ 48.0 - 30 }{ 78 - 30 }(0 - (-20)) = -12.50\ ^\circ\text{C}$.
>
> **Answer:** $T_tr = -12.50$ deg C

### MPD1P5

A thick structural alloy plate has plane-strain fracture toughness $K_{Ic} = 40\text{ MPa}\sqrt{\text{m}}$, yield strength $\sigma_y = 750$ MPa, and crack geometry factor $Y = 1.12$.

> [!question]- Part 1. Find the critical crack length $a_c$ (mm) when loaded at a working stress of $0.5\sigma_y$ (375.0 MPa).
> **Hint**
>
> $a_c = \frac{1}{\pi}(K_{Ic}/(Y\sigma))^2$ in metres, then multiply by 1000 for mm.
>
> **Work**
>
> $a_c = \frac{1}{\pi}\left(\frac{ 40 }{ 1.12(375.0)}\right)^2 \times 1000 = 2.89\text{ mm}$.
>
> **Answer:** $a_c = 2.887$ mm

> [!question]- Part 2. Find the critical fracture stress $\sigma_c$ (MPa) if an existing flaw has length $a = 3.5$ mm.
> **Hint**
>
> Convert $a$ to metres: $\sigma_c = K_{Ic} / (Y\sqrt{\pi a})$.
>
> **Work**
>
> $\sigma_c = \frac{ 40 }{ 1.12\sqrt{\pi(3.5\times 10^{-3})}} = 340.6\text{ MPa}$.
>
> **Answer:** $sigma_c = 340.6$ MPa

### MPD1P6

A steel shaft ($S_{ut} = 700$ MPa, $S_e = 340$ MPa) undergoes cyclic axial stress between $\sigma_{\max} = 240$ MPa and $\sigma_{\min} = -40$ MPa.

> [!question]- Part 1. Find the mean stress $\sigma_m$ (MPa), alternating stress $\sigma_a$ (MPa), and stress ratio $R$.
> **Hint**
>
> $\sigma_m = (\sigma_{\max}+\sigma_{\min})/2$, $\sigma_a = (\sigma_{\max}-\sigma_{\min})/2$, $R = \sigma_{\min}/\sigma_{\max}$.
>
> **Work**
>
> $\sigma_m = (240 + (-40))/2 = 100.0\text{ MPa}$, $\sigma_a = (240 - (-40))/2 = 140.0\text{ MPa}$, $R = -40/240 = -0.167$.
>
> **Answer:** $sigma_m = 100.0$ MPa; $sigma_a = 140.0$ MPa; $R = -0.1667$

> [!question]- Part 2. Find the Modified Goodman fatigue factor of safety $n$.
> **Hint**
>
> $\frac{1}{n} = \frac{\sigma_a}{S_e} + \frac{\sigma_m}{S_{ut}}$.
>
> **Work**
>
> $n = \frac{1}{ 140.0/340 + 100.0/700 } = 1.80$.
>
> **Answer:** $n = 1.803$

### MPD1P7

At constant stress, the steady-state creep rate of a heat-resistant alloy increases by a factor of 25 when temperature rises from 750 K to 825 K. At 825 K and the same stress, a test specimen ruptures in 500 h.

> [!question]- Part 1. Find the creep activation energy $Q_c$ (kJ/mol) using $R = 8.314\text{ J/(mol}\cdot\text{K)}$.
> **Hint**
>
> $Q_c = R\ln(\dot{\varepsilon}_2/\dot{\varepsilon}_1) / (1/T_1 - 1/T_2)$, then divide by 1000 for kJ/mol.
>
> **Work**
>
> $Q_c = \frac{8.314\ln(25)}{1/750 - 1/825 } \times 10^{-3} = 220.8\text{ kJ/mol}$.
>
> **Answer:** $Q_c = 220.8$ kJ/mol

> [!question]- Part 2. Using the Larson-Miller parameter with $C = 20$, find the operating temperature $T_{\text{op}}$ (K) for a rupture life of 10,000 h at the same stress.
> **Hint**
>
> $\text{LMP} = T_2(20 + \log_{10} t_{r1})$, and $T_{\text{op}} = \text{LMP}/(20 + \log_{10} 10000)$.
>
> **Work**
>
> $\text{LMP} = 825(20 + \log_{10} 500) = 18,726.7\text{ K}$, $T_{\text{op}} = 18,726.7 / (20 + 4) = 780.3\text{ K}$.
>
> **Answer:** $T_op = 780.3$ K

### MPD1P8

A low-carbon steel rod is cold-drawn from diameter 17.6 mm to 14.73 mm. Separately, an annealed grade of this steel has Hall-Petch constants $\sigma_0 = 60$ MPa and $k_y = 0.65\text{ MPa}\cdot\text{m}^{1/2}$ with an average grain diameter of 50 $\mu\text{m}$.

> [!question]- Part 1. Find the percent cold work ($\%CW$) and the corresponding true plastic strain $\varepsilon_T$ of the drawn rod.
> **Hint**
>
> For a round rod, $\%CW = [1 - (d_f/d_0)^2]\times 100$ and $\varepsilon_T = \ln(1/(1 - CW))$.
>
> **Work**
>
> $\%CW = [1 - (14.73/17.6)^2]\times 100 = 30.0\%$, $\varepsilon_T = \ln(1/(1 - 0.2995)) = 0.3560$.
>
> **Answer:** $%CW = 29.95$ %; $eps_T = 0.3560$

> [!question]- Part 2. Find the Hall-Petch yield strength $\sigma_y$ (MPa) of the annealed steel.
> **Hint**
>
> Convert $d_g$ from $\mu\text{m}$ to metres: $\sigma_y = \sigma_0 + k_y / \sqrt{d_g \times 10^{-6}}$.
>
> **Work**
>
> $\sigma_y = 60 + 0.65 / \sqrt{ 50\times 10^{-6}} = 151.9\text{ MPa}$.
>
> **Answer:** $sigma_y = 151.9$ MPa


## Terms

> [!question]- MPD1T1. Stiffness vs. Strength
> **Stiffness** is resistance to elastic deformation, governed by elastic modulus $E$ (set by atomic bonding, insensitive to heat treatment). **Strength** is the stress needed to cause plastic flow or fracture, and is structure-sensitive.

> [!question]- MPD1T2. Resilience vs. Toughness
> **Resilience** is the energy per unit volume absorbed elastically up to yield and recovered on unloading ($U_r = \sigma_y^2/2E$). **Toughness** is the total energy per unit volume absorbed up to fracture (both strength and ductility).

> [!question]- MPD1T3. Ductility, Malleability, Plasticity, and Brittleness
> **Ductility** is plastic strain at fracture (metals with $< 5\%$ elongation are considered **brittle**). **Malleability** is the ability to be hammered or rolled into thin sheets; **plasticity** is permanent deformation without fracture.

> [!question]- MPD1T4. Shore Scleroscope and Mohs Scale (including Mohs number 5)
> The **Shore scleroscope** measures hardness by the rebound height of a dropped diamond-tipped hammer. The **Mohs scale** ranks mineral scratch hardness from 1 (talc) to 10 (diamond), with **apatite** at number 5.

> [!question]- MPD1T5. Charpy vs. Izod Impact Test
> Both are notched-bar pendulum impact tests (not hardness tests). **Charpy** uses a horizontal simply supported 10x10x55 mm bar struck opposite the 45 deg V-notch; **Izod** uses a vertical cantilever bar struck on the notched side.

> [!question]- MPD1T6. Ductile-to-Brittle Transition Temperature (DBTT) / Nil-Ductility Temperature (NDT)
> The temperature below which a metal's impact energy drops steeply from a ductile fibrous upper shelf to a brittle cleavage lower shelf, often defined at 15 ft-lb (about 20 J), 27 J, or the mid-shelf energy.

> [!question]- MPD1T7. Beachmarks vs. Striations in Fatigue Fracture
> **Beachmarks** are macroscopic clamshell bands visible to the naked eye from load or operational interruptions. **Striations** are microscopic ridges seen under SEM, each marking the advance of one stress cycle.

> [!question]- MPD1T8. Creep vs. Stress Relaxation (and the three creep stages)
> **Creep** is time-dependent permanent strain under constant stress above $0.4\,T_m$ (K), moving through primary (decreasing rate), secondary (steady-state minimum rate), and tertiary (accelerating to rupture) stages. **Stress relaxation** is the drop in stress over time at constant strain.

> [!question]- MPD1T9. Slip System vs. Deformation Twinning
> A **slip system** is a densest crystal plane paired with a closest-packed direction along which dislocations glide (FCC has 12, BCC up to 48, HCP 3 basal). **Twinning** shears planes by a fraction of an atomic spacing into a mirror-image orientation, aiding further slip in HCP and low-$T$ BCC metals.

> [!question]- MPD1T10. Recovery, Recrystallization, Grain Growth, and Strain Aging
> **Recovery** relieves residual stresses with little strength drop; **recrystallization** forms new strain-free equiaxed grains (strength drops, ductility rises); **grain growth** coarsens grains above $T_R$. **Strain aging** is low-temperature heating after cold work where C and N pin dislocations, raising strength and lowering ductility.


## Theory check

> [!question]- MPD1C1. Will replacing annealed 1020 steel with quenched-and-tempered 4340 steel reduce the elastic deflection of a beam?
> No. Elastic deflection depends on Young's modulus $E$, which is fixed by atomic bonding. All steel grades share $E \approx 207$ GPa (30 million psi); heat treatment raises yield strength and hardness only.

> [!question]- MPD1C2. Why does engineering stress fall after UTS while true stress continues to rise up to fracture?
> Engineering stress divides load by the original area $A_0$. Once necking begins at $\varepsilon_T = n$, the local cross-sectional area $A$ shrinks faster than strain hardening raises $\sigma_T$, so total load $F = \sigma_T A$ drops even though true stress $F/A$ rises.

> [!question]- MPD1C3. How do ferritic carbon steel (BCC) and 304 austenitic stainless steel (FCC) differ in a Charpy test at $-75^\circ\text{C}$?
> Ferritic BCC steel is below its DBTT, where lattice resistance to dislocation glide rises sharply, causing brittle cleavage at low energy. Austenitic FCC 304 stainless steel has close-packed $\{111\}$ slip planes with no sharp DBTT and remains ductile at cryogenic temperatures.

> [!question]- MPD1C4. If a plate's fracture toughness $K_{Ic}$ drops from 50 to $35\text{ MPa}\sqrt{\text{m}}$ while the applied stress doubles, how does the critical crack length $a_c$ change?
> Because $a_c = (K_{Ic}/(Y\sigma))^2 / \pi \propto (K_{Ic}/\sigma)^2$, $a_c$ drops by $(35/50)^2 / 2^2 = 0.1225$, shrinking to about 12% of its original tolerable flaw size.

> [!question]- MPD1C5. How do ferrous and nonferrous $S$-$N$ curves differ, and why do shot peening, carburizing, and nitriding raise fatigue life?
> Ferrous alloys (steels) exhibit a horizontal endurance limit $S_e$ near $10^6$ to $10^7$ cycles, whereas nonferrous alloys (Al, Cu, Mg) have no plateau and quote fatigue strength at $5\times 10^8$ cycles. Shot peening, carburizing, and nitriding induce compressive residual surface stresses that oppose tensile crack opening.

> [!question]- MPD1C6. Why is a fine-grained alloy ($G = 12$) a poor choice for a turbine blade operating above $0.4\,T_m$?
> Above $0.4\,T_m$, grain-boundary sliding and fast boundary diffusion accelerate creep. Although fine grains raise room-temperature yield strength and lower DBTT, coarse-grained or single-crystal alloys resist high-temperature creep best.

> [!question]- MPD1C7. Can slip occur when $\phi = 90^\circ$ and $\lambda = 0^\circ$, and why is the Schmid factor capped at 0.5?
> No, because $\tau_R = \sigma\cos 90^\circ\cos 0^\circ = 0$ (the slip plane is parallel to the load axis). Because the slip-plane normal and slip direction are perpendicular, $\phi + \lambda \ge 90^\circ$ in 3-D, capping $\cos\phi\cos\lambda$ at $0.5$ when $\phi = \lambda = 45^\circ$.

> [!question]- MPD1C8. Is rolling pure lead 40% thinner at $25^\circ\text{C}$ cold working or hot working, and how do prior cold work and alloying shift $T_R$?
> It is hot working because lead ($T_m = 601$ K) has $T_R \approx 0.4\,T_m \approx -33^\circ\text{C}$, below room temperature, so it recrystallizes continuously. Higher prior cold work lowers $T_R$, whereas alloying raises $T_R$.
