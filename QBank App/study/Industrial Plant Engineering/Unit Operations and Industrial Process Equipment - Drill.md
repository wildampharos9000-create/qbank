---
type: drill-set
generated: drill_to_md
drill: ipe-unit-operations
area: Power and Industrial Plant Engineering (PIPE)
subject: Industrial Plant Engineering
semester: 4th Year - 2nd Semester
topic: "PIPE ROADMAP 11.7 Unit Operations and Industrial Process Equipment"
companion: "[[Unit Operations and Industrial Process Equipment]]"
tags:
  - drill
---
# Unit Operations and Industrial Process Equipment - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Unit Operations and Industrial Process Equipment]].

## Formulas from memory

> [!question]- UOF1. Bone-dry solid mass from wet-basis moisture fraction $X_w$ and from dry-basis regain $X_d$
> $B_{dw} = m_{\text{gross}}(1 - X_w) = \dfrac{m_{\text{gross}}}{1 + X_d}$

> [!question]- UOF2. Convert between wet-basis moisture content $X_w$ and dry-basis regain $X_d$
> $X_w = \dfrac{X_d}{1 + X_d}$, $X_d = \dfrac{X_w}{1 - X_w}$

> [!question]- UOF3. Continuous dryer moisture balance and heater heat supplied
> $\dot{m}_w = \dot{m}_4 - \dot{m}_5 = \dot{m}_a(W_3 - W_2)$; $\dot{Q}_h = \dot{m}_a(h_2 - h_1)$

> [!question]- UOF4. Humidity ratio and moist-air specific volume per kg of dry air
> $W = 0.622\,\dfrac{P_v}{P_t - P_v}$; $v = \dfrac{R_a T}{P_t - P_v}$ with $R_a = 0.287\text{ kJ/(kg}\cdot\text{K)}$

> [!question]- UOF5. Bond's comminution power equation (with $F, P$ in $\mu$m and $\dot{m}$ in t/h)
> $P_{\text{cr}} = 10\,\dot{m}\,W_i\left(\dfrac{1}{\sqrt{P}} - \dfrac{1}{\sqrt{F}}\right)$ in kW ($0.3162$ if $F, P$ in mm)

> [!question]- UOF6. Kick's law and Rittinger's law for specific comminution energy
> Kick ($n=1$): $E = K_K\ln(F/P)$; Rittinger ($n=2$): $E = K_R\left(\dfrac{1}{P} - \dfrac{1}{F}\right)$

> [!question]- UOF7. Tumbling ball mill critical speed $N_c$ (rpm) with mill diameter $D$ and ball diameter $d$ in meters
> $N_c = \dfrac{60}{2\pi}\sqrt{\dfrac{2g}{D - d}} \approx \dfrac{42.3}{\sqrt{D - d}}\text{ rpm}$; run at $65\%\text{ to }80\%$ of $N_c$

> [!question]- UOF8. Lapple cyclone $50\%$ cut diameter $d_{50}$
> $d_{50} = \sqrt{\dfrac{9\,\mu_g\,W}{2\pi\,N_e\,V_i\,(\rho_p - \rho_g)}}$

> [!question]- UOF9. Stokes' terminal settling velocity ($Re_p < 1$) and centrifuge relative centrifugal force ($RCF$)
> $v_t = \dfrac{g(\\rho_p - \rho)d_p^2}{18\mu}$; $RCF = \dfrac{\omega^2 r}{g} \approx 1.118 \times 10^{-3}\,r\,N^2$

> [!question]- UOF10. Souders-Brown maximum vapor velocity in a vertical flash drum
> $v_{\max} = K_{\text{SB}}\sqrt{\dfrac{\rho_L - \rho_V}{\rho_V}}$

> [!question]- UOF11. Impeller Reynolds number and turbulent agitator shaft power
> $Re_i = \dfrac{\rho N D_a^2}{\mu}$; $P = N_P\,\rho\,N^3\,D_a^5$ ($N$ in rev/s)

> [!question]- UOF12. Evaporator solute balance and steam economy
> $F x_F = L x_L$, $V = F - L$; $E = \dfrac{\sum V_i}{S}$


## Problems with fresh numbers

### UOP1

A mineral processing plant crushes 30 t/h of ore (Bond Work Index $W_i = 12.74$ kWh/t) from an 80% passing feed size of 75 mm to an 80% passing product size of 12 mm. Downstream, a ball mill of inside diameter 2.8 m uses 0.1 m grinding balls.

