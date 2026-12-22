---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Power Plant Design with Renewable Energy
topic: "Combined Cycle Power Plants"
drill: combined-cycle
board-subject: PIPE
tags:
  - power-plant-design-with-renewable-energy
  - combined-cycle
  - cogeneration
  - reviewer
---

# Combined Cycle Power Plants - Reviewer

> [!abstract] What this lesson asks for
> - Define combined cycles, topping and bottoming units, and the six combined-cycle plant types.
> - Distinguish topping vs. bottoming cogeneration, PFBC vs. IGCC coal cycles, and mercury-steam binary cycles.
> - Compute series-cycle combined efficiency with full or partial heat recovery.
> - Size coupled GT-ST plants via the HRSG balance, mercury-steam binary cycles, and extraction cogeneration plants.
> - Compare steam, hydro, nuclear, diesel, gas turbine, and combined-cycle plants for dispatch duty.

Full treatment, derivations, comparison tables, and full steps: [[Combined Cycle Power Plants]].

## 1. Terms

- **Combined cycle:** Heat engines in tandem on one fuel source so the high-temperature engine's exhaust feeds the next engine, raising efficiency.
- **Topping cycle:** High-temperature engine receiving external heat first (gas turbine, mercury, MHD, or helium reactor) and rejecting heat to the bottoming cycle.
- **Bottoming cycle:** Low-temperature engine (usually Rankine steam) receiving the topping exhaust and rejecting heat to the surroundings.
- **Heat recovery steam generator (HRSG):** Finned-tube exchanger transferring gas-turbine exhaust heat (450 to 650 °C) to pressurized water; exhaust retains 12 to 15 % oxygen for optional supplementary firing.
- **GT-ST combined cycle:** Brayton topping unit linked via an HRSG to a Rankine bottoming unit, driving two generators (single-shaft units excepted). The gas turbine supplies about two-thirds of net power with no condenser, cutting cooling-water demand per MW by roughly two-thirds compared with an all-steam plant.

![[9.12-04-gas-turbine-steam-turbine-plant.webp|420]]
*Gas turbine-steam turbine combined cycle: Brayton topping unit, HRSG, Rankine bottoming unit, and two generators. Agulan L8.0, slide 22.*

- **Direct-conversion and nuclear topping units:**
  - **Thermionic-steam:** Emitter (>1500 °C) emits electrons across a vacuum gap to a cooled collector feeding a steam boiler; DC output, no moving parts.
  - **Thermoelectric-steam:** Solid-state p-n semiconductor couple producing DC by the Seebeck effect; low efficiency (up to ~10 %), high reliability, no moving parts.
  - **MHD-steam:** Seeded plasma (~3000 °C) cuts a magnetic field in a duct to generate DC (needs an inverter); exhaust (~2000 °C) feeds an HRSG once conductivity drops.
  - **Nuclear (helium)-steam:** Closed helium Brayton cycle heated by a high-temperature gas-cooled reactor (HTGR) topping a closed steam cycle.[^1]
  - **MHD-gas turbine:** MHD exhaust (~2000 °C) heats compressed air in an exchanger for a gas turbine (slides quote 70 to 72 % projected efficiency).
- **Cogeneration:** Simultaneous electricity and useful heat from one fuel (slides quote 33 % power, 53 % useful heat, 14 % waste) for process heating, absorption cooling, and space heating.
- **Topping vs. bottoming cogeneration:** Topping generates electricity first and sends exhaust/extraction steam to the process (commoner, because process heat needs lower temperature). Bottoming supplies fuel heat to a high-temperature furnace or kiln first and generates power from process waste heat.[^2]

![[9.12-06-cogeneration-plant-hrsg.webp|420]]
*Gas turbine cogeneration plant: turbine exhaust (state 4) raises process steam in the HRSG. Agulan L8.0, slide 32.*

