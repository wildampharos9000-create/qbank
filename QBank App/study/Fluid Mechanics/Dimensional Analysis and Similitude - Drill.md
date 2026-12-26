---
type: drill-set
generated: drill_to_md
drill: fmech-dimensional-analysis-and-similitude
area: Power and Industrial Plant Engineering (PIPE)
subject: Fluid Mechanics
semester: 3rd Year - 1st Semester
topic: "Dimensional Analysis and Similitude"
companion: "[[Dimensional Analysis and Similitude - Reviewer]]"
tags:
  - drill
---
# Dimensional Analysis and Similitude - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Dimensional Analysis and Similitude - Reviewer]].

## Formulas from memory

> [!question]- DASF1. Buckingham Pi theorem: number of independent dimensionless groups $k$ from $n$ variables and $j$ primary dimensions
> $$k = n - j, \qquad \Pi_1 = f(\Pi_2, \Pi_3, \dots, \Pi_k)$$ where $j$ is the rank of the dimension matrix (normally $j = 3$ for M, L, T, or $j = 2$ if only L and T appear).

> [!question]- DASF2. Reynolds number $Re$ in terms of $\mu$ and $\nu$, plus the characteristic diameter for a non-circular duct
> $$Re = \frac{\rho V L}{\mu} = \frac{V L}{\nu}$$ with $D = 4 R_H$ (hydraulic diameter) for non-circular sections; it represents the ratio of inertia force to viscous force.

> [!question]- DASF3. Froude number $Fr$ and its force ratio
> $$Fr = \frac{V}{\sqrt{g L}}$$ representing the ratio of inertia force to gravity force (with $L = y$ flow depth for open channels, or waterline length for ships).

> [!question]- DASF4. Euler number $Eu$ and Weber number $We$ definitions
> $$Eu = \frac{\Delta p}{\rho V^2} \quad (\text{pressure / inertia}), \qquad We = \frac{\rho V^2 L}{\sigma} \quad (\text{inertia / surface tension})$$ (Note: pressure coefficient $C_p = \Delta p / (\tfrac{1}{2}\rho V^2)$ differs from $Eu$ by a factor of 2.)

> [!question]- DASF5. Mach number $Ma$ and speed of sound $a$ in an ideal gas and in a liquid
> $$Ma = \frac{V}{a}, \qquad a = \sqrt{k R T} \ (\text{gas, } T \text{ in K}), \qquad a = \sqrt{\frac{E}{\rho}} \ (\text{liquid})$$ where $E$ is the liquid bulk modulus.

> [!question]- DASF6. Strouhal number $St$ and cavitation number $\sigma_c$ definitions
> $$St = \frac{f L}{V}, \qquad \sigma_c = \frac{p - p_v}{\tfrac{1}{2}\rho V^2}$$ where $f$ is shedding frequency in Hz, $p$ is absolute undisturbed pressure, and $p_v$ is liquid vapor pressure.

> [!question]- DASF7. Reynolds model law velocity ratio $V_r$ and dynamic force scaling $F_p/F_m$
> $$V_r = \frac{V_p}{V_m} = \frac{\nu_r}{L_r} \implies V_m = V_p \frac{L_p}{L_m} \frac{\nu_m}{\nu_p}, \qquad F_p = F_m \frac{\rho_p}{\rho_m}\left(\frac{V_p}{V_m}\right)^2\left(\frac{L_p}{L_m}\right)^2$$

> [!question]- DASF8. Froude model law scale ratios (prototype / model, same fluid and $g_r = 1$) for velocity, time, discharge, force, and power
> $$V_r = L_r^{1/2}, \quad T_r = L_r^{1/2}, \quad Q_r = L_r^{5/2}, \quad F_r = L_r^{3}, \quad P_r = L_r^{7/2}$$ (and pressure ratio $p_r = L_r$; multiply $F_r, p_r, P_r$ by $\rho_r$ if fluids differ).