> [!question]- Part 1. Find the theoretical Bond crushing power in kW.
> **Hint**
>
> $P_{\text{cr}} = 10\,\dot{m}\,W_i(1/\sqrt{P} - 1/\sqrt{F})$ with $F, P$ in $\mu$m.
>
> **Work**
>
> $P_{\text{cr}} = 10(30)(12.74)(1/\sqrt{12000} - 1/\sqrt{75000}) = 20.93$ kW
>
> **Answer:** $P_cr = 20.93$ kW

> [!question]- Part 2. Find the ball mill critical speed in rpm.
> **Hint**
>
> $N_c = (60/2\pi)\sqrt{2g/(D-d)}$
>
> **Work**
>
> $N_c = 25.74$ rpm
>
> **Answer:** $N_c = 25.74$ rpm

> [!question]- Part 3. Find the operating speed at 75% of critical speed in rpm.
> **Hint**
>
> $N_{\text{op}} = 0.75\,N_c$
>
> **Work**
>
> $N_{\text{op}} = 0.75(25.74) = 19.31$ rpm
>
> **Answer:** $N_op = 19.31$ rpm

### UOP2

A Stairmand cyclone of diameter $D_c = 1$ m (inlet width $W = D_c/4$, $N_e = 4.5$ effective turns) treats hot flue gas ($\mu_g = 2.38 \times 10^{-5}$ Pa*s, $\rho_g = 0.835$ kg/m³) at inlet velocity $V_i = 15$ m/s. Fly-ash particle density is 2600 kg/m³.

> [!question]- Part 1. Find the Lapple 50% cut diameter $d_{50}$ in micrometers ($\mu$m).
> **Hint**
>
> $d_{50} = \sqrt{9\mu_g W / [2\pi N_e V_i (\rho_p - \rho_g)]}$
>
> **Work**
>
> $W = 0.250$ m; $d_{50} = 6.97$ $\mu$m
>
> **Answer:** $d_50 = 6.970$ um

> [!question]- Part 2. Find the Stokes terminal settling velocity in still gas for a 25 $\mu$m particle in m/s.
> **Hint**
>
> $v_t = g(\rho_p - \rho_g)d_p^2 / (18\mu_g)$
>
> **Work**
>
> $v_t = 0.0372$ m/s ($Re_p = 0.0326 < 1$)
>
> **Answer:** $v_t = 0.03720$ m/s

### UOP3

A baffled cylindrical tank contains liquid of density 1100 kg/m³ and viscosity $0.001$ Pa*s agitated by an impeller of diameter $D_a = 0.5$ m turning at 120 rpm with turbulent power number $N_P = 1.4$.

> [!question]- Part 1. Find the impeller Reynolds number $Re_i$.
> **Hint**
>
> $Re_i = \rho N D_a^2 / \mu$ with $N$ in rev/s.
>
> **Work**
>
> $N = 2.000$ rev/s; $Re_i = 550,000$
>
> **Answer:** $Re_i = 550,000$

> [!question]- Part 2. Find the shaft power required in kW.
> **Hint**
>
> $P = N_P\,\rho\,N^3\,D_a^5$
>
> **Work**
>
> $P = 0.39$ kW
>
> **Answer:** $P = 0.3850$ kW

### UOP4

Copra enters a continuous dryer with 50% moisture (wet basis) and leaves with 8% moisture (wet basis).

> [!question]- Part 1. Find the dry-basis moisture (regain) of the entering copra in kg water per kg dry solid.
> **Hint**
>
> $X_d = X_w / (1 - X_w)$
>
> **Work**
>
> $X_{d,\text{in}} = 0.50/(1 - 0.50) = 1.000$ kg/kg dry solid
>
> **Answer:** $X_d,in = 1.000$ kg/kg

> [!question]- Part 2. Find the mass of water removed per pound of wet feed.
> **Hint**
>
> Conserve bone-dry solids: $(1 - X_{w,\text{in}}) = m_5(1 - X_{w,\text{out}})$, then $1 - m_5$.
>
> **Work**
>
> $m_5 = 0.5435$ lb/lb feed; water removed $= 0.457$ lb/lb feed
>
> **Answer:** $m_w/m_4 = 0.4565$ lb/lb feed

> [!question]- Part 3. Find the mass of water removed per pound of final dried product.
> **Hint**
>
> Divide water removed per lb feed by $m_5$ per lb feed.
>
> **Work**
>
> $(1 - 0.5435)/0.5435 = 0.840$ lb/lb product
>
> **Answer:** $m_w/m_5 = 0.8400$ lb/lb prod

### UOP5

