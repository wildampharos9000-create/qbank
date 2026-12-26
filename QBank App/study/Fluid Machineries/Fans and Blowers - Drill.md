---
type: drill-set
generated: drill_to_md
drill: fmach-fans-and-blowers
area: Power and Industrial Plant Engineering (PIPE)
subject: Fluid Machineries
semester: 3rd Year - 2nd Semester
topic: "Fans and Blowers"
companion: "[[Fans and Blowers - Reviewer]]"
tags:
  - drill
---
# Fans and Blowers - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Fans and Blowers - Reviewer]].

## Formulas from memory

> [!question]- FB1F1. Static head $h_s$ in metres of air from a water manometer reading $h_w$
> $$h_s = \frac{\gamma_w h_w}{\gamma_a} = \frac{\rho_w h_w}{\rho_a}$$ with $h_w$ in m of water, $\rho_w = 1000\text{ kg/m}^3$, and $\rho_a = 1.2\text{ kg/m}^3$ for standard air ($\rho_w/\rho_a = 833.3$).

> [!question]- FB1F2. Velocity head $h_v$ and total head $h$ for a fan drawing air from rest at atmospheric pressure
> $$h_v = \frac{V_o^2}{2g}, \quad h = h_s + h_v$$ with $V_o$ in m/s, $g = 9.81\text{ m/s}^2$, and heads in m of air.

> [!question]- FB1F3. Bernoulli's equation for total head $h$ across a fan with both suction and discharge ducts
> $$h = \frac{P_2 - P_1}{\gamma_a} + \frac{V_2^2 - V_1^2}{2g} = \frac{\gamma_w(h_{w2} - h_{w1})}{\gamma_a} + \frac{V_2^2 - V_1^2}{2g}$$ in m of air, keeping $P_1$ (or $h_{w1}$) negative when suction is below atmospheric.

> [!question]- FB1F4. Fan capacity $Q$ at the fan outlet
> $$Q = A V_o$$ with outlet area $A$ in $\text{m}^2$, outlet velocity $V_o$ in m/s, and $Q$ in $\text{m}^3/\text{s}$.

> [!question]- FB1F5. Air power (fan power output) $P_{\text{air}}$ in head form and in pressure form
> $$P_{\text{air}} = \gamma_a Q h = Q\,\Delta P_t$$ in kW when $\gamma_a = 0.00981\rho_a$ is in $\text{kN/m}^3$, $Q$ in $\text{m}^3/\text{s}$, $h$ in m of air, and $\Delta P_t$ in kPa.

> [!question]- FB1F6. Brake power $P_{\text{brake}}$ and mechanical (total) efficiency $e_m$
> $$e_m = \frac{P_{\text{air}}}{P_{\text{brake}}}, \quad P_{\text{brake}} = \frac{P_{\text{air}}}{e_m}$$ with $P_{\text{air}}$ and $P_{\text{brake}}$ in kW.

> [!question]- FB1F7. Static efficiency $e_s$ in terms of mechanical efficiency $e_m$ and heads
> $$e_s = e_m \frac{h_s}{h} = \frac{\gamma_a Q h_s}{P_{\text{brake}}}$$ dimensionless (always less than $e_m$ since $h_s < h$).

> [!question]- FB1F8. First fan law: effect of speed $N$ at constant wheel size and gas density
> $$\frac{Q_2}{Q_1} = \frac{N_2}{N_1}, \quad \frac{h_2}{h_1} = \left(\frac{N_2}{N_1}\right)^2, \quad \frac{P_2}{P_1} = \left(\frac{N_2}{N_1}\right)^3$$ (exponents 1, 2, 3).

> [!question]- FB1F9. Second fan law: effect of wheel diameter $D$ at constant speed and gas density
> $$\frac{Q_2}{Q_1} = \left(\frac{D_2}{D_1}\right)^3, \quad \frac{h_2}{h_1} = \left(\frac{D_2}{D_1}\right)^2, \quad \frac{P_2}{P_1} = \left(\frac{D_2}{D_1}\right)^5$$ (exponents 3, 2, 5).

> [!question]- FB1F10. Third fan law: effect of gas density $\rho$ at constant wheel size and speed
> $$Q_2 = Q_1, \quad \frac{\Delta P_2}{\Delta P_1} = \frac{\rho_2}{\rho_1}, \quad \frac{P_2}{P_1} = \frac{\rho_2}{\rho_1}$$ where pressure is read in manometer units (not metres of gas).

