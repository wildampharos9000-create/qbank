---
type: reviewer
area: "Power and Industrial Plant Engineering"
subject: Refrigeration Systems
topic: "Absorption & special systems"
drill: ref-multi-stage-cascade-and-absorption
board-subject: PIPE
tags:
  - refrigeration-systems
  - reviewer
---

# Multi-Stage, Cascade, and Absorption Refrigeration - Reviewer

> [!abstract] What this lesson asks for
> - Two-stage vapor compression: optimum intermediate pressure, flash-intercooler mass flow ratio, compressor powers, and COP (one or two evaporators).
> - Cascade refrigeration: cascade condenser energy balance, loop mass flows, total power, and overall COP.
> - Air-cycle (reversed Brayton / reversed Joule): absolute temperatures, refrigerating effect, net work, and ideal COP.
> - Steam-jet vacuum refrigeration: chilled-water flow, flashed-vapor mass flow, and vapor volume flow.
> - Vapor-absorption refrigeration: fluid pairs ($\text{NH}_3$-$\text{H}_2\text{O}$, $\text{H}_2\text{O}$-$\text{LiBr}$), component roles, generator heat input, actual COP, and $\text{COP}_{\max}$.

Full treatment, derivations, and self-checks: [[Multi-Stage, Cascade, and Absorption Refrigeration]].

## 1. Terms

- **Multi-stage vapor compression:** A single-refrigerant cycle split into low- and high-stage compressors with a flash intercooler to reduce pressure ratio, discharge temperature, and throttling loss across large temperature lifts.
- **Flash tank (flash intercooler):** An intermediate-pressure vessel that routes flash vapor to high-stage suction and desuperheats low-stage discharge vapor to saturation.
- **Cascade refrigeration:** Two separate vapor-compression loops coupled at a **cascade condenser**, where the low-temperature loop rejects heat to the high-temperature evaporator. Used below $-46\ ^\circ\text{C}$ down to about $-100\ ^\circ\text{C}$, allowing two different refrigerants (such as R-23 or $\text{CO}_2$ below, R-134a or $\text{NH}_3$ above).
- **Direct-contact cascade condenser:** A mixing chamber replacing the closed heat exchanger when both cascade loops use the same refrigerant.
- **Cryogenic range:** Temperatures from $-250\ ^\circ\text{F}$ to $-459\ ^\circ\text{F}$ (about $-157\ ^\circ\text{C}$ to $-273\ ^\circ\text{C}$), requiring specialized cryogenic cycles beyond standard cascade loops.
- **Air-cycle (reversed Brayton / Bell-Coleman / reversed Joule):** A single-phase gas cycle (compression, constant-pressure after-cooling, turbine expansion, heat absorption) used in aircraft cabins for low weight and compact size.
- **Steam-jet vacuum refrigeration:** Uses **water** as the refrigerant; motive steam pulls a vacuum in a flash chamber so chilled water boils at $4\ ^\circ\text{C}$ to $10\ ^\circ\text{C}$.
- **Vapor-absorption refrigeration:** Replaces the compressor with an absorber, liquid solution pump, and generator driven by heat ($Q_G$). Quiet and low in shaft work, but bulky with low COP ($0.5$ to $0.8$ single-effect), fitting waste-heat, steam, or solar sources.
- **Absorber:** Cools weak solution with cooling water and absorbs evaporator vapor to form strong solution.
- **Regenerator (solution heat exchanger):** Preheats strong solution entering the generator using hot weak solution returning to the absorber.
- **Generator:** Uses external heat ($Q_G$) to boil high-pressure refrigerant vapor from the strong solution.
- **Analyzer:** Vessel above the generator that begins separating water vapor from ammonia vapor.
- **Rectifier (dephlegmator):** Cooled exchanger ahead of the condenser that performs the final removal of water vapor before ammonia enters the condenser.
- **Absorbent vs. adsorbent:** An **absorbent** takes fluid into its bulk (water absorbing $\text{NH}_3$); an **adsorbent** holds it on a solid surface (silica gel).

| Pair | Refrigerant | Absorbent | Typical Use | Rectifier? |
| :---- | :---- | :---- | :---- | :---- |
| $\text{NH}_3$-$\text{H}_2\text{O}$ | Ammonia | Water | Sub-zero industrial | Yes (water is volatile) |
| $\text{H}_2\text{O}$-$\text{LiBr}$ | Water | Lithium bromide | Air-conditioning ($> 0\ ^\circ\text{C}$) | No ($\text{LiBr}$ is non-volatile) |

## 2. Formulas

