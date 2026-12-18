---
type: reading-pack
area: Power and Industrial Plant Engineering
subject: Heat Transfer
topic: Conduction
subtopic:
  - Conductivity concepts
  - Plane & composite walls
  - Cylinders & insulation
board-subject: PIPE
status: unread
needs:
  - "[[Energy, Work, Heat, and the First Law for Closed Systems]]"
  - "[[First-Order ODEs]]"
concepts:
  - Fourier's law of heat conduction and temperature gradient sign convention
  - Thermal conductivity k across metals, nonmetals, liquids, and gases
  - Variable thermal conductivity k(T) and mean conductivity k_m
  - Steady 1-D plane wall conduction and linear temperature profile
  - Thermal resistance analogy (conduction, convection, and linearized radiation)
  - Series composite walls, interface temperatures, and overall heat transfer coefficient U
  - Series-parallel composite walls and repeating-unit reduction
  - Thermal contact resistance and contact conductance h_c
  - Steady radial conduction in cylindrical and spherical shells
  - Inner vs. outer overall heat transfer coefficients (U_i A_i = U_o A_o)
  - Critical radius of insulation for cylinders (k/h) and spheres (2k/h)
  - Steady 1-D conduction with uniform internal heat generation
  - Multidimensional steady conduction and conduction shape factors S
sources:
  - "Çengel, Introduction to Thermodynamics and Heat Transfer, 2nd ed. (2008), Ch. 9 (§9-1 to §9-3, pp. 375-389; PDF pp. 382-396)"
  - "Çengel, Introduction to Thermodynamics and Heat Transfer, 2nd ed. (2008), Ch. 10 (§10-1 to §10-5, §10-7, pp. 404-455; PDF pp. 410-460)"
  - "Holman, Heat Transfer, 10th ed. (2009), Ch. 1 (§1-1 to §1-4, pp. 1-14; PDF pp. 26-39) and Ch. 2 (§2-1 to §2-8, pp. 27-48; PDF pp. 52-73)"
  - "PIPE Reviewer Day 8: Heat Transfer (pp. 1-10)"
  - "Capote and Mandawe, Industrial Plant Engineering, Ch. 1 Heat Transfer (carried over from existing course pack)"
tags:
  - heat-transfer
  - conduction
  - thermal-resistance
  - pipe
  - reading-pack
---

# Steady-State Conduction and Thermal Resistance Networks

> [!abstract] Overview
> This pack builds steady-state heat conduction from first principles and turns multi-layer walls, insulated pipes, spherical tanks, heat-generating wires, and buried conduits into solvable thermal circuits.
>
> **Prerequisites:** [[Energy, Work, Heat, and the First Law for Closed Systems]] (conservation of energy and heat as energy crossing a boundary due to a temperature difference) and [[First-Order ODEs]] (separating and integrating ordinary differential equations to obtain temperature profiles).
>
> **Scope and next steps:** Everything here stays in steady state ($\partial T/\partial t = 0$) across standard geometries without fins. Extended surfaces (fins) and time-dependent cooling or heating are covered in the follow-on pack on extended surfaces and transient conduction; convective film correlations for finding $h$ and radiative exchange between surfaces appear in the convection and radiation packs.

---

## 1. Fourier's law and thermal conductivity

In [[Energy, Work, Heat, and the First Law for Closed Systems]], heat is defined as energy transferred across a system boundary because of a temperature difference. Thermodynamics tells you how much total heat must cross a boundary between two equilibrium states, but it says nothing about how fast that transfer happens. Heat transfer supplies the rate law.

Consider a solid slab of thickness $L$ and cross-sectional area $A$ whose left face is held at $T_1$ and whose right face is held at a lower temperature $T_2$. At steady state, energy enters the left face at the same rate it leaves the right face, and no energy accumulates inside the slab. Experiments on uniform solids show that the steady heat transfer rate $\dot{Q}$ (in watts, $\text{W} = \text{J/s}$) is directly proportional to the cross-sectional area $A$ and the temperature difference $\Delta T = T_1 - T_2$, and inversely proportional to the thickness $L$. Writing that proportionality as an equality introduces a material property called the **thermal conductivity** $k$ (in $\text{W/m}\cdot\text{K}$ or $\text{W/m}\cdot{}^\circ\text{C}$). Taking the limit as the slab thickness shrinks to $dx$ yields the local differential form of **Fourier's law of heat conduction**.

> [!info] Definition: Fourier's Law of Heat Conduction
> For one-dimensional heat conduction in the $x$-direction, the heat transfer rate $\dot{Q}$ and heat flux $q'' = \dot{Q}/A$ are proportional to the local temperature gradient $dT/dx$:
> $$\dot{Q} = -kA\frac{dT}{dx}, \qquad q'' = -k\frac{dT}{dx}$$
> The minus sign is required by the Second Law of Thermodynamics: heat flows spontaneously from higher temperature to lower temperature. When temperature drops in the positive $x$-direction ($dT/dx < 0$), the minus sign makes $\dot{Q} > 0$ in the $+x$ direction.

![[ss-cond-01-fourier-conductivity.webp|540]]
*Figure 1. Steady 1-D plane-wall conduction geometry and thermal conductivity values from air to diamond.*

### How thermal conductivity varies by material

Thermal conductivity measures how readily microscopic energy carriers move through a substance:

- **Gases** ($k \approx 0.01\text{ to }0.15\text{ W/m}\cdot\text{K}$): Molecules are far apart and transfer kinetic energy only during random collisions. Air at room temperature has $k \approx 0.026\text{ W/m}\cdot\text{K}$, which is why trapped air pockets make fiberglass and foam strong insulators. Raising gas temperature increases molecular speed, so $k$ of a gas increases with temperature.
- **Nonmetallic solids and liquids** ($k \approx 0.1\text{ to }3\text{ W/m}\cdot\text{K}$ for common building materials and water): Energy travels as lattice vibrations (phonons). Disorder in glass, brick, wood, or plastics scatters phonons and keeps $k$ low. A highly ordered crystal lattice such as pure diamond transmits phonons with almost no scattering; its conductivity reaches $k \approx 2300\text{ W/m}\cdot\text{K}$.
- **Pure metals** ($k \approx 15\text{ to }430\text{ W/m}\cdot\text{K}$): Free electrons carry most of the thermal energy alongside lattice vibrations. Good electrical conductors (silver, copper, aluminum) are therefore good thermal conductors. Alloying a metal disrupts the lattice and scatters electrons, which is why stainless steel ($k \approx 15\text{ W/m}\cdot\text{K}$) conducts far less readily than carbon steel ($k \approx 54\text{ W/m}\cdot\text{K}$) or pure iron.

> [!tip] Quick fact
> Because a temperature difference of $1^\circ\text{C}$ equals a temperature difference of $1\text{ K}$, the units $\text{W/m}\cdot{}^\circ\text{C}$ and $\text{W/m}\cdot\text{K}$ are identical. Never add $273.15$ to a temperature difference $\Delta T$ in Fourier's law; convert to kelvin only when radiation ($T^4$) appears.

### Steady plane-wall conduction from separable ODEs

Apply the First Law to a thin slice of thickness $dx$ inside a plane wall with constant cross-sectional area $A$, steady conditions, and no internal heat generation:

$$\dot{Q}_x - \dot{Q}_{x+dx} = 0 \implies \frac{d\dot{Q}}{dx} = 0 \implies \frac{d}{dx}\left(kA\frac{dT}{dx}\right) = 0$$

This is a direct application of separable equations from [[First-Order ODEs]]. Integrating once gives $\dot{Q} = -kA(dT/dx) = \text{constant}$. Separating variables between $x = 0$ (where $T = T_1$) and $x = L$ (where $T = T_2$):

$$\dot{Q}\int_0^L \frac{dx}{A} = -\int_{T_1}^{T_2} k(T)\,dT = \int_{T_2}^{T_1} k(T)\,dT$$

Two cases follow immediately from this single integral:

1. **Constant thermal conductivity ($k = \text{const}$):** The temperature profile is a straight line, $T(x) = T_1 - (T_1 - T_2)(x/L)$, and the heat rate is
   $$\dot{Q} = kA\frac{T_1 - T_2}{L}$$
2. **Linear temperature-dependent conductivity ($k(T) = k_0(1 + \beta T)$):** Integrating $\int_{T_2}^{T_1} k_0(1 + \beta T)\,dT$ gives $k_0\left[1 + \beta\frac{T_1 + T_2}{2}\right](T_1 - T_2) = k_m (T_1 - T_2)$, where $k_m = k(T_{\text{avg}})$ is evaluated at the arithmetic average temperature $T_{\text{avg}} = (T_1 + T_2)/2$. Thus the same plane-wall formula holds with $k$ replaced by $k_m$, even though $T(x)$ curves slightly inside the wall.

