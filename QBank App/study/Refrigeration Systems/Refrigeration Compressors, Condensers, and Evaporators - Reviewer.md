---
type: reviewer
area: "Power and Industrial Plant Engineering"
subject: Refrigeration Systems
topic: "Compressors & components (refrigeration)"
drill: ref-refrigeration-compressors
board-subject: PIPE
tags:
  - refrigeration-systems
  - reviewer
  - refrigeration-compressors
  - condensers
  - evaporators
---

# Refrigeration Compressors, Condensers, and Evaporators - Reviewer

> [!abstract] What this lesson asks for
> - Match compressor enclosures and families (reciprocating, rotary, screw, scroll, centrifugal) to capacity range, valves, and capacity control.
> - Compute clearance and actual volumetric efficiency (with valve drops and suction heating), minimum suction pressure, displacement, mass flow, and polytropic brake power.
> - Predict reciprocating pull-down power peaks and compare reciprocating versus centrifugal response to rising condensing temperature.
> - Size condensers and evaporators via HRF, fluid heat balances, LMTD, fouling resistance, and reverse LMTD inlet limits.
> - Compare DX and flooded evaporators, defrost methods, evaporator TD humidity control, and analytical system-balance shifts.

Full treatment and derivations: [[Refrigeration Compressors, Condensers, and Evaporators]].

## 1. Terms

- **Welded hermetic:** Motor and compressor share one shaft in a welded suction-cooled dome; no shaft seal; up to 15 TR.
- **Semi-hermetic:** Suction-cooled motor and compressor in a bolted housing for field overhaul; 5 to 150 TR.
- **Open-type:** External motor drives the crankshaft through a mechanical shaft seal. Required for ammonia (R-717), which corrodes copper windings with moisture.
- **Safety head:** Spring-loaded discharge-valve assembly that lifts during liquid slugging so liquid escapes without breaking pistons or rods.
- **Crankcase heater:** Warms the oil sump during shutdown so dissolved refrigerant boils out before startup, preventing oil foaming.
- **Pull-down power peak:** Maximum reciprocating power during warm startup, when higher suction pressure raises mass flow faster than specific work falls.
- **Non-overloading characteristic:** Centrifugal power falls as condensing temperature rises because head cuts mass flow faster than specific work rises, while capacity drops toward surge.
- **Capacity control:** On-off cycling (small units); suction-valve finger unloaders (reciprocating); clearance pockets (raises $C$ without throttling); hot-gas bypass (stops freeze-up, poor efficiency); axial slide valve (screw, stepless 10 to 100%); pre-rotation inlet guide vanes (centrifugal); VFD (highest part-load COP).

![[refrig-compressor-types-enclosures.webp|420]]
*Capacity bands for the five compressor families and three enclosures. Source: Arora Ch. 6.*

| Family | Capacity | Valves / clearance | Primary control |
| :---- | :---- | :---- | :---- |
| **Reciprocating** | 0.25 to 250 TR | Reed/ring valves; 3 to 6% $C$ | On-off, unloading, VFD |
| **Rotary** | 0.25 to 5 TR | Discharge valve only; near-zero $C$ | On-off, inverter VFD |
| **Scroll** | 1 to 60 TR | Valveless (check valve); near-zero $C$ | Inverter VFD, axial unload |
| **Helical screw** | 20 to 1200 TR | Valveless; fixed $V_i$; oil-injected | Slide valve (10 to 100%), VFD |
| **Centrifugal** | 100 to 5000+ TR | Valveless impeller (R-123, R-134a) | Inlet guide vanes, VFD |