Symbols: $Q_A, Q_E$ = cooling capacity ($\text{kW}$, $1\ \text{TR} = 3.516\ \text{kW}$); $P$ = absolute pressure ($\text{kPa}$); $h$ = enthalpy ($\text{kJ/kg}$); $m, \dot{m}$ = mass flow ($\text{kg/s}$); $W$ = power ($\text{kW}$); $T$ = absolute temperature ($\text{K}$ or $^\circ\text{R}$); $t$ = temperature ($^\circ\text{C}$); $v$ = specific volume ($\text{m}^3/\text{kg}$); $x$ = quality.

### Two-stage compression with flash intercooler

![[ref-06-two-stage-flash-intercooler.png|420]]
*Two-stage compression with flash tank and intercooler (states 1 to 8). Capote, pp. V-15 to V-16.*

$$P_2 = \sqrt{P_1 P_4}, \qquad m_1 = \frac{Q_A}{h_1 - h_8}, \qquad m_3 = m_1 \frac{h_2 - h_7}{h_3 - h_6}$$

$$W_{\text{total}} = m_1(h_2 - h_1) + m_3(h_4 - h_3), \qquad \text{COP} = \frac{Q_A}{W_{\text{total}}}$$

Here $h_1 = h_g(P_1)$, $h_8 = h_7 = h_f(P_2)$, and $h_6 = h_5 = h_f(P_4)$.[^1] With a second evaporator at $P_2$: $m_6 = Q_{\text{high}} / (h_3 - h_6)$, $m_1 = Q_{\text{low}} / (h_1 - h_8)$, and $\text{COP} = (Q_{\text{low}} + Q_{\text{high}}) / (W_{\text{low}} + W_{\text{high}})$.

### Cascade refrigeration

![[ref-08-cascade-refrigeration.png|420]]
*Cascade system coupling low-temp (states 1 to 4) and high-temp (states 5 to 8) loops. Capote, p. V-19.*

$$m_1 = \frac{Q_A}{h_1 - h_4}, \qquad m_5 = m_1 \frac{h_2 - h_3}{h_5 - h_8}$$

$$W_{\text{total}} = m_1(h_2 - h_1) + m_5(h_6 - h_5), \qquad \text{COP} = \frac{Q_A}{W_{\text{total}}}$$

For a direct-contact cascade condenser (same refrigerant), the same $m_5 / m_1$ ratio holds and $P_2 = \sqrt{P_1 P_6}$.

### Air-cycle (reversed Brayton) refrigeration

![[ref-09-air-cycle-refrigeration.png|420]]
*Air-cycle layout and T-s diagram (states 1 to 4). Capote, pp. V-21 to V-22.*

With $c_p = 1.0062\ \text{kJ/(kg}\cdot\text{K)}$ and $k = 1.4$:

$$\frac{T_2}{T_1} = \frac{T_3}{T_4} = r_p^{(k-1)/k}, \qquad RE = \dot{m} c_p (T_1 - T_4), \qquad Q_R = \dot{m} c_p (T_2 - T_3)$$

$$W_{\text{net}} = W_C - W_E, \qquad \text{COP}_{\text{ideal}} = \frac{T_1 - T_4}{(T_2 - T_3) - (T_1 - T_4)} = \frac{1}{(T_2/T_1) - 1} = \frac{1}{r_p^{(k-1)/k} - 1}$$

### Steam-jet vacuum refrigeration

![[ref-11-steam-jet-refrigeration.png|420]]
*Steam-jet vacuum refrigeration layout. Capote, p. V-23.*

$$Q_A = \dot{m}_c c_w (t_{\text{return}} - t_{\text{chilled}}), \qquad \dot{n} = \frac{Q_A}{h_3 - h_4}, \qquad \dot{V}_{\text{vap}} = \dot{n} v_3$$

Use $c_w = 4.187\ \text{kJ/(kg}\cdot\text{K)}$, $h_3 = h_f + x(h_g - h_f)$ at flash temperature, $h_4 = h_f$ at makeup temperature, and $v_3 \approx x v_g$ (wet) or $v_g$ (dry).[^2]

### Vapor-absorption refrigeration

![[ref-10-absorption-cycle.png|420]]
*Vapor-absorption cycle (states 1 to 5). Capote, p. V-24.*

Neglecting pump work $W_p$ ($m_1 = m_2 + m_3$, $m_3 = m_4 = m_5$):

$$Q_G = m_3 h_3 + m_2 h_2 - m_1 h_1, \qquad Q_E = m_3(h_5 - h_4), \qquad Q_C = m_3(h_3 - h_4)$$

$$Q_A = m_2 h_2 + m_5 h_5 - m_1 h_1, \qquad \text{COP} = \frac{Q_E}{Q_G}, \qquad \text{COP}_{\max} = \left(1 - \frac{T_0}{T_G}\right)\left(\frac{T_E}{T_0 - T_E}\right)$$