> [!example] Example 1a: Heat Loss and Cost Across a Concrete Roof (Çengel Ex. 9-1)
> The roof of an electrically heated home is $6\text{ m}$ long, $8\text{ m}$ wide, and $0.25\text{ m}$ thick, made of a flat layer of concrete with $k = 0.8\text{ W/m}\cdot{}^\circ\text{C}$. The inner and outer roof surfaces are at $15^\circ\text{C}$ and $4^\circ\text{C}$ during a $10\text{-h}$ night. Determine (a) the rate of heat loss through the roof and (b) the cost of that heat loss if electricity costs $\$0.08/\text{kWh}$.
>
> **Solution:**
> 1. Cross-sectional area perpendicular to heat flow: $A = (6\text{ m})(8\text{ m}) = 48.0\text{ m}^2$.
> 2. Apply steady 1-D Fourier's law with constant $k$:
>    $$\dot{Q} = kA\frac{T_1 - T_2}{L} = (0.8\text{ W/m}\cdot{}^\circ\text{C})(48.0\text{ m}^2)\frac{15^\circ\text{C} - 4^\circ\text{C}}{0.25\text{ m}} = 1689.6\text{ W} \approx 1.690\text{ kW}$$
> 3. Total thermal energy lost in $\Delta t = 10\text{ h}$:
>    $$Q = \dot{Q}\,\Delta t = (1.6896\text{ kW})(10\text{ h}) = 16.896\text{ kWh}$$
> 4. Cost of heat loss:
>    $$\text{Cost} = (16.896\text{ kWh})(\$0.08/\text{kWh}) = \$1.35$$

> [!example] Example 1b: Plane Wall with Linearly Varying Thermal Conductivity
> A furnace lining of thickness $L = 0.20\text{ m}$ and area $A = 1.0\text{ m}^2$ has thermal conductivity $k(T) = k_0(1 + \beta T)$ with $k_0 = 1.0\text{ W/m}\cdot\text{K}$ and $\beta = 0.002\text{ }{}^\circ\text{C}^{-1}$ (where $T$ is in ${}^\circ\text{C}$). Its inner and outer faces are held at $T_1 = 400^\circ\text{C}$ and $T_2 = 100^\circ\text{C}$. Find the steady heat transfer rate.
>
> **Solution:**
> 1. Arithmetic mean temperature: $T_{\text{avg}} = (400 + 100)/2 = 250.0^\circ\text{C}$.
> 2. Mean thermal conductivity: $k_m = k_0(1 + \beta T_{\text{avg}}) = 1.0\,[1 + (0.002)(250.0)] = 1.500\text{ W/m}\cdot\text{K}$.
> 3. Heat transfer rate:
>    $$\dot{Q} = k_m A\frac{T_1 - T_2}{L} = (1.500)(1.0)\frac{400 - 100}{0.20} = 2250\text{ W} = 2.25\text{ kW}$$

> [!question]- Self-Check 1: Unit Trap in Plane-Wall Conduction
> A $6\text{-in.}$ thick firebrick wall ($k = 1.125\text{ W/m}\cdot\text{K}$) separates a hot face and a cold face whose temperatures differ by $50^\circ\text{C}$. Calculate the steady heat flux $q''$ in $\text{W/m}^2$.
>
> > [!success]- Answer
> > Convert thickness to meters first: $L = 6\text{ in.} \times 0.0254\text{ m/in.} = 0.1524\text{ m}$. Then
> > $$q'' = \frac{k\,\Delta T}{L} = \frac{(1.125)(50)}{0.1524} = 369.09\text{ W/m}^2$$
> > Leaving $L$ in inches or centimeters is one of the most frequent board-exam arithmetic errors.

---

## 2. Plane walls and thermal resistance networks

Real engineering walls rarely have fixed surface temperatures. Instead, a hot fluid (such as room air or boiler gas) touches one side and a cold fluid touches the other. Heat must pass through a convective boundary layer, conduct through one or more solid layers, and leave through a second convective boundary layer.

Rearranging Fourier's law for a plane wall reveals a direct structural match with Ohm's law in DC circuits ($I = \Delta V / R_{\text{elec}}$):

$$\dot{Q} = \frac{T_1 - T_2}{L / (kA)} = \frac{\Delta T}{R_{\text{wall}}}$$

Every steady heat-transfer mechanism between two isothermal nodes can be written in the same form $\dot{Q} = \Delta T / R$:

| Mechanism | Rate Equation | Thermal Resistance $R$ ($\text{K/W}$) | Unit-Area Resistance $R''$ ($\text{m}^2\cdot\text{K/W}$) |
| :--- | :--- | :--- | :--- |
| Plane wall conduction | $\dot{Q} = kA(T_1 - T_2)/L$ | $R_{\text{cond}} = \dfrac{L}{kA}$ | $R''_{\text{cond}} = \dfrac{L}{k}$ |
| Surface convection | $\dot{Q} = hA(T_s - T_\infty)$ | $R_{\text{conv}} = \dfrac{1}{hA}$ | $R''_{\text{conv}} = \dfrac{1}{h}$ |
| Linearized radiation | $\dot{Q} = h_{\text{rad}} A(T_s - T_{\text{surr}})$ | $R_{\text{rad}} = \dfrac{1}{h_{\text{rad}} A}$ | $R''_{\text{rad}} = \dfrac{1}{h_{\text{rad}}}$ |

For radiation between a small gray surface (emissivity $\varepsilon$, temperature $T_s$ in kelvin) and a large enclosure at $T_{\text{surr}}$ (in kelvin), factoring $T_s^4 - T_{\text{surr}}^4 = (T_s^2 + T_{\text{surr}}^2)(T_s + T_{\text{surr}})(T_s - T_{\text{surr}})$ defines the **radiation heat transfer coefficient**:

$$h_{\text{rad}} = \varepsilon \sigma (T_s^2 + T_{\text{surr}}^2)(T_s + T_{\text{surr}}), \qquad \sigma = 5.67 \times 10^{-8}\text{ W/m}^2\cdot\text{K}^4$$

When a surface loses heat by convection to a fluid at $T_\infty$ and by radiation to surroundings at $T_{\text{surr}} \approx T_\infty$, the two mechanisms act in **parallel** between the same two temperature nodes ($T_s$ and $T_\infty$), so their conductances add directly:

$$h_{\text{comb}} = h_{\text{conv}} + h_{\text{rad}}, \qquad R_{\text{surf}} = \frac{1}{h_{\text{comb}} A}$$

### Series composite walls and overall coefficient $U$

When heat flows sequentially through $n$ plane layers plus inner and outer fluid films, the same steady heat rate $\dot{Q}$ passes through every element. Summing the temperature drops across all elements gives the series resistance rule:

$$R_{\text{total}} = R_i + \sum_{j=1}^{n} R_j + R_o = \frac{1}{h_i A} + \sum_{j=1}^{n} \frac{L_j}{k_j A} + \frac{1}{h_o A}, \qquad \dot{Q} = \frac{T_{\infty,1} - T_{\infty,2}}{R_{\text{total}}}$$

Engineers also summarize a plane wall using the **overall heat transfer coefficient** $U$ (in $\text{W/m}^2\cdot\text{K}$) so that $\dot{Q} = UA\,\Delta T_{\text{overall}}$:

$$\frac{1}{U} = R''_{\text{total}} = R_{\text{total}} A = \frac{1}{h_i} + \sum_{j=1}^{n} \frac{L_j}{k_j} + \frac{1}{h_o}$$

Once $\dot{Q}$ is known, finding any unknown intermediate surface or interface temperature works just like a voltage divider: step from a known fluid temperature across the resistances between that fluid and the target interface, subtracting $\dot{Q} R$ along the direction of heat flow (or adding $\dot{Q} R$ against the direction of heat flow):

$$T_{\text{node } m} = T_{\infty,1} - \dot{Q}\sum_{\text{upstream}} R$$

![[ss-cond-02-plane-wall-network.webp|560]]
*Figure 2. Temperature profile and series thermal resistance circuit for the single-pane window in Example 2.*

> [!tip] Quick fact
> In a series network, the layer with the largest thermal resistance produces the steepest temperature drop and controls the heat rate. Adding a thick high-$k$ metal plate in series with an air film barely changes $\dot{Q}$; changing the air film or adding low-$k$ insulation changes $\dot{Q}$ by an order of magnitude.

> [!example] Example 2: Single-Pane Glass Window and Interior Surface Temperature (Çengel Ex. 10-2)
> Consider a $0.8\text{ m}$ high and $1.5\text{ m}$ wide glass window with thickness $L = 8\text{ mm}$ and $k = 0.78\text{ W/m}\cdot{}^\circ\text{C}$. The room is at $T_{\infty,1} = 20^\circ\text{C}$ ($h_1 = 10\text{ W/m}^2\cdot{}^\circ\text{C}$) and the outdoors is at $T_{\infty,2} = -10^\circ\text{C}$ ($h_2 = 40\text{ W/m}^2\cdot{}^\circ\text{C}$). Find (a) the steady rate of heat loss through the window, (b) the overall heat transfer coefficient $U$, and (c) the inner and outer glass surface temperatures $T_1$ and $T_2$.
>
> **Solution:**
> 1. Window area: $A = (0.8\text{ m})(1.5\text{ m}) = 1.20\text{ m}^2$.
> 2. Individual series resistances:
>    $$R_i = \frac{1}{h_1 A} = \frac{1}{(10)(1.20)} = 0.08333\text{ }{}^\circ\text{C/W}$$
>    $$R_{\text{glass}} = \frac{L}{kA} = \frac{0.008}{(0.78)(1.20)} = 0.00855\text{ }{}^\circ\text{C/W}$$
>    $$R_o = \frac{1}{h_2 A} = \frac{1}{(40)(1.20)} = 0.02083\text{ }{}^\circ\text{C/W}$$
> 3. Total resistance and overall coefficient $U$:
>    $$R_{\text{total}} = 0.08333 + 0.00855 + 0.02083 = 0.11271\text{ }{}^\circ\text{C/W}$$
>    $$U = \frac{1}{R_{\text{total}} A} = \frac{1}{(0.11271)(1.20)} = 7.393\text{ W/m}^2\cdot{}^\circ\text{C}$$
> 4. Heat transfer rate:
>    $$\dot{Q} = \frac{T_{\infty,1} - T_{\infty,2}}{R_{\text{total}}} = \frac{20 - (-10)}{0.11271} = 266.2\text{ W}$$
> 5. Surface temperatures (notice the indoor air film carries $74\%$ of the total resistance, while the glass carries only $7.6\%$):
>    $$T_1 = T_{\infty,1} - \dot{Q} R_i = 20 - (266.16)(0.08333) = -2.18^\circ\text{C}$$
>    $$T_2 = T_1 - \dot{Q} R_{\text{glass}} = -2.18 - (266.16)(0.00855) = -4.45^\circ\text{C}$$
>    Because $T_1 < 0^\circ\text{C}$, frost can form on the indoor face of the glass even though the room air is $20^\circ\text{C}$.