> [!question]- FB1F11. Combined fan laws when speed $N$, wheel diameter $D$, and gas density $\rho$ change together
> $$Q \propto N D^3, \quad \Delta P \propto \rho N^2 D^2, \quad P \propto \rho N^3 D^5$$

> [!question]- FB1F12. Ideal-gas air density $\rho$ and standard-air constants for fan calculations
> $$\rho = \frac{P}{RT}$$ with $R = 0.287\text{ kJ/(kg}\cdot\text{K)}$, $P$ in kPa, and $T$ in K. Standard air ($101.325\text{ kPa}$, $21.2\ ^\circ\text{C}$): $\rho_a = 1.2\text{ kg/m}^3$, $\gamma_a = 0.011772\text{ kN/m}^3$, and $1\text{ mm H}_2\text{O} = 9.81\text{ Pa}$.


## Problems with fresh numbers

### FB1P1

A centrifugal fan discharges standard air ($\rho_a = 1.2\text{ kg/m}^3$, $\gamma_a = 0.011772\text{ kN/m}^3$) through a 600 mm by 550 mm rectangular outlet at 14 m/s. A water manometer at the discharge reads 70 mm of water, and the mechanical efficiency is 65%.

> [!question]- Part 1. Find the capacity $Q$ in $\text{m}^3/\text{s}$ and the total head $h$ in m of air.
> **Hint**
>
> $Q = A V_o$, $h_s = (1000/1.2) h_w$, $h_v = V_o^2/(2g)$, and $h = h_s + h_v$.
>
> **Work**
>
> $Q = (600/1000)(550/1000)(14) = 4.62\text{ m}^3/\text{s}$; $h_s = (1000/1.2)(70/1000) = 58.33\text{ m}$; $h_v = 14^2/(2 \times 9.81) = 9.99\text{ m}$; $h = 58.33 + 9.99 = 68.32\text{ m of air}$.
>
> **Answer:** $Q = 4.620$ m^3/s; $h = 68.32$ m of air

> [!question]- Part 2. Find the air power $P_{\text{air}}$ and brake power $P_{\text{brake}}$ in kW.
> **Hint**
>
> $P_{\text{air}} = \gamma_a Q h$ and $P_{\text{brake}} = P_{\text{air}}/e_m$.
>
> **Work**
>
> $P_{\text{air}} = (0.011772)(4.62)(68.32) = 3.72\text{ kW}$; $P_{\text{brake}} = 3.72/(65/100) = 5.72\text{ kW}$.
>
> **Answer:** $P_air = 3.716$ kW; $P_brake = 5.717$ kW

> [!question]- Part 3. Find the static efficiency $e_s$ in percent.
> **Hint**
>
> $e_s = e_m (h_s / h)$.
>
> **Work**
>
> $e_s = (65\%)(58.33/68.32) = 55.5\%$.
>
> **Answer:** $e_s = 55.50$ %

### FB1P2

Air flows in a duct at 10.0 m/s with a static pressure of 3.75 cm of water gauge. The barometric pressure is 102.0 kPa and the air temperature is 30 $^\circ\text{C}$ ($R = 0.287\text{ kJ/(kg}\cdot\text{K)}$, $T(\text{K}) = T(^\circ\text{C}) + 273$).

> [!question]- Part 1. Find the air density $\rho$ in $\text{kg/m}^3$.
> **Hint**
>
> $\rho = P/(RT)$ with $P$ in kPa and $T$ in K.
>
> **Work**
>
> $\rho = 102.0 / [0.287(30 + 273)] = 1.173\text{ kg/m}^3$.
>
> **Answer:** $rho = 1.173$ kg/m^3

> [!question]- Part 2. Find the total pressure against which the fan operates, in cm of water.
> **Hint**
>
> Find $h_v = V^2/(2g)$ in m of air, convert to cm of water with $(\rho/1000)\times 100$, then add to $h_{s,w}$.
>
> **Work**
>
> $h_v = 10.0^2/(2 \times 9.81) = 5.097\text{ m of air}$; $h_{v,w} = 5.097(1.173/1000)(100) = 0.598\text{ cm H}_2\text{O}$; $h_{t,w} = 3.75 + 0.598 = 4.35\text{ cm H}_2\text{O}$.
>
> **Answer:** $h_t = 4.348$ cm of water

