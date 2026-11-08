---
title: "Chapter 1 — Fundamentals of Power Plant Engineering, Part 1A: Thermodynamics"
source: "Power Plant Engineering Reviewer by Capote & Mandawe"
page: 1–20
tags: [thermodynamics, power-plant-engineering, reviewer, ideal-gas, thermodynamic-processes, pure-substance, steam-properties]
---

%% p.1 %%

## Chapter 1: Fundamentals of Power Plant Engineering

### Part 1A: THERMODYNAMICS

> [!info] Thermodynamics
> **Thermodynamics** is a branch of physical sciences that treats various phenomena of energy and the related properties of matter, especially of the laws of transformation of heat into other forms of energy and vice-versa.

### Temperature and Pressure

> [!info] Temperature
> **Temperature** is an indication or degree of hotness and coldness and therefore a measure of intensity of heat.

**THE SIX TEMPERATURE SCALES**

1. Celsius or Centigrade
2. Fahrenheit
3. Kelvin
4. Rankine
5. Reamur
6. Ligem

> [!info] Absolute temperature and absolute zero
> ABSOLUTE TEMPERATURE – is the temperature measured from absolute zero.
> ABSOLUTE ZERO – is the temperature at which the molecules stop moving.

**RELATION BETWEEN TEMPERATURE SCALES:**

$$
\begin{aligned}
F &= \dfrac{9}{5}C + 32 \\
R &= F + 460
\end{aligned}
$$

$$
\begin{aligned}
C &= \dfrac{5}{9}(F - 32) \\
K &= C + 273
\end{aligned}
$$

where : $R$ = Rankine ( absolute temp scale; English )
$K$ = Kelvin ( absolute temp scale ; SI )

> [!info] Temperature interval
> TEMPERATURE INTERVAL – is the difference between two temperature readings from the same scale, and the change in temperature through which the body is heated.

**THE TEMPERATURE INTERVAL/CHANGE:**

$$
\begin{aligned}
\Delta T_K &= \Delta T_C \\
\Delta T_R &= \Delta T_F
\end{aligned}
$$

$$
\begin{aligned}
\Delta T_C &= \dfrac{5}{9}\Delta T_F \\
\Delta T_F &= \dfrac{9}{5}\Delta T_C
\end{aligned}
$$

$$
\begin{aligned}
1^\circ\mathrm{Re} &= \dfrac{4}{5}\,^\circ\mathrm{C} \\
1^\circ\mathrm{Re} &= 20^\circ\mathrm{L}
\end{aligned}
$$

> [!warning] Possible error in source
> **As printed:** $1^\circ\mathrm{Re} = \dfrac{4}{5}\,^\circ\mathrm{C}$
> **Issue:** the Réaumur scale spans 80 degrees between the ice and steam points, versus 100 for Celsius, so one Réaumur degree is larger than one Celsius degree. The printed ratio is inverted.
> **Corrected:** $1^\circ\mathrm{Re} = \dfrac{5}{4}\,^\circ\mathrm{C}$ (equivalently $1^\circ\mathrm{C} = \dfrac{4}{5}\,^\circ\mathrm{Re}$)

> [!question] Suspected error
> $1^\circ\mathrm{Re} = 20^\circ\mathrm{L}$ cannot be checked from the page. "Ligem" is not a scale I can verify, and its definition is not given. Need the source's definition of the Ligem scale to check this.

**Note:** $1\,\mathrm{C}^\circ = 9/5\,\mathrm{F}^\circ$ and degree is to be written after the scale to indicate that it is temperature change.

%% p.2 — Chapter 01A– Fundamentals of Power Plant Engineering %%

### The Absolute Pressure and Gage Pressure :

> [!info] Pressure definitions
> **Absolute pressure** – is the true pressure measured above a perfect vacuum.
> **Gage Pressure** – is the pressure measured from the level of atmospheric pressure by most pressure recording instrument like pressure gage and open-ended manometer.
> **Atmospheric pressure** – is the pressure obtained from barometric reading.

$$P_{\text{abs}} = P_{\text{gage}} + P_{\text{atm}}$$

where:

- $P_{\text{abs}}$ = absolute pressure
- $P_{\text{gage}}$ = gage pressure
- $P_{\text{atm}}$ = atmospheric pressure

$$
\begin{aligned}
P_{\text{atm}} &= 101.325\,\mathrm{Kpa} \\
&= 14.7\,\mathrm{psi} \\
&= 1.032\,\mathrm{kg/cm^2} \\
&= 29.92\,\mathrm{in.\,Hg} \\
&= 760\,\mathrm{mmHg} = 760\,\mathrm{torr} \\
&= 1.013\,\mathrm{bar} \\
&= 1.013 \times 10^{6}\,\mathrm{dyne/cm^2} \\
&= 760\,\mathrm{torr} \\
&= 1\,\mathrm{atm} \\
&= 0\,\mathrm{Kpag} \\
&= 0\,\mathrm{psig}
\end{aligned}
$$

> [!warning] Possible error in source
> **As printed:** $1.032\,\mathrm{kg/cm^2}$
> **Issue:** converting $101.325\,\mathrm{kPa}$ with $1\,\mathrm{kgf/cm^2} = 98.0665\,\mathrm{kPa}$ gives a slightly different value (last digit).
> **Corrected:** $\dfrac{101.325}{98.0665} = 1.033\,\mathrm{kg/cm^2}$

**Note:** $P_{\text{gage}}$ = negative (-) when the pressure is vacuum.
The pressure in perfect vacuum is $-101.325\,\mathrm{Kpa}$

### Thermodynamic System and Surroundings:

