---
type: drill-set
generated: drill_to_md
drill: ipe-water-fire
area: Power and Industrial Plant Engineering (PIPE)
subject: Industrial Plant Engineering
semester: 4th Year - 2nd Semester
topic: "PIPE Roadmap 11.4 Industrial Water Supply, Fire Protection, and Wastewater"
companion: "[[Industrial Water Supply, Fire Protection, and Wastewater]]"
tags:
  - drill
---
# Industrial Water Supply, Fire Protection, and Wastewater - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Industrial Water Supply, Fire Protection, and Wastewater]].

## Formulas from memory

> [!question]- IWFF1. Total dynamic head and pump power chain (water, brake, motor input)
> $H = (Z_d - Z_s) + \dfrac{P_d - P_s}{\gamma} + \dfrac{V_d^2 - V_s^2}{2g} + h_f$; $P_w = \gamma Q H$ ($\text{kW}$ with $\gamma = 9.81\text{ kN/m}^3$, $Q$ in $\text{m}^3/\text{s}$), $P_b = P_w / \eta_p$, $P_{\text{in}} = P_b / \eta_m$

> [!question]- IWFF2. Hydropneumatic tank total volume by Boyle's law (with pre-charge $P_{\text{pre}}$)
> $V_t = \dfrac{V_d}{\dfrac{P_{\text{pre,abs}}}{P_{\min,\text{abs}}} - \dfrac{P_{\text{pre,abs}}}{P_{\max,\text{abs}}}}$ where $V_d = Q\,t_{\text{run}}$ and all pressures are absolute ($P_{\text{abs}} = P_{\text{gauge}} + P_{\text{atm}}$)

> [!question]- IWFF3. Philippine Mechanical Engineering Code pneumatic tank design pressure rating
> $P_{\text{design}} = 2 \times P_{\max,\text{gauge}}$ (twice the maximum total dynamic pressure required)

> [!question]- IWFF4. Gross storage tank volume from active storage and dead-storage fraction $f_{\text{dead}}$
> $V_{\text{gross}} = \dfrac{V_{\text{active}}}{1 - f_{\text{dead}}}$, with $V_{\text{dead}} = V_{\text{gross}} - V_{\text{active}}$

> [!question]- IWFF5. NFPA 13 and NFPA 22 fire water reserve tank effective volume
> $V_{\text{reserve}} = (Q_{\text{sprink}} + Q_{\text{hose}})\,t_{\text{duration}}$, where $Q_{\text{sprink}} \ge \text{density} \times \text{remote area}$

> [!question]- IWFF6. NFPA 20 fire pump three-point characteristic curve bounds
> Churn ($0\%$ flow): $H_{\text{churn}} \le 1.40\,H_{\text{rated}}$; Rated ($100\%$ flow): $1.00\,H_{\text{rated}}$; Overload ($150\%$ flow): $H_{150\%} \ge 0.65\,H_{\text{rated}}$

> [!question]- IWFF7. Hazen-Williams friction loss in SI and in NFPA 13 English units
> SI: $h_f = \dfrac{10.67\,L\,Q^{1.852}}{C^{1.852}\,D^{4.87}}$ ($\text{m}$, $Q$ in $\text{m}^3/\text{s}$); NFPA 13: $p = \dfrac{4.52\,Q^{1.85}}{C^{1.85}\,d^{4.87}}$ ($\text{psi/ft}$, $Q$ in $\text{gpm}$, $d$ in $\text{in.}$)

> [!question]- IWFF8. Rational Method peak storm runoff (SI in hectares and US customary)
> $Q = 0.278\,C\,i\,A_{\text{km}^2} = 0.00278\,C\,i\,A_{\text{ha}}$ ($\text{m}^3/\text{s}$ with $i$ in $\text{mm/h}$); US: $Q = C\,i\,A_{\text{acre}}$ ($\text{ft}^3/\text{s}$ with $i$ in $\text{in./h}$)

> [!question]- IWFF9. API 421 oil-water separator Stokes rise velocity and required plan area
> $v_t = \dfrac{g\,d^2(\rho_w - \rho_o)}{18\,\mu_w}$ ($d = 0.015\text{ cm} = 150\ \mu\text{m}$); $A_h = F\dfrac{Q}{v_t}$ with $v_h \le \min(15\,v_t,\; 0.914\text{ m/min})$, $L \ge 5B$, $d_s/B = 0.3\text{ to }0.5$

