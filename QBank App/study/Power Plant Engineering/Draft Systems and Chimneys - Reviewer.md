---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Power Plant Design with Renewable Energy
topic: "Boilers & steam generators"
drill: ppe-chimney-alco
board-subject: PIPE
tags:
  - power-plant-engineering
  - Boilers-and-steam-generators
  - reviewer
---
# Draft Systems and Chimneys - Reviewer

> [!abstract] What this lesson asks for
> - Define draft, draft loss, breeching, baffles, chimney versus stack, gas-loop cleaners, and the four draft types.
> - Solve chimney height $H$ from draft in $\text{mm H}_2\text{O}$, $\text{cm H}_2\text{O}$, $\text{kPa}$, or gauge height, with or without stack friction.
> - Size chimney top diameter $D$ from firing rate, $\text{A/F}$ (with ash subtraction), gas density, and actual velocity $V_a$.
> - Scale $H$ and $D$ for altitude, and compute maximum discharge temperature and chimney thermal efficiency.
> - Compute draft fan power, exit velocity, duct friction loss, and available draft per $30\ \text{m}$ ($D_{30}$) in SI and Capote units.

Full treatment, derivations, and all worked steps: [[Draft Systems and Chimneys]].

## 1. Terms

- **Draft (draught):** Pressure difference between furnace gases and outside air that drives air and flue gas through the boiler.
- **Draft loss:** Pressure drop from friction and obstructions (ducts, breeching, stack, tubes, baffles, fuel bed, dampers, air preheater, economizer, soot/ash, firing rate); scales roughly with $V^2$.
- **Breeching and baffles:** Breeching connects the boiler outlet to the chimney base; baffles direct flue gas across water tubes.
- **Chimney vs. stack:** A chimney is brick or concrete ($k = 2.7$, lower heat loss); a stack is steel plate ($k = 2.4$). Both disperse flue gas at height and produce natural draft.
- **Gas loop:** Full air-and-gas circuit from air intake to chimney exit; creates combustion conditions, supplies fuel and air in proportion, and discharges products safely.
- **Flue gas cleaners:** Gravitational (settling chambers), inertial (baffle, louvre, cyclone), and electrical (electrostatic precipitator, ESP).
- **Required vs. available draft:** Required draft overcomes all system losses; available draft is what the chimney and fans produce.

![[9.6-01-draft-system-gas-path.webp|420]]
*Draft system gas path from FD fan and air preheater through furnace, precipitator, ID fan, and chimney. Agulan L2.3, slide 6.*

| Draft type | Placement | Furnace pressure | Trade-off |
|---|---|---|---|
| **Natural** | Chimney alone ($\rho_a > \rho_g$) | Below atmospheric | Small boilers only; varies with weather and gas temperature |
| **Forced (FD)** | Fan at air intake pushes cold air in | Above atmospheric | Compact fan on clean air; leaks blow flame and CO out |
| **Induced (ID)** | Fan near stack base pulls hot gas out | Below atmospheric | Prevents blowback; larger, abrasion-resistant fan draws more power |
| **Balanced** | FD for air/grate; ID for boiler/back pass | Slightly negative ($-1$ to $-5\ \text{mm H}_2\text{O}$)[^balanced] | Utility standard; keeps leaks inward without excess air infiltration |

![[9.6-09-draft-fan-arrangements.webp|420]]
*Fan arrangements and furnace pressure profiles for forced, induced, and balanced draft. Drawn from Agulan L2.3, slides 7 to 10.*

> [!tip] Quick fact
> - An economizer or air preheater cools flue gas (reducing buoyancy) and adds tube-bank friction, so large boilers need mechanical draft.

## 2. Formulas

### Densities and draft head
$$\rho_a = \frac{P}{R_a T_a}, \qquad \rho_g = \frac{P}{R_g T_g}$$
$\rho$ in $\text{kg/m}^3$, local $P$ in $\text{kPa}$, $T$ in $\text{K}$, $R_a = 0.287\ \text{kJ/(kg}\cdot\text{K)}$, $R_g = 8.314/M$ (default $0.287$; English $1545/M$). Gravimetric: $1/M = \sum w_i/M_i$; volumetric: $M = \sum y_i M_i$. Use mean $T_g = (T_{g,\text{in}} + T_{g,\text{out}})/2$ when both are given.

$$h_w = (\rho_a - \rho_g)H, \qquad H = \frac{h_w}{\rho_a - \rho_g}, \qquad h_w = h_a + h_f$$
$h_w$ in $\text{mm H}_2\text{O}$ ($= \text{kgf/m}^2$), $H$ in $\text{m}$. In SI: $\Delta P = 9.81\,h_w\ \text{Pa} = 0.00981\,h_w\ \text{kPa}$. Sea-level shortcut ($101.325\ \text{kPa}$, $R = 0.287$): $h_w = 353\,H(1/T_a - 1/T_g)$.

