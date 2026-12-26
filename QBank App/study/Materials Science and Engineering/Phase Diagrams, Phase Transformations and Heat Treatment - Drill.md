---
type: drill-set
generated: drill_to_md
drill: mat-phase-diagrams-phase
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Materials Science and Engineering
semester: 3rd Year - 2nd Semester
topic: "Phase Diagrams, Phase Transformations and Heat Treatment"
companion: "[[Phase Diagrams, Phase Transformations and Heat Treatment - Reviewer]]"
tags:
  - drill
---
# Phase Diagrams, Phase Transformations and Heat Treatment - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Phase Diagrams, Phase Transformations and Heat Treatment - Reviewer]].

## Formulas from memory

> [!question]- PD1F1. Gibbs phase rule in general form and condensed form at constant pressure
> $$P + F = C + N$$ With both temperature and pressure variable, $N = 2$ ($F = C - P + 2$). For condensed alloy diagrams at fixed pressure (1 atm), $N = 1$: $$P + F = C + 1 \quad (F = C - P + 1)$$

> [!question]- PD1F2. Lever rule for phase mass fractions ($W_\alpha, W_\beta$) across a two-phase tie line ($C_\alpha < C_0 < C_\beta$)
> $$W_\alpha = \frac{C_\beta - C_0}{C_\beta - C_\alpha}, \qquad W_\beta = \frac{C_0 - C_\alpha}{C_\beta - C_\alpha} = 1 - W_\alpha$$ Mass balance check: $W_\alpha C_\alpha + W_\beta C_\beta = C_0$.

> [!question]- PD1F3. Phase density from component weight percents ($C_1, C_2$) and volume fraction ($V_\alpha$) from mass fractions ($W_\alpha, W_\beta$)
> $$\rho_{\text{phase}} = \frac{100}{C_1/\rho_1 + C_2/\rho_2}, \qquad V_\alpha = \frac{W_\alpha/\rho_\alpha}{W_\alpha/\rho_\alpha + W_\beta/\rho_\beta}$$ where $C_1 + C_2 = 100\text{ wt\%}$ and densities are in $\text{g/cm}^3$.

