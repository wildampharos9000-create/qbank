---
type: reading-pack
area: Power and Industrial Plant Engineering
subject: Power Plant Engineering
topic: "Hydroelectric Power Plant"
subtopic:
  - "Performance analysis"
  - "Problem solving"
sources:
  - "Mallare, 06 Hydroelectric Power Plant (slides 12-28)"
status: unread
board-subject: PIPE
tags:
  - ME414
  - hydro
  - 1-hour
---
# Hydroelectric Power Plant - 1 Hour Problem Pack

> [!abstract] How to use this hour
> | Time | Do this |
> |---|---|
> | 0 to 10 min | Read **Section 1** (the 8 formulas) and **Section 2** (the 4-step method) |
> | 10 to 55 min | Problems 1 to 6, about 7 min each. For each: read **Recognize** and **Plan**, try it yourself, then check the solution |
> | 55 to 60 min | Read **Section 9** (traps) once |
>
> Full theory, if you need it later: [[Hydroelectric Power Plant - 3 Hour Reading Pack]]

---

## 1. The only formulas you need (5 min)

| # | What | Formula | Units |
|---|---|---|---|
| 1 | Net head | $h_e = h_g - h_f$ | m |
| 2 | Head at a reaction turbine (from gauge) | $h_e = \dfrac{p}{\gamma} + \dfrac{v^2}{2g} + z$ | m |
| 3 | Water power | $WP = \gamma Q h$ | kW ($\gamma = 9.81$ kN/m³) |
| 4 | Brake (shaft) power | $BP = \gamma Q h \, e_o$ | kW |
| 5 | Electric power | $EP = \gamma Q h \, e_o \, e_g$ | kW |
| 6 | Efficiency split | $e_o = e_h \times e_m \times e_v$ | – |
| 7 | Peripheral coefficient | $\phi = \dfrac{\pi D N}{\sqrt{2gh}}$, $N$ in **rps** | – |
| 8 | Specific speed | $N_s = \dfrac{0.2623\,N\sqrt{\text{kW}}}{h^{5/4}}$, $N$ in **rpm** | – |

**One idea ties them together:** power $= \gamma Q h$, then multiply by each efficiency the water passes through.

![[hydro-3h-13-head-definitions.png|460]]
*$h_g$ = headwater to tailwater; $h_f$ = lost in the penstock; $h_e$ = what reaches the turbine. (Mallare Deck 6, slide 12)*

---

## 2. The 4-step method for any hydro problem (5 min)

> [!tip] Ask these four questions, in order
> 1. **Which power is given or asked?** Water (WP), shaft (BP), or electric (EP)? This tells you which efficiencies to multiply or divide by.
> 2. **What is the head?** Given directly, or build it (gross minus friction, or pressure + velocity + elevation).
> 3. **What is the flow $Q$?** Given, or $Q = Av$, or volume ÷ time.
> 4. **Plug into $\gamma Q h \times$ efficiencies**, then solve for whatever is unknown.

**Going up or down the chain:**

| From → To | Do |
|---|---|
| WP → BP | × $e_o$ |
| BP → EP | × $e_g$ |
| EP → WP | ÷ $e_g$ ÷ $e_o$ (or ÷ overall plant efficiency) |

---

## 3. Problem 1: Run-of-river efficiency (7 min)

> [!example] Problem 1
> A run-of-river plant operates on a stream with cross-sectional area 18 m² and velocity 2.5 m/s. Electrical output is 61 kW. Find the overall efficiency. *(Mallare Deck 6, slide 21)*

> [!tip] Recognize → Plan
> **Recognize:** no head is given, only a velocity. The water's only energy is its **motion**, so the head is the velocity head $v^2/2g$.
> **Plan:** $Q = Av$ → $h = v^2/2g$ → $WP = \gamma Q h$ → $e_o = EP/WP$.