> [!info] System definitions
> *System* – is the term given to the collection of matter under consideration enclosed within a boundary.
> *Surrounding* – is the region outside the boundary or the space and matter external to a system.
> *Closed System* – is a system in which there is no transfer of matter across the boundary.
> *Open System* – is a system in which there is a flow of matter through the boundary.
> *Isolated System* – is a system in which neither mass nor energy cross the boundaries and it is not influenced by the surroundings.
> *Nonflow process* – is a process that takes place in a closed system. Example: Compressor

> [!question] Suspected error
> "Example: Compressor" for a nonflow (closed-system) process. Compressors are usually analysed as steady-flow devices, which the next page pairs with "Turbine". It could hold only for a piston-cylinder compression stroke with the valves closed. Need to know which compressor model the source intends.

%% p.3 — Power Plant Engineering Reviewer by Capote & Mandawe %%

> [!info] Steady flow process
> *Steady flow process* - is a process that takes place in an open system in which the quantity of matter within the system is constant. Example: Turbine

*Non-flow work* – is the work in a non-flow process

$$W_n = \int_1^2 P\,dV = P\,(V_2 - V_1)$$

*Steady flow work* – is the work in a steady flow process.

$$W_s = -\int_1^2 V\,dP = V\,(P_1 - P_2)$$

where : $P$ = pressure
$V$ = volume

### LAW OF CONSERVATION OF MASS

> [!abstract] Law of Conservation of Mass
> Mass ($m_1$) entering the system is equal to the sum of the stored mass ($\Delta m$) and the mass ($m_2$) that leaves the systems.

$$
\begin{aligned}
m_1 &= m_2 + \Delta m \\
\Delta m &= m_1 - m_2
\end{aligned}
$$

### STEADY FLOW SYSTEM ( $\Delta m = 0$ )

$$
\begin{aligned}
m_1 &= m_2 \\
A_1 V_1 \rho_1 &= A_2 V_2 \rho_2
\end{aligned}
$$

where:

- $A$ = cross-sectional area
- $V$ = velocity
- $\rho$ = density

### HEAT and ENTROPY:

> [!info] Heat
> **Heat** - is a form of energy associated with the kinetic random motion of large number of molecules.
> *Sensible Heat* – is the heat needed to change the temperature of the body without changing its phase.

$$Q_s = m\,C\,\Delta T$$

%% p.4 — Chapter 01A– Fundamentals of Power Plant Engineering %%

where : $Q_s$ = sensible heat
$m$ = mass
$\Delta T$ = change in temperature
$C$ = specific heat

**Example:** $C_{\text{water}} = 1.0\,\mathrm{Cal/gm.C^\circ} = 1.0\,\mathrm{BTU/lb.F^\circ} = 4.186\,\mathrm{KJ/kg.K}$

> [!info] Latent Heat
> *Latent Heat* – is the heat needed by the body to change its phase without changing its temperature.
> Latent Heat of Fusion – solid to liquid.
> Latent Heat of Vaporization – liquid to gas.

**Example:** melting of ice at $0^\circ\mathrm{C}$.

$$Q_L = \pm\, mL$$

- $Q_L$ = heat needed
- $m$ = mass
- $L$ = latent heat (fusion/vaporization)
- (+) = heat entering ; substance melts
- (-) = heat leaving ; substance freezes

**Example:** Latent heat of fusion of ice ($L_f$)

$$L_f = 144\,\mathrm{BTU/lb} = 334\,\mathrm{KJ/kg} = 80\,\mathrm{Cal/gm}$$

Latent heat of Vaporization of boiling water($L_v$)

$$L_v = 970\,\mathrm{BTU/lb} = 2257\,\mathrm{KJ/kg} = 540\,\mathrm{Cal/gm}$$

> [!info] Entropy
> **Entropy** - is the measure of the randomness of the molecules of a substance.

### ENTHALPY AND INTERNAL ENERGY :

> [!info] Enthalpy and internal energy
> *Enthalpy* – is the heat energy transferred to a substance at a constant pressure process.
> *Internal Energy* – is the energy stored within the body. It is the sum of the kinetic energies of all its constituent particles plus the sum of all the potential energies of interaction among these particles.

$$H = U + PV$$

%% p.5 — Power Plant Engineering Reviewer by Capote & Mandawe %%

where : $H$ = enthalpy
$U$ = internal energy
$P$ = absolute pressure
$V$ = volume

### FIRST LAW OF THERMODYNAMICS : (Law of Conservation of Energy )

> [!abstract] First Law of Thermodynamics
> Energy cannot be created nor be destroyed, it can only be transformed from form to another.

Sum Energy Entering $=$ Sum of Energy Leaving

$$PE_1 + KE_1 + H_1 + Q = PE_2 + KE_2 + H_2 + W$$

![[ppe-ch01a-thermo-fig-01.png]]
*Figure 1 — Energy balance on a system (first law). Crop includes fragments of adjacent body text.*

> [!figure] Figure 1 contents
> Box labeled "system". Inflow arrow ① enters the top of the box, labeled $PE_1$, $KE_1$, $H_1$ (stacked, to the upper left of the arrow). Arrow labeled $Q$ enters the box from the left. Arrow labeled $W$ leaves the box to the right. Outflow arrow ② leaves the bottom of the box, labeled $PE_2$, $KE_2$, $H_2$ (stacked, to its right). Legend beside the figure: where : $PE$ = potential energy; $KE$ = kinetic energy; $H = U + PV$; $H$ = enthalpy. Crop also catches text fragments "…troyed,", "…m to another.", "…gy Leaving".

where :
$PE$ = potential energy
$KE$ = kinetic energy
$H = U + PV$
$H$ = enthalpy

### Second Law of Thermodynamics

> [!abstract] Second Law of Thermodynamics
> Heat cannot be transferred from cold body to a hot body without an input of work. It similarly states that heat cannot be converted 100% into work. The bottom line is that an engine must operate between a hot and a cold reservoir. Also indicated, is that energy has different levels of potential to do work, and that energy cannot naturally move from realm of lower potential to a realm of higher potential.

