---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Power Plant Engineering
topic: "Gas turbine plants"
lesson: "Lesson 5.0 Gas Turbine Power Plant"
drill: ppe-gas-turbine
board-subject: PIPE
tags:
  - ME414
  - gas-turbine
  - reviewer
semester: 4th Year - 1st Semester
---
# Gas Turbine Power Plants - Reviewer

> [!abstract] What this lesson asks for
> - Open and closed cycle: how each works, advantages and disadvantages.
> - Intercooler, regenerator and reheater: what each does to work and efficiency.
> - Components, types of gas turbine, applications.
> - The combined cycle gas turbine (CCGT) plant.
> - Performance: temperatures, works, efficiency, back work ratio, air rate, heat rate, regenerator effectiveness, optimum pressure ratio.

Full treatment, derivations and every worked step: [[P4C.9 Gas Turbine Power Plants]]. Formula sheet and methods: Gas Turbine and Hydroelectric - Formula Sheet.

## 1. Terms

- **Gas turbine power plant:** a plant whose prime mover is a gas turbine driving a generator. Energy path: fuel, heat, mechanical energy, electricity.
- **Open cycle:** atmospheric air is compressed, heated by fuel burned at constant pressure, expanded in the turbine and exhausted. Nearly all power units are open cycle.
- **Closed cycle:** the working fluid (air, helium, nitrogen) is heated indirectly, expanded, cooled in a pre-cooler and recirculated. Load is set by the pressure and mass of the fluid.

![[9.9-03-open-cycle-gas-turbine.png|420]]
*Open cycle: 1 air, 2 compressed air, 3 combustion gas, 4 exhaust. Slide 13.*

![[9.9-04-closed-cycle-gas-turbine.png|420]]
*Closed cycle: heater adds $Q_H$, pre-cooler rejects $Q_L$. Slide 17.*

| Open cycle | Closed cycle |
|---|---|
| Quick warm-up, light, compact, any hydrocarbon fuel | Insensitive to ambient temperature, pressure, humidity and dust |
| Part-load efficiency falls rapidly | Part-load efficiency maintained |
| Sensitive to compressor efficiency and ambient conditions | Dense fluid: smaller machines; inferior fuel can fire the heater |
| Dust and deposits foul compressor and blades | Needs much cooling water, large heat exchangers, poor load response |

- **Regenerator (recuperator):** exhaust preheats the compressed air before the combustor. Saves fuel; needs $T_4 > T_2$, so it suits low pressure ratios.
- **Intercooler:** cools air between compressor stages; less compressor work.
- **Reheater:** a combustor between turbine stages; more turbine work.
- **Back work ratio:** compressor work over turbine work. Gas turbines carry a large one: about two-thirds of the turbine power drives the compressor in a simple unit.
- **Single-shaft:** compressor, turbine and load on one shaft; generator drive. **Double-shaft:** gas-generator turbine drives the compressor, a free power turbine drives the load. **Aeroderivative:** light, quick starting, peaking and offshore use.
- **Starting motor:** the gas turbine is not self-starting.
- **Combined cycle (CCGT):** gas turbine topping, heat recovery steam generator (HRSG), steam turbine bottoming. Exhaust of 450 to 600 °C carries about 60 % of the fuel energy; the stack leaves at 90 to 150 °C.

![[9.9-13-regenerative-plant-schematic-and-ts.png|420]]
*Regenerative plant and its T-s diagram: exhaust 4 to 6 heats air 2 to 5. Mallare Deck 5, slides 29 to 30.*

**Applications:** aircraft, trains, ships, generators, standby for hydro plants, pumps, pipeline compressors.
**Advantages:** lower initial cost than steam, high power-to-weight, compact, quick start, little water, few moving parts, smoke-free exhaust.
**Disadvantages:** about 65 % of the turbine power drives the compressor; low simple-cycle efficiency; special alloys; shorter life than steam; poor part-load efficiency; noisy.

## 2. Formulas

Air: $c_p = 1.005$ kJ/kg·K, $k = 1.4$, $R = 0.287$ kJ/kg·K, $(k-1)/k = 0.2857$. Temperatures in K.

**States**

$$T_2 = T_1 r_p^{(k-1)/k}, \qquad T_4 = \frac{T_3}{r_p^{(k-1)/k}}$$

$$T_2' = T_1 + \frac{T_2 - T_1}{e_C}, \qquad T_4' = T_3 - e_T(T_3 - T_4)$$

**Work and heat (per kg, fuel neglected)**