- **Condenser zones:** Desuperheating (10 to 15% of $\dot{Q}_k$), isothermal condensation (80 to 85%), and subcooling (2 to 5%, preventing flash gas).
- **Condenser types:** Air-cooled (5 to 7 fins/cm, 2 to 5 m/s air, 10 to 15 $\text{m}^2/\text{TR}$); water-cooled (shell-and-tube, shell-and-coil, double-tube; copper for halocarbons, steel for ammonia); evaporative (sprayed coil + fan rejecting near wet-bulb, common in ammonia plants).
- **Non-condensable air:** Collects at the condenser or receiver top. Just 1% air by volume cuts $h_o$ up to 50% and adds partial pressure (Dalton's law). Ammonia purging into water shifts from dull bubbling to sharp cracking.

![[condenser-temperature-profile-and-types.webp|420]]
*Three-zone condenser profile (left) and two-pass shell-and-tube condenser (right). Source: Arora Ch. 7, Figs. 7.1 and 7.3.*

- **DX evaporator:** TXV or capillary boils refrigerant inside tubes with 4 to $8^\circ\text{C}$ superheat; small charge, positive oil return, lower average $U$.
- **Flooded evaporator:** Float-controlled liquid submerges the tube bundle; 100% wetted surface raises $U$, but needs a large charge, eliminator plates, and an oil still.
- **Evaporator TD ($t_{\text{room}} - t_0$):** Smaller TD (4 to $6^\circ\text{C}$) holds high RH (85 to 95%) for fresh produce; larger TD (8 to $12^\circ\text{C}$) dehumidifies more strongly.
- **Defrost methods:** Off-cycle air (room $> +2^\circ\text{C}$), electric resistance (adds heat), hot-gas (melts inside out, industrial standard), and water-spray.

![[evaporator-dx-vs-flooded.webp|420]]
*Direct-expansion (DX) vs. flooded shell-and-tube water chillers. Source: Arora Ch. 9, Figs. 9.1 and 9.2.*

> [!tip] Quick fact
> 

> - Vacuum centrifugal chillers (R-11, R-123) require an automatic purge unit.
> - Double-shell is not a standard water-cooled condenser type.
> - Open-type V-belts take about 1/2 in (13 mm) mid-span slack. Cracking-off removes brine-coil scale by thermal shock.

## 2. Formulas

**Compressor sizing and power** ($z$ cylinders, $D, L$ in m, $N$ in rpm, $C = V_c/V_p$, absolute $p_1, p_2$ and $T_1, T_1'$ in K):

$$\dot{V}_p = z\left(\frac{\pi}{4}D^2 L\right)\frac{N}{60}\ (\text{SA, m}^3/\text{s}; \times 2\text{ DA}), \qquad V_p = \frac{\pi}{4}H(A^2 - B^2)\ (\text{rolling piston})$$

$$C_m = \frac{2LN}{60}\ (\le 3\text{ m/s}), \qquad \eta_{cv} = 1 + C - C\left(\frac{p_2}{p_1}\right)^{1/n}, \qquad p_{1,\min} = \frac{p_2}{(1 + 1/C)^n}$$

$$\eta_v = \left(\frac{p_1'}{p_1}\right)\left(\frac{T_1}{T_1'}\right)\left[1 + C - C\left(\frac{p_2'}{p_1'}\right)^{1/n}\right], \qquad p_1' = p_1 - \Delta p_s, \quad p_2' = p_2 + \Delta p_d$$

$$\dot{V}_1 = \eta_v\dot{V}_p = \dot{m}v_1, \qquad \dot{V}^* = \frac{211,v_1}{q_0,\eta_v}\ [\text{m}^3/(\text{min}\cdot\text{TR})]$$

$$\dot{W}_{\text{ind}} = \frac{n}{n-1}p_1\dot{V}1\left[\left(\frac{p_2}{p_1}\right)^{(n-1)/n} - 1\right], \qquad \dot{W}{\text{brake}} = \frac{\dot{W}_{\text{ind}}}{\eta_m}$$

with $p_1$ in kPa and $\dot{V}_1$ in $\text{m}^3/\text{s}$ giving kW ($1\text{ hp} = 0.746\text{ kW}$, $1\text{ TR} = 3.5167\text{ kW} = 211\text{ kJ/min} = 12{,}000\text{ Btu/h}$). Standard $L/D \approx 1.0$ (ammonia), $0.8$ (halocarbons).

![[refrig-compressor-performance-curves.webp|420]]
*Reciprocating pull-down peak (left) and reciprocating vs. centrifugal condensing-temperature response (right). Source: Arora Ch. 6, Figs. 6.6 and 6.20.*

**Condenser, evaporator, and system balance** ($c_{pw} = 4.187$, $c_{pa} = 1.005\text{ kJ}/(\text{kg}\cdot\text{K})$):

$$\text{HRR} = \text{HRF} = \frac{\dot{Q}_k}{\dot{Q}_0} = 1 + \frac{1}{\text{COP}}\ (1.25\text{ to }1.35\text{ open}; 1.30\text{ to }1.45\text{ hermetic})$$

$$\dot{Q}_k = \dot{m}_w c_{pw}\Delta t_w = \dot{m}_a c_{pa}\Delta t_a\ (\text{SI}); \qquad \dot{Q}_k = 500,\text{gpm},\Delta t_w = 1.08,\text{cfm},\Delta t_a\ (\text{Btu/h, }^\circ\text{F})$$

$$\dot{Q} = U_o A_o \Delta T_{\text{lm}}, \qquad \Delta T_{\text{lm}} = \frac{\Delta T_{\max} - \Delta T_{\min}}{\ln(\Delta T_{\max}/\Delta T_{\min})}, \qquad L = \frac{A_o}{N_{\text{tubes}}\pi D_o}$$

$$\frac{1}{U_o} = \frac{1}{h_o} + R_{f,o} + \frac{D_o\ln(D_o/D_i)}{2k_w} + \frac{D_o}{D_i}\left(\frac{1}{h_i} + R_{f,i}\right), \qquad \dot{Q}_{\text{cu}}(t_0) = U_e A_e(t_{\text{room}} - t_0)$$

Reverse LMTD: find $\Delta T_{\text{lm}} = \dot{Q}/(UA)$, $\Delta t = \dot{Q}/(\dot{m}c_p)$, $R = e^{\Delta t/\Delta T_{\text{lm}}}$, $\Delta T_{\max} = R\Delta t/(R - 1)$, then $t_{\text{in}} = t_k - \Delta T_{\max}$.

![[system-balance-compressor-evaporator-condenser.webp|420]]
*System balance chart under design, high load, and frosted-coil shifts. Source: Arora Ch. 10, Sec. 10.2.*

## 3. Worked answers

**1. Ammonia volumetric efficiency and suction heating** *(Arora Ch. 6, Ex. 6.1)* Given: $\gamma = 1.31$, $C = 0.07$, $p_2 = 13.504\text{ bar}$, $p_1 = 2.363\text{ bar}$, $\Delta p_s = 0.15\text{ bar}$, $\Delta p_d = 0.25\text{ bar}$, $t_1 = 10^\circ\text{C}$, $\eta_v = 0.652$. $$\eta_{cv} = 1.07 - 0.07(13.504/2.363)^{1/1.31} = \boxed{80.52\%}, \qquad p_{1,\min} = \frac{13.504\text{ bar}}{(1 + 1/0.07)^{1.31}} = \boxed{0.379\text{ bar}}$$ $$\eta_{v,\text{th}} = \frac{2.213}{2.363}\left[1.07 - 0.07\left(\frac{13.754}{2.213}\right)^{1/1.31}\right] = \boxed{73.77\%}, \qquad T_1' = (283.15\text{ K})\frac{0.7377}{0.652} = \boxed{47.2^\circ\text{C}}$$

**2. Twin-cylinder ammonia displacement and brake power** *(Capote & Mandawe, Ch. 5, Prob. 57)* Given: $z = 2$ SA, $D = 0.30\text{ m}$, $L = 0.35\text{ m}$, $N = 400\text{ rpm}$, $p_1 = 227\text{ kPa}$, $v_1 = 0.525\text{ m}^3/\text{kg}$, $p_2 = 1204\text{ kPa}$, $C = 0.05$, $n = 1.2$, $\eta_m = 0.85$. $$\dot{V}_p = 2\left(\frac{\pi}{4}\right)(0.30\text{ m})^2(0.35\text{ m})\frac{400}{60}\text{ s}^{-1} = 0.3299\text{ m}^3/\text{s} = \boxed{19.79\text{ m}^3/\text{min}}$$ $$\eta_{cv} = 1.05 - 0.05(1204/227)^{1/1.2} = \boxed{84.92\%}, \qquad \dot{m} = \frac{(0.8492)(0.3299\text{ m}^3/\text{s})}{0.525\text{ m}^3/\text{kg}} = \boxed{0.5336\text{ kg/s}}$$ $$\dot{W}_{\text{ind}} = 6(227\text{ kPa})(0.2801\text{ m}^3/\text{s})\left[(1204/227)^{1/6} - 1\right] = \boxed{122.31\text{ kW}}, \qquad \dot{W}_{\text{brake}} = \frac{122.31\text{ kW}}{0.85} = \boxed{143.89\text{ kW}}$$

**3. Air-cooled condenser area and reverse LMTD limit** *(Capote & Mandawe, Ch. 1, Probs. 77, 78)* Given: (a) $\dot{Q}_k = 60\text{ kW}$, $t_k = 48^\circ\text{C}$, $\dot{m}a = 15\text{ kg/s}$, $t{a1} = 35^\circ\text{C}$, $c_{pa} = 1.0\text{ kJ}/(\text{kg}\cdot\text{K})$, $U = 30\text{ W}/(\text{m}^2\cdot\text{K})$; (b) $\dot{Q}_k = 70\text{ kW}$, $A = 210\text{ m}^2$, $U = 0.037\text{ kW}/(\text{m}^2\cdot\text{K})$, $\dot{m}a = 7.59\text{ kg/s}$, $c{pa} = 1.02\text{ kJ}/(\text{kg}\cdot\text{K})$, $t_k = 55^\circ\text{C}$. $$\Delta t_a = 4.00\text{ K}, \quad \Delta T_{\text{lm}} = \frac{13 - 9}{\ln(13/9)} = 10.88\text{ K}, \quad A = \frac{60{,}000\text{ W}}{(30)(10.88)} = \boxed{183.9\text{ m}^2}$$ $$\Delta T_{\text{lm},b} = \frac{70}{(0.037)(210)} = 9.009\text{ K}, \quad \Delta t_{a,b} = \frac{70}{(7.59)(1.02)} = 9.042\text{ K}, \quad R = e^{9.042/9.009} = 2.7282$$ $$t_{a1,\max} = 55^\circ\text{C} - \frac{(2.7282)(9.042\text{ K})}{1.7282} = \boxed{40.7^\circ\text{C}}$$

**4. Shell-and-tube condenser length with fouling** *(Arora Ch. 7, Ex. 7.1)* Given: 108 copper tubes ($D_o = 15.9\text{ mm}$, $D_i = 13.7\text{ mm}$), 40 TR, $\text{HRR} = 1.25$, $t_k = 43^\circ\text{C}$, water $30$ to $34.8^\circ\text{C}$, $h_o = 1180$, $h_i = 6432\text{ W}/(\text{m}^2\cdot\text{K})$, $R_{f,i} = 0.00009\text{ m}^2\cdot\text{K}/\text{W}$. $$\dot{Q}_k = 175.84\text{ kW}, \quad \dot{m}w = \frac{175.84}{(4.187)(4.8)} = \boxed{8.75\text{ kg/s}}, \quad \Delta T{\text{lm}} = \frac{13.0 - 8.2}{\ln(13.0/8.2)} = 10.42\text{ K}$$ $$U_{o,\text{clean}} = \left[\frac{1}{1180} + \frac{15.9}{13.7(6432)}\right]^{-1} = 972.9\text{ W}/(\text{m}^2\cdot\text{K}), \quad L_{\text{clean}} = \frac{175{,}840}{(972.9)(10.42)(108\pi\cdot 0.0159)} = \boxed{3.22\text{ m}}$$ $$U_{o,\text{fouled}} = \left[\frac{1}{972.9} + \frac{15.9(0.00009)}{13.7}\right]^{-1} = 883.1\text{ W}/(\text{m}^2\cdot\text{K}), \quad L_{\text{fouled}} = \frac{175{,}840}{(883.1)(10.42)(108\pi\cdot 0.0159)} = \boxed{3.54\text{ m}}$$

**5. System balance under high load and coil frost** *(Arora Ch. 10, Sec. 10.2)* Given: $\dot{Q}_{\text{cu}} = 24.0 + 1.15,t_0$ (kW), design $U_e A_e = 2.6\text{ kW/K}$, $t_{\text{room}} = 10^\circ\text{C}$. $$\text{Design: } 24.0 + 1.15,t_0 = 2.6(10 - t_0) \implies t_0 = \boxed{0.53^\circ\text{C}}, \quad \dot{Q}_0 = \boxed{24.6\text{ kW}\ (7.00\text{ TR})}$$ $$t_{\text{room}} = 15^\circ\text{C}: \quad 3.75,t_0 = 15.0 \implies t_0 = \boxed{4.00^\circ\text{C}}, \quad \dot{Q}_0 = \boxed{28.6\text{ kW}\ (8.13\text{ TR})}$$ $$\text{Frosted } U_e A_e = 1.8\text{ kW/K}: \quad 2.95,t_0 = -6.0 \implies t_0 = \boxed{-2.03^\circ\text{C}}, \quad \dot{Q}_0 = \boxed{21.7\text{ kW}\ (6.16\text{ TR})}$$

## 4. Traps

- **Gauge vs. absolute pressure:** Gauge pressures in $(p_2/p_1)^{1/n}$ distort $\eta_{cv}$, especially near vacuum. Add $101.325\text{ kPa}$ ($1.013\text{ bar}$ or $14.7\text{ psia}$) and convert $T_1, T_1'$ to K.
- **Missing suction density factor $p_1'/p_1$:** Suction valve drop $\Delta p_s$ lowers $\eta_v$ through both $p_2'/p_1'$ and $p_1'/p_1$; dropping $p_1'/p_1$ overstates $\eta_v$ by 4 to 7 percentage points.
- **Bore-to-stroke vs. stroke-to-bore:** Arora gives $L/D$, while some board problems give $D/L$. Verify ratio order before substituting into $\dot{V}_p$.
- **Compressor heat loss in condenser balance:** Subtract stated friction or jacket heat loss from $\dot{Q}_0 + \dot{W}$ before computing cooling-water flow: $\dot{Q}_k = \dot{Q}_0 + \dot{W} - \dot{Q}_{\text{loss}}$.
- **Unit mismatch in $\dot{Q} = U A \Delta T_{\text{lm}}$:** Match W with $\text{W}/(\text{m}^2\cdot\text{K})$ or kW with $\text{kW}/(\text{m}^2\cdot\text{K})$. Convert TR to kW ($\times 3.5167$, or $3.516$ when stated) or Btu/h ($\times 12{,}000$) first.
- **Cutout trips:** Low-pressure trips signal low $t_0$ (frosted coil, failed evaporator fan, undercharge, clogged strainer). High-pressure trips signal high $t_k$ (fouled condenser, failed fan or pump, non-condensable air, overcharge).
