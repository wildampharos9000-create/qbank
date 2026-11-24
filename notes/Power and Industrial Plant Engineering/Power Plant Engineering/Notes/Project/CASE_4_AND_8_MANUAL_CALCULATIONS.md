---
area: Power and Industrial Plant Engineering
subject: Power Plant Engineering
semester: 4th Year - 1st Semester
type: note
---

# CASE 4 ADVANCED INTERCOOLED, REHEATED, REGENERATIVE BRAYTON CYCLE

### Case 4 Specifications

| Parameter | Value |
|---|---|
| Ambient pressure, $P_1$ | 101.325 kPa |
| Ambient temperature, $T_1$ | 25 °C |
| Overall compression ratio | 16 : 1 (two stages at 4 : 1 each) |
| Intercooler exit temperature | 35 °C |
| Regenerator thermal effectiveness, $\varepsilon$ | 80 % |
| Turbine inlet temperature (TIT) | 1200 °C |
| Reheat | to 400 kPa, reheated back to 1200 °C |
| Final expansion | to 101.325 kPa |
| Turbine isentropic efficiency, $\eta_T$ | 87 % |
| Compressor isentropic efficiency, $\eta_C$ | 82 % |
| Generator / mechanical efficiency, $\eta_{gen}$ | 98 % |
| Design target | Net mechanical power output = 150 MW |

### State Point Summary (from the handwritten computation)

| State | Location | $T$, K | $h$, kJ/kg | $P_r$ | $s^\circ$, kJ/kg·K |
|---|---|---|---|---|---|
| 1 | LP compressor inlet | 298.00 | 298.15 | 1.3543 | 1.69528 |
| 2 | LP compressor exit | 473.16 | 475.48 | 6.908 | 2.16285 |
| 3 | Intercooler exit | 308.00 | 308.232 | 1.5202 | 1.72845 |
| 4 | HP compressor exit | 488.71 | 491.42 | 7.7524 | 2.19603 |
| 5 | Regenerator cold exit | 992.01 | 1036.93 | 110.48 | 2.95850 |
| 6 | HP turbine inlet | 1473.00 | 1603.334 | 557.705 | 3.42316 |
| 7 | HP turbine exit | 1104.65 | 1166.464 | 170.03 | 3.08218 |
| 8 | LP turbine inlet (reheat) | 1473.00 | 1603.334 | 557.705 | 3.42316 |
| 9 | LP turbine exit | 1110.55 | 1173.31 | 173.75 | 3.08836 |
| 10 | Regenerator hot exit (exhaust) | 619.74 | 627.80 | 18.33 | 2.44312 |

## Schematic diagram and State-Point Computations

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

![](c4/c4-02.jpg){width=6.5in}

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

![](c4/c4-03.jpg){width=6.5in}

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

![](c4/c4-04.jpg){width=6.5in}

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

![](c4/c4-05.jpg){width=6.5in}

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

![](c4/c4-06.jpg){width=6.5in}

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

![](c4/c4-07.jpg){width=6.5in}

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

![](c4/c4-08.jpg){width=6.5in}

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

![](c4/c4-09.jpg){width=6.5in}

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

![](c4/c4-10.jpg){width=6.5in}

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

![](c4/c4-11.jpg){width=6.5in}

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

![](c4/c4-12.jpg){width=6.5in}

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

![](c4/c4-13.jpg){width=6.5in}

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## Cycle Performance

### Specific quantities (per kg of air)

**Total compressor work**

$w_C = w_{LPC} + w_{HPC}$
$w_C = (177.30 + 183.19)\ \text{kJ/kg}$
$\boxed{w_C = 360.49\ \text{kJ/kg}}$

**Total turbine work**

$w_T = w_{HPT} + w_{LPT}$
$w_T = (436.87 + 430.02)\ \text{kJ/kg}$
$\boxed{w_T = 866.89\ \text{kJ/kg}}$

**Net work**

$w_{net} = w_T - w_C$
$w_{net} = (866.89 - 360.49)\ \text{kJ/kg}$
$\boxed{w_{net} = 506.40\ \text{kJ/kg}}$

**Back work ratio**

$BWR = \frac{w_C}{w_T}$
$BWR = \frac{360.49}{866.89}$
$\boxed{BWR = 0.4158 = 41.58\,\%}$

### Heat added

**Primary combustion chamber:**

$q_{comb} = h_6 - h_5$
$q_{comb} = (1603.334 - 1036.93)\ \text{kJ/kg}$
$q_{comb} = 566.404\ \text{kJ/kg}$

**Reheater:**

$q_{reheat} = h_8 - h_7$
$q_{reheat} = (1603.334 - 1166.464)\ \text{kJ/kg}$
$q_{reheat} = 436.870\ \text{kJ/kg}$

**Total:**

$q_{in} = q_{comb} + q_{reheat}$
$q_{in} = (566.404 + 436.870)\ \text{kJ/kg}$
$\boxed{q_{in} = 1003.274\ \text{kJ/kg}}$

### Regenerator duty and verification

**Cold side (air being preheated):**

$q_{regen} = h_5 - h_4$
$q_{regen} = (1036.93 - 491.42)\ \text{kJ/kg}$
$\boxed{q_{regen} = 545.51\ \text{kJ/kg}}$

**Hot side (exhaust being cooled):**

$q_{regen} = h_9 - h_{10}$
$q_{regen} = (1173.31 - 627.80)\ \text{kJ/kg}$
$q_{regen} = 545.51\ \text{kJ/kg}$

**Back-checking the assigned effectiveness:**

$\varepsilon = \frac{h_5 - h_4}{h_9 - h_4}$
$\varepsilon = \frac{1036.93 - 491.42}{1173.31 - 491.42}$
$\varepsilon = \frac{545.51}{681.89}$
$\boxed{\varepsilon = 0.8000 = 80.00\,\%}$

### Heat rejected

**Exhaust to ambient (regenerator hot exit):**

$q_{exh} = h_{10} - h_1$
$q_{exh} = (627.80 - 298.15)\ \text{kJ/kg}$
$q_{exh} = 329.65\ \text{kJ/kg}$

**Intercooler:**

$q_{ic} = h_2 - h_3$
$q_{ic} = (475.48 - 308.232)\ \text{kJ/kg}$
$q_{ic} = 167.248\ \text{kJ/kg}$

**Total:**

$q_{out} = q_{exh} + q_{ic}$
$q_{out} = (329.65 + 167.248)\ \text{kJ/kg}$
$\boxed{q_{out} = 496.898\ \text{kJ/kg}}$

**First-law check:**

$w_{net} = q_{in} - q_{out}$
$w_{net} = (1003.274 - 496.898)\ \text{kJ/kg}$
$w_{net} = 506.376\ \text{kJ/kg}$
$506.376 \approx 506.40\ \text{kJ/kg}$

### Thermal efficiency

$\eta_{th} = \frac{w_{net}}{q_{in}}$
$\eta_{th} = \frac{506.40}{1003.274}$
$\boxed{\eta_{th} = 0.5048 = 50.48\,\%}$

$w_{elec} = \eta_{gen}\,w_{net}$
$w_{elec} = 0.98(506.40)$
$\boxed{w_{elec} = 496.27\ \text{kJ/kg}}$

$\eta_{plant} = \frac{w_{elec}}{q_{in}}$
$\eta_{plant} = \frac{496.27}{1003.274}$
$\boxed{\eta_{plant} = 0.4946 = 49.46\,\%}$

