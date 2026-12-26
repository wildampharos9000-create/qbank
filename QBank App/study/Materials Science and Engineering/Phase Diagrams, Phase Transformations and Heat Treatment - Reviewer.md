---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Materials Science and Engineering
topic: "Heat treatment"
drill: mat-phase-diagrams-phase
board-subject: MD
tags:
  - materials-science-and-engineering
  - phase-diagrams
  - heat-treatment
  - reviewer
---

# Phase Diagrams, Phase Transformations and Heat Treatment - Reviewer

> [!abstract] What this lesson asks for
> - Read binary isomorphous and eutectic diagrams, apply the Gibbs phase rule, and compute phase and microconstituent fractions with the lever rule.
> - Identify Fe-Fe$_3$C phases, invariant reactions, critical lines ($A_1$, $A_3$, $A_{\text{cm}}$), and slow-cooled steel microstructures.
> - Compute critical nucleation radius, Avrami times, Arrhenius activation energy, Andrews' $M_s$, and induction skin depth.
> - Match TTT/CCT paths, industrial heat treatments, Jominy hardenability, case hardening, and precipitation hardening to temperatures, cooling media, and properties.

Full treatment, derivations and every worked step: [[Phase Diagrams, Phase Transformations and Heat Treatment]].

## 1. Terms

- **Phase and microconstituent:** A phase is a homogeneous region with uniform properties and a distinct boundary. A microconstituent (like pearlite) is a recognizable structural feature that can contain two phases.
- **Liquidus, solidus, solvus:** Boundaries for all-liquid, all-solid, and solid solubility limit.
- **Coring:** Nonuniform grain composition from fast cooling; grain cores stay rich in the higher-melting element. Removed by **homogenizing** below the solidus.
- **Invariant reactions ($F=0$, fixed pressure):** **Eutectic** ($L\to S_1+S_2$), **eutectoid** ($S_1\to S_2+S_3$), **peritectic** ($L+S_1\to S_2$), **congruent** (no composition change).
- **Ferrite ($\alpha$):** BCC solid solution; soft, ductile (50 to 80 HB), max 0.022 wt% C at 727 deg C, ferromagnetic below the **Curie temperature** (768 to 770 deg C).
- **Austenite ($\gamma$):** FCC solid solution (912 to 1394 deg C in pure Fe); nonmagnetic, max 2.14 wt% C at 1147 deg C.
- **Cementite ($\text{Fe}_3\text{C}$):** Hard, brittle orthorhombic compound (800 to 1400 HB) at 6.70 wt% C.
- **Pearlite and ledeburite:** Pearlite is lamellar $\alpha+\text{Fe}_3\text{C}$ (88.9 % $\alpha$, 11.1 % $\text{Fe}_3\text{C}$) at 727 deg C, 0.76 wt% C (older texts: 723 deg C, 0.80 wt% C). Ledeburite is eutectic $\gamma+\text{Fe}_3\text{C}$ at 1147 deg C, 4.30 wt% C.
- **Critical lines:** **$A_1$** (727 deg C, eutectoid), **$A_3$** ($\alpha+\gamma/\gamma$), **$A_{\text{cm}}$** ($\gamma+\text{Fe}_3\text{C}/\gamma$). Suffixes $c$/$r$ mark heating/cooling hysteresis. **Decalescence** is the endothermic pause on heating through $A_1$; **recalescence** is exothermic heat release on cooling.

![[4.4-03-fe-fe3c-diagram.png|420]]
*Fe-Fe$_3$C diagram up to 6.70 wt% C showing peritectic (1493 deg C), eutectic (1147 deg C), and eutectoid (727 deg C) lines. (Callister, Phase Diagrams)*

![[4.4-04-steel-corner-fe-fe3c.png|420]]
*Steel corner of Fe-Fe$3$C showing $A_1$, $A_3$, $A{\text{cm}}$, and slow-cooled microconstituents. (Callister, Phase Diagrams)*

| Microconstituent | Formation | Structure and properties |
| :---- | :---- | :---- |
| **Coarse / fine pearlite** | Furnace cool / air cool | Thick / thin $\alpha+\text{Fe}_3\text{C}$ lamellae; fine is harder |
| **Upper / lower bainite** | 350 to 540 / 250 to 350 deg C | $\alpha$ laths/plates + carbides; lower bainite is strong and tough |
| **Spheroidite** | Hold ~700 deg C (<$A_1$), 15 to 25 h | Globular $\text{Fe}_3\text{C}$ in $\alpha$; softest, best machinability |
| **Martensite** | Quench past CCT nose below $M_s$ | Diffusionless, athermal BCT solid solution; hardest, brittle |
| **Tempered martensite** | Reheat martensite 150 to 650 deg C | Fine $\text{Fe}_3\text{C}$ in $\alpha$; strong with restored toughness |

