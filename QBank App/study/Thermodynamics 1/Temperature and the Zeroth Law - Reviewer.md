---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Thermodynamics 1
topic: "Thermodynamic fundamentals & properties"
drill: thermo1-temperature-and-the-zeroth-law
board-subject: PIPE
tags:
  - thermodynamics-1
  - reviewer
---

# Temperature and the Zeroth Law - Reviewer

> [!abstract] What this lesson asks for
> - Define temperature, thermal equilibrium, and the Zeroth Law as the basis of thermometry.
> - Convert readings across ${}^\circ\text{C}$, $\text{K}$, ${}^\circ\text{F}$, $\text{R}$, and ${}^\circ\text{Ré}$, reconciling exact offsets with Philippine board rounding ($+273$, $+460$).
> - Solve scale-coincidence items, custom linear scales (${}^\circ\text{X}$), and constant-volume gas thermometer calibrations.
> - Recall ITS-90 fixed points, defining ranges, the $99.975,{}^\circ\text{C}$ steam-point revision, and plant sensors.
> - Separate readings from intervals ($\Delta T$) and identify equations requiring absolute $T$ ($\text{K}$ or $\text{R}$).

Full treatment, derivations, and every worked step: [[Temperature and the Zeroth Law]].

## 1. Terms

- **Temperature ($T$):** Intensive property measuring thermal energy (average translational kinetic energy in a monatomic ideal gas) and setting the direction of spontaneous heat transfer from hot to cold. Touch senses heat flux, not temperature, so engineering uses repeatable thermometric properties (liquid expansion, platinum resistance, low-pressure gas pressure).
- **Thermal equilibrium:** Condition where bodies in thermal contact exchange zero net heat because their temperatures are equal, even if pressures differ across a rigid diathermal wall.
- **Zeroth Law of Thermodynamics:** Named by R. H. Fowler (1931); if two bodies are each in thermal equilibrium with a third body, they are in thermal equilibrium with each other.[^1] Using a calibrated thermometer as the third body lets equal readings establish thermal equilibrium without direct contact.

![[1.2-01-thermal-equilibrium-zeroth-law.png|420]]
*Thermal equilibrium in an isolated iron-copper system (left, Çengel 8e Fig. 1-34) and Zeroth Law transitivity with a thermometer as Body C (right).*

- **Empirical two-point scales:** Practical scales anchored to the $1\text{ atm}$ ice and steam points: Celsius ($0$ to $100,{}^\circ\text{C}$, renamed from centigrade in 1948), Fahrenheit ($32$ to $212,{}^\circ\text{F}$), and Réaumur ($0$ to $80,{}^\circ\text{Ré}$).
- **Absolute temperature and absolute zero:** Substance-independent thermodynamic temperature measured from absolute zero ($0\text{ K} = -273.15,{}^\circ\text{C} = 0\text{ R} = -459.67,{}^\circ\text{F}$), where thermally accessible energy vanishes. SI uses kelvin ($\text{K}$, degree symbol dropped in 1967 by the 13th CGPM); English units use Rankine ($\text{R}$ or ${}^\circ\text{R}$).
- **Triple point of water:** Unique solid-liquid-vapor equilibrium state assigned $273.16\text{ K}$ ($0.01,{}^\circ\text{C}$), the sole defining fixed point of ITS-90 and the Kelvin scale in Çengel 8e.

![[1.2-02-temperature-scales-comparison.png|420]]
*Celsius, Kelvin, Fahrenheit, Rankine, and Réaumur scales across five reference states (adapted from Çengel 8e Fig. 1-37).*

- **Constant-volume gas thermometer and ideal-gas scale:** Rigid bulb with low-pressure $\text{H}_2$ or $\text{He}$ obeying $T = a + bP$. Extrapolating any low-pressure gas line to $P = 0$ hits $-273.15,{}^\circ\text{C}$; shifting the origin to absolute zero yields $T = bP$, requiring one fixed point ($273.16\text{ K}$). Real gas thermometers fail by condensation at low $T$ and by dissociation and ionization at high $T$.

![[1.2-03-constant-volume-gas-thermometer.png|420]]
*Constant-volume gas thermometer $P$-$T$ lines for four gases extrapolating to $(-273.15,{}^\circ\text{C}, 0\text{ kPa})$ (Çengel 8e Figs. 1-35 and 1-36).*

- **ITS-90:** Practical scale superseding IPTS-68, IPTS-48, and ITS-27 across four overlapping ranges from $0.65\text{ K}$ upward. Correcting gas-bulb wall sorption revised the $1\text{ atm}$ steam point from $100.000,{}^\circ\text{C}$ (IPTS-68) to $99.975,{}^\circ\text{C} \pm 0.005,{}^\circ\text{C}$.