> [!question]- DASF9. Ship total resistance coefficient split (Froude method) and the ITTC-1957 flat-plate friction line
> $$C_T = C_F(Re) + C_R(Fr), \qquad C_F = \frac{0.075}{(\log_{10} Re - 2)^2}$$ where $C_F$ is frictional resistance and $C_R$ is residual (wave-making plus form) resistance.

> [!question]- DASF10. Pump and fan affinity laws for flow rate $Q$, head $H$ (or fan $\Delta p$), and shaft power $P$
> $$\frac{Q_2}{Q_1} = \frac{N_2}{N_1}\left(\frac{D_2}{D_1}\right)^3, \qquad \frac{H_2}{H_1} = \left(\frac{N_2}{N_1}\right)^2\left(\frac{D_2}{D_1}\right)^2, \qquad \frac{P_2}{P_1} = \frac{\rho_2}{\rho_1}\left(\frac{N_2}{N_1}\right)^3\left(\frac{D_2}{D_1}\right)^5$$ For fans, $\Delta p_2/\Delta p_1 = (\rho_2/\rho_1)(N_2/N_1)^2(D_2/D_1)^2$.

> [!question]- DASF11. Dimensionless specific speed $N_s$ of a pump
> $$N_s = \frac{\omega \sqrt{Q}}{(g H)^{3/4}}$$ with $\omega$ in rad/s, $Q$ in $\text{m}^3/\text{s}$, $g$ in $\text{m/s}^2$, and $H$ in m.

> [!question]- DASF12. Moody efficiency step-up formula for geometrically similar pumps
> $$\frac{1 - \eta_p}{1 - \eta_m} = \left(\frac{D_m}{D_p}\right)^{1/4}$$ used to estimate the higher efficiency of a larger prototype from a model test.


## Problems with fresh numbers

### DASP1

Evaluate two classical dimensionless numbers (use $g = 9.81\text{ m/s}^2$, $k = 1.4$, and $R = 287\text{ J/(kg}\cdot\text{K)}$): (a) a ship with waterline length 180 m cruises at 13 m/s; (b) an aircraft flies at 280 m/s where the ambient air temperature is -15 deg C.

> [!question]- Part 1. Find the Froude number $Fr$ of the ship.
> **Hint**
>
> $Fr = V / \sqrt{g L}$ using the waterline length.
>
> **Work**
>
> $Fr = 13 / \sqrt{9.81 \times 180} = 0.309$
>
> **Answer:** $Fr = 0.3094$

> [!question]- Part 2. Find the local speed of sound $a$ (m/s) and Mach number $Ma$ of the aircraft.
> **Hint**
>
> Convert temperature to kelvin ($T = T_C + 273.15$), then compute $a = \sqrt{k R T}$ and $Ma = V/a$.
>
> **Work**
>
> $T = -15 + 273.15 = 258.15\text{ K}$; $a = \sqrt{1.4 \times 287 \times 258.15} = 322.1\text{ m/s}$; $Ma = 280 / 322.1 = 0.869$
>
> **Answer:** $a = 322.1$ m/s; $Ma = 0.8694$

### DASP2

A streamlined prototype body moves through air ($\rho_p = 1.2\text{ kg/m}^3$, $\nu_p = 1.5 \times 10^{-5}\text{ m}^2/\text{s}$) at 40 m/s. A $1{:}6$ scale model is tested in a water tunnel ($\rho_m = 998.2\text{ kg/m}^3$, $\nu_m = 1.0 \times 10^{-6}\text{ m}^2/\text{s}$) under dynamic similarity, where the measured model drag is 1.3 kN.

> [!question]- Part 1. Find the required water tunnel speed $V_m$ in m/s.
> **Hint**
>
> Fully submerged body: match $Re_m = Re_p$, giving $V_m = V_p L_r (\nu_m / \nu_p)$.
>
> **Work**
>
> $V_m = (40)(6)(1.0 \times 10^{-6} / 1.5 \times 10^{-5}) = 16.00\text{ m/s}$
>
> **Answer:** $V_m = 16.00$ m/s