### Sizing to the 150 MW design target

The Case 4 target is stated as **net mechanical** power output, so the generator efficiency is not applied to the sizing.

$\dot m = \frac{\dot W_{net}}{w_{net}}$
$\dot m = \frac{150{,}000\ \text{kW}}{506.40\ \text{kJ/kg}}$
$\boxed{\dot m = 296.21\ \text{kg/s}}$

### Plant energy summary

$\dot Q_{in} = \dot m\,q_{in}$
$\dot Q_{in} = 296.21(1003.274)$
$\boxed{\dot Q_{in} = 297{,}180\ \text{kW} = 297.18\ \text{MW}}$

$\dot Q_{exh} = \dot m\,q_{exh}$
$\dot Q_{exh} = 296.21(329.65)$
$\boxed{\dot Q_{exh} = 97{,}650\ \text{kW} = 97.65\ \text{MW}}$

$\dot Q_{ic} = \dot m\,q_{ic}$
$\dot Q_{ic} = 296.21(167.248)$
$\boxed{\dot Q_{ic} = 49{,}540\ \text{kW} = 49.54\ \text{MW}}$

| Quantity | Value |
|---|---|
| Heat input (combustor + reheater), $\dot Q_{in}$ | 297.18 MW |
| Gross turbine power, $\dot W_T$ | 256.78 MW |
| Compressor power absorbed, $\dot W_C$ | 106.78 MW |
| **Net mechanical output**, $\dot W_{net}$ | **150.00 MW** |
| Net electrical output at 98 % | 147.00 MW |
| Regenerator duty recovered, $\dot Q_{regen}$ | 161.59 MW |
| Exhaust loss, $\dot Q_{exh}$ | 97.65 MW |
| Intercooler rejection, $\dot Q_{ic}$ | 49.54 MW |

**Overall energy balance check:**

$\dot W_{net} + \dot Q_{exh} + \dot Q_{ic} = \dot Q_{in}$
$150.00 + 97.65 + 49.54 = 297.19\ \text{MW}$
$297.19 \approx 297.18\ \text{MW}$


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# CASE 8 DUAL-PRESSURE COMBINED CYCLE (CCGT)
## ME 414: Power Plant Engineering Manual State-Point Computation

## Case Analysis

Case 8 couples a simple open Brayton (gas turbine) topping cycle to a **dual-pressure** Rankine bottoming cycle linked through a Heat Recovery Steam Generator (HRSG). Unlike Case 4, there is no intercooling, no reheat and no regenerator on the gas side; the regeneration duty is instead performed externally by the HRSG, which recovers the turbine exhaust heat into two separate steam pressure levels.

Two working fluids are therefore involved:

| Loop | Fluid | Property source |
|---|---|---|
| Topping (gas) | Air (air-standard) | **Table A-17**, Ideal-gas properties of air |
| Bottoming (steam) | Water / steam | **Tables A-4, A-5, A-6** |

### Given

**Universal baseline (applies to all groups)**

| Parameter | Value |
|---|---|
| Ambient pressure, $P_1$ | 101.325 kPa |
| Ambient temperature, $T_1$ | 25 °C |
| Turbine isentropic efficiency, $\eta_T$ | 87 % |
| Pump / compressor isentropic efficiency, $\eta_C$, $\eta_P$ | 82 % |
| Generator / mechanical efficiency, $\eta_{gen}$ | 98 % |

**Case 8 specifications**

| Parameter | Value |
|---|---|
| Gas turbine pressure ratio, $r_p$ | 18 : 1 |
| Turbine inlet temperature (TIT) | 1300 °C |
| HP steam | 10.0 MPa, 500 °C |
| LP steam | 1.0 MPa, 250 °C |
| Condenser pressure | 8.0 kPa |
| HRSG dual pinch points, $\Delta T_{pp}$ | 10 °C (both HP and LP) |
| Design target | Total plant power = 450 MW |

### Configuration Assumptions

The guidelines fix the pressures and pinch points but not the internal arrangement, so the following assumptions were adopted. They are the conventional dual-pressure layout, though other arrangements are defensible.

1. **Cascaded feedwater.** One condensate pump lifts all condensate from 8 kPa to 1.0 MPa. The LP drum then acts as the common feedwater tank / deaerator, and a second (HP feed) pump boosts a portion of the saturated liquid from 1.0 MPa to 10.0 MPa. This matters a great deal: if the HP economizer were fed directly with 41 °C condensate, its duty would exceed the gas heat available between the two pinch points and the LP evaporator would be starved, so the arrangement would not close.
2. **Dual-admission steam turbine.** HP steam expands from 10.0 MPa to 1.0 MPa, mixes adiabatically with the LP superheater steam at 1.0 MPa, and the combined flow expands to the condenser.
3. **Air-standard gas loop.** The combustor is treated as an external heat addition to an air stream, so no fuel/air ratio is required.
4. **HRSG surface order** (gas flowing from hot to cold): HP superheater → HP evaporator → LP superheater → HP economizer → LP evaporator → LP economizer → stack. Placing the LP superheater ahead of the HP economizer avoids a temperature crossover.
5. Pressure drops in the HRSG, ducting, condenser and piping are neglected.

## State Point Overview

The cycle requires **14 principal state points** (5 on the gas side, 9 on the water/steam side), plus **2 auxiliary gas states** internal to the HRSG.

| # | Location | Fluid | Fixed by |
|---|---|---|---|
| 1 | Compressor inlet (ambient intake) | Air | $P_1 = 101.325$ kPa, $T_1 = 298$ K |
| 2 | Compressor exit / combustor inlet | Air | $P_2 = 1823.85$ kPa, $\eta_C$ |
| 3 | Gas turbine inlet | Air | $P_3 = P_2$, $T_3 = 1573$ K |
| 4 | Gas turbine exit / HRSG gas inlet | Air | $P_4 = 101.325$ kPa, $\eta_T$ |
| 4a | *(aux)* Gas at HP pinch | Air | $T_{4a} = T_{sat,HP} + 10$ °C |
| 4b | *(aux)* Gas at LP pinch | Air | $T_{4b} = T_{sat,LP} + 10$ °C |
| 5 | HRSG stack exit | Air | HRSG energy balance |
| 6 | Condenser exit / condensate pump inlet | Water | Sat. liquid @ 8 kPa |
| 7 | Condensate pump exit / LP economizer inlet | Water | $P_7 = 1.0$ MPa, $\eta_P$ |
| 8 | LP drum saturated liquid | Water | Sat. liquid @ 1.0 MPa |
| 9 | HP feed pump exit / HP economizer inlet | Water | $P_9 = 10.0$ MPa, $\eta_P$ |
| 10 | HP superheater exit / HP turbine inlet | Steam | 10.0 MPa, 500 °C |
| 11 | LP superheater exit (LP admission) | Steam | 1.0 MPa, 250 °C |
| 12 | HP turbine exit | Steam | $P_{12} = 1.0$ MPa, $\eta_T$ |
| 13 | Mixing chamber exit / LP turbine inlet | Steam | Adiabatic mixing @ 1.0 MPa |
| 14 | LP turbine exit / condenser inlet | Steam | $P_{14} = 8$ kPa, $\eta_T$ |


## Gas Turbine Loop States Computation (Air, Reference used: Table A-17, Wark, K., *Thermodynamics*, 4th ed.)