> [!question]- PD1F4. Proeutectoid ferrite ($W_{\alpha'}$) and pearlite ($W_p$) mass fractions in a slow-cooled hypoeutectoid steel ($0.022 < C_0 < 0.76\text{ wt\% C}$)
> $$W_{\alpha'} = \frac{0.76 - C_0}{0.76 - 0.022}, \qquad W_p = \frac{C_0 - 0.022}{0.76 - 0.022} = 1 - W_{\alpha'}$$ Uses the tie line from $\alpha$ ($0.022\text{ wt\% C}$) to eutectoid $\gamma$ ($0.76\text{ wt\% C}$).

> [!question]- PD1F5. Proeutectoid cementite ($W_{\text{Fe}_3\text{C}'}$) in hypereutectoid steel ($0.76 < C_0 < 2.14\text{ wt\% C}$) and total ferrite/cementite fractions for any steel
> $$W_{\text{Fe}_3\text{C}'} = \frac{C_0 - 0.76}{6.70 - 0.76}, \qquad W_p = 1 - W_{\text{Fe}_3\text{C}'}$$ Total phases always use the full tie line: $$W_\alpha = \frac{6.70 - C_0}{6.70 - 0.022}, \qquad W_{\text{Fe}_3\text{C}} = 1 - W_\alpha$$

> [!question]- PD1F6. Carbon content ($C_0$) of a slow-cooled hypoeutectoid steel from its proeutectoid ferrite ($W_{\alpha'}$) or pearlite ($W_p$) fraction
> $$C_0 = 0.76 - W_{\alpha'}(0.76 - 0.022) = 0.022 + W_p(0.76 - 0.022)$$ where $W_{\alpha'}$ and $W_p$ are mass fractions (0 to 1) and $C_0$ is in wt% C.

> [!question]- PD1F7. Homogeneous nucleation bulk free-energy change ($\Delta G_v$), critical radius ($r^*$), and activation barrier ($\Delta G^*$)
> $$\Delta G_v \approx -\frac{\Delta H_f \Delta T}{T_m}, \qquad r^* = \frac{2\gamma T_m}{\Delta H_f \Delta T}, \qquad \Delta G^* = \frac{16\pi\gamma^3 T_m^2}{3(\Delta H_f)^2 (\Delta T)^2}$$ with $\gamma$ in $\text{J/m}^2$, $\Delta H_f$ in $\text{J/m}^3$, and $T_m, \Delta T$ in K.

> [!question]- PD1F8. Heterogeneous nucleation energy barrier ($\Delta G^*_{\text{het}}$) and wetting shape factor $S(\theta)$
> $$\Delta G^*_{\text{het}} = \Delta G^*_{\text{hom}}\,S(\theta), \qquad S(\theta) = \frac{(2 + \cos\theta)(1 - \cos\theta)^2}{4}$$ where $\theta$ is the wetting contact angle on the mold wall or inclusion.

> [!question]- PD1F9. Avrami equation for isothermal fraction transformed ($y$) and its solved form for $k$ or $t$
> $$y = 1 - \exp(-kt^n), \qquad kt^n = -\ln(1 - y)$$ where $t$ is time (s), $k$ is the temperature-dependent rate constant, and $n$ is the Avrami exponent.

> [!question]- PD1F10. Arrhenius transformation rate ($r = 1/t_{0.5}$) and two-temperature formula for activation energy ($Q$)
> $$r = \frac{1}{t_{0.5}} = A\exp\left(-\frac{Q}{RT}\right), \qquad Q = \frac{R\ln(t_{0.5,1}/t_{0.5,2})}{1/T_1 - 1/T_2}$$ with $R = 8.314\text{ J/(mol}\cdot\text{K)}$ and $T_1, T_2$ in K.

> [!question]- PD1F11. Andrews' empirical equation for martensite start temperature ($M_s$ in deg C)
> $$M_s\;(\text{deg C}) = 539 - 423\,\text{C} - 30.4\,\text{Mn} - 17.7\,\text{Ni} - 12.1\,\text{Cr} - 7.5\,\text{Mo}$$ with all alloy concentrations entered directly in wt%.

> [!question]- PD1F12. Induction-hardening eddy-current skin depth ($\delta$) and frequency ratio for changing depth
> $$\delta = \sqrt{\frac{\rho}{\pi f \mu_r \mu_0}}, \qquad \frac{f_2}{f_1} = \left(\frac{\delta_1}{\delta_2}\right)^2$$ with $\rho$ in $\Omega\cdot\text{m}$, $f$ in Hz, and $\mu_0 = 4\pi \times 10^{-7}\text{ H/m}$.


## Problems with fresh numbers

### PD1P1

A Pb-Sn alloy containing 62 wt% Sn is slow cooled into the $\alpha + \beta$ field, where the tie line meets the $\alpha$ solvus at 14 wt% Sn and the $\beta$ solvus at 99 wt% Sn. Take $\rho_{\text{Pb}} = 11.23\text{ g/cm}^3$ and $\rho_{\text{Sn}} = 7.24\text{ g/cm}^3$.

> [!question]- Part 1. Find the mass fractions $W_\alpha$ and $W_\beta$ (as decimals).
> **Hint**
>
> Use the opposite lever arm: $W_\alpha = (C_\beta - C_0)/(C_\beta - C_\alpha)$ and $W_\beta = 1 - W_\alpha$.
>
> **Work**
>
> $W_\alpha = (99 - 62)/(99 - 14) = 0.435$, $W_\beta = 1 - 0.435 = 0.565$.
>
> **Answer:** $W_a = 0.4353$; $W_b = 0.5647$

> [!question]- Part 2. Compute the phase densities and find the volume fractions $V_\alpha$ and $V_\beta$ (as decimals).
> **Hint**
>
> $\rho_{\text{phase}} = 100/(C_{\text{Sn}}/\rho_{\text{Sn}} + C_{\text{Pb}}/\rho_{\text{Pb}})$, then $V_\alpha = (W_\alpha/\rho_\alpha)/(W_\alpha/\rho_\alpha + W_\beta/\rho_\beta)$ and $V_\beta = 1 - V_\alpha$.
>
> **Work**
>
> $\rho_\alpha = 100/(14/7.24 + (100-14)/11.23) = 10.43\text{ g/cm}^3$, $\rho_\beta = 100/(99/7.24 + (100-99)/11.23) = 7.27\text{ g/cm}^3$; $V_\alpha = (0.435/10.43)/(0.435/10.43 + 0.565/7.27) = 0.349$, $V_\beta = 1 - 0.349 = 0.651$.
>
> **Answer:** $V_a = 0.3495$; $V_b = 0.6505$

### PD1P2

A slow-cooled hypoeutectoid plain carbon steel contains 0.54 wt% C. Use $C_\alpha = 0.022\text{ wt\% C}$, $C_p = 0.76\text{ wt\% C}$, and $C_{\text{Fe}_3\text{C}} = 6.70\text{ wt\% C}$ just below $727\text{ deg C}$.

> [!question]- Part 1. Find the mass percentages of proeutectoid ferrite ($W_{\alpha'}$) and pearlite ($W_p$).
> **Hint**
>
> Use the $0.022$ to $0.76\text{ wt\% C}$ tie line for microconstituents.
>
> **Work**
>
> $W_{\alpha'} = 100(0.76 - 0.54)/(0.76 - 0.022) = 29.8\%$, $W_p = 100 - 29.8 = 70.2\%$.
>
> **Answer:** $W_alpha_prime = 29.81$ %; $W_pearlite = 70.19$ %

> [!question]- Part 2. Find the total mass percentages of ferrite ($W_\alpha$) and cementite ($W_{\text{Fe}_3\text{C}}$).
> **Hint**
>
> Use the full $0.022$ to $6.70\text{ wt\% C}$ tie line for total phases.
>
> **Work**
>
> $W_\alpha = 100(6.70 - 0.54)/(6.70 - 0.022) = 92.2\%$, $W_{\text{Fe}_3\text{C}} = 100 - 92.2 = 7.76\%$.
>
> **Answer:** $W_alpha_total = 92.24$ %; $W_Fe3C_total = 7.757$ %

### PD1P3

A micrograph of a slow-cooled hypoeutectoid plain carbon steel shows 86% pearlite by mass (balance proeutectoid ferrite). Use $C_\alpha = 0.022$, $C_p = 0.76$, and $C_{\text{Fe}_3\text{C}} = 6.70\text{ wt\% C}$.

> [!question]- Part 1. Find the proeutectoid ferrite percentage and the carbon content $C_0$ (in wt% C).
> **Hint**
>
> $W_{\alpha'} = 100\% - W_p$ and $C_0 = 0.022 + W_p(0.76 - 0.022)$.
>
> **Work**
>
> $W_{\alpha'} = 100 - 86 = 14\%$; $C_0 = 0.022 + (86/100)(0.738) = 0.657\text{ wt\% C}$.
>
> **Answer:** $W_alpha_prime = 14.00$ %; $C0 = 0.6567$ wt% C

> [!question]- Part 2. Find the total cementite percentage $W_{\text{Fe}_3\text{C}}$ in this steel.
> **Hint**
>
> $W_{\text{Fe}_3\text{C}} = 100(C_0 - 0.022)/(6.70 - 0.022)$.
>
> **Work**
>
> $W_{\text{Fe}_3\text{C}} = 100(0.657 - 0.022)/(6.70 - 0.022) = 9.50\%$.
>
> **Answer:** $W_Fe3C_total = 9.504$ %

### PD1P4

Pure FCC copper ($T_m = 1356\text{ K}$, $\Delta H_f = 1.77 \times 10^9\text{ J/m}^3$, lattice parameter $a = 0.3615\text{ nm}$) solidifies homogeneously with interfacial energy $\gamma = 0.22\text{ J/m}^2$ at an undercooling of $\Delta T = 260\text{ K}$. Use $k = 1.3806 \times 10^{-23}\text{ J/K}$.

> [!question]- Part 1. Find the bulk free-energy change $\Delta G_v$ (in $\text{MJ/m}^3$, include sign) and the critical radius $r^*$ (in nm).
> **Hint**
>
> $\Delta G_v = -\Delta H_f \Delta T / T_m$ and $r^* = 2\gamma T_m / (\Delta H_f \Delta T)$.
>
> **Work**
>
> $\Delta G_v = -(1.77\times 10^9)(260)/1356 = -339.4\text{ MJ/m}^3$; $r^* = 2(0.22)(1356)/[(1.77\times 10^9)(260)] = 1.30\text{ nm}$.
>
> **Answer:** $dGv = -339.4$ MJ/m^3; $r* = 1.296$ nm

> [!question]- Part 2. Find the nucleation barrier $\Delta G^*$ (in $10^{-18}\text{ J}$), the ratio $\Delta G^*/(kT)$, and the number of atoms $N_{\text{atoms}}$ in a critical nucleus.
> **Hint**
>
> $\Delta G^* = 16\pi\gamma^3 T_m^2 / [3(\Delta H_f)^2(\Delta T)^2]$, $T = T_m - \Delta T$, and an FCC cell has 4 atoms in $a^3$.
>
> **Work**
>
> $\Delta G^* = 1.55 \times 10^{-18}\text{ J}$; $T = 1096\text{ K} \Rightarrow \Delta G^*/(kT) = 102.4$; $N_{\text{atoms}} = [(4/3)\pi(1.30)^3]/(0.3615^3/4) = 773$.
>
> **Answer:** $dG* = 1.549$ 10^-18 J; $dG*/kT = 102.4$; $N_atoms = 772.9$ atoms

### PD1P5

An isothermal solid-state transformation follows the Avrami equation $y = 1 - \exp(-kt^n)$ with exponent $n = 1.5$ and half-transformation time $t_{0.5} = 120\text{ s}$.

> [!question]- Part 1. Find the percent transformed $y$ at $t = 180\text{ s}$.
> **Hint**
>
> First solve $k = -\ln(0.5)/t_{0.5}^n$, then evaluate $y = 100[1 - \exp(-kt^n)]$.
>
> **Work**
>
> $k = -\ln(0.5)/120^{ 1.5 }$; $y(180\text{ s}) = 100[1 - \exp(-k(180)^{ 1.5 })] = 72.0\%$.
>
> **Answer:** $y = 72.01$ %

> [!question]- Part 2. Find the time $t$ (in s) required to reach 99% transformation.
> **Hint**
>
> $t = [-\ln(1 - y)/k]^{1/n}$.
>
> **Work**
>
> $t = [-\ln(1 - 99/100)/k]^{1/1.5} = 424.1\text{ s}$.
>
> **Answer:** $t = 424.1$ s

### PD1P6

For an isothermal transformation obeying $r = 1/t_{0.5} = A\exp(-Q/RT)$, the half-time is $t_{0.5} = 600\text{ s}$ at $540\text{ deg C}$ and $t_{0.5} = 40.0\text{ s}$ at $630\text{ deg C}$. Use $R = 8.314\text{ J/(mol}\cdot\text{K)}$.

> [!question]- Part 1. Find the activation energy $Q$ in $\text{kJ/mol}$.
> **Hint**
>
> Convert both temperatures to Kelvin: $Q = R\ln(t_1/t_2)/(1/T_1 - 1/T_2)$.
>
> **Work**
>
> $T_1 = 813.15\text{ K}$, $T_2 = 903.15\text{ K}$; $Q = 8.314\ln(600/40.0)/(1/813.15 - 1/903.15) = 183.7\text{ kJ/mol}$.
>
> **Answer:** $Q = 183.7$ kJ/mol

> [!question]- Part 2. Predict the half-time $t_{0.5}$ (in s) at $585\text{ deg C}$.
> **Hint**
>
> $t_3 = t_1 \exp[(Q/R)(1/T_3 - 1/T_1)]$.
>
> **Work**
>
> $T_3 = 858.15\text{ K}$; $t_3 = 600\exp[(183,719/8.314)(1/858.15 - 1/813.15)] = 144\text{ s}$.
>
> **Answer:** $t_0.5 = 144.3$ s

### PD1P7

A low-alloy steel has composition 0.45 wt% C, 1.00 wt% Mn, 1.60 wt% Ni, 0.90 wt% Cr, and 0.15 wt% Mo.

> [!question]- Part 1. Estimate the martensite start temperature $M_s$ (in deg C) using Andrews' equation.
> **Hint**
>
> $M_s = 539 - 423\,\text{C} - 30.4\,\text{Mn} - 17.7\,\text{Ni} - 12.1\,\text{Cr} - 7.5\,\text{Mo}$.
>
> **Work**
>
> $M_s = 539 - 423(0.45) - 30.4(1.00) - 17.7(1.60) - 12.1(0.90) - 7.5(0.15) = 277.9\text{ deg C}$.
>
> **Answer:** $M_s = 277.9$ deg C

> [!question]- Part 2. Find the shift $\Delta M_s = M_{s,\text{alloy}} - M_{s,\text{Fe-C}}$ (in deg C, include sign) caused by the substitutional alloying elements relative to a binary Fe-C steel of the same carbon content.
> **Hint**
>
> $M_{s,\text{Fe-C}} = 539 - 423\,\text{C}$, and $\Delta M_s = M_{s,\text{alloy}} - M_{s,\text{Fe-C}}$.
>
> **Work**
>
> $M_{s,\text{Fe-C}} = 348.6\text{ deg C}$; $\Delta M_s = 277.9 - 348.6 = -70.7\text{ deg C}$.
>
> **Answer:** $Delta M_s = -70.73$ deg C

### PD1P8

Hot nonmagnetic austenitic steel ($\mu_r = 1$, electrical resistivity $\rho = 0.85 \times 10^{-6}\text{ }\Omega\cdot\text{m}$) is induction-hardened at a coil frequency of $f_1 = 25\text{ kHz}$. Use $\mu_0 = 4\pi \times 10^{-7}\text{ H/m}$.

> [!question]- Part 1. Find the eddy-current skin depth $\delta_1$ in mm.
> **Hint**
>
> $\delta = \sqrt{\rho / (\pi f \mu_r \mu_0)}$, then multiply by $1000$ to convert m to mm.
>
> **Work**
>
> $\delta_1 = \sqrt{(0.85\times 10^{-6}) / [\pi(25000) (1)(4\pi\times 10^{-7})]} = 2.93\text{ mm}$.
>
> **Answer:** $delta_1 = 2.935$ mm

> [!question]- Part 2. Find the new frequency $f_2$ (in kHz) required to change the skin depth to $\delta_2 = 1.17\text{ mm}$.
> **Hint**
>
> $f_2 / f_1 = (\delta_1 / \delta_2)^2$.
>
> **Work**
>
> $f_2 = 25(2.93/1.17)^2 = 156.2\text{ kHz}$.
>
> **Answer:** $f_2 = 156.2$ kHz


## Terms

> [!question]- PD1T1. Phase vs. microconstituent
> A **phase** is a homogeneous region with uniform physical and chemical characteristics and a distinct boundary (e.g., ferrite or cementite). A **microconstituent** is a recognizable structural feature under the microscope that may contain more than one phase (e.g., pearlite contains both ferrite and cementite).

> [!question]- PD1T2. Liquidus, solidus, solvus, and tie line
> **Liquidus:** curve above which the alloy is completely liquid. **Solidus:** curve below which it is completely solid. **Solvus:** solid solubility limit separating a single solid solution from a two-phase solid field. **Tie line:** horizontal line across a two-phase field at constant temperature whose endpoints give the phase compositions.

> [!question]- PD1T3. Coring and homogenizing (diffusion annealing)
> **Coring** is a nonuniform composition gradient inside cast grains caused by fast cooling when solid-state diffusion lags behind equilibrium (grain cores stay rich in the higher-melting element). **Homogenizing** removes coring by holding the casting just below the solidus (1100 to 1200 deg C for steels) to allow diffusion.

> [!question]- PD1T4. Eutectic, eutectoid, and peritectic invariant reactions ($F = 0$ at 1 atm)
> **Eutectic:** $L \to S_1 + S_2$ (Fe-C: 1147 deg C, 4.30 wt% C). **Eutectoid:** $S_1 \to S_2 + S_3$ (Fe-C: 727 deg C, 0.76 wt% C). **Peritectic:** $L + S_1 \to S_2$ (Fe-C: 1493 deg C, $L + \delta \to \gamma$).

> [!question]- PD1T5. Ferrite ($\alpha$), Austenite ($\gamma$), and Cementite ($\text{Fe}_3\text{C}$)
> **Ferrite ($\alpha$):** soft, ductile BCC solid solution (50 to 80 HB, max 0.022 wt% C at 727 deg C, ferromagnetic below 768 deg C). **Austenite ($\gamma$):** soft, nonmagnetic FCC solid solution (912 to 1394 deg C in pure Fe, max 2.14 wt% C at 1147 deg C). **Cementite ($\text{Fe}_3\text{C}$):** hard, brittle orthorhombic compound (6.70 wt% C, 800 to 1400 HB).

> [!question]- PD1T6. Pearlite vs. Ledeburite
> **Pearlite** is the eutectoid lamellar mixture of $\alpha$-ferrite (88.9%) and $\text{Fe}_3\text{C}$ (11.1%) formed at 727 deg C and 0.76 wt% C. **Ledeburite** is the eutectic mixture of austenite and $\text{Fe}_3\text{C}$ formed at 1147 deg C and 4.30 wt% C in cast irons.

> [!question]- PD1T7. Critical lines ($A_1$, $A_3$, $A_{\text{cm}}$), $c$/$r$ suffixes, decalescence, and recalescence
> $A_1$ (727 deg C) is the lower critical eutectoid line; $A_3$ is the $\alpha+\gamma/\gamma$ boundary (hypoeutectoid); $A_{\text{cm}}$ is the $\gamma+\text{Fe}_3\text{C}/\gamma$ boundary (hypereutectoid). Suffixes $c$ (heating) and $r$ (cooling) mark thermal hysteresis. **Decalescence** is the endothermic pause on heating through $A_1$; **recalescence** is exothermic heat release on cooling.

> [!question]- PD1T8. Martensite, troostite, and sorbite
> **Martensite** is a supersaturated, diffusionless BCT solid solution of carbon in iron formed by rapid quenching below $M_s$ (hardest, most brittle constituent). In older board terminology, tempered martensite formed at 200 to 400 deg C was called **troostite**, and at 375 to 650 deg C was called **sorbite**.

> [!question]- PD1T9. Bainite (upper and lower) vs. Spheroidite
> **Bainite** is a ferrite-plus-carbide microconstituent formed between 250 and 540 deg C (upper feathery bainite at 350 to 540 deg C; lower acicular bainite at 250 to 350 deg C, strong and tough). **Spheroidite** consists of globular $\text{Fe}_3\text{C}$ in a ferrite matrix (held ~700 deg C for 15 to 25 h); it is the softest, most machinable high-C steel structure.

> [!question]- PD1T10. Full annealing vs. Normalizing
> **Full annealing** heats steel $30$ to $50\text{ deg C}$ above $A_3$ (hypo) or $A_1$ (hyper) and **furnace cools** to produce coarse pearlite with maximum ductility. **Normalizing** heats $55$ to $85\text{ deg C}$ (~100 deg F) above $A_3$ or $A_{\text{cm}}$ and cools in **still air** to produce finer pearlite, refined grains, and dissolved carbide networks.

> [!question]- PD1T11. Martempering vs. Austempering
> **Martempering** quenches austenite into a hot bath just above $M_s$, equalizes surface and core temperature, air-cools through $M_s$ to form **martensite** with minimal distortion, and **requires tempering**. **Austempering** quenches into the bainite zone (250 to 400 deg C) and holds until 100% **bainite** forms; **no tempering** is required.

> [!question]- PD1T12. Carburizing, Nitriding, Cyaniding, and Carbonitriding
> **Carburizing** diffuses C into low-C steel at 900 to 950 deg C (quenched). **Nitriding** diffuses N from $\text{NH}_3$ gas into alloy steel at 500 to 550 deg C below $A_1$ (**no quench**). **Cyaniding** diffuses C + N in a molten NaCN bath (760 to 870 deg C, quenched); **carbonitriding** diffuses C + N from a gas mixture (700 to 900 deg C, oil quenched).


## Theory check

> [!question]- PD1C1. Why do a pure metal and a eutectic alloy freeze at a constant-temperature plateau, while a solid-solution alloy freezes over a temperature range?
> At fixed pressure ($N = 1$), a pure metal ($C = 1, P = 2$) and a binary eutectic ($C = 2, P = 3$) both have $F = C + 1 - P = 0$, so temperature cannot change until freezing finishes. A two-phase solid-solution alloy ($C = 2, P = 2$) has $F = 1$, so temperature drops continuously across the freezing range.

> [!question]- PD1C2. Why does the pearlite-bainite transformation curve on a TTT diagram have a C-shape with a nose near 540 deg C?
> Just below $A_1$, diffusion is fast but undercooling $\Delta T$ is small, so nucleation is slow. Far below the nose, undercooling is large but atomic diffusion is sluggish. At the nose (~540 deg C), both nucleation and diffusion are appreciable, giving the shortest incubation time (~1 s).

> [!question]- PD1C3. How do CCT curves shift relative to isothermal TTT curves, and how do alloying elements (Cr, Mo, Ni, Mn) affect the critical cooling rate $CR_M$?
> Continuous cooling shifts CCT curves **down and to the right** (lower temperatures and longer times) compared to TTT curves. Alloying elements slow diffusion and shift the CCT nose further right, which **lowers** $CR_M$ and lets the steel form martensite in oil or air instead of water.

> [!question]- PD1C4. Why does holding a steel longer at a constant temperature between $M_s$ and $M_f$ not form more martensite, and why can quenching crack the part?
> Martensite formation is **diffusionless and athermal**: the fraction transformed depends only on the temperature reached below $M_s$, not holding time. The FCC-to-BCT shear causes a 3 to 4% volume expansion; when the surface transforms before the core, high residual tensile stresses can cause quench cracks.

> [!question]- PD1C5. AISI 1040 and AISI 4340 both have 0.40 wt% C. Why do they reach the same ~56 to 58 HRC at the quenched end of a Jominy bar, yet differ sharply at 20 mm?
> Maximum martensite hardness depends almost solely on **carbon content** (both are 0.40 wt% C, so both hit ~56 to 58 HRC where cooling forms 100% martensite). **Hardenability** (depth of hardening) depends on alloying elements: Ni-Cr-Mo in 4340 shifts the CCT nose right so it stays ~54 HRC at 20 mm, while plain 1040 drops to ~27 HRC (pearlite).

> [!question]- PD1C6. Why is a hypereutectoid steel (e.g., 1.1 wt% C) full-annealed just above $A_1$ instead of above $A_{\text{cm}}$, whereas normalizing heats it above $A_{\text{cm}}$?
> Heating above $A_{\text{cm}}$ and furnace cooling re-precipitates a continuous, brittle proeutectoid cementite network along austenite grain boundaries. Full annealing just above $A_1$ avoids dissolving all carbides into a continuous network; normalizing heats above $A_{\text{cm}}$ to dissolve old networks, then air-cools fast enough to prevent a thick brittle network from reforming.

> [!question]- PD1C7. Name the three stages of a liquid quench and rank brine, water, oil, and still air by Grossmann quench severity $H$.
> The three stages are (A) **vapor blanket** (slow, insulating gas film), (B) **nucleate boiling** (maximum cooling rate as the film breaks), and (C) **liquid cooling** (slow convection). Severity ranking: **brine** ($H \approx 2.0$) > **water** ($H \approx 1.0$) > **oil** ($H \approx 0.3$) > **still air** ($H \approx 0.02$).

> [!question]- PD1C8. Distinguish tempered-martensite embrittlement from temper embrittlement in steels.
> **Tempered-martensite embrittlement** occurs when tempering in the **260 to 370 deg C** (500 to 700 deg F) range, causing a drop in impact toughness. **Temper embrittlement** occurs in Cr-Ni or Cr-Mn alloy steels held in or cooled slowly through **375 to 575 deg C** due to impurity segregation at grain boundaries; Mo additions and rapid cooling after tempering prevent it.

> [!question]- PD1C9. Why does nitriding produce less distortion than carburizing, and why can induction hardening not harden AISI 1020 steel?
> Nitriding runs at **500 to 550 deg C** (below $A_1$), so no austenite-to-martensite phase change or quench occurs. Induction hardening does not add carbon to the surface, so the base steel must already contain **0.40 to 0.60 wt% C** (plain 1020 at 0.20 wt% C cannot quench-harden).

> [!question]- PD1C10. What phase-diagram feature is required for precipitation (age) hardening, why is Al-Cu soft right after quenching, and what causes overaging?
> The diagram must have a **solvus line whose solid solubility decreases as temperature drops**. Right after solution treatment and quenching, Cu is trapped in a soft supersaturated solid solution with no precipitates yet to block dislocations. Holding too long or too hot coarsens fine coherent GP zones into equilibrium $\text{CuAl}_2$ (**overaging**), lowering hardness.
