---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Power Plant Engineering
topic: "Hydroelectric power plants"
lesson: "Lesson 6.0 Hydroelectric Power Plant"
drill: ppe-hydroelectric
board-subject: PIPE
tags:
  - ME414
  - hydroelectric
  - reviewer
semester: 4th Year - 1st Semester
---
# Hydroelectric Power Plants - Reviewer

> [!abstract] What this lesson asks for
> - Classification by flow, load and head; pondage and storage; pumped storage.
> - Components and what each does (spillway, surge tank, penstock, draft tube).
> - Turbines: Pelton, Francis, Kaplan, propeller; selection by head and specific speed.
> - Heads, friction loss, water power, brake power and electric power.
> - The three turbine efficiencies, generator speed, peripheral coefficient, specific speed.
> - Reservoir energy, stream power, pumped storage.

Full treatment, derivations and every worked step: [[P4C.10 Hydroelectric Power Plants]]. Formula sheet and methods: Gas Turbine and Hydroelectric - Formula Sheet.

## 1. Terms

- **Hydroelectric plant:** a water turbine is the prime mover. Energy path: water (potential), turbine (mechanical), generator (electrical).
- **Run-of-river without pondage:** uses the flow as it comes; firm capacity is set by the minimum flow; base load. **With pondage:** a small pond (a day to a week) lets it follow the daily load, so it can take peak.
- **Storage plant:** a large reservoir carries water across seasons; base load.
- **Pumped storage:** head-water and tail-water ponds with a reversible pump-turbine. Pumps off-peak, generates at peak. Round trip about 70 to 80 %.
- **Plant head classes:** low below 30 m, medium 30 to 100 m, high above 100 m.

![[9.10-12-heads-of-a-hydroelectric-plant.png|420]]
*Gross head, friction loss and net head. Lesson 9.10, Section 7.1.*

![[9.10-05-main-components.png|420]]
*Components: reservoir, dam, spillway, trash rack, surge chamber, penstock, turbine, draft tube, tailrace. Slide 19.*

| Component | Function |
|---|---|
| Spillway | Safety valve for the dam; passes overflow |
| Trash rack | Keeps debris out of the penstock |
| Silt sluice | Collects and discharges mud |
| Surge tank | Protects penstock and tunnel from water hammer on load rejection |
| Penstock | Pipe from reservoir or surge tank to turbine |
| Draft tube | Expanding tube from a reaction turbine to tail water; lets the turbine sit above tailwater and recovers kinetic energy |
| Tailrace | Channel returning water to the river |

**Turbines**

| | Pelton (impulse) | Francis | Kaplan, propeller |
|---|---|---|---|
| Water arrives as | Free jets | Fills the runner | Fills the runner |
| Pressure across runner | Constant (atmospheric) | Drops | Drops |
| Flow | Tangential | Radial in, axial out | Axial |
| Draft tube | No | Yes | Yes |
| Head and flow | High, small | Medium, medium | Low, large |
| Specific speed (metric) | 5 to 70 | 60 to 400 | 300 to 1100 |
| Axis | Horizontal | Vertical | Vertical |

![[9.10-06-pelton-wheel.png|420]]
*Pelton runner and installation: nozzle, jet, buckets. Slide 27.*

![[9.10-07-francis-turbine.png|420]]
*Francis turbine: spiral casing, guide vanes, runner, draft tube. Slide 29.*

**Selection by head:** above about 300 m Pelton; 30 to 300 m Francis; below 30 m Kaplan or propeller. Lower head means higher specific speed. Propeller about 80 %, Kaplan about 93 %.

**Advantages:** no fuel cost, renewable, long life, low running cost, flood control and irrigation. **Disadvantages:** very high initial cost, long erection, long transmission lines, depends on available water, evaporation loss.

## 2. Formulas

**Heads**

$$h_g = \text{HWE} - \text{TWE}, \qquad v = \frac{Q}{\pi D^2/4}, \qquad h = h_g - h_f, \qquad e_p = \frac{h}{h_g}$$

- Darcy: $h_f = \dfrac{f_D L v^2}{2gD}$, $f_D \approx 0.02$. Morse (Fanning): $h_f = \dfrac{2 f_F L v^2}{gD}$, $f_F = f_D/4 \approx 0.005$.
- Jet or gate velocity: $v = C_v\sqrt{2gh}$, $C_v$ 0.97 to 0.99.
- Impulse head: $h = p/\gamma + v^2/2g$. Reaction head: $h = p/\gamma + z + (V_A^2 - V_B^2)/2g$.
- Stream with no head: $h = v^2/2g$.

**Power chain**

$$WP = \gamma Q h \ (\text{kW}, \gamma = 9.81\ \text{kN/m}^3), \qquad BP = WP\,e_t, \qquad EP = BP\,e_g$$

English: $WP = \gamma Q h/550$ hp, $\gamma = 62.4$ lb/ft³, $g = 32.174$ ft/s².

**Turbine efficiencies**