### State 1: Compressor inlet

$T_1 = 25\,^\circ\text{C} + 273$
$\boxed{T_1 = 298\ \text{K}}$
$\boxed{P_1 = 101.325\ \text{kPa}}$

from Table A-17:

| $T$, K  | $h$, kJ/kg | $P_r$      | $u$, kJ/kg | $v_r$ | $s^\circ$, kJ/kg·K |
|---|---|---|---|---|---|
| **298** | **298.18** | **1.3543** | 212.64     | 631.9 | **1.69528**        |

$\boxed{h_1 = 298.18\ \text{kJ/kg}}$
$\boxed{P_{r1} = 1.3543}$
$\boxed{s_1^\circ = 1.69528\ \text{kJ/kg·K}}$

### State 2: Compressor exit

$r_p = \frac{P_2}{P_1}$
$P_2 = r_p P_1$
$P_2 = 18(101.325)$
$\boxed{P_2 = 1823.85\ \text{kPa}}$

For the isentropic reference state,

$\frac{P_2}{P_1} = \frac{P_{r2s}}{P_{r1}}$
$r_p = \frac{P_{r2s}}{P_{r1}}$
$P_{r2s} = P_{r1} \cdot r_p$
$P_{r2s} = 1.3543 \times 18$
$P_{r2s} = 24.3774$

**Interpolating $h_{2s}$ from $P_{r2s}$ (Table A-17):**

| $T$, K | $h$, kJ/kg | $P_r$ | $s^\circ$ |
|---|---|---|---|
| 660 | 670.47 | 23.13 | 2.50985 |
| - | **680.48** | **24.3774** | - |
| 670 | 681.14 | 24.46 | 2.52589 |

$f = \frac{24.3774 - 23.13}{24.46 - 23.13} = \frac{1.2474}{1.33} = 0.9379$

$h_{2s} = 670.47 + f(681.14 - 670.47)$
$h_{2s} = 670.47 + 0.9379(10.67)$
$h_{2s} = 680.48\ \text{kJ/kg}$

**Isentropic work of compressor:**

$w_{s,C} = h_{2s} - h_1$
$w_{s,C} = (680.48 - 298.18)\ \text{kJ/kg}$
$w_{s,C} = 382.30\ \text{kJ/kg}$

**Actual work of compressor:**

$\eta_C = \frac{\text{Isentropic work }(w_{s,C})}{\text{Actual work }(w_C)}$

$0.82 = \frac{382.30}{w_C}$
$w_C = \frac{382.30}{0.82}$
$w_C = 466.22\ \text{kJ/kg}$

**Solving for $h_2$:**

$w_C = h_2 - h_1$
$h_2 = (466.22 + 298.18)\ \text{kJ/kg}$
$\boxed{h_2 = 764.40\ \text{kJ/kg}}$

**Interpolating $T_2$, $P_{r2}$, $s_2^\circ$ from $h_2$:**

| $T$, K | $h$, kJ/kg | $P_r$ | $s^\circ$ |
|---|---|---|---|
| 740 | 756.44 | 35.50 | 2.63280 |
| **747.33** | **764.40** | **36.857** | **2.64348** |
| 750 | 767.29 | 37.35 | 2.64737 |

$f = \frac{764.40 - 756.44}{767.29 - 756.44} = \frac{7.96}{10.85} = 0.7333$

$T_2 = 740 + f(750-740)$
$T_2 = 740 + 0.7333(10)$
$\boxed{T_2 = 747.33\ \text{K}\ (474.33\,^\circ\text{C})}$

$P_{r2} = 35.50 + f(37.35-35.50)$
$P_{r2} = 35.50 + 0.7333(1.85)$
$\boxed{P_{r2} = 36.857}$

$s_2^\circ = 2.63280 + f(2.64737-2.63280)$
$s_2^\circ = 2.63280 + 0.7333(0.01457)$
$\boxed{s_2^\circ = 2.64348\ \text{kJ/kg·K}}$

### State 3: Gas turbine inlet

$T_3 = 1300\,^\circ\text{C} + 273$
$\boxed{T_3 = 1573\ \text{K}}$

$P_3 = P_2$
$\boxed{P_3 = 1823.85\ \text{kPa}}$

**Interpolating $h_3$, $P_{r3}$, $s_3^\circ$ from $T_3$ (Table A-17):**

| $T$, K | $h$, kJ/kg | $P_r$ | $s^\circ$ |
|---|---|---|---|
| 1560 | 1708.82 | 710.5 | 3.49276 |
| **1573** | **1724.65** | **736.18** | **3.50285** |
| 1580 | 1733.17 | 750.0 | 3.50829 |

$f = \frac{1573 - 1560}{1580 - 1560} = \frac{13}{20} = 0.65$

$h_3 = 1708.82 + f(1733.17 - 1708.82)$
$h_3 = 1708.82 + 0.65(24.35)$
$\boxed{h_3 = 1724.65\ \text{kJ/kg}}$

$P_{r3} = 710.5 + f(750.0 - 710.5)$
$P_{r3} = 710.5 + 0.65(39.5)$
$\boxed{P_{r3} = 736.18}$

$s_3^\circ = 3.49276 + f(3.50829 - 3.49276)$
$s_3^\circ = 3.49276 + 0.65(0.01553)$
$\boxed{s_3^\circ = 3.50285\ \text{kJ/kg·K}}$

### State 4: Gas turbine exit / HRSG gas inlet

$\boxed{P_4 = 101.325\ \text{kPa}}$

For the isentropic reference state,

$\frac{P_{r4s}}{P_{r3}} = \frac{P_4}{P_3}$
$P_{r4s} = P_{r3}\left(\frac{P_4}{P_3}\right)$
$P_{r4s} = 736.18\left(\frac{101.325}{1823.85}\right)$
$P_{r4s} = \frac{736.18}{18}$
$P_{r4s} = 40.899$

**Interpolating $h_{4s}$ from $P_{r4s}$ (Table A-17):**

| $T$, K | $h$, kJ/kg | $P_r$ | $s^\circ$ |
|---|---|---|---|
| 760 | 778.18 | 39.27 | 2.66176 |
| - | **786.90** | **40.899** | - |
| 780 | 800.03 | 43.35 | 2.69013 |

$f = \frac{40.899 - 39.27}{43.35 - 39.27} = \frac{1.629}{4.08} = 0.3992$

$h_{4s} = 778.18 + f(800.03 - 778.18)$
$h_{4s} = 778.18 + 0.3992(21.85)$
$h_{4s} = 786.90\ \text{kJ/kg}$

**Isentropic work of gas turbine:**

$w_{s,GT} = h_3 - h_{4s}$
$w_{s,GT} = (1724.65 - 786.90)\ \text{kJ/kg}$
$w_{s,GT} = 937.75\ \text{kJ/kg}$

**Actual work of gas turbine:**

$\eta_T = \frac{\text{Actual work }(w_{GT})}{\text{Isentropic work }(w_{s,GT})}$

$0.87 = \frac{w_{GT}}{937.75}$
$w_{GT} = 937.75(0.87)$
$w_{GT} = 815.84\ \text{kJ/kg}$

**Solving for $h_4$:**

$w_{GT} = h_3 - h_4$
$h_4 = (1724.65 - 815.84)\ \text{kJ/kg}$
$\boxed{h_4 = 908.81\ \text{kJ/kg}}$