$$w_C = c_p(T_2' - T_1), \quad w_T = c_p(T_3 - T_4'), \quad w_{\text{net}} = w_T - w_C, \quad q_A = c_p(T_3 - T_2')$$

**Performance**

$$e_t = \frac{w_{\text{net}}}{q_A}, \qquad e_{\text{Brayton}} = 1 - \frac{1}{r_p^{(k-1)/k}}, \qquad \text{BWR} = \frac{w_C}{w_T}$$

- Air rate $= 3600/w_{\text{net}}$ kg/kWh. Heat rate $= 3600/e_t$ kJ/kWh.
- Air flow $\dot m_a = \dot W_{\text{net}}/w_{\text{net}}$. Mass flow from volume: $\dot m = P\dot V/(RT)$.
- With fuel: $\dot m_g = \dot m_a(1 + F/A)$, $Q_f = \dot m_a(F/A)Q_h$.

**Regenerator**

$$e_{rg} = \frac{T_x - T_2'}{T_4' - T_2'}, \qquad T_x = T_2' + e_{rg}(T_4' - T_2'), \qquad T_y = T_4' - (T_x - T_2'), \qquad q_A = c_p(T_3 - T_x)$$

Ideal regenerator, ideal cycle: $e = 1 - (T_1/T_3)\,r_p^{(k-1)/k}$.

**Optimum**

$$r_{p,\text{opt}} = \left(\frac{T_3}{T_1}\right)^{k/[2(k-1)]}, \qquad T_2 = T_4 = \sqrt{T_1T_3}, \qquad w_{\max} = c_p(\sqrt{T_3} - \sqrt{T_1})^2$$

Two stages, perfect intercooling: $P_x = \sqrt{P_1P_2}$, stage ratio $\sqrt{r_p}$.

**Combined cycle**

$$e_{cc} = e_{GT} + e_{ST}(1 - e_{GT}), \qquad \text{with partial recovery: } e_{cc} = e_{GT} + e_{ST}\,e_{HR}(1 - e_{GT})$$

## 3. Worked answers

**A. Ideal Brayton, cold air.** $T_1 = 300$ K, $r_p = 9$, $T_3 = 1250$ K.

- $T_2 = 300(9)^{0.2857} = 562.03$ K
- $T_4 = 1250/(9)^{0.2857} = 667.22$ K
- $w_C = 1.005(562.03 - 300) = 263.34$ kJ/kg
- $w_T = 1.005(1250 - 667.22) = 585.69$ kJ/kg
- $w_{\text{net}} = 585.69 - 263.34 = 322.35$ kJ/kg
- $q_A = 1.005(1250 - 562.03) = 691.41$ kJ/kg
- $e = 322.35/691.41 = \boxed{46.62\ \%}$; check $1 - 1/9^{0.2857} = 46.62$ %
- BWR $= 263.34/585.69 = \boxed{0.4496}$
- Optimum: $r_p = (1250/300)^{1.75} = \boxed{12.15}$

**B. Real machines.** $T_1 = 300$, $r_p = 10$, $T_3 = 1250$, $e_C = 0.85$, $e_T = 0.88$.

- $T_2 = 579.21$ K, so $T_2' = 300 + 279.21/0.85 = 628.48$ K
- $T_4 = 647.43$ K, so $T_4' = 1250 - 0.88(1250 - 647.43) = 719.74$ K
- $w_C = 1.005(628.48 - 300) = 330.12$ kJ/kg; $w_T = 1.005(1250 - 719.74) = 532.91$ kJ/kg
- $w_{\text{net}} = \boxed{202.79}$ kJ/kg
- $q_A = 1.005(1250 - 628.48) = 624.63$ kJ/kg; $e_t = \boxed{32.46\ \%}$; BWR $= 0.619$

**C. Regenerator.** $T_1 = 300$, $r_p = 5$, $T_3 = 1200$, $e_C = 0.85$, $e_T = 0.88$, $e_{rg} = 0.75$.

- $T_2' = 506.05$ K; $T_4' = 810.74$ K; $w_{\text{net}} = 184.12$ kJ/kg
- $T_x = 506.05 + 0.75(810.74 - 506.05) = \boxed{734.57}$ K
- $T_y = 810.74 - (734.57 - 506.05) = \boxed{582.23}$ K
- $q_A = 1.005(1200 - 734.57) = 467.76$ kJ/kg; without: $697.42$ kJ/kg
- $e_t = 184.12/467.76 = \boxed{39.36\ \%}$ with, $26.40$ % without

**D. Combined cycle.** 150 MW gas turbine, $e_{GT} = 0.35$, $e_{ST} = 0.33$, HRSG recovers 0.85.

- $\dot Q_f = 150/0.35 = 428.57$ MW
- All recovered: $e_{cc} = 0.35 + 0.33(0.65) = \boxed{56.45\ \%}$
- Partial: $\dot W_{ST} = 0.33(0.85)(428.57 - 150) = 78.14$ MW; total $228.14$ MW; $e_{cc} = \boxed{53.23\ \%}$

## 4. Traps

- Efficiency uses **net** work, not turbine work. A BWR above 1 means a sign or state error.
- Compressor efficiency **divides**; turbine efficiency **multiplies**. Do the isentropic state first, then the actual state. Never put an efficiency in the exponent.
- The exponent is $(k-1)/k = 0.2857$, not $k - 1$. Helium and argon have $k = 1.667$: exponent 0.4.
- Heat added starts from the **actual** compressor exit $T_2'$, not the ideal $T_2$.
- Ideal Brayton efficiency depends on $r_p$ only, not on $T_3$.
- A regenerator saves fuel; it does not change net work. It needs $T_4' > T_2'$.
- Gas leaving the regenerator drops by the same amount the air rises (equal $\dot m c_p$).
- Intercooling and reheating alone raise work but lower efficiency; with regeneration they raise both.
- Fuel mass is included ($1 + F/A$) only if the problem says so.
- $PV = mRT$ needs absolute pressure and absolute temperature.
- Combined efficiency divides **both** powers by the gas turbine's fuel heat. $e_{GT} + e_{ST}(1 - e_{GT})$ assumes all the exhaust heat reaches the steam cycle.
- Capote and Mandawe take $c_p = 1.0$ kJ/kg·K for air; use 1.005 unless told otherwise.