$$e_h = \frac{h_u}{h}, \qquad e_v = \frac{Q - Q_L}{Q}, \qquad e_m = \frac{BP}{\text{blade power}}, \qquad e_o = e_h e_v e_m$$

Blade power $= \gamma(Q - Q_L)h_u$.

**Speed**

$$N = \frac{120 f}{P}\ \text{rpm}, \qquad \phi = \frac{\pi D N}{\sqrt{2gh}}\ (N\ \text{in rev/s}), \qquad N_s = \frac{N\sqrt{\text{kW}}}{h^{5/4}}\ (\text{metric}), \qquad N_s(\text{Eng}) = 0.2623\,N_s(\text{metric})$$

Pelton $\phi$ is about 0.43 to 0.47.

**Pelton design chain**

$$Q = \frac{P}{\gamma h e_o}, \quad V = C_v\sqrt{2gh}, \quad u = \phi\sqrt{2gh}, \quad D = \frac{u}{\pi N}, \quad d = D\left(\frac{d}{D}\right), \quad q = \frac{\pi}{4}d^2V, \quad n = \frac{Q}{q}$$

**Reservoir, stream, pumped storage**

- $E = \rho g V h$ J; divide by $3.6 \times 10^6$ for kWh. Volume used $V = A\,\Delta y$.
- Stream: $P = \gamma Q (v^2/2g)$.
- Generating: head minus losses, times $e_{tg}$. Pumping: head plus losses, divided by $e_{pm}$.

## 3. Worked answers

**A. Penstock and power chain.** $Q = 4$ m³/s, $D = 1.8$ m, $L = 400$ m, $h_g = 100$ m, Darcy $f = 0.02$, $e_t = 0.90$, $e_g = 0.96$.

- $v = 4/(\pi(1.8)^2/4) = 1.572$ m/s
- $h_f = 0.02(400)(1.572)^2/(2 \times 9.81 \times 1.8) = 0.560$ m
- $h = 100 - 0.560 = \boxed{99.44}$ m; $e_p = 99.44$ %
- $WP = 9.81(4)(99.44) = 3902$ kW
- $BP = 3902(0.90) = 3512$ kW; $EP = 3512(0.96) = \boxed{3371}$ kW

**B. Pelton design.** $P = 5000$ kW, $h = 300$ m, $N = 360$ rpm, $e_o = 0.85$, $C_v = 0.98$, $\phi = 0.45$, $d/D = 0.06$.

- $Q = 5000/(9.81 \times 300 \times 0.85) = \boxed{1.999}$ m³/s
- $\sqrt{2gh} = \sqrt{2(9.81)(300)} = 76.72$ m/s
- $V = 0.98(76.72) = 75.19$ m/s; $u = 0.45(76.72) = 34.52$ m/s
- $D = 34.52/(\pi \times 360/60) = \boxed{1.832}$ m
- $d = 0.06(1.832) = 0.1099$ m; $q = (\pi/4)(0.1099)^2(75.19) = 0.713$ m³/s
- $n = 1.999/0.713 = 2.80$, so **3 jets** (round up)

**C. Specific speed.** $N = 360$ rpm, 8000 kW, $h = 200$ m.

- $N_s = 360\sqrt{8000}/(200)^{1.25} = \boxed{42.8}$ (metric: Pelton range)
- English: $0.2623(42.8) = 11.2$

**D. Pumped storage.** $V = 1 \times 10^6$ m³, ponds 300 m apart, loss 8 m each way, $e_{tg} = 0.90$, $e_{pm} = 0.87$.

- $E_g = 2.725(1)(300 - 8)(0.90) = 716.1$ MWh
- $E_p = 2.725(1)(300 + 8)/0.87 = 964.7$ MWh
- Round trip $= 716.1/964.7 = \boxed{74.2\ \%}$

## 4. Traps

- **Two head scales:** plant classes break at 30 and 100 m; turbine selection breaks at 30 and 300 m. Read which one is asked.
- Friction "as a percent of head" comes off the **gross** head, not the net head.
- Pelton: no draft tube and no $z$ term (the height is lost). Reaction turbine: draft tube, $z$ counts.
- Velocity term in the reaction head is inlet minus exit. If the exit velocity is not given, take it as zero, giving $+v^2/2g$.
- Heads use **gauge** pressure.
- Efficiencies **multiply**. $e_m$ is brake power over **blade** power, not over water power.
- $\gamma$ in kN/m³ with $Q$ in m³/s and $h$ in m gives kW directly. English: divide by 550 for hp.
- Morse goes with Fanning $f = 0.005$; Darcy goes with $f = 0.02$.
- $\phi$ uses rev/s; $N_s$ and $120f/P$ use rpm. Using rpm for $\phi$ gives a diameter 60 times too small.
- Poles are always even. A speed needing 13.09 poles is not synchronous.
- Match specific-speed units before reading the range table: English $N_s$ times 3.81 is the metric value.
- Pelton jets round **up**.
- Energy delivered divided by efficiency gives the energy taken from the water.
- Flow duration: tied months take the higher percentage. Firm power is at the lowest flow.