**Interpolating $T_4$, $P_{r4}$, $s_4^\circ$ from $h_4$:**

| $T$, K | $h$, kJ/kg | $P_r$ | $s^\circ$ |
|---|---|---|---|
| 860 | 888.27 | 63.09 | 2.79783 |
| **878.43** | **908.81** | **68.52** | **2.82143** |
| 880 | 910.56 | 68.98 | 2.82344 |

$f = \frac{908.81 - 888.27}{910.56 - 888.27} = \frac{20.54}{22.29} = 0.9214$

$T_4 = 860 + f(880 - 860)$
$T_4 = 860 + 0.9214(20)$
$\boxed{T_4 = 878.43\ \text{K}\ (605.43\,^\circ\text{C})}$

$P_{r4} = 63.09 + f(68.98 - 63.09)$
$P_{r4} = 63.09 + 0.9214(5.89)$
$\boxed{P_{r4} = 68.52}$

$s_4^\circ = 2.79783 + f(2.82344 - 2.79783)$
$s_4^\circ = 2.79783 + 0.9214(0.02561)$
$\boxed{s_4^\circ = 2.82143\ \text{kJ/kg·K}}$

### Gas loop summary (per kg of air)

$q_{in} = h_3 - h_2$
$q_{in} = (1724.65 - 764.40)\ \text{kJ/kg}$
$\boxed{q_{in} = 960.25\ \text{kJ/kg}}$

$w_{net,GT} = w_{GT} - w_C$
$w_{net,GT} = (815.84 - 466.22)\ \text{kJ/kg}$
$\boxed{w_{net,GT} = 349.62\ \text{kJ/kg}}$

## Steam Loop and HRSG (Steam, Reference used: Çengel, Y. A., and Boles, M. A., *Thermodynamics: An Engineering Approach*, Tables A-4, A-5, A-6, A-7)

### Saturation data required

**At 8.0 kPa (Table A-5, interpolated between 7.5 and 10 kPa):**

| $P$, kPa | $T_{sat}$, °C | $v_f$ | $v_g$ | $h_f$ | $h_{fg}$ | $s_f$ | $s_{fg}$ |
|---|---|---|---|---|---|---|---|
| 7.5 | 40.29 | 0.001008 | 19.233 | 168.75 | 2405.3 | 0.5763 | 7.6738 |
| **8.0** | **41.39** | **0.0010084** | **18.3204** | **173.36** | **2402.66** | **0.59088** | **7.63896** |
| 10 | 45.81 | 0.001010 | 14.670 | 191.81 | 2392.1 | 0.6492 | 7.4996 |

$f = \frac{8.0 - 7.5}{10 - 7.5} = \frac{0.5}{2.5} = 0.2$

$T_{sat} = 40.29 + f(45.81 - 40.29)$
$T_{sat} = 40.29 + 0.2(5.52)$
$T_{sat} = 41.39\,^\circ\text{C}$

$v_f = 0.001008 + f(0.001010 - 0.001008)$
$v_f = 0.001008 + 0.2(0.000002)$
$v_f = 0.0010084\ \text{m}^3/\text{kg}$

$v_g = 19.233 + f(14.670 - 19.233)$
$v_g = 19.233 + 0.2(-4.563)$
$v_g = 18.3204\ \text{m}^3/\text{kg}$

$h_f = 168.75 + f(191.81 - 168.75)$
$h_f = 168.75 + 0.2(23.06)$
$h_f = 173.36\ \text{kJ/kg}$

$h_{fg} = 2405.3 + f(2392.1 - 2405.3)$
$h_{fg} = 2405.3 + 0.2(-13.2)$
$h_{fg} = 2402.66\ \text{kJ/kg}$

$s_f = 0.5763 + f(0.6492 - 0.5763)$
$s_f = 0.5763 + 0.2(0.0729)$
$s_f = 0.59088\ \text{kJ/kg·K}$

$s_{fg} = 7.6738 + f(7.4996 - 7.6738)$
$s_{fg} = 7.6738 + 0.2(-0.1742)$
$s_{fg} = 7.63896\ \text{kJ/kg·K}$

**At 1.0 MPa (Table A-5, direct read):** $T_{sat} = 179.88\,^\circ\text{C}$, $v_f = 0.001127$, $h_f = 762.51$, $h_{fg} = 2014.6$, $h_g = 2777.1$, $s_f = 2.1381$, $s_g = 6.5850$

**At 10.0 MPa (Table A-5, direct read):** $T_{sat} = 311.00\,^\circ\text{C}$, $h_f = 1407.8$, $h_{fg} = 1317.6$, $h_g = 2725.5$, $s_f = 3.3603$, $s_g = 5.6159$

### State 6: Condenser exit (saturated liquid @ 8 kPa)

$\boxed{P_6 = 8.0\ \text{kPa}}$

from Table A-5, interpolated at $P_6 = 8.0$ kPa:

$\boxed{T_6 = 41.39\,^\circ\text{C}}$
$\boxed{h_6 = h_f = 173.36\ \text{kJ/kg}}$
$\boxed{v_6 = v_f = 0.0010084\ \text{m}^3/\text{kg}}$
$\boxed{s_6 = s_f = 0.59088\ \text{kJ/kg·K}}$
$\boxed{x_6 = 0}$

### State 7: Condensate pump exit (8 kPa → 1.0 MPa)

$\boxed{P_7 = 1.0\ \text{MPa}}$

**Isentropic work of condensate pump:**

$w_{s,P1} = v_6(P_7 - P_6)$
$w_{s,P1} = 0.0010084(1000 - 8)$
$w_{s,P1} = 0.0010084(992)$
$w_{s,P1} = 1.0003\ \text{kJ/kg}$

**Actual work of condensate pump:**

$\eta_P = \frac{\text{Isentropic work }(w_{s,P1})}{\text{Actual work }(w_{P1})}$

$0.82 = \frac{1.0003}{w_{P1}}$
$w_{P1} = \frac{1.0003}{0.82}$
$w_{P1} = 1.2199\ \text{kJ/kg}$

**Solving for $h_7$:**

$w_{P1} = h_7 - h_6$
$h_7 = (1.22 + 173.36)\ \text{kJ/kg}$
$\boxed{h_7 = 174.58\ \text{kJ/kg}}$

**Check using the compressed-liquid approximation, $h \approx h_f(T) + v_f(P - P_{sat})$:**

$h_f(T_7) = h_7 - v_f(P_7 - P_{sat})$
$h_f(T_7) = 174.58 - 0.0010084(1000 - 8)$
$h_f(T_7) = (174.58 - 1.00)\ \text{kJ/kg}$
$h_f(T_7) = 173.58\ \text{kJ/kg}$

**Interpolating $T_7$, $s_7$ from $h_f$ (Table A-4):**

| $T$, °C | $v_f$, m³/kg | $h_f$, kJ/kg | $s_f$, kJ/kg·K |
|---|---|---|---|
| 40 | 0.001008 | 167.53 | 0.5724 |
| **41.45** | **0.0010086** | **173.58** | **0.5916** |
| 45 | 0.001010 | 188.43 | 0.6386 |

$f = \frac{173.58 - 167.53}{188.43 - 167.53} = \frac{6.05}{20.90} = 0.2895$

$T_7 = 40 + f(45 - 40)$
$T_7 = 40 + 0.2895(5)$
$\boxed{T_7 = 41.45\,^\circ\text{C}}$