> [!success]- Solution
> **Flow**
>
> $Q = Av$
>
> $Q = (18)(2.5)$
>
> $Q = 45\ \text{m}^3\text{/s}$
>
> **Velocity head**
>
> $h = \dfrac{v^2}{2g}$
>
> $h = \dfrac{2.5^2}{2(9.81)}$
>
> $h = 0.31855\ \text{m}$
>
> **Water power**
>
> $WP = \gamma Q h$
>
> $WP = (9.81)(45)(0.31855)$
>
> $WP = 140.63\ \text{kW}$
>
> **Efficiency**
>
> $e_o = EP/WP$
>
> $e_o = 61/140.63$
>
> $\boxed{e_o = 43.4\ \%}$

---

## 4. Problem 2: Francis turbine, head and power (10 min)

> [!example] Problem 2
> Francis turbine with vertical draft tube. Penstock gauge 372.6 kPa, velocity 6 m/s, $Q = 2.5$ m³/s. $e_h = 83\ \%$, $e_o = 82\ \%$. Top of draft tube 1.5 m below casing centerline; tailrace 2.5 m below top of draft tube. Leakage negligible. Find (a) net head, (b) brake power, (c) plant output at $e_g = 92\ \%$, (d) mechanical efficiency. *(Mallare Deck 6, slide 22)*

> [!tip] Recognize → Plan
> **Recognize:** a gauge reading + velocity + elevations = build the head with formula 2 (pressure head + velocity head + elevation).
> **Plan:**
> 1. $z$ = total drop from gauge to tailrace = 1.5 + 2.5
> 2. $h_e = p/\gamma + v^2/2g + z$
> 3. $BP = \gamma Q h_e \, e_o$
> 4. $EP = BP \times e_g$
> 5. $e_m = e_o / (e_h \times e_v)$, with $e_v = 1$ because leakage is negligible

![[hydro-3h-17-francis-problem2-elevations.png|420]]

> [!success]- Solution
> **(a) Net head**
>
> $z = 1.5 + 2.5 = 4.0\ \text{m}$
>
> $p/\gamma = 372.6/9.81 = 37.982\ \text{m}$
>
> $v^2/2g = 6^2/[2(9.81)] = 1.8349\ \text{m}$
>
> $h_e = p/\gamma + v^2/2g + z$
>
> $h_e = 37.982 + 1.8349 + 4.0$
>
> $\boxed{h_e = 43.82\ \text{m}}$
>
> **(b) Brake power**
>
> $BP = \gamma Q h_e \, e_o$
>
> $BP = (9.81)(2.5)(43.817)(0.82)$
>
> $\boxed{BP = 881.2\ \text{kW}}$
>
> **(c) Plant output**
>
> $EP = BP \times e_g$
>
> $EP = (881.17)(0.92)$
>
> $\boxed{EP = 810.7\ \text{kW}}$
>
> **(d) Mechanical efficiency**
>
> $e_m = \dfrac{e_o}{e_h e_v}$
>
> $e_m = \dfrac{0.82}{(0.83)(1)}$
>
> $\boxed{e_m = 98.8\ \%}$

---

## 5. Problem 3: Reservoir drawdown (7 min)

> [!example] Problem 3
> Reservoir area 50 km², head 100 m. Consumers use $13.5 \times 10^6$ kWh in 5 hours. Overall efficiency 75 %. Find the fall in reservoir level. *(Mallare Deck 6, slide 23)*

> [!tip] Recognize → Plan
> **Recognize:** energy and an area are given; height is asked. This is **energy → volume → height**.
> **Plan:**
> 1. Energy taken from the water = energy delivered **÷** efficiency
> 2. Convert kWh → J (× 3.6 × 10⁶)
> 3. Volume $V = E/(\gamma h)$
> 4. Fall $= V/A$ (km² × 10⁶ = m²)
>
> The 5 hours is not needed: the energy is already a total.

