---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Industrial Plant Engineering
topic: "Steam distribution, piping & steam traps"
drill: ipe-piping-systems
board-subject: PIPE
tags:
  - industrial-plant-engineering
  - piping-systems
  - reviewer
---

# Piping Systems - Reviewer

> [!abstract] What this lesson asks for
> - Distinguish pipe from tube, state fixed-OD (NPS) and mill-length rules, and match pipe materials, joints, fittings, valves, steam traps, and colors to service.
> - Compute minimum wall $t_m$, nominal wall $t$ with $12.5\%$ mill tolerance, pipe schedule, and maximum service pressure $P_{\text{max}}$.
> - Size steam pipe bore $D_i$ from flow and velocity, and calculate warm-up condensate load.

Full treatment, derivations, and all worked steps: [[Piping Systems]].

## 1. Terms

- **Pipe vs. tube:** A **pipe** is a round tube conforming to nominal pipe size (NPS). Outside diameter (OD) is fixed per NPS (NPS 6 is always $168.3\ \text{mm}$ OD), so higher schedules thicken inward and shrink the bore; from NPS 14 up, NPS equals actual OD in inches. A **tube** is any hollow product with a continuous periphery, sized by actual OD and wall thickness.
- **Mill length and run:** Single random mill length is $4880$ to $6000\ \text{mm}$ ($16$ to $20\ \text{ft}$); double random length is $9150$ to $10{,}675\ \text{mm}$ ($30$ to $35\ \text{ft}$). A **run** is a multi-piece pipe length, or the inline portion of a fitting distinct from its branch.

![[piping-01-nps-od-schedule.webp|420]]
*Fixed OD across schedules for NPS 6 pipe vs. tube sizing (ASME B36.10M; Capote & Mandawe p. 623).*

- **Pipe materials:** **Carbon steel** owes its strength chiefly to carbon (steam/feedwater mains). **Black pipe** is ungalvanized steel (steam, fuel, fire mains). **Galvanized pipe** is zinc-coated steel (cold water; zinc peels in hot steam). **Wrought iron** is refined in a puddling furnace with $1$ to $3\%$ slag and $\le 0.1\%$ carbon.[^1] **Wrought pipe** covers worked steel and wrought iron (furnace-welded from skelp or seamless). **Cast iron** serves buried water mains but is brittle ($\le 0.7\ \text{MPa}$). **Copper/brass** serve water and halocarbons, never ammonia ($\text{NH}_3$ attacks copper alloys; use iron or steel).
- **Joints:** **Bell and spigot** joins cast-iron pipe with cement, oakum, lead, or rubber caulked into the bell around the spigot. **Butt weld** joins beveled ends edge-to-edge on high-pressure mains. **Socket weld** inserts small pipe ($\le \text{NPS 2}$) into a female socket with a fillet weld. **Compression joints** tighten nuts to press tapered ferrules onto tubing. **Screwed joints** (couplings, nipples, unions) fit small bores ($< 100\ \text{mm}$); **flanged joints** bolt companion flanges with a gasket.
- **Fittings and flanges:** **Bull head tee** has a branch larger than its run. **Street elbow** has one male and one female threaded end. **Cross-over** is a small U-shaped double offset passing one pipe over another in the same plane. **Expansion loop** is a large-radius bend absorbing thermal growth. **Header** (or **manifold**) collects steam from parallel boilers. **Saddle flange** curves to fit a boiler or tank; **screwed flange** threads onto pipe.

![[10.1-03-pipe-fittings.webp|420]]
*Tee and bull head tee, street elbow, cross-over, expansion loop, header, and saddle flange (Capote & Mandawe pp. 623 to 624).*

- **Steam valves and pressure classes:** The **bonnet** guides and supports the stem. **Gate valves** lift a wedge for low-resistance isolation (fully open or closed only; used on headers and before a gauge **siphon**). **Globe valves** throttle and regulate with high pressure drop even wide open. **Check valves** allow one-way flow (feedwater backflow prevention). **Plug cocks** give quarter-turn shutoff with less resistance than globe valves. **Relief valves** open automatically on overpressure (safety valves pop open for steam). **Blow-off valves** purge mud drums; **stop-check valves** isolate parallel boilers against backflow. **Standard pressure** is $\le 862\ \text{kPa}$ ($125\ \text{psi}$); **medium pressure** is $862$ to $1207\ \text{kPa}$ ($125$ to $175\ \text{psi}$).

![[10.1-05-gate-globe-check-valves.webp|420]]
*Gate, globe, and check valves in section (Capote & Mandawe pp. 623 to 624).*