> [!example] Example 3: Three-Layer Cold-Room Composite Wall (PIPE Reviewer Day 8, Problem 1)
> A cold-storage wall measuring $6\text{ m} \times 10\text{ m}$ consists of $110\text{ mm}$ of brick ($k_1 = 1.5\text{ W/m}\cdot\text{K}$), $75\text{ mm}$ of fiberglass ($k_2 = 0.04\text{ W/m}\cdot\text{K}$), and $25\text{ mm}$ of insulating board ($k_3 = 0.06\text{ W/m}\cdot\text{K}$). Inside air is at $10^\circ\text{C}$ ($h_i = 3.1\text{ W/m}^2\cdot\text{K}$) and outside air is at $27^\circ\text{C}$ ($h_o = 2.5\text{ W/m}^2\cdot\text{K}$). Calculate (a) the overall coefficient $U$, (b) the heat gain into the room, and (c) every interface temperature.
>
> **Solution:**
> 1. Wall area: $A = (6\text{ m})(10\text{ m}) = 60.0\text{ m}^2$. Heat flows inward from $27^\circ\text{C}$ to $10^\circ\text{C}$ ($\Delta T = 17\text{ K}$).
> 2. Unit-area thermal resistances $R''$ (in $\text{m}^2\cdot\text{K/W}$):
>    $$R''_o = \frac{1}{2.5} = 0.40000, \qquad R''_{\text{brick}} = \frac{0.110}{1.5} = 0.07333, \qquad R''_{\text{fg}} = \frac{0.075}{0.04} = 1.87500$$
>    $$R''_{\text{board}} = \frac{0.025}{0.06} = 0.41667, \qquad R''_i = \frac{1}{3.1} = 0.32258$$
> 3. Total unit-area resistance and $U$:
>    $$R''_{\text{total}} = 0.40000 + 0.07333 + 1.87500 + 0.41667 + 0.32258 = 3.08758\text{ m}^2\cdot\text{K/W}$$
>    $$U = \frac{1}{R''_{\text{total}}} = 0.32388\text{ W/m}^2\cdot\text{K}$$
> 4. Heat transfer rate (using full precision):[^day8-rounding]
>    $$\dot{Q} = UA\,\Delta T = (0.32388)(60.0)(27 - 10) = 330.36\text{ W}$$
> 5. Heat flux $q'' = \dot{Q}/A = 5.5059\text{ W/m}^2$. Stepping inward from $T_{\text{out}} = 27^\circ\text{C}$:
>    - Outer brick surface: $T_{\text{out,s}} = 27 - q'' R''_o = 27 - (5.5059)(0.40000) = 24.80^\circ\text{C}$
>    - Brick-fiberglass interface: $T_{\text{brick-fg}} = 24.80 - (5.5059)(0.07333) = 24.39^\circ\text{C}$
>    - Fiberglass-board interface: $T_{\text{fg-board}} = 24.39 - (5.5059)(1.87500) = 14.07^\circ\text{C}$
>    - Inner board surface: $T_{\text{in,s}} = 14.07 - (5.5059)(0.41667) = 11.78^\circ\text{C}$
>    - Verification check across inner film: $11.78 - (5.5059)(0.32258) = 10.00^\circ\text{C} = T_{\text{in}}$.

> [!question]- Self-Check 2: Dominating Resistance Check
> In Example 3, if you doubled the brick thickness from $110\text{ mm}$ to $220\text{ mm}$, would the heat gain drop by roughly half, or by less than $3\%$? Verify with a quick calculation.
>
> > [!success]- Answer
> > Less than $3\%$. Doubling the brick adds only $0.07333\text{ m}^2\cdot\text{K/W}$ to $R''_{\text{total}} = 3.08758\text{ m}^2\cdot\text{K/W}$. The new total is $3.16091\text{ m}^2\cdot\text{K/W}$ ($+2.37\%$). The heat gain drops from $330.36\text{ W}$ to $322.69\text{ W}$, a reduction of only $2.32\%$. Fiberglass ($60.7\%$ of total resistance) governs the wall.

---

## 3. Series-parallel walls and thermal contact resistance

### Series-parallel composite walls

Real building walls contain studs, mortar joints, or steel ribs sitting side by side with insulation or brick. Heat then has **parallel paths** through the mixed layer while still passing in **series** through uniform outer layers such as plaster or foam sheathing.

To analyze a repeating wall section of area $A_u$ using a 1-D thermal network, two standard idealizations bound the true 2-D heat flow:

1. **Isothermal-plane assumption (series-parallel network, standard in Çengel and board exams):** Assume surfaces perpendicular to the main heat-flow direction are isothermal. Parallel elements inside a mixed layer share the same front and back temperatures, so their resistances combine in parallel:
   $$\frac{1}{R_{\text{parallel}}} = \frac{1}{R_a} + \frac{1}{R_b} + \dots$$
   Then $R_{\text{parallel}}$ sits in series with the uniform layers.
2. **Adiabatic-plane assumption (parallel-path network):** Assume planes parallel to the heat-flow direction are adiabatic (no sideways conduction). Each strip forms an independent series path from $T_{\infty,1}$ to $T_{\infty,2}$, and the strip heat rates add.

When the conductivities of adjacent parallel materials do not differ by orders of magnitude (such as brick and mortar, or wood studs and drywall), both bounds agree closely, and the series-parallel isothermal-plane network is the standard exam model.

### Thermal contact resistance

When two solid plates are bolted or pressed together, the macroscopic interface looks flat, but microscopically every machined surface has peaks (asperities) and valleys. Actual solid-to-solid contact occurs over only $1\%$ to $2\%$ of the nominal area; the remaining $98\%$ to $99\%$ is filled with trapped air or another interstitial fluid. Because air conducts poorly, heat lines constrict toward the tiny contact spots, creating an abrupt macroscopic **temperature drop $\Delta T_{\text{contact}}$** right at the interface.

> [!info] Definition: Thermal Contact Resistance and Contact Conductance
> Across an imperfect solid-solid interface of nominal area $A$, the interface resistance $R_c$ and **thermal contact conductance** $h_c$ (in $\text{W/m}^2\cdot\text{K}$) are defined by:
> $$q'' = h_c\,\Delta T_{\text{contact}} = \frac{\Delta T_{\text{contact}}}{R''_c}, \qquad R_c = \frac{1}{h_c A}, \qquad R''_c = \frac{1}{h_c}$$
> Because $R_c$ acts in series with the adjacent solid layers, you add $R_c = 1/(h_c A)$ directly into the series thermal circuit.

Three practical methods reduce contact resistance in equipment (such as CPU heat sinks, bolted flanges, and heat-exchanger tube sheets): increasing the clamping pressure, polishing the mating surfaces, or filling the air gaps with a high-conductivity thermal grease or soft metal foil (indium, tin, or copper).

![[ss-cond-03-series-parallel-contact.webp|580]]
*Figure 3. Series-parallel thermal network for Example 4 (left) and microscopic interface asperities causing a macroscopic contact temperature jump (right).*

