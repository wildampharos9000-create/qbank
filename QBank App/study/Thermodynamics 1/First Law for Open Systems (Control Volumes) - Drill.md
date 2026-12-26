---
type: drill-set
generated: drill_to_md
drill: thermo1-first-law-for-open-systems-control
area: Power and Industrial Plant Engineering (PIPE)
subject: Thermodynamics 1
semester: 2nd Year - 1st Semester
topic: "First Law for Open Systems (Control Volumes)"
companion: "[[First Law for Open Systems (Control Volumes) - Reviewer]]"
tags:
  - drill
---
# First Law for Open Systems (Control Volumes) - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[First Law for Open Systems (Control Volumes) - Reviewer]].

## Formulas from memory

> [!question]- OS1F1. Mass flow rate ($\dot{m}$) and volume flow rate ($\dot{\mathcal{V}}$) relations using density $\rho$, specific volume $v$, average velocity $V$, and area $A_c$
> $$\dot{\mathcal{V}} = V A_c, \qquad \dot{m} = \rho \dot{\mathcal{V}} = \frac{\dot{\mathcal{V}}}{v} = \rho V A_c = \frac{V A_c}{v}$$ Units: $\dot{\mathcal{V}}$ in $\text{m}^3/\text{s}$ ($\text{ft}^3/\text{s}$), $\dot{m}$ in $\text{kg/s}$ ($\text{lbm/s}$).

> [!question]- OS1F2. General control-volume mass balance, steady-flow continuity for a single stream, and the incompressible liquid special case
> $$\sum_{\text{in}} \dot{m} - \sum_{\text{out}} \dot{m} = \frac{dm_{\text{CV}}}{dt}$$ Steady single stream: $\rho_1 V_1 A_1 = \rho_2 V_2 A_2$ (or $V_1 A_1 / v_1 = V_2 A_2 / v_2$). Incompressible liquids only: $V_1 A_1 = V_2 A_2$.

> [!question]- OS1F3. Flow work ($W_{\text{flow}}, w_{\text{flow}}$), enthalpy ($h$), total flowing energy ($\theta$), and rate of energy transport by mass ($\dot{E}_{\text{mass}}$)
> $$w_{\text{flow}} = Pv = \frac{P}{\rho}, \qquad h = u + Pv, \qquad \theta = h + \frac{V^2}{2} + gz, \qquad \dot{E}_{\text{mass}} = \dot{m}\theta$$ Units: $w_{\text{flow}}, h, \theta$ in $\text{kJ/kg}$ ($\text{Btu/lbm}$); $\dot{E}_{\text{mass}}$ in $\text{kW}$ ($\text{Btu/s}$).

> [!question]- OS1F4. General multi-stream Steady-Flow Energy Equation (SFEE) in rate form
> $$\dot{Q} - \dot{W} = \sum_{\text{out}} \dot{m}\left(h + \frac{V^2}{2} + gz\right) - \sum_{\text{in}} \dot{m}\left(h + \frac{V^2}{2} + gz\right)$$ with $\dot{Q} = \dot{Q}_{\text{in}} - \dot{Q}_{\text{out}}$ and $\dot{W} = \dot{W}_{\text{out}} - \dot{W}_{\text{in}}$ in $\text{kW}$ ($\text{Btu/s}$).

> [!question]- OS1F5. Single-stream Steady-Flow Energy Equation in unit-mass form and the Philippine board-reviewer all-positive stream form
> Unit-mass SFEE: $$q - w = (h_2 - h_1) + \frac{V_2^2 - V_1^2}{2} + g(z_2 - z_1)$$ Board stream form: $$PE_1 + KE_1 + H_1 + Q = PE_2 + KE_2 + H_2 + W$$

> [!question]- OS1F6. SI and English unit conversion factors for kinetic energy ($V^2/2$) and potential energy ($gz$) into $\text{kJ/kg}$ and $\text{Btu/lbm}$
> SI: divide $V^2/2$ ($\text{m}^2/\text{s}^2$) and $gz$ by $1000$ ($1\text{ kJ/kg} = 1000\text{ m}^2/\text{s}^2$, $g = 9.81\text{ m/s}^2$). English: divide $V^2/2$ ($\text{ft}^2/\text{s}^2$) by $25{,}037$ ($= 32.174 \times 778.17$) and $(g/g_c)z$ by $778.17\text{ ft}\cdot\text{lbf/Btu}$.