### Velocity, flow, and diameter
$$h_g = \frac{h_w}{\rho_g}, \qquad V_t = \sqrt{2g\,h_g}, \qquad V_a = C_v V_t$$
$h_g$ in $\text{m}$ of gas; $C_v = 0.30$ to $0.50$ (default $0.40$).

$$\dot m_g = \dot m_a + \dot m_f - \dot m_{\text{ash}}, \qquad Q_g = \frac{\dot m_g R_g T_g}{P} = \frac{\dot m_g}{\rho_g}, \qquad D = \sqrt{\frac{4Q_g}{\pi V_a}}$$
Size $D$ at the **top** of a tapering chimney. Without ash, $\dot m_g = \dot m_f(\text{A/F} + 1)$.

![[draft-chimney-buoyancy-taper.webp|420]]
*Natural draft hydrostatic balance ($P_1 > P_2$) and tapering chimney geometry where $D_{\text{top}}$ governs velocity sizing. Drawn for the reading pack.*

### Altitude and thermal limits
Standard barometer at $z\ (\text{m})$: $P_2 = 101.325(1 - 2.25577 \times 10^{-5} z)^{5.2559}\ \text{kPa}$. At fixed temperatures, draft, mass flow, and velocity:
$$H_2 = H_1\left(\frac{P_1}{P_2}\right), \qquad D_2 = D_1\sqrt{\frac{P_1}{P_2}}$$
Maximum discharge ($m$ = kg air/kg fuel) and chimney efficiency ($T_g'$ = mechanical-draft exit temperature):
$$\frac{T_g}{T_a} = \frac{2(m + 1)}{m}, \qquad \eta_{\text{ch}} = \frac{g\,h_g}{c_p(T_g - T_g')} \quad (< 0.2\ \%)$$

![[draft-temperature-altitude-curves.webp|420]]
*Effect of flue gas temperature and altitude on theoretical draft $h_w$ and normalized mass discharge peaking at $T_g/T_a = 2(m+1)/m$. Computed from ideal-gas relations.*

### Draft fans and gas loop
SI fan power ($Q$ in $\text{m}^3/\text{s}$, $\Delta P_t$ in $\text{kPa}$ for $\text{kW}$, heads in $\text{m H}_2\text{O}$):
$$P_{\text{fan}} = \frac{Q\,\Delta P_t}{\eta_{\text{fan}}}, \qquad \Delta P_t = \rho_w g(h_s + h_v), \qquad \Delta P_v = \rho_w g h_v = \tfrac{1}{2}\rho V^2$$

Capote gravitational formulas ($1\ \text{cm H}_2\text{O} = 10\ \text{kgf/m}^2$, $1\ \text{metric hp} = 75\ \text{kgf}\cdot\text{m/s} = 0.7355\ \text{kW}$):
$$D = \frac{\rho}{10}\left(\frac{f\,V^2 H}{2g\,R}\right)\ \text{cm H}_2\text{O}, \qquad W = v\,\Delta P_s + \frac{V_2^2 - V_1^2}{2g}\ \text{kg}\cdot\text{m/kg}$$
$$\text{HP}_t = \frac{Q\,\Delta P_t}{450}, \qquad \text{HP}_s = \frac{Q\,\Delta P_s}{450}, \qquad e_{ft} = \frac{\text{HP}_t}{\text{SHP}}, \qquad e_{fs} = \frac{\text{HP}_s}{\text{SHP}}$$
$$D_{30} = k(\rho_a - \rho_g) - 0.007578\,\rho_g\sqrt{\frac{V^5}{Q_g}}\ \text{cm H}_2\text{O}$$
$R = A/P_{\text{wet}}$ ($D_{\text{duct}}/4$ round); $f = 0.005$ (air/steel), $0.007$ (air/masonry), $0.014$ (flue gas); in $\text{HP} = Q\,\Delta P/450$, $Q$ is in $\text{m}^3/\text{min}$ and $\Delta P$ in $\text{cm H}_2\text{O}$[^ahp-units]; $k = 2.7$ (brick) or $2.4$ (steel); $Q_g$ in $D_{30}$ is in $\text{m}^3/\text{s}$; $e_{mn} = \text{actual draft}/\text{theoretical draft}$.

![[9.6-10-gas-loop-path.webp|420]]
*The gas loop from FD fan and air preheater through boiler passes, economizer, precipitator, and ID fan to the chimney. After Capote & Mandawe, p. 481.*

## 3. Worked answers

**1. Natural draft chimney and $D_{30}$** *(Pack WE 1 & WE 6)*
Given: $\dot m_f = 900\ \text{kg/h}$, $\text{A/F} = 16$, $t_g = 300\ ^\circ\text{C}$, $t_a = 32\ ^\circ\text{C}$, $P = 101.325\ \text{kPa}$, $H = 30\ \text{m}$, $C_v = 0.40$, $R = 0.287$, brick ($k = 2.7$).
$\rho_a = 101.325 / [(0.287)(305.15)] = 1.1570\ \text{kg/m}^3$, $\rho_g = 101.325 / [(0.287)(573.15)] = 0.6160\ \text{kg/m}^3$
$h_w = (1.1570 - 0.6160)(30) = \boxed{16.23\ \text{mm H}_2\text{O}}$ ($159.2\ \text{Pa}$)
$h_g = 16.23 / 0.6160 = 26.35\ \text{m}$, $V_t = \sqrt{2(9.81)(26.35)} = \boxed{22.74\ \text{m/s}}$, $V_a = 0.40(22.74) = \boxed{9.09\ \text{m/s}}$
$Q_g = [900(17)/3600](0.287)(573.15)/101.325 = \boxed{6.900\ \text{m}^3/\text{s}}$
$D = \sqrt{4(6.900)/[\pi(9.09)]} = \boxed{0.983\ \text{m}}$
$D_{30} = 2.7(1.1570 - 0.6160) - 0.007578(0.6160)\sqrt{9.10^5/6.90} = \boxed{1.02\ \text{cm H}_2\text{O}}$

**2. Stack height with 15 % friction loss** *(ALCO No. 8, Oct. 1995)*
Given: $h_a = 6.239\ \text{cm H}_2\text{O}$, $h_f = 0.15\,h_w$, $t_g = 149\ ^\circ\text{C}$, $M = 30$, $t_a = 21\ ^\circ\text{C}$, $P = 101.325\ \text{kPa}$ ($T = t + 273$).
$h_w = 6.239/0.85 = 7.340\ \text{cm H}_2\text{O} = 73.40\ \text{kg/m}^2$
$\rho_a = 101.325/[(0.287)(294)] = 1.201\ \text{kg/m}^3$, $\rho_g = 101.325/[(8.314/30)(422)] = 0.866\ \text{kg/m}^3$
$H = 73.40/(1.201 - 0.866) = \boxed{219.5\ \text{m}}$ (choice: $220\ \text{m}$)

**3. Altitude stack with gravimetric analysis** *(ALCO Nos. 5 & 6, Apr. 1990)*
Given: $P = 96.53\ \text{kPa}$, $t_a = 23.88\ ^\circ\text{C}$, $\dot m_g = 5.0\ \text{kg/s}$, $t_{g,\text{in}} = 200\ ^\circ\text{C}$, $t_{g,\text{out}} = 160\ ^\circ\text{C}$, mass $18\ \%\ \text{CO}_2$, $7\ \%\ \text{O}_2$, $75\ \%\ \text{N}_2$, $\Delta P = 0.20\ \text{kPa}$, $C_v = 0.40$.
$1/M = 0.18/44 + 0.07/32 + 0.75/28 = 0.03306 \Rightarrow M = 30.24$, $R_g = 0.2749\ \text{kJ/(kg}\cdot\text{K)}$
$T_g = (200 + 160)/2 + 273 = 453\ \text{K}$
$\rho_g = 96.53/[(0.2749)(453)] = 0.7752\ \text{kg/m}^3$, $\rho_a = 96.53/[(0.287)(296.88)] = 1.1329\ \text{kg/m}^3$
$H = 0.20/[(1.1329 - 0.7752)(0.00981)] = \boxed{57.0\ \text{m}}$
$h_g = 0.20/[(0.7752)(0.00981)] = 26.30\ \text{m}$, $V_a = 0.40\sqrt{2(9.81)(26.30)} = 9.09\ \text{m/s}$
$D = \sqrt{4(5.0/0.7752)/[\pi(9.09)]} = \boxed{0.951\ \text{m}}$

**4. Sea level vs. 5000 ft altitude** *(Agulan SP 17)*
Given: $h_w = 25.4\ \text{mm H}_2\text{O}$, $t_a = 15.5\ ^\circ\text{C}$, $P_1 = 101.325\ \text{kPa}$, $\dot m_g = 45.36\ \text{kg/s}$, $\rho_{g1} = 0.7202\ \text{kg/m}^3$, $V = 7.62\ \text{m/s}$, $z = 1524\ \text{m}$.
$\rho_{a1} = 101.325/[(0.287)(288.65)] = 1.2231\ \text{kg/m}^3$
$H_1 = 25.4/(1.2231 - 0.7202) = \boxed{50.5\ \text{m}}$, $D_1 = \sqrt{4(45.36/0.7202)/[\pi(7.62)]} = \boxed{3.24\ \text{m}}$
$P_2 = 101.325(1 - 2.25577 \times 10^{-5} \times 1524)^{5.2559} = 84.31\ \text{kPa}$
$H_2 = 50.51(101.325/84.31) = \boxed{60.7\ \text{m}}$, $D_2 = 3.24\sqrt{101.325/84.31} = \boxed{3.56\ \text{m}}$

**5. Forced draft fan: SI and Capote units** *(Agulan SP 16 & Capote WE 7)*
*(a) SI with local $g = 9.67\ \text{m/s}^2$:* $P = 101.325\ \text{kPa}$, $t = 40\ ^\circ\text{C}$, $h_s = 165\ \text{mm}$, $h_v = 12\ \text{mm H}_2\text{O}$, $P_{\text{in}} = 50\ \text{kW}$, $\eta_{\text{fan}} = 65\ \%$.
$\rho = 101.325/[(0.287)(313.15)] = 1.1274\ \text{kg/m}^3$, $\Delta P_t = (1000)(9.67)(0.177) = 1711.6\ \text{Pa}$
$Q = (0.65)(50{,}000)/1711.6 = \boxed{18.99\ \text{m}^3/\text{s}}$, $V = \sqrt{2(1000)(9.67)(0.012)/1.1274} = \boxed{14.35\ \text{m/s}}$
*(b) Capote:* $Q = 300\ \text{m}^3/\text{min}$, $v = 0.85\ \text{m}^3/\text{kg}$, $\Delta P_s = 12\ \text{cm H}_2\text{O} = 120\ \text{kg/m}^2$, $V_2 = 15\ \text{m/s}$, $\text{SHP} = 12\ \text{hp}$.
$W = (0.85)(120) + 15^2/[2(9.81)] = \boxed{113.5\ \text{kg}\cdot\text{m/kg}}$, $\Delta P_t = 12 + (11.468/0.85)/10 = 13.349\ \text{cm H}_2\text{O}$
$\text{HP}_t = (300)(13.349)/450 = \boxed{8.90\ \text{hp}}$, $\text{HP}_s = (300)(12)/450 = \boxed{8.00\ \text{hp}}$
$e_{ft} = 8.90/12 = \boxed{74.2\ \%}$, $e_{fs} = 8.00/12 = \boxed{66.7\ \%}$

## 4. Traps

- **Draft unit slip:** $(\rho_a - \rho_g)H$ is already $\text{mm H}_2\text{O}$ ($\text{kgf/m}^2$); multiplying by $9.81$ gives $\text{Pa}$ and by $0.00981$ gives $\text{kPa}$. Multiply $\text{cm H}_2\text{O}$ by $10$ before dividing by $(\rho_a - \rho_g)$.
- **Kelvin and mean temperature:** Always use Kelvin. Average entering and leaving stack temperatures when both are given; if an explicit average chimney temperature is stated alongside an entering temperature (ALCO No. 9), use that average.
- **Local barometer and altitude:** Use the stated local barometric pressure for both $\rho_a$ and $\rho_g$. Higher altitude increases both $H$ ($\propto P_1/P_2$) and $D$ ($\propto \sqrt{P_1/P_2}$).
- **Friction percentage:** If friction is $15\ \%$ of theoretical draft, $h_w = h_a / 0.85$, not $1.15\,h_a$.
- **Gas column and velocity:** $h_w/\rho_g$ is metres of gas. Size a tapering chimney at its top using $V_a = C_v V_t$ ($C_v = 0.40$ default), but never apply $C_v$ when the stem already gives an actual or allowable velocity.
- **Ash and gas analysis:** Subtract ash from coal mass ($\dot m_g = \dot m_a + \dot m_f - \dot m_{\text{ash}}$). Use $1/M = \sum w_i/M_i$ for mass fractions and $M = \sum y_i M_i$ for mole fractions.
- **Printed source misprints:** Capote & Mandawe (pp. 482 to 483) prints "cfm" instead of $\text{m}^3/\text{min}$ in $\text{HP} = Q\,\Delta P/450$, and prints "Static Hp" instead of shaft hp in the fan-efficiency denominators[^fan-eff]. ALCO No. 3 prints $0.278$ on one line for $R = 0.287$, and ALCO No. 7 prints $\rho_a = 1.189$ instead of $1.181$.

[^balanced]: Agulan L2.3, slide 10 defines balanced draft as atmospheric static pressure; in practice FD and ID fans hold $-1$ to $-5\ \text{mm H}_2\text{O}$ so leaks draw air inward.
[^ahp-units]: Capote & Mandawe pp. 482 to 483 print "cfm" for $Q$; the constant $450$ comes from $(Q/60)(10\,\Delta P)/75$ with $Q$ in $\text{m}^3/\text{min}$ and $\Delta P$ in $\text{cm H}_2\text{O}$.
[^fan-eff]: Capote & Mandawe p. 483 prints "Static Hp" in both denominators; total and static fan efficiencies divide air hp by shaft (brake) hp.