> [!example] Example 4: Series-Parallel Brick-and-Mortar Wall (Çengel Ex. 10-6)
> A $3\text{ m}$ high and $5\text{ m}$ wide wall ($A_{\text{wall}} = 15\text{ m}^2$) consists of $16\text{ cm} \times 22\text{ cm}$ cross-section horizontal bricks ($k_b = 0.72\text{ W/m}\cdot{}^\circ\text{C}$) separated by $3\text{ cm}$ thick plaster mortar layers ($k_p = 0.22\text{ W/m}\cdot{}^\circ\text{C}$). On the inner side of the brick-mortar core sit a $2\text{ cm}$ plaster layer ($k_p = 0.22$) and a $3\text{ cm}$ rigid foam layer ($k_f = 0.026\text{ W/m}\cdot{}^\circ\text{C}$); on the outer side sits a $2\text{ cm}$ plaster layer ($k_p = 0.22$). Indoor air is at $20^\circ\text{C}$ ($h_1 = 10\text{ W/m}^2\cdot{}^\circ\text{C}$) and outdoor air is at $-10^\circ\text{C}$ ($h_2 = 25\text{ W/m}^2\cdot{}^\circ\text{C}$). Find the total rate of heat transfer through the entire wall.
>
> **Solution:**
> 1. Pick a **repeating unit** $1\text{ m}$ deep and $0.25\text{ m}$ high ($0.22\text{ m}$ brick + two $0.015\text{ m}$ half-mortar strips above and below). Its frontal area is $A_u = (0.25\text{ m})(1\text{ m}) = 0.25\text{ m}^2$.
> 2. Series resistances of the uniform layers on the $0.25\text{ m}^2$ unit:
>    $$R_i = \frac{1}{(10)(0.25)} = 0.400\text{ K/W}, \qquad R_1\text{ (foam)} = \frac{0.03}{(0.026)(0.25)} = 4.615\text{ K/W}$$
>    $$R_2 = R_6\text{ (plaster)} = \frac{0.02}{(0.22)(0.25)} = 0.364\text{ K/W}, \qquad R_o = \frac{1}{(25)(0.25)} = 0.160\text{ K/W}$$
> 3. Parallel core resistances ($L = 0.16\text{ m}$, brick area $0.22 \times 1 = 0.22\text{ m}^2$, each half-mortar strip area $0.015 \times 1 = 0.015\text{ m}^2$):
>    $$R_3 = R_5\text{ (mortar)} = \frac{0.16}{(0.22)(0.015)} = 48.485\text{ K/W}, \qquad R_4\text{ (brick)} = \frac{0.16}{(0.72)(0.22)} = 1.010\text{ K/W}$$
>    $$\frac{1}{R_{\text{mid}}} = \frac{1}{48.485} + \frac{1}{1.010} + \frac{1}{48.485} = 1.03125\text{ W/K} \implies R_{\text{mid}} = 0.970\text{ K/W}$$
> 4. Total resistance and heat rate for the repeating unit:
>    $$R_{\text{total},u} = 0.400 + 4.615 + 0.364 + 0.970 + 0.364 + 0.160 = 6.872\text{ K/W}$$
>    $$\dot{Q}_u = \frac{20 - (-10)}{6.872} = 4.365\text{ W}$$
> 5. Scale up to the full $15\text{ m}^2$ wall (which contains $15 / 0.25 = 60$ repeating units):
>    $$\dot{Q}_{\text{wall}} = 60 \times 4.365\text{ W} = 261.9\text{ W}$$

> [!example] Example 5: Thermal Contact Resistance Between Aluminum Plates (Çengel §10-2)
> Two $1\text{-cm}$ thick aluminum plates ($k = 237\text{ W/m}\cdot\text{K}$) are pressed together with air trapped at the interface; the measured contact conductance is $h_c = 3640\text{ W/m}^2\cdot\text{K}$. A steady heat flux of $q'' = 50\text{ kW/m}^2$ passes across the assembly. Find (a) the temperature drop across the contact interface, (b) the temperature drop across one aluminum plate, and (c) the equivalent thickness of solid aluminum that has the same resistance as the interface.
>
> **Solution:**
> 1. Interface resistance per unit area: $R''_c = 1/h_c = 1/3640 = 2.747 \times 10^{-4}\text{ m}^2\cdot\text{K/W}$.
> 2. Temperature drop across the contact interface:
>    $$\Delta T_{\text{contact}} = q'' R''_c = (50{,}000)(2.747 \times 10^{-4}) = 13.74^\circ\text{C}$$
> 3. Temperature drop across one $1\text{-cm}$ aluminum plate:
>    $$\Delta T_{\text{plate}} = q'' \frac{L}{k} = (50{,}000)\frac{0.01}{237} = 2.11^\circ\text{C}$$
> 4. Equivalent aluminum thickness:
>    $$L_{\text{eq}} = k R''_c = \frac{k}{h_c} = \frac{237}{3640} = 0.0651\text{ m} = 65.1\text{ mm}$$
>    A microscopic air-filled joint resists heat flow as strongly as $6.5\text{ cm}$ of solid aluminum, more than six times the resistance of either plate.

> [!question]- Self-Check 3: Scaling From a Repeating Unit
> In Example 4, suppose you accidentally computed all resistances using the full wall area $15\text{ m}^2$ for the uniform layers, while still using $0.22\text{ m}^2$ and $0.015\text{ m}^2$ for the brick and mortar. Why would the answer be completely wrong?
>
> > [!success]- Answer
> > Every resistance in a single thermal circuit must correspond to the **same total frontal area**. Mixing $15\text{ m}^2$ resistances with $0.25\text{ m}^2$ resistances makes the parallel core $60$ times too large relative to the foam and plaster layers. Always pick one area basis (usually one repeating unit $A_u$), solve for $\dot{Q}_u$, and multiply by $A_{\text{wall}}/A_u$ at the end.

---

## 4. Steady radial conduction in cylinders and spheres

In a plane wall, the cross-sectional area $A$ is constant, so constant $\dot{Q}$ forces a constant heat flux $q'' = \dot{Q}/A$ and a constant slope $dT/dx$ (a linear temperature profile). In a pipe wall or a spherical tank, **area expands outward with radius $r$**:

- Cylinder of length $L$: $A(r) = 2\pi r L$
- Sphere: $A(r) = 4\pi r^2$

Because the same steady heat rate $\dot{Q}$ spreads over a larger area as $r$ increases, the heat flux $q''(r) = \dot{Q}/A(r)$ drops with radius. By Fourier's law, the temperature slope $|dT/dr| = q''/k$ must therefore be **steepest at the inner surface** and flatten out toward the outer surface.

### Cylindrical shell resistance

Substitute $A(r) = 2\pi r L$ into Fourier's law $\dot{Q} = -k A(r)\frac{dT}{dr}$ and separate variables from $r_1$ ($T_1$) to $r_2$ ($T_2$):

$$\dot{Q} \int_{r_1}^{r_2} \frac{dr}{2\pi r L} = -k \int_{T_1}^{T_2} dT \implies \dot{Q}\,\frac{\ln(r_2/r_1)}{2\pi k L} = T_1 - T_2$$

Thus the **cylindrical conduction resistance** and logarithmic temperature profile are:

$$R_{\text{cyl}} = \frac{\ln(r_2/r_1)}{2\pi k L} = \frac{\ln(D_2/D_1)}{2\pi k L}, \qquad T(r) = T_1 - (T_1 - T_2)\frac{\ln(r/r_1)}{\ln(r_2/r_1)}$$

### Spherical shell resistance

Substitute $A(r) = 4\pi r^2$ into Fourier's law and integrate $\int_{r_1}^{r_2} r^{-2}\,dr = \frac{1}{r_1} - \frac{1}{r_2} = \frac{r_2 - r_1}{r_1 r_2}$:

$$R_{\text{sph}} = \frac{r_2 - r_1}{4\pi k r_1 r_2}, \qquad \dot{Q} = \frac{T_1 - T_2}{R_{\text{sph}}}$$

> [!info] Inner vs. Outer Overall Heat Transfer Coefficient ($U_i$ vs. $U_o$)
> For a cylindrical or spherical wall, the inner surface area $A_i$ and outer surface area $A_o$ are **not equal**. Consequently, an overall heat transfer coefficient $U$ is meaningless unless you state which surface area it is based on:
> $$\dot{Q} = \frac{\Delta T_{\text{overall}}}{R_{\text{total}}} = U_i A_i\,\Delta T_{\text{overall}} = U_o A_o\,\Delta T_{\text{overall}} \implies U_i A_i = U_o A_o = \frac{1}{R_{\text{total}}}$$
> Because $A_i < A_o$, the inner-based coefficient is always larger than the outer-based coefficient: $U_i / U_o = A_o / A_i = r_o / r_i$ (for a cylinder) or $(r_o / r_i)^2$ (for a sphere).

![[ss-cond-04-cylindrical-spherical-radial.webp|560]]
*Figure 4. Concentric insulated pipe cross-section for Example 6 (left) and logarithmic radial temperature profile compared with a linear plane-wall profile (right).*