> [!question]- OS1F7. Simplified SFEE for a nozzle or diffuser (including optional heat loss $q_{\text{out}}$) and constant-$c_p$ ideal-gas exit velocity / temperature shortcuts
> $$h_1 + \frac{V_1^2}{2} = h_2 + \frac{V_2^2}{2} + q_{\text{out}}$$ Ideal gas (adiabatic, constant $c_p$, SI): $V_2 = \sqrt{V_1^2 + 2000\,c_p(T_1 - T_2)}$ (nozzle) and $T_2 = T_1 + \dfrac{V_1^2 - V_2^2}{2000\,c_p}$ (diffuser).

> [!question]- OS1F8. Simplified SFEE for an adiabatic turbine and a cooled compressor (negligible $\Delta\text{ke}, \Delta\text{pe}$)
> Turbine: $$\dot{W}_{\text{turb,out}} = \dot{m}(h_1 - h_2)$$ Cooled compressor: $$\dot{W}_{\text{comp,in}} = \dot{m}(h_2 - h_1) + \dot{Q}_{\text{out}}$$ (with $1\text{ hp} = 0.7457\text{ kW}$).

> [!question]- OS1F9. Throttling valve energy balance and exit quality equation for a refrigeration expansion valve
> $$h_2 \cong h_1 \qquad (\text{isenthalpic})$$ For a throttled saturated or subcooled liquid flashing into two-phase mixture at $P_2$: $$x_2 = \frac{h_1 - h_{f2}}{h_{g2} - h_{f2}}$$

> [!question]- OS1F10. Mass and energy balances for an adiabatic mixing chamber and a full insulated heat exchanger
> Mixing chamber: $$\dot{m}_1 + \dot{m}_2 = \dot{m}_3, \qquad \dot{m}_1 h_1 + \dot{m}_2 h_2 = \dot{m}_3 h_3$$ Full heat exchanger ($\dot{Q}_{\text{CV}} = 0$): $$\dot{m}_A(h_{A2} - h_{A1}) = \dot{m}_B(h_{B1} - h_{B2})$$

> [!question]- OS1F11. Uniform-flow unsteady mass and energy balances for tank charging and discharging (negligible $\text{ke}, \text{pe}$)
> $$m_i - m_e = (m_2 - m_1)_{\text{CV}}$$ $$Q - W = \sum_{\text{out}} m_e h_e - \sum_{\text{in}} m_i h_i + (m_2 u_2 - m_1 u_1)_{\text{CV}}$$ with $h$ for crossing streams and $u$ for fluid stored inside the tank.

> [!question]- OS1F12. Adiabatic charging shortcut for an initially evacuated rigid tank (general fluid and constant-$c_p$ ideal gas)
> With $Q = 0$, $W = 0$, $m_1 = 0$, $m_e = 0$: $$u_2 = h_i$$ For an ideal gas with constant specific heats: $$c_v T_2 = c_p T_i \implies T_2 = k T_i$$


## Problems with fresh numbers

### OS1P1

A garden hose of inner diameter 2.5 cm attached to a nozzle of exit diameter 1.0 cm fills a 24-US-gal bucket with water ($\rho = 1000\text{ kg/m}^3 = 1\text{ kg/L}$, $1\text{ US gal} = 3.7854\text{ L}$) in 30 s.

> [!question]- Part 1. Find the volume flow rate $\dot{\mathcal{V}}$ in $\text{L/s}$ and mass flow rate $\dot{m}$ in $\text{kg/s}$.
> **Hint**
>
> $\dot{\mathcal{V}} = (\mathcal{V}/\Delta t)(3.7854\text{ L/gal})$ and $\dot{m} = \rho \dot{\mathcal{V}}$.
>
> **Work**
>
> $\dot{\mathcal{V}} = (24)(3.7854)/30 = 3.028\text{ L/s}$; $\dot{m} = (1\text{ kg/L})(3.028\text{ L/s}) = 3.028\text{ kg/s}$.
>
> **Answer:** $Vdot = 3.028$ L/s; $mdot = 3.028$ kg/s

