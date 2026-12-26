---
type: reviewer
area: "Power and Industrial Plant Engineering"
subject: Air-conditioning and Ventilation Systems
topic: "Air conditioning systems & loads"
drill: acv-hvac-system-configurations-unitary
board-subject: PIPE
tags:
  - air-conditioning-and-ventilation
  - reviewer
  - hvac-systems
  - unitary-dx
  - cav-vav
  - chilled-water-hydronics
---

# HVAC System Configurations - Unitary, All-Air (CAV and VAV), and Chilled-Water Hydronics - Reviewer

> [!abstract] What this lesson asks for
> - Classify HVAC distribution (unitary/DX, all-air, all-water, air-water) and compare air-duct vs. chilled-water pipe area.
> - Convert $\text{COP}$, $\text{EER}$, $\text{SEER}$, $\text{CSPF}$, and $\text{kW/TR}$; size window units; apply PSME Code rules.
> - Size AHU coil face area, multi-row bypass factor, and return-air face-and-bypass splits.
> - Solve CAV terminal-reheat penalties, dual-duct mixing splits, VAV VFD fan power, and damper throttling loss.
> - Compare 2-pipe vs. 4-pipe FCUs, solve induction-unit balances, size central chiller flows, and compute AHRI 550/590 IPLV.

Full treatment, derivations, and worked steps: [[HVAC System Configurations - Unitary, All-Air (CAV and VAV), and Chilled-Water Hydronics]].

## 1. Terms

| Class | Fluid to Zone | Applications | Advantage / Limitation |
| :---- | :---- | :---- | :---- |
| **Unitary / DX** | Refrigerant to local coil | Homes, classrooms, shops | Lowest first cost / limited OA filtration |
| **All-Air (CAV/VAV)** | Conditioned air only | Offices, malls, hospitals | Central maintenance, economizer / large duct shafts |
| **All-Water (FCU)** | Chilled or hot water | Hotels, condos, perimeter | Small risers, room control / ceiling pans, separate OA |
| **Air-Water** | Primary OA + CHW pipes | High-rise perimeter, hospitals | Compact pipes + dry OA / two networks to balance |

![[hvac-sys-01-distribution-classification.webp|420]]
*Four HVAC distribution classes and conduit area ratio for 100 kW cooling. Stoecker & Jones Ch. 5 & Ch. 7.*

- **Water vs. air capacity:** At equal $\Delta T$, water holds about $3{,}470\times$ more heat per unit volume than air, so an air duct needs roughly $580\times$ the cross-sectional area of a chilled-water pipe at typical velocities.
- **Unitary / DX types:** **Window units** (self-contained through-wall cabinet), **split / multi-split** (outdoor condenser serving 1 to 5 indoor coils), **packaged RTU** (roof cabinet with economizer), and **VRF / VRV** (inverter compressors feeding many EEVs; 3-pipe heat-recovery VRF cools and heats zones simultaneously). Legacy board items cite R-22; modern units use R-410A or R-32.
- **EER, SEER, CSPF:** $\text{EER}$ is steady-state cooling ($\text{Btu/h}$) per watt input; $\text{SEER}$ is seasonal cooling ($\text{Btu}$) per $\text{Wh}$; Philippine DOE PELP uses dimensionless seasonal **CSPF**.
- **Draw-through vs. blow-through AHU:** Fan downstream of coil (**draw-through**) adds fan heat to supply air; fan upstream (**blow-through**) rejects fan heat to the coil and is required for dual-duct/multizone decks.
- **Economizer & face-and-bypass:** An **air-side economizer** coordinates OA, RA, and relief dampers for free cooling (differential enthalpy preferred in humid lowlands). **Face-and-bypass** diverts **return air only** around the coil at part load to preserve dehumidification.

![[hvac-sys-03-ahu-economizer-bypass.webp|420]]
*Draw-through AHU with economizer and return-air-only face-and-bypass dampers. Arora 3e Figs. 23.16-23.19.*

