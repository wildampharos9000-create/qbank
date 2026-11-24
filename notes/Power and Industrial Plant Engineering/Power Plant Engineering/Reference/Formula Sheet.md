---
type: formula-sheet
area: Power Plant Engineering
topic: Formula Sheet
subtopic:
  - Steam nozzles
status: reference
board-subject: PIPE
subject: Power Plant Engineering
semester: 4th Year - 1st Semester
---

 **COMPUTATIONS**

## **Steam Nozzles**
- **Velocity of steam at nozzle exit** $h_1 + \frac{V_1^2}{2} = h_2 + \frac{V_2^2}{2} \qquad\Longrightarrow\qquad V_2 = \sqrt{2000(h_1-h_2) + V_1^2}$ where $h_1,h_2$ are enthalpies in kJ/kg and $V$ is in m/s. If entrance velocity $V_1$ is negligible, this simplifies to $V_2 = 44.72\sqrt{\Delta h}$.
- **Nozzle efficiency** $\eta_n = \frac{\text{Actual Enthalpy Drop}}{\text{Isentropic Enthalpy Drop}} = \frac{h_1-h_2{}'}{h_1-h_2}$
- **Mass flow rate at the nozzle** $\dot{m} = \frac{A\cdot V}{v}$ where $A$ is cross-sectional area, $V$ is velocity, and $v$ is specific volume.


## **Steam Engine**
### Volume displacement
**Piston neglected** $V_D = \frac{k\pi D^2 LNn_c}{4}$
**Piston considered** $V_D = \left[\frac{\pi D^2}{4} + (k -1)\frac{\pi (D^2 - d^2)}{4}\right]LNn_c$
- where:
	- $k$ = Acting factor:
		$k = 1$ for a **Single-Acting** engine (work is done on one face only).
		$k = 2$ for a **Double-Acting** engine (work is done on both faces).
	- **$D$** = Cylinder bore/diameter ($\text{m}$)
	- **$d$** = Piston rod diameter ($\text{m}$) — _used only when $k=2$_
	- **$L$** = Stroke length ($\text{m}$)
	- **$N$** = Engine speed in RPM or cycles per unit time
	- **$n_c$** = Number of cylinders
**Single acting (always exclude piston)** $V_D = \frac{k\pi D^2 LNn_c}{4} = \frac{(1)\pi D^2 LNn_c}{4} = \frac{\pi D^2 LNn_c}{4}$
**Double acting** if piston rod is neglected $V_D = \frac{k\pi D^2 LNn_c}{4} = \frac{(2)\pi D^2 LNn_c}{4} = \frac{\pi D^2 LNn_c}{2}$ , if piston rod is considered: $V_D = \left[\frac{D^2}{2} - \frac{d^2}{4}\right]\pi LNn_c$

### Power and friction
**Indicated power ($P_{ind}$)** $P_{ind} = P_{mi}\cdot V_D$$ where $P_{mi}$ = mean indicated pressure.
**Break power $(P_b)$** $P_b = P_{mb}\cdot V_D \qquad \text{or} \qquad P_b = \frac{2\pi TN}{60}$ where $P_{mb}$ = brake mean effective pressure, $T$ = torque in kN·m.
**Friction power ($P_f$)** $P_f = P_{ind} - P_b$

### Efficiencies

**Mechanical efficiency**
- $$e_m = \frac{P_b}{P_{ind}} = \frac{BHP}{IHP} = \frac{BMEP}{IMEP}$$

**Indicated and brake thermal efficiency**
- $$e_{ti} = \frac{P_{ind}}{\dot m_s(h_1-h_{f2})} \qquad\text{and}\qquad e_{tb} = \frac{P_b}{\dot m_s(h_1-h_{f2})}$$

**Indicated and brake engine efficiency**
- $$e_{ei} = \frac{P_{ind}}{\dot m_s(h_1-h_2)} \qquad\text{and}\qquad e_{eb} = \frac{P_b}{\dot m_s(h_1-h_2)}$$

**Equivalent rankine cycle efficiency**
- $$e_{rc} = \frac{h_1-h_2}{h_1-h_{f2}}$$

**Resulting consequences**
- $e_{tb} = e_{eb} \times e_{rc}$
- $e_{ti} = e_{ei}\times e_{rc}$


## **Steam turbine**

### Turbine performance

**Ideal turbine work**
- $$W_{ti} = \dot m_s(h_1-h_2)$$

**Actual turbine work**
- $$W_{ta} = \dot m_s(h_1-h_{2a}) \qquad \text{— if the actual exit state } h_{2a}\text{ is known directly}$$
- $$W_{ta} = \dot m_s(h_1-h_2)\,e_s \qquad \text{— if only a stage (isentropic) efficiency } e_s\text{ is given, applied to the ideal drop}$$$$e_s = \text{stage efficiency}$$

**Turbine power output**
$$P_t = \dot m_s(h_1-h_2)\,e_t$$
$$e_t = \text{turbine isentropic efficiency}$$

**Electrical or generator efficiency**
- $$e_{gen} = \frac{\text{Generator Output}}{\text{Turbine Output}}$$

**Combined or overall thermal efficiency**
- $$e_{tc} = \frac{\text{Generator Output}}{\dot m_s(h_1-h_{f2})} = \frac{(h_1-h_2)\,e_t\,e_{gen}}{h_1-h_{f2}}$$


## Steam Condensers

**Heat Balance in the condenser**
- the heat absorbed by the cooling water equals the heat rejected by the steam
- based on the3 SFEE
- $$M_w C_{pw}(t_2-t_1) = \dot m_s(h_s-h_f)$$

**Vacuum efficiency**
- $$e_v = \frac{P_{vac,actual}}{P_{vac,max}} = \frac{P_{atm}-P_{total}}{P_{atm}-P_{sat}}$$where $P_{atm}$ = atmospheric pressure, $P_{sat}$ = saturation pressure at given temperature inside condenser, $P_{total}$ = total condenser pressure.

### Condenser tubes sizing

**Log-mean temperature difference**
- $$\theta_1 = T_{sat}-t_{in}, \qquad \theta_2 = T_{sat}-t_{out}, \qquad \text{LMTD} = \frac{\theta_1-\theta_2}{\ln(\theta_1/\theta_2)}$$

**Required heat transfer area**
- $$A = \frac{Q_c}{U \times \text{LMTD}}$$where $Q_c$ is the total heat rejected and $U$ is the overall heat-transfer coefficient.

**Heat transfer coefficient**
- $$\frac{1}{U_{clean}} = \frac{1}{h_i} + \frac{x_{wall}}{k_{wall}} + \frac{1}{h_o}$$where $h_i$ and $h_o$ are the inside and outside film coefficients, $x_{wall}$ is the tube wall thickness, and $k_{wall}$ is the tube material's thermal conductivity
- real condenser accumulates scale and biological fouling on its surfaces over time, degrading heat transfer below this clean-tube value
	- where a problem gives a fouling allowance as a fractional coefficient reduction, apply it directly to get the effective design coefficient, $$U_{effective} = U_{clean}\times(1-\text{fouling fraction})$$

**Tube count and length from the water side**
- Once $A$ is known, sizing the tube bundle uses the water's volumetric flow rate, the chosen (or given) tube-side velocity, and the tube's actual flow geometry: $$\text{tube ID} = \text{OD} - 2\times(\text{wall thickness})$$
$$a_t = \frac{\pi}{4}(\text{ID})^2 \qquad\text{(flow area of one tube)}$$
$$N = \frac{\dot V_w}{a_t \times v_{water}} \qquad\text{(number of tubes, per pass, for the chosen velocity } v_{water})$$
$$A = N \times \pi \times \text{OD} \times L \qquad\Longrightarrow\qquad L = \frac{A}{N\times \pi\times \text{OD}}$$
- For a multi-pass condenser, the water crosses the same physical tube count once per pass, so the tube count found from the velocity relation above is the count *per pass*; the *total* number of physical tubes in the bundle is that number multiplied by the number of passes.


## **Boiler feed pump**

**Pump work**
 - $$W_P = m(h_2-h_1) \qquad\text{or}\qquad W_P = m\,v_1(P_2-P_1)$$where $v_1$ = specific volume, $P_1$ = entrance pressure, $P_2$ = exit pressure.

**Power input of the pump
- $$W_{P,in} = \frac{\text{Pump Work}}{\text{Pump Efficiency}} = \frac{m(h_2-h_1)}{e_p}$$


## **Draught system**

### Draft fan and draft power

**Theoretical natural draft**
- $$ Z_w = 353\,H\left(\frac {1}{T_a}-\frac {1}{T_g}\right)$$ where T is in Kelvin

**Fan power**
- $$P_{fan} = \frac{Q\cdot \Delta P_{draft}}{\eta_{fan}}$$

### Chimney sizing

**Density of air**
- $$\ \rho_a = \frac{P}{R_a T_a}$$

**Density of flue gas**
- $$\ \rho_g = \frac{P}{R_g T_g}$$

**Draft head**
- $$h_w=(\rho_a-\rho_g)H$$where $H$ = height of the chimney

**Volume flow rate of flue gas**
- $$Q_g=\frac{\dot{m_g}R_g T_g}{P}$$

**Theoretical velocity of flue gas**
 - $$\ V_t = \sqrt{2g\left(\frac{h_w}{\rho_g}\right)}$$

**Actual velocity of the flue gas**
- $$\ V_a = (0.30\text{ to }0.50)\times V_t$$ actual velocity runs 30 to 50 % of the theoretical velocity.

**Chimney diameter**
- $$\ Q_g = \text{Area}\times V_a = \left(\dfrac{\pi D^2}{4}\right)V_a \ \Longrightarrow\ D = \sqrt{\dfrac{4Q_g}{\pi V_a}}$$ (for a tapering chimney, use the smallest diameter, at the top)