![[4.4-07-ttt-eutectoid-steel.png|420]]
*Eutectoid TTT diagram showing pearlite/bainite C-curves, nose near 540 deg C (~1 s), $A_1$, and $M_s$/50 %/90 % M lines. (Callister, Transformations)*

- **CCT and critical cooling rate ($CR_M$):** Continuous cooling shifts curves down and right from TTT. $CR_M$ is the minimum cooling rate missing the CCT nose for 100 % martensite.

| Process | Temperature / medium | Cooling | Key result |
| :---- | :---- | :---- | :---- |
| **Full annealing** | $A_3$ or $A_1+30\text{ to }50$ deg C | Furnace cool | Coarse pearlite; max ductility |
| **Normalizing** | $A_3$ or $A_{\text{cm}}+55\text{ to }85$ deg C | Still air | Fine pearlite; refines grain, dissolves cementite network |
| **Stress-relief / process** | Below $A_1$ (540 to 650 deg C) | Slow / air | Relieves stress or recrystallizes cold-worked steel |
| **Hardening** | $A_3$ or $A_1+30\text{ to }50$ deg C | Faster than $CR_M$ | Martensite; plain C steel needs $\ge 0.35$ to 0.40 wt% C |
| **Tempering (drawing)** | 150 to 650 deg C (<$A_1$) | Air cool | Restores toughness; avoid 260 to 370 deg C embrittlement |
| **Martempering** | Quench just above $M_s$, equalize | Air through $M_s$ | Martensite, low distortion; **must temper after** |
| **Austempering** | Quench to 250 to 400 deg C, hold | Air cool | Lower bainite (45 to 55 HRC); **no tempering** |
| **Carburizing** | 900 to 950 deg C, C medium | Quench | Adds C to 0.10 to 0.25 % C steel; 0.5 to 2.0 mm case |
| **Nitriding** | 500 to 550 deg C, $\text{NH}_3$ (<$A_1$) | **No quench** | Adds N to alloy steel; 900 to 1100 HV, least distortion |
| **Cyaniding / Carbonitriding** | 760 to 870 deg C (NaCN) / 700 to 900 deg C (gas) | Quench | Adds C + N; thin hard case (0.05 to 0.75 mm) |
| **Flame / Induction** | Rapid surface heat above $A_3$ | Water spray | Needs 0.40 to 0.60 % C steel; no composition change |
| **Precipitation hardening** | Solutionize in $\alpha$, quench, age (130 to 190 deg C) | Water quench | Needs falling solvus; overaging softens |

![[4.4-11-heat-treatment-temperature-ranges.png|420]]
*Industrial heat-treatment temperature windows on the Fe-Fe$_3$C steel corner. (Callister, Transformations; ASM, Heat Treating)*

- **Quench severity ($H$):** Brine (2.0) > water (1.0) > oil (0.3) > still air (0.02). Stages: vapor blanket, nucleate boiling (fastest), liquid convection.
- **Hardness vs. hardenability:** Max martensite hardness depends on **carbon content** (~65 HRC peak). **Hardenability** (depth of martensite) depends on **alloying elements** (Cr, Mo, Mn, Ni, B) and coarse austenite grains, measured by the **Jominy end-quench test** (ASTM A255: 25.4 by 100 mm bar, 24 deg C water jet, 12.5 mm orifice, 65 mm height).

![[4.4-10-jominy-test-and-curves.png|420]]
*Jominy fixture and hardenability curves for four 0.40 wt% C steels (1040, 8640, 4140, 4340). (Callister, Transformations)*

## 2. Formulas

$$P+F=C+N\ (N=1), \qquad W_\alpha=\frac{C_\beta-C_0}{C_\beta-C_\alpha}, \qquad W_\beta=1-W_\alpha$$

$$V_\alpha=\frac{W_\alpha/\rho_\alpha}{W_\alpha/\rho_\alpha+W_\beta/\rho_\beta}, \qquad \rho_{\text{phase}}=\frac{100}{C_1/\rho_1+C_2/\rho_2}$$