- **CAV systems:** Constant airflow, variable supply temperature. **Single-zone** serves one space. **Terminal-reheat** overcools all air ($12\text{ to }13\ ^\circ\text{C}$) and reheats branches (**bucking**). **Dual-duct** mixes cold ($12\text{ to }13\ ^\circ\text{C}$) and hot ($35\text{ to }45\ ^\circ\text{C}$) decks in zone boxes with inversely linked dampers; **multizone** places dampers at the AHU.

![[hvac-sys-04-cav-reheat-dualduct.webp|420]]
*Single-zone, terminal-reheat, and dual-duct CAV layouts. Stoecker & Jones Ch. 5.*

- **VAV systems:** Constant cold supply ($12.8\text{ to }13.5\ ^\circ\text{C}$), variable zone airflow. A static-pressure sensor two-thirds down the longest duct slows the VFD fan; **static-pressure reset** trims setpoint until the widest damper sits at $85\%\text{ to }90\%$. Minimum stops ($20\%\text{ to }30\%$) preserve ASHRAE 62.1 OA and prevent cold-air dumping. Block-load diversity trims AHU capacity by $15\%\text{ to }25\%$. Box noise depends on airflow, downstream configuration, and pressure drop across the box.
- **FCU, DOAS, and induction units:** **2-pipe FCU** runs cooling OR heating; **4-pipe FCU** gives simultaneous cooling and heating; **3-pipe FCU** is obsolete. **DOAS** supplies pre-dehumidified $100\%$ OA. **Induction units** use high-pressure dry primary OA nozzles to induce secondary room air ($\text{IR}=3\text{ to }5$) across a dry sensible-only coil; central primary air removes all latent load.
- **Central chilled-water plant:** Standard temps: CHW $6.7/12.2\ ^\circ\text{C}$ ($44/54\ ^\circ\text{F}$), CW $29.4/35.0\ ^\circ\text{C}$ ($85/95\ ^\circ\text{F}$). **Reverse-return** self-balances; **direct-return** needs balancing valves. **2-way valves** allow VFD pump turndown; **3-way valves** cause **low-$\Delta T$ syndrome**. **Primary-secondary loops** use a **hydraulic decoupler** (return-to-supply flow signals staging another chiller). **VPF** varies flow directly through modern chillers ($40\%\text{ to }50\%$ min). **IPLV/NPLV** (AHRI 550/590) weights load at $1\%$ ($100\%$), $42\%$ ($75\%$), $45\%$ ($50\%$), and $12\%$ ($25\%$).

>
> [!tip] Quick fact **PSME Code & plant rules:** Slant window AC outward ($1^\circ\text{ to }2^\circ$); clean filters semi-annually; exhaust ducts over corridors/sidewalks $\ge 2.10\ \text{m}$ high; condensate drains $\ge 19\ \text{mm}$ (3/4 in.). At $\Delta T = 10\ ^\circ\text{F}$: CHW $= 2.4\ \text{gpm/TR}$ ($0.151\ \text{L/(s}\cdot\text{TR)}$), CW $= 3.0\ \text{gpm/TR}$ ($0.189\ \text{L/(s}\cdot\text{TR)}$).

## 2. Formulas

**Conduit sizing & unitary efficiency** ($1\ \text{TR}=3.516\ \text{kW}=12{,}000\ \text{Btu/h}$; $1\ \text{hp}=745.7\ \text{W}$; board $\text{EER}=3.412,\text{COP}$ or $3.41,\text{COP}$): $$\dot{V}=\frac{\dot{Q}}{\rho c_p\Delta T}, \quad A=\frac{\dot{V}}{v}, \quad \text{COP}=\frac{\dot{Q}}{\dot{W}_{\text{elec}}}, \quad \text{EER}=3.412,\text{COP}, \quad \frac{\text{kW}}{\text{TR}}=\frac{3.516}{\text{COP}}=\frac{12}{\text{EER}}, \quad E_{\text{yr}}=\frac{\dot{Q}_{\text{avg}}}{\text{SEER}}t_{\text{yr}}$$ Symbols: $\dot{Q}$ cooling ($\text{kW}$ or $\text{Btu/h}$), $\rho$ density ($\text{kg/m}^3$), $c_p$ specific heat ($\text{kJ/(kg}\cdot\text{K)}$), $v$ velocity ($\text{m/s}$), $A$ area ($\text{m}^2$), $E_{\text{yr}}$ ($\text{Wh/yr}$).

