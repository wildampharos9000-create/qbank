---
type: concept-notes
area: Power Plant Engineering
topic: Steam Power Plant
subtopic:
  - Energy conversion chain
  - Plant concepts
status: reviewing
board-subject: PIPE
subject: Power Plant Engineering
semester: 4th Year - 1st Semester
---

# **CONCEPTS**

$$\text{Fuel} + \text{Air} \xrightarrow{\text{combustion}} \text{Heat} \xrightarrow{\text{boiler}} \text{High-pressure steam} \xrightarrow{\text{turbine}} \text{Rotational work} \xrightarrow{\text{generator}} \text{Electricity}$$

## **The plant as four circuits**

**Coal and Ash circuit**
- **Flow Path (Coal):** Coal delivery → Coal bunker/storage → Coal feeders → Pulverizing mills (grinds coal to fine powder for better combustion) → Boiler furnace.
- **Flow Path (Ash):** Bottom ash falls to the ash hopper below the furnace → Fly ash is caught by electrostatic precipitators (ESPs) → Ash handling system → Ash disposal/storage.

**Draft circuit**
- **Flow Path (Air):** Atmosphere → Forced Draught (FD) Fan → Air Preheater (APH) → Furnace.
- **Flow Path (Gas):** Furnace combustion → Passes over superheaters, economizer, and APH (exchanging heat) → Induced Draught (ID) Fan → Chimney (Stack) → Atmosphere.

**Feedwater and Steam circuit**
- **Flow Path (Feedwater):** Condenser hotwell → Condensate extraction pump → Low-pressure heaters → Deaerator → Boiler Feed Pump (BFP) → High-pressure heaters → Economizer → Boiler Drum.
- **Flow Path (Steam):** Boiler → Superheater → High-Pressure/Low-Pressure Steam Turbines → Exhaust to Condenser.

**Cooling tower circuit**
- **Flow Path:** Cooling Water Pump → Condenser tubes (absorbs heat from steam) → Cooling Tower or natural heat sink (river/lake/ocean) → Returns to pump.


## **The Boiler**

**Fire-tube boiler** 
- Hot gases inside the tubes, water surrounding on the outside
- for lower pressure applications

**Water-tube boiler**
- water inside the tubes, hot gases on the outside
- standard for all modern, high pressure utility power plants

**Subcritical**
- below critical pressure operations

**Supercritical**
- above critical pressure operations, outside the dome on a T-s diagram
- Heat added at continuously rising temperature



## **Steam prime mover**

### Steam engine
- uses reciprocating motion
- piston, cylinder, crankshaft
- A heat engine supplied by steam which presses the piston on one side and followed on the other side that causes to move the cylinder in reciprocating motion which converted into a mechanical power or shaft power
- converts heat energy into mechanical energy based on the first law of thermodynamics
- steam from the boiler enters the cylinder and acts on the piston causing it to move into a reciprocating motion

**Single Acting engine**
- work is done on only one side of the piston
- one working stroke per revolution
	- one power stroke per revolution of the crankshaft

**Double Acting engine**
- work is done on both sides of the piston 
- two working strokes per revolution

**Related instruments**
- Planimeter - used to measure the area of the P-V diagram
- Dynamometer - used to measure the torque
- Tachometer - used to measure the speed of the engine

### Steam turbine
- a prime mover for the conversion of heat energy of steam into work on a revolving shaft
- steam coming from the nozzles strikes the rotating blades fitted on a disc mounted on a shaft
- uses rotary motion
	- Impulse turbine
	- Reaction turbine

#### Steam nozzles
- a duct of smoothly varying cross-sectional area that converts the thermal energy (enthalpy) of steam into kinetic energy
- restricts pressure to exponentially increase velocity
- it is placed immediately before turbine blades to create high velocity jets of steam to spin the rotor
- a nozzle does no work and exchanges no heat with the surrounding

**Convergent nozzle**
- area decreases continuously from entrance to exit
- used for smaller pressure drops
- can only accelerate flow up to the local speed of sound, reached exactly at its exit or the narrowest section

**Divergent nozzle**
- area increases continuously

**Convergent-Divergent (De Laval) nozzle**
- area decreases to a throat, then increases
- used to accelerate steam to supersonic velocities

**Willan's Law**
- used for steam consumption
- when the power is varied by throttling only, the mass of steam used by the engine varies proportionally as the indicated power
	- it says the steam consumption against load is a straight line, not through the origin
		- meaning there is still consumption at zero load


## **Generator**
- turbine-generator shaft speed is fixed the moment grid frequency and pole count are chosen
- $$N = \frac{120f}{p}$$ where $N$ is speed in rpm, $f$ is grid frequency in Hz, and $p$ is the number of poles.


## **Condenser**