> [!question]- Part 2. Find the predicted prototype drag force $F_p$ in N.
> **Hint**
>
> Match $F/(\rho V^2 L^2)$: $F_p = F_m (\rho_p/\rho_m)(V_p/V_m)^2 L_r^2$.
>
> **Work**
>
> $F_p = (1.3 \times 1000)(1.2 / 998.2)(40 / 16.00)^2 (6)^2 = 351.6\text{ N}$
>
> **Answer:** $F_p = 351.6$ N

### DASP3

An oil pipeline of diameter 0.50 m carries oil ($\rho_p = 870\text{ kg/m}^3$, $\nu_p = 2.0 \times 10^{-5}\text{ m}^2/\text{s}$) at 2.0 m/s. A $1{:}8$ geometrically similar model pipe runs with water ($\rho_m = 1000\text{ kg/m}^3$, $\nu_m = 1.0 \times 10^{-6}\text{ m}^2/\text{s}$). At dynamic similarity, the pressure drop over a model test section is 1.4 kPa.

> [!question]- Part 1. Find the required model water velocity $V_m$ in m/s.
> **Hint**
>
> Pipe flow uses Reynolds similarity: $V_m = V_p L_r (\nu_m / \nu_p)$.
>
> **Work**
>
> $V_m = (2.0)(8)(1.0 \times 10^{-6} / 2.0 \times 10^{-5}) = 0.800\text{ m/s}$
>
> **Answer:** $V_m = 0.8000$ m/s

> [!question]- Part 2. Find the pressure drop $\Delta p_p$ in kPa over the corresponding prototype pipe length.
> **Hint**
>
> Equal Euler number gives $\Delta p_p = \Delta p_m (\rho_p / \rho_m)(V_p / V_m)^2$.
>
> **Work**
>
> $\Delta p_p = (1.4)(870/1000)(2.0/0.800)^2 = 7.61\text{ kPa}$
>
> **Answer:** $dp_p = 7.612$ kPa

### DASP4

A spillway with a design discharge of 2400 $\text{m}^3/\text{s}$ is studied with a $1{:}25$ scale model using water ($g_r = 1$, $\rho_r = 1$). At a test point the model water velocity is 1.1 m/s, a model gate experiences a force of 21 N, and a prototype flood wave lasts 60 min.

> [!question]- Part 1. Find the required model discharge $Q_m$ in $\text{m}^3/\text{s}$.
> **Hint**
>
> Free-surface flow uses Froude law: $Q_r = L_r^{5/2}$, so $Q_m = Q_p / L_r^{5/2}$.
>
> **Work**
>
> $Q_r = 25^{2.5} = 3,125.0$; $Q_m = 2400 / 3,125.0 = 0.768\text{ m}^3/\text{s}$
>
> **Answer:** $Q_m = 0.7680$ m^3/s

> [!question]- Part 2. Find the prototype velocity $V_p$ (m/s) and prototype gate force $F_p$ (MN).
> **Hint**
>
> Under Froude law (same fluid), $V_p = V_m \sqrt{L_r}$ and $F_p = F_m L_r^3$.
>
> **Work**
>
> $V_p = 1.1 \times \sqrt{25} = 5.50\text{ m/s}$; $F_p = 21 \times 25^3 / 10^6 = 0.33\text{ MN}$
>
> **Answer:** $V_p = 5.500$ m/s; $F_p = 0.3281$ MN

> [!question]- Part 3. Find the corresponding flood duration $t_m$ in the model in minutes.
> **Hint**
>
> Time scales as $T_r = \sqrt{L_r}$, so $t_m = t_p / \sqrt{L_r}$.
>
> **Work**
>
> $t_m = 60 / \sqrt{25} = 12.0\text{ min}$
>
> **Answer:** $t_m = 12.00$ min

### DASP5