Air in an isothermal steam-coil dryer is maintained constant at $60^\circ$C ($P_{\text{sat}} = 19.94$ kPa) and $101.3$ kPa total pressure. Wet feed enters at 1000 kg/h with dry-basis moisture 2.5 kg/kg dry solid and leaves at 0.1 kg/kg dry solid. Air enters at humidity ratio $W_1 = 0.014$ kg/kg da and leaves at $100\%$ RH.

> [!question]- Part 1. Find the moisture evaporated from the solids in kg/h.
> **Hint**
>
> $B_{dw} = \dot{m}_4/(1+X_{d4})$; $\dot{m}_w = B_{dw}(X_{d4}-X_{d5})$
>
> **Work**
>
> $B_{dw} = 285.71$ kg/h; $\dot{m}_w = 685.7$ kg/h
>
> **Answer:** $m_w = 685.7$ kg/h

> [!question]- Part 2. Find the leaving air humidity ratio $W_2$ in kg/kg da.
> **Hint**
>
> $W_2 = 0.622 P_{\text{sat}}/(P_t - P_{\text{sat}})$
>
> **Work**
>
> $W_2 = 0.1524$ kg/kg da
>
> **Answer:** $W_2 = 0.1524$ kg/kg da

> [!question]- Part 3. Find the forced-draft fan capacity for entering air in m³/min.
> **Hint**
>
> Find $P_{v1}$, then $v_1 = R_a T/(P_t - P_{v1})$, $\dot{m}_a = \dot{m}_w/(W_2-W_1)$, and $\dot{V} = \dot{m}_a v_1 / 60$.
>
> **Work**
>
> $v_1 = 0.9651$ m³/kg; $\dot{m}_a = 4,953.1$ kg/h; $\dot{V} = 79.67$ m³/min
>
> **Answer:** $V_fan = 79.67$ m³/min

### UOP6

A palay dryer delivers 1000 kg/h of dried palay at moisture fraction 0.08 (wet basis) from wet feed at moisture fraction 0.2 (wet basis). Fresh air enters a steam heater at $W_1 = 0.0111$ kg/kg da and $h_1 = 58$ kJ/kg da, leaves the heater at $h_2 = 74$ kJ/kg da and $v_2 = 0.915$ m³/kg da, and exhausts from the dryer at $W_3 = 0.0515$ kg/kg da.

> [!question]- Part 1. Find the volumetric flow rate of heated air entering the dryer in m³/h.
> **Hint**
>
> Find $\dot{m}_4$, $\dot{m}_w = \dot{m}_4 - \dot{m}_5$, $\dot{m}_a = \dot{m}_w/(W_3 - W_1)$, then $\dot{V}_2 = \dot{m}_a v_2$.
>
> **Work**
>
> $\dot{m}_w = 150.00$ kg/h; $\dot{m}_a = 3,712.87$ kg/h; $\dot{V}_2 = 3,397.3$ m³/h
>
> **Answer:** $V_2 = 3,397.3$ m³/h

> [!question]- Part 2. Find the heat supplied by the steam air heater in kW.
> **Hint**
>
> $\dot{Q}_h = (\dot{m}_a/3600)(h_2 - h_1)$
>
> **Work**
>
> $\dot{Q}_h = 16.50$ kW
>
> **Answer:** $Q_h = 16.50$ kW

### UOP7

A single-effect evaporator concentrates 5000 kg/h of a salt solution from mass fraction 0.12 to mass fraction 0.2 solids. Feed enters at boiling temperature (zero preheat, negligible BPR). Latent heat of vapor leaving is 2256.4 kJ/kg and latent heat of heating steam is 2188.1 kJ/kg.

> [!question]- Part 1. Find the water evaporation rate $V$ in kg/h.
> **Hint**
>
> $L = F x_F / x_L$; $V = F - L$
>
> **Work**
>
> $L = 3,000.0$ kg/h; $V = 2,000.0$ kg/h
>
> **Answer:** $V = 2,000.0$ kg/h

> [!question]- Part 2. Find the steam consumption rate $S$ in kg/h and the steam economy $E$.
> **Hint**
>
> $S = V h_{fg,v}/h_{fg,s}$; $E = V/S$
>
> **Work**
>
> $S = 2,062.4$ kg/h; $E = 0.970$
>
> **Answer:** $S = 2,062.4$ kg/h; $E = 0.9697$

### UOP8

A cylindrical grain silo of diameter 8 m and straight wall height 12 m has a $60^\circ$ conical bottom hopper (wall sloped $60^\circ$ from horizontal). Grain bulk density is 700 kg/m³ and a belt feeder discharges at 100 t/h.