**Coil face area, bypass factor, and CAV control** ($v_f\approx 2.0\text{ to }2.5\ \text{m/s}$ or $400\text{ to }500\ \text{fpm}$): $$A_f=\frac{\dot{V}}{v_f}, \quad \text{BF}_n=(\text{BF}1)^n\ \text{(series)}, \quad \dot{Q}{\text{reheat}}=\dot{m}z c{p,a}(t_s-t_c)=\dot{Q}_{s,\text{peak}}-\dot{Q}_{s,\text{part}}, \quad \frac{\dot{m}_h}{\dot{m}_z}=\frac{t_s-t_c}{t_h-t_c}$$

**VAV affinity laws, fixed-SP VFD, and damper loss** ($f=\dot{V}_2/\dot{V}_1$, $\Delta p=R\dot{V}^2$): $$\frac{\dot{V}_2}{\dot{V}1}=\frac{N_2}{N_1}, \quad \frac{\Delta p_2}{\Delta p_1}=f^2, \quad \frac{\dot{W}2}{\dot{W}1}=f^3, \quad \frac{\dot{W}}{\dot{W}1}=f\left[\frac{\Delta p{\text{min}}}{\Delta p_1}+\left(1-\frac{\Delta p{\text{min}}}{\Delta p_1}\right)f^2\right], \quad \Delta\dot{W}{\text{waste}}=\dot{V}(\Delta p{\text{fan}}-\Delta p_{\text{sys}})$$

![[hvac-sys-05-vav-fan-power.webp|420]]
*VAV schematic and fan shaft power curves for damper, IGV, fixed-SP VFD, and ideal cube law. Arora 3e Ch. 22.*

**Induction unit & central chilled-water plant** (Arora factors: $\text{RSH}=0.0204(\text{cmm})\Delta t$, $\dot{Q}=0.02(\text{cmm})\Delta h$ in $\text{kW}$): $$\text{IR}=\frac{\dot{V}_{\text{sec}}}{\dot{V}_{\text{pri}}}, \quad \text{RLH}=50(\text{cmm})_1(W_i-W_1), \quad \dot{V}w[\text{L/s}]=\frac{\dot{Q}[\text{kW}]}{4.187\Delta T[\text{K}]}, \quad \dot{V}w[\text{gpm}]=\frac{\dot{Q}[\text{Btu/h}]}{500\Delta T[^\circ\text{F}]}$$ $$\dot{Q}{\text{cond}}=\dot{Q}{\text{evap}}+\dot{W}_{\text{comp}}, \quad \text{IPLV}_{\text{kW/TR}}=\left(\frac{0.01}{A}+\frac{0.42}{B}+\frac{0.45}{C}+\frac{0.12}{D}\right)^{-1}, \quad \text{IPLV}_{\text{COP}}=0.01A+0.42B+0.45C+0.12D$$

![[hvac-sys-07-chilled-water-plant.webp|420]]
*Central chilled-water plant: parallel chillers, primary-secondary decoupler, VFD secondary loop, cooling tower. ASHRAE Handbook.*

## 3. Worked answers