A prototype valve passes 20 deg C water ($\rho = 998.2\text{ kg/m}^3$, $p_v = 2.339\text{ kPa}$) at 11 m/s with an upstream absolute pressure of 130 kPa. A geometrically similar model is tested in the same water at 6 m/s.

> [!question]- Part 1. Find the prototype cavitation number $\sigma_c$.
> **Hint**
>
> $\sigma_c = (p - p_v) / (\tfrac{1}{2}\rho V^2)$ with pressures in Pa.
>
> **Work**
>
> $\sigma_c = \dfrac{(130 - 2.339) \times 10^3}{0.5(998.2)(11)^2} = 2.11$
>
> **Answer:** $sigma_c = 2.114$

> [!question]- Part 2. Find the required model tunnel absolute pressure $p_m$ in kPa for cavitation similarity.
> **Hint**
>
> Equate $\sigma_c$: $p_m = p_v + \sigma_c (\tfrac{1}{2}\rho V_m^2) / 1000$.
>
> **Work**
>
> $p_m = 2.339 + 2.11 \times 0.5(998.2)(6)^2 / 1000 = 40.3\text{ kPa}$
>
> **Answer:** $p_m = 40.32$ kPa

### DASP6

A centrifugal pump with an impeller diameter of 0.30 m runs at 1750 rpm, delivering 0.11 $\text{m}^3/\text{s}$ at 25 m head with 18 kW shaft power (same fluid throughout).

> [!question]- Part 1. If the speed is lowered to 1200 rpm with the same impeller, find the new flow rate $Q_2$ ($\text{m}^3/\text{s}$), head $H_2$ (m), and shaft power $P_2$ (kW).
> **Hint**
>
> With $r = N_2/N_1$: $Q_2 = Q_1 r$, $H_2 = H_1 r^2$, and $P_2 = P_1 r^3$.
>
> **Work**
>
> $r = 1200/1750 = 0.6857$; $Q_2 = 0.11(0.6857) = 0.0754\text{ m}^3/\text{s}$; $H_2 = 25(0.6857)^2 = 11.8\text{ m}$; $P_2 = 18(0.6857)^3 = 5.8\text{ kW}$
>
> **Answer:** $Q_2 = 0.07543$ m^3/s; $H_2 = 11.76$ m; $P_2 = 5.804$ kW

> [!question]- Part 2. Instead, at the original speed of 1750 rpm, the impeller is trimmed to 0.276 m. Using the shop trim rule, find the new head $H_{\text{trim}}$ (m) and power $P_{\text{trim}}$ (kW).
> **Hint**
>
> Shop trim rule at constant speed: $H \propto (D_2/D_1)^2$ and $P \propto (D_2/D_1)^3$.
>
> **Work**
>
> $D_2/D_1 = 0.276/0.30 = 0.92$; $H_{\text{trim}} = 25(0.92)^2 = 21.2\text{ m}$; $P_{\text{trim}} = 18(0.92)^3 = 14.0\text{ kW}$
>
> **Answer:** $H_trim = 21.16$ m; $P_trim = 14.02$ kW

### DASP7

A cylindrical chimney of diameter 0.7 m stands in a 12 m/s crosswind where the circular-cylinder Strouhal number is $St = 0.20$. A $1{:}5$ scale model is tested in a wind tunnel.

> [!question]- Part 1. Find the vortex shedding frequency $f_p$ of the prototype chimney in Hz.
> **Hint**
>
> $St = f D / V \implies f_p = St \cdot V_p / D_p$.
>
> **Work**
>
> $f_p = 0.20 \times 12 / 0.7 = 3.43\text{ Hz}$
>
> **Answer:** $f_p = 3.429$ Hz

> [!question]- Part 2. If the model is tested at the same 12 m/s wind speed, find its shedding frequency $f_m$ (Hz), and find the model wind speed $V_{m,\text{match}}$ (m/s) needed to produce the prototype's frequency $f_p$ at equal $St$.
> **Hint**
>
> At equal $St$ and same $V$, $f_m = f_p L_r$; to match $f_p$ directly, $V_m = V_p / L_r$.
>
> **Work**
>
> $f_m = 3.43 \times 5 = 17.1\text{ Hz}$; $V_{m,\text{match}} = 12 / 5 = 2.40\text{ m/s}$
>
> **Answer:** $f_m = 17.14$ Hz; $V_m,match = 2.400$ m/s