> [!question]- Part 1. Find the total silo mass capacity in metric tons.
> **Hint**
>
> $h_c = R\tan 60^\circ$; $V = \pi R^2 H + \frac{1}{3}\pi R^2 h_c$
>
> **Work**
>
> $h_c = 6.928$ m; $V = 719.27$ m³; $M = 503.49$ t
>
> **Answer:** $M = 503.49$ t

> [!question]- Part 2. Find the time required to empty the full silo in hours.
> **Hint**
>
> $t = M / \dot{m}$
>
> **Work**
>
> $t = 5.03$ h
>
> **Answer:** $t = 5.035$ h


## Terms

> [!question]- UOT1. Gape vs. set (CSS/OSS) on a jaw crusher
> Gape is the wide top feed opening between fixed and swing jaws; set is the narrow bottom discharge gap that controls product top size.

> [!question]- UOT2. Bond Work Index ($W_i$)
> Specific comminution energy in kWh/ton required to reduce a material from theoretically infinite feed size to $80\%$ passing $100\ \mu$m.

> [!question]- UOT3. Cyclone cut diameter ($d_{50}$)
> The particle aerodynamic diameter collected at $50\%$ efficiency by a cyclone separator.

> [!question]- UOT4. Thickener vs. clarifier
> Both are raked gravity settling tanks; a thickener maximizes underflow sludge solids concentration, whereas a clarifier maximizes overflow liquid clarity.

> [!question]- UOT5. Dewaterer
> A wet mechanical classifier (solid separator) in which solids settle out of a carrier liquid and are concentrated.

> [!question]- UOT6. Bone-dry weight ($B_{dw}$), regain, and moisture content
> $B_{dw}$ is constant dry solid mass; regain is moisture mass divided by bone-dry weight; moisture content is moisture mass divided by gross wet weight.

> [!question]- UOT7. Direct-heat vs. indirect-heat dryer
> Direct-heat dryers contact hot gases directly with wet solids; indirect-heat dryers transfer heat across a wall or coil so combustion gas never touches the product.

> [!question]- UOT8. Rotary dryer vs. tower dryer (Capote & Mandawe)
> A rotary dryer is a tilted rotating cylinder with lifting flights (copra, sand, wood chips); a tower dryer is a vertical shaft where wet grain cascades over baffles against rising hot air.

> [!question]- UOT9. Mass flow vs. funnel flow in a silo
> In mass flow, all solids move downward together (FIFO, no dead zones); in funnel flow, only a central core drains while stagnant solids cling to walls and risk ratholing.

> [!question]- UOT10. Rotary airlock valve
> A vaned star rotor under a bin or cyclone hopper that meters bulk powder continuously while sealing pressure differences between vessels.


## Theory check

> [!question]- UOC1. Why does a Blake jaw crusher use a cast-iron toggle plate behind the swing jaw?
> It acts as a mechanical safety fuse that buckles if tramp iron jams the jaws, protecting the frame and eccentric shaft.

> [!question]- UOC2. What happens when a ball mill rotates at or above its critical speed $N_c$?
> Centrifugal force pins the balls and charge against the shell liner so they stop cascading and cataracting, halting grinding.

> [!question]- UOC3. Compare pressure drop and temperature limit between a baghouse and an electrostatic precipitator.
> A baghouse has higher $\Delta P$ ($1\text{--}2.5$ kPa) and a fabric temperature ceiling ($\le 260^\circ$C); an ESP runs at $0.1\text{--}0.5$ kPa and handles gas up to $400^\circ$C.

> [!question]- UOC4. Why do baffled mixing tanks stop central vortexing?
> Vertical wall baffles break tangential solid-body rotation and redirect fluid into axial and radial circulation loops.

> [!question]- UOC5. Why can you not subtract wet-basis moisture percentages directly to find water evaporated in a dryer?
> The wet-basis denominator shrinks as water evaporates; only bone-dry solid mass $B_{dw}$ stays constant from feed to product.

> [!question]- UOC6. How does a multiple-effect evaporator raise steam economy above $1.0$?
> Each downstream effect operates under lower pressure and lower boiling temperature, letting vapor from Effect 1 condense inside the calandria of Effect 2.

> [!question]- UOC7. What distinguishes column flooding from tray weeping in a distillation tower?
> Flooding happens at excessive vapor velocity when liquid backs up and cannot drain down; weeping happens at low vapor velocity when liquid leaks straight through tray holes.