**1. Air duct vs. CHW pipe ($\dot{Q}=100\ \text{kW}$)** Air ($\Delta T=11\ \text{K}$, $v=6\ \text{m/s}$, $\rho=1.20\ \text{kg/m}^3$, $c_p=1.005$): $\dot{m}_a=\frac{100}{1.005(11)}=9.046\ \text{kg/s}$, $\dot{V}a=7.538\ \text{m}^3\text{/s}$ $A{\text{duct}}=\frac{7.538}{6.0}=\boxed{1.26\ \text{m}^2}$, $D_{\text{duct}}=\sqrt{\frac{4(1.2563)}{\pi}}=\boxed{1{,}265\ \text{mm}}$ Water ($\Delta T=5.5\ \text{K}$, $v=2\ \text{m/s}$, $c_p=4.187$): $\dot{V}_w=\frac{100}{4.187(5.5)}=4.342\ \text{L/s}$ $A_{\text{pipe}}=\frac{0.004342}{2.0}=\boxed{21.7\ \text{cm}^2}$, $D_{\text{pipe}}=\boxed{52.6\ \text{mm}}$, $A_{\text{duct}}/A_{\text{pipe}}=\boxed{579}$

**2. Unitary EER, window-unit count, and SEER cost** (a) $\dot{Q}=4.0\ \text{kW}$, $\dot{W}=1.05\ \text{kW}$: $\text{COP}=\frac{4.0}{1.05}=\boxed{3.81}$, $\text{EER}=3.412(3.810)=\boxed{13.0}$, $\frac{\text{kW}}{\text{TR}}=\frac{3.516}{3.810}=\boxed{0.923\ \text{kW/TR}}$ (b) $1\ \text{hp}=745.7\ \text{W}$, $\text{EER}=11.1$: $\text{TR}=\frac{11.1(745.7)}{12{,}000}=\boxed{0.690\ \text{TR}}$ (c) 40 occupants ($360\ \text{kJ/h}$ each), ten $100\ \text{W}$ lamps, $2.5\ \text{kW}$ envelope, $3.5\ \text{kW}$ units: $\dot{Q}_{\text{tot}}=40(0.1)+1.0+2.5=7.50\ \text{kW} \Rightarrow N=\lceil 7.50/3.5\rceil=\lceil 2.14\rceil=\boxed{3\ \text{units}}$ (d) $\text{SEER}=13$, $8{,}000\ \text{Btu/h}$, $8\ \text{h/day}\times 140\ \text{days/yr}$, PHP $11.50/\text{kWh}$: $E_{\text{yr}}=\frac{8{,}000}{13}(1{,}120)/1{,}000=\boxed{689.2\ \text{kWh/yr}}$, $\text{Cost}=689.2(11.50)=\boxed{\text{PHP }7{,}926\text{/yr}}$

**3. Coil area, 4-row BF, and RA face-and-bypass (Arora Ex. 23.2)** (a) $2{,}500\ \text{cfm}$ at $400\ \text{fpm}$, $\text{BF}_1=1/3$, 4 rows series: $A_f=\frac{2{,}500}{400}=\boxed{6.25\ \text{ft}^2}$, $\text{BF}_4=(1/3)^4=\boxed{0.0123}$ (b) Room $24\ ^\circ\text{C}/50\%$ ($h_i=48.1$), OA $40\ ^\circ\text{C}/25\ ^\circ\text{C}$ ($h_o=76.2$), $\text{RSH}=40\ \text{kW}$, $\text{RLH}=10\ \text{kW}$, $25\%$ OA, $t_S=11\ ^\circ\text{C}$: $(\text{cmm})_d=\frac{40}{0.0204(24-11)}=\boxed{150.8\ \text{cmm}}$, $(\text{cmm})_o=\boxed{37.7\ \text{cmm}}$, $\text{GTH}=40+10+0.02(37.7)(76.2-48.1)=\boxed{71.2\ \text{kW}}$ At $50\%$ RSH (OA $34\ ^\circ\text{C}$): $t_s=17.5\ ^\circ\text{C}$, $(\text{cmm})_{\text{byp}}=\frac{17.5-11}{24-11}(150.8)=\boxed{75.4\ \text{cmm}}$ Coil enters with $37.7\ \text{cmm}$ OA $+ 37.7\ \text{cmm}$ RA: $t_1'=\frac{37.7(24)+37.7(34)}{75.4}=\boxed{29.0\ ^\circ\text{C}}$[^1], $\text{RSHF}'=\frac{20}{30}=\boxed{0.667}$