> [!success]- Solution
> **Energy from water**
>
> $E_w = E_{\text{out}}/e_o$
>
> $E_w = 13.5 \times 10^6 / 0.75$
>
> $E_w = 18 \times 10^6\ \text{kWh} = 6.48 \times 10^{13}\ \text{J}$
>
> **Volume**
>
> $V = \dfrac{E_w}{\gamma h}$
>
> $V = \dfrac{6.48 \times 10^{13}}{(9810)(100)}$
>
> $V = 6.6055 \times 10^7\ \text{m}^3$
>
> **Fall in level**
>
> $\Delta h = V/A$
>
> $\Delta h = \dfrac{6.6055 \times 10^7}{50 \times 10^6}$
>
> $\boxed{\Delta h = 1.32\ \text{m}}$

---

## 6. Problem 4: Pelton wheel design (10 min)

> [!example] Problem 4
> Pelton wheel: 6000 kW, net head 300 m, 550 rpm, jet/wheel diameter ratio 1/10, $e_o = 0.85$, $C_v = 0.98$, $\phi = 0.46$. Find (a) water required, (b) wheel diameter, (c) jet diameter, (d) number of jets. *(Mallare Deck 6, slide 26)*

> [!tip] Recognize → Plan
> **Recognize:** Pelton + $C_v$ + $\phi$ = a design chain. Two different velocities come from the same $\sqrt{2gh}$:
> - **Jet** velocity $V = C_v\sqrt{2gh}$ → used for the **jet** flow
> - **Bucket** velocity $u = \phi\sqrt{2gh}$ → used for the **wheel** diameter
>
> **Plan:** $Q$ from power → $\sqrt{2gh}$ → $u$ → $D$ → $d$ → $V$ → flow per jet → number of jets.

> [!success]- Solution
> **(a) Water required**
>
> $Q = \dfrac{P}{\gamma h e_o}$
>
> $Q = \dfrac{6000}{(9.81)(300)(0.85)}$
>
> $\boxed{Q = 2.40\ \text{m}^3\text{/s}}$
>
> **Spouting velocity**
>
> $\sqrt{2gh} = \sqrt{2(9.81)(300)} = 76.720\ \text{m/s}$
>
> **(b) Wheel diameter**
>
> $u = \phi\sqrt{2gh} = (0.46)(76.720) = 35.291\ \text{m/s}$
>
> $N = 550/60 = 9.1667\ \text{rps}$
>
> $D = \dfrac{u}{\pi N}$
>
> $D = \dfrac{35.291}{\pi(9.1667)}$
>
> $\boxed{D = 1.226\ \text{m}}$
>
> **(c) Jet diameter**
>
> $d = D/10$
>
> $\boxed{d = 0.1226\ \text{m}}$
>
> **(d) Number of jets**
>
> $V = C_v\sqrt{2gh} = (0.98)(76.720) = 75.186\ \text{m/s}$
>
> $q = \dfrac{\pi}{4}d^2 V$
>
> $q = \dfrac{\pi}{4}(0.12255)^2(75.186)$
>
> $q = 0.8868\ \text{m}^3\text{/s per jet}$
>
> $n = Q/q = 2.3985/0.8868 = 2.70$
>
> $\boxed{n = 3\ \text{jets}}$ (round **up**: 2 jets cannot pass the water)

---

## 7. Problem 5: Number of units from specific speed (8 min)

> [!example] Problem 5
> Head 60 m, 33 m³/s available. Francis turbines of specific speed 28 at 400 rpm, $e_o = 82\ \%$. Find the maximum power and the number of units. *(Mallare Deck 6, slide 27)*

> [!tip] Recognize → Plan
> **Recognize:** "specific speed" + "number of units" = total power ÷ power of one unit. $N_s$ gives the power of **one** unit.
> **Plan:**
> 1. Total power $= \gamma Q h e_o$
> 2. Solve the $N_s$ formula for $P$ of one unit
> 3. Units $=$ total ÷ one unit
>
> **Use the 0.2623 formula.** $N_s = 28$ is in English units. Without 0.2623 you get 117 units, which is nonsense.