**Surface condenser**
- steam and cooling water does not mix
- steam condenses outside of the cold water tubes
- standard in modern power plants

**Jet condenser**
- steam and cooling water are sprayed together and mixed directly
- rarely used nowadays 
	- due to water purity issues
	- the condensate diluted with raw cooling water is unsuitable for the high-pressure boiler

**Condenser efficiency**
- performance metric
- cooling water temperature divided by the maximum possible rise $$\eta_{cond} = \frac{T_{cw,out} - T_{cw,in}}{T_{sat} - T_{cw,in}}$$


## **Cooling tower**

**Natural draft**
- tall hyperbolic concrete shell relying on chimney effect of hot moist air rising and pulling cool down at the base
- high capital cost but zero fan-power cost

**Mechanical draft**
- forced at the base, induced at the top
- moves air through the water
- lower capital costs but draws auxiliary power

**Range**
- how much the water was cooled by the tower
- $$\text{Range} = T_{hot} - T_{cold}$$

**Approach**
- measures how close the tower got to the theoretical limit
- $$\qquad \text{Approach} = T_{cold} - T_{WB}$$


## **Boiler feed pump**
- almost exclusively multi stage centrifugal pumps
- either motor driven or driven by their own dedicated smaller steam turbines
	- the choice is just a thermodynamic optimization
		- a turbine driven pump is powered by a low-pressure extraction off the main steam turbine which is thermodynamically cheaper than drawing power from the generator which already lost energy through every step it went before


## **Draft system**

### Natural draft
- provided by the chimney or stack, relying on the density difference between hot inside gas and cold outside air

### Mechanical draft
- most boilers nowadays depend on mechanical draft equipment rather than natural draft because it is much more economical 

**Induced draft**
- uses an ID fan to remove flue gases from the furnace and force exhaust up the stack
- almost all ID furnaces operate with a slightly negative pressure
- centrifugal (radial or forward-curved) or axial fans
- built to handle hot, dirty, corrosive exhaust gases

**Forced draft**
- forces air into the furnace by means of an FD fan and ductwork
- usually centrifugal, backward-curved blades for high efficiency
- located before the boiler, pushes clean cold ambient air into the furnace
- puts the system under positive pressure

**Balanced draft**
- common with large boilers
- uses both FD and ID
- the ID fan works in conjunction with the FD fan, allowing the furnace pressure to be maintained slightly below atmospheric
- modern standard for large plants
- tuned to hold pressure just slightly below atmospheric (-1 to -5 mm of water)
	- the target negative furnace pressure is a safety margin so that combustion gases such as carbon monoxide cannot go out
		- the trade off is the minor amount of infiltration air that contribute to boiler losses
- the circulation of air caused by the difference in pressure is known as draft

**Chimneys**
- a gas passage normally made of bricks and concrete used to expel gases to the atmosphere
- stack is what you call a steel chimney
- it disposes exhaust gases at a suitable height so that no pollution will occur in the vicinity
- it produces the necessary draft required for the flow of the gases


## **Economizer and Air preheater**
- these two sit in series along the flue gas path, in a fixed order
	- economizer is always closer to the furnace, it heats the feedwater
	- air preheater is further downstream, recovers what heat remains to warm the incoming combustion air
		- there's a limit on how far the heat recovery is pushed, it is the acid dew point of the flue gas
			- if the coldest surface of a heat exchanger--the cold end of the air preheater since it is the last and coolest surface in the gas path--falls below 120 to 150 centigrade, sulfuric acid condenses out of the flue gas and corrodes the metal
				- the corrosion risk is the reason stack temperatures are not driven down to ambient

### Economizer
- intercepts with the exiting flue gas to preheat incoming boiler feedwater to reduce the sensible heat the furnace must supply
- roughly 1% overall boiler efficiency gain for every 6 °C rise in feedwater temperature

**Bare tube**
- plain steel tubes
	- used with dirty fuels like coal since plain tubes resist ash clogging and clean easily with sootblowers

**Finned tube**
- extended metallic fins for much greater surface area
- used mainly with clean fuels like natural gas

### Air preheater
- recovers the final residual heat after the economizer
- preheats the oncoming air before it reaches the combustion chamber
- it accelerates combustion, dries wet pulverized coal, and significantly boosts overall efficiency by reducing stack loss

**Recuperative**
- tubular
- hot exhaust gases inside tubes, cold combustion air outside

**Rotary**
- large, slowly rotating corrugated metal wheel
- half sitting in the hot gas stream to absorb heat, rotating into the cold air stream to release
- highly compact and efficient