> [!question]- IWFF10. Grit chamber cross-section and daily effluent chlorination chemical mass
> $A_c = Q / v_h$ with $v_h \approx 0.30\text{ m/s}$ ($1\text{ ft/s}$); $\dot{m}_{\text{Cl}_2} = \dfrac{Q_{\text{m}^3/\text{d}} \times \text{dose (ppm)}}{1,000}$ ($\text{kg/day}$), divided by available $\text{Cl}_2$ fraction


## Problems with fresh numbers

### IWF1

A booster pump rated at 150 L/min discharges into a bladder-type hydropneumatic tank with a minimum pump run time of 2 min. The pressure switch cuts in at 280 kPa(g) and cuts out at 420 kPa(g), and the bladder is pre-charged to 260 kPa(g). Take atmospheric pressure as 101.325 kPa.

> [!question]- Part 1. Find the required drawdown volume $V_d$.
> **Hint**
>
> $V_d = Q \cdot t_{\text{run}}$
>
> **Work**
>
> $V_d = 150 \times 2 = 300.0\text{ L}$
>
> **Answer:** $V_d = 300.0$ L

> [!question]- Part 2. Find the total tank volume $V_t$ by Boyle's law.
> **Hint**
>
> Convert all pressures to absolute ($+101.325$ kPa), then $V_t = V_d / (P_{\text{pre,abs}}/P_{\min,\text{abs}} - P_{\text{pre,abs}}/P_{\max,\text{abs}})$.
>
> **Work**
>
> $\text{DF} = \dfrac{361.325}{381.325} - \dfrac{361.325}{521.325} = 0.25446$, so $V_t = \dfrac{300.0}{0.25446} = 1,179.0\text{ L}$
>
> **Answer:** $V_t = 1,179.0$ L

> [!question]- Part 3. Find the pneumatic tank design pressure rating under the Philippine Mechanical Engineering Code rule.
> **Hint**
>
> $P_{\text{design}} = 2 \times P_{\max,\text{gauge}}$
>
> **Work**
>
> $P_{\text{design}} = 2 \times 420 = 840.0\text{ kPa(g)}$
>
> **Answer:** $P_design = 840.0$ kPa(g)

### IWF2

An industrial plant employs 500 personnel at 180 L/(person·day) and uses 140 m³/day of process water. An overhead tank holds 12 h of active total plant demand plus 10% of gross tank volume as dead storage below the outlet invert. A deep-well turbine pump refills the daily demand in 10 h against a 48 m well lift, 15 m tank height above grade, and 6.5 m friction loss, with pump efficiency 0.75.

> [!question]- Part 1. Find the gross overhead tank volume $V_{\text{gross}}$.
> **Hint**
>
> $V_{\text{active}} = 0.5\,V_{\text{day}}$ and $V_{\text{gross}} = V_{\text{active}} / (1 - f_{\text{dead}})$.
>
> **Work**
>
> $V_{\text{day}} = 230.0\text{ m}^3/\text{day}$, $V_{\text{active}} = 115.0\text{ m}^3$, $V_{\text{gross}} = \dfrac{115.0}{1 - 10/100} = 127.78\text{ m}^3$
>
> **Answer:** $V_gross = 127.78$ m³

> [!question]- Part 2. Find the deep-well pump shaft brake power $P_b$.
> **Hint**
>
> $Q = V_{\text{day}}/(t_{\text{pump}}\cdot 3600)$, $P_w = 9.81 Q (\text{TDH})$, $P_b = P_w / \eta_p$.
>
> **Work**
>
> $Q = 0.00639\text{ m}^3/\text{s}$, $\text{TDH} = 69.5\text{ m}$, $P_w = 4.356\text{ kW}$, $P_b = \dfrac{4.356}{0.75} = 5.81\text{ kW}$
>
> **Answer:** $P_b = 5.808$ kW

### IWF3

An Ordinary Hazard Group 2 warehouse (NFPA 13 minimum density 0.20 gpm/ft² over 1,500 ft², hose allowance 250 gpm) has a balanced sprinkler demand 40 gpm above the theoretical minimum. Required duration is 60 min, and a 1000 gpm at 90 psi fire pump is selected.

> [!question]- Part 1. Find the minimum effective fire water reserve tank volume in cubic meters.
> **Hint**
>
> $V_{\text{reserve}} = (Q_{\text{sprink,act}} + Q_{\text{hose}}) \cdot t_{\text{duration}}$; multiply gallons by $0.00378541$ for $\text{m}^3$.
>
> **Work**
>
> $Q_{\text{total}} = 340 + 250 = 590\text{ gpm}$; $V = 35,400\text{ gal} = 134.0\text{ m}^3$
>
> **Answer:** $V_reserve = 134.0$ m³