> [!tip] Quick fact Use Kelvin (or Rankine) for $T_G$, $T_0$, and $T_E$ in $\text{COP}_{\max}$. Check energy closure with $Q_G + Q_E \approx Q_C + Q_A$.

## 3. Worked answers

**1. Two-stage R-134a with flash intercooler.** Given $Q_A = 10\ \text{TR} = 35.16\ \text{kW}$, $P_1 = 164\ \text{kPa}$, $P_4 = 1017\ \text{kPa}$, $h_1 = 241.5$, $h_2 = 261.2$, $h_3 = 255.6$, $h_4 = 274.8$, $h_5 = h_6 = 108.3$, $h_7 = h_8 = 62.3\ \text{kJ/kg}$. Find $P_2$, $m_1$, $m_3$, $W_{\text{total}}$, and COP.

$$P_2 = \sqrt{(164\ \text{kPa})(1017\ \text{kPa})} = \boxed{408.4\ \text{kPa}}$$ $$m_1 = \frac{35.16\ \text{kW}}{(241.5 - 62.3)\ \text{kJ/kg}} = \boxed{0.1962\ \text{kg/s}}$$ $$m_3 = (0.1962\ \text{kg/s})\left(\frac{261.2 - 62.3}{255.6 - 108.3}\right) = \boxed{0.2649\ \text{kg/s}}$$ $$W_{\text{low}} = (0.1962\ \text{kg/s})(261.2 - 241.5)\ \text{kJ/kg} = 3.865\ \text{kW}$$ $$W_{\text{high}} = (0.2649\ \text{kg/s})(274.8 - 255.6)\ \text{kJ/kg} = 5.087\ \text{kW}$$ $$W_{\text{total}} = 3.865\ \text{kW} + 5.087\ \text{kW} = \boxed{8.95\ \text{kW}}$$ $$\text{COP} = \frac{35.16\ \text{kW}}{8.952\ \text{kW}} = \boxed{3.93}$$

**2. Cascade system.** Given $Q_A = 50\ \text{kW}$; low loop $h_1 = 225.9$, $h_2 = 255.0$, $h_3 = h_4 = 50.1\ \text{kJ/kg}$; high loop $h_5 = 247.3$, $h_6 = 276.4$, $h_7 = h_8 = 108.3\ \text{kJ/kg}$. Find $m_1$, $m_5$, $W_{\text{total}}$, and COP.

$$m_1 = \frac{50\ \text{kW}}{(225.9 - 50.1)\ \text{kJ/kg}} = \boxed{0.2844\ \text{kg/s}}$$ $$m_5 = (0.2844\ \text{kg/s})\left(\frac{255.0 - 50.1}{247.3 - 108.3}\right) = \boxed{0.4193\ \text{kg/s}}$$ $$W_1 = (0.2844\ \text{kg/s})(255.0 - 225.9)\ \text{kJ/kg} = 8.28\ \text{kW}$$ $$W_2 = (0.4193\ \text{kg/s})(276.4 - 247.3)\ \text{kJ/kg} = 12.20\ \text{kW}$$ $$W_{\text{total}} = 8.28\ \text{kW} + 12.20\ \text{kW} = \boxed{20.48\ \text{kW}}$$ $$\text{COP} = \frac{50\ \text{kW}}{20.48\ \text{kW}} = \boxed{2.44}$$

**3. Ideal reversed Joule air-cycle.** Given $T_1 = 50\ ^\circ\text{F}$, $T_2 = 160\ ^\circ\text{F}$, $T_4 = 0\ ^\circ\text{F}$. Find after-cooler exit $t_3$ ($^\circ\text{F}$) and ideal COP.

$$T_1 = 509.7\ ^\circ\text{R}, \quad T_2 = 619.7\ ^\circ\text{R}, \quad T_4 = 459.7\ ^\circ\text{R} \quad (+459.7)$$ $$T_3 = (459.7\ ^\circ\text{R})\left(\frac{619.7\ ^\circ\text{R}}{509.7\ ^\circ\text{R}}\right) = 558.9\ ^\circ\text{R}$$ $$t_3 = 558.9 - 459.7 = \boxed{99.2\ ^\circ\text{F}}$$ $$\text{COP} = \frac{1}{(619.7 / 509.7) - 1} = \boxed{4.63}$$