## **Deaerator**
- acts as an open feedwater heater
- it mixes extracted turbine steam directly with condensate
- follows the mechanism of Henry's law
	- the solubility of a dissolved gas in a liquid falls as temperature rises and reaches zero exactly at the liquid's boiling point
		- when the deaerator heats the water to exactly its $T_{sat}$ at deaerator pressure, dissolved oxygen and carbon dioxide can go out through a small vent at the top of the vessel
- it has dual purpose
	- to provide a stage of regenerative thermodynamic heating
	- to prevent pitting corrosion at the boiler tubes

**Spray type**
- feedwater is atomized into a steam environment

**Tray type**
- feedwater cascades down a series of staggered trays breaking into thin film while steam flows upward


# **COMPUTATIONS**

## **Steam Nozzles**

**Velocity of steam at nozzle exit**
- $$h_1 + \frac{V_1^2}{2} = h_2 + \frac{V_2^2}{2} \qquad\Longrightarrow\qquad V_2 = \sqrt{2000(h_1-h_2) + V_1^2}$$where $h_1,h_2$ are enthalpies in kJ/kg and $V$ is in m/s. If entrance velocity $V_1$ is negligible, this simplifies to $V_2 = 44.72\sqrt{\Delta h}$.
- this formula is based on the steady flow energy equation
	- no work, no heat transfer, and no elevation change (for horizontal nozzle)
	- enthalpy and kinetic energy is conserved from inlet to outlet

**Nozzle efficiency**
- $$\eta_n = \frac{\text{Actual Enthalpy Drop}}{\text{Isentropic Enthalpy Drop}} = \frac{h_1-h_2{}'}{h_1-h_2}$$

**Mass flow rate at the nozzle**
 - $$\dot{m} = \frac{A\cdot V}{v}$$where $A$ is cross-sectional area, $V$ is velocity, and $v$ is specific volume.


## **Steam Engine**

### Volume displacement
- the volume swept by the piston per unit time (per s or per min)

**Piston neglected**
$$V_D = \frac{k\pi D^2 LNn_c}{4}$$

**Piston considered**
$$V_D = \left[\frac{\pi D^2}{4} + (k -1)\frac{\pi (D^2 - d^2)}{4}\right]LNn_c$$
- where:
	- $k$ = Acting factor:
		$k = 1$ for a **Single-Acting** engine (work is done on one face only).
		$k = 2$ for a **Double-Acting** engine (work is done on both faces).
	- **$D$** = Cylinder bore/diameter ($\text{m}$)
	- **$d$** = Piston rod diameter ($\text{m}$) — _used only when $k=2$_
	- **$L$** = Stroke length ($\text{m}$)
	- **$N$** = Engine speed in RPM or cycles per unit time
	- **$n_c$** = Number of cylinders

**Single acting (always exclude piston)** $$V_D = \frac{k\pi D^2 LNn_c}{4} = \frac{(1)\pi D^2 LNn_c}{4} = \frac{\pi D^2 LNn_c}{4}$$

**Double acting**
- if piston rod is neglected $$V_D = \frac{k\pi D^2 LNn_c}{4} = \frac{(2)\pi D^2 LNn_c}{4} = \frac{\pi D^2 LNn_c}{2}$$
- if piston rod is considered: $$V_D = \left[\frac{\pi D^2}{4} + (k -1)\frac{\pi (D^2 - d^2)}{4}\right]LNn_c$$$$V_D = \left[\frac{\pi D^2}{4} + [(2) -1]\frac{\pi (D^2 - d^2)}{4}\right]LNn_c$$$$V_D = \left[\frac{\pi D^2}{4} + (1)\frac{\pi (D^2 - d^2)}{4}\right]LNn_c$$$$V_D = \left[\frac{\pi D^2}{4} + \frac{\pi (D^2 - d^2)}{4}\right]LNn_c$$$$V_D = \left[\frac{D^2}{2} - \frac{d^2}{4}\right]\pi LNn_c$$

### Power and friction

**Indicated power ($P_{ind}$)**
- P-V power
- it is the power developed inside the cylinder
- the actual pressure-volume work the steam does on the piston
	- traced by the planimeter and integrated into a mean effective pressure
- $$P_{ind} = P_{mi}\cdot V_D$$ where $P_{mi}$ = mean indicated pressure.

**Break power $(P_b)$**
- useful power available at the shaft
- what the engine actually delivers out
	- measured externally by a dynamometer
- $$P_b = P_{mb}\cdot V_D \qquad \text{or} \qquad P_b = \frac{2\pi TN}{60}$$ where $P_{mb}$ = brake mean effective pressure, $T$ = torque in kN·m.

**Friction power ($P_f$)**
- the mechanical losses inside the engine itself
	- piston ring friction, bearing friction, and so on
- $$P_f = P_{ind} - P_b$$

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
$$P_{ta} = \dot m_s(h_1-h_2)\,e_t$$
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