$v_7 = 0.001008 + f(0.001010 - 0.001008)$
$v_7 = 0.001008 + 0.2895(0.000002)$
$\boxed{v_7 = 0.0010086\ \text{m}^3/\text{kg}}$

$s_7 = 0.5724 + f(0.6386 - 0.5724)$
$s_7 = 0.5724 + 0.2895(0.0662)$
$\boxed{s_7 = 0.5916\ \text{kJ/kg·K}}$

### State 8: LP drum saturated liquid (1.0 MPa)

The condensate is heated in the LP economizer to saturation at the LP drum pressure.

$\boxed{P_8 = 1.0\ \text{MPa}}$

from Table A-5, direct read at $P = 1.0$ MPa:

$\boxed{T_8 = 179.88\,^\circ\text{C}}$
$\boxed{h_8 = h_f = 762.51\ \text{kJ/kg}}$
$\boxed{v_8 = v_f = 0.001127\ \text{m}^3/\text{kg}}$
$\boxed{s_8 = s_f = 2.1381\ \text{kJ/kg·K}}$
$\boxed{x_8 = 0}$

### State 9: HP feed pump exit (1.0 MPa → 10.0 MPa)

$\boxed{P_9 = 10.0\ \text{MPa}}$

**Isentropic work of HP feed pump:**

$w_{s,P2} = v_8(P_9 - P_8)$
$w_{s,P2} = 0.001127(10000 - 1000)$
$w_{s,P2} = 0.001127(9000)$
$w_{s,P2} = 10.143\ \text{kJ/kg}$

**Actual work of HP feed pump:**

$\eta_P = \frac{\text{Isentropic work }(w_{s,P2})}{\text{Actual work }(w_{P2})}$

$0.82 = \frac{10.143}{w_{P2}}$
$w_{P2} = \frac{10.143}{0.82}$
$w_{P2} = 12.370\ \text{kJ/kg}$

**Solving for $h_9$:**

$w_{P2} = h_9 - h_8$
$h_9 = (12.37 + 762.51)\ \text{kJ/kg}$
$\boxed{h_9 = 774.88\ \text{kJ/kg}}$

**Interpolating $T_9$, $v_9$, $s_9$ from $h_9$ (Table A-7, $P = 10$ MPa):**

| $T$, °C | $v$, m³/kg | $u$, kJ/kg | $h$, kJ/kg | $s$, kJ/kg·K |
|---|---|---|---|---|
| 180 | 0.0011200 | 756.48 | 767.68 | 2.1271 |
| **181.63** | **0.0011223** | **763.66** | **774.88** | **2.14265** |
| 200 | 0.0011482 | 844.32 | 855.80 | 2.3174 |

$f = \frac{774.88 - 767.68}{855.80 - 767.68} = \frac{7.20}{88.12} = 0.0817$

$T_9 = 180 + f(200 - 180)$
$T_9 = 180 + 0.0817(20)$
$\boxed{T_9 = 181.63\,^\circ\text{C}}$

$v_9 = 0.0011200 + f(0.0011482 - 0.0011200)$
$v_9 = 0.0011200 + 0.0817(0.0000282)$
$\boxed{v_9 = 0.0011223\ \text{m}^3/\text{kg}}$

$s_9 = 2.1271 + f(2.3174 - 2.1271)$
$s_9 = 2.1271 + 0.0817(0.1903)$
$\boxed{s_9 = 2.14265\ \text{kJ/kg·K}}$

### State 10: HP superheater exit / HP turbine inlet (10.0 MPa, 500 °C)

from Table A-6, direct read at $P = 10.0$ MPa (311.00 °C), $T = 500\,^\circ\text{C}$:

| $P$, MPa | $T$, °C | $v$, m³/kg | $u$, kJ/kg | $h$, kJ/kg | $s$, kJ/kg·K |
|---|---|---|---|---|---|
| **10.0** | **500** | **0.032811** | **3047.0** | **3375.1** | **6.5995** |
$\boxed{P_{10} = 10.0\ \text{MPa}}$
$\boxed{T_{10} = 500\,^\circ\text{C}}$
$\boxed{v_{10} = 0.032811\ \text{m}^3/\text{kg}}$
$\boxed{h_{10} = 3375.1\ \text{kJ/kg}}$
$\boxed{s_{10} = 6.5995\ \text{kJ/kg·K}}$

### State 11: LP superheater exit / LP admission (1.0 MPa, 250 °C)

from Table A-6, direct read at $P = 1.00$ MPa (179.88 °C), $T = 250\,^\circ\text{C}$:

| $P$, MPa | $T$, °C | $v$, m³/kg | $u$, kJ/kg | $h$, kJ/kg | $s$, kJ/kg·K |
|---|---|---|---|---|---|
| **1.00** | **250** | **0.23275** | **2710.4** | **2943.1** | **6.9265** |
$\boxed{P_{11} = 1.0\ \text{MPa}}$
$\boxed{T_{11} = 250\,^\circ\text{C}}$
$\boxed{v_{11} = 0.23275\ \text{m}^3/\text{kg}}$
$\boxed{h_{11} = 2943.1\ \text{kJ/kg}}$
$\boxed{s_{11} = 6.9265\ \text{kJ/kg·K}}$

### HRSG Pinch-Point Analysis

Let the steam-to-gas mass ratios be

$y_{HP} = \frac{\dot m_{HP}}{\dot m_{gas}}, \qquad y_{LP} = \frac{\dot m_{LP}}{\dot m_{gas}}$

#### Auxiliary state 4a: gas at the HP pinch

$T_{4a} = T_{sat,HP} + \Delta T_{pp}$
$T_{4a} = 311.00 + 10$
$T_{4a} = 321.00\,^\circ\text{C}$
$T_{4a} = 321.00 + 273$
$\boxed{T_{4a} = 594.00\ \text{K}}$

**Interpolating $h_{4a}$, $P_{r4a}$, $s_{4a}^\circ$ from $T_{4a}$ (Table A-17):**

| $T$, K | $h$, kJ/kg | $P_r$ | $s^\circ$ |
|---|---|---|---|
| 590 | 596.52 | 15.31 | 2.39140 |
| **594.00** | **600.72** | **15.698** | **2.39845** |
| 600 | 607.02 | 16.28 | 2.40902 |

$f = \frac{594.00 - 590}{600 - 590} = \frac{4.00}{10} = 0.40$

$h_{4a} = 596.52 + f(607.02 - 596.52)$
$h_{4a} = 596.52 + 0.40(10.50)$
$\boxed{h_{4a} = 600.72\ \text{kJ/kg}}$

$P_{r4a} = 15.31 + f(16.28 - 15.31)$
$P_{r4a} = 15.31 + 0.40(0.97)$
$\boxed{P_{r4a} = 15.698}$

$s_{4a}^\circ = 2.39140 + f(2.40902 - 2.39140)$
$s_{4a}^\circ = 2.39140 + 0.40(0.01762)$
$\boxed{s_{4a}^\circ = 2.39845\ \text{kJ/kg·K}}$

#### Auxiliary state 4b: gas at the LP pinch

$T_{4b} = T_{sat,LP} + \Delta T_{pp}$
$T_{4b} = 179.88 + 10$
$T_{4b} = 189.88\,^\circ\text{C}$
$T_{4b} = 189.88 + 273$
$\boxed{T_{4b} = 462.88\ \text{K}}$