### FB1P3

A fan running at 400 rpm delivers 8.5 $\text{m}^3/\text{s}$ against a static pressure of 55 mm of water and requires 11.0 kW. The speed is increased to 700 rpm on the same duct system and at the same air density.

> [!question]- Part 1. Find the new capacity $Q_2$ in $\text{m}^3/\text{s}$ and the new static pressure $h_2$ in mm of water.
> **Hint**
>
> First fan law: $Q_2/Q_1 = N_2/N_1$ and $h_2/h_1 = (N_2/N_1)^2$.
>
> **Work**
>
> $N_2/N_1 = 700/400 = 1.750$; $Q_2 = (8.5)(1.750) = 14.88\text{ m}^3/\text{s}$; $h_2 = (55)(1.750)^2 = 168.4\text{ mm of water}$.
>
> **Answer:** $Q_2 = 14.88$ m^3/s; $h_2 = 168.4$ mm of water

> [!question]- Part 2. Find the new power $P_2$ in kW.
> **Hint**
>
> First fan law: $P_2/P_1 = (N_2/N_1)^3$.
>
> **Work**
>
> $P_2 = (11.0)(1.750)^3 = 58.95\text{ kW}$.
>
> **Answer:** $P_2 = 58.95$ kW

### FB1P4

A fan rated on standard air ($\rho_1 = 1.2\text{ kg/m}^3$) delivers 16.0 $\text{m}^3/\text{s}$ at a static pressure of 130 mm of water and draws 130.0 kW. At the same speed and on the same duct system, it handles hot gas ($R = 0.287\text{ kJ/(kg}\cdot\text{K)}$) at 170 $^\circ\text{C}$ and a barometric pressure of 735 mmHg.

> [!question]- Part 1. Find the gas density $\rho_2$ in $\text{kg/m}^3$.
> **Hint**
>
> Convert mmHg to kPa with $101.325/760$, then use $\rho_2 = P_2/(R T_2)$ with $T_2 = T_{2c} + 273.15\text{ K}$.
>
> **Work**
>
> $P_2 = 735(101.325/760) = 97.99\text{ kPa}$; $\rho_2 = 97.99/[0.287(170 + 273.15)] = 0.7705\text{ kg/m}^3$.
>
> **Answer:** $rho_2 = 0.7705$ kg/m^3

> [!question]- Part 2. Find the new static pressure $h_2$ in mm of water and the new power $P_2$ in kW.
> **Hint**
>
> Third fan law: at fixed speed and size, $Q$ is unchanged while $h_2/h_1 = P_2/P_1 = \rho_2/\rho_1$.
>
> **Work**
>
> $\rho_2/\rho_1 = 0.7705/1.2 = 0.6421$; $h_2 = (130)(0.6421) = 83.5\text{ mm of water}$; $P_2 = (130.0)(0.6421) = 83.47\text{ kW}$.
>
> **Answer:** $h_2 = 83.47$ mm of water; $P_2 = 83.47$ kW

### FB1P5

A fan listed at standard conditions ($21\ ^\circ\text{C}$) delivers 600 $\text{m}^3/\text{min}$ at 350 rpm and requires 2.4 kW. Its speed is changed to 420 rpm and it handles air at 105 $^\circ\text{C}$ at the same barometric pressure.

> [!question]- Part 1. Find the new capacity $Q_2$ in $\text{m}^3/\text{min}$.
> **Hint**
>
> Volume flow depends only on speed ($Q_2 = Q_1 (N_2/N_1)$), not on temperature.
>
> **Work**
>
> $Q_2 = (600)(420/350) = 720.0\text{ m}^3/\text{min}$.
>
> **Answer:** $Q_2 = 720.0$ m^3/min

> [!question]- Part 2. Find the new power $P_2$ in kW.
> **Hint**
>
> Combine speed and density laws: $P_2 = P_1 (N_2/N_1)^3 (T_1/T_2)$ with absolute temperatures in Kelvin.
>
> **Work**
>
> $N_2/N_1 = 1.2000$; $\rho_2/\rho_1 = (21+273)/(105+273) = 0.7778$; $P_2 = (2.4)(1.2000)^3(0.7778) = 3.23\text{ kW}$.
>
> **Answer:** $P_2 = 3.226$ kW