> [!example] Example 6: Insulated Cast-Iron Steam Pipe (Çengel Ex. 10-8)
> Steam at $T_{\infty,1} = 320^\circ\text{C}$ flows in a cast-iron pipe ($k_1 = 80\text{ W/m}\cdot{}^\circ\text{C}$, $D_1 = 5\text{ cm}$, $D_2 = 5.5\text{ cm}$) covered with $3\text{ cm}$ of glass-wool insulation ($k_2 = 0.05\text{ W/m}\cdot{}^\circ\text{C}$). Ambient air is at $T_{\infty,2} = 5^\circ\text{C}$. The inner and outer convection coefficients are $h_1 = 60\text{ W/m}^2\cdot{}^\circ\text{C}$ and $h_2 = 18\text{ W/m}^2\cdot{}^\circ\text{C}$. For a $L = 1\text{ m}$ length, find (a) the heat loss per meter, (b) the temperature drop across the pipe wall and across the insulation, and (c) $U_i$ and $U_o$.
>
> **Solution:**
> 1. Radii: $r_1 = 0.025\text{ m}$, $r_2 = 0.0275\text{ m}$, $r_3 = 0.0275 + 0.03 = 0.0575\text{ m}$.
> 2. Surface areas for $L = 1\text{ m}$:
>    $$A_1 = 2\pi r_1 L = 2\pi(0.025)(1) = 0.1571\text{ m}^2, \qquad A_3 = 2\pi r_3 L = 2\pi(0.0575)(1) = 0.3613\text{ m}^2$$
> 3. Four series thermal resistances:
>    $$R_i = \frac{1}{h_1 A_1} = \frac{1}{(60)(0.1571)} = 0.10610\text{ K/W}$$
>    $$R_{\text{pipe}} = \frac{\ln(r_2/r_1)}{2\pi k_1 L} = \frac{\ln(2.75/2.50)}{2\pi(80)(1)} = 0.000190\text{ K/W}$$
>    $$R_{\text{ins}} = \frac{\ln(r_3/r_2)}{2\pi k_2 L} = \frac{\ln(5.75/2.75)}{2\pi(0.05)(1)} = 2.3479\text{ K/W}$$
>    $$R_o = \frac{1}{h_2 A_3} = \frac{1}{(18)(0.3613)} = 0.1538\text{ K/W}$$
> 4. Total resistance and heat loss per meter:
>    $$R_{\text{total}} = 0.10610 + 0.000190 + 2.3479 + 0.1538 = 2.6079\text{ K/W}$$
>    $$\frac{\dot{Q}}{L} = \frac{320 - 5}{2.6079} = 120.8\text{ W/m}$$
> 5. Temperature drops across the pipe wall and insulation:
>    $$\Delta T_{\text{pipe}} = \dot{Q} R_{\text{pipe}} = (120.79)(0.000190) = 0.023^\circ\text{C}$$
>    $$\Delta T_{\text{ins}} = \dot{Q} R_{\text{ins}} = (120.79)(2.3479) = 283.6^\circ\text{C}$$
>    The metal pipe wall has virtually zero temperature drop; the $3\text{ cm}$ insulation carries $90\%$ of the total resistance.
> 6. Overall heat transfer coefficients:
>    $$U_i = \frac{1}{R_{\text{total}} A_1} = \frac{1}{(2.6079)(0.1571)} = 2.441\text{ W/m}^2\cdot\text{K}$$
>    $$U_o = \frac{1}{R_{\text{total}} A_3} = \frac{1}{(2.6079)(0.3613)} = 1.061\text{ W/m}^2\cdot\text{K}$$
>    Check: $U_i / U_o = 2.441 / 1.061 = 2.30 = r_3 / r_1 = 57.5 / 25.0$.

> [!example] Example 7: Spherical Iced-Water Tank with Combined Convection and Radiation (Çengel Ex. 10-7)
> A spherical stainless-steel container ($D_1 = 3\text{ m}$, wall thickness $t = 2\text{ cm}$, $k = 15\text{ W/m}\cdot{}^\circ\text{C}$) holds iced water at $T_{\infty,1} = 0^\circ\text{C}$ ($h_1 = 80\text{ W/m}^2\cdot{}^\circ\text{C}$). The tank sits in a room at $T_{\infty,2} = T_{\text{surr}} = 22^\circ\text{C}$ ($h_2 = 10\text{ W/m}^2\cdot{}^\circ\text{C}$). The outer surface is black ($\varepsilon = 1$). Find (a) the rate of heat transfer into the iced water and (b) the mass of ice that melts over $24\text{ h}$ (latent heat of fusion $h_{if} = 333.7\text{ kJ/kg}$).
>
> **Solution:**
> 1. Radii and areas: $r_1 = 1.50\text{ m}$, $r_2 = 1.52\text{ m}$, $A_1 = 4\pi(1.50)^2 = 28.27\text{ m}^2$, $A_2 = 4\pi(1.52)^2 = 29.03\text{ m}^2$.
> 2. Inner convection and spherical-shell conduction resistances:
>    $$R_i = \frac{1}{h_1 A_1} = \frac{1}{(80)(28.27)} = 0.000442\text{ K/W}$$
>    $$R_{\text{sph}} = \frac{r_2 - r_1}{4\pi k r_1 r_2} = \frac{1.52 - 1.50}{4\pi(15)(1.50)(1.52)} = 0.0000465\text{ K/W}$$
> 3. Outer radiation coefficient $h_{\text{rad}}$ depends on the outer surface temperature $T_{s,2}$, so iterate once from a reasonable initial estimate ($T_{s,2} \approx 4^\circ\text{C} = 277.1\text{ K}$, $T_{\text{surr}} = 295.15\text{ K}$):[^cengel-ice]
>    $$h_{\text{rad}} = (1.0)(5.67 \times 10^{-8})(277.08^2 + 295.15^2)(277.08 + 295.15) = 5.317\text{ W/m}^2\cdot\text{K}$$
>    $$h_{\text{comb}} = h_2 + h_{\text{rad}} = 10 + 5.317 = 15.317\text{ W/m}^2\cdot\text{K}$$
>    $$R_o = \frac{1}{h_{\text{comb}} A_2} = \frac{1}{(15.317)(29.03)} = 0.002249\text{ K/W}$$
> 4. Total resistance, heat gain, and consistency check on $T_{s,2}$:
>    $$R_{\text{total}} = 0.000442 + 0.0000465 + 0.002249 = 0.002737\text{ K/W}$$
>    $$\dot{Q} = \frac{22 - 0}{0.002737} = 8037\text{ W} = 8.037\text{ kW}$$
>    Check: $T_{s,2} = 0 + \dot{Q}(R_i + R_{\text{sph}}) = 8037(0.0004885) = 3.93^\circ\text{C} = 277.08\text{ K}$, which matches our estimate.
> 5. Mass of ice melted in $24\text{ h}$:
>    $$Q_{24\text{h}} = (8.037\text{ kJ/s})(24 \times 3600\text{ s}) = 694{,}413\text{ kJ}, \qquad m_{\text{ice}} = \frac{694{,}413}{333.7} = 2081\text{ kg}$$

> [!question]- Self-Check 4: Radius vs. Diameter in the Cylindrical Formula
> In Example 6, what is the ratio $U_i / U_o$ for the insulated pipe, and does replacing $\ln(r_3/r_2)$ with $\ln(D_3/D_2)$ change $R_{\text{ins}}$?
>
> > [!success]- Answer
> > $U_i / U_o = r_3 / r_1 = 57.5 / 25.0 = 2.30$. Replacing radii with diameters inside the logarithm does **not** change $R_{\text{ins}}$ because the factor of $2$ cancels: $D_3/D_2 = (2 r_3)/(2 r_2) = r_3/r_2$. However, do **not** forget that $A_1 = 2\pi r_1 L = \pi D_1 L$ (no factor of $2$ when using diameter).

---

## 5. Critical radius of insulation

Adding insulation to a flat wall **always** decreases heat transfer because the outer surface area $A$ stays fixed while $L/(kA)$ grows. On a cylinder or sphere, adding insulation triggers a competition between two opposite effects:

1. **Conduction resistance increases:** $R_{\text{ins}} = \dfrac{\ln(r_2/r_1)}{2\pi k L}$ grows with outer radius $r_2$.
2. **Outer convection resistance decreases:** $R_{\text{conv}} = \dfrac{1}{h(2\pi r_2 L)}$ shrinks because the outer surface area $2\pi r_2 L$ expands and puts more surface in contact with the surrounding air.

To find where the total resistance $R_{\text{total}}(r_2) = R_{\text{ins}} + R_{\text{conv}}$ reaches its **minimum** (meaning maximum heat transfer), differentiate with respect to $r_2$ and set the derivative to zero:

$$\frac{dR_{\text{total}}}{dr_2} = \frac{1}{2\pi k L r_2} - \frac{1}{2\pi h L r_2^2} = 0 \implies r_{\text{cr,cyl}} = \frac{k}{h}$$

Repeating the same derivative for a sphere with $R_{\text{total}}(r_2) = \frac{r_2 - r_1}{4\pi k r_1 r_2} + \frac{1}{4\pi h r_2^2}$ gives:

$$\frac{dR_{\text{total}}}{dr_2} = \frac{1}{4\pi k r_2^2} - \frac{2}{4\pi h r_2^3} = 0 \implies r_{\text{cr,sph}} = \frac{2k}{h}$$

> [!info] Definition: Critical Radius of Insulation
> $$r_{\text{cr,cyl}} = \frac{k_{\text{ins}}}{h_o} \quad \text{(cylinder)}, \qquad r_{\text{cr,sph}} = \frac{2 k_{\text{ins}}}{h_o} \quad \text{(sphere)}$$
> - If $r_2 < r_{\text{cr}}$, adding insulation **reduces** $R_{\text{total}}$ and **increases** heat loss (useful for cooling thin electrical wires).
> - If $r_2 > r_{\text{cr}}$, adding insulation **increases** $R_{\text{total}}$ and **reduces** heat loss (true thermal insulation).
> - Maximum heat transfer occurs at $r_2 = r_{\text{cr}}$.

In industrial steam piping, fiberglass or rock wool has $k \approx 0.04\text{ to }0.05\text{ W/m}\cdot\text{K}$ and ambient air has $h_o \approx 10\text{ W/m}^2\cdot\text{K}$, so $r_{\text{cr}} \approx 4\text{ to }5\text{ mm}$. Almost all plant pipes already have outer radii larger than $5\text{ mm}$; wrapping a steam pipe therefore reduces heat loss right away. Thin electrical wires ($r_1 \approx 1\text{ to }2\text{ mm}$) covered with plastic ($k \approx 0.15\text{ W/m}\cdot\text{K}$) sit well below $r_{\text{cr}} \approx 12\text{ to }15\text{ mm}$, so plastic sheathing actually helps keep the wire cooler.