### DASP8

A fan at 800 rpm delivers 7.0 $\text{m}^3/\text{s}$ of air ($\rho_1 = 1.20\text{ kg/m}^3$) at a pressure rise of 550 Pa and requires 3.6 kW of shaft power.

> [!question]- Part 1. Find the flow rate $Q_2$ ($\text{m}^3/\text{s}$), pressure rise $\Delta p_2$ (Pa), and power $P_2$ (kW) when speed increases to 1050 rpm at the same air density.
> **Hint**
>
> With $r = N_2/N_1$: $Q \propto r$, $\Delta p \propto r^2$, and $P \propto r^3$.
>
> **Work**
>
> $r = 1050/800 = 1.3125$; $Q_2 = 7.0(1.3125) = 9.19\text{ m}^3/\text{s}$; $\Delta p_2 = 550(1.3125)^2 = 947\text{ Pa}$; $P_2 = 3.6(1.3125)^3 = 8.14\text{ kW}$
>
> **Answer:** $Q_2 = 9.188$ m^3/s; $dp_2 = 947.5$ Pa; $P_2 = 8.140$ kW

> [!question]- Part 2. At the original speed of 800 rpm, if the air density drops to 0.85 $\text{kg/m}^3$, find the new pressure rise $\Delta p_{\rho}$ (Pa) and shaft power $P_{\rho}$ (kW).
> **Hint**
>
> At constant speed and fan size, volume flow $Q$ is unchanged while $\Delta p$ and $P$ scale directly with $\rho_2/\rho_1$.
>
> **Work**
>
> $\Delta p_{\rho} = 550(0.85/1.20) = 390\text{ Pa}$; $P_{\rho} = 3.6(0.85/1.20) = 2.55\text{ kW}$
>
> **Answer:** $dp_rho = 389.6$ Pa; $P_rho = 2.550$ kW


## Terms

> [!question]- DAST1. Dimensional homogeneity
> The principle that every additive term in a physically complete equation must have the same dimensions, making the equation valid in any consistent system of units.

> [!question]- DAST2. Primary dimensions (in fluid mechanics)
> The fundamental physical dimensions from which all other fluid quantities are built: mass (M), length (L), time (T), and temperature ($\Theta$) when heat transfer enters.

> [!question]- DAST3. Repeating variables
> The $j$ variables chosen in the Buckingham Pi method (commonly one geometric like $D$, one kinematic like $V$, and one mass-based like $\rho$) that combine with each remaining variable to form dimensionless $\Pi$ groups.

> [!question]- DAST4. Geometric similarity
> The condition in which a model is an exact scaled copy of the prototype: every length ratio $L_r = L_p/L_m$ is identical, all angles match, and relative roughness $\varepsilon/L$ is equal.

> [!question]- DAST5. Kinematic similarity
> The condition in which flow patterns are geometrically similar: the velocity ratio $V_r = V_p/V_m$ is constant and velocity directions match at all homologous points, giving similar streamlines and time scale $T_r = L_r/V_r$.

> [!question]- DAST6. Dynamic similarity
> The condition in which the ratios of all relevant forces (inertia, viscous, gravity, pressure, surface tension) are equal at homologous points, making the force ratio $F_r = F_p/F_m$ constant. It requires both geometric and kinematic similarity.

> [!question]- DAST7. Homologous points
> Corresponding spatial locations in a model and its geometrically similar prototype (at the same scaled coordinates) where velocities and forces are compared.

> [!question]- DAST8. Incomplete (partial) similarity
> A model test in which not all governing dimensionless groups can be matched at once; the test matches the dominant group and handles the secondary group by correction, Reynolds independence, or model distortion.