**CLAUSIUS STATEMENT APPLIED TO HEAT PUMP**
It is impossible to construct a heat pump that operates without an input work.

**KELVIN-PLANK STATEMENT APPLIED TO HEAT ENGINE**
It is impossible to construct a heat engine which operates in a cycle and receives a given amount of heat from a high temperature body and does an equal amount of work.

### Third Law of Thermodynamics

> [!abstract] Third Law of Thermodynamics
> The total entropy of pure substances approaches zero as the absolute thermodynamic temperature approaches zero.

Note: The third body is usually a thermometer.

> [!warning] Possible error in source
> **As printed:** "Note: The third body is usually a thermometer." (placed under the Third Law)
> **Issue:** the "third body" is the intermediary in the Zeroth Law (two bodies each in equilibrium with a third), which is on the next page. The Third Law concerns entropy at absolute zero and has no "third body".
> **Corrected:** this note belongs under the Zeroth Law of Thermodynamics.

%% p.6 — Chapter 01A– Fundamentals of Power Plant Engineering %%

### Zeroth Law of Thermodynamics

> [!abstract] Zeroth Law of Thermodynamics
> When any two bodies are in thermal equilibrium with the third body, they are in thermal equilibrium with each other.

### Ideal Gas of Perfect Gas Law

> [!info] Perfect Gas
> **Perfect Gas** – is a theoretically ideal gas which strictly follows Boyle's law and Charles' law of gases.

The equation of State of an Ideal Gas:

$$PV = mRT \qquad\qquad PV = n\bar{R}T$$

- $P$ = Pressure ( in absolute )
- $V$ = Volume
- $R$ = gas constant
- $\bar{R}$ = universal gas constant
- $m$ = mass ( in kg, gm & lb )
- $n$ = no. of moles
- $MW$ = molecular weight ( in kg/kmol , gm/mol & lb/lbmol )

**The value of universal gas constant :**

$$\bar{R} = 8.314\,\dfrac{\mathrm{J}}{\mathrm{mol.\,K}} = 1545\,\dfrac{\mathrm{ft - lbf}}{\mathrm{mol.^\circ R}} = 0.821\,\dfrac{\mathrm{L - atm}}{\mathrm{mol.\,K}}$$

> [!warning] Possible error in source
> **As printed:** $0.821\,\dfrac{\mathrm{L - atm}}{\mathrm{mol.\,K}}$
> **Issue:** converting $8.314\,\mathrm{J/(mol\,K)}$ with $101.325\,\mathrm{J} = 1\,\mathrm{L\,atm}$ gives a value ten times smaller. (The $1545$ figure is also conventionally per lbmol, not per mol.)
> **Corrected:** $\bar{R} = \dfrac{8.314}{101.325} = 0.0821\,\dfrac{\mathrm{L - atm}}{\mathrm{mol.\,K}}$

**Finding the value of the gas constant given the universal gas constant:**

**Example:**

$$R(\mathrm{O_2}) = \dfrac{\bar{R}}{MW(\mathrm{O_2})} = \dfrac{8.314\,\mathrm{J/mol\text{-}K}}{32\,\mathrm{g/mol}}$$

$$R(\mathrm{O_2}) = 0.2598\,\mathrm{J/g\text{-}K} = 0.2598\,\mathrm{kJ/kg.K}$$

$$R(\mathrm{O_2}) = \dfrac{\bar{R}}{MW(\mathrm{O_2})} = \dfrac{1545\,\mathrm{ft\text{-}lb_f/mol\text{-}^\circ R}}{32\,\mathrm{lb_m/mol}}$$

$$R(\mathrm{O_2}) = 48.28\,\dfrac{\mathrm{ft - lb_f}}{\mathrm{lb_m\text{-}^\circ R}}$$

**The gas constant of Air :**

$$R_{\text{air}} = 53.34\,\dfrac{\mathrm{ft - lb_f}}{\mathrm{lb_m\,^\circ R}} = 0.287\,\dfrac{\mathrm{kJ}}{\mathrm{kg - K}}$$

%% p.7 — Power Plant Engineering Reviewer by Capote & Mandawe %%

### RELATION BETWEEN Cp , Cv , k & R :

$$
\begin{aligned}
C_p - C_v &= R \\
C_v &= \dfrac{R}{k - 1}
\end{aligned}
\qquad\qquad
\begin{aligned}
\dfrac{C_p}{C_v} &= k \\
C_p &= \dfrac{kR}{k - 1}
\end{aligned}
$$

where : $C_p$ = specific heat at constant pressure
$C_v$ = specific heat at constant volume
$K$ = specific ratio
$R$ = gas constant

### BOYLE'S LAW

> [!abstract] Boyle's Law
> In a confined gas, if the absolute temperature is held constant, the volume is inversely proportional to the absolute pressure.

$$P_1 V_1 = P_2 V_2$$

### CHARLES' LAW

> [!abstract] Charles' Law
> In a confined gas, if the absolute pressure is held constant the volume is directly proportional to the absolute temperature.

$$\dfrac{V_1}{T_1} = \dfrac{V_2}{T_2}$$

In a confined gas, if the volume is held constant, the absolute pressure is directly proportional to the absolute temperature.

$$\dfrac{P_1}{T_1} = \dfrac{P_2}{T_2}$$

### GENERAL GAS LAW (Combined Charles' & Boyle's Laws)

Each one of these laws states how one quantity varies with another if the third quantity remains unchanged, but if the three quantities change simultaneously, it is necessary to combine these laws in order to determine the final conditions of the gas.

$$\dfrac{P_1 V_1}{T_1} = \dfrac{P_2 V_2}{T_2}$$

%% p.8 — Chapter 01A– Fundamentals of Power Plant Engineering %%

### DALTON'S LAW OF PARTIAL PRESSURE