- **Refrigeration valves:** Close the **king valve** (receiver outlet) first to pump down and secure the plant; the **charging valve** sits between king and expansion valves. A **solenoid valve** (coil vertically above valve) is driven by room thermostat to feed the expansion valve; closing it stops the compressor via the **low-pressure cutout**. The **relief valve** sits on the compressor discharge side before the discharge stop valve, backed by a **high-pressure cutout**. A **back-pressure regulating valve** holds fixed evaporator pressure. No service valve sits at the condenser outlet.
- **Steam traps:** Automatic valves discharging condensate and air while holding live steam (behind a **strainer**). Failing closed waterlogs the unit; failing open blows live steam; working traps show a $10$ to $20\ ^\circ\text{F}$ drop across inlet and outlet. **Return traps** return condensate to the boiler; **nonreturn traps** discharge to a receiver or drain.
  - **Mechanical** (density): continuous float, upright bucket, inverted bucket; discharges near steam temperature (float with automatic air vent clears air best).
  - **Thermostatic** (temperature): balanced-pressure, bimetallic; discharges subcooled condensate.
  - **Thermodynamic** (velocity/flash steam): disc trap; discharges near steam temperature.

![[piping-06-steam-traps.webp|420]]
*Mechanical, thermostatic, and thermodynamic steam trap families (Labra p. 30).*

- **Identification colors:** Water = green; steam = silver-grey; acids/alkalis = violet; air = light blue; electricity = light orange; communications = white; oils = brown; gases/vapors = yellow ochre; other fluids/drains = black; fire fighting = safety red; hazardous service = safety yellow. Newer PSME Code keys list acetylene as orange and ammonia as yellow.

![[10.1-01-pipe-identification-colors.webp|420]]
*Eleven-color plant pipe identification code (Capote & Mandawe p. 625).*

## 2. Formulas

Use identical pressure units for $P$ and $S$; $D$ (outside diameter), $C$ (corrosion/thread allowance), $t_m$, and $t$ are in $\text{mm}$ ($t_m < D/6$).

$$\text{Barlow: } t = \frac{PD}{2S}, \qquad \text{Power piping: } t_m = \frac{PD}{2S + 2yP} + C$$

$$\text{Gas/air } (\le 232\ ^\circ\text{C}) \text{ & refrigeration: } t_m = \frac{PD}{2S + 0.8P} + C$$

ASME B31.1 $y$: ferritic/carbon steel $0.4$ ($\le 482\ ^\circ\text{C}$), $0.5$ ($510\ ^\circ\text{C}$), $0.7$ ($\ge 538\ ^\circ\text{C}$); austenitic steel $0.4$ ($\le 566\ ^\circ\text{C}$); cast iron $0$.[^2]

$$t = \frac{8}{7},t_m = \frac{t_m}{0.875}, \qquad t_{\text{min}} = 0.875,t, \qquad P_{\text{max}} = \frac{2S(t_m - C)}{D - 2y(t_m - C)}, \qquad \text{Sch} \approx \frac{1000P}{S}$$

![[piping-08-wall-thickness-tolerance.webp|420]]
*Pressure wall, allowance $C$, minimum wall $t_m$, and nominal ordered wall $t = \frac{8}{7}t_m$ (ASME B31.1; Capote & Mandawe p. 626).*

$$\dot{V} = \dot{m}v = AV, \qquad D_i = \sqrt{\frac{4\dot{m}v}{\pi V}}, \qquad h_L = K\frac{V^2}{2g}, \qquad m_{\text{cond}} = \frac{wLc_p(T_f - T_i)}{h_{fg}}$$

| Reference | Values |
| :---- | :---- |
| Velocities ($\text{m/s}$) | Water $1.5$ to $3.0$; HP sat. steam $25$ to $50$; HP sup. steam $50$ to $77$; atm. exh. $40$ to $60$; LP exh. $100$ to $120$ |
| NPS 2 / 4 / 6 / 8 OD ($\text{mm}$) | $60.3$ / $114.3$ / $168.3$ / $219.1$ |
| Sch 40 / Sch 80 wall ($\text{mm}$) | Sch 40: $3.91$ / $6.02$ / $7.11$ / $8.18$; Sch 80: $5.54$ / $8.56$ / $10.97$ / $12.70$ |

## 3. Worked answers

**1. Power piping steam main** Given: NPS 6 carbon steel ($D = 168.3\ \text{mm}$), $P = 4000\ \text{kPa}$, $T = 300\ ^\circ\text{C}$ ($y = 0.4$), $S = 110{,}000\ \text{kPa}$, $C = 1.5\ \text{mm}$. $$t_m = \frac{(4000\ \text{kPa})(168.3\ \text{mm})}{2(110{,}000\ \text{kPa}) + 2(0.4)(4000\ \text{kPa})} + 1.5\ \text{mm} = \boxed{4.52\ \text{mm}}$$ $$t = \frac{8}{7}(4.516\ \text{mm}) = \boxed{5.16\ \text{mm}} \Rightarrow \boxed{\text{NPS 6 Sch 40 } (7.11\ \text{mm})}$$ $$t_{\text{avail}} = 0.875(7.11\ \text{mm}) - 1.5\ \text{mm} = 4.7213\ \text{mm}$$ $$P_{\text{max}} = \frac{2(110{,}000\ \text{kPa})(4.7213\ \text{mm})}{168.3\ \text{mm} - 2(0.4)(4.7213\ \text{mm})} = \boxed{6313\ \text{kPa}}$$