**4. CAV terminal reheat and dual-duct mixing** Peak $24\ \text{kW}$, Zone B $10\ \text{kW}$, $t_i=24\ ^\circ\text{C}$, $t_c=13\ ^\circ\text{C}$, $t_h=38\ ^\circ\text{C}$: $\dot{m}_z=\frac{24}{1.005(24-13)}=\boxed{2.17\ \text{kg/s}}$, $t_{s,B}=24-\frac{10}{2.171(1.005)}=\boxed{19.4\ ^\circ\text{C}}$, $\dot{Q}_{\text{reheat}}=24-10=\boxed{14.0\ \text{kW}}$ Dual-duct: $\frac{\dot{m}_h}{\dot{m}_z}=\frac{19.42-13}{38-13}=0.257 \Rightarrow \dot{m}_h=\boxed{0.557\ \text{kg/s}}$, $\dot{m}_c=\boxed{1.614\ \text{kg/s}}$

**5. VAV damper loss (Arora Ex. 22.1) and VFD at 60% flow** (a) $\Delta p_1=531\ \text{Pa}$ at $3\ \text{m}^3\text{/s}$; throttled to $2\ \text{m}^3\text{/s}$ ($\Delta p_B=433\ \text{Pa}$): $R=531/3^2=59.0$, $\Delta p_C=59.0(2^2)=\boxed{236\ \text{Pa}}$, $\Delta p_{\text{damper}}=433-236=\boxed{197\ \text{Pa}}$, $\Delta\dot{W}=2.0(197)=\boxed{394\ \text{W}}$ (b) $\dot{W}_1=15\ \text{kW}$, $f=0.60$: Ideal VFD $\dot{W}=15(0.60)^3=\boxed{3.24\ \text{kW}}$ (saves $11.76\ \text{kW}$) $20\%$ fixed SP: $\dot{W}=15(0.60)[0.20+0.80(0.60)^2]=\boxed{4.39\ \text{kW}}$ (saves $10.61\ \text{kW}$)

**6. Air-water induction unit (Arora Ex. 23.3)** OA $h_o=68.0$, primary $t_1=12\ ^\circ\text{C}$, $W_1=0.0077$, $h_1=31.5$, $(\text{cmm})_1=8$, $\text{IR}=4$; room $24\ ^\circ\text{C}$, $\text{RSH}=5\ \text{kW}$, $\text{RLH}=1\ \text{kW}$: $(\text{cmm})_2=32$, $(\text{cmm})s=40$, $t_s=24-\frac{5}{0.0204(40)}=17.87\ ^\circ\text{C}$, $W_i=0.0077+\frac{1}{50(8)}=\boxed{0.0102\ \text{kg/kg}}$ ($\text{RH}=\boxed{53.5\%}$, $h_i=50.0$) $t_2=\frac{40(17.87)-8(12)}{32}=19.34\ ^\circ\text{C}$ ($h_2=45.0$): $\dot{Q}{\text{room}}=0.02(32)(50-45)=\boxed{3.20\ \text{kW}}$[^2], $\dot{Q}_{\text{central}}=0.02(8)(68-31.5)=\boxed{5.84\ \text{kW}}$, $\text{GTH}=\boxed{9.04\ \text{kW}}$