**Interpolating $h_{4b}$, $P_{r4b}$, $s_{4b}^\circ$ from $T_{4b}$ (Table A-17):**

| $T$, K | $h$, kJ/kg | $P_r$ | $s^\circ$ |
|---|---|---|---|
| 460 | 462.02 | 6.245 | 2.13407 |
| **462.88** | **464.96** | **6.388** | **2.14040** |
| 470 | 472.24 | 6.742 | 2.15604 |

$f = \frac{462.88 - 460}{470 - 460} = \frac{2.88}{10} = 0.288$

$h_{4b} = 462.02 + f(472.24 - 462.02)$
$h_{4b} = 462.02 + 0.288(10.22)$
$\boxed{h_{4b} = 464.96\ \text{kJ/kg}}$

$P_{r4b} = 6.245 + f(6.742 - 6.245)$
$P_{r4b} = 6.245 + 0.288(0.497)$
$\boxed{P_{r4b} = 6.388}$

$s_{4b}^\circ = 2.13407 + f(2.15604 - 2.13407)$
$s_{4b}^\circ = 2.13407 + 0.288(0.02197)$
$\boxed{s_{4b}^\circ = 2.14040\ \text{kJ/kg·K}}$

#### Equation 1: HP superheater + HP evaporator (gas from 4 to 4a)

Energy balance, per kg of gas:

$y_{HP}(h_{10} - h_{f,HP}) = h_4 - h_{4a}$
$y_{HP}(3375.1 - 1407.8) = 908.81 - 600.72$
$y_{HP}(1967.3) = 308.09$
$y_{HP} = \frac{308.09}{1967.3}$
$\boxed{y_{HP} = 0.15660\ \text{kg HP steam / kg gas}}$

#### Equation 2: LP superheater + HP economizer + LP evaporator (gas from 4a to 4b)

Heat released by the gas over this stretch:

$q_{avail} = h_{4a} - h_{4b}$
$q_{avail} = (600.72 - 464.96)\ \text{kJ/kg gas}$
$q_{avail} = 135.76\ \text{kJ/kg gas}$

HP economizer duty, heating HP feedwater from state 9 to saturation at 10 MPa:

$q_{econ,HP} = y_{HP}(h_{f,HP} - h_9)$
$q_{econ,HP} = 0.15660(1407.8 - 774.88)$
$q_{econ,HP} = 0.15660(632.92)$
$q_{econ,HP} = 99.12\ \text{kJ/kg gas}$

The balance goes to the LP superheater and LP evaporator:

$q_{avail} - q_{econ,HP} = y_{LP}\big[(h_{11} - h_{g,LP}) + (h_{g,LP} - h_{f,LP})\big]$
$q_{avail} - q_{econ,HP} = y_{LP}(h_{11} - h_{f,LP})$
$135.76 - 99.12 = y_{LP}(2943.1 - 762.51)$
$36.64 = y_{LP}(2180.59)$
$y_{LP} = \frac{36.64}{2180.59}$
$\boxed{y_{LP} = 0.01680\ \text{kg LP steam / kg gas}}$

Total steam ratio:

$y_{tot} = y_{HP} + y_{LP}$
$y_{tot} = 0.15660 + 0.01680$
$\boxed{y_{tot} = 0.17340\ \text{kg steam / kg gas}}$

### State 5: Stack exit (LP economizer outlet)

All condensate passes through the LP economizer, since the HP feed is drawn from the LP drum:

$q_{econ,LP} = (y_{HP} + y_{LP})(h_8 - h_7)$
$q_{econ,LP} = 0.17340(762.51 - 174.58)$
$q_{econ,LP} = 0.17340(587.93)$
$q_{econ,LP} = 101.95\ \text{kJ/kg gas}$

$h_5 = h_{4b} - q_{econ,LP}$
$h_5 = (464.96 - 101.95)\ \text{kJ/kg}$
$\boxed{h_5 = 363.01\ \text{kJ/kg}}$

**Interpolating $T_5$, $P_{r5}$, $s_5^\circ$ from $h_5$ (Table A-17):**

| $T$, K | $h$, kJ/kg | $P_r$ | $s^\circ$ |
|---|---|---|---|
| 360 | 360.58 | 2.626 | 1.88543 |
| **362.41** | **363.01** | **2.690** | **1.89210** |
| 370 | 370.67 | 2.892 | 1.91313 |

$f = \frac{363.01 - 360.58}{370.67 - 360.58} = \frac{2.43}{10.09} = 0.2408$

$T_5 = 360 + f(370 - 360)$
$T_5 = 360 + 0.2408(10)$
$\boxed{T_5 = 362.41\ \text{K}\ (89.41\,^\circ\text{C})}$

$P_{r5} = 2.626 + f(2.892 - 2.626)$
$P_{r5} = 2.626 + 0.2408(0.266)$
$\boxed{P_{r5} = 2.690}$

$s_5^\circ = 1.88543 + f(1.91313 - 1.88543)$
$s_5^\circ = 1.88543 + 0.2408(0.02770)$
$\boxed{s_5^\circ = 1.89210\ \text{kJ/kg·K}}$

## Steam Turbine Expansion

### State 12: HP turbine exit (1.0 MPa)

$\boxed{P_{12} = 1.0\ \text{MPa}}$

For the isentropic reference state,

$s_{12s} = s_{10}$
$s_{12s} = 6.5995\ \text{kJ/kg·K}$

Checking the phase at 1.0 MPa:

$s_g = 6.5850\ \text{kJ/kg·K}$
$s_{12s} = 6.5995 > s_g$

so the isentropic exit is slightly **superheated**.

**Interpolating $h_{12s}$ from $s_{12s}$ (Table A-6, $P = 1.00$ MPa):**

| $T$, °C | $h$, kJ/kg | $s$, kJ/kg·K |
|---|---|---|
| Sat. (179.88) | 2777.1 | 6.5850 |
| - | **2783.81** | **6.5995** |
| 200 | 2828.3 | 6.6956 |

$f = \frac{6.5995 - 6.5850}{6.6956 - 6.5850} = \frac{0.0145}{0.1106} = 0.1311$

$h_{12s} = 2777.1 + f(2828.3 - 2777.1)$
$h_{12s} = 2777.1 + 0.1311(51.2)$
$h_{12s} = 2783.81\ \text{kJ/kg}$

**Isentropic work of HP turbine:**

$w_{s,HPT} = h_{10} - h_{12s}$
$w_{s,HPT} = (3375.1 - 2783.81)\ \text{kJ/kg}$
$w_{s,HPT} = 591.29\ \text{kJ/kg}$

**Actual work of HP turbine:**

$\eta_T = \frac{\text{Actual work }(w_{HPT})}{\text{Isentropic work }(w_{s,HPT})}$

$0.87 = \frac{w_{HPT}}{591.29}$
$w_{HPT} = 591.29(0.87)$
$w_{HPT} = 514.42\ \text{kJ/kg}$

**Solving for $h_{12}$:**

$w_{HPT} = h_{10} - h_{12}$
$h_{12} = (3375.1 - 514.42)\ \text{kJ/kg}$
$\boxed{h_{12} = 2860.68\ \text{kJ/kg}}$

**Interpolating $T_{12}$, $v_{12}$, $s_{12}$ from $h_{12}$ (Table A-6, $P = 1.00$ MPa):**