> [!question]- Part 2. Find the NFPA 20 maximum allowable churn pressure and minimum pressure at 150% rated flow.
> **Hint**
>
> Churn $\le 1.40 H_{\text{rated}}$; overload ($150\%$ flow) $\ge 0.65 H_{\text{rated}}$.
>
> **Work**
>
> $P_{\text{churn,max}} = 1.40(90) = 126.0\text{ psi}$; $P_{150\%,\min} = 0.65(90) = 58.5\text{ psi}$
>
> **Answer:** $P_churn_max = 126.0$ psi; $P_150_min = 58.50$ psi

### IWF4

A steel fire main of internal diameter 154.1 mm and equivalent length 120 m carries 600 gpm of water with Hazen-Williams coefficient $C = 120$.

> [!question]- Part 1. Find the friction head loss $h_f$ using the SI Hazen-Williams equation.
> **Hint**
>
> Convert gpm to $\text{m}^3/\text{s}$ ($\times 0.00378541 / 60$) and use $h_f = 10.67 L Q^{1.852} / (C^{1.852} D^{4.87})$.
>
> **Work**
>
> $Q = 0.03785\text{ m}^3/\text{s}$; $h_f = \dfrac{10.67(120)(0.03785)^{1.852}}{120^{1.852}(0.1541)^{4.87}} = 3.79\text{ m}$
>
> **Answer:** $h_f = 3.791$ m

> [!question]- Part 2. Find the friction pressure drop $\Delta p$ in kPa.
> **Hint**
>
> $\Delta p = \gamma h_f = 9.81 h_f$
>
> **Work**
>
> $\Delta p = 9.81 \times 3.79 = 37.2\text{ kPa}$
>
> **Answer:** $Δp = 37.19$ kPa

### IWF5

An industrial site of 1.8 ha (0.7 paved fraction at $C=0.85$, remainder landscaped at $C=0.30$) receives design rainfall intensity 130 mm/h. Separately, a washdown bay discharges 25 L/s of oily wastewater ($\rho_w = 1000$ kg/m³, $\mu_w = 0.000890$ Pa·s, oil $SG = 0.88$) to an API 421 separator sized for 0.015 cm globules with turbulence factor $F = 1.45$.

> [!question]- Part 1. Find the peak stormwater runoff rate by the Rational Method.
> **Hint**
>
> $C_{\text{comp}} = f_{\text{pav}}(0.85) + (1-f_{\text{pav}})(0.30)$; $Q = C_{\text{comp}} i A$ with $i$ in $\text{m/s}$ and $A$ in $\text{m}^2$.
>
> **Work**
>
> $C_{\text{comp}} = 0.685$; $Q_{\text{storm}} = 445.2\text{ L/s}$
>
> **Answer:** $Q_storm = 445.2$ L/s

> [!question]- Part 2. Find the Stokes rise velocity $v_t$ (m/min) and required API separator plan area $A_h$ (m²).
> **Hint**
>
> $v_t = g d^2 (\rho_w - \rho_o)/(18\mu_w)$ with $d = 1.5\times 10^{-4}\text{ m}$; $A_h = F Q / v_t$.
>
> **Work**
>
> $v_t = 0.0992\text{ m/min}$; $A_h = 1.45 \times \dfrac{1.50}{0.0992} = 21.92\text{ m}^2$
>
> **Answer:** $v_t = 0.09920$ m/min; $A_h = 21.92$ m²

### IWF6

A rectangular grit chamber handles 0.24 m³/s at a design horizontal velocity of 0.30 m/s (1 ft/s) and liquid depth 0.75 m. Downstream, 1500 m³/day of treated effluent is chlorinated at 12 ppm using 70% available-chlorine calcium hypochlorite.

> [!question]- Part 1. Find the required grit chamber width $W$.
> **Hint**
>
> $W = Q / (v_h \cdot d)$
>
> **Work**
>
> $W = \dfrac{0.24}{(0.30)(0.75)} = 1.07\text{ m}$
>
> **Answer:** $W = 1.067$ m

> [!question]- Part 2. Find the required daily mass of commercial calcium hypochlorite.
> **Hint**
>
> $\dot{m}_{\text{Cl}_2} = Q_{\text{eff}}\cdot\text{ppm}/1000$; divide by available chlorine fraction.
>
> **Work**
>
> $\dot{m}_{\text{Cl}_2} = 18.0\text{ kg/day}$; $\dot{m}_{\text{hypo}} = \dfrac{18.0}{70/100} = 25.71\text{ kg/day}$
>
> **Answer:** $m_hypo = 25.71$ kg/day