> [!question]- Part 2. Find the average water velocity $V_e$ at the nozzle exit in $\text{m/s}$.
> **Hint**
>
> $A_e = \frac{\pi}{4}D_e^2$ (convert cm to m) and $V_e = (\dot{\mathcal{V}}/1000)/A_e$.
>
> **Work**
>
> $A_e = \frac{\pi}{4}(1.0/100)^2 = 0.000079\text{ m}^2$; $V_e = (3.028/1000)/0.000079 = 38.6\text{ m/s}$.
>
> **Answer:** $V_e = 38.56$ m/s

### OS1P2

An open cylindrical water tank of diameter 4.5 ft is initially filled to a height of 6.5 ft. A bottom drain hole of diameter 0.75 in is opened, producing a water jet at $V = \sqrt{2gh}$ ($g = 32.2\text{ ft/s}^2$).

> [!question]- Part 1. Find the time in minutes for the water level to drop from 6.5 ft to 2.0 ft.
> **Hint**
>
> Integrate the unsteady mass balance to get $t = \dfrac{\sqrt{h_0} - \sqrt{h_2}}{\sqrt{g/2}}\left(\dfrac{D_{\text{tank}}}{D_{\text{jet}}}\right)^2$, with diameters in the same unit.
>
> **Work**
>
> $t = \dfrac{\sqrt{ 6.5 } - \sqrt{ 2.0 }}{\sqrt{32.2/2}}\left(\dfrac{ 4.5 \times 12}{ 0.75 }\right)^2 = 1,466.8\text{ s} = 24.45\text{ min}$.
>
> **Answer:** $t = 24.45$ min

### OS1P3

Air ($R = 0.287\text{ kJ/(kg}\cdot\text{K)}$, constant $c_p = 1.005\text{ kJ/(kg}\cdot\text{K)}$) enters an adiabatic jet-engine diffuser at 25 ${}^\circ\text{C}$ and 110 kPa with velocity 230 m/s through an inlet area of 0.35 $\text{m}^2$, and exits at negligible velocity ($V_2 \approx 0$). Use $T(\text{K}) = T({}^\circ\text{C}) + 273$.

> [!question]- Part 1. Find the mass flow rate of air $\dot{m}$ in $\text{kg/s}$.
> **Hint**
>
> Find $v_1 = RT_1/P_1$ with $T_1$ in K, then $\dot{m} = V_1 A_1 / v_1$.
>
> **Work**
>
> $T_1 = 25 + 273 = 298\text{ K}$; $v_1 = (0.287)(298)/110 = 0.7775\text{ m}^3/\text{kg}$; $\dot{m} = (230)(0.35)/0.7775 = 103.5\text{ kg/s}$.
>
> **Answer:** $mdot = 103.5$ kg/s

> [!question]- Part 2. Find the exit air temperature $T_2$ in K.
> **Hint**
>
> From $h_2 = h_1 + V_1^2/2000$, use $T_2 = T_1 + V_1^2/(2000\,c_p)$.
>
> **Work**
>
> $T_2 = 298 + 230^2 / (2000 \times 1.005) = 324.3\text{ K}$.
>
> **Answer:** $T_2 = 324.3$ K

### OS1P4

An adiabatic steam turbine produces 11 MW of shaft power. Steam enters at $h_1 = 3350$ kJ/kg, $V_1 = 60$ m/s, $z_1 = 12$ m, and exits at $15\text{ kPa}$ ($h_f = 225.94\text{ kJ/kg}$, $h_{fg} = 2372.3\text{ kJ/kg}$) with quality $x_2 = 0.85$, $V_2 = 200$ m/s, and $z_2 = 6$ m.

> [!question]- Part 1. Find the enthalpy change $\Delta h = h_2 - h_1$ (include sign) and kinetic energy change $\Delta\text{ke}$ in $\text{kJ/kg}$.
> **Hint**
>
> $h_2 = h_f + x_2 h_{fg}$, $\Delta h = h_2 - h_1$, and $\Delta\text{ke} = (V_2^2 - V_1^2)/2000$.
>
> **Work**
>
> $h_2 = 225.94 + (0.85)(2372.3) = 2,242.39\text{ kJ/kg}$; $\Delta h = 2,242.39 - 3350 = -1,107.61\text{ kJ/kg}$; $\Delta\text{ke} = (200^2 - 60^2)/2000 = 18.20\text{ kJ/kg}$.
>
> **Answer:** $dh = -1,107.61$ kJ/kg; $dke = 18.20$ kJ/kg