| $T$, °C | $v$, m³/kg | $h$, kJ/kg | $s$, kJ/kg·K |
|---|---|---|---|
| 200 | 0.20602 | 2828.3 | 6.6956 |
| **214.11** | **0.21356** | **2860.68** | **6.76074** |
| 250 | 0.23275 | 2943.1 | 6.9265 |

$f = \frac{2860.68 - 2828.3}{2943.1 - 2828.3} = \frac{32.38}{114.8} = 0.2821$

$T_{12} = 200 + f(250 - 200)$
$T_{12} = 200 + 0.2821(50)$
$\boxed{T_{12} = 214.11\,^\circ\text{C}}$

$v_{12} = 0.20602 + f(0.23275 - 0.20602)$
$v_{12} = 0.20602 + 0.2821(0.02673)$
$\boxed{v_{12} = 0.21356\ \text{m}^3/\text{kg}}$

$s_{12} = 6.6956 + f(6.9265 - 6.6956)$
$s_{12} = 6.6956 + 0.2821(0.2309)$
$\boxed{s_{12} = 6.76074\ \text{kJ/kg·K}}$

**Degree of superheat at exit:**

$\Delta T_{sh} = T_{12} - T_{sat}\big|_{1.0\ \text{MPa}}$
$\Delta T_{sh} = 214.11 - 179.88$
$\boxed{\Delta T_{sh} = 34.23\,^\circ\text{C}}$

### State 13: Mixing chamber exit / LP turbine inlet (1.0 MPa)

$\boxed{P_{13} = 1.0\ \text{MPa}}$

Adiabatic mixing of the HP turbine exhaust with the LP admission steam:

$\dot m_{HP} h_{12} + \dot m_{LP} h_{11} = (\dot m_{HP} + \dot m_{LP}) h_{13}$

Dividing through by $\dot m_{gas}$:

$h_{13} = \frac{y_{HP} h_{12} + y_{LP} h_{11}}{y_{HP} + y_{LP}}$
$h_{13} = \frac{0.15660(2860.68) + 0.01680(2943.1)}{0.17340}$
$h_{13} = \frac{447.98 + 49.44}{0.17340}$
$h_{13} = \frac{497.42}{0.17340}$
$\boxed{h_{13} = 2868.63\ \text{kJ/kg}}$

**Interpolating $T_{13}$, $v_{13}$, $s_{13}$ from $h_{13}$ (Table A-6, $P = 1.00$ MPa):**

| $T$, °C | $v$, m³/kg | $h$, kJ/kg | $s$, kJ/kg·K |
|---|---|---|---|
| 200 | 0.20602 | 2828.3 | 6.6956 |
| **217.56** | **0.21541** | **2868.63** | **6.77672** |
| 250 | 0.23275 | 2943.1 | 6.9265 |

$f = \frac{2868.63 - 2828.3}{2943.1 - 2828.3} = \frac{40.33}{114.8} = 0.3513$

$T_{13} = 200 + f(250 - 200)$
$T_{13} = 200 + 0.3513(50)$
$\boxed{T_{13} = 217.56\,^\circ\text{C}}$

$v_{13} = 0.20602 + f(0.23275 - 0.20602)$
$v_{13} = 0.20602 + 0.3513(0.02673)$
$\boxed{v_{13} = 0.21541\ \text{m}^3/\text{kg}}$

$s_{13} = 6.6956 + f(6.9265 - 6.6956)$
$s_{13} = 6.6956 + 0.3513(0.2309)$
$\boxed{s_{13} = 6.77672\ \text{kJ/kg·K}}$

**Degree of superheat at the LP turbine inlet:**

$\Delta T_{sh} = T_{13} - T_{sat}\big|_{1.0\ \text{MPa}}$
$\Delta T_{sh} = 217.56 - 179.88$
$\boxed{\Delta T_{sh} = 37.68\,^\circ\text{C}}$

### State 14: LP turbine exit (8 kPa)

$\boxed{P_{14} = 8\ \text{kPa}}$

For the isentropic reference state,

$s_{14s} = s_{13}$
$s_{14s} = 6.77672\ \text{kJ/kg·K}$

Checking the phase at 8 kPa:

$s_f = 0.59088 < s_{14s} = 6.77672 < s_g = 8.22984$

so the isentropic exit is a **saturated mixture**.

**Isentropic exit quality:**

$s_{14s} = s_f + x_{14s} s_{fg}$
$x_{14s} = \frac{s_{14s} - s_f}{s_{fg}}$
$x_{14s} = \frac{6.77672 - 0.59088}{7.63896}$
$x_{14s} = \frac{6.18584}{7.63896}$
$x_{14s} = 0.8098$

$h_{14s} = h_f + x_{14s} h_{fg}$
$h_{14s} = 173.36 + 0.8098(2402.66)$
$h_{14s} = 173.36 + 1945.67$
$h_{14s} = 2119.03\ \text{kJ/kg}$

**Isentropic work of LP turbine:**

$w_{s,LPT} = h_{13} - h_{14s}$
$w_{s,LPT} = (2868.63 - 2119.03)\ \text{kJ/kg}$
$w_{s,LPT} = 749.60\ \text{kJ/kg}$

**Actual work of LP turbine:**

$\eta_T = \frac{\text{Actual work }(w_{LPT})}{\text{Isentropic work }(w_{s,LPT})}$

$0.87 = \frac{w_{LPT}}{749.60}$
$w_{LPT} = 749.60(0.87)$
$w_{LPT} = 652.15\ \text{kJ/kg}$

**Solving for $h_{14}$:**

$w_{LPT} = h_{13} - h_{14}$
$h_{14} = (2868.63 - 652.15)\ \text{kJ/kg}$
$\boxed{h_{14} = 2216.48\ \text{kJ/kg}}$

**Actual exit quality:**

$h_{14} = h_f + x_{14} h_{fg}$
$x_{14} = \frac{h_{14} - h_f}{h_{fg}}$
$x_{14} = \frac{2216.48 - 173.36}{2402.66}$
$x_{14} = \frac{2043.12}{2402.66}$
$\boxed{x_{14} = 0.8504}$

$s_{14} = s_f + x_{14} s_{fg}$
$s_{14} = 0.59088 + 0.8504(7.63896)$
$s_{14} = 0.59088 + 6.49617$
$\boxed{s_{14} = 7.08705\ \text{kJ/kg·K}}$

Since state 14 is a saturated mixture at 8 kPa, its temperature is the saturation temperature at that pressure:

$T_{14} = T_{sat}\big|_{8\ \text{kPa}}$
$\boxed{T_{14} = 41.39\,^\circ\text{C}}$

$v_{14} = v_f + x_{14}(v_g - v_f)$
$v_{14} = 0.0010084 + 0.8504(18.3204 - 0.0010084)$
$v_{14} = 0.0010084 + 0.8504(18.3194)$
$v_{14} = 0.0010084 + 15.5788$
$\boxed{v_{14} = 15.5798\ \text{m}^3/\text{kg}}$

## State Point Summary Table

### Gas side (air)