> [!abstract] Dalton's Law of Partial Pressure
> The pressure exerted in a vessel by a mixture of gases is equal to the sum of the pressures that each separate gas would exert if it alone occupied the whole volume of the vessel.

$$P = P_1 + P_2 + P_3 + \ldots + P_n$$

where:
$P$ = total pressure of the mixture
$P_1, P_2, P_3, \ldots, P_n$ = partial pressure of gases
Partial pressure – is the pressure exerted by each gas.

### AVOGADRO'S LAW

> [!abstract] Avogadro's Law
> At equal volume, at the same temperature and pressure conditions, the gases contain the same number of molecules.

$$\dfrac{m_1}{m_2} = \dfrac{M_1}{M_2} \qquad \text{or} \qquad \dfrac{R_1}{R_2} = \dfrac{M_1}{M_2}$$

> [!warning] Possible error in source
> **As printed:** $\dfrac{R_1}{R_2} = \dfrac{M_1}{M_2}$ (subscripts on the right-hand side are small and hard to read)
> **Issue:** $R = \bar{R}/M$, so the gas constant is inversely proportional to molecular weight. The ratio of gas constants must be the inverse ratio of molecular weights.
> **Corrected:** $\dfrac{R_1}{R_2} = \dfrac{M_2}{M_1}$

where:
$m_1$ & $m_2$ are masses
$M_1$ & $M_2$ are Molecular weights
$R_1$ & $R_2$ are gas constants

### THE INTERNAL ENERGY, ENTHALPY and ENTROPY OF AN IDEAL GAS

$$
\begin{aligned}
\Delta U &= mC_v\Delta T \\
\Delta H &= mC_p\Delta T
\end{aligned}
\qquad\qquad
\Delta S = mC\,\ln\left(\dfrac{T_2}{T_1}\right)
$$

where:
$\Delta U$ is the change in Internal Energy
$\Delta H$ is the change in Enthalpy
$\Delta S$ is the change in Entropy
$m$ is the mass
$C$ is the specific heat
$\Delta T$ is the change in temperature

%% p.9 — Power Plant Engineering Reviewer by Capote & Mandawe %%

### THERMODYNAMIC PROCESSES

**PROCESSES**
Whenever a system undergoes any change, it is said to have described a process.

<u>REVERSIBLE AND IRREVERSIBLE PROCESSES</u>

> [!info] Reversible process
> *Reversible process* – is one in which both the system and the surroundings are returned to their original states, otherwise it is an *irreversible process*.

<u>CYCLIC PROCESS</u>

> [!info] Cyclic process
> *Cyclic Process* – a process which gives the same states/conditions after the system undergoes a series of processes.

<u>QUASI-STATIC PROCESS</u>

> [!info] Quasi-static process
> *Quasi-static Process* – is one in which system departs from equilibrium state only infinitesimally at every instant.

### PROCESSES OF IDEAL GAS

#### ❶ Isometric or Isochoric or Isovolumic Process

*Isometric process* is an internally reversible constant volume process of a working substance.

a. PV and T relation ( V = C )