### FB1P6

Standard air ($\rho_a = 1.2\text{ kg/m}^3$, $\gamma_a = 0.011772\text{ kN/m}^3$) enters a blower through a suction duct at 4.0 m/s with a static pressure of 45 mm of water below atmospheric. It leaves through a discharge duct at 14.5 m/s and a static pressure of 60 mm of water above atmospheric. The capacity is 5.5 $\text{m}^3/\text{s}$ and the shaft power input is 14.0 kW.

> [!question]- Part 1. Find the total head $h$ in m of air.
> **Hint**
>
> Keep $h_{w1} = -45\text{ mm}$ negative so $h_s = (1000/1.2)(h_{w2} - h_{w1})$, then add $h_v = (V_2^2 - V_1^2)/(2g)$.
>
> **Work**
>
> $h_s = (1000/1.2)[60 - (-45)]/1000 = 87.50\text{ m}$; $h_v = (14.5^2 - 4.0^2)/(2 \times 9.81) = 9.90\text{ m}$; $h = 87.50 + 9.90 = 97.40\text{ m of air}$.
>
> **Answer:** $h = 97.40$ m of air

> [!question]- Part 2. Find the air power $P_{\text{air}}$ in kW and the mechanical efficiency $e_m$ in percent.
> **Hint**
>
> $P_{\text{air}} = \gamma_a Q h$ and $e_m = (P_{\text{air}}/P_{\text{brake}}) \times 100\%$.
>
> **Work**
>
> $P_{\text{air}} = (0.011772)(5.5)(97.40) = 6.31\text{ kW}$; $e_m = (6.31/14.0)\times 100 = 45.0\%$.
>
> **Answer:** $P_air = 6.306$ kW; $e_m = 45.04$ %

### FB1P7

A fan draws 2.0 $\text{m}^3/\text{s}$ of air at 35 $^\circ\text{C}$ and $101.325\text{ kPa}$ against a static pressure of 2.50 cm of water through a 500 mm diameter inlet duct and discharges it through a 400 mm diameter outlet duct. The total fan mechanical efficiency is 75%.

> [!question]- Part 1. Find the static head $h_s$ and total head $h$ in m of air.
> **Hint**
>
> Find $\rho = 101.325/[0.287(T + 273)]$, $h_s = (h_{s,w}/100)(1000/\rho)$, velocities $V = Q/(\frac{\pi}{4}D^2)$, and $h = h_s + (V_2^2 - V_1^2)/(2g)$.
>
> **Work**
>
> $\rho = 1.146\text{ kg/m}^3$; $h_s = (2.50/100)(1000/1.146) = 21.81\text{ m}$; $V_1 = 10.19\text{ m/s}$, $V_2 = 15.92\text{ m/s}$; $h_v = 7.62\text{ m}$; $h = 21.81 + 7.62 = 29.43\text{ m of air}$.
>
> **Answer:** $h_s = 21.81$ m of air; $h = 29.43$ m of air

> [!question]- Part 2. Find the static fan efficiency $e_s$ in percent.
> **Hint**
>
> $e_s = e_m (h_s / h)$.
>
> **Work**
>
> $e_s = (75\%)(21.81/29.43) = 55.6\%$.
>
> **Answer:** $e_s = 55.58$ %


## Terms

> [!question]- FB1T1. Fan
> A machine that applies shaft power to a gas to increase its energy and cause it to flow, used where pressure rise is low (up to about $50\text{ mmHg}$ or $6.7\text{ kPa}$) and volume flow is comparatively large.

> [!question]- FB1T2. Blower
> A fan used to force air under pressure where system resistance is imposed mainly on the discharge side (in industrial usage, a centrifugal machine compressing gas up to $241\text{ kPa}$ gage, usually not water cooled).

> [!question]- FB1T3. Exhauster
> A fan used to withdraw air under suction where the system resistance is imposed mainly on the inlet side, so its inlet operates below atmospheric pressure.