| Range | Span ($\text{K}$) | Primary instrument / law | Key fixed points |
| :---- | :---- | :---- | :---- |
| 1 | $0.65$ to $5.0$ | ${}^3\text{He}$ / ${}^4\text{He}$ vapor-pressure relations | Helium boiling / $\lambda$-point |
| 2 | $3.0$ to $24.5561$ | Interpolating He gas thermometer | Ne triple point ($24.5561\text{ K}$) |
| 3 | $13.8033$ to $1234.93$ | Platinum resistance thermometer (PRT) | $\text{H}_2$ tp, $\text{H}_2\text{O}$ tp ($273.16\text{ K}$), Zn, Ag fp |
| 4 | Above $1234.93$ | Planck radiation law (ratio) | Ag ($1234.93\text{ K}$), Au ($1337.33\text{ K}$), Cu ($1357.77\text{ K}$) |

![[1.2-04-its90-ranges-instruments.png|420]]
*Four overlapping defining ranges of ITS-90 with primary instruments and fixed points (Çengel 8e §1-8, p. 21).*

- **Plant sensors:** Liquid-in-glass (ambient checks), RTD/PRT (platinum resistance, to $\sim 850,{}^\circ\text{C}$), thermocouple (Seebeck EMF, boilers/flue gas past $1200,{}^\circ\text{C}$), thermistor (semiconductor, HVAC), optical/radiation pyrometer (non-contact, $>1000,{}^\circ\text{C}$), and thermowell (closed-end protective pipe pocket for pressurized lines).
- **Temperature interval ($\Delta T$):** Difference between two readings on one scale. Degree before the letter marks a reading (${}^\circ\text{C}$, ${}^\circ\text{F}$, ${}^\circ\text{Ré}$); degree after marks an interval ($\text{C}^\circ$, $\text{F}^\circ$, $\text{Ré}^\circ$).

>
> [!tip] Quick fact $-40,{}^\circ\text{C} = -40,{}^\circ\text{F}$ ($233.15\text{ K} = 419.67\text{ R}$). $1\text{ K} = 1\text{ C}^\circ = 1.8\text{ R} = 1.8\text{ F}^\circ = 0.8\text{ Ré}^\circ$.

![[1.2-05-unit-size-and-interval-trap.png|420]]
*Degree-size equivalence across five scales (left, Çengel 8e Fig. 1-38) and point-reading shifts versus interval scaling (right).*

## 2. Formulas

Symbols: $t_C$ (${}^\circ\text{C}$), $t_F$ (${}^\circ\text{F}$), $t_{\text{Ré}}$ (${}^\circ\text{Ré}$), $T_K$ ($\text{K}$), $T_R$ ($\text{R}$), $P$ (absolute pressure, $\text{kPa}$).

**Point-reading conversions (exact):** $$t_F = 1.8,t_C + 32 = \frac{9}{5},t_C + 32, \qquad t_C = \frac{5}{9}(t_F - 32)$$ $$T_K = t_C + 273.15, \qquad T_R = t_F + 459.67, \qquad T_R = 1.8,T_K, \qquad t_{\text{Ré}} = 0.8,t_C$$

*Board rounding:* Local reviewers often use $T_K = t_C + 273$ and $T_R = t_F + 460$. Because $1.8(273) - 32 = 459.4 \ne 460$, chaining $\text{R} \to {}^\circ\text{F} \to {}^\circ\text{C} \to \text{K}$ shifts results by $0.60\text{ R}$ ($0.33\text{ K}$) from $T_R = 1.8,T_K$.

**Temperature intervals ($\Delta T$, drop all additive offsets):** $$\Delta T_K = \Delta T_C, \qquad \Delta T_R = \Delta T_F = 1.8,\Delta T_C, \qquad 1\text{ Ré}^\circ = \frac{5}{4}\text{ C}^\circ = 1.25\text{ C}^\circ$$

**Scale coincidence ($t_F = k,t_C$) and custom linear scale (${}^\circ\text{X}$):** $$t_C = \frac{32}{k - 1.8}, \qquad \frac{t_X - X_{\text{ice}}}{X_{\text{steam}} - X_{\text{ice}}} = \frac{t_C}{100} = \frac{t_F - 32}{180}$$

**Constant-volume gas thermometer:** $$T = a + bP, \qquad T(\text{K}) = 273.16 \lim_{P_{\text{tp}} \to 0} \left(\frac{P}{P_{\text{tp}}}\right)_{V=\text{const}}$$