> [!question]- Part 2. Find the specific work output $w_{\text{out}}$ in $\text{kJ/kg}$ and the required steam mass flow rate $\dot{m}$ in $\text{kg/s}$.
> **Hint**
>
> $w_{\text{out}} = -(\Delta h + \Delta\text{ke} + \Delta\text{pe})$ with $\Delta\text{pe} = 9.81(z_2 - z_1)/1000$, then $\dot{m} = \dot{W}_{\text{out}}/w_{\text{out}}$.
>
> **Work**
>
> $\Delta\text{pe} = 9.81(6 - 12)/1000 = -0.059\text{ kJ/kg}$; $w_{\text{out}} = -(-1,107.61 + 18.20 + -0.059) = 1,089.46\text{ kJ/kg}$; $\dot{m} = (11 \times 1000)/1,089.46 = 10.10\text{ kg/s}$.
>
> **Answer:** $w_out = 1,089.46$ kJ/kg; $mdot = 10.10$ kg/s

### OS1P5

Air flows steadily at 0.11 kg/s through a cooled compressor, entering with enthalpy $h_1 = 285$ kJ/kg and leaving with $h_2 = 405$ kJ/kg. Heat is lost to the surroundings at $q_{\text{out}} = 36$ kJ/kg. Neglect kinetic and potential energy changes.

> [!question]- Part 1. Find the required compressor power input $\dot{W}_{\text{in}}$ in $\text{kW}$ and in $\text{hp}$ ($1\text{ hp} = 0.7457\text{ kW}$).
> **Hint**
>
> From $\dot{W}_{\text{in}} + \dot{m}h_1 = \dot{Q}_{\text{out}} + \dot{m}h_2$, use $\dot{W}_{\text{in}} = \dot{m}[q_{\text{out}} + (h_2 - h_1)]$.
>
> **Work**
>
> $\dot{W}_{\text{in}} = (0.11)[36 + (405 - 285)] = 17.16\text{ kW}$; in hp: $17.16 / 0.7457 = 23.01\text{ hp}$.
>
> **Answer:** $Wdot_in = 17.16$ kW; $Wdot_hp = 23.01$ hp

### OS1P6

Saturated liquid refrigerant at $T_1 = 24{}^\circ\text{C}$ ($h_1 = 92$ kJ/kg) is throttled steadily through a capillary tube to a lower evaporator pressure where $T_{\text{sat},2} = -22{}^\circ\text{C}$, $h_{f2} = 26$ kJ/kg, and $h_{g2} = 244$ kJ/kg.

> [!question]- Part 1. Find the exit vapor quality $x_2$ (as a decimal) and the temperature change $\Delta T = T_2 - T_1$ in ${}^\circ\text{C}$ (include sign).
> **Hint**
>
> Throttling is isenthalpic ($h_2 = h_1$), so $x_2 = (h_1 - h_{f2})/(h_{g2} - h_{f2})$ and $\Delta T = T_2 - T_1$.
>
> **Work**
>
> $x_2 = (92 - 26)/(244 - 26) = 0.303$; $\Delta T = -22 - 24 = -46.0{}^\circ\text{C}$.
>
> **Answer:** $x_2 = 0.3028$; $dT = -46.00$ °C

### OS1P7

Refrigerant-134a enters an insulated water-cooled condenser at 11 kg/min with $h_3 = 295$ kJ/kg and leaves as subcooled liquid at $h_4 = 115$ kJ/kg. Cooling water enters at $h_1 = 55$ kJ/kg and leaves at $h_2 = 110$ kJ/kg.

> [!question]- Part 1. Find the required cooling-water mass flow rate $\dot{m}_w$ in $\text{kg/min}$.
> **Hint**
>
> Energy balance on the full insulated condenser: $\dot{m}_w(h_2 - h_1) = \dot{m}_R(h_3 - h_4)$.
>
> **Work**
>
> $\dot{m}_w = (11)(295 - 115)/(110 - 55) = 36.00\text{ kg/min}$.
>
> **Answer:** $mdot_w = 36.00$ kg/min

> [!question]- Part 2. Find the heat transfer rate from the refrigerant to the water in $\text{kW}$.
> **Hint**
>
> $\dot{Q} = \dot{m}_R(h_3 - h_4)$ in $\text{kJ/min}$; divide by $60$ to get $\text{kW}$.
>
> **Work**
>
> $\dot{Q} = (11)(295 - 115)/60 = 33.00\text{ kW}$.
>
> **Answer:** $Qdot = 33.00$ kW