> [!question]- FB1T4. ASME pressure-ratio classification for fans, blowers, and compressors
> By discharge-to-suction pressure ratio: fans up to $1.11$, blowers from $1.11$ to $1.20$, and compressors above $1.20$.

> [!question]- FB1T5. Propeller fan
> An axial-flow fan with a propeller or disk-type wheel mounted within a ring or plate (no cylinder or guide vanes), suited for large volumes at very low pressure.

> [!question]- FB1T6. Tubeaxial fan
> An axial-flow fan consisting of a propeller or disk-type wheel enclosed inside a cylindrical housing without air guide vanes.

> [!question]- FB1T7. Vaneaxial fan
> An axial-flow fan with a disk-type wheel inside a cylinder plus a set of stationary air guide vanes before or after the wheel to recover swirl into static pressure.

> [!question]- FB1T8. Centrifugal fan
> A radial-flow fan in which gas enters axially at the wheel eye, turns $90^\circ$, and discharges radially into a scroll-type housing that recovers velocity into static pressure.

> [!question]- FB1T9. Forward-curved, backward-curved, and radial centrifugal blades
> Forward-curved blades curve with rotation (high flow at low speed, overloading power); backward-curved blades curve against rotation (highest efficiency, non-overloading); radial blades are straight, rugged, and self-cleaning for dusty gas.

> [!question]- FB1T10. Forced draft (FD), induced draft (ID), and balanced (combined) draft
> FD uses a blower to push combustion air into the furnace; ID uses an exhauster to pull flue gas out to the chimney; balanced (combined) draft uses both together.


## Theory check

> [!question]- FB1C1. What separates a blower from an exhauster, and how do forced draft and induced draft boiler fans map to them?
> The distinction is where the system resistance lies, not construction: a blower pushes against downstream (discharge) resistance, while an exhauster pulls against upstream (inlet) resistance. A forced draft fan is a blower and an induced draft fan is an exhauster.

> [!question]- FB1C2. Why does a vaneaxial fan develop higher pressure than a tubeaxial or propeller fan?
> Enclosing the wheel in a cylinder (tubeaxial) confines the flow compared with a ring-mounted propeller fan, and adding guide vanes (vaneaxial) removes swirl and converts its kinetic energy into static pressure.

> [!question]- FB1C3. Why can the static efficiency $e_s$ of a fan never exceed its mechanical efficiency $e_m$?
> Because $e_s = e_m(h_s/h)$ and $h = h_s + h_v$ with $h_v > 0$ for any moving gas, so $h_s/h < 1$. Static efficiency credits only static pressure produced, not the discharge kinetic energy.

> [!question]- FB1C4. A fan tested on standard air later handles a gas of half the density at the same speed and size. What happens to the head in metres of gas and to the water manometer reading?
> The head in metres of gas stays unchanged because internal velocities are unchanged, while the water manometer reading (and pressure rise) halves because $\Delta P = \gamma_g h$ scales directly with density.

> [!question]- FB1C5. Why must the drive motor of an induced draft (ID) fan handling hot flue gas be checked at cold-start density?
> At fixed speed a fan delivers constant volume flow while power scales directly with gas density ($P \propto \rho$). Cold air is much denser than hot flue gas, so a cold start can draw full standard-air power and overload a motor sized only for hot gas.

> [!question]- FB1C6. Why does slowing a fan by 20% with a variable-speed drive save much more power than closing a damper to cut flow by 20%?
> By the first fan law, $Q \propto N$ and $P \propto N^3$, so reducing speed to $0.8N$ cuts power to $0.8^3 = 51\%$, whereas throttling with a damper adds system resistance and saves little shaft power.

> [!question]- FB1C7. Which centrifugal blade form is preferred for a forced draft fan on clean air versus an induced draft fan on fly-ash-laden flue gas, and why?
> Backward-curved blades suit clean-air FD fans because they give the highest efficiency and a non-overloading power curve. Radial (straight) blades suit dusty ID gas because they are rugged, self-cleaning, and resist erosion and fouling.

> [!question]- FB1C8. In Bernoulli's equation for a fan with suction below atmospheric and discharge above atmospheric, what happens if you drop the minus sign on the inlet reading?
> Instead of adding the magnitudes in $P_2 - P_1 = P_2 - (-|P_1|)$, dropping the sign subtracts them, severely understating static head, total head, air power, and calculated efficiency.