- **Coal combined cycles:** Raw coal ash erodes gas-turbine blades. **PFBC** (pressurized fluidized-bed combustor) burns coal with limestone under pressure, cleans gas in cyclones for the gas turbine, and raises steam in bed tubes. **IGCC** (integrated gasification combined cycle) converts coal to syngas, removes sulfur, mercury, and particulates, fires clean syngas in a gas turbine, and merges gasifier steam with HRSG steam.
- **Binary vapor (mercury-steam) cycle:** Mercury boils at 515 °C at 10 bar (bypassing water's 374 °C critical limit), expands in a mercury turbine, and condenses at ~280 °C to supply only water's latent heat; flue gas drives the steam economizer and superheater. Toxicity, cost, and poor steel wetting prevented commercial use.

![[9.12-09-mercury-steam-binary-cycle.webp|420]]
*Mercury-steam binary cycle: flow schematic (left) and T-s diagram (right) with m kg of mercury per kg of steam. Agulan L8.0, slides 43 and 44.*

- **Plant dispatch:** Steam and nuclear serve base load; simple gas turbines, diesels, and storage hydro serve peak load; GT-ST combined cycles serve base or intermediate load at 55 to 63 % LHV efficiency (slides quote ~45 % for older units).[^3]

![[9.12-15-plant-comparison-selection.webp|420]]
*Typical thermal efficiency ranges and primary dispatch duty across conventional and combined-cycle power plants.*

> [!tip] Quick fact Nuclear plants need as much or more cooling water per MW than fossil steam plants (lower steam conditions, no stack loss), and gas turbines have no ash-handling plant.[^4]

## 2. Formulas

**Series efficiency** ($e_1,e_2,e_3$ = cycle efficiencies; $e_{\text{HR}}$ = HRSG recovery effectiveness):

$$e_{\text{cc}} = e_1 + e_2 - e_1 e_2 \qquad \text{(full recovery)}, \qquad e_{\text{cc}} = e_1 + e_2 e_{\text{HR}}(1 - e_1) \qquad \text{(partial)}$$

Three cycles in series (full recovery): $e_{\text{cc}} = 1 - (1 - e_1)(1 - e_2)(1 - e_3)$.

**Gas cycle (states 1 to 5, per kg air):** $r_p = P_2/P_1$; $h$ in kJ/kg, $T$ in K; $e_C, e_T$ = isentropic efficiencies.

- Air table (Table A-17): $P_{r2s} = r_p P_{r1}$, $P_{r4s} = P_{r3}/r_p$.
- Cold-air standard ($c_p = 1.005,\text{kJ/(kg}\cdot\text{K)}$, $k = 1.4$): $T_{2s} = T_1 r_p^{(k-1)/k}$, $T_{4s} = T_3/r_p^{(k-1)/k}$, $w = c_p\Delta T$.

$$w_C = \frac{h_{2s} - h_1}{e_C}, \quad h_2 = h_1 + w_C, \qquad w_T = e_T(h_3 - h_{4s}), \quad h_4 = h_3 - w_T$$

$$w_{\text{net,gas}} = w_T - w_C, \qquad q_{\text{in,gas}} = h_3 - h_2$$

**Steam cycle (states A to D, per kg steam):** $e_{\text{ST}}, e_P$ = efficiencies, $v_{f,C}$ in $\text{m}^3/\text{kg}$, $P$ in kPa.

$$x_{Bs} = \frac{s_A - s_{f,B}}{s_{fg,B}}, \quad h_{Bs} = h_{f,B} + x_{Bs} h_{fg,B}, \quad w_{\text{ST}} = e_{\text{ST}}(h_A - h_{Bs})$$

$$w_P = \frac{v_{f,C}(P_D - P_C)}{e_P}, \quad h_D = h_C + w_P, \quad w_{\text{net,steam}} = w_{\text{ST}} - w_P$$

**HRSG link and sizing** ($\dot m_a,\dot m_s$ in kg/s; $\dot W_{\text{net}},\dot Q_{\text{in}}$ in kW):

$$\frac{\dot m_s}{\dot m_a} = \frac{h_4 - h_5}{h_A - h_D}, \qquad \dot m_a = \frac{\dot W_{\text{net}}}{w_{\text{net,gas}} + (\dot m_s/\dot m_a)w_{\text{net,steam}}}, \qquad e_{\text{cc}} = \frac{\dot W_{\text{net}}}{\dot m_a(h_3 - h_2)}$$

![[9.12-11-gt-st-combined-cycle-ts-worked-example.webp|420]]
*Gas cycle (1-2-3-4-5) and steam cycle (A-B-C-D) of Worked Answer 1 plotted on one T-s chart per kg of steam (6.47 kg air/kg steam). CoolProp and IAPWS-IF97.*

**Mercury-steam binary** (Hg states a to d; steam states 1 to 4; $m$ in kg Hg/kg $\text{H}_2\text{O}$):

$$m = \frac{h_{fg,\text{steam}}}{h_b - h_c}, \qquad q_{\text{in}} = m(h_a - h_d) + (h_{f,\text{steam}} - h_4) + (h_1 - h_{g,\text{steam}})$$

$$w_{\text{net}} = m(h_a - h_b) + (h_1 - h_2) - \left[m w_{P,\text{Hg}} + (h_4 - h_3)\right], \qquad e_{\text{cc}} = \frac{w_{\text{net}}}{q_{\text{in}}}$$

**Cogeneration** ($\dot Q_p$ in kW, $\varepsilon_u$ = utilization factor):

$$\dot Q_p = \dot m_p(h_{\text{ext}} - h_{\text{ret}}), \qquad h_{\text{mix}} = \frac{\sum \dot m_i h_i}{\sum \dot m_i}, \qquad \varepsilon_u = \frac{\dot W_{\text{net}} + \dot Q_p}{\dot Q_{\text{in}}}$$

## 3. Worked answers

**1. GT-ST combined cycle (Agulan L8.0 PS, Problem 1)** Given: $\dot W_{\text{net}}=45,\text{MW}$; air $100,\text{kPa},300,\text{K}$, $r_p=12$, $T_3=1400,\text{K}$, $T_5=400,\text{K}$, $e_C=0.84$, $e_T=0.88$; steam $8,\text{MPa},400,^\circ\text{C}$ to $8,\text{kPa}$, $e_{\text{ST}}=0.90$, $e_P=0.80$ (Table A-17 air, IAPWS-IF97 steam).

- $h_1=300.19,\text{kJ/kg}$, $P_{r1}=1.3860$; $P_{r2s}=12(1.3860)=16.632\Rightarrow h_{2s}=610.65,\text{kJ/kg}$.
- $w_C=(610.65-300.19)/0.84=369.60,\text{kJ/kg}$; $h_2=669.79,\text{kJ/kg}$.
- $h_3=1515.42,\text{kJ/kg}$, $P_{r3}=450.5$; $P_{r4s}=450.5/12=37.542\Rightarrow h_{4s}=768.38,\text{kJ/kg}$.
- $w_T=0.88(1515.42-768.38)=657.40,\text{kJ/kg}$; $h_4=858.02,\text{kJ/kg}$; $h_5=400.98,\text{kJ/kg}$.
- $w_{\text{net,gas}}=657.40-369.60=287.80,\text{kJ/kg}$.
- Steam: $h_A=3139.31,\text{kJ/kg}$, $s_A=6.3657,\text{kJ/(kg}\cdot\text{K)}$; at $8,\text{kPa}$ (7.5 to 10 kPa interp.), $h_f=173.37$, $h_{fg}=2402.65,\text{kJ/kg}$, $s_f=0.5909$, $s_{fg}=7.6391,\text{kJ/(kg}\cdot\text{K)}$, $v_f=0.001008,\text{m}^3/\text{kg}$.
- $x_{Bs}=(6.3657-0.5909)/7.6391=0.75595$; $h_{Bs}=173.37+0.75595(2402.65)=1989.66,\text{kJ/kg}$.
- $w_{\text{ST}}=0.90(3139.31-1989.66)=1034.68,\text{kJ/kg}$; $w_P=0.001008(8000-8)/0.80=10.07,\text{kJ/kg}$; $h_D=183.44,\text{kJ/kg}$; $w_{\text{net,steam}}=1024.61,\text{kJ/kg}$.
- $\dot m_s/\dot m_a=(858.02-400.98)/(3139.31-183.44)=0.15462$.
- $\dot m_a=45{,}000/[287.80+0.15462(1024.61)]=\boxed{100.85,\text{kg/s}}$; $\dot m_s=0.15462(100.846)=\boxed{15.59,\text{kg/s}}$.
- $\dot W_{\text{GT}}=100.846(287.80)=\boxed{29.02,\text{MW}}$; $\dot W_{\text{ST}}=15.593(1024.61)=\boxed{15.98,\text{MW}}$ ($e_{\text{cc}}=52.8\%$).

**2. Mercury-steam binary cycle (Agulan L8.0 PS, Problem 2)** Given: ideal cycles; Hg sat. vapor $10,\text{bar}$ ($h_a=363.0,\text{kJ/kg}, s_a=0.5167,\text{kJ/(kg}\cdot\text{K)}$) to $0.2,\text{bar}$ ($h_f=38.35, h_g=336.55,\text{kJ/kg}, s_f=0.0967, s_g=0.6385,\text{kJ/(kg}\cdot\text{K)}, v_f=77.4\times10^{-6},\text{m}^3/\text{kg}$); steam $40,\text{bar},400,^\circ\text{C}$ to $40,^\circ\text{C}$.

- $x_b=(0.5167-0.0967)/(0.6385-0.0967)=0.7752$; $h_b=38.35+0.7752(298.20)=269.51,\text{kJ/kg}$.
- $w_{P,\text{Hg}}=(77.4\times10^{-6})(1000-20)=0.076,\text{kJ/kg}$; $h_d=38.43,\text{kJ/kg}$.
- Steam: $h_1=3214.37,\text{kJ/kg}, s_1=6.7712,\text{kJ/(kg}\cdot\text{K)}$; at $40,^\circ\text{C}$, $x_2=(6.7712-0.5724)/7.6832=0.8068$, $h_2=167.54+0.8068(2406.0)=2108.70,\text{kJ/kg}$.
- $w_{P,w}=0.001008(4000-7.38)=4.02,\text{kJ/kg}$; $h_4=171.56,\text{kJ/kg}$; at $4,\text{MPa}$, $h_f=1087.43, h_{fg}=1713.47, h_g=2800.90,\text{kJ/kg}$.
- (a) $m=1713.47/(269.51-38.35)=\boxed{7.41,\text{kg Hg/kg H}_2\text{O}}$.
- $q_{\text{in}}=7.4124(363.0-38.43)+(1087.43-171.56)+(3214.37-2800.90)=3735.2,\text{kJ/kg}$.
- $w_{\text{net}}=7.4124(363.0-269.51)+(3214.37-2108.70)-[7.4124(0.076)+4.02]=1794.0,\text{kJ/kg}$.
- (b) $e_{\text{cc}}=1794.0/3735.2=\boxed{48.0\%}$.

**3. Steam / R-12 cogeneration binary cycle (Agulan L8.0 PS, Problem 3)** Given: $\dot m=5,\text{kg/s}$ steam at $40,\text{bar},440,^\circ\text{C}$ expands isentropically to $1.5,\text{bar}$; $2.5,\text{kg/s}$ to process (returns $60,^\circ\text{C},1,\text{bar}$), $2.5,\text{kg/s}$ to R-12 HX (leaves sat. liquid $1,\text{bar}$); ideal R-12 from $16,\text{bar},100,^\circ\text{C}$ to sat. liquid $9,\text{bar}$.

- $h_1=3307.67,\text{kJ/kg}, s_1=6.9049,\text{kJ/(kg}\cdot\text{K)}$; at $1.5,\text{bar}$, $x_2=(6.9049-1.4335)/5.7894=0.94507\Rightarrow h_2=2570.83,\text{kJ/kg}$; $h_3=417.44$, $h_p=251.15,\text{kJ/kg}$.
- (c) $\dot Q_p=2.5(2570.83-251.15)=5799.2,\text{kW}=\boxed{5.80,\text{MW}}$.
- $\dot Q_{\text{HX}}=2.5(2570.83-417.44)=5383.5,\text{kW}$; $h_{\text{mix}}=[2.5(417.44)+2.5(251.15)]/5=334.29,\text{kJ/kg}$.
- $w_P=0.001029(4000-100)=4.01,\text{kJ/kg}$; $h_4=338.31,\text{kJ/kg}$.
- (a) $\dot Q_{\text{SG}}=5(3307.67-338.31)=14{,}846.8,\text{kW}=\boxed{14.85,\text{MW}}$.
- Steam: $\dot W_T=5(3307.67-2570.83)=3684.2,\text{kW}$; $\dot W_P=5(4.01)=20.1,\text{kW}$.
- R-12: $h_{R1}=242.37, h_{R2}=230.11, h_{R3}=72.74,\text{kJ/kg}, v_{R3}=0.000791,\text{m}^3/\text{kg}$; $w_{P,R}=0.000791(1600-900)=0.554,\text{kJ/kg}$; $h_{R4}=73.29,\text{kJ/kg}$.
- $\dot m_R=5383.5/(242.37-73.29)=31.84,\text{kg/s}$; $\dot W_{\text{net},R}=31.84[(242.37-230.11)-0.554]=372.7,\text{kW}$.
- (b) $\dot W_{\text{net}}=3684.2-20.1+372.7=4036.8,\text{kW}=\boxed{4.04,\text{MW}}$ ($\varepsilon_u=66.3\%$).

## 4. Traps

1. **Adding efficiencies directly:** Never write $e_{\text{cc}}=e_1+e_2$; subtract $e_1 e_2$ because the bottoming cycle receives only $(1-e_1)Q_1$.
2. **Double-counting internal heat:** $\dot Q_{\text{in}}$ includes only external fuel heat (combustor or furnace), never internal HRSG or mercury-condenser heat.
3. **Omitting economizer and superheater heat:** In mercury-steam, mercury supplies only water's latent heat $h_{fg}$; economizer $(h_f-h_4)$ and superheater $(h_1-h_g)$ heat belong in $q_{\text{in}}$.
4. **Inverting efficiencies:** Compressor and pump efficiencies divide ideal work ($w_C=w_{Cs}/e_C$); turbine efficiencies multiply it ($w_T=e_T w_{Ts}$).
5. **Reversing $P_r$ ratios:** Multiply $P_{r1}$ by $r_p$ in the compressor; divide $P_{r3}$ by $r_p$ in the turbine.
6. **Table A-17 vs. cold-air standard:** Air-table and constant-$c_p$ flows differ by ~15 % (100.85 vs. 115.84 kg/s in Problem 1); state your basis.
7. **Missing 8 kPa table row:** Interpolate Çengel's saturation table between 7.5 and 10 kPa ($f=0.2$).
8. **Mixing return streams:** In extraction cogeneration, find $h_{\text{mix}}$ from all condensate returns before adding pump work for $h_4$.
9. **Utilization factor vs. efficiency:** $\varepsilon_u=(\dot W_{\text{net}}+\dot Q_p)/\dot Q_{\text{in}}$ counts heat and work equally (60 to 85 %), above thermal efficiency.
10. **Handout errors:** Nuclear plants need more (not less) cooling water per MW than fossil steam plants, gas turbines have no ash handling, and modern GT-ST efficiency is 55 to 63 %, not 45 %.

[^1]: Slide 17 states HTGR efficiency is lower; in practice 750 to 950 °C helium raises efficiency to ~40 to 48 % vs. ~33 % for LWRs, at higher capital cost.

[^2]: Slide 46 places topping/bottoming cogeneration under "Binary Vapor Cycle"; in binary vapor cycles proper, mercury is the topping cycle and steam is the bottoming cycle.

[^3]: Slides (slide 23) and handout (p. 4) quote ~45 % (1970s to 1980s units); modern F- and H-class GT-ST plants reach 55 to 63 % LHV.

[^4]: Handout p. 8 (item 8) says nuclear plants need less water, and p. 9 (item 9) says gas turbines have ash handling; both are corrected above.