### OS1P8

An insulated 9-$\text{m}^3$ rigid tank initially contains air ($R = 0.287\text{ kJ/(kg}\cdot\text{K)}$) at 650 kPa and 460 K. A valve is opened and air escapes until tank pressure drops to 200 kPa, while an internal electric resistance heater holds the air temperature constant at 460 K.

> [!question]- Part 1. Find the mass of air discharged $m_e$ in $\text{kg}$.
> **Hint**
>
> Compute $m_1 = P_1\mathcal{V}/(RT)$ and $m_2 = P_2\mathcal{V}/(RT)$, then $m_e = m_1 - m_2$.
>
> **Work**
>
> $m_1 = (650)(9)/(0.287 \times 460) = 44.31\text{ kg}$; $m_2 = (200)(9)/(0.287 \times 460) = 13.63\text{ kg}$; $m_e = 44.31 - 13.63 = 30.68\text{ kg}$.
>
> **Answer:** $m_e = 30.68$ kg

> [!question]- Part 2. Find the electrical energy supplied $W_{e,\text{in}}$ in $\text{kJ}$.
> **Hint**
>
> From $W_{e,\text{in}} - m_e h_e = m_2 u_2 - m_1 u_1$ with constant $T$ ($u_1 = u_2$, $h_e - u_1 = RT$), $W_{e,\text{in}} = m_e R T = (P_1 - P_2)\mathcal{V}$.
>
> **Work**
>
> $W_{e,\text{in}} = (30.68)(0.287)(460) = 4,050.0\text{ kJ}$.
>
> **Answer:** $W_e,in = 4,050.0$ kJ


## Terms

> [!question]- OS1T1. Control volume (open system)
> A selected region in space enclosed by a control surface across which both mass and energy (heat and work) can cross at inlets and outlets.

> [!question]- OS1T2. Mass flow rate ($\dot{m}$) vs. volume flow rate ($\dot{\mathcal{V}}$)
> Mass flow rate is the mass crossing a cross section per unit time ($\text{kg/s}$); volume flow rate is the volume crossing per unit time ($\text{m}^3/\text{s}$), written $\dot{\mathcal{V}}$ in thermodynamics to avoid confusion with heat transfer $Q$.

> [!question]- OS1T3. Average velocity ($V_{\text{avg}}$)
> The uniform speed across a cross-sectional area $A_c$ that produces the exact same volume flow rate as the actual non-uniform velocity profile ($V_{\text{avg}} = \frac{1}{A_c}\int_{A_c} V_n\,dA_c$).

> [!question]- OS1T4. Steady-flow process
> A process in which fluid flows steadily through a control volume so properties at any fixed point do not change with time ($dm_{\text{CV}}/dt = 0$, $dE_{\text{CV}}/dt = 0$, $W_b = 0$), even though properties may vary from point to point.

> [!question]- OS1T5. Flow work (flow energy, $w_{\text{flow}} = Pv$)
> The mechanical work required to push a unit mass of fluid into or out of a control volume against local pressure $P$. Stationary fluid inside a closed tank has zero flow work.

> [!question]- OS1T6. Total flowing energy ($\theta$)
> The total energy per unit mass carried by a fluid stream crossing a control surface, equal to enthalpy plus kinetic and potential energy: $\theta = h + V^2/2 + gz$.

> [!question]- OS1T7. Nozzle vs. diffuser
> A nozzle increases fluid velocity at the expense of pressure ($V_2 > V_1, P_2 < P_1$); a diffuser raises pressure by decelerating the stream ($V_2 < V_1, P_2 > P_1$). Both have $\dot{W} = 0$.

> [!question]- OS1T8. Turbine vs. compressor, pump, and fan
> A turbine extracts shaft work from an expanding stream ($\dot{W}_{\text{out}} > 0$); fans (low-$\Delta P$ gas), compressors (high-$\Delta P$ gas), and pumps (liquids) consume shaft work ($\dot{W}_{\text{in}} > 0$) to move or pressurize fluid.