**7. Central 300 TR chiller, decoupler, and AHRI IPLV** $300\ \text{TR}$, $\text{COP}=5.5$, CHW $6.7/12.2\ ^\circ\text{C}$, CW $29.4/35.0\ ^\circ\text{C}$; $\dot{V}_{\text{pri}}=45.80\ \text{L/s}$, $\dot{V}_{\text{sec}}=30.0\ \text{L/s}$; $A=0.64, B=0.52, C=0.44, D=0.58\ \text{kW/TR}$: (a) $\dot{Q}_{\text{evap}}=300(3.516)=\boxed{1{,}055\ \text{kW}}$, $\dot{W}c=\frac{1{,}054.8}{5.5}=\boxed{191.8\ \text{kW}}$ ($0.639\ \text{kW/TR}$), $\dot{Q}{\text{cond}}=\boxed{1{,}247\ \text{kW}}$ $\dot{V}_{\text{CHW}}=\frac{1{,}054.8}{4.187(5.5)}=\boxed{45.8\ \text{L/s}}$ ($726\ \text{gpm}$), $\dot{V}_{\text{CW}}=\frac{1{,}246.6}{4.187(5.6)}=\boxed{53.2\ \text{L/s}}$ ($843\ \text{gpm}$) (b) $\dot{V}_{\text{byp}}=45.80-30.0=\boxed{15.8\ \text{L/s}}$ (supply to return), $T_{\text{EWT}}=\frac{30.0(12.2)+15.80(6.7)}{45.80}=\boxed{10.30\ ^\circ\text{C}}$ (c) $\text{IPLV}_{\text{kW/TR}}=\left(\frac{0.01}{0.64}+\frac{0.42}{0.52}+\frac{0.45}{0.44}+\frac{0.12}{0.58}\right)^{-1}=\boxed{0.487\ \text{kW/TR}}$, $\text{IPLV}_{\text{COP}}=\frac{3.516}{0.487}=\boxed{7.22}$

## 4. Traps

- **IPLV mean type:** Use the harmonic mean for $\text{kW/TR}$, and the arithmetic mean only for $\text{COP}$ or $\text{EER}$.
- **Condenser heat rejection:** Always add $\dot{W}_{\text{comp}}$ to $\dot{Q}_{\text{evap}}$ ($3.0\ \text{gpm/TR}$ CW vs. $2.4\ \text{gpm/TR}$ CHW at $10\ ^\circ\text{F}$).
- **Series vs. parallel coils:** Series rows multiply as $(\text{BF}_1)^n$; parallel coils leave $\text{BF}$ unchanged.
- **Mixed-air bypass:** Bypass return air only; bypassing outdoor air raises room RH.
- **Cube law on dampers:** Outlet dampers keep speed constant; the cube law applies only to VFD speed control on a parabolic curve.
- **VAV zero flow:** Occupied VAV boxes stop at $20\%\text{ to }30\%$ minimum flow for OA ventilation and Coanda throw.
- **Unitary count rounding:** Always round fractional AC unit counts up ($2.14 \to 3\ \text{units}$).
- **EER vs. COP units:** Convert with $\text{EER}=3.412,\text{COP}$ (or $3.41,\text{COP}$).
- **Window-AC tilt & PSME Code:** Slant outward; exhaust ducts over sidewalks $\ge 2.10\ \text{m}$; condensate drains $\ge 19\ \text{mm}$.
- **Dual-duct linkage:** Hot and cold dampers move inversely to keep total zone flow constant.
- **3-way valves on VFD loops:** Bypassing cold supply into return causes low-$\Delta T$ syndrome and blocks pump savings.

[^1]: Arora 3e Ex. 23.2 (p. 787) double-counts $37.7\ \text{cmm}$ OA in the coil mix and prints $27.3\ ^\circ\text{C}$; exact balance gives $29.0\ ^\circ\text{C}$.

[^2]: Arora 3e Ex. 23.3 (p. 791) states $h_2=45.0\ \text{kJ/kg}$ but prints $50-40$ on p. 792 ($6.4\ \text{kW}$, $\text{GTH}=12.24\ \text{kW}$); $h_2=45.0$ gives $3.20\ \text{kW}$ and $\text{GTH}=9.04\ \text{kW}$.