| State | Location | $P$, kPa | $T$, K | $T$, °C | $h$, kJ/kg | $P_r$ | $s^\circ$, kJ/kg·K |
|---|---|---|---|---|---|---|---|
| 1 | Compressor inlet | 101.325 | 298.00 | 25.00 | 298.18 | 1.3543 | 1.69528 |
| 2 | Compressor exit | 1823.85 | 747.33 | 474.33 | 764.40 | 36.857 | 2.64348 |
| 3 | GT inlet | 1823.85 | 1573.00 | 1300.00 | 1724.65 | 736.18 | 3.50285 |
| 4 | GT exit / HRSG in | 101.325 | 878.43 | 605.43 | 908.81 | 68.52 | 2.82143 |
| 4a | HP pinch (aux) | 101.325 | 594.00 | 321.00 | 600.72 | 15.698 | 2.39845 |
| 4b | LP pinch (aux) | 101.325 | 462.88 | 189.88 | 464.96 | 6.388 | 2.14040 |
| 5 | Stack exit | 101.325 | 362.41 | 89.41 | 363.01 | 2.690 | 1.89210 |

### Water / steam side

| State | Location | $P$, MPa | $T$, °C | $h$, kJ/kg | $s$, kJ/kg·K | $v$, m³/kg | $x$ |
|---|---|---|---|---|---|---|---|
| 6 | Condenser exit | 0.008 | 41.39 | 173.36 | 0.59088 | 0.0010084 | 0.000 |
| 7 | Cond. pump exit | 1.000 | 41.45 | 174.58 | 0.59160 | 0.0010086 | sub-cooled |
| 8 | LP drum sat. liquid | 1.000 | 179.88 | 762.51 | 2.13810 | 0.001127 | 0.000 |
| 9 | HP feed pump exit | 10.000 | 181.63 | 774.88 | 2.14265 | 0.0011223 | sub-cooled |
| 10 | HP steam (HPT in) | 10.000 | 500.00 | 3375.10 | 6.59950 | 0.032811 | superheated |
| 11 | LP steam (admission) | 1.000 | 250.00 | 2943.10 | 6.92650 | 0.23275 | superheated |
| 12 | HPT exit | 1.000 | 214.11 | 2860.68 | 6.76074 | 0.21356 | superheated |
| 13 | Mixing exit / LPT in | 1.000 | 217.56 | 2868.63 | 6.77672 | 0.21541 | superheated |
| 14 | LPT exit | 0.008 | 41.39 | 2216.48 | 7.08705 | 15.5798 | 0.8504 |

## Cycle Performance

### Specific quantities (per kg of gas)

**Gas turbine loop**

$w_C = 466.22\ \text{kJ/kg gas}$
$w_{GT} = 815.84\ \text{kJ/kg gas}$
$w_{net,GT} = 349.62\ \text{kJ/kg gas}$

**Steam turbine work**

$w_{HPT,gas} = y_{HP}(w_{HPT})$
$w_{HPT,gas} = 0.15660(514.42)$
$w_{HPT,gas} = 80.56\ \text{kJ/kg gas}$

$w_{LPT,gas} = y_{tot}(w_{LPT})$
$w_{LPT,gas} = 0.17340(652.15)$
$w_{LPT,gas} = 113.08\ \text{kJ/kg gas}$

$w_{ST} = w_{HPT,gas} + w_{LPT,gas}$
$w_{ST} = 80.56 + 113.08$
$w_{ST} = 193.64\ \text{kJ/kg gas}$

**Pump work**

$w_{P1,gas} = y_{tot}(w_{P1})$
$w_{P1,gas} = 0.17340(1.2199)$
$w_{P1,gas} = 0.2115\ \text{kJ/kg gas}$

$w_{P2,gas} = y_{HP}(w_{P2})$
$w_{P2,gas} = 0.15660(12.370)$
$w_{P2,gas} = 1.9371\ \text{kJ/kg gas}$

$w_{pumps} = 0.2115 + 1.9371$
$w_{pumps} = 2.15\ \text{kJ/kg gas}$

**Net steam cycle work**

$w_{net,ST} = w_{ST} - w_{pumps}$
$w_{net,ST} = 193.64 - 2.15$
$\boxed{w_{net,ST} = 191.49\ \text{kJ/kg gas}}$

**Combined**

$w_{net,total} = w_{net,GT} + w_{net,ST}$
$w_{net,total} = 349.62 + 191.49$
$\boxed{w_{net,total} = 541.11\ \text{kJ/kg gas}}$

$w_{elec} = \eta_{gen}\,w_{net,total}$
$w_{elec} = 0.98(541.11)$
$\boxed{w_{elec} = 530.29\ \text{kJ/kg gas}}$

### Thermal efficiency

$\eta_{th} = \frac{w_{net,total}}{q_{in}}$
$\eta_{th} = \frac{541.11}{960.25}$
$\boxed{\eta_{th} = 0.5635 = 56.35\,\%}$

$\eta_{plant} = \frac{w_{elec}}{q_{in}}$
$\eta_{plant} = \frac{530.29}{960.25}$
$\boxed{\eta_{plant} = 0.5522 = 55.22\,\%}$

### Sizing to the 450 MW design target

Taking the target as net electrical output at the generator terminals:

$\dot m_{gas} = \frac{\dot W_{elec}}{w_{elec}}$
$\dot m_{gas} = \frac{450{,}000\ \text{kW}}{530.29\ \text{kJ/kg}}$
$\boxed{\dot m_{gas} = 848.59\ \text{kg/s}}$

$\dot m_{HP} = y_{HP}\,\dot m_{gas}$
$\dot m_{HP} = 0.15660(848.59)$
$\boxed{\dot m_{HP} = 132.89\ \text{kg/s}}$

$\dot m_{LP} = y_{LP}\,\dot m_{gas}$
$\dot m_{LP} = 0.01680(848.59)$
$\boxed{\dot m_{LP} = 14.26\ \text{kg/s}}$

$\dot m_{steam,total} = 132.89 + 14.26$
$\boxed{\dot m_{steam,total} = 147.15\ \text{kg/s}}$

### Plant energy summary

$\dot Q_{in} = \dot m_{gas}\,q_{in}$
$\dot Q_{in} = 848.59(960.25)$
$\boxed{\dot Q_{in} = 814{,}859\ \text{kW} = 814.86\ \text{MW}}$

$\dot Q_{cond} = \dot m_{steam,total}(h_{14} - h_6)$
$\dot Q_{cond} = 147.15(2216.48 - 173.36)$
$\dot Q_{cond} = 147.15(2043.12)$
$\boxed{\dot Q_{cond} = 300{,}645\ \text{kW} = 300.65\ \text{MW}}$

$\dot Q_{stack} = \dot m_{gas}(h_5 - h_1)$
$\dot Q_{stack} = 848.59(363.01 - 298.18)$
$\dot Q_{stack} = 848.59(64.83)$
$\boxed{\dot Q_{stack} = 55{,}014\ \text{kW} = 55.01\ \text{MW}}$

| Quantity | Value |
|---|---|
| Heat input (combustor), $\dot Q_{in}$ | 814.86 MW |
| Gas turbine net electrical | 290.75 MW (64.6 %) |
| Steam turbine net electrical | 159.25 MW (35.4 %) |
| **Total net electrical** | **450.00 MW** |
| Generator / mechanical losses | 9.18 MW |
| Heat rejected in condenser, $\dot Q_{cond}$ | 300.65 MW |
| Stack loss, $\dot Q_{stack}$ | 55.01 MW |

**Overall energy balance check:**

$\dot W_{net,mech} + \dot Q_{cond} + \dot Q_{stack} = \dot Q_{in}$
$459.18 + 300.65 + 55.01 = 814.84\ \text{MW}$
$814.84 \approx 814.86\ \text{MW}$