**Mandatory absolute-$T$ relations ($\text{K}$ or $\text{R}$ for standalone $T$):** $$\frac{P_1 V_1}{T_1} = \frac{P_2 V_2}{T_2}, \qquad \eta_{\text{Carnot}} = 1 - \frac{T_L}{T_H}, \qquad \text{COP}_R = \frac{T_L}{T_H - T_L}, \qquad E_b = \sigma T^4$$

*(In $Q = mc,\Delta T$, $\dot{Q} = kA,\Delta T/L$, and $\text{LMTD}$, ${}^\circ\text{C}$ and $\text{K}$ are interchangeable. In $\text{COP}_R$, the denominator accepts ${}^\circ\text{C}$ or $\text{K}$, while the numerator $T_L$ must be absolute.)*

## 3. Worked answers

**1. Scale conversions: exact vs. board-rounded (PIPE Day 1, pp. 9, 15)** Given: (a) $t_C = 31,{}^\circ\text{C}$, find $T_R$ and $t_{\text{Ré}}$; (b) $T_R = 750\text{ R}$, find $T_K$. (a) $t_F = 1.8(31,{}^\circ\text{C}) + 32 = 87.80,{}^\circ\text{F}$ $T_{R,\text{exact}} = 87.80,{}^\circ\text{F} + 459.67 = \boxed{547.47\text{ R}}$ *(board $+460$: $\boxed{547.80\text{ R}}$)* $t_{\text{Ré}} = 0.8(31,{}^\circ\text{C}) = \boxed{24.80,{}^\circ\text{Ré}}$ (b) Exact: $T_K = \dfrac{750\text{ R}}{1.8} = \boxed{416.67\text{ K}}$ Board ($-460$, $+273$): $t_F = 750 - 460 = 290.00,{}^\circ\text{F}$ $t_C = \dfrac{5}{9}(290.00 - 32) = 143.33,{}^\circ\text{C}$ $T_{K,\text{board}} = 143.33,{}^\circ\text{C} + 273 = \boxed{416.33\text{ K}}$

**2. Scale coincidence and custom linear scale (Board pattern)** Given: (a) $t_F = 2,t_C$; (b) ${}^\circ\text{X}$ with $X_{\text{ice}} = 100,{}^\circ\text{X}$ ($0,{}^\circ\text{C}$), $X_{\text{steam}} = 500,{}^\circ\text{X}$ ($100,{}^\circ\text{C}$); find absolute zero and $40,{}^\circ\text{C}$. (a) $2,t_C = 1.8,t_C + 32 \implies 0.2,t_C = 32 \implies t_C = \boxed{160.0,{}^\circ\text{C}}, \quad t_F = \boxed{320.0,{}^\circ\text{F}}$ (b) $\dfrac{t_X - 100}{500 - 100} = \dfrac{t_C}{100} \implies t_X = 100 + 4.0,t_C$ $t_{X,\text{abs0}} = 100 + 4.0(-273.15) = \boxed{-992.60,{}^\circ\text{X}}$ $t_X(40,{}^\circ\text{C}) = 100 + 4.0(40) = \boxed{260.0,{}^\circ\text{X}}$

**3. Constant-volume gas thermometer (Çengel 8e Eq. 1-8)** Given: $P_{\text{ice}} = 100.00\text{ kPa}$ ($0,{}^\circ\text{C}$), $P_{\text{steam}} = 136.61\text{ kPa}$ ($100,{}^\circ\text{C}$); find $a$, $b$, and $T$ at $P = 154.90\text{ kPa}$. $b = \dfrac{100.00,{}^\circ\text{C} - 0.00,{}^\circ\text{C}}{136.61\text{ kPa} - 100.00\text{ kPa}} = \dfrac{100.00}{36.61} = \boxed{2.73149,{}^\circ\text{C/kPa}}$ $a = 0.00,{}^\circ\text{C} - (2.73149,{}^\circ\text{C/kPa})(100.00\text{ kPa}) = \boxed{-273.15,{}^\circ\text{C}}$ $T({}^\circ\text{C}) = -273.15,{}^\circ\text{C} + (2.73149,{}^\circ\text{C/kPa})(154.90\text{ kPa}) = \boxed{149.96,{}^\circ\text{C}}$ $T(\text{K}) = 149.96,{}^\circ\text{C} + 273.15 = \boxed{423.11\text{ K}}$