$$\dfrac{P_1}{T_1} = \dfrac{P_2}{T_2} \quad \text{(Charles' Law )}$$

| b. PV Diagram and                                                                                                                                                                                                                          | TS Diagram                                                                                                                                                                                                                                                    |     |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --- |
| ![[ppe-ch01a-thermo-fig-02.png]]                                                                                                                                                                                                           | ![[ppe-ch01a-thermo-fig-03.png]]                                                                                                                                                                                                                              |     |
| *Figure 2 — P–V diagram, isometric process.*                                                                                                                                                                                               | *Figure 3 — T–S diagram, isometric process.*                                                                                                                                                                                                                  |     |
| Axes: $V$ (horizontal), $P$ (vertical), origin marked with an open circle. Vertical line at constant $V$: state ① filled dot at the bottom, state ② filled dot above it. Solid arrow pointing up from ① followed by a dotted segment to ②. | Axes: $S$ (horizontal), $T$ (vertical), origin marked with an open circle. State ① filled dot near the lower left, close to the origin; state ② filled dot at the upper right. Curved path from ① to ②, rising steeply: solid arrow near ①, then dotted to ②. |     |
|                                                                                                                                                                                                                                            |                                                                                                                                                                                                                                                               |     |


%% p.10 — Chapter 01A– Fundamentals of Power Plant Engineering %%

c. Nonflow Work

$$W_n = \int_1^2 P\,dV \quad \text{where } dV = 0 \ @\ V = C$$

$$W_n = Q$$

> [!warning] Possible error in source
> **As printed:** $W_n = Q$
> **Issue:** the source's own statement in part g. on this page gives $W_n = 0$ at $V = C$ and $Q = \Delta U$. Since $dV = 0$ the integral above is zero, so $W_n$ cannot equal $Q$ unless $Q = 0$.
> **Corrected:** $W_n = 0$

d. Steady Flow Work

$$W_s = -\int_1^2 V\,dP = V\,(P_1 - P_2)$$

e. Change in Internal Energy

$$\Delta U = mC_v\Delta T$$

f. Change in Enthalpy

$$\Delta H = mC_p\Delta T$$

g. Heat Transferred

$$
\begin{aligned}
Q &= \Delta U + W_n \\
W_n &= 0 \ @\ V = C \\
Q &= \Delta U
\end{aligned}
$$

h. Change in Entropy

from : $dS = \dfrac{dQ}{T}$

$$\Delta S = mC_v \ln\left(\dfrac{T_2}{T_1}\right)$$

#### ❷ Isobaric Process

*Isobaric Process* is an internally reversible constant pressure process of a working substance.

a. PV and T relation ( P = C )

$$\dfrac{V_1}{T_1} = \dfrac{V_2}{T_2} \quad \text{(Charles' Law )}$$

%% p.11 — Power Plant Engineering Reviewer by Capote & Mandawe %%

b. PV and TS Diagram

![[ppe-ch01a-thermo-fig-04.png]]
*Figure 4 — P–V diagram, isobaric process.*

> [!figure] Figure 4 contents
> Axes: $V$ (horizontal), $P$ (vertical), origin marked with an open circle. Horizontal path at constant $P$: state ① at the left (shaded/gray dot), state ② at the right (open circle). Solid arrow pointing right from ①, then dotted to ②.

![[ppe-ch01a-thermo-fig-05.png]]
*Figure 5 — T–S diagram, isobaric process.*

> [!figure] Figure 5 contents
> Axes: $S$ (horizontal), $T$ (vertical), origin marked with an open circle. State ① (open circle) at the lower left, state ② (shaded dot) at the upper right. Curved path rising steeply: solid arrow near ①, then dotted to ②.

c. Nonflow Work

$$
\begin{aligned}
W_n &= \int_1^2 P\,dV \\
W_n &= P\,(V_2 - V_1)
\end{aligned}
$$

d. Steady Flow Work

$$W_s = -\int_1^2 V\,dP \quad \text{where: } dP = 0 \ @\ P = C$$

$$W_s = 0$$

e. Change in Internal Energy

$$\Delta U = mC_v\Delta T$$

f. Change in Enthalpy

$$\Delta H = mC_p\Delta T$$

g. Heat Transferred

$$
\begin{aligned}
Q &= \Delta U + W_n \\
Q &= \Delta U + \Delta PV \\
Q &= \Delta H
\end{aligned}
$$

h. Change in Entropy

from : $dS = \dfrac{dQ}{dT}$

> [!warning] Possible error in source
> **As printed:** $dS = \dfrac{dQ}{dT}$
> **Issue:** the definition of entropy change is heat divided by temperature. The other processes in this chapter (pp. 10, 13, 16) print $dS = dQ/T$, and the result below, $mC_p\ln(T_2/T_1)$, follows from $dQ/T$.
> **Corrected:** $dS = \dfrac{dQ}{T}$

$$\Delta S = mC_p \ln\left(\dfrac{T_2}{T_1}\right)$$

%% p.12 — Chapter 01A– Fundamentals of Power Plant Engineering %%

#### ❸ Isothermal Process

*Isothermal Process* is an internally reversible constant temperature process of a working substance.

a. PV and T relation ( T = C )

$$P_1 V_1 = P_2 V_2 \quad \text{(Boyles' Law )}$$

b. PV and TS Diagram

![[ppe-ch01a-thermo-fig-06.png]]
*Figure 6 — P–V diagram, isothermal process.*

> [!figure] Figure 6 contents
> Axes: $V$ (horizontal), $P$ (vertical), origin marked with an open circle. State ① (shaded dot) at the upper left, state ② (open circle) at the lower right. Curved decreasing path (hyperbola-like): solid arrow near ①, then dotted to ②.

![[ppe-ch01a-thermo-fig-07.png]]
*Figure 7 — T–S diagram, isothermal process.*

> [!figure] Figure 7 contents
> Axes: $S$ (horizontal), $T$ (vertical), origin marked with an open circle. Horizontal path at constant $T$: state ① at the left, state ② at the right. Solid arrow pointing right from ①, then dotted to ②.

c. Nonflow Work

$$W_n = \int_1^2 P\,dV$$

where: $P = \dfrac{c}{V}$

$$W_n = P_1V_1 \ln\left(\dfrac{V_2}{V_1}\right) = mRT \ln\left(\dfrac{V_2}{V_1}\right)$$

d. Steady Flow Work

$$W_s = -\int_1^2 V\,dP \quad \text{where: } V = C/P$$

$$W_s = P_1V_1 \ln\left(\dfrac{V_2}{V_1}\right) = mRT_1 \ln\left(\dfrac{V_2}{V_1}\right)$$

$$W_s = W_n$$

e. Change in Internal Energy

$$\Delta U = 0$$

%% p.13 — Power Plant Engineering Reviewer by Capote & Mandawe %%

f. Change in Enthalpy

$$\Delta H = 0$$

g. Heat Transferred

$$Q = \Delta U + W_n$$

$$Q = W_n \quad (\text{for } \Delta U = 0)$$

h. Change in Entropy

from.: $dS = \dfrac{dQ}{T}$

$$\Delta S = mR \ln\left(\dfrac{V_2}{V_1}\right)$$

#### ❹ Isentropic Process

> [!info] Isentropic and adiabatic process
> *Isentropic Process* is an internally reversible constant entropy process of a working substance. It is also known as a reversible adiabatic process.
> *Adiabatic Process* is a reversible process in which there is no flow of heat between a system and its surroundings ( $Q = 0$ ).

> [!warning] Possible error in source
> **As printed:** "Adiabatic Process is a reversible process in which there is no flow of heat…"
> **Issue:** an adiabatic process only requires $Q = 0$ and need not be reversible. The combination of adiabatic and reversible is what the source just called isentropic.
> **Corrected:** Adiabatic Process is a process in which there is no flow of heat between a system and its surroundings ($Q = 0$); if it is also reversible, it is isentropic.

a. PV and T relation ( S = C or $PV^k = C$ )

$$P_1V_1^{\,k} = P_2V_2^{\,k} \quad \Rightarrow \quad \text{pressure-volume}$$

$$\dfrac{T_1}{T_2} = \left(\dfrac{V_2}{V_1}\right)^{k==[?: minus sign faint or missing]==1} \quad \Rightarrow \quad \text{temperature - volume}$$

$$\dfrac{T_1}{T_2} = \left(\dfrac{P_1}{P_2}\right)^{\frac{k-1}{k}} \quad \Rightarrow \quad \text{temperature – pressure}$$

%% p.14 — Chapter 01A– Fundamentals of Power Plant Engineering ==[?: header partly cut off in the photo; reconstructed from other pages]== %%

b. PV and TS Diagram

![[ppe-ch01a-thermo-fig-08.png]]
*Figure 8 — P–V diagram, isentropic process.*

> [!figure] Figure 8 contents
> Axes: $V$ (horizontal), $P$ (vertical), origin marked with an open circle. State ① (shaded dot) at the upper left, state ② (open circle) at the lower right. Curved decreasing path: solid arrow near ①, then dotted to ②.

![[ppe-ch01a-thermo-fig-09.png]]
*Figure 9 — T–S diagram, isentropic process.*

> [!figure] Figure 9 contents
> Axes: $S$ (horizontal), $T$ (vertical), origin marked with an open circle. Vertical path at constant $S$: state ① (open circle) at the top, state ② (shaded dot) below it. Solid arrow pointing down from ①, then dotted to ②.

c. Nonflow Work

$$W_n = \int_1^2 P\,dV \quad \text{where: } P = \dfrac{C}{V^k}$$

$$W_n = \dfrac{P_2V_2 - P_1V_1}{1 - k} = \dfrac{mR(T_2 - T_1)}{1 - k}$$

d. Steady Flow Work

$$W_s = -\int_1^2 V\,dP \quad \text{where: } V = \dfrac{C}{p^k}$$

> [!warning] Possible error in source
> **As printed:** $V = \dfrac{C}{p^k}$
> **Issue:** from $PV^k = C$, solving for $V$ gives a $1/k$ power of pressure, not the $k$-th power. The $W_s$ result printed below is the standard result and is consistent with $V \propto P^{-1/k}$.
> **Corrected:** $V = \left(\dfrac{C}{P}\right)^{1/k} = \dfrac{C^{1/k}}{P^{1/k}}$

$$W_s = \dfrac{k\,(P_2V_2 - P_1V_1)}{1 - k} = \dfrac{kmR(T_2 - T_1)}{1 - k}$$

$$W_s = k\,W_n$$

e. Change in Internal Energy

$$\Delta U = mC_v\Delta T = -W_n$$

f. Change in Enthalpy

$$\Delta H = mC_p\Delta T$$

g. Heat Transferred ( Adiabatic; $Q = 0$ )

$$
\begin{aligned}
Q &= 0 \\
Q &= \Delta U + W_n \\
\Delta U &= -W_n
\end{aligned}
$$

%% p.15 — Power Plant Engineering Reviewer by Capote & Mandawe %%

h. Change in Entropy

$$\Delta S = 0$$

#### ❺ Polytropic Process

*Polytropic Process* is an internally revesible [sic] process during which $PV^n = C$, where ; $n$ is a constant.

a. PV and T relation ( $PV^n = C$ )

$$P_1V_1^{\,n} = P_2V_2^{\,n} \quad \Rightarrow \quad \text{pressure-volume}$$

$$\dfrac{T_1}{T_2} = \left(\dfrac{V_2}{V_1}\right)^{n-1} \quad \Rightarrow \quad \text{temperature – volume}$$

$$\dfrac{T_1}{T_2} = \left(\dfrac{P_1}{P_2}\right)^{\frac{n-1}{n}} \quad \Rightarrow \quad \text{temperature - pressure}$$

b. PV and TS Diagram

![[ppe-ch01a-thermo-fig-10.png]]
*Figure 10 — P–V diagram, polytropic process.*

> [!figure] Figure 10 contents
> Axes: $V$ (horizontal), $P$ (vertical), origin marked with an open circle. State ① (shaded dot) at the upper left, state ② (open circle) at the lower right. Curved decreasing path: solid arrow near ①, then dotted to ②.

![[ppe-ch01a-thermo-fig-11.png]]
*Figure 11 — T–S diagram, polytropic process.*

> [!figure] Figure 11 contents
> Axes: $S$ (horizontal), $T$ (vertical), origin marked with an open circle. State ① (open circle) at the top, state ② (shaded dot) at the lower right. Curved path descending to the right: dotted, with an arrow pointing down and to the right near ①.

c. Nonflow Work

$$W_n = \int_1^2 P\,dV \quad \text{where: } P = \dfrac{C}{V^n}$$

$$W_n = \dfrac{P_2V_2 - P_1V_1}{1 - n} = \dfrac{mR(T_2 - T_1)}{1 - n}$$

%% p.16 — Chapter 01A– Fundamentals of Power Plant Engineering %%

d. Steady Flow Work

$$W_s = -\int_1^2 V\,dP \quad \text{where: } V = \dfrac{C}{P^n}$$

> [!warning] Possible error in source
> **As printed:** $V = \dfrac{C}{P^n}$
> **Issue:** same problem as the isentropic case on p. 14. From $PV^n = C$, $V$ goes as $P^{-1/n}$. The $W_s$ result printed below is the standard result.
> **Corrected:** $V = \left(\dfrac{C}{P}\right)^{1/n} = \dfrac{C^{1/n}}{P^{1/n}}$

$$W_s = \dfrac{n\,(P_2V_2 - P_1V_1)}{1 - n} = \dfrac{nmR(T_2 - T_1)}{1 - n}$$

$$W_s = n\,W_n$$

e. Change in Internal Energy

$$\Delta U = m\,C_v\,\Delta T$$

f. Change in Enthalpy

$$\Delta H = m\,C_p\,\Delta T$$

g. Heat Transferred

$$Q = mC_n\Delta T$$

where; $C_n = C_v\left(\dfrac{k - n}{1 - n}\right)$

h. Change in Entropy

from : $dS = \dfrac{dQ}{T}$

$$\Delta S = m\,C_n \ln\left(\dfrac{T_2}{T_1}\right)$$

### GENERAL EQUATION FOR THERMODYNAMIC CURVES

The general equation of any process is:

$$PV^n = C$$

If :

- $n = 0$ ; Isobaric Process
- $n = 1$ ; Isothermal Process
- $n = k$ ; Isentropic Process
- $n = -\infty$ to $+\infty$ ; Polytropic Process
- $n = \infty$ ; Isometric Process

Note: $PV^k$ is steeper than $PV$ curve ;

%% p.17 — Power Plant Engineering Reviewer by Capote & Mandawe %%

### MIXTURE INVOLVING IDEAL GASES :

❶ Mass or Gravimetric Analysis :

$$m = m_1 + m_2 + m_3 + \ldots + m_n$$

❷ Volumetric or Molal Analysis

$$V = V_1 + V_2 + V_3 + \ldots + V_n$$

❸ Dalton's Law of Partial Pressure

$$P = P_1 + P_2 + P_3 + \ldots + P_n$$

❹ Specific Heat of the Mixture

$$mC_p = m_1C_{p1} + m_2C_{p2} + m_3C_{p3} + \ldots + m_nC_{pn}$$

$$mC_v = m_1C_{v1} + m_2C_{v2} + m_3C_{v3} + \ldots + m_n ==[?: C_{vn} or V_{cn}; printed text looks like "Vcn"]==$$

where : $C_p$ = Specific heat at constant pressure
$C_v$ = Specific heat at constant volume

### TWO PHASE SYSTEM (PURE – SUBSTANCE)

> [!info] Pure substance and working substance
> ❶ *Pure Substance* – is a working substance that has homogeneous and invariable chemical composition even though there is a change of phase. **Example:** $\mathrm{H_2O}$ and $\mathrm{NH_3}$
> ❷ *Working Substance* – is a substance which energy can be stored or from which energy can be removed.

### THE PV and TS DIAGRAM OF PURE SUBSTANCE

![[ppe-ch01a-thermo-fig-12.png]]
*Figure 12 — P–V diagram of a pure substance.*

> [!figure] Figure 12 contents
> Axes: $V$ (horizontal), $P$ (vertical), origin marked with an open circle. Dome-shaped saturation curve rising steeply to a peak, then a long tail decaying to the right. Labels: "supercritical region" (above the peak); "critical point" (open circle at the peak, with arrow); "compressed or subcooled liquid region" (vertical text along the $P$ axis, with a filled dot to its right); "superheated vapor region" (with a filled dot to its left, to the right of the dome); "saturated vapor line" (arrow pointing to the right side of the dome); "saturated liquid line" (arrow pointing to the left side of the dome, at the left edge); "wet region" (below the dome, near the bottom).

![[ppe-ch01a-thermo-fig-13.png]]
*Figure 13 — T–S diagram of a pure substance.*

> [!figure] Figure 13 contents
> Axes: $S$ (horizontal), $T$ (vertical), origin marked with an open circle. Inverted-U saturation dome. Labels: "compressed or subcooled liquid region" (vertical text along the $T$ axis, with an open circle to its right); "critical point" (open circle at the top of the dome); "superheated vapor region" (filled dot beside the label, upper right); "saturated vapor line" (arrow to the right side of the dome); "saturated liquid line" (arrow to the left side of the dome; label partly overprinted by the axis, reads "satur.ted liquid line"); "wet region" (filled dot inside the dome).

%% p.18 — Chapter 01A– Fundamentals of Power Plant Engineering %%

### PROPERTIES OF PURE SUBSTANCE with ILLUSTRATIONS:

> [!info] Saturation Temperature
> **Saturation Temperature** is the temperature at which liquid start to boil and vapor start to condense.

**Example:** Water boils @ $200^\circ\mathrm{C}$ at a pressure of $1.55\,\mathrm{Mpa}$

> [!info] Subcooled Liquid
> **Subcooled Liquid** is a liquid whose temperature is lower than the saturation temperature corresponding to the given pressure.

**Example:** Liquid water @ $50^\circ\mathrm{C}$ and $97.78\,\mathrm{kPa}$ is subcooled liquid since $50^\circ\mathrm{C}$ is less than $99^\circ\mathrm{C}$ ($t_{\text{sat}}$ @ $97.78\,\mathrm{Kpa}$ ).

> [!info] Compressed Liquid
> **Compressed Liquid** is a liquid whose pressure is higher than the saturation pressure corresponding to the given temperature.

**Example:** Liquid water @ $105\,\mathrm{Kpa}$ and $90^\circ\mathrm{C}$ is a compressed since $105\,\mathrm{Kpa}$ is greater than $70.14\,\mathrm{kPa}$ ( $P_{\text{sat}}$ @ $90^\circ\mathrm{C}$ ).

> [!info] Saturated Liquid
> **Saturated Liquid** is a liquid at the saturation temperature or pressure whose temperature is equal to the boiling point corresponding to the given pressure. It has no vapor content.

**Example:** Liquid water @ $50^\circ\mathrm{C}$ and $12.35\,\mathrm{kPa}$ is a saturated liquid since the given temperature, $50^\circ\mathrm{C}$ is equal to $50^\circ\mathrm{C}$ ( $t_{\text{sat}}$ @ $12.35\,\mathrm{kPa}$ ).

> [!info] Vapor
> **Vapor** is the term given to a gaseous phase that is in contact with the liquid phase.

**Example:** steam

> [!info] Saturated Vapor
> **Saturated Vapor** is a vapor at saturation temperature and pressure. It has no liquid or moisture content.

**Example:** Steam at $300^\circ\mathrm{C}$ and $8.58\,\mathrm{Mpa}$

> [!info] Superheated Vapor
> **Superheated Vapor** is a vapor whose temperature is higher than the saturation temperature corresponding to the given pressure.

**Example:** Steam @ $350^\circ\mathrm{C}$ and $11.88\,\mathrm{Mpa}$ is a superheated vapor since $350^\circ\mathrm{C}$ is greater than $324^\circ\mathrm{C}$ ( $t_{\text{sat}}$ @ $11.88\,\mathrm{Mpa}$ )

%% p.19 — Power Plant Engineering Reviewer by Capote & Mandawe %%

> [!info] Degrees Superheat
> **Degrees Superheat** is the difference between the actual superheated temperature and the saturation temperature.

**Example:** Find the degrees superheat of steam at $350^\circ\mathrm{C}$ and $8.58\,\mathrm{Mpa}$.

**Solution:**

$^\circ\mathrm{SH}$ = actual temp – sat. temp.

where : sat temp $= 300^\circ\mathrm{C}$ ( $t_{\text{sat}}$ @ $8.58\,\mathrm{Mpa}$ )
actual temp. $= 350\,^\circ\mathrm{C}$

thus ; $^\circ\mathrm{SH} = 50^\circ\mathrm{C}$

> [!info] Degrees Subcooled
> **Degrees Subcooled** is the difference between the saturation temperature and the actual subcooled temperature.

**Example:** Find the degrees subcooled of liquid water @ $50^\circ\mathrm{C}$ and $19.94\,\mathrm{Mpa}$.

> [!warning] Possible error in source
> **As printed:** $19.94\,\mathrm{Mpa}$ (in the problem statement)
> **Issue:** the solution below uses $t_{\text{sat}}$ @ $19.94\,\mathrm{kPa}$, and $60^\circ\mathrm{C}$ is the saturation temperature at about $19.94\,\mathrm{kPa}$. At $19.94\,\mathrm{MPa}$ the saturation temperature would be far above $60^\circ\mathrm{C}$, and the given $50^\circ\mathrm{C}$ would not be near saturation.
> **Corrected:** liquid water @ $50^\circ\mathrm{C}$ and $19.94\,\mathrm{kPa}$

**Solution:**

$^\circ\mathrm{SC}$ = sat. temp. - actual temp

where : sat temp $= 60^\circ\mathrm{C}$ ( $t_{\text{sat}}$ @ $19.94\,\mathrm{kPa}$ )
actual temp. $= 50\,^\circ\mathrm{C}$

thus ; $^\circ\mathrm{SC} = 10^\circ\mathrm{C}$

> [!info] Wet Vapor
> **Wet Vapor** is a mixture of saturated vapor and saturated liquid.

**Example:** Steam @ $15\,\mathrm{Mpa}$ and $310^\circ\mathrm{C}$ is a wet vapor since $310^\circ\mathrm{C}$ is less than $342.24^\circ\mathrm{C}$ ( $t_{\text{sat}}$ @ $15\,\mathrm{Mpa}$).

> [!warning] Possible error in source
> **As printed:** "Steam @ $15\,\mathrm{Mpa}$ and $310^\circ\mathrm{C}$ is a wet vapor since $310^\circ\mathrm{C}$ is less than $342.24^\circ\mathrm{C}$"
> **Issue:** by the source's own phase guide on p. 20 ($T_{\text{given}} < T_{\text{sat}}$ gives subcooled liquid) and its own subcooled-liquid definition on p. 18, a temperature below $t_{\text{sat}}$ at the given pressure is not a wet vapor. A wet vapor exists only at $T = t_{\text{sat}}$ for the given pressure.
> **Corrected:** Steam @ $15\,\mathrm{Mpa}$ and $310^\circ\mathrm{C}$ is a subcooled (compressed) liquid since $310^\circ\mathrm{C} < 342.24^\circ\mathrm{C}$.

> [!info] Quality of Wet Vapor
> **Quality of Wet Vapor** is the fraction or percentage by weight that is saturated vapor. It is the ratio of the mass of saturated vapor to the total mass of the mixture.

$$x = \dfrac{m_g}{m_t}$$

where : $x$ = quality of wet vapor
$m_g$ = mass of vapor
$m_t$ = mass of the mixture ( wet vapor)

%% p.20 — Chapter 01A– Fundamentals of Power Plant Engineering %%

> [!info] Percentage moisture
> **Percentage moisture** is the fraction or percentage by weight that is saturated liquid. It is the ratio of the mass of saturated liquid to the total mass of the mixture.

$$y = \dfrac{m_f}{m_t}$$

where : $y$ = percentage moisture
$m_f$ = mass of liquid
$m_t$ = mass of the mixture ( wet vapor)

> [!info] Critical Point
> **Critical Point** is a point that represents the pressure and temperature at which liquid and vapor can coexist in equilibrium.

### PROPERTIES OF MIXTURE ( WET VAPOR / STEAM)

❶ $v = v_f + x\,v_{fg}$
❷ $u = u_f + x\,u_{fg}$
❸ $h = h_f + x\,h_{fg}$
❹ $s = s_f + x\,s_{fg}$

Note.: $x = 1 - y$

❺ $v_{fg} = v_g - v_f$
❻ $u_{fg} = u_g - u_f$
❼ $h_{fg} = h_g - h_f$
❽ $s_{fg} = s_g - s_f$

**Guide to determine the Phase of the working substance**

| Condition | Phase |
|---|---|
| If $P_{\text{given}} > P_{\text{sat}}$ | compressed liquid |
| If $T_{\text{given}} < T_{\text{sat}}$ | subcooled liquid |
| If $P_{\text{given}} < P_{\text{sat}}$ | superheated vapor |
| If $T_{\text{given}} > T_{\text{sat}}$ | superheated vapor |

where:

- $v$ = specific volume ; $f$ = fluid
- $u$ = specific internal energy ; $g$ = vapor
- $h$ = specific enthalpy ; $fg$ = mixture change by evaporation
- $s$ = specific entropy ; $y$ = % moisture
- $x$ = quality

**Note:** the properties of liquid and vapor at a given temperature and pressure can be found in Steam table and Mollier chart.