![[ss-cond-05-critical-radius.webp|540]]
*Figure 5. Conduction, convection, and total thermal resistance versus outer insulation radius for the electric wire in Example 8; minimum resistance occurs at $r_{\text{cr}} = 12.5\text{ mm}$.*

> [!example] Example 8: Plastic-Insulated Electric Wire (Çengel Ex. 10-9)
> A $3\text{-mm}$ diameter ($r_1 = 1.5\text{ mm}$), $5\text{-m}$ long electric wire is wrapped in a $2\text{-mm}$ thick plastic cover ($k = 0.15\text{ W/m}\cdot{}^\circ\text{C}$). Current $I = 10\text{ A}$ flows through the wire with a voltage drop of $V = 8\text{ V}$. The insulated wire is exposed to air at $T_\infty = 30^\circ\text{C}$ with $h = 12\text{ W/m}^2\cdot{}^\circ\text{C}$. Find (a) the wire-plastic interface temperature $T_1$ and (b) whether doubling the plastic thickness to $4\text{ mm}$ raises or lowers $T_1$.
>
> **Solution:**
> 1. Steady electrical heat dissipation: $\dot{Q} = V I = (8\text{ V})(10\text{ A}) = 80.0\text{ W}$.
> 2. Original outer radius: $r_2 = 1.5 + 2.0 = 3.5\text{ mm} = 0.0035\text{ m}$.
> 3. Original resistances and wire temperature $T_1$:
>    $$R_{\text{ins}} = \frac{\ln(3.5/1.5)}{2\pi(0.15)(5)} = 0.1798\text{ K/W}, \qquad R_{\text{conv}} = \frac{1}{(12)(2\pi)(0.0035)(5)} = 0.7579\text{ K/W}$$
>    $$R_{\text{total}} = 0.1798 + 0.7579 = 0.9377\text{ K/W}$$
>    $$T_1 = T_\infty + \dot{Q} R_{\text{total}} = 30 + (80.0)(0.9377) = 105.0^\circ\text{C}$$
> 4. Critical radius of this plastic cover:
>    $$r_{\text{cr}} = \frac{k}{h} = \frac{0.15}{12} = 0.0125\text{ m} = 12.5\text{ mm}$$
> 5. Doubling the plastic thickness to $4\text{ mm}$ gives $r_{2,\text{new}} = 1.5 + 4.0 = 5.5\text{ mm}$, which is still **less than** $r_{\text{cr}} = 12.5\text{ mm}$. Therefore, $R_{\text{total}}$ drops and the wire gets **cooler**:
>    $$R_{\text{total,new}} = \frac{\ln(5.5/1.5)}{2\pi(0.15)(5)} + \frac{1}{(12)(2\pi)(0.0055)(5)} = 0.2757 + 0.4823 = 0.7580\text{ K/W}$$
>    $$T_{1,\text{new}} = 30 + (80.0)(0.7580) = 90.6^\circ\text{C}$$
>    The wire temperature would continue dropping until $r_2 = 12.5\text{ mm}$ (minimum $T_1 = 83.0^\circ\text{C}$), after which thicker plastic would begin heating the wire back up.

> [!question]- Self-Check 5: Cylinder vs. Sphere Critical Radius
> An insulating material with $k = 0.04\text{ W/m}\cdot\text{K}$ is used in still air with $h = 8\text{ W/m}^2\cdot\text{K}$. Find the critical radius for (a) a cylinder and (b) a sphere.
>
> > [!success]- Answer
> > (a) Cylinder: $r_{\text{cr,cyl}} = k/h = 0.04/8 = 0.005\text{ m} = 5.0\text{ mm}$.
> > (b) Sphere: $r_{\text{cr,sph}} = 2k/h = 2(0.04)/8 = 0.010\text{ m} = 10.0\text{ mm}$.
> > The spherical critical radius is always twice the cylindrical critical radius because a sphere's surface area grows as $r^2$ instead of $r$.

---

## 6. Steady conduction with uniform internal heat generation

Electrical resistance heaters, nuclear fuel rods, and curing concrete release thermal energy **throughout their volume** at a volumetric heat generation rate $\dot{e}_{\text{gen}}$ (in $\text{W/m}^3$). Because heat is added continuously inside the solid, $\dot{Q}$ is no longer constant across the thickness, and the simple series resistance formula $L/(kA)$ **cannot** be applied inside a heat-generating solid.

Instead, apply a steady energy balance to an inner control volume of half-thickness $x$ (plane wall) or radius $r$ (cylinder or sphere) centered on the symmetry plane or axis. By symmetry, the temperature peaks at the center and the slope there is zero ($dT/dx|_0 = 0$), so all heat generated inside that inner volume must conduct outward across its boundary:

- **Plane wall** (total thickness $2L$, half-thickness $L$, area $A$):
  $$\dot{e}_{\text{gen}}(A x) = -k A \frac{dT}{dx} \implies \frac{dT}{dx} = -\frac{\dot{e}_{\text{gen}}}{k} x$$
  Integrating from $x$ to the surface $x = L$ (at $T_s$):
  $$T(x) = T_s + \frac{\dot{e}_{\text{gen}} L^2}{2k}\left(1 - \frac{x^2}{L^2}\right), \qquad T_0 - T_s = \frac{\dot{e}_{\text{gen}} L^2}{2k}$$
- **Solid cylinder** (radius $r_0$, length $L$):
  $$\dot{e}_{\text{gen}}(\pi r^2 L) = -k(2\pi r L)\frac{dT}{dr} \implies \frac{dT}{dr} = -\frac{\dot{e}_{\text{gen}}}{2k} r$$
  Integrating from $r$ to $r_0$ (at $T_s$):
  $$T(r) = T_s + \frac{\dot{e}_{\text{gen}} r_0^2}{4k}\left(1 - \frac{r^2}{r_0^2}\right), \qquad T_0 - T_s = \frac{\dot{e}_{\text{gen}} r_0^2}{4k}$$
- **Solid sphere** (radius $r_0$):
  $$\dot{e}_{\text{gen}}\left(\frac{4}{3}\pi r^3\right) = -k(4\pi r^2)\frac{dT}{dr} \implies \frac{dT}{dr} = -\frac{\dot{e}_{\text{gen}}}{3k} r$$
  Integrating from $r$ to $r_0$ (at $T_s$):
  $$T(r) = T_s + \frac{\dot{e}_{\text{gen}} r_0^2}{6k}\left(1 - \frac{r^2}{r_0^2}\right), \qquad T_0 - T_s = \frac{\dot{e}_{\text{gen}} r_0^2}{6k}$$

Notice why the centerline factor drops neatly from $1/2$ to $1/4$ to $1/6$: the ratio of volume to outer surface area is $L$ for a half-slab, $r_0/2$ for a cylinder, and $r_0/3$ for a sphere. A sphere has three times as much surface area per unit volume as a slab of the same half-thickness, so heat escapes far more easily and the centerline stays cooler.

To find the surface temperature $T_s$ when the solid is cooled by a surrounding fluid at $T_\infty$ with coefficient $h$, equate total generated power $\dot{Q}_{\text{gen}} = \dot{e}_{\text{gen}} V$ to surface convection $h A_s (T_s - T_\infty)$:

$$T_s = T_\infty + \frac{\dot{e}_{\text{gen}} V}{h A_s} = \begin{cases} T_\infty + \dfrac{\dot{e}_{\text{gen}} L}{h} & \text{(plane wall, half-thickness } L\text{)} \\ T_\infty + \dfrac{\dot{e}_{\text{gen}} r_0}{2h} & \text{(solid cylinder)} \\ T_\infty + \dfrac{\dot{e}_{\text{gen}} r_0}{3h} & \text{(solid sphere)} \end{cases}$$

![[ss-cond-06-heat-generation-profiles.webp|540]]
*Figure 6. Dimensionless parabolic temperature profiles under uniform internal heat generation for a plane wall ($1/2$), solid cylinder ($1/4$), and solid sphere ($1/6$).*

> [!example] Example 9: Submerged Current-Carrying Stainless-Steel Wire (Holman Ex. 2-7)
> A current of $I = 200\text{ A}$ passes through a stainless-steel wire ($k = 19\text{ W/m}\cdot{}^\circ\text{C}$) of diameter $D = 3\text{ mm}$ ($r_0 = 1.5\text{ mm}$) and length $L = 1\text{ m}$. The electrical resistivity of the steel is $\rho_e = 70\text{ }\mu\Omega\cdot\text{cm}$. The wire is submerged in a liquid at $T_\infty = 110^\circ\text{C}$ with convection coefficient $h = 4000\text{ W/m}^2\cdot{}^\circ\text{C}$. Calculate (a) the outer surface temperature $T_w$ and (b) the centerline temperature $T_0$.
>
> **Solution:**
> 1. Convert resistivity to SI: $\rho_e = 70 \times 10^{-6}\text{ }\Omega\cdot\text{cm} = 70 \times 10^{-8}\text{ }\Omega\cdot\text{m}$.
> 2. Cross-sectional area and electrical resistance of the $1\text{-m}$ wire:
>    $$A_{\text{cs}} = \pi r_0^2 = \pi(0.0015)^2 = 7.0686 \times 10^{-6}\text{ m}^2$$
>    $$R_{\text{elec}} = \rho_e \frac{L}{A_{\text{cs}}} = \frac{(70 \times 10^{-8})(1.0)}{7.0686 \times 10^{-6}} = 0.09903\text{ }\Omega$$
> 3. Total generated power and volumetric generation rate:
>    $$P = I^2 R_{\text{elec}} = (200)^2(0.09903) = 3961.2\text{ W}$$
>    $$\dot{e}_{\text{gen}} = \frac{P}{A_{\text{cs}} L} = \frac{3961.2}{7.0686 \times 10^{-6}} = 5.6039 \times 10^8\text{ W/m}^3$$
> 4. Outer surface temperature $T_w$ from steady surface energy balance ($A_s = 2\pi r_0 L = 0.009425\text{ m}^2$):
>    $$T_w = T_\infty + \frac{P}{h A_s} = 110 + \frac{3961.2}{(4000)(0.009425)} = 110 + 105.07 = 215.1^\circ\text{C}$$
> 5. Centerline temperature $T_0$ using the solid-cylinder formula:
>    $$T_0 = T_w + \frac{\dot{e}_{\text{gen}} r_0^2}{4k} = 215.07 + \frac{(5.6039 \times 10^8)(0.0015)^2}{4(19)} = 215.07 + 16.59 = 231.7^\circ\text{C}$$