> [!question]- DAST9. Distorted hydraulic model
> An open-channel or river Froude model whose vertical length scale is exaggerated relative to its horizontal scale to keep water depth large enough to avoid laminar flow and surface-tension errors, with roughness adjusted to match energy loss.

> [!question]- DAST10. Specific speed ($N_s$)
> A shape parameter obtained by eliminating impeller diameter $D$ between flow coefficient $C_Q$ and head coefficient $C_H$; low $N_s$ indicates a radial (centrifugal) pump, while high $N_s$ indicates mixed or axial flow.


## Theory check

> [!question]- DASC1. Why does Manning's equation use a constant of 1 in SI units but 1.486 in US customary units?
> Manning's equation is an empirical formula that is not dimensionally homogeneous: Manning's $n$ carries dimensions $T L^{-1/3}$, so converting from $\text{s/m}^{1/3}$ to $\text{s/ft}^{1/3}$ introduces the unit conversion factor $(1/0.3048)^{1/3} = 1.486$.

> [!question]- DASC2. What three rules must a valid set of $j$ repeating variables satisfy in the Buckingham Pi method?
> (1) Together they must contain all $j$ primary dimensions, (2) no combination of them can form a dimensionless group on its own, and (3) they must not include the dependent variable.

> [!question]- DASC3. Which dimensionless group governs each case: (a) a spillway or surface ship, (b) a submerged submarine or closed pipe, (c) a spray droplet, and (d) a supersonic aircraft?
> (a) Froude number ($Fr$, free-surface gravity), (b) Reynolds number ($Re$, viscous shear with no free surface), (c) Weber number ($We$, surface tension), and (d) Mach number ($Ma$, compressibility).

> [!question]- DASC4. When a small scale model is tested in the same fluid at equal Reynolds number, what happens to the required model speed and the prototype-to-model force ratio?
> The required model speed rises by the scale factor ($V_m = V_p L_r$), and the prototype force equals the model force ($F_r = \rho_r L_r^2 V_r^2 = 1 \cdot L_r^2 (1/L_r)^2 = 1$).

> [!question]- DASC5. Why can a single ship model in water not satisfy both Froude and Reynolds similarity at once, and how does Froude's method solve this?
> Matching both requires $\nu_r = L_r^{3/2}$, which no practical fluid provides. Froude's method runs the model at equal $Fr$, subtracts the calculated flat-plate friction $C_{Fm}(Re_m)$ to isolate residual resistance $C_R(Fr)$, keeps $C_R$ unchanged for the ship, and adds $C_{Fp}(Re_p)$.

> [!question]- DASC6. Why can compressibility effects be ignored for gas flows below $Ma = 0.3$?
> From the isentropic stagnation density ratio $\rho_0/\rho = (1 + \tfrac{k-1}{2}Ma^2)^{1/(k-1)}$, the density change at $Ma = 0.3$ is only about 4.6% (less than 5%), so incompressible equations like Bernoulli remain accurate.

> [!question]- DASC7. When is incomplete similarity harmless (Reynolds-number independence)? Give two examples.
> It is harmless when the dimensionless coefficient does not vary with the unmatched group. Examples: sphere/bluff-body drag in the Newton range ($10^3 \lesssim Re \lesssim 2 \times 10^5$, where $C_D \approx 0.4$ to $0.5$ is nearly constant) and fully rough pipe flow where $f = f(\varepsilon/D)$ only.

> [!question]- DASC8. How does the impeller trimming shop rule differ from strict geometric similarity for a pump, and what happens to fan volume flow when air density drops at constant speed?
> Trimming scales $Q \propto D$, $H \propto D^2$, and $P \propto D^3$ (versus $Q \propto D^3$ and $P \propto D^5$ for a strictly similar smaller pump). For a fan at constant speed and size, volume flow $Q$ stays unchanged when density drops, while pressure rise $\Delta p$ and power $P$ drop proportionally to $\rho$.