## Terms

> [!question]- IWFT1. Aquifer
> A water-bearing subsurface stratum of permeable sand, rock, or gravel that yields usable water to wells or springs.

> [!question]- IWFT2. Piezometric surface
> The imaginary surface defined by the static water levels standing in a group of artesian wells tapping the same confined aquifer.

> [!question]- IWFT3. Dead storage
> The lowest portion of a storage basin or reservoir lying below the outlet invert, from which water cannot be drawn during normal operation.

> [!question]- IWFT4. Wet pit
> A timber, concrete, or masonry enclosure with a screened inlet kept partially filled with water by a pond, lake, or stream that acts as a pump suction sump.

> [!question]- IWFT5. Jackson candle turbidimeter
> A visual turbidity instrument that reads water turbidity directly in ppm (Jackson turbidity units).

> [!question]- IWFT6. Pre-action vs. deluge sprinkler system (NFPA 13)
> Pre-action holds air behind a valve and needs both a detector signal and a fused sprinkler head before releasing water; deluge uses open heads and floods the entire zone at once when detection trips.

> [!question]- IWFT7. Standpipe Classes I, II, and III (NFPA 14)
> Class I has 2.5 in. (65 mm) outlets for fire department use; Class II has 1.5 in. (40 mm) hose stations for building occupants; Class III supplies both 2.5 in. and 1.5 in. connections.

> [!question]- IWFT8. Jockey pump (NFPA 20)
> A small pressure-maintenance pump that compensates for minor piping leaks so the main fire pump does not start unnecessarily.

> [!question]- IWFT9. Relative stability (sewage)
> The ratio of oxygen available (dissolved oxygen, nitrites, nitrates) to the total oxygen required for complete stabilization of sewage.

> [!question]- IWFT10. Saprophytic bacteria
> Non-pathogenic bacteria that make up most of the microorganisms in sewage and break down dead organic matter.


## Theory check

> [!question]- IWFC1. Why are shallow-well surface pumps limited to about 25 ft (7.6 m) suction lift while deep-well turbine pumps reach 300 ft (305 m)?
> A surface pump relies on atmospheric pressure (10.33 m water) to push water up to the eye, so vapor pressure and friction trigger cavitation above ~7.6 m; a deep-well turbine submerges its impellers below the pumping water level.

> [!question]- IWFC2. What error occurs if gauge pressures instead of absolute pressures are plugged into Boyle's law for hydropneumatic tank sizing?
> The calculated drawdown factor is artificially too high and gives an undersized tank volume that causes rapid pump short-cycling.

> [!question]- IWFC3. Name a chemical characteristic of water often misclassified as physical, and which industry has the highest process water consumption.
> Hardness (calcium and magnesium ions) is a chemical characteristic (whereas turbidity, color, and solids are physical); paper mills have the highest process water consumption among foundry, automobile, aluminum, and paper industries.

> [!question]- IWFC4. Under RA 9514 (replacing PD 1185), when do business occupancy buildings require full automatic sprinklers, and what is the max sprinkler pressure zone limit?
> Business occupancy buildings 15 m or more in height require full automatic sprinkler protection, and sprinkler/standpipe pressure zones must cap head or outlet pressure at 175 psi.

> [!question]- IWFC5. Where are CO2 extinguishing systems prohibited, and what replaced Halon 1301?
> Total-flooding CO2 systems must never be installed in areas normally occupied by persons (asphyxiation hazard); Halon 1301 (CBrF3) was phased out under the Montreal Protocol and replaced by clean agents such as HFC-227ea and FK-5-1-12.

> [!question]- IWFC6. Why does API 421 cap horizontal velocity in an oil-water separator at min(15 v_t, 0.914 m/min)?
> Higher horizontal velocities generate turbulent shear eddies that scour risen oil droplets back into the effluent stream.

> [!question]- IWFC7. Why is a grit chamber sized for a maximum horizontal velocity near 1 ft/s (0.30 m/s)?
> At 1 ft/s, heavy inorganic sand and grit settle out while lighter organic solids stay suspended and travel forward to biological treatment.

> [!question]- IWFC8. Name the chemical commonly used to speed sewage sedimentation, the purpose of intermittent sand filters, the main gas from anaerobic sludge digestion, and the typical sewage chlorine dose.
> Lime speeds sedimentation; intermittent sand filters oxidize putrescible organic matter; anaerobic sludge digester gas is mainly methane (CH4, 65–70%); satisfactory sewage chlorination typically takes 0–25 ppm.