> [!question]- Self-Check 6: Half-Thickness Trap in Plane-Wall Heat Generation
> A flat uranium plate of **total thickness** $40\text{ mm}$ ($k = 20\text{ W/m}\cdot\text{K}$) generates heat uniformly at $\dot{e}_{\text{gen}} = 5 \times 10^5\text{ W/m}^3$. Both faces are held at $T_s = 60^\circ\text{C}$. Find the maximum temperature at the midplane.
>
> > [!success]- Answer
> > Use the **half-thickness** $L = 40/2 = 20\text{ mm} = 0.02\text{ m}$ (not $0.04\text{ m}$):
> > $$T_{\max} = T_s + \frac{\dot{e}_{\text{gen}} L^2}{2k} = 60 + \frac{(5 \times 10^5)(0.02)^2}{2(20)} = 60 + 5.0 = 65.0^\circ\text{C}$$
> > Using full thickness instead of half-thickness inflates $\Delta T$ by a factor of $4$.

---

## 7. Multidimensional conduction and shape factors

When a hot pipe runs underground parallel to the ground surface, or when a furnace wall meets a corner, heat flows in two or three dimensions simultaneously. Isotherms (surfaces of constant temperature) bend around the geometry, and heat-flow lines cross them everywhere at right angles.

Solving Laplace's equation ($\nabla^2 T = 0$) in 2-D or 3-D for every buried pipe or tank would be slow. Fortunately, for any steady conduction problem with constant $k$, no internal heat generation, and two isothermal boundaries at $T_1$ and $T_2$, all of the geometric complexity reduces to a single length-dimensioned quantity called the **conduction shape factor** $S$ (in meters, $\text{m}$):

> [!info] Definition: Conduction Shape Factor $S$
> $$\dot{Q} = S k (T_1 - T_2), \qquad R_{\text{shape}} = \frac{1}{Sk}$$
> Because $R_{\text{shape}} = 1/(Sk)$ has units of $\text{K/W}$, it plugs directly into a thermal resistance network in series with internal pipe convection or insulation resistances.

### Common board-exam conduction shape factors (Çengel Table 10-7 / Holman Table 3-1)

| Geometry | Conditions | Shape Factor $S$ (m) |
| :--- | :--- | :--- |
| Isothermal cylinder of length $L$ buried horizontally at depth $z$ below an isothermal surface | $L \gg D$ and $z > 1.5D$ | $S = \dfrac{2\pi L}{\ln(4z/D)}$ |
| Isothermal cylinder of length $L$ buried at depth $z$ (exact for any $z > D/2$) | $L \gg D$ | $S = \dfrac{2\pi L}{\cosh^{-1}(2z/D)}$ |
| Isothermal sphere of diameter $D$ buried at depth $z$ below an isothermal surface | $z > D/2$ | $S = \dfrac{2\pi D}{1 - D/(4z)}$ |
| Isothermal sphere of diameter $D$ in an infinite medium | $z \to \infty$ | $S = 2\pi D$ |
| Vertical isothermal cylinder of length $L$ buried with top flush at ground surface | $L \gg D$ | $S = \dfrac{2\pi L}{\ln(4L/D)}$ |
| Two parallel isothermal cylinders of length $L$, diameters $D_1, D_2$, center spacing $w$ in an infinite medium | $L \gg D_1, D_2, w$ | $S = \dfrac{2\pi L}{\cosh^{-1}\!\left(\dfrac{4w^2 - D_1^2 - D_2^2}{2 D_1 D_2}\right)}$ |
| Edge of two adjoining walls of equal thickness $L$ and length $D$ | Inner dimensions $> L/5$ | $S = 0.54\,D$ |
| Corner of three adjoining walls of equal thickness $L$ | Inner dimensions $> L/5$ | $S = 0.15\,L$ |

![[ss-cond-07-shape-factor-buried-pipe.webp|520]]
*Figure 7. Two-dimensional isotherms and orthogonal heat-flow lines around the buried district-heating pipe in Example 10.*

> [!example] Example 10: Buried District-Heating Pipe via Shape Factor (Çengel Ex. 10-13)
> A $30\text{-m}$ long hot-water pipe of outer diameter $D = 0.10\text{ m}$ is buried horizontally at a centerline depth of $z = 0.50\text{ m}$ in soil with $k_{\text{soil}} = 0.9\text{ W/m}\cdot{}^\circ\text{C}$. The pipe outer surface is at $T_1 = 80^\circ\text{C}$ and the ground surface is at $T_2 = 10^\circ\text{C}$. Find the steady rate of heat loss from the pipe.
>
> **Solution:**
> 1. Check the validity condition for the simplified buried-pipe formula:
>    $$\frac{z}{D} = \frac{0.50}{0.10} = 5.0 > 1.5 \quad \text{and} \quad L = 30\text{ m} \gg D = 0.10\text{ m} \quad (\text{valid})$$
> 2. Conduction shape factor:
>    $$S = \frac{2\pi L}{\ln(4z/D)} = \frac{2\pi(30)}{\ln(4 \times 0.50 / 0.10)} = \frac{188.496}{\ln(20)} = \frac{188.496}{2.9957} = 62.92\text{ m}$$
> 3. Steady heat loss rate (and equivalent soil resistance $R_{\text{soil}} = 1/(Sk) = 0.01766\text{ K/W}$):
>    $$\dot{Q} = S k_{\text{soil}} (T_1 - T_2) = (62.92\text{ m})(0.9\text{ W/m}\cdot{}^\circ\text{C})(80 - 10)^\circ\text{C} = 3964\text{ W} = 3.964\text{ kW}$$

> [!question]- Self-Check 7: Adding Insulation to a Buried Pipe
> If the buried pipe in Example 10 had a $2\text{-cm}$ foam insulation layer wrapped around it (with outer diameter $D_o = 0.14\text{ m}$), how would you combine the foam resistance and the soil shape factor?
>
> > [!success]- Answer
> > Place them in **series**: compute $R_{\text{ins}} = \ln(r_o/r_i)/(2\pi k_{\text{ins}} L)$ for the foam, compute $S_{\text{soil}} = 2\pi L / \ln(4z/D_o)$ using the **outer** diameter of the insulation $D_o = 0.14\text{ m}$, form $R_{\text{soil}} = 1/(S_{\text{soil}} k_{\text{soil}})$, and divide $\Delta T$ by $R_{\text{ins}} + R_{\text{soil}}$.

### Scope boundary and next topics

Every circuit in this pack assumes steady conditions ($\partial T/\partial t = 0$) and heat flowing purely across a wall without simultaneous convection along its length. Two major situations break those assumptions and motivate the next pack in Heat Transfer:

1. **Extended surfaces (fins):** A rod or plate attached to a hot surface conducts heat along its length while simultaneously convecting heat from its perimeter; the governing ODE becomes $d^2\theta/dx^2 - m^2\theta = 0$.
2. **Transient conduction:** During furnace startup, quenching, or batch cooling, internal energy storage $\rho c_p (\partial T/\partial t)$ is non-zero, governed by the Biot number ($\text{Bi} = h L_c / k$) and Fourier number ($\text{Fo} = \alpha t / L_c^2$).

---

## 8. Board-Exam Solving Guide (Under 3 Minutes)

When a PIPE conduction problem appears on the board exam, classify it in 15 seconds before touching your calculator:

1. **Identify the geometry and whether heat is generated inside.**
   - Plane wall (single or multi-layer) $\to$ $R = L/(kA)$ or $R'' = L/k$.
   - Cylinder or pipe $\to$ $R = \ln(r_2/r_1)/(2\pi kL)$; check if $r_{\text{cr}} = k/h$ is asked.
   - Sphere $\to$ $R = (r_2 - r_1)/(4\pi k r_1 r_2)$; check if $r_{\text{cr}} = 2k/h$ is asked.
   - Buried pipe or sphere in soil $\to$ shape factor $\dot{Q} = S k \Delta T$.
   - Electrical current or volumetric $\dot{e}_{\text{gen}}$ given $\to$ use the $1/2$, $1/4$, or $1/6$ parabolic formulas (do **not** use $L/(kA)$ inside the generating solid).