**4. Temperature rise across scales (Çengel 8e Example 1-4)** Given: $\Delta T_C = 10,{}^\circ\text{C}$; express in $\text{K}$, $\text{R}$, and ${}^\circ\text{F}$. $\Delta T_K = \Delta T_C = \boxed{10\text{ K}}$ $\Delta T_R = 1.8(10\text{ K}) = \boxed{18\text{ R}}, \qquad \Delta T_F = \boxed{18,{}^\circ\text{F}}$

**5. Mixed-scale heater $\Delta T$ and Carnot efficiency (Board pattern)** Given: (a) $t_{\text{in}} = 35,{}^\circ\text{C}$, $t_{\text{out}} = 145,{}^\circ\text{F}$, find $\Delta T$ in $\text{C}^\circ$ and $\text{R}^\circ$; (b) Carnot engine between $620,{}^\circ\text{C}$ and $170,{}^\circ\text{C}$, find $\eta_{\text{th}}$. (a) $t_{\text{out}} = \dfrac{5}{9}(145,{}^\circ\text{F} - 32) = 62.78,{}^\circ\text{C}$ $\Delta T_C = 62.78,{}^\circ\text{C} - 35,{}^\circ\text{C} = \boxed{27.78\text{ C}^\circ}$ $\Delta T_R = 1.8(27.7778\text{ C}^\circ) = \boxed{50.00\text{ R}^\circ}$ (b) $T_H = 620 + 273.15 = 893.15\text{ K}, \qquad T_L = 170 + 273.15 = 443.15\text{ K}$ $\eta_{\text{th}} = \left(1 - \dfrac{443.15\text{ K}}{893.15\text{ K}}\right) \times 100\% = \boxed{50.38\%}$ *(board $+273$: $\boxed{50.39\%}$)*

## 4. Traps

- **Adding $+32$ or $+273.15$ to $\Delta T$:** A $10\text{ C}^\circ$ rise is $18\text{ F}^\circ$, never $1.8(10) + 32 = 50,{}^\circ\text{F}$. Drop offsets for $\Delta T$, $c_p$, $c_v$, and $\text{LMTD}$.
- **Using ${}^\circ\text{C}$ or ${}^\circ\text{F}$ in standalone-$T$ equations:** Gas laws, Carnot $\eta_{\text{th}}$, and $E_b = \sigma T^4$ require $\text{K}$ or $\text{R}$. Using ${}^\circ\text{C}$ in Worked Answer 5(b) yields $72.58\%$ instead of $50.38\%$.
- **$\text{COP}_R$ numerator slip:** In $T_L/(T_H - T_L)$, the denominator is a $\Delta T$, but $T_L$ must be absolute (at $-10,{}^\circ\text{C}$ and $35,{}^\circ\text{C}$, $\text{COP}_R = 263.15/45 = 5.85$, not $-10/45$).
- **Inconsistent $+273 / +460$ rounding:** Solve exact first; if an MCQ choice is $0.33\text{ K}$ or $0.60\text{ R}$ away, check the rounded path through ${}^\circ\text{C}$ and ${}^\circ\text{F}$.
- **Mixed-endpoint subtraction:** Convert both readings to one scale (including $+32$) before subtracting.
- **Réaumur reading vs. interval inversion:** Readings obey $t_{\text{Ré}} = 0.8,t_C$, while degree size obeys the reciprocal $1\text{ Ré}^\circ = 1.25\text{ C}^\circ$.[^2]
- **Kelvin degree symbol:** SI dropped ${}^\circ\text{K}$ in 1967; write $\text{K}$ even when older board stems print ${}^\circ\text{K}$.
- **Custom linear scale endpoints:** Verify whether fixed points reference Celsius ($0$ to $100$) or Fahrenheit ($32$ to $212$) and whether the scale runs upward or downward.
- **ITS-90 steam point and gas limits:** Water boils at $99.975,{}^\circ\text{C}$ at $1\text{ atm}$ on ITS-90 (sorption correction from IPTS-68's $100.000,{}^\circ\text{C}$). Real gas thermometers fail by condensation at low $T$ and dissociation/ionization at high $T$.
- **Unverified "Ligem" scale:** Appears in local reviewers ($0$ to $4,{}^\circ\text{L}$, $1,{}^\circ\text{Ré} = 20,{}^\circ\text{L}$) with no metrological basis; treat as trivia only.

[^1]: Capote & Mandawe (Ch. 1A, p. 5) printed *"The third body is usually a thermometer"* under the Third Law; it belongs to the Zeroth Law.

[^2]: Capote & Mandawe (Ch. 1A, p. 1) printed $1,{}^\circ\text{Re} = \frac{4}{5},{}^\circ\text{C}$, mixing reading and interval notation.