> [!question]- OS1T9. Throttling valve
> A flow-restricting device (valve, porous plug, capillary tube, or orifice) that produces a sharp pressure drop with $\dot{W} = 0$ and $\dot{Q} \approx 0$, giving an isenthalpic ($h_2 \cong h_1$) and highly irreversible ($s_2 > s_1$) process.

> [!question]- OS1T10. Uniform-flow process
> An unsteady-flow idealization where fluid properties inside the control volume are spatially uniform at each instant (changing with time) and stream states at each inlet or exit remain constant across the port over $\Delta t$.


## Theory check

> [!question]- OS1C1. Air enters a steady-flow compressor at $100\text{ kPa}$ and $2.4\text{ m}^3/\text{s}$ and exits at $800\text{ kPa}$. Is the exit volume flow rate still $2.4\text{ m}^3/\text{s}$?
> No. Steady flow conserves mass flow rate ($\dot{m}_1 = \dot{m}_2$), not volume flow rate. Compression increases air density sharply ($\rho_2 \gg \rho_1$), so $\dot{\mathcal{V}}_2 = \dot{m}/\rho_2$ is much smaller than $2.4\text{ m}^3/\text{s}$.

> [!question]- OS1C2. Why does the steady-flow energy equation use enthalpy $h = u + Pv$ for entering and leaving streams instead of internal energy $u$?
> Every kilogram crossing a control surface requires flow work $Pv$ to push it across the boundary. Grouping internal energy $u$ with flow work $Pv$ into $h = u + Pv$ leaves $\dot{W}$ to represent shaft and electrical work only.

> [!question]- OS1C3. When a nozzle accelerates steam adiabatically from $50\text{ m/s}$ to $550\text{ m/s}$, does the steam temperature rise or fall, and by how much does enthalpy change?
> Temperature falls. With $\dot{Q} \approx 0$ and $\dot{W} = 0$, $h_2 - h_1 = -(V_2^2 - V_1^2)/2000 = -(550^2 - 50^2)/2000 = -150\text{ kJ/kg}$, converting thermal enthalpy into kinetic energy.

> [!question]- OS1C4. How does the cross-sectional area of a nozzle and a diffuser behave in subsonic flow vs. supersonic flow?
> In subsonic flow, a nozzle converges and a diffuser diverges. In supersonic flow, the geometry reverses: a nozzle diverges and a diffuser converges.

> [!question]- OS1C5. Air (ideal gas) at $300\text{ K}$ is throttled from $1\text{ MPa}$ to $100\text{ kPa}$. What happens to its temperature and its entropy?
> Temperature stays constant ($T_2 = T_1 = 300\text{ K}$) because throttling is isenthalpic ($h_2 = h_1$) and ideal-gas enthalpy depends only on $T$. Entropy increases ($s_2 > s_1$) because throttling is highly irreversible.

> [!question]- OS1C6. Why is $\dot{Q}_{\text{CV}} = 0$ in the energy balance of an entire insulated shell-and-tube condenser even though heat moves rapidly from refrigerant to water?
> Heat transfer is defined only across the chosen control surface. Enclosing the entire insulated shell makes the stream-to-stream heat transfer internal, so $\dot{Q}_{\text{CV}} = 0$; enclosing only one stream places the tube wall on the boundary, where $\dot{Q} \neq 0$.

> [!question]- OS1C7. An initially evacuated insulated rigid tank is charged slowly with an ideal gas ($k = 1.4$) from a $300\text{ K}$ supply line until pressures equalize. Why does the final tank temperature rise to $420\text{ K}$?
> Supply-line fluid enters carrying flow work plus internal energy ($h_i = u_i + P_i v_i$), which converts entirely into internal energy ($u_2 = h_i$) once the gas comes to rest in the tank, giving $T_2 = k T_i = 1.4(300\text{ K}) = 420\text{ K}$.

> [!question]- OS1C8. If a steam turbine accelerates exhaust steam from $40\text{ m/s}$ at the inlet to $200\text{ m/s}$ at the exit, does neglecting $\Delta\text{ke}$ overestimate or underestimate specific work output, and by how much?
> It overestimates $w_{\text{out}}$ by $\Delta\text{ke} = (200^2 - 40^2)/2000 = 19.2\text{ kJ/kg}$, because $w_{\text{out}} = (h_1 - h_2) - \Delta\text{ke}$: part of the enthalpy drop accelerates the exhaust steam instead of turning the shaft.