2. **Sketch the thermal circuit and count every resistor.** Check whether indoor and outdoor film coefficients ($h_i, h_o$), contact conductance ($h_c$), or outer radiation ($h_{\text{rad}}$) are given.
3. **Standardize all units to meters, watts, and kelvin (or ${}^\circ\text{C}$ for $\Delta T$).** Convert millimeters ($\div 1000$), centimeters ($\div 100$), and inches ($\times 0.0254$) immediately.
4. **Compute $R_{\text{total}}$, then $\dot{Q} = \Delta T_{\text{overall}} / R_{\text{total}}$.** Keep at least 4 to 5 significant digits in intermediate resistances to avoid rounding drift.
5. **Run a 5-second sanity check.** Verify that the highest-resistance layer takes the largest temperature drop, every interface temperature lies strictly between $T_{\text{hot}}$ and $T_{\text{cold}}$, and $U_i > U_o$ on any pipe or sphere.

### High-frequency PIPE exam traps

| Trap | Why It Happens | Quick Fix |
| :--- | :--- | :--- |
| Mixing inches/mm with $\text{W/m}\cdot\text{K}$ | Thickness given in mm or inches while $k$ is per meter | Convert every length to meters on line 1 |
| Using full wall thickness $2L$ in $\dot{e}_{\text{gen}} L^2/(2k)$ | Forgetting $L$ is the **half-thickness** for a symmetric slab | Divide total thickness by 2 first |
| Using $2\pi D L$ for pipe surface area | Confusing $2\pi r L$ with $\pi D L$ | Always convert diameters to radii ($r = D/2$) at the start |
| Setting $U_i = U_o$ on a pipe | Applying the plane-wall formula $1/U = \sum R''$ to a cylinder | Compute $R_{\text{total}}$ in $\text{K/W}$ first, then $U_i = 1/(R_{\text{total}} A_i)$ |
| Adding $273.15$ to $\Delta T$ | Over-applying kelvin conversion | Use K only in $h_{\text{rad}} = \varepsilon\sigma(T_s^2 + T_{\text{surr}}^2)(T_s + T_{\text{surr}})$ |

---

## Appendix A: Formula and Thermal Resistance Summary

| Category | Equation | Units / Notes |
| :--- | :--- | :--- |
| Fourier's law (1-D) | $\dot{Q} = -kA(dT/dx)$, $q'' = -k(dT/dx)$ | $\dot{Q}$ in $\text{W}$, $q''$ in $\text{W/m}^2$ |
| Variable $k(T) = k_0(1 + \beta T)$ | $\dot{Q} = k_m A (T_1 - T_2)/L$, $k_m = k(T_{\text{avg}})$ | $T_{\text{avg}} = (T_1 + T_2)/2$ |
| Plane wall conduction | $R_{\text{wall}} = L/(kA)$, $R''_{\text{wall}} = L/k$ | Linear $T(x)$ for constant $k$ |
| Convection film | $R_{\text{conv}} = 1/(hA)$ | $h$ in $\text{W/m}^2\cdot\text{K}$ |
| Linearized radiation | $R_{\text{rad}} = 1/(h_{\text{rad}} A)$, $h_{\text{rad}} = \varepsilon\sigma(T_s^2 + T_{\text{surr}}^2)(T_s + T_{\text{surr}})$ | $T_s, T_{\text{surr}}$ in **kelvin** |
| Combined surface film | $h_{\text{comb}} = h_{\text{conv}} + h_{\text{rad}}$ | Valid when $T_{\text{surr}} \approx T_\infty$ |
| Contact resistance | $R_c = 1/(h_c A)$, $\Delta T_{\text{contact}} = q''/h_c$ | Series element at solid joints |
| Cylindrical shell | $R_{\text{cyl}} = \ln(r_2/r_1)/(2\pi kL)$ | Logarithmic $T(r)$ |
| Spherical shell | $R_{\text{sph}} = (r_2 - r_1)/(4\pi k r_1 r_2)$ | Hyperbolic ($1/r$) $T(r)$ |
| Overall coefficient $U$ | $U_i A_i = U_o A_o = 1/R_{\text{total}}$ | Plane wall: $1/U = R''_{\text{total}}$ |
| Critical radius | $r_{\text{cr,cyl}} = k/h$, $r_{\text{cr,sph}} = 2k/h$ | Minimum $R_{\text{total}}$ (max $\dot{Q}$) |
| Uniform heat generation | $\Delta T_{\max} = \dot{e}_{\text{gen}} L^2/(2k)$ (slab), $\dot{e}_{\text{gen}} r_0^2/(4k)$ (cyl), $\dot{e}_{\text{gen}} r_0^2/(6k)$ (sph) | Slab uses half-thickness $L$ |
| Conduction shape factor | $\dot{Q} = S k (T_1 - T_2)$, $R_{\text{shape}} = 1/(Sk)$ | $S$ in $\text{m}$ |

---

## Appendix B: Typical Thermal Conductivity and Convection Coefficient Ranges

Values at approximately $300\text{ K}$ from Çengel (Tables 9-1, 9-3) and Holman (Tables 1-1, 1-2) for order-of-magnitude checks:

| Material / Fluid Regime | Typical Value | Category |
| :--- | :--- | :--- |
| Diamond (pure) | $2300\text{ W/m}\cdot\text{K}$ | Crystal lattice (phonon) |
| Silver / Copper / Aluminum | $429\ /\ 401\ /\ 237\text{ W/m}\cdot\text{K}$ | Pure metals (free electrons) |
| Carbon steel / Cast iron / Stainless steel | $54\ /\ 52\text{ to }80\ /\ 15\text{ W/m}\cdot\text{K}$ | Structural metals and alloys |
| Concrete / Brick / Glass | $0.7\text{ to }1.5\text{ W/m}\cdot\text{K}$ | Masonry and ceramics |
| Water (liquid) / Wood (oak) | $0.61\ /\ 0.17\text{ W/m}\cdot\text{K}$ | Common nonmetals |
| Fiberglass / Urethane foam / Air | $0.035\text{ to }0.045\ /\ 0.026\ /\ 0.026\text{ W/m}\cdot\text{K}$ | Thermal insulators and gases |
| Free convection of gases (air) | $2\text{ to }25\text{ W/m}^2\cdot\text{K}$ | Typical $h$ range |
| Forced convection of gases (air) | $25\text{ to }250\text{ W/m}^2\cdot\text{K}$ | Typical $h$ range |
| Forced convection of liquids (water) | $50\text{ to }20{,}000\text{ W/m}^2\cdot\text{K}$ | Typical $h$ range |
| Boiling and condensation | $2500\text{ to }100{,}000\text{ W/m}^2\cdot\text{K}$ | Phase-change $h$ range |

---

## Appendix C: Figures and Visual Specifications

| Figure File | Section | Purpose and Key Visual Takeaway |
| :--- | :--- | :--- |
| `ss-cond-01-fourier-conductivity.webp` | Section 1 | Plane-wall Fourier geometry showing $dT/dx < 0$ alongside a 5-decade log bar chart of $k$ from air to diamond. |
| `ss-cond-02-plane-wall-network.webp` | Section 2 | Example 2 glass window temperature profile paired with its 3-resistor series thermal circuit showing why the indoor air film dominates. |
| `ss-cond-03-series-parallel-contact.webp` | Section 3 | Example 4 brick-and-mortar series-parallel circuit alongside a microscopic rough-surface contact interface and macroscopic $\Delta T_{\text{contact}}$ jump. |
| `ss-cond-04-cylindrical-spherical-radial.webp` | Section 4 | Example 6 concentric insulated steam pipe cross-section paired with the downward-curving logarithmic $T(r)$ vs. linear plane-wall reference. |
| `ss-cond-05-critical-radius.webp` | Section 5 | Example 8 electric wire curves ($R_{\text{cond}}$, $R_{\text{conv}}$, $R_{\text{total}}$, and $T_1$) vs. $r_2$ highlighting $r_{\text{cr}} = 12.5\text{ mm}$. |
| `ss-cond-06-heat-generation-profiles.webp` | Section 6 | Dimensionless parabolic temperature profiles comparing plane wall ($1/2$), solid cylinder ($1/4$), and solid sphere ($1/6$). |
| `ss-cond-07-shape-factor-buried-pipe.webp` | Section 7 | Example 10 buried pipe 2-D isotherms and orthogonal heat-flow lines beneath an isothermal ground surface. |

[^day8-rounding]: The printed PIPE Reviewer Day 8 solution reports $\dot{Q} = 330.10\text{ W}$ due to intermediate rounding of $R''_{\text{total}}$ and $U$ to three decimal places. Full-precision calculation gives $R''_{\text{total}} = 3.08758\text{ m}^2\cdot\text{K/W}$, $U = 0.32388\text{ W/m}^2\cdot\text{K}$, and $\dot{Q} = 330.36\text{ W}$.
[^cengel-ice]: Çengel Ex. 10-7 assumes $T_{s,2} \approx 5^\circ\text{C}$ for a single-pass evaluation and obtains $h_{\text{rad}} = 5.34\text{ W/m}^2\cdot\text{K}$, $\dot{Q} = 8047\text{ W}$, and $m_{\text{ice}} = 2079\text{ kg}$. Iterating to exact convergence gives $T_{s,2} = 3.93^\circ\text{C}$, $h_{\text{rad}} = 5.317\text{ W/m}^2\cdot\text{K}$, $\dot{Q} = 8037\text{ W}$, and $m_{\text{ice}} = 2081\text{ kg}$ (a $0.1\%$ difference).