**2. Threaded compressed-air main** Given: NPS 4 ($D = 114.3\ \text{mm}$), $P = 1000\ \text{kPa}$, $T = 60\ ^\circ\text{C}$, $S = 60{,}000\ \text{kPa}$, $C = 2.54\ \text{mm}$. $$t_m = \frac{(1000\ \text{kPa})(114.3\ \text{mm})}{2(60{,}000\ \text{kPa}) + 0.8(1000\ \text{kPa})} + 2.54\ \text{mm} = \boxed{3.49\ \text{mm}}$$ $$t = \frac{8}{7}(3.486\ \text{mm}) = \boxed{3.98\ \text{mm}} \quad (\text{Sch 40 } 6.02\ \text{mm adequate})$$

**3. Maximum pressure of an existing pipe** Given: NPS 4 Sch 80 ($D = 114.3\ \text{mm}$, $t = 8.56\ \text{mm}$), $T = 300\ ^\circ\text{C}$ ($y = 0.4$), $S = 110{,}000\ \text{kPa}$, $C = 1.5\ \text{mm}$. $$t_m = 0.875(8.56\ \text{mm}) = 7.490\ \text{mm}, \qquad t_{\text{avail}} = 7.490 - 1.5 = 5.990\ \text{mm}$$ $$P_{\text{max}} = \frac{2(110{,}000\ \text{kPa})(5.990\ \text{mm})}{114.3\ \text{mm} - 2(0.4)(5.990\ \text{mm})} = \boxed{12{,}034\ \text{kPa}}$$

**4. Steam pipe bore from flow and velocity** Given: $\dot{m} = 4800\ \text{lb/h}$, $v_g = 4.432\ \text{ft}^3/\text{lb}$, $V = 5280\ \text{ft/min}$. $$\dot{m} = \frac{4800\ \text{lb/h}}{60\ \text{min/h}} = 80.0\ \text{lb/min}, \qquad \dot{V} = (80.0\ \text{lb/min})(4.432\ \text{ft}^3/\text{lb}) = 354.56\ \text{ft}^3/\text{min}$$ $$A = \frac{354.56\ \text{ft}^3/\text{min}}{5280\ \text{ft/min}} = 0.06715\ \text{ft}^2$$ $$D_i = \sqrt{\frac{4(0.06715\ \text{ft}^2)}{\pi}} \times 12\ \text{in./ft} = \boxed{3.51\ \text{in.}}$$

**5. Warm-up condensate load** Given: $L = 180\ \text{m}$, $w = 28\ \text{kg/m}$, $c_p = 0.6\ \text{kJ/(kg}\cdot{^\circ\text{C})}$, $T_i = 2\ ^\circ\text{C}$, $T_f = 195\ ^\circ\text{C}$, $h_{fg} = 1947.6\ \text{kJ/kg}$. $$m_{\text{pipe}} = (180\ \text{m})(28\ \text{kg/m}) = 5040\ \text{kg}$$ $$Q = (5040\ \text{kg})(0.6\ \text{kJ/(kg}\cdot{^\circ\text{C})})(195 - 2)\ ^\circ\text{C} = 583{,}632\ \text{kJ}$$ $$m_{\text{cond}} = \frac{583{,}632\ \text{kJ}}{1947.6\ \text{kJ/kg}} = \boxed{299.67\ \text{kg}}$$

## 4. Traps

- **Outside diameter only:** $D$ is always pipe OD, never inside bore.
- **Mill tolerance order and factor:** Add $C$ first, then multiply the sum by $8/7$ ($1.1429$), never $1.125$. For existing pipes, multiply nominal $t$ by $0.875$ before subtracting $C$.
- **Unit matching:** Match $P$ and $S$ units; match $\dot{m}$ time units to $V$; convert $D_i$ from $\text{ft}$ to $\text{in.}$ ($\times 12$). Watch for misprinted $\text{g/m}$ instead of $\text{kg/m}$ on linear mass $w$.
- **Temperature limit:** The $0.8P$ gas/air formula holds up to $232\ ^\circ\text{C}$.
- **Hardware swaps:** Bull head tee has a **larger branch** than run; street elbow has male/female threads; cross-over is a U-shaped double offset; black pipe is ungalvanized **steel**; ammonia requires **iron or steel**, never copper or brass.[^3]
- **Valve and trap swaps:** Gate valves isolate only; globe valves throttle. Balanced-pressure and bimetallic traps are **thermostatic**; disc traps are **thermodynamic**.
- **Color editions:** Standard 11-color code puts gases under yellow ochre; newer PSME Code items key acetylene orange and ammonia yellow.

[^1]: Capote & Mandawe (p. 624) misprints "pudding furnace" and "0.50 % carbon"; correct values are puddling furnace and $\le 0.1\%$ carbon ($1$ to $3\%$ slag).

[^2]: Capote & Mandawe (p. 626) prints $2S + yP$; ASME B31.1 gives $2S + 2yP$ for seamless pipe ($E = 1$), matching $2S + 0.8P$ at $y = 0.4$.

[^3]: One older key lists brass for ammonia valves; moist ammonia attacks copper alloys, so iron or steel is correct.