> [!success]- Solution
> **Total power**
>
> $P_{\text{total}} = \gamma Q h e_o$
>
> $P_{\text{total}} = (9.81)(33)(60)(0.82)$
>
> $\boxed{P_{\text{total}} = 15{,}928\ \text{kW}}$
>
> **Power of one unit**
>
> $h^{5/4} = 60^{1.25} = 166.99$
>
> $\sqrt{P_u} = \dfrac{N_s h^{5/4}}{0.2623\,N}$
>
> $\sqrt{P_u} = \dfrac{(28)(166.99)}{(0.2623)(400)}$
>
> $\sqrt{P_u} = 44.564$
>
> $P_u = 1986\ \text{kW}$
>
> **Number of units**
>
> $n = 15{,}928/1986 = 8.02$
>
> $\boxed{n = 8\ \text{units}}$

---

## 8. Problem 6: Runoff, mean flow and power (8 min)

> [!example] Problem 6
> Monthly discharges (millions of m³): Jan 40, Feb 25, Mar 20, Apr 10, May 0, Jun 50, Jul 75, Aug 100, Sep 110, Oct 60, Nov 50, Dec 40. (a) Hydrograph and mean flow, (b) flow duration curve, (c) power at mean flow for $h = 80$ m and $e_o = 85\ \%$. Months are 30 days. *(Mallare Deck 6, slide 28)*

> [!tip] Recognize → Plan
> **Recognize:** the data are **volumes per month**, not flows. Convert to m³/s by dividing by the seconds in a month.
> **Plan:**
> 1. Add all 12 volumes → divide by 12 → mean volume per month
> 2. ÷ 2,592,000 s (30 days) → mean flow in m³/s
> 3. $P = \gamma Q h e_o$
> 4. Duration curve: sort flows high to low; % of time = (number of months at or above that flow) ÷ 12

> [!success]- Solution
> **Mean flow**
>
> $\Sigma V = 580 \times 10^6\ \text{m}^3$
>
> $\bar V = 580/12 = 48.333 \times 10^6\ \text{m}^3\text{/month}$
>
> $Q = \dfrac{48.333 \times 10^6}{2{,}592{,}000}$
>
> $\boxed{Q_{\text{mean}} = 18.65\ \text{m}^3\text{/s}}$
>
> **Power at mean flow**
>
> $P = \gamma Q h e_o$
>
> $P = (9.81)(18.647)(80)(0.85)$
>
> $\boxed{P = 12.44\ \text{MW}}$
>
> **Flow duration points** (m³/s, % of time): 42.4 (8.3), 38.6 (16.7), 28.9 (25), 23.1 (33.3), 19.3 (50), 15.4 (66.7), 9.6 (75), 7.7 (83.3), 3.9 (91.7), 0 (100)

![[hydro-3h-15-hydrograph-problem6.png|440]]

![[hydro-3h-16-flow-duration-problem6.png|440]]

---

## 9. Traps to read once before the exam (5 min)

> [!warning] Top 8
> 1. **Efficiency direction:** delivered ÷ efficiency = taken from water. Taken × efficiency = delivered.
> 2. **Efficiencies multiply.** $e_m = e_o/e_h$, never $e_o - e_h$.
> 3. **No head given?** Use velocity head $v^2/2g$.
> 4. **$\phi$ uses rps**, $N_s$ uses rpm.
> 5. **Jet velocity uses $C_v$**; bucket velocity uses $\phi$.
> 6. **Round jets up.**
> 7. **$N_s$ is per unit** and its value depends on units; use 0.2623 with kW and m.
> 8. **Conversions:** km² × 10⁶ = m²; kWh × 3.6 × 10⁶ = J; 30-day month = 2,592,000 s.

> [!question]- Quick check: which power does each problem start from?
> > [!success]- Answer
> > P1: EP given, find WP. P2: WP from head, then BP, EP. P3: EP (energy) given, back to water. P4: BP given, back to Q. P5: total BP from water; unit BP from $N_s$. P6: WP from mean flow, × $e_o$.