**4. Steam-jet vacuum refrigeration.** Given $Q_A = 100\ \text{TR} = 351.6\ \text{kW}$, return water $13\ ^\circ\text{C}$, chilled water $4\ ^\circ\text{C}$ ($h_f = 16.8$, $h_g = 2508.7\ \text{kJ/kg}$, $v_g = 157.23\ \text{m}^3/\text{kg}$), $x = 0.97$, makeup water $13\ ^\circ\text{C}$ ($h_4 = 54.6\ \text{kJ/kg}$). Find $\dot{V}_c$ ($\text{m}^3/\text{min}$) and $\dot{V}_{\text{vap}}$ ($\text{m}^3/\text{s}$).

$$\dot{m}_c = \frac{351.6\ \text{kW}}{[4.187\ \text{kJ/(kg}\cdot\text{K)}](13 - 4)\ \text{K}} = 9.330\ \text{kg/s}$$ $$\dot{V}_c = \frac{9.330\ \text{kg/s}}{1000\ \text{kg/m}^3} \times 60\ \text{s/min} = \boxed{0.560\ \text{m}^3/\text{min}}$$ $$h_3 = 16.8 + 0.97(2508.7 - 16.8) = 2433.9\ \text{kJ/kg}$$ $$\dot{n} = \frac{351.6\ \text{kW}}{(2433.9 - 54.6)\ \text{kJ/kg}} = 0.1478\ \text{kg/s}$$ $$\dot{V}_{\text{vap}} = (0.1478\ \text{kg/s})(0.97)(157.23\ \text{m}^3/\text{kg}) = \boxed{22.5\ \text{m}^3/\text{s}} \quad (\text{or } \dot{n} v_g = 23.2\ \text{m}^3/\text{s})$$

**5. Absorption chiller.** Given $Q_E = 100\ \text{kW}$, $T_E = 5\ ^\circ\text{C} = 278.15\ \text{K}$, $T_0 = 30\ ^\circ\text{C} = 303.15\ \text{K}$, $T_G = 120\ ^\circ\text{C} = 393.15\ \text{K}$, actual $\text{COP} = 0.65$. Find $Q_G$ and $\text{COP}_{\max}$.

$$Q_G = \frac{100\ \text{kW}}{0.65} = \boxed{153.85\ \text{kW}}$$ $$\text{COP}_{\max} = \left(1 - \frac{303.15\ \text{K}}{393.15\ \text{K}}\right)\left(\frac{278.15\ \text{K}}{(303.15 - 278.15)\ \text{K}}\right) = (0.2289)(11.126) = \boxed{2.55}$$

## 4. Traps

- **Gauge pressure in $P_2 = \sqrt{P_1 P_4}$:** Convert to absolute pressure ($\text{kPa abs}$ or $\text{psia}$) first.
- **Using $m_1$ for the high stage:** Flash vapor adds to high-stage suction, so $m_3 > m_1$; using $m_1$ understates $W_{\text{high}}$.
- **Celsius or Fahrenheit in temperature ratios:** Air-cycle $T_2/T_1 = T_3/T_4$ and absorption $\text{COP}_{\max}$ require $\text{K}$ or $^\circ\text{R}$. Check $T_3 < T_2$ and $T_4 < T_1$.
- **Swapping refrigerant and absorbent:** In $\text{NH}_3$-$\text{H}_2\text{O}$, ammonia is the refrigerant and water is the absorbent; in $\text{H}_2\text{O}$-$\text{LiBr}$, water is the refrigerant and $\text{LiBr}$ is the absorbent.
- **Absorbent vs. adsorbent:** Absorption is bulk uptake into liquid solution; adsorption is surface binding on a solid.
- **Analyzer vs. rectifier:** The analyzer does initial separation above the generator; the **rectifier** performs the **final** removal of water vapor before the condenser.
- **Actual absorption COP:** Board questions treat actual absorption COP as **less than 1** (pump work $W_p$ is neglected).
- **Steam-jet enthalpy sign:** Capote p. V-23 prints $h_4 - h_3$ in the denominator for $\dot{n}$; use $Q_A / (h_3 - h_4)$ since $h_3 \gg h_4$, and check that $\dot{n}$ is roughly $1\%$ to $2\%$ of $\dot{m}_c$.
- **Steam-jet temperature floor:** Water is the refrigerant, so cooling stops above $0\ ^\circ\text{C}$.

[^1]: Capote p. V-16 prints "$P_2 = \text{saturation pressure at condensing temperature}$" and "$h_2 = h_7 = h_f\text{ at }P_2$" by typographical slip; $P_4$ is the condensing pressure and $h_8 = h_7 = h_f\text{ at }P_2$.

[^2]: Capote p. V-23 writes $n h_4 + Q_A = n h_3$ and then prints $n = Q_A / (h_4 - h_3)$; solving the energy balance gives $n = Q_A / (h_3 - h_4)$.