$$W_{\alpha'}=\frac{0.76-C_0}{0.76-0.022}\ (C_0<0.76), \qquad W_{\text{Fe}_3\text{C}'}=\frac{C_0-0.76}{6.70-0.76}\ (C_0>0.76), \qquad W_p=1-W_{\text{pro}}$$

- $P$ phases, $C$ components, $F$ degrees of freedom; $C_0, C_\alpha, C_\beta$ in wt%; $W$ mass fraction; $V$ volume fraction; $\rho$ in g/cm$^3$. Reverse hypoeutectoid carbon: $C_0=0.022+W_p(0.76-0.022)$.

$$r^*=\frac{2\gamma T_m}{\Delta H_f\Delta T}, \qquad \Delta G^*=\frac{16\pi\gamma^3 T_m^2}{3(\Delta H_f)^2(\Delta T)^2}, \qquad \Delta G^*_{\text{het}}=\Delta G^*_{\text{hom}}\frac{(2+\cos\theta)(1-\cos\theta)^2}{4}$$

$$y=1-\exp(-kt^n), \qquad r=\frac{1}{t_{0.5}}=A\exp\left(-\frac{Q}{RT}\right)$$

$$M_s\ (\text{deg C})=539-423\text{C}-30.4\text{Mn}-17.7\text{Ni}-12.1\text{Cr}-7.5\text{Mo}, \qquad \delta=\sqrt{\frac{\rho}{\pi f \mu_r \mu_0}}$$

- $r^*$ (m), $\gamma$ (J/m$^2$), $\Delta H_f$ (J/m$^3$), $T_m, \Delta T, T$ (K), $\theta$ wetting angle, $y$ fraction transformed, $t, t_{0.5}$ (s), $Q$ (J/mol), $R=8.314\ \text{J/(mol}\cdot\text{K)}$.
- Andrews' $M_s$ uses wt%; skin depth $\delta$ (m) uses $\rho$ ($\Omega\cdot\text{m}$), $f$ (Hz), $\mu_0=4\pi\times 10^{-7}\ \text{H/m}$, and $f_2/f_1=(\delta_1/\delta_2)^2$.

## 3. Worked answers

**1. Binary lever rule (Cu-35 wt% Ni at 1250 deg C)**

- Given: $C_0=35.0\ \text{wt\% Ni}$, $C_L=31.5\ \text{wt\% Ni}$, $C_\alpha=42.5\ \text{wt\% Ni}$.
- $W_L=(42.5-35.0)/(42.5-31.5)=\boxed{68.2\ \%}$
- $W_\alpha=(35.0-31.5)/(42.5-31.5)=\boxed{31.8\ \%}$

**2. Proeutectic vs. total phases (Pb-40 wt% Sn below 183 deg C)**

- Given: $C_0=40.0$, $C_\alpha=18.3$, $C_e=61.9$, $C_\beta=97.8\ \text{wt\% Sn}$.
- $W_{\alpha'}=(61.9-40.0)/(61.9-18.3)=\boxed{50.2\ \%}$, $W_e=1-0.502=\boxed{49.8\ \%}$
- $W_\alpha=(97.8-40.0)/(97.8-18.3)=\boxed{72.7\ \%}$, $W_\beta=1-0.727=\boxed{27.3\ \%}$

**3. Slow-cooled steels (0.40 % C, 1.00 % C, reverse 50 % pearlite)**

- Given: $C_\alpha=0.022$, $C_p=0.76$, $C_{\text{Fe}_3\text{C}}=6.70\ \text{wt\% C}$.
- 0.40 % C: $W_{\alpha'}=(0.76-0.40)/(0.76-0.022)=\boxed{48.8\ \%}$, $W_p=\boxed{51.2\ \%}$; total $W_\alpha=(6.70-0.40)/(6.70-0.022)=\boxed{94.3\ \%}$, $W_{\text{Fe}_3\text{C}}=\boxed{5.66\ \%}$.
- 1.00 % C: $W_{\text{Fe}_3\text{C}'}=(1.00-0.76)/(6.70-0.76)=\boxed{4.04\ \%}$, $W_p=\boxed{96.0\ \%}$.
- Reverse (50 % pearlite): $C_0=0.022+0.50(0.76-0.022)=\boxed{0.39\ \text{wt\% C}}$.

**4. Homogeneous nucleation in copper**

- Given: $T_m=1356\ \text{K}$, $\Delta H_f=1.77\times 10^9\ \text{J/m}^3$, $\gamma=0.200\ \text{J/m}^2$, $\Delta T=236\ \text{K}$.
- $r^*=2(0.200\ \text{J/m}^2)(1356\ \text{K})/[(1.77\times 10^9\ \text{J/m}^3)(236\ \text{K})]=\boxed{1.30\ \text{nm}}$
- $\Delta G^*=16\pi(0.200\ \text{J/m}^2)^3(1356\ \text{K})^2/[3(1.77\times 10^9\ \text{J/m}^3)^2(236\ \text{K})^2]=\boxed{1.41\times 10^{-18}\ \text{J}}$

**5. Avrami kinetics and Arrhenius rate**

- Given: $n=2.0$, $t_{0.5}=100\ \text{s}$; $t_{0.5}=1000\ \text{s}$ at $773.15\ \text{K}$, $100\ \text{s}$ at $873.15\ \text{K}$.
- $k=-\ln(0.5)/(100\ \text{s})^2=6.931\times 10^{-5}\ \text{s}^{-2}$; $t_{0.90}=[-\ln(0.10)/k]^{1/2}=\boxed{182.3\ \text{s}}$.
- $Q=8.314\ \text{J/(mol}\cdot\text{K)}\ln(1000/100)/(1/773.15\ \text{K}-1/873.15\ \text{K})=\boxed{129.2\ \text{kJ/mol}}$.
- $t_{0.5}(823.15\ \text{K})=1000\ \text{s}\exp[(129{,}234/8.314)(1/823.15-1/773.15)]=\boxed{295\ \text{s}}$.

**6. Andrews' $M_s$ (AISI 4340) and induction skin depth**

- Given: 0.40 C, 0.70 Mn, 1.80 Ni, 0.80 Cr, 0.25 Mo (wt%); $\rho=1.0\times 10^{-6}\ \Omega\cdot\text{m}$, $\mu_r=1$, $f=10\ \text{kHz}$.
- $M_s=539-423(0.40)-30.4(0.70)-17.7(1.80)-12.1(0.80)-7.5(0.25)=\boxed{305.1\ \text{deg C}}$
- $\delta=\sqrt{1.0\times 10^{-6}\ \Omega\cdot\text{m}/[\pi(10^4\ \text{s}^{-1})(1)(4\pi\times 10^{-7}\ \text{H/m})]}=\boxed{5.03\ \text{mm}}$ (at $1\ \text{kHz}$: $\boxed{15.9\ \text{mm}}$).

## 4. Traps

1. **Swapping lever arms:** Fraction of $\alpha$ uses the opposite arm $(C_\beta-C_0)/(C_\beta-C_\alpha)$; the closer phase has the larger fraction.
2. **Proeutectoid vs. total ferrite:** Proeutectoid $\alpha$ uses $(0.022, 0.76)$; total $\alpha$ uses $(0.022, 6.70)$.
3. **Eutectoid vs. eutectic:** Eutectoid is 0.76 wt% C at 727 deg C (pearlite); eutectic is 4.30 wt% C at 1147 deg C (ledeburite).
4. **Hardness vs. hardenability:** Max martensite hardness depends on carbon; hardenability (depth) depends on alloying and austenite grain size.
5. **Martensite is athermal:** Holding longer below $M_s$ adds no martensite; only cooling closer to $M_f$ does.
6. **Normalizing vs. full annealing:** Full annealing furnace-cools (softer, coarse pearlite); normalizing air-cools (finer, slightly harder).
7. **Austempering vs. martempering:** Austempering forms bainite (no tempering); martempering forms martensite (must be tempered).
8. **Nitriding needs no quench:** Runs at 500 to 550 deg C (<$A_1$); carburizing and cyaniding require quenching.
9. **Induction/flame hardening add no carbon:** Base steel must already have 0.40 to 0.60 wt% C.
10. **Precipitation hardening needs a sloping solvus:** Solubility must decrease on cooling.
11. **Curie temperature vs. $A_1$:** Pure Fe loses ferromagnetism at 768 to 770 deg C; $A_1$ is 727 deg C (723 deg C in older texts).
12. **Units in kinetics and $M_s$:** Use kelvin for $T_m$ and $T$ in nucleation and Arrhenius equations; enter wt% directly in Andrews' $M_s$.
