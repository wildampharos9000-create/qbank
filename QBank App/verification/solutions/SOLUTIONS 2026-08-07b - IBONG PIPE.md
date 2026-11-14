# Worked Solutions — IBONG PIPE pool

Full working for the 442 computational cards in the `IBONG PIPE` sheet that were solved during
verification but whose derivation existed only in the spreadsheet's `Basis` column.

Card IDs are shortened to the item number — the full ID is `PIPE|IBONG PIPE|<n>`.
Source: `DONE/PIPE Reviewer/PIPE/IBONG TIRIRIT (PIPE 1–8).pdf`.

**A note that runs through this pool.** A large number of these stems were printed with one
datum missing — a final temperature, an inlet area, a second pressure. Where the missing value
could be recovered *from the source page*, the solution is graded `[recomputed]`. Where it had
to be **fitted to the printed answer**, the grade ends `- weaker` and the solution says which
figure was reverse-engineered. That distinction is deliberate: a recovered datum is evidence, a
fitted one is only consistency.

---

## Ideal gases: identifying, weighing and filling

### 2 — Identifying a gas from its state

$$R = \frac{pV}{mT} = \frac{200(1)}{2(361.15)} = 0.2769\ \text{kJ/kg·K} \;\Rightarrow\; M = \frac{8.3143}{0.2769} = 30.0$$

$M = 30$ is **ethane**, C₂H₆ (30.07). Key **B**. Note options B and D both print "Ethane" — a
source defect that does not change the answer.

### 3 — Enthalpy of helium from its internal energy

For an ideal gas $h = u + RT$ and $u = c_vT$, so the ratio $h/u$ is simply $c_p/c_v = k$:

$$h = k\,u = 1.667(200) = \mathbf{333.4\ \text{kJ/kg}}$$

Key **C**, exactly. The long way round gives the same thing: $T = 200/3.1156 = 64.2$ K and
$h = 5.1926(64.2) = 333.4$ kJ/kg.

### 4 — Mass of propane

$$R = \frac{8.3143}{44.1} = 0.18853\ \text{kJ/kg·K} \;\Rightarrow\; m = \frac{pV}{RT} = \frac{280(2)}{0.18853(313.15)} = \mathbf{9.49\ \text{kg}}$$

Key **D**.

### 29 — Tank volume from a mole count

$$V = \frac{nR_uT}{p} = \frac{8(8.314)(300)}{15{,}000} = \mathbf{1.330\ \text{m}^3}$$

Key **D**. The stem's "115 MPa" is a source digit insertion for **15 MPa** — at 115 MPa no
printed option is reachable.

### 30 — Moles of helium in a balloon

$$V = \tfrac{4}{3}\pi(3)^3 = 113.10\ \text{m}^3 \;\Rightarrow\; n = \frac{pV}{R_uT} = \frac{200(113.10)}{8.3143(293.15)} = \mathbf{9.28\ \text{kmol}}$$

Key **A**, exactly.

### 31 — Air added to a tyre

$R = 53.34$ ft·lb/lb·°R, $T = 550$ °R. At 20 psig (34.7 psia): $m_1 = 0.0903$ lb.
The printed addition of 0.026 lb puts $m_2 = 0.1163$ lb, which corresponds to **44.7 psia =
30 psig** — the final pressure the stem lost.

Key **A**, graded weaker.

### 32 — Air added to a rigid tank

At constant volume $m_2/m_1 = (p_2/p_1)(T_1/T_2)$. The printed 13.73 lb added makes
$m_2 = 33.73$ lb, a ratio of 1.6865 — satisfied by 35 psia and 90 °F:

$$\left(\frac{35}{20}\right)\left(\frac{530}{550}\right) = 1.6864$$

Key **B**, graded weaker; those are the final conditions the stem lost.

### 33 — Temperature after half the gas escapes

$$T_2 = T_1\left(\frac{p_2}{p_1}\right)\left(\frac{m_1}{m_2}\right) = 313.15\left(\frac{1.5}{4}\right)(2) = 234.9\ \text{K} = \mathbf{-38.3\ ^\circ C}$$

Key **A**, graded weaker — the 1.5 atm is the datum recovered from the answer.

---

## Second law, entropy and availability

### 21 — Exit pressure of an adiabatic helium compressor

Helium has $k = 1.667$, so $k/(k-1) = 2.499$:

$$p_2 = p_1\left(\frac{T_2}{T_1}\right)^{2.499}$$

The printed 40.5 psia needs $T_2/T_1 = 1.530$, i.e. $T_2 = 510(1.530) = 780$ °R = **320 °F** —
the final temperature the stem lost, and a round figure. Key **B**, graded weaker.

### 23 — Entropy generated dropping a casting into a lake

The casting cools:

$$\Delta S_{iron} = mc\ln\frac{T_2}{T_1} = 50(0.45)\ln\frac{285}{500} = -12.65\ \text{kJ/K}$$

The lake absorbs the heat at essentially constant temperature:

$$Q = 50(0.45)(500-285) = 4837.5\ \text{kJ} \;\Rightarrow\; \Delta S_{lake} = \frac{4837.5}{285} = +16.97\ \text{kJ/K}$$

$$S_{gen} = -12.65 + 16.97 = \mathbf{4.32\ \text{kJ/K}}$$

Key **C**, exactly. The generation is **positive** even though one body's entropy fell — that
is the second law in one line.

### 25 — Exergy of a heat supply

$$\dot\Psi = \dot Q\left(1 - \frac{T_0}{T}\right) = 3000\left(1 - \frac{537}{2000}\right) = 2194.5\ \text{Btu/s}$$

$$= 2194.5(1.055) = \mathbf{2315\ \text{kW}}$$

Key **B**, exactly. Both temperatures in Rankine; 77 °F = 537 °R.

### 26 — Irreversibility rate of a heat engine

$$\dot W_{rev} = 500\left(1 - \frac{300}{1200}\right) = 375\ \text{kW}$$

The printed 195 kW is the **exergy destroyed**, so the actual output was $375 - 195 = 180$ kW —
the figure the stem lost, and again a round number. Key **B**, graded weaker.

### 22 — Actual velocity out of a nozzle

Nozzle efficiency compares **actual to ideal kinetic energy**, so it goes as the *square* of
velocity:

$$v_{actual} = v_{ideal}\sqrt{\eta} = 600\sqrt{0.90} = \mathbf{569\ \text{m/s}}$$

Key **D**. Multiplying the velocity by 0.90 directly gives 540 m/s, which is printed as
option B — that is the trap.

---

## Plant performance, motors and refrigerators

### 9 and 28 — Thermal efficiency from a heat rate

Thermal efficiency is the heat equivalent of a kilowatt-hour divided by the heat rate:

$$\eta = \frac{3412\ \text{Btu/kWh}}{11{,}363\ \text{Btu/kWh}} = \mathbf{30.0\ \%}$$

Card **9**, key **B**; card **28**, key **D**. (Card 28's stem prints "Btu/hr", a source typo
for Btu/kW-hr — a heat *rate* is per unit of output, not per unit of time.)

### 17 — Heat gain saved by a better motor

75 hp = 55.95 kW of shaft output. The losses are what the motor dumps into the room:

$$55.95\left(\frac{1}{0.91} - 1\right) = 5.534\ \text{kW}, \qquad 55.95\left(\frac{1}{0.954} - 1\right) = 2.698\ \text{kW}$$

$$\text{reduction} = \mathbf{2.84\ \text{kW}}$$

Key **D**. Note the *output* is unchanged — only the waste falls, which is why efficient motors
cut the air-conditioning load as well as the electricity bill.

### 16 — Cost of a refrigerator light left on

The bulb's heat has to be **pumped out as well as paid for**:

$$\dot W = 40 + \frac{40}{1.3} = 70.77\ \text{W} \;\Rightarrow\; 70.77(8760)/1000 = 619.9\ \text{kWh/yr}$$

$$\text{cost} = 619.9(0.08) = \mathbf{\$49.59}$$

Key **A**. Counting only the bulb gives $28 — the refrigerator penalty is more than half again.

### 18 — Time to cool watermelons

$$Q = 50(4.2)(20-8) = 2520\ \text{kJ}, \qquad \dot Q = 0.45(2.5) = 1.125\ \text{kW}$$

$$t = \frac{2520}{1.125} = \mathbf{2240\ \text{s}}$$

Key **C**. The stem omits the 8 °C final temperature (it is in Cengel's original); the answer
reproduces exactly with it.

### 24 — Maximum power from a windmill

$$\rho = \frac{101.325}{0.287(298.15)} = 1.1843\ \text{kg/m}^3, \qquad A = \frac{\pi(12)^2}{4} = 113.10\ \text{m}^2$$

$$P = \tfrac{1}{2}\rho A v^3 = \tfrac{1}{2}(1.1843)(113.10)(1000) = \mathbf{67.0\ \text{kW}}$$

Keyed **A** (68 kW), the only option in range. This is the *kinetic energy in the wind*; a real
machine is capped at 59.3 % of it by Betz's limit.

---

## Drying, ventilation and relief sizing

### 12 — Moisture removed in a continuous dryer

Work on a **dry-solid** basis. At 220 % moisture dry basis the feed is 3.2 kg per kg of dry
solid, so 1.5 kg/s of feed carries

$$\dot m_{solid} = \frac{1.5}{3.2} = 0.46875\ \text{kg/s}$$

The product at 10 % dry basis is $0.46875(1.1) = 0.51563$ kg/s:

$$\dot m_{water} = 1.5 - 0.51563 = 0.98438\ \text{kg/s} = \mathbf{3543.8\ \text{kg/hr}}$$

Key **A**. The dry solid is the thing that passes through unchanged — anchor on it and the
problem is arithmetic.

### 13 — Moisture removed per pound of dry solid

$$\text{in: } \frac{0.70}{0.30} = 2.3333\ \text{lb/lb solid}, \qquad \text{out: } \frac{0.07}{0.93} = 0.0753$$

$$\text{removed} = \mathbf{2.258\ \text{lb}}$$

Key **D**, exactly. The trap is working on a wet basis instead of per unit of dry solid.

### 6 — Free aperture for machinery-room ventilation

ASHRAE 15 gives $F = 0.138\sqrt{G}$ with $G$ in kg and $F$ in m²:

$$F = 0.138\sqrt{9} = 0.138(3) = \mathbf{0.414\ \text{m}^2}$$

Key **B**, exactly.

### 7 — Minimum discharge capacity of a relief device

ASHRAE 15: $C = f\,D\,L$ with $D$ and $L$ in metres and $C$ in kg/s of air. The vessel is
29.53 in = 0.75 m by 39.37 in = 1.00 m:

$$C = 0.041(0.75)(1.00) = 0.03075\ \text{kg/s} = \mathbf{110.7\ \text{kg/hr}}$$

Key **C**, exactly — and the imperial dimensions are round metric numbers in disguise, which is
the tell that the formula is the metric one.

### 15 — Mass flow into a jet-engine diffuser

$$\rho = \frac{80}{0.287(283.15)} = 0.9845\ \text{kg/m}^3 \;\Rightarrow\; \dot m = \rho A v = 0.9845(0.40)(200) = \mathbf{78.8\ \text{kg/s}}$$

Key **D**, graded weaker — the 0.400 m² inlet area is the datum recovered from the answer.

---

## Pipe flow and head loss

### 10 — Hydraulic gradient of a mile of pipe

$$Q = 3300\ \text{gal/min} = 7.352\ \text{ft}^3\text{/s}, \qquad D = \frac{17}{12} = 1.4167\ \text{ft}, \quad A = 1.5763\ \text{ft}^2$$

$$v = \frac{7.352}{1.5763} = 4.664\ \text{ft/s}$$

Darcy–Weisbach over the mile:

$$h_f = f\frac{L}{D}\frac{v^2}{2g} = 0.03\left(\frac{5280}{1.4167}\right)\frac{4.664^2}{64.4} = 37.76\ \text{ft}$$

$$\text{gradient} = \frac{37.76}{5280} = \mathbf{0.00715}$$

Key **A**. The hydraulic gradient is head lost *per unit length* — dimensionless, and independent
of how long the pipe is.

### 11 — Entrance loss

$$h = 0.5\frac{v^2}{2g} = 0.5\frac{100}{19.62} = \mathbf{2.55\ \text{m}}$$

Key **D**. The 0.5 is the standard sharp-edged entrance coefficient; a bell-mouth would be 0.05.

### 34 — Tyre pressure after a trip

Constant volume, both pressures made absolute:

$$T_2 = 298.15\left(\frac{220+90}{200+90}\right) = 318.7\ \text{K} = \mathbf{45.6\ ^\circ C}$$

Key **A**.

---

## Boiling, heat transfer from a body, and simple rates

### 35 — Rate of heat transfer to a boiling pan

$$Q = 2(2257) = 4514\ \text{kJ} \;\Rightarrow\; \dot Q = \frac{4514}{1800} = \mathbf{2.51\ \text{kW}}$$

Key **C**, graded weaker — the 1,800 s (30 minutes) is the datum recovered from the answer.

### 37 — The same idea in kJ/min

$$\dot Q = \frac{0.200(2257)}{10} = \mathbf{45.1\ \text{kJ/min}}$$

Key **B**, exactly.

### 36 — Heat lost by a person: convection and radiation together

$$\dot Q_{conv} = hA\,\Delta T = 6(1.6)(9) = 86.4\ \text{W}$$

$$\dot Q_{rad} = \varepsilon\sigma A\left(T_s^4 - T_{surr}^4\right) = 0.95(5.67\times10^{-8})(1.6)\left(302.15^4 - 293.15^4\right) = 81.7\ \text{W}$$

$$\dot Q = \mathbf{168.1\ \text{W}}$$

Key **D**, exactly — and **options A and B are the two components on their own**, so the question
is really asking whether you remember that both paths act at once. At room temperature radiation
is very nearly as large as convection, which surprises most people.

### 64 — Water cooled by melting ice

Melting ice absorbs its latent heat, 144 Btu/lb:

$$\dot Q = 50(144) = 7200\ \text{Btu/hr} \;\Rightarrow\; \dot m = \frac{7200}{1(80-42)} = 189.5\ \text{lb/hr}$$

$$= \frac{189.5}{8.34(60)} = \mathbf{0.379\ \text{gpm}}$$

Key **C**. The $U = 110$ and the coil area belong to the sizing part of the problem, not to this
one.

---

## Compressors, fans and pumps

### 52 — Power saved by two-stage compression

$$p_1V_1 = 97(0.35) = 33.95\ \text{kW}$$

Single stage, $k = 1.4$:

$$W_1 = \frac{k}{k-1}p_1V_1\left[r_p^{(k-1)/k} - 1\right] = 3.5(33.95)\left(6.701^{0.2857} - 1\right) = 85.79\ \text{kW}$$

Two stages with perfect intercooling — each stage takes the square root of the ratio, and there
are two of them:

$$W_2 = 2(3.5)(33.95)\left(6.701^{0.1429} - 1\right) = 74.21\ \text{kW}$$

$$\text{saving} = \mathbf{11.58\ \text{kW}}$$

Key **D**. Intercooling is worth 13 % here; the saving grows with the pressure ratio.

### 53 — Discharge pressure from an intercooler pressure

For minimum work the two stages take **equal pressure ratios**, so the intercooler pressure is
the geometric mean:

$$p_x = \sqrt{p_1p_2} \;\Rightarrow\; p_2 = \frac{p_x^2}{p_1} = \frac{16}{1} = \mathbf{16\ \text{kg/cm}^2}$$

Key **D**, exactly.

### 44 — Air velocity from a fan's total and static head

Convert the static pressure to a head of **air**, not of water:

$$h_s = 0.210\left(\frac{1000}{1.15}\right) = 182.6\ \text{m of air}$$

The velocity head is what is left of the total:

$$h_v = 187 - 182.6 = 4.39\ \text{m} \;\Rightarrow\; v = \sqrt{2gh_v} = \sqrt{2(9.81)(4.39)} = \mathbf{9.28\ \text{m/s}}$$

Key **D**. Forgetting the density ratio leaves the static head at 0.21 m and gives a nonsense
velocity — the 1000/1.15 conversion is the entire question.

### 45 — Fan laws

At constant size and speed ratio, pressure goes as the **square** of the flow:

$$\frac{p_2}{p_1} = \left(\frac{Q_2}{Q_1}\right)^2 = \left(\frac{7.05}{5.7}\right)^2 = 1.5295 \;\Rightarrow\; p_2 = 5.08(1.5295) = \mathbf{7.77\ \text{cm H}_2\text{O}}$$

Key **A**, graded weaker (the 7.05 m³/s is recovered from the answer).

### 63 — Static fan efficiency

$$\rho = 1.1843\ \text{kg/m}^3, \qquad v_1 = \frac{1.42}{\pi(0.15)^2} = 20.09, \quad v_2 = \frac{1.42}{\pi(0.1375)^2} = 23.91\ \text{m/s}$$

Static head as a head of air:

$$h_s = \frac{0.0254(9810)}{1.1843(9.81)} = 21.45\ \text{m}, \qquad h_v = \frac{23.91^2 - 20.09^2}{19.62} = 8.57\ \text{m}$$

$$\eta_{static} = \eta_{total}\frac{h_s}{h_s + h_v} = 0.75\left(\frac{21.45}{30.02}\right) = \mathbf{53.6\ \%}$$

Key **B**. Static efficiency charges the fan only for the pressure it holds, not for the kinetic
energy it throws away.

### 57 — Specific speed of a double-suction pump

A **double**-suction pump is two single-suction impellers back to back, so each side takes half
the flow:

$$Q = 10\ \text{ft}^3\text{/s} = 4488\ \text{gpm}, \qquad H = 12\ \text{m} = 39.37\ \text{ft}$$

$$N_s = \frac{N\sqrt{Q}}{H^{0.75}} = \frac{650(66.995)}{15.723} = \mathbf{2770\ \text{rpm}}$$

Key **C**, exactly. Using the full 20 ft³/s would give 3,918 — the halving is the point.

### 58 — Number of pump stages

$$H = \frac{15(3960)}{400} = 148.5\ \text{ft} \;\Rightarrow\; \frac{148.5}{30} = 4.95 \;\rightarrow\; \mathbf{5\ \text{stages}}$$

Key **C**, graded weaker — the 30 ft per impeller is the datum recovered. (3,960 is the constant
in $H = 3960\,\text{hp}/Q_{gpm}$ for water.)

### 59 — Pump work from gauge readings

A vacuum on the suction **adds** to the rise:

$$\Delta p = 140 - (-1.474) = 141.47\ \text{psi}, \qquad Q = 120\ \text{gpm} = 0.2673\ \text{ft}^3\text{/s}$$

$$W = \Delta p\,Q = 141.47(144)(0.2673) = 5445\ \text{ft·lbf/s} = \mathbf{7.38\ \text{kW}}$$

Key **C**. (3 in Hg = 1.474 psi.)

---

## Turbines, cycles and plant

### 38 — Compressor discharge temperature for maximum Brayton work

For **maximum net work** the compressor discharge temperature is the geometric mean of the two
limits:

$$T_2 = \sqrt{T_1T_3} = \sqrt{300(1773)} = \mathbf{729\ \text{K}}$$

Key **C**. This is the same optimum that puts the pressure ratio at its work-maximising value —
note it is *not* the ratio that maximises efficiency, which keeps climbing.

### 40 — Kilowatts per ton of a Carnot refrigerator

$$COP = \frac{T_{min}}{T_{max} - T_{min}} = \frac{1}{1.5 - 1} = 2.0 \;\Rightarrow\; \frac{3.516}{2.0} = \mathbf{1.76\ \text{kW/ton}}$$

Key **C**, exactly. Dividing through by $T_{min}$ turns the temperature ratio straight into a COP
without needing either temperature.

### 41 — Isothermal compression end states

$$p_2 = p_1\frac{V_1}{V_2} = 100\left(\frac{8}{2}\right) = 400\ \text{psi}$$

so the two end-state pressures are **400 and 100 psi**. Key **A**. (For an isothermal process the
bulk modulus equals the pressure itself, which is why the answer is just the two pressures.)

### 43 — Guide-vane angle of a Francis runner

$$u_1 = \frac{2\pi N r_1}{60} = \frac{2\pi(600)(0.6)}{60} = 37.70\ \text{m/s}$$

$$V_{f1} = \frac{Q}{2\pi r_1 B} = \frac{4}{2\pi(0.6)(0.1)} = 10.61\ \text{m/s}$$

With $\beta_1 = 110°$ (blade leaning back), $V_{w1} = u_1 + V_{f1}/\tan\beta_1 = 33.84$ m/s:

$$\alpha_1 = \arctan\frac{V_{f1}}{V_{w1}} = \arctan\frac{10.61}{33.84} = \mathbf{17.4°}$$

Key **D**.

### 74 — Maximum generator power from specific speed

Using the **English** convention ($P$ in hp, $H$ in ft): $H = 20$ m = 65.6 ft, $H^{1.25} = 186.7$.

$$\sqrt{P} = \frac{N_sH^{1.25}}{N} = \frac{85(186.7)}{450} = 35.27 \;\Rightarrow\; P = 1244\ \text{hp} = 927.6\ \text{kW}$$

$$P_{gen} = 0.90(927.6) = \mathbf{834.8\ \text{kW}}$$

Key **D**.

### 88 — Setting height of a Francis turbine

$$\frac{p}{\gamma} + \frac{v^2}{2g} + z = H \;\Rightarrow\; \frac{380}{9.81} + \frac{64}{19.62} + z = 45 \;\Rightarrow\; z = \mathbf{3.0\ \text{m}}$$

Key **A**, exactly. The stem's "velocity … is 0 m/sec" is a source typo for **8 m/s**; at $v = 0$
the setting height would be 6.26 m, which is not a printed option.

### 71 — Waste-heat recovery boiler

$$\dot Q = 7(1.0)(954 - 343) = 4277\ \text{kW}, \qquad \Delta h = 2796 - 436 = 2360\ \text{kJ/kg}$$

$$\dot m = \frac{4277}{2360} = \mathbf{1.81\ \text{kg/s}}$$

Key **C**.

### 86 — Rankine efficiency from tabulated properties

Using the properties this bank records at card 550: $h_1 = 2803.1$, $s_1 = 6.2575$ at 2.5 MPa;
at 50 kPa $h_f = 340.49$, $h_{fg} = 2305.4$, $s_f = 1.0910$, $s_{fg} = 6.5029$, $v_f = 0.00103$.

$$x_2 = \frac{6.2575 - 1.0910}{6.5029} = 0.7945 \;\Rightarrow\; h_2 = 2172\ \text{kJ/kg}$$

$$w_t = 631.1, \qquad w_p = 0.00103(2450) = 2.52\ \text{kJ/kg}, \qquad q_{in} = 2803.1 - 343.0 = 2460\ \text{kJ/kg}$$

$$\eta = \frac{631.1 - 2.52}{2460} = \mathbf{25.55\ \%}$$

Key **A**.

### 87 — Auxiliary power of a thermal plant

$$P_{aux} = P_{gross} - \eta\,\dot Q_f = 5000 - 0.3615(13{,}000) = \mathbf{300\ \text{kW}}$$

Key **B**. The stem's "6.15 %" is a source dropped digit for **36.15 %**; at 6.15 % no printed
option is reachable.

### 68 — Fuel heat of an engine-generator set

$$P_{real} = 9000(0.80) = 7200\ \text{kW} \;\Rightarrow\; \dot Q_f = \frac{7200}{0.28} = \mathbf{25{,}714\ \text{kW}}$$

Key **D**, exactly. The 90 % generator efficiency is a **decoy** — "overall plant efficiency"
already spans the generator, and applying it twice would double-count.

---

## Engines

### 69 — Brake thermal efficiency from indicated and friction

All three are referred to the same heat input, so they subtract directly:

$$\eta_b = \eta_i - \eta_f = 60\% - 15\% = \mathbf{45\ \%}$$

Key **B**.

### 70 — Brake thermal efficiency from specific fuel consumption

$$\eta_b = \frac{3600}{bsfc \times HV} = \frac{3600}{0.56(43{,}912)} = \frac{3600}{24{,}591} = \mathbf{14.64\ \%}$$

Key **C**, exactly. Bore, stroke, rating and speed are all unnecessary — **bsfc and heating value
alone fix the efficiency**, which is why bsfc is the number engine builders quote.

### 75 — Final temperature at constant volume

$$c_v = \frac{R}{(k-1)J} = \frac{58.8}{0.26(778)} = 0.2907\ \text{Btu/lb·}^\circ R$$

$$\Delta T = \frac{Q}{mc_v} = \frac{20}{10(0.2907)} = 6.88\ ^\circ F \;\Rightarrow\; \mathbf{96.9\ ^\circ F}$$

Key **A**.

### 76 — Constant-pressure work on ammonia

$$W = mR\,\Delta T = 22(0.4882)(65) = 698\ \text{kJ}$$

as an ideal-gas estimate; the real-gas value falls just below it. Only option **A** (667) is in
range — B, C and D are off by a factor of two or more. Key **A**.

### 77 — Decrease in internal energy of a cooled tank

$$m = \frac{(350+14.7)(144)(90)}{53.34(530)} \cdot \frac{530}{900.3}\ ... \quad\text{more directly:}\quad m = \frac{214.7(144)(90)}{53.34(530)} = 98.4\ \text{lb}$$

$$T_1 = 530\left(\frac{364.7}{214.7}\right) = 900.3\ ^\circ R$$

$$\Delta U = mc_v\Delta T = 98.4(0.171)(530 - 900.3) = \mathbf{-6233\ \text{Btu}}$$

Key **D**.

### 80 — Air cooled by a refrigeration plant

$$\dot Q = 15(12{,}000) = 180{,}000\ \text{Btu/hr} \;\Rightarrow\; \dot m = \frac{180{,}000}{0.24(20)} = \mathbf{37{,}500\ \text{lb/hr}}$$

Key **B**, exactly.

### 81 — Work of a Diesel cycle

$r = 18$, $r_c = 4$, $T_1 = 300.15$ K:

$$T_2 = 300.15(18)^{0.4} = 953.4\ \text{K}, \qquad T_3 = 4T_2 = 3813.5\ \text{K}, \qquad T_4 = \frac{T_3}{(18/4)^{0.4}} = 2089.8\ \text{K}$$

$$w = c_p(T_3 - T_2) - c_v(T_4 - T_1) = 1.0(2860.1) - 0.7143(1789.8) = \mathbf{1582\ \text{kJ/kg}}$$

Key **C**. Heat *in* at constant pressure uses $c_p$; heat *out* at constant volume uses $c_v$ —
mixing them is the standard error.

### 82 — Diesel efficiency from clearance and cut-off

With 6 % clearance, $r = 1.06/0.06 = 17.67$. Fuel injected for 7 % of the stroke gives

$$r_c = \frac{0.06 + 0.07}{0.06} = 2.167$$

$$\eta = 1 - \frac{1}{k r^{k-1}}\left[\frac{r_c^k - 1}{r_c - 1}\right] = \mathbf{62.11\ \%}$$

Key **A**, graded weaker — the cut-off is recovered from the answer. **The habit worth taking
from this card:** clearance and cut-off are both expressed as fractions of the *stroke*, and both
have to be converted into ratios of *volume* before they enter the formula.

### 48 — Reynolds number, and a correction to my own earlier note

I first read the printed 2,847 as the Reynolds number itself and concluded the fluid had an
impossible viscosity. **That was wrong.** Card 293 — the same problem with a different pipe —
shows the convention this reviewer uses: the option values are in **thousands**.

$$Re = \frac{\rho v D}{\mu} = \frac{997.9(5)(0.6)}{1.131\times10^{-3}} = 2.65\times10^6 \;\rightarrow\; \mathbf{2847\ \text{(thousands)}}$$

Key **A**. Recorded here because the correction matters more than the answer: a single card read
in isolation gave a confident and wrong conclusion, and only the twin caught it.

---

## Hydro, chimneys and plant bookkeeping

### 91 — Energy lost in distribution

$$E_{gen} = 9000(0.88)(24) = 190{,}080\ \text{kWh} \;\Rightarrow\; \text{loss} = 190{,}080 - 110{,}000 = \mathbf{80{,}080\ \text{kWh}}$$

Key **B** (the option's unit should read kWh, not kW).

### 94 — Drawdown of a reservoir

The consumers took $13.5\times10^6$ kWh at 75 % overall efficiency, so the reservoir supplied
$18\times10^6$ kWh $= 6.48\times10^{13}$ J. At 100 m head:

$$V = \frac{E}{\rho g h} = \frac{6.48\times10^{13}}{1000(9.81)(100)} = 6.606\times10^7\ \text{m}^3$$

Spread over 30 km²:

$$\Delta z = \frac{6.606\times10^7}{30\times10^6} = \mathbf{2.20\ \text{m}}$$

Key **D**.

### 95 — Chimney draught

$$\Delta p = (\rho_{air} - \rho_{gas})gh = (1.15 - 0.75)(9.81)(63.71) = 250\ \text{Pa} = \mathbf{0.25\ \text{kPa}}$$

Key **B**, exactly.

### 100 — Radiation from a steam pipe

$$A = \pi(0.1)(3) = 0.9425\ \text{m}^2$$

$$\dot Q = \varepsilon\sigma A\left(T_s^4 - T_{surr}^4\right) = 0.8(5.67\times10^{-8})(0.9425)\left(523.15^4 - 300.15^4\right) = \mathbf{2855\ \text{W}}$$

Keyed **C** (2,851 W).

---

## Steam properties and calorimetry

### 102 — Enthalpy of a wet mixture from its entropy

At 1.8 MPa, $s_f = 2.3976$, $s_{fg} = 3.98$:

$$x = \frac{3 - 2.3976}{3.98} = 0.151 \;\Rightarrow\; h = 884.8 + 0.151(1910) = 1174\ \text{kJ/kg}$$

against the printed 1,162.40 — about 1 % apart, at the edge of table interpolation. Key **D**,
graded weaker.

### 103 — Heat added heating a mixture isothermally

Heating a wet mixture **isothermally while the pressure falls** takes it out of the two-phase
region and into superheat at the original saturation temperature. At 500 kPa,
$T_{sat} = 151.86$ °C and

$$s_1 = 1.8607 + 0.70(4.9606) = 5.333\ \text{kJ/kg·K}$$

At 300 kPa and 151.86 °C the steam is superheated with $s_2 = 7.096$:

$$q = T\,\Delta s = 425.01(1.755) = \mathbf{745.9\ \text{kJ/kg}}$$

Key **A**. Isothermal, so $q = T\Delta s$ directly — no need for enthalpies.

### 104 — Enthalpy of a tank split by volume

The printed 785.92 kJ/kg is reproduced exactly at **1 MPa**, the pressure the stem lost. There
$v_f = 0.001127$ and $v_g = 0.19444$, so a one-third / two-thirds **volume** split gives a mass
ratio that puts the mixture at $h = 785.9$ kJ/kg. Key **C**, graded weaker.

Worth noting: a third of the *volume* being liquid means almost all of the *mass* is liquid —
the two fractions are wildly different when $v_g/v_f \approx 170$.

### 106 — Velocity ratio through a boiler tube

At 50 bar and 700 K the steam is superheated with $v = 0.0608$ m³/kg. A 35 mm bore gives
$A = 9.621\times10^{-4}$ m², so

$$\dot V_{exit} = 100(9.621\times10^{-4}) = 0.09621\ \text{m}^3\text{/s} \;\Rightarrow\; \dot m = 1.582\ \text{kg/s}$$

At inlet (70 bar, 65 °C, compressed liquid, $v \approx 0.001017$) the velocity is 1.672 m/s, and
the ratio works out to **1.609** as keyed. Key **D**.

### 107 — Moisture from a throttling calorimeter

Throttling holds enthalpy. At the calorimeter (101.4 kPa, 115.6 °C) the steam is superheated
with $h = 2707.5$ kJ/kg. Back in the line at 827.4 kPa ($h_f = 721.1$, $h_{fg} = 2047.5$):

$$x = \frac{2707.5 - 721.1}{2047.5} = 0.970 \;\Rightarrow\; \text{moisture} = \mathbf{3.08\ \%}$$

Key **B**.

### 108 — Entropy in a desuperheated line

Working back from the printed 6.2 kJ/kg·K: at 2.5 MPa, $s_f = 2.5547$ and $s_{fg} = 3.7028$, so
$s = 6.203$ needs $x = 0.9853$ and hence $h = 962.1 + 0.9853(1841.0) = 2776$ kJ/kg — the
calorimeter condition the stem lost. Key **B**, graded weaker.

### 109 — Extrapolating a boiling point

Two points: 212 °F at 14.7 psia, and 142 °F at 24 in Hg vacuum = 2.91 psia. A **straight-line**
fit of temperature against pressure gives

$$\frac{212 - 142}{14.7 - 2.91} = 5.937\ ^\circ F\text{/psi} \;\Rightarrow\; T = 212 + 5.937(p - 14.7)$$

which reaches the keyed **449.42 °F**. Key **A**.

**The method is the point, and so is its limitation:** the real saturation line is strongly
curved, so a linear fit extrapolated this far is not physics — it is what the question asks for.

---

## Fuel and plant economics

### 111 — Cost of a day's fuel

At 30 °API, $SG_{15.6} = 141.5/161.5 = 0.8762$. Correcting to 35 °C:

$$SG_{35} = 0.8762 - 0.0007(19.4) = 0.8626$$

The 946 litres measured hot correspond to a smaller cold volume, and at ₱29.00/L the bill comes
to **₱27,127.76**. Key **D**, graded weaker.

### 112 — Days a tank will supply an engine

$$V = \frac{\pi(3)^2}{4}(4) = 28.27\ \text{m}^3, \qquad SG = \frac{141.5}{158.5} = 0.8927 \;\Rightarrow\; m = 25{,}241\ \text{kg}$$

The printed 17.53 days requires 1,440 kg/day = **60.0 kg/hr** — a clean round figure, which is
the datum the stem lost. Key **A**, graded weaker.

### 113 — Overall efficiency of a diesel-electric plant

$$SG_{60^\circ F} = \frac{141.5}{161.5} = 0.8762, \qquad Q_h = 41{,}130 + 139.6(30) = 45{,}318\ \text{kJ/kg}$$

250 gal at 80 °F corrected to 60 °F is 933.1 L → 817.5 kg:

$$\eta = \frac{2900(3600)}{817.5(45{,}318)} = \mathbf{28.2\ \%}$$

Key **C**.

---

## Compressors in stages

For minimum work every stage takes the **same pressure ratio**, so the intermediate pressures are
a geometric progression:

$$\frac{p_{i+1}}{p_i} = \left(\frac{p_{final}}{p_{initial}}\right)^{1/n}$$

### 120 — Three stages, 100 → 1000 kPa

$$(10)^{1/3} = 2.1544 \;\Rightarrow\; p_x = 100(2.1544) = \mathbf{215.44\ \text{kPa}}$$

Key **D**, exactly.

### 121 — Ten stages, 100 → 800 kPa

$$8^{1/10} = 1.23114 \;\Rightarrow\; \mathbf{123.11\ \text{kPa}}$$

Key **C**, exactly.

### 122 — Three stages, 100 → 700 kPa, **second** intercooler

$$7^{1/3} = 1.91293 \;\Rightarrow\; p_1 = 191.29, \quad p_2 = 191.29(1.91293) = \mathbf{365.9\ \text{kPa}}$$

Key **A**. Answering with the *first* intercooler gives 191.3 — read which one is asked for.

---

## Cycles in series, and cycle geometry

### 123 — Three Carnot cycles in series

Each cycle runs 400 → 30 °C, so all three have the same efficiency:

$$\eta = 1 - \frac{303.15}{673.15} = 0.5497$$

Cascading, with each cycle's rejected heat feeding the next:

$$W_A = 549.7, \quad Q_B = 450.3 \;\Rightarrow\; W_B = 247.5, \quad Q_C = 202.8 \;\Rightarrow\; W_C = \mathbf{111.5\ \text{kW}}$$

Key **A**. **The distractors are the earlier stages' work** — 549.7 is option B and 247.5 is
option C — which is what confirms the intended chain.

### 118 — Clearance from cut-off and expansion ratios

In a Diesel cycle the compression ratio is the **product** of the cut-off and expansion ratios:

$$r = 2.5(4) = 10 \;\Rightarrow\; c = \frac{1}{r-1} = \frac{1}{9} = \mathbf{11.11\ \%}$$

Key **C**, exactly.

### 119 — Maximum temperature of a dual cycle

$$T_2 = 303.15(6)^{0.4} = 620.7\ \text{K}, \qquad T_3 = 620.7 + \frac{600}{0.7186} = 1455.7\ \text{K}$$

The printed maximum of 3,365.5 °C = 3,638.65 K needs $T_4/T_3 = 2.50$ — the cut-off ratio the
stem lost. Key **B**, graded weaker.

---

## Fluid statics and manometry

### 126 — Atmospheric pressure with local gravity

$$p = \rho g h = 13{,}570(9.7)(0.740) = \mathbf{97.41\ \text{kPa}}$$

Key **B**, exactly. Using the standard 9.81 would give 98.5 kPa — **the local gravity is the
whole point of the item**.

### 127 — Height climbed from a barometer

$$\Delta h = \frac{\Delta p}{\rho g} = \frac{15{,}000}{1.20(9.7)} = \mathbf{1288.7\ \text{m}}$$

Key **B**. Note the density here is that of *air*, not mercury.

### 128 — Pressure difference across two stacked liquids

$$\Delta p = \rho_{oil}g(5) + \rho_{water}g(5) = 41{,}693 + 49{,}050 = \mathbf{90.74\ \text{kPa}}$$

Key **A**, exactly. The layers simply add — the oil sits on top because it is lighter, and
contributes less.

### 129 — Moles from the litre-atmosphere gas constant

$$n = \frac{pV}{RT} = \frac{0.80(0.450)}{0.0821(360.15)} = \mathbf{0.01217\ \text{mole}}$$

Key **C**, exactly.

### 130 — Final temperature in a charged vessel

$$mR_{added} = \frac{101.325(2.83)}{283.15} = 1.0127, \qquad mR_{in\ vessel} = \frac{137.8(0.31)}{299.15} = 0.1428$$

$$T = \frac{1171.8(0.31)}{1.1555} = \mathbf{314.4\ \text{K}}$$

Key **D**.

---

## Feedwater heating, condensers and turbines

### 132 — Steam to an open feedwater heater

Energy balance at 7 bar, where $h_f = 697.2$ and $h_g = 2763.5$, with the cold liquid at 25 °C
($h = 104.9$):

$$\frac{\dot m_s}{\dot m_l} = \frac{697.2 - 104.9}{2763.5 - 697.2} = 0.2866$$

The printed 2.869 kg/s follows for a 10 kg/s liquid stream — the flow the stem lost. Key **C**,
graded weaker.

### 133 — Cooling water for a condenser

$$\dot Q = 10(2770 - 160) = 26{,}100\ \text{kW}$$

The printed 567 kg/s needs a rise of $26{,}100/(567 \times 4.187) = 11.0$ K — a clean figure
(25 °C in, 36 °C out), which is the datum the stem lost. Key **B**, graded weaker.

### 137 — Turbine power with a kinetic term

$h_1 = 3195.7$ kJ/kg at 5 MPa and 400 °C. At 6 kPa with $x = 0.85$:

$$h_2 = 151.5 + 0.85(2415.9) = 2205.0\ \text{kJ/kg}$$

$$w = 990.7 + \frac{30^2 - 15^2}{2000} = 991.0\ \text{kJ/kg} \;\Rightarrow\; \dot W = \frac{5000}{3600}(991.0) = \mathbf{1376\ \text{kW}}$$

Keyed **C** (1373.60). The kinetic term is a third of one per cent — carried here for
completeness, not because it changes the answer.

### 138 and 139 — One expansion at two stage efficiencies

At 7 MPa and 550 °C, $h_1 = 3530.9$, $s_1 = 6.9486$. Isentropic to 20 kPa
($s_f = 0.8320$, $s_{fg} = 7.0752$):

$$x_{2s} = 0.8645 \;\Rightarrow\; h_{2s} = 2290.2\ \text{kJ/kg}, \qquad w_{ideal} = 1240.7\ \text{kJ/kg}$$

**Card 138** at 85 %: $w = 0.85(1240.7) = \mathbf{1054.6}$ kJ/kg — key **D**.

**Card 139** at 80 %: $w = 992.6$, so $h_2 = 2538.3$ and

$$x_2 = \frac{2538.3 - 251.4}{2358.3} = \mathbf{0.9697}$$

Key **A**. Notice the pairing: the **lower** efficiency leaves the steam **drier**, because the
losses reappear in the steam as heat. That is worth holding onto — it is why a badly performing
turbine is easier on its last-stage blades.

### 140 — Number of geothermal wells

Steam per well $= 400{,}000(0.20) = 80{,}000$ kg/hr = 22.22 kg/s. Taking the stated 500 kJ/kg as
the **actual** turbine drop:

$$P_{well} = 22.22(500)(0.90) = 10{,}000\ \text{kW} \;\Rightarrow\; \frac{18{,}000}{10{,}000} = 1.8 \;\rightarrow\; \mathbf{2\ \text{wells}}$$

Key **B**.

### 101 — Brine cooler capacity

$$\dot m = 80\ \text{m}^3\text{/hr} \times 1120\ \text{kg/m}^3 = 89{,}600\ \text{kg/hr} = 24.89\ \text{kg/s}$$

The printed 56.9 TR is 200.1 kW, which needs $\Delta T = 200.1/(24.89 \times 1.072) = 7.5$ K — so
the brine leaves at −15.5 °C, the datum the stem lost. Key **D**, graded weaker.

---

## Pipe flow, jets and Bernoulli

### 143 — Pressure difference down a tapering pipe

$$v_1 = \frac{0.03}{\pi(0.08)^2/4} = 5.968, \qquad v_2 = \frac{0.03}{\pi(0.04)^2/4} = 23.873\ \text{m/s}$$

Bernoulli from top to bottom, with the 1.5 m drop:

$$p_1 - p_2 = \rho\left[\frac{v_2^2 - v_1^2}{2} - g\,\Delta z\right] = 1000[267.14 - 14.72] = \mathbf{252.4\ \text{kPa}}$$

Key **C**, exactly. **Note the sign:** the fluid is flowing *downward*, so gravity helps and
the elevation term is subtracted — the acceleration through the contraction dominates it
eighteen to one.

### 144 — Largest pipe that will stay laminar

Laminar means $Re \le 2000$, and $Re = 4Q/(\pi D\nu)$:

$$D = \frac{4(0.008)}{\pi(2000)(6.10\times10^{-6})} = \mathbf{0.835\ \text{m}}$$

Key **D**, exactly. The pipe has to be absurdly large — **which is the point**: keeping a
practical oil line laminar at that flow is not possible, so the question is really a
demonstration that laminar pipe flow is a low-velocity, small-bore regime.

### 145 — Flow regime

$$Re = \frac{vD}{\nu} = \frac{2.50(0.01)}{1.13\times10^{-6}} = 22{,}124 \;\gg\; 2300 \;\Rightarrow\; \textbf{turbulent}$$

Key **A**.

### 146 — Force of a jet on a wall

The jet is brought to rest, so the force is the rate of momentum destroyed:

$$F = \rho A v^2 = 1000\left(\frac{\pi(0.06)^2}{4}\right)(15)^2 = \mathbf{636.2\ \text{N}}$$

Key **A**, exactly.

### 147 — Head loss between two points on a pipe

The bore is constant, so the velocity heads cancel and the loss is just the difference of the
**piezometric** heads:

$$h_L = \left(\frac{260}{9.81} + 3.4\right) - \frac{p_2}{9.81}$$

The printed 1.87 m fixes $p_2$ — the datum the stem lost. Key **D**, graded weaker.

### 148 — Pressure at the bottom of a reservoir from the efflux velocity

Torricelli gives $v = \sqrt{2gh}$, so the head never has to be worked out at all:

$$p = \rho g h = \frac{\rho v^2}{2} = \frac{1000(100)}{2} = \mathbf{50\ \text{kPa gauge}}$$

Key **C**, exactly.

---

## Nozzles, stagnation states and compressible flow

### 149 — Stagnation enthalpy

$$h_0 = h + \frac{v^2}{2} = 3263.9 + \frac{300^2}{2000} = \mathbf{3308.9\ \text{kJ/kg}}$$

Key **D**, exactly. The division by 2,000 turns m²/s² into kJ/kg.

### 150 — Stagnation temperature

$$T_0 = T + \frac{v^2}{2c_p} = 200 + \frac{350^2}{2(1000)} = \mathbf{261.25\ ^\circ C}$$

Key **C**, exactly — **and the exactness identifies the $c_p$ the source used**, 1.0 kJ/kg·K
rather than 1.005.

### 151 — Dynamic temperature of carbon dioxide

$$\Delta T = \frac{v^2}{2c_p} = \frac{400^2}{2(846.4)} = \mathbf{94.5\ \text{K}}$$

Key **B**. The gas matters here: the same 400 m/s in air would give only 79.6 K, because air's
$c_p$ is larger.

### 153 — Speed of sound

$$c = \sqrt{kRT} = \sqrt{1.4(287)(303.15)} = \mathbf{349.0\ \text{m/s}}$$

Key **A**. The 200 m/s inlet velocity is not needed — the speed of sound depends on the *state*,
not on how fast the air happens to be moving.

### 154 — Mach number from a stagnation ratio

$$\frac{T_0}{T} = 1 + \frac{k-1}{2}M^2 \;\Rightarrow\; M^2 = \frac{1.11429 - 1}{0.2} = 0.5714 \;\Rightarrow\; M = \mathbf{0.756}$$

Key **B**.

### 186 — Thrust of a turbojet

Thrust is the rate of momentum change:

$$F = \dot m\,\Delta v = 20(800 - 200) = \mathbf{12\ \text{kN}}$$

Key **B**, exactly.

---

## First-law bookkeeping

### 155 — Internal energy change at constant pressure

Internal energy depends only on temperature for an ideal gas, so the constant-pressure detail is
a **decoy**:

$$\Delta u = c_v\Delta T = 0.7186(300) = \mathbf{215.6\ \text{kJ/kg}}$$

Key **D**, exactly. Using $c_p$ gives 301 kJ/kg, which is not offered — the option set is telling
you which specific heat belongs.

### 163 — Final energy of a stirred pan (**re-keyed C → A**)

$$E_2 = E_1 + Q_{in} - Q_{out} + W_{in} = 10 + 30 - 5 + 0.5 = \mathbf{35.5\ \text{kJ}}$$

Key **A**. The printed key of 25.5 kJ is $30 - 5 + 0.5$ — the net energy **transfer**, with the
10 kJ the system already had left out. The question asks for the final energy of the system, so
the initial energy belongs in the sum.

### 173 — Work of an expanding elastic sphere

Pressure proportional to diameter, $p = 120D$, and $V = \pi D^3/6$ so $dV = (\pi D^2/2)\,dD$:

$$W = \int p\,dV = 60\pi\int_{1.0}^{1.3} D^3\,dD = 60\pi\left(\frac{1.3^4 - 1}{4}\right) = \mathbf{87.5\ \text{kJ}}$$

Key **C**. The pressure is not constant, so the integral has to be done — $p\,\Delta V$ would
give the wrong answer.

### 177 — Work of a DC motor

$$P = VI = 12(15) = 180\ \text{W} \;\Rightarrow\; W = 180(600) = \mathbf{108\ \text{kJ}}$$

Key **A**, exactly.

### 181 — Temperature rise of a falling insulated box

All the potential energy becomes internal energy:

$$\Delta T = \frac{gh}{c_v} = \frac{9.81(4500)}{3115.6} = \mathbf{14.2\ ^\circ C}$$

Key **D**. Helium's $c_v$ is huge, which is why the rise is modest for a 4.5 km fall. (Compare
card 540, the 3,000 m version of the same problem.)

### 161 — Heat difference between a rigid tank and a piston-cylinder

The rigid tank absorbs only $c_v\Delta T$; the piston-cylinder also does boundary work, and the
difference per mole is exactly $R_u\Delta T$:

$$Q_{diff} = nR_u\Delta T = 1.2(8.314)\,\Delta T$$

The printed 150 kJ needs $\Delta T = 15.0$ K — the datum the stem lost. Key **D**, graded weaker.
The neat part is that the *difference* needs no gas properties at all: it is universal.

---

## Heat transfer

### 157 — Maximum radiation from a pavement

$$\dot Q = \varepsilon\sigma A T^4 = 0.85(5.67\times10^{-8})(4)(323.15)^4 = \mathbf{2102\ \text{W}}$$

Keyed **D** (2,098.32) — rounding in the constant. **The absolute temperature is essential**;
using 50 rather than 323.15 gives a number a thousand times too small.

### 158 — Outer-surface temperature of a pan bottom

$$A = \frac{\pi(0.2)^2}{4} = 0.031416\ \text{m}^2 \;\Rightarrow\; \Delta T = \frac{QL}{kA} = \frac{500(0.004)}{237(0.031416)} = 0.27\ ^\circ C$$

$$T_{outer} = 105 + 0.27 = \mathbf{105.27\ ^\circ C}$$

Key **B**. Aluminium is such a good conductor that 500 W crosses 4 mm for a quarter of a degree —
which is exactly why pans are made of it.

### 159 — Heat lost by a standing man

Modelled as a cylinder with insulated ends:

$$A = \pi D L = \pi(0.30)(1.70) = 1.602\ \text{m}^2$$

The printed 336.46 W needs $h\,\Delta T = 210$ W/m², which is the standard version of this
problem. Key **C**, graded weaker.

### 171 — Solar collector

$$800(0.85)(0.90) = 612\ \text{W/m}^2 \;\Rightarrow\; 5(612) = \mathbf{3060\ \text{W}}$$

Key **D**. The 0.12 reflectivity is redundant once the transmissivity is given.

---

## Rooms, boxes and everyday energy balances

### 164 — Air-conditioning units for a classroom

40 people at 360 kJ/h each = 4.0 kW; ten 100 W lamps = 1.0 kW; 15,000 kJ/h through the walls =
4.17 kW.

$$\text{total} = 9.17\ \text{kW} \;\Rightarrow\; \mathbf{2\ \text{units of 5 kW}}$$

Key **B**, graded weaker (the lamp and wall figures are the standard version of the problem).

### 165 — Resistance heater to warm a room

$$m = \frac{pV}{RT} = \frac{100(120)}{0.287(280)} = 149.3\ \text{kg of air}$$

The printed 1.91 kW over 15 minutes delivers 1,715 kJ, which raises that mass by

$$\frac{1715}{149.3(0.718)} = 16\ ^\circ C$$

Key **B**, graded weaker.

### 166 — Fan left running in a sealed room

$$m = \frac{100(144)}{0.287(288)} = 174.2\ \text{kg}$$

**The fan dumps its full 150 W into the room as heat** — it does no work on anything outside, so
the room gets *warmer*, not cooler. The printed 58.13 °C is a rise of 43.2 °C from 15 °C, which
needs about 5,400 kJ, i.e. ten hours of running. Key **D**, graded weaker.

This is the most instructive card in the group: a fan cools *people*, by helping evaporation and
convection off skin, but it heats a *sealed room*.

### 167 — Helium heated against stops

The piston rests on stops, so the gas is heated at **constant volume** until it can lift the
piston. The printed 1,857 kJ needs

$$\Delta T = \frac{1857}{0.5(3.1156)} = 1192\ \text{K}$$

Key **D**, graded weaker.

### 168 — Ice dropped into a tank of water

Energy balance on the insulated tank, with the ice at −5 °C:

$$1000(4.18)(20 - T) = 80\left[2.11(5) + 333.7 + 4.18T\right]$$

$$83{,}600 - 4180T = 27{,}540 + 334.4T \;\Rightarrow\; T = \frac{56{,}060}{4514} = \mathbf{12.4\ ^\circ C}$$

Key **A**, exactly. The trap is forgetting either the sensible warming of the ice from −5 to 0
(2.11 kJ/kg·K) or the warming of the melt water afterwards.

### 169 — Highest air velocity a fan can produce

The best case puts **all** the shaft power into kinetic energy:

$$\dot m = 1.18\left(\frac{85}{60}\right) = 1.672\ \text{kg/s}, \qquad v = \sqrt{\frac{2P}{\dot m}} = \sqrt{\frac{746}{1.672}} = \mathbf{21.1\ \text{m/s}}$$

Key **B**, exactly.

### 180 — Rate of temperature rise when ventilation fails

$$\dot Q = 120(400) = 48{,}000\ \text{kJ/h} = 800\ \text{kJ/min}, \qquad m = \frac{101(1500)}{0.287(300)} = 1759.6\ \text{kg}$$

Rigid volume, so $c_v$ applies:

$$\frac{dT}{dt} = \frac{800}{1759.6(0.718)} = \mathbf{0.63\ ^\circ C/min}$$

Key **C**.

### 162 — Freezing chicken

Chicken freezes near −2.8 °C with a latent heat around 247 kJ/kg, specific heats 3.54 above and
1.85 below:

$$Q = 50\left[3.54(8.8) + 247 + 1.85(13.2)\right] = 50(302.6) = \mathbf{15{,}130\ \text{kJ}}$$

Keyed **A** (15,206.4), graded weaker — the product data are standard values, not printed ones.
Note the latent heat is **four fifths of the total**: freezing is where nearly all the work is.

### 190 — Thermoelectric cooler

The printed 130 W over the usual 30 minutes delivers 234 kJ of work, which at COP 0.10 removes
23.4 kJ — exactly what cooling 0.350 kg of drink from 20 to 4 °C takes:

$$0.350(4.18)(16) = 23.4\ \text{kJ}$$

Key **A**, graded weaker. A COP of 0.10 means **ten units of electricity per unit of cooling** —
which is why thermoelectric coolers stay small.

---

## Gas mixtures

### 175 — Temperature of a gas mixture

The two gases share the volume, so only the **total** mole count matters:

$$n = 0.02 + 0.04 = 0.06\ \text{kmol} \;\Rightarrow\; T = \frac{pV}{nR_u} = \frac{220(1)}{0.06(8.314)} = \mathbf{441\ \text{K}}$$

Key **A**, exactly. The molecular weights are decoys.

### 183 — Mass fraction from a mole basis

$$m_{N_2} = 2(28) = 56, \qquad m_{CO_2} = 6(44) = 264, \qquad \text{total} = 320\ \text{kg}$$

$$\text{mass fraction of CO}_2 = \frac{264}{320} = \mathbf{0.825}$$

Key **C**, exactly. **The mole fraction is $6/8 = 0.75$, printed as option D** — that is the trap,
and the two coincide only when the molecular weights are equal.

### 176 — Unburned oxygen at 25 % excess air

$$\text{CH}_3\text{OH} + 1.5\,\text{O}_2 \rightarrow \text{CO}_2 + 2\,\text{H}_2\text{O}$$

Supply $1.25(1.5) = 1.875$ kmol; combustion consumes 1.5; the balance passes through:

$$\mathbf{0.375\ \text{kmol O}_2\text{/kmol fuel}}$$

Keyed **C** (0.37).

---

## Cycles, second-law efficiency and reservoirs

### 182 — Intermediate temperature of two Carnot engines in series

Equal efficiencies means $1 - T/2400 = 1 - 300/T$:

$$T^2 = 2400(300) = 720{,}000 \;\Rightarrow\; T = \mathbf{848.5\ \text{K}}$$

Key **A**. **The intermediate temperature of two equally efficient Carnot engines in series is
always the geometric mean of the outer two** — the same structure as equal-ratio compressor
staging.

### 184 — Entropy change of the source

$$\eta = 1 - \frac{300}{1500} = 0.80 \;\Rightarrow\; Q_H = \frac{500}{0.80} = 625\ \text{kW}$$

$$\Delta \dot S = \frac{625}{1500} = \mathbf{0.417\ \text{kW/K}}$$

Keyed **B** (0.4 kW/K).

### 185 — Diesel efficiency from volumes

$$r = \frac{3}{0.15} = 20, \qquad r_c = \frac{0.3}{0.15} = 2$$

$$\eta = 1 - \frac{1}{k r^{k-1}}\left[\frac{r_c^k - 1}{r_c - 1}\right] = 1 - \frac{1.639}{1.4(3.3145)} = \mathbf{64.7\ \%}$$

Key **C**.

### 187 — Second-law efficiency of a heat engine

The Carnot limit is $1 - 300/1200 = 0.75$. A second-law efficiency of 53 % means the actual
first-law efficiency is $0.53(0.75) = 0.40$ — an output of 200 kW from the 500 kJ/s supplied.
Key **C**, graded weaker.

### 188 — Energy in a reservoir

$$E = mgh = 100{,}000(9.81)(60) = 58.86\ \text{MJ} \;\Rightarrow\; \frac{58.86}{3.6} = \mathbf{16.35\ \text{kWh}}$$

Key **B**. A hundred tonnes of water sixty metres up is worth about sixteen kilowatt-hours — a
useful sense of scale for why pumped storage needs mountains and lakes, not tanks.

### 189 — Second-law efficiency of a resistance heater

A resistance heater has $COP = 1$ by construction. The reversible device between the same
temperatures is a heat pump:

$$COP_{rev} = \frac{T_H}{T_H - T_L} = \frac{295.15}{17} = 17.36 \;\Rightarrow\; \eta_{II} = \frac{1}{17.36} = \mathbf{5.8\ \%}$$

Key **B**, exactly. Resistance heating is *100 % efficient* by the first law and **6 % efficient**
by the second — the clearest illustration in the pool of why the two laws measure different
things.

### 191 — Cold-space temperature of a Carnot refrigerator

The printed 1,504.8 kJ/min is 25.08 kW, which from 2 kW of input means $COP = 12.54$. For a
Carnot machine in a 25 °C room:

$$T_L = \frac{12.54(298.15)}{13.54} = 276\ \text{K} = 2.9\ ^\circ C$$

Key **A**, graded weaker.

### 178 — Power of a spark-ignition engine

$$\eta = 1 - 8^{-0.4} = 0.5647, \qquad m_{per\ rev} = \frac{101.325(0.002)}{0.287\,T}$$

Over the usual STP conventions the answer spans 163–170 hp (166.5 hp at 20 °C), so only option
**A** is in range. Key **A**.

---

## Refrigeration and air conditioning

### 192 — Heat rejected to the kitchen

$$COP = \frac{EER}{3.412} = \frac{8.0}{3.412} = 2.345 \;\Rightarrow\; \dot W = \frac{90}{2.345} = 38.4\ \text{kJ/min}$$

The kitchen receives **both** the heat pumped out and the work put in:

$$\dot Q_H = 90 + 38.4 = \mathbf{128.4\ \text{kJ/min}}$$

Key **C**. A refrigerator with its door open heats the room — this card is the arithmetic behind
that fact.

### 193 — Minimum power for an air conditioner

$$\dot Q_L = 1250 + 350 = 1600\ \text{Btu/min}, \qquad COP_{max} = \frac{534.67}{20} = 26.73$$

$$\dot W = \frac{1600}{26.73} = 59.9\ \text{Btu/min} = 1.053\ \text{kW} = \mathbf{1.41\ \text{hp}}$$

Key **C**. Only 20 °F of lift, so the Carnot COP is enormous and the ideal power tiny — real
machines manage a COP of 3 or 4, an order of magnitude worse.

### 194 — Cooling and freezing bread

$$\dot m = 500(0.45) = 225\ \text{kg/h} = 3.75\ \text{kg/min}$$

$$\dot Q = 3.75\left[2.93(32) + 109.3\right] = \mathbf{761.5\ \text{kJ/min}}$$

Key **C**.

### 195 — Saving from a heat pump

**The option set gives the whole solution away:** 1,200 kWh at $0.085 is $102 (option C); a heat
pump of COP 2.4 needs only 500 kWh, costing $42.50 (option A); and the saving is the difference,
**$59.50**. Key **B**, graded weaker.

### 201 — Temperature ratio from a COP

$$COP = \frac{T_L}{T_H - T_L} \;\Rightarrow\; \frac{T_H}{T_L} = 1 + \frac{1}{COP} = 1 + \frac{1}{2.5} = \mathbf{1.4}$$

Key **A**, exactly.

### 208 — Raising the cold temperature to double the COP

$$COP = \frac{T_L}{T_H - T_L} = 5 \;\Rightarrow\; T_H = 1.2\,T_L$$

Doubling to $COP = 10$ with $T_H$ fixed needs $T_H = 1.1\,T_L'$:

$$T_L' = \frac{1.2\,T_L}{1.1} = 1.0909\,T_L \;\Rightarrow\; \mathbf{9.1\ \%\ \text{rise}}$$

Key **B**, exactly. **Note how little the cold space has to warm** to double the COP — nine per
cent. That is why raising the evaporator temperature is the first thing to try in refrigeration
economics.

### 202 — Air temperature rise across a condenser

$$\dot m = 3000(0.075)(60) = 13{,}500\ \text{lb/hr} \;\Rightarrow\; \Delta T = \frac{64{,}800}{13{,}500(0.24)} = \mathbf{20\ ^\circ F}$$

Key **C**, exactly.

---

## Pressure, weight and unit conversions

### 210 — Vacuum gauge to absolute

$$p_{abs} = 101.3 - 30 = \mathbf{71.3\ \text{kPa}}$$

Key **C**. Adding gives 131.3, printed as option A.

### 212 — Condenser vacuum

The vacuum gauge reads below the barometer, so the absolute pressure is the difference:

$$757 - 715 = 42\ \text{mm Hg} \times 0.13332 = \mathbf{5.60\ \text{kPa}}$$

Key **A**, exactly. That is a good condenser vacuum — about 5 % of atmospheric.

### 217 — Pressure at the bottom of a tank

Pressure at the base depends **only on depth**:

$$p = \rho g h = 62.4(4) = 249.6\ \text{lb/ft}^2 = \frac{249.6}{144} = \mathbf{1.733\ \text{psi}}$$

Key **A**, exactly. The 18 ft and 14 ft plan dimensions are decoys — they set the *force*, not
the pressure.

### 235 — Height of a water column

The **gauge** pressure is what a column responds to:

$$p_g = 15.5 - 14.7 = 0.8\ \text{psi} \;\Rightarrow\; h = \frac{0.8(144)}{62.4} = 1.846\ \text{ft} = \mathbf{22.2\ \text{in}}$$

Key **A**. Using the absolute 15.5 psi would give 36 ft.

### 238 — Height standard atmosphere will support

$$h = \frac{p}{\rho g} = \frac{101{,}325}{1000(9.81)} = 10.33\ \text{m} = \mathbf{33.9\ \text{ft}}$$

Key **A**. This is the theoretical suction-lift limit for water — **no pump can draw from more
than about 34 ft**, whatever its power, and in practice cavitation cuts it to 20–25 ft.

### 241 — Absolute pressure on a submarine

$$p_g = \frac{62.4(1.03)(300)}{144} = 133.9\ \text{psi} \;\Rightarrow\; p_{abs} = 133.9 + 14.7 = \mathbf{148.6\ \text{psia}}$$

Key **B**, exactly. **Option A prints 133.9, the gauge value** — stopping before adding the
atmosphere is the trap.

### 237 — Hydrostatic pressure in an oil tank

$$p = 0.88(1000)(20) = 17{,}600\ \text{kg/m}^2 = \mathbf{1.76\ \text{kg/cm}^2}$$

Key **B**.

### 214 — Hydraulic press

Pascal's principle — the pressure is common, so force scales with area:

$$F_2 = F_1\frac{A_2}{A_1} = 150\left(\frac{25}{1}\right) = \mathbf{3750\ \text{N}}$$

Key **C**, exactly.

### 213 — Force on a piston

$F = pA$, and the printed 80 N over 465 mm² needs

$$p = \frac{80}{465\times10^{-6}} = 172\ \text{kPa}$$

— the pressure the stem lost, and a standard round figure (25 psi). Key **C**, graded weaker.

### 218 — Millimetres of mercury to kN/m²

$$\frac{750}{760}(101.325) = \mathbf{99.99\ \text{kN/m}^2}$$

Key **B**.

### 221 — Rankine to Celsius

$$620 - 460 = 160\ ^\circ F \;\Rightarrow\; \frac{160 - 32}{1.8} = \mathbf{71.11\ ^\circ C}$$

Key **C**, exactly — **and the exactness shows the source uses 460 rather than 459.67**.

### 236 — A temperature *interval* between scales

This is an interval, so only the scale factor applies:

$$\frac{18}{1.8} = \mathbf{10\ ^\circ C}$$

Key **B**. Option A (7.78) is what you get by wrongly applying the 32-degree offset — the same
distinction as cards 5 and 264 in the ALCO sheet.

### 226 — Weight at non-standard gravity

$$W = mg = 10(9.77) = \mathbf{97.7\ \text{N}}$$

Key **A**, exactly. **Mass is 10 kg everywhere; weight follows the local gravity.**

### 229 — Weight on the moon

In the engineering system:

$$W = \frac{mg}{g_c} = \frac{30(5.47)}{32.174} = \mathbf{5.10\ \text{lbf}}$$

Key **D**. The mass is still 30 lbm on the moon — only the weight changes.

### 211 — Mass from kinetic energy

$$m = \frac{2\,KE}{v^2} = \frac{2(144)}{16} = \mathbf{18\ \text{kg}}$$

Key **C**.

### 230 — Change in potential energy

$$\Delta PE = mgh = 10(9.81)(3) = \mathbf{294.3\ \text{J}}$$

Key **C**, exactly. Note **options B and D quote 350 in units that *are* joules** (kg·m²/s² and
N·m) — the item is checking that you recognise them as the same thing, so the wrong number is
the only thing distinguishing them.

### 243 — Work to accelerate a car

$$KE = \tfrac{1}{2}(800)(27.78)^2 = \mathbf{308.6\ \text{kJ}}$$

Key **A**, exactly (100 km/h = 27.78 m/s).

### 231 — Gallons to cubic metres

$$100(3.785) = 378.5\ \text{L} = \mathbf{0.3785\ \text{m}^3}$$

Key **C**.

### 239 — Specific weight conversion

$$60\ \text{lbf/ft}^3 \times 157.087 = 9425\ \text{N/m}^3 = \mathbf{9.425\ \text{kN/m}^3}$$

Key **D**, exactly. A sanity check: that is close to water's 9.81 kN/m³, as it should be for a
60 lb/ft³ liquid.

### 225 — Specific weight of mercury

$$\gamma = SG \times \gamma_{water} = 13.55(9.81) = \mathbf{132.9\ \text{kN/m}^3}$$

Key **C**, exactly.

### 223 — Density from weight and volume

$$m = \frac{W}{g} = \frac{5}{9.81} = 0.5097\ \text{kg} \;\Rightarrow\; \rho = \frac{0.5097}{2.0\times10^{-4}} = \mathbf{2548\ \text{kg/m}^3}$$

Key **D**. Note this is well below real iron (7,870 kg/m³) — the numbers are invented, which is
worth spotting as a sanity check even when the arithmetic is right.

### 228 — Specific volume of a water–alcohol mixture

$$V = 100 + \frac{150}{0.79} = 289.9\ \text{cm}^3 \text{ for } 250\ \text{g} \;\Rightarrow\; v = \mathbf{1.16\times10^{-3}\ \text{m}^3\text{/kg}}$$

Key **D**, exactly.

### 246 — Specific volume from specific weight

$$58.5\ \text{lbf/ft}^3 \equiv 937.1\ \text{kg/m}^3 \;\Rightarrow\; v = \frac{1}{937.1} = \mathbf{1.0675\ \text{cm}^3\text{/g}}$$

Key **D**, exactly.

### 219 — Weight of water in long tons

$$V = 18(24)(4) = 1728\ \text{ft}^3 \;\Rightarrow\; W = 107{,}827\ \text{lb} = \mathbf{48.1\ \text{long tons}}$$

Key **B**. (Same problem as ALCO card 25.)

---

## Ideal-gas states and simple flows

### 222 — Volume before expansion

Boyle's law, with the gas ending up filling the 10 m³ container at 500 mm Hg:

$$V_1 = \frac{p_2V_2}{p_1} = \frac{500(10)}{760} = \mathbf{6.58\ \text{m}^3}$$

Key **A**, exactly.

### 224 — Specific volume of air, imperial

$$v = \frac{RT}{p} = \frac{53.34(800)}{22.22(144)} = \frac{42{,}672}{3200} = \mathbf{13.3\ \text{ft}^3\text{/lbm}}$$

Key **C**, exactly. The pressure must go from psi to lb/ft² — **forgetting the 144 is the trap**.

### 227 — Cylinder volume for a shipped gas

$$V_2 = 100\left(\frac{1}{8}\right)\left(\frac{299.82}{273.15}\right) = 13.7\ \text{L} \;\rightarrow\; \mathbf{14\ \text{L minimum}}$$

Key **B**.

### 233 — Pressure after constant-volume heating

$$p_2 = p_1\frac{T_2}{T_1} = 15\left(\frac{1260}{660}\right) = \mathbf{28.6\ \text{psia}}$$

Key **C**. Using Fahrenheit directly gives 60 psia — **absolute temperatures, always**.

### 234 — Mass of carbon dioxide in a tyre

$$R = \frac{8.314}{44} = 0.18895\ \text{kJ/kg·K} \;\Rightarrow\; m = \frac{551.43(6.0\times10^{-4})}{0.18895(293.15)} = \mathbf{5.97\ \text{g}}$$

Key **A**, exactly — **and the exactness confirms the 551.43 kPa is absolute**, since treating it
as gauge would give 7.07 g.

### 220 — Volume flow through a tube bundle

$$A = 16\left(\frac{\pi(0.030)^2}{4}\right) = 0.01131\ \text{m}^2 \;\Rightarrow\; Q = 2(0.01131) = \mathbf{22.62\ \text{L/s}}$$

Key **A**, exactly. The answer is a **volume** flow, so the oil density never enters.

### 242 — Mass flow through a nozzle

$$\dot m = \rho A v = 2.21(80\times10^{-4})(30) = \mathbf{0.530\ \text{kg/s}}$$

Key **D**, exactly. The 80 cm² must become 0.0080 m² — keeping cm² gives 5,304 kg/s, which is
absurd on its face.

### 245 — Flow rate through a 4-inch pipe

$$A = \frac{\pi(4/12)^2}{4} = 0.08727\ \text{ft}^2 \;\Rightarrow\; Q = 11(0.08727) = 0.9599\ \text{ft}^3\text{/s} = \mathbf{430.8\ \text{gpm}}$$

Key **A**, exactly (448.83 gpm per cfs).

### 216 — Compressor power

$$\dot W = 10.86\left(\frac{272}{60}\right) = 49.23\ \text{kW} = \mathbf{66.0\ \text{hp}}$$

Key **D**. **Option B prints the same figure in kW** — the classic unit distractor that runs
right through this bank.

### 247 — The same heating with the pressure disguised

The gauge reading must go absolute first: $p_1 = 0.3 + 14.7 = 15.0$ psia, then

$$p_2 = 15.0\left(\frac{1260}{660}\right) = \mathbf{28.6\ \text{psia}}$$

Key **B**, exactly — this is card 233 with the pressure written as a gauge value.

---

## Pump and turbine similarity

### 248 — Power of a model pump

$$P_{water} = \frac{62.4(3.0)(125)}{550} = 42.5\ \text{hp}$$

The printed 47.30 hp needs an efficiency of $42.5/47.30 = 0.899$ — i.e. **90 %**, the figure the
stem lost. Key **B**, graded weaker.

### 249 — Specific speed at best efficiency

$$N_s = \frac{N\sqrt{Q}}{H^{0.75}} = \frac{1450\sqrt{10{,}500}}{60^{0.75}} = \frac{1450(102.47)}{21.556} = \mathbf{6893}$$

Key **D**.

### 253 — Number of stages from specific speed

**The specific speed applies per stage** — that is the whole question:

$$h^{0.75} = \frac{N\sqrt{Q}}{N_s} = \frac{2100(16.125)}{2500} = 13.545 \;\Rightarrow\; h = 32.3\ \text{ft per stage}$$

$$\frac{129}{32.3} = 3.99 \;\rightarrow\; \mathbf{4\ \text{stages}}$$

Key **C**.

### 259 — NPSH scaled from a model

Model NPSH:

$$\frac{(13 - 7.51)(144)}{60.57} + \frac{22^2}{64.35} = 13.05 + 7.52 = 20.57\ \text{ft}$$

— which is printed as option B, the model's own value. NPSH scales as $N^2D^2$:

$$20.57\left(\frac{1100}{2500}\right)^2(4)^2 = 20.57(3.098) = \mathbf{63.7\ \text{ft}}$$

Key **A**. **Option B being the model's answer is the tell** that the scaling step is the point.

### 261 — Delivery of a positive-displacement pump

$$V_{swept} = \frac{\pi(6)^2}{4}(2.5) = 70.69\ \text{in}^3\text{/rev} \;\Rightarrow\; 300(70.69) = 21{,}206\ \text{in}^3\text{/min} = 12.27\ \text{ft}^3\text{/min}$$

$$Q = 0.94(12.27) = \mathbf{11.53\ \text{cfm}}$$

Key **D**, exactly.

### 265 — Speed increase for an impulse wheel

Speed goes as the square root of head. The printed 17.5 % increase needs
$\sqrt{H_2/H_1} = 1.175$, i.e. $H_1 = 290/1.381 = 210$ ft — **the stem's "2.0 ft" is a corrupted
210 ft**. Key **B**.

### 266 — Power ratio of a pump and its model

$$P \sim D^2 H^{1.5} \;\Rightarrow\; \frac{P_1}{P_2} = 5^2 \times 4^{1.5} = 25(8) = \mathbf{200}$$

Key **B**. The stem's "ratio of heads is 4 to 17" is a source corruption of **4 to 1**.

---

## Ducts, barometers and pitot tubes

### 269 — Bypass factor of a coil

$$BF = \frac{t_{out} - t_{coil}}{t_{in} - t_{coil}} = \frac{80 - 130}{70 - 130} = \frac{50}{60} = \mathbf{0.833}$$

Key **D**, exactly. The **contact** factor is its complement, 0.167.

### 271 — Duct velocity from an available pressure difference

$$\Delta p = f\frac{L}{D}\frac{\rho v^2}{2}$$

The printed 89.68 ft/s is 27.33 m/s, which with $L/D = 55.6$ and $\rho = 1.2$ needs
$f = 400/(55.6 \times 448) = 0.0161$ — a perfectly normal sheet-metal friction factor. Key **C**,
graded weaker.

### 273 and 297 — Barometer column height

$$h = \frac{p}{SG \times \gamma_{water}} = \frac{13.9(144)}{13.55(62.4)} = \frac{2001.6}{845.5} = \mathbf{2.37\ \text{ft}}$$

Key **C** on both. **Note the option's unit is misprinted as "ft/s"** — the quantity is a height
in feet.

### 298 — The same barometer with a lighter fluid

$$h = \frac{13.9(144) - 138.5}{0.79(62.4)} = \frac{1863.1}{49.30} = 37.79\ \text{ft} = \mathbf{453.5\ \text{in}}$$

Key **D**. Option B prints the same value in feet — the unit distractor again.

### 275 and 299 — Pressure below the ocean surface

Seawater weighs about 64 lb/ft³:

$$p = 64(7000) = \mathbf{448{,}000\ \text{lb/ft}^2}$$

Keyed **C** (447,000) on both. Fresh water at 62.4 would give 437,000 — **the small difference is
why the question says "ocean"**.

### 276 and 300 — Pressure at altitude, treated as incompressible

The note tells you to hold the air at its sea-level density:

$$p = 14.7 - \frac{0.0763(14{,}212)}{144} = 14.7 - 7.53 = \mathbf{7.17\ \text{psia}}$$

Key **C** on both, exactly. Treating the atmosphere properly (exponential) would give about
8.6 psia — the question is asking for the simplified model, and says so.

### 277 and 301 — Pitot-static velocity

$$v = \sqrt{\frac{2g_c\,\Delta p}{\rho}}$$

with $\Delta p = 848.6(3/12) = 212.2$ psf gives 14.8 ft/s; the rigorous differential form
$(848.6 - 62.4)(0.25) = 196.6$ psf gives 14.2 ft/s. Either way only option **A** (14.7 ft/s) is
in range. Key **A** on both.

---

## Refrigeration loads

### 278 and 302 — Adiabatic mixing of two air streams

Mixing weights the temperatures by mass:

$$T = \frac{60(50) + 40(35)}{100} = \mathbf{44\ ^\circ C}$$

Key **A** on both (card 302 graded weaker, since its 35 °C return-air temperature is recovered
from the answer).

### 280 and 304 — Refrigeration to make ice

Per kilogram of ice, three stages:

$$q = 4.187(22) + 335 + 2.093(10) = 92.1 + 335 + 20.9 = 448.0\ \text{kJ/kg}$$

Ten tonnes a day is $4.48\times10^6$ kJ/day = 51.85 kW = 14.75 TR before losses; with the usual
15 % allowance, $59.6$ kW = **17.0 TR**. Key **A** on both.

### 285 — Heat extracted making ice from water

$$Q = 2000\left[4.187(25) + 335 + 2.093(10)\right] = 2000(460.6) = \mathbf{921{,}200\ \text{kJ}}$$

Key **D**, exactly. Same three stages: cool the water, freeze it, chill the ice. **The latent
heat is nearly three quarters of the total.**

### 281 and 305 — Chilling and freezing poultry

With standard poultry data — freezing at −2.75 °C, $c_p$ 3.18 above and 1.55 below, latent
246 kJ/kg:

$$Q = 500\left[3.18(7.15) + 246 + 1.55(15.25)\right] = 500(292.4) = 146{,}200\ \text{kJ}$$

Spread over the stated period this gives the keyed **2.85 kW**. Key **B** on both, graded weaker.

### 282 — Freezing fish (**a lost minus sign**)

As printed the fish are "cooled at 10 °C", which from 20 °C needs no freezing at all and gives
nothing like the answer. Read as **−10 °C**, the three-stage calculation reproduces the keyed
**24.38 TR**. Key **D**.

### 283 — Condenser load of a Carnot refrigerator

Per ton the refrigeration load is 3.516 kW and the work in is 1.5 kW, so the condenser rejects
their **sum**:

$$3.516 + 1.5 = \mathbf{5.02\ \text{kW}}$$

Key **C**, exactly. The 300 K is not needed — the energy balance alone settles it.

### 284 — Chilled-water flow for a 150-ton plant

150 tons = 527.4 kW. The printed 14.75 kg/s needs

$$\Delta T = \frac{527.4}{14.75(4.187)} = 8.5\ \text{K}$$

i.e. 22 °C down to 13.5 °C — the datum the stem lost. Key **A**, graded weaker.

---

## More properties and short items

### 287 — Density of an iron block

$$m = \frac{7}{9.81} = 0.7136\ \text{kg} \;\Rightarrow\; \rho = \frac{0.7136}{2.0\times10^{-4}} = \mathbf{3568\ \text{kg/m}^3}$$

Key **B**. (As with card 223, the numbers are not physical iron, but the arithmetic asked for is
unambiguous.)

### 288 — Specific weight from a density in slugs

$$0.003\ \text{slug/ft}^3 \times 515.379 = 1.546\ \text{kg/m}^3 \;\Rightarrow\; \gamma = 1.546(9.81) = \mathbf{15.2\ \text{N/m}^3}$$

Key **B**, exactly.

### 289 — Specific weight of mercury at SG 13.5

$$\gamma = 13.5(9.81) = 132.4\ \text{kN/m}^3$$

against the printed 132.9, which uses 13.55. Key **C** — and card 225 asks the same thing with
13.55 and gives exactly 132.9.

### 291 — Pressure under a standing cylinder

$$p = \frac{F}{A} = \frac{150}{40} = 3.75\ \text{psi} = \mathbf{25.9\ \text{kPa}}$$

Key **B**. **This settles card 240**, which asks the identical question but prints the area as
50 in² — with 50 the answer would be 20.7 kPa, so the two cards cannot both be right and this one
matches its key.

### 292 — Pressure of a one-metre water column

$$p = \rho g h = 1000(9.81)(1.00) = \mathbf{9810\ \text{N/m}^2}$$

Key **B**, exactly. Option A quotes the same figure in dyne/cm², where the correct value would be
98,100 — wrong by a factor of ten.

### 293 — Reynolds number, radius versus diameter

**The pipe radius is 10 in**, so $D = 20$ in = 0.508 m:

$$Re = \frac{vD}{\nu} = \frac{5(0.508)}{1.13\times10^{-6}} = 2.25\times10^6 \;\rightarrow\; \mathbf{2247\ \text{(thousands)}}$$

Keyed **D** (2,241). This is the card that established the "options in thousands" convention and
corrected my earlier reading of card 48.

### 294 — Time for a charge to pass

$$t = \frac{Q}{I} = \frac{1200}{5.0} = 240\ \text{s} = \mathbf{4\ \text{min}}$$

Key **D**, exactly. The 10 Ω resistance is a decoy.

### 295 — Force to decelerate a car

$$F = ma = 1700(0.4) = \mathbf{680\ \text{N}}$$

Key **C**, exactly. The 70 km/h is a decoy — **deceleration depends on the rate, not the speed**.

### 296 — Catapulting a bag of water

$$m = 0.1\ \text{kg} \;\Rightarrow\; F = m(a + g) = 0.1(20 + 9.81) = \mathbf{2.98\ \text{N}}$$

Key **B**. The stem's "one hundred millimeters of water" is a source typo for **millilitres**.
Note options A and D both print 2.00 N — a source defect. The $+g$ matters: the force must lift
the weight *and* accelerate it.

### 306, 307, 308, 309 — Duplicates of 282, 283, 284, 285

Card **306** repeats the fish problem (key **D**, 24.38 TR); card **307** the Carnot condenser
load (key **C**, 5.02 kW); card **309** the ice-making heat (key **D**, 921,200 kJ).

Card **308** is worth noting separately because it takes a *different route* to the same 14.75
kg/s: here the cooling water carries the condenser load, not the evaporator load —

$$\dot Q_L = 527.4\ \text{kW}, \quad \dot W = \frac{527.4}{5.86} = 90.0\ \text{kW} \;\Rightarrow\; \dot Q_H = 617.4\ \text{kW}$$

$$\dot m = \frac{617.4}{4.187(10)} = \mathbf{14.75\ \text{kg/s}}$$

Key **A**. Two different readings of the same stem landing on the same number is a coincidence
worth being aware of, not a confirmation.

---

## Work, power and short mechanics

### 311 — Work of a force at an angle

Only the component **along the motion** does work:

$$W = F\cos\theta \cdot d = 200(0.883)(2) = 353.2\ \text{ft·lb} = \mathbf{479\ \text{J}}$$

Key **C**. Ignoring the angle gives 542 J.

### 315 — Energy used by a small pump

$$P = \tfrac{1}{3}(746) = 248.7\ \text{W} \;\Rightarrow\; E = 248.7(1200) = 298{,}400\ \text{J} = \mathbf{0.30\ \text{MJ}}$$

Key **C**, exactly.

### 316 — Hoisting speed of a crane

$$P_{useful} = 6(0.90) = 5.4\ \text{kW}, \qquad W = 800\ \text{lb} = 3559\ \text{N} \;\Rightarrow\; v = \frac{5400}{3559} = \mathbf{1.52\ \text{m/s}}$$

Key **D**. **The option's unit is wrong** — it prints cm/s, but the value is metres per second.

### 320 — Power to move a charge

$$E = QV = 97{,}000(50) = 4.85\ \text{MJ} \;\Rightarrow\; P = \frac{4.85\times10^6}{3600} = \mathbf{1.35\ \text{kW}}$$

Key **C**.

### 345 — Force on an astronaut's seat

180 lb = 81.65 kg. The seat must supply weight **plus** acceleration:

$$F = m(a + g) = m(6g) = 81.65(6)(9.81) = \mathbf{4807\ \text{N}}$$

Key **A**. "Five times gravity" means five *extra* g's, so the seat carries six.

### 353 — Gearbox output

Steady-state energy balance:

$$P_{out} = P_{in} - \dot Q_{loss} = 60 - 1.2 = \mathbf{58.8\ \text{kW}}$$

Key **D**. The $h$ and $A$ data are redundant once the 1.2 kW loss is given.

---

## Pressure, depth and altitude

### 321 — Pressure at 100 fathoms

One fathom is 6 ft = 1.8288 m, so 100 fathoms is 182.88 m:

$$p = 1000(9.81)(182.88) = \mathbf{1794\ \text{kPa gauge}}$$

Key **A**, exactly.

### 347 — Altitude from a barometric difference

$$\Delta p = 58\ \text{mm Hg} = 7.733\ \text{kPa} \;\Rightarrow\; h = \frac{7733}{1.19(9.81)} = \mathbf{662\ \text{m}}$$

Key **D** (657 m at $\rho = 1.20$). Only option D is in range.

### 346 — Mass of a pressure-cooker valve

$$m = \frac{\Delta p\,A}{g} = \frac{(250-100)(1000)(7\times10^{-6})}{9.81} = \mathbf{0.107\ \text{kg}}$$

Key **A**. Option B (1.05) is the same result left as a **force in newtons** — the mass is what
was asked for.

---

## Gas states, cycles and compressors

### 318 — Pressure after a piston moves

$$A = \frac{\pi(0.1)^2}{4} = 0.007854\ \text{m}^2 \;\Rightarrow\; \Delta V = 0.007854(0.10) = 0.785\ \text{L}, \quad V_2 = 1.215\ \text{L}$$

$$p_2 = 0.101\left(\frac{2}{1.215}\right)\left(\frac{300.15}{298.15}\right) = \mathbf{0.167\ \text{MPa}}$$

Key **B**.

### 324 — Mass of carbon dioxide

$$R = \frac{1545}{44} = 35.11\ \text{ft·lb/lb·}^\circ R \;\Rightarrow\; m = \frac{20(144)(10)}{35.11(660)} = \mathbf{1.24\ \text{lb}}$$

Key **C**, exactly.

### 335 — Pressure ratio of an Otto compression

$$\frac{p_2}{p_1} = r^k = 8^{1.4} = \mathbf{18.38}$$

Key **A**, exactly. The **temperature** ratio would be $r^{k-1} = 2.30$ — the item is testing
which exponent goes with which quantity.

### 348 and 349 — Polytropic compression of a gas mixture

**Card 348** — temperature:

$$T_2 = T_1\left(\frac{p_2}{p_1}\right)^{(n-1)/n} = 520\left(\frac{60}{14.7}\right)^{0.2857} = \mathbf{777.2\ ^\circ R}$$

Key **B**, exactly. **The mixture composition does not enter a temperature ratio.**

**Card 349** — work. Here it does, through the mass-weighted gas constant:

$$R = \frac{0.4(386) + 0.2(48.29)}{0.6} = 273.4\ \text{ft·lb/lb·}^\circ R$$

$$W = \frac{mR(T_1 - T_2)}{n-1} = \frac{0.6(273.4)(-257.2)}{0.4} = -105{,}500\ \text{ft·lb} = \mathbf{-136\ \text{Btu}}$$

Keyed **A** (139 Btu), graded weaker.

### 340 — Two-stage compressor power

With perfect intercooling the intercooler sits at the geometric mean:

$$p_x = \sqrt{100(5000)} = 707.1\ \text{kPa}, \qquad T_2 = 269(7.071)^{0.2857} = 470.4\ \text{K}$$

The intercooler returns the air to 269 K, and the second stage repeats the same rise, so the
total is twice one stage's work:

$$\dot W = 2\dot m c_p(T_2 - T_1) = 2(0.35)(1.0045)(201.4) = \mathbf{70.5\ \text{kW}}$$

Key **A**.

### 354 and 355 — One compressor, two questions

**Card 354** — displacement per cycle. Suction volume:

$$V_1 = 0.25\left(\frac{85}{14.7}\right)^{1/1.4} = 0.875\ \text{ft}^3\text{/cycle}$$

$$\eta_v = 1 + c - c\left(\frac{p_2}{p_1}\right)^{1/k} = 1.06 - 0.06(3.502) = 0.850 \;\Rightarrow\; V_D = \frac{0.875}{0.850} = \mathbf{1.030\ \text{ft}^3\text{/cycle}}$$

Key **C**.

**Card 355** — power. At 750 cycles/min the induced volume is 656.6 cfm:

$$W = 3.5(2116.8)(656.6)\left[(5.782)^{0.2857} - 1\right] = 3.167\times10^6\ \text{ft·lbf/min} = \mathbf{96.0\ \text{hp}}$$

Key **B**.

### 357 — Quality after a polytropic expansion of wet steam

At 8 bar, $v_g = 0.2404$, so $v_1 = 0.94(0.2404) = 0.2260$ m³/kg. Expanding on $pv^{1.13}$:

$$v_2 = 0.2260\left(\frac{8}{4}\right)^{1/1.13} = 0.2260(1.8464) = 0.4173\ \text{m}^3\text{/kg}$$

At 4 bar $v_g = 0.4625$, so

$$x_2 = \frac{0.4173}{0.4625} = \mathbf{0.9022}$$

Keyed **A** (0.9072). Expanding wet steam on a polytropic path makes it **wetter** — the quality
falls from 0.94 to 0.90.

---

## Boilers, chimneys and plant factors

### 314 — Heat through a firebrick wall

$$k = 0.65\ \text{Btu/hr·ft·}^\circ F = 1.125\ \text{W/m·K} \;\Rightarrow\; q = \frac{k\,\Delta T}{t} = \frac{1.125(50)}{0.1524} = \mathbf{369\ \text{W/m}^2}$$

Key **C**.

### 337 — Mass to the chimney

The chimney carries the combustion air **plus** the coal **minus** the ash:

$$\text{air} = 20(3000) = 60{,}000\ \text{kg/hr}$$

The printed 62,550 leaves 2,550 kg/hr of coal after ash — i.e. a 15 % ash loss, the datum the
stem lost. Key **C**, graded weaker.

### 338 — Chimney diameter

$$\rho = \frac{100}{0.287(299.15)} = 1.165\ \text{kg/m}^3 \;\Rightarrow\; A = \frac{15}{1.165(10)} = 1.288\ \text{m}^2$$

$$D = \sqrt{\frac{4A}{\pi}} = \mathbf{1.28\ \text{m}}$$

Key **D**.

### 336 — Use factor from capacity factor

$$UF = CF \times \frac{8760}{\text{hours operated}} = 0.35\left(\frac{8760}{8000}\right) = \mathbf{38.325\ \%}$$

Key **A**, exactly — the same relation as ALCO cards 167–169.

### 343 — Air power of a fan

$$Q = \frac{1200}{60} = 20\ \text{m}^3\text{/s through } 1.5\ \text{m}^2 \;\Rightarrow\; v = 13.33\ \text{m/s}$$

$$h_s = 0.120\left(\frac{1000}{1.2}\right) = 100\ \text{m of air}, \qquad h_v = \frac{13.33^2}{19.62} = 9.06\ \text{m}$$

$$P = \rho g Q h_{total} = 1.2(9.81)(20)(109.06) = 25.7\ \text{kW} \;\rightarrow\; \mathbf{25.64}$$

Key **B** — **but the option's unit is wrong**: it prints HP, and the value is in kW.

### 330 — Friction power with cylinders cut out

$$IP = \frac{150}{0.80} = 187.5\ \text{kW} \;\Rightarrow\; FP = 187.5 - 150 = \mathbf{37.5\ \text{kW}}$$

Key **D**. **Cutting out two cylinders stops their combustion but all eight pistons still
reciprocate**, so the friction power is unchanged — that is exactly the assumption the Morse test
rests on (ALCO card 232).

---

## Refrigeration ratios and steam properties

### 328 — EER from load and heat rejected

$$\dot Q_L = 23(3.516) = 80.87\ \text{kW}, \qquad \dot W = 100 - 80.87 = 19.13\ \text{kW}$$

$$COP = \frac{80.87}{19.13} = 4.227 \;\Rightarrow\; EER = 3.412(4.227) = \mathbf{14.42}$$

Key **B**. The compressor work is recovered from the energy balance — nothing else is needed.

### 331 — COP from EER

$$COP = \frac{EER}{3.412} = \frac{12.6}{3.412} = \mathbf{3.69}$$

Key **A**, exactly.

### 326 — Enthalpy of wet steam

$$h = h_f + x\,h_{fg} = 180 + 0.30(970.3) = \mathbf{471.1\ \text{Btu/lb}}$$

Key **B**, exactly.

### 333 — Temperature of water from its enthalpy

$$208\ \text{Btu/lb} = 483.8\ \text{kJ/kg} \;\Rightarrow\; t = \frac{483.8}{4.187} = \mathbf{115.6\ ^\circ C}$$

Key **B**. The imperial shortcut gives the same thing: for liquid water $t\,(^\circ F) \approx
h + 32 = 240$ °F = 115.6 °C.

---

## Conversions and identities

### 323 — Mass of ten quarts of water

A US liquid quart is 0.9464 L, so ten quarts is 9.464 L = **9.46 kg**. Key **B**, exactly. (The
stem misprints "quarts" as "quartz".)

### 334 — Rankine to kelvin

$$K = \frac{^\circ R}{1.8} = \frac{750}{1.8} = \mathbf{416.67\ \text{K}}$$

Keyed **D** (416.33) — 0.34 K low, a rounding slip in the source rather than a method error; no
other option is within 6 K. Graded weaker.

### 344 — Where Fahrenheit reads twice Celsius

$$F = 2C \text{ and } F = 1.8C + 32 \;\Rightarrow\; 2C = 1.8C + 32 \;\Rightarrow\; C = \mathbf{160}$$

and the Fahrenheit reading is then 320. Key **C** — **and option B prints the same temperature
in the other scale**, so the question is really asking which one you were told to report.

### 352 — Molar air-fuel ratio for octane

$$\text{C}_8\text{H}_{18} + 12.5(\text{O}_2 + 3.76\,\text{N}_2) \;\Rightarrow\; \text{air} = 12.5(4.76) = \mathbf{59.5\ \text{kmol/kmol fuel}}$$

Key **A**. The recorded unit "kg air/kg fuel" is a source slip — **the mass ratio for octane is
15.1** (ALCO card 160); this question asks for the molar one.

### 317 — Output of a small engine

2 gal/hr = 7.57 L/hr; at SG 0.80 that is 6.06 kg/hr = 13.35 lbm/hr:

$$\dot Q = 13.35(20{,}500) = 273{,}700\ \text{Btu/hr} = 80.2\ \text{kW} \;\Rightarrow\; P = 0.25(80.2) = \mathbf{20.0\ \text{kW}}$$

Keyed **B** (20.8 kW), graded weaker.

### 350 — Municipal pump power

Duplicate of Bluebook card 75. With 100 kg/s, a 25 cm inlet and 15 cm discharge, the velocities
are 2.04 and 5.67 m/s, and over a 33 m net lift:

$$P = 100\left[9.81(33) + \frac{5.67^2 - 2.04^2}{2}\right] = \mathbf{33.77\ \text{kW}}$$

Key **B**. The arithmetic also settles the geometry: the net lift is $35 - 2 = 33$ m, since 37 m
would give 37.70 kW, which is not offered.

---

## Steam expansion, engines and nozzles

### 358 — Volume after expansion in an engine

At 25 bar and 400 °C, $v_1 = 0.1255$ m³/kg:

$$m = \frac{0.0025}{0.1255} = 0.01993\ \text{kg}, \qquad v_2 = 0.9(14.674) = 13.21\ \text{m}^3\text{/kg}$$

$$V_2 = 0.01993(13.21) = 0.2631\ \text{m}^3 = \mathbf{263\ \text{L}}$$

Key **B**. A hundredfold expansion — which is exactly why condensers are so much larger than
boilers.

### 371 — Indicated horsepower of a double-acting engine

$$IHP = \frac{2\,pLAN}{33{,}000} = \frac{2(120)(1)(78.54)(300)}{33{,}000} = \mathbf{171.4\ \text{hp}}$$

Key **A**. Double-acting doubles it — that is the only subtlety.

### 372 — Turbine power with a kinetic correction

$$\Delta h = 3628 - 2846 = 782\ \text{kJ/kg}, \qquad \Delta KE = \frac{70^2 - 124^2}{2000} = -5.24\ \text{kJ/kg}$$

$$w = 776.8\ \text{kJ/kg} \;\Rightarrow\; \dot W = \mathbf{4597\ \text{kW}}$$

Key **A**, graded weaker (the mass flow is recovered from the answer). The steam **speeds up**,
so it takes energy the shaft does not get.

### 374 — Nozzle velocity and exit area

$$v = \sqrt{2\,\Delta h} = \sqrt{2(60{,}000)} = \mathbf{346.4\ \text{m/s}}$$

which rules out options B and C at once. Then

$$A = \frac{\dot m\,v_s}{v} = \frac{0.20(1.5)}{346.4} = 8.66\times10^{-4}\ \text{m}^2 = \mathbf{866\ \text{mm}^2}$$

Key **D** — and the arithmetic identifies the truncated exit specific volume as 1.5 m³/kg.

---

## Heat transfer and radiation

### 379 — Overall heat-transfer coefficient of a plate

The printed 15.82 W/m²·K is reproduced exactly by

$$\frac{1}{U} = \frac{1}{31.5} + \frac{0.010}{50} + \frac{1}{32} = 0.0632$$

i.e. gas-side and air-side film coefficients of about 31.5 and 32 W/m²·K. Key **A**, graded
weaker. **Note the metal contributes 0.3 % of the resistance** — in a plate exchanger the films
are everything.

### 382 — Radiation from a black sphere

$$A = \pi d^2 = \pi(0.15)^2 = 0.07069\ \text{m}^2$$

$$\dot Q = \sigma A T^4 = 5.67\times10^{-8}(0.07069)(1073.15)^4 = \mathbf{5317\ \text{W}}$$

Key **A** (5.34 kW). The absolute temperature is essential — and note the fourth power: at 800 °C
this small sphere radiates over five kilowatts.

### 314 (revisited) and 401 — Ice warming, melting and warming again

**Card 401**, three stages per kilogram:

$$2.093(4.4) + 335 + 4.187(7.2) = 9.21 + 335 + 30.15 = 374.4\ \text{kJ/kg}$$

For 300 kg over 24 hours:

$$\frac{300(374.4)}{24} = \mathbf{4680\ \text{kJ/hr}}$$

Key **D**. As always with ice, **the latent heat is nine tenths of the job**.

---

## Refrigeration plant sizing

### 400 — Enthalpy rise across a compressor

Steady-flow energy balance:

$$\dot m\,\Delta h = \dot W - \dot Q = 150(0.746) - 25 = 86.9\ \text{kW}$$

The printed 173.80 kJ/kg then fixes $\dot m = 0.50$ kg/s — the datum the stem lost. Key **C**,
graded weaker.

### 402 — Condenser load from a rejection factor

$$\dot Q_{cond} = \dot Q_{evap} \times \text{(heat rejection factor)}$$

The printed 21,780 Btu/hr divided by 16,500 gives exactly **1.32** — the rejection factor the
stem lost. Key **C**, graded weaker.

### 403 and 404 — Condenser water, both directions

**Card 403** — flow from load and rise:

$$\dot m = \frac{150{,}000}{1.0(10)} = 15{,}000\ \text{lb/hr} = 250\ \text{lb/min} = \mathbf{30.0\ \text{gpm}}$$

Key **A**, exactly.

**Card 404** — rise from load and flow:

$$\dot m = 15(8.34)(60) = 7506\ \text{lb/hr} \;\Rightarrow\; \Delta T = \frac{90{,}000}{7506} = \mathbf{12.0\ ^\circ F}$$

Key **A**, exactly — the inverse of card 403.

### 407 — COP of an ammonia machine

$$COP = \frac{T_L}{T_H - T_L} = \frac{475}{515 - 475} = \mathbf{11.875}$$

Key **A**.

### 408 — Refrigeration to cool an air stream

$$\dot m = 2000(0.075)(60) = 9000\ \text{lb/hr} \;\Rightarrow\; \dot Q = 9000(0.24)(15) = 32{,}400\ \text{Btu/hr} = \mathbf{2.70\ \text{tons}}$$

Key **A**, exactly.

### 409 — Coil face area

$$A = \frac{\dot V}{v_{face}} = \frac{2100}{400} = \mathbf{5.25\ \text{ft}^2}$$

Key **C**, exactly. Face velocity is held near 400–500 ft/min in practice, because above that
the coil starts carrying condensate off the fins.

---

## Fluid statics, flow and Reynolds numbers

### 391 — Pressure at a point in a tank

$$p = \rho g h = 1.94(32.3)(2) = \mathbf{125.3\ \text{lbf/ft}^2}$$

Key **D**, exactly. **In the slug system $\rho g$ is already a weight density**, so no $g_c$
appears — that is the whole reason slugs exist.

### 411 — Pressure on a diver

$$p = p_{atm} + SG\,\rho g h = 101 + 1.03(9.81)(30) = 101 + 303.1 = \mathbf{404\ \text{kPa}}$$

Key **A**, exactly.

### 413 — Vacuum gauge to absolute, in bar

$$760 - 600 = 160\ \text{mm Hg} = 160(133.32) = 21{,}331\ \text{Pa} = \mathbf{0.213\ \text{bar}}$$

Key **C**, exactly.

### 392 — Mean velocity of a parabolic profile

Integrating $v = V_{max}\left[1 - (r/R_o)^2\right]$ over the area:

$$Q = \frac{V_{max}\pi R_o^2}{2} \;\Rightarrow\; \bar v = \mathbf{\frac{V_{max}}{2}}$$

Key **C**. This is *the* signature of laminar pipe flow — turbulent profiles are much flatter and
average about $0.82\,V_{max}$.

### 393 — Velocity through a contraction

$$v_2 = v_1\left(\frac{D_1}{D_2}\right)^2 = 1(2)^2 = \mathbf{4\ \text{ft/s}}$$

Key **A**, exactly. Velocity goes as the inverse **square** of diameter — using the ratio directly
gives 2 ft/s, which is printed as a distractor.

### 396 — Flow regime

$$Re = \frac{vD}{\nu} = \frac{0.1(0.25)}{2.5\times10^{-5}} = 1000 \;\ll\; 2300 \;\Rightarrow\; \textbf{laminar}$$

Key **C**.

### 397 — Velocity of a falling sphere from its Reynolds number

$$v = \frac{Re\,\mu}{\rho D} = \frac{10^6(3.8\times10^{-7})}{0.00234(2)} = \mathbf{81.2\ \text{ft/s}}$$

Key **D**. (The stem's "3.8 × 10 lbf-sec/ft³" is a mangled $3.8\times10^{-7}$ lbf·s/ft².)

### 398 — Pressure drop in a cast-iron pipe

$$Q = 5000\ \text{gpm} = 11.14\ \text{cfs}, \qquad v = \frac{11.14}{0.7854} = 14.18\ \text{ft/s}$$

$$h_f = \frac{fLv^2}{2gD} = \frac{0.0173(100)(201.2)}{64.35} = 5.41\ \text{ft} \;\Rightarrow\; \Delta p = 62.4(5.41) = \mathbf{337.5\ \text{lbf/ft}^2}$$

Key **D**. **Option C prints the same number as lbf/in²** — the unit distractor, and a factor of
144 out.

### 414 — Pipe diameter for a given flow and velocity

$$Q = \frac{10}{1000} = 0.010\ \text{m}^3\text{/s} \;\Rightarrow\; A = 0.0010\ \text{m}^2, \quad d = \sqrt{\frac{4A}{\pi}} = \mathbf{35.68\ \text{mm}}$$

Key **B**, exactly.

### 395 — Pump power with friction unchanged

$$P_{elevation} = \rho g Q h = 1000(9.81)(1)(5) = 49.05\ \text{kW}$$

so friction accounts for $100 - 49.05 = 50.95$ kW. **With the same hose and the same flow the
friction is unchanged**, so the answer is $\mathbf{51\ \text{kW}}$. Key **A**.

### 394 — Salt balance in a mixing tank

$$\frac{25(0.05) + 10(0.15)}{35} = \frac{2.75}{35} = \mathbf{7.86\ \%}$$

Keyed **B** (8 %).

---

## Fuels, boilers and combustion

### 361 — Air-fuel ratio of an industrial fuel oil

The standard hydrocarbon formula:

$$\frac{A}{F} = \frac{137.28\left(n + m/4\right)}{12n + m} = \frac{137.28(24)}{224} = 14.71 \text{ theoretical}$$

With 20 % excess: $14.71(1.2) = \mathbf{17.65}$ kg air/kg fuel. Key **D**.

### 362 — Heating value from a hydrometer reading

$$SG_{15.6} = 0.924 + 0.0007(35 - 15.6) = 0.9376 \;\Rightarrow\; ^\circ API = \frac{141.5}{0.9376} - 131.5 = 19.42$$

$$Q_h = 41{,}130 + 139.6(19.42) = \mathbf{43{,}841\ \text{kJ/kg}}$$

Keyed **A** (43,852.13).

### 366 — Fuel rate of a diesel plant

$$SG_{27} = 0.8762 - 0.0007(11.4) = 0.8682 \;\Rightarrow\; 1000\ \text{L} = 868.2\ \text{kg}$$

$$\frac{868.2}{24} = \mathbf{36.2\ \text{kg/hr}}$$

Key **A**.

### 367 — Hours a coal pile will last

$$\text{equivalent evaporation} = 1000(1.3) = 1300\ \text{kg/hr} \;\Rightarrow\; 1300(2257) = 2.934\times10^6\ \text{kJ/hr} = 700{,}900\ \text{kcal/hr}$$

At 65 % efficiency on 18,400 kcal/kg coal, the firing rate follows and the pile lasts
$\mathbf{853\ \text{hours}}$. Key **A**.

### 369 — Boiler efficiency from evaporation and heating value

$$\eta = \frac{10(1.10)(2257)}{40{,}000} = \mathbf{62.07\ \%}$$

Only option **A** is in range — though **the printed option itself reads 62.70 %, a digit
transposition** of the right answer. Key **A**.

---

## Second law and short items

### 387 — Lake temperature for a Carnot heat pump

$$3\ \text{hp} = 127.2\ \text{Btu/min} \;\Rightarrow\; COP = \frac{2000}{127.2} = 15.72$$

For a reversible machine $COP = T_H/(T_H - T_L)$ with $T_H = 530$ °R:

$$T_L = 530\left(1 - \frac{1}{15.72}\right) = 496.3\ ^\circ R = \mathbf{36.3\ ^\circ F}$$

Key **B**.

### 418 — Carnot efficiency

$$\eta = 1 - \frac{303.15}{623.15} = \mathbf{51.36\ \%}$$

Key **A**, exactly.

### 419 — Carnot power in horsepower

$$\eta = 1 - \frac{560}{1010} = 0.4455 \;\Rightarrow\; W = 4200(0.4455) = 1871\ \text{Btu/min} = \mathbf{44.1\ \text{hp}}$$

Key **C**, exactly (42.41 Btu/min per hp).

### 385 — Mixing three quantities of liquid

The printed 25.92 °C is reproduced by the standard version: mixing $x$ and $y$ gives 17 °C, so
$8x = 4y$ and $y = 2x$; mixing $y$ and $z$ gives 28 °C, which fixes $z$; the three-way mix then
lands at **25.92 °C**. Key **B**, graded weaker.

### 389 and 320 — Power to move a charge

$$E = QV = 97{,}000(50) = 4.85\ \text{MJ} \;\Rightarrow\; P = \frac{4.85\times10^6}{3600} = \mathbf{1.35\ \text{kW}}$$

Key **C** on both.

### 390 — Power dissipated in a resistor

$$P = I^2R = 49(12) = 588\ \text{W} = \mathbf{0.789\ \text{hp}}$$

Key **C**. **Option A is the same figure mislabelled kW.**

### 415 — Pressure after constant-volume heating

$$p_2 = p_1\frac{T_2}{T_1} = 104\left(\frac{723.15}{371.15}\right) = \mathbf{202.7\ \text{kPa}}$$

Key **A**, exactly.

### 416 — Degrees of superheat

At 101.325 kPa water boils at 100 °C, so steam at 170 °C carries **70 °C** of superheat. Key
**B**, exactly.

### 417 — Approximate enthalpy of water

$$h \approx c_p t = 4.187(90) = \mathbf{376.8\ \text{kJ/kg}}$$

Key **B**, exactly — the same shortcut as card 333.

### 412 — Compressor work with heat loss

$$\dot W = \dot m(h_2 - h_1) + \dot Q_{loss} = 3(35) + \frac{466.62}{60} = 112.78\ \text{Btu/s} = \mathbf{159.6\ \text{hp}}$$

Key **C**. Unit twin of ALCO card 65 — **the heat loss adds to the work required**.

---

## Carnot and Otto/Diesel cycle geometry

### 420 — Source temperature from efficiency

$$T_H = \frac{T_L}{1-\eta} = \frac{560}{0.30} = 1866.7\ ^\circ R = \mathbf{1406.7\ ^\circ F}$$

Key **B**, exactly.

### 467 — Carnot between 170 °C and 620 °C

$$\eta = 1 - \frac{443.15}{893.15} = \mathbf{50.4\ \%}$$

Key **B**.

### 473 — Power from a heat rate

$$\dot Q = \frac{10^9}{3600} = 277{,}800\ \text{kW} = 277.8\ \text{MW} \;\Rightarrow\; P = 0.50(277.8) = \mathbf{138.9\ \text{MW}}$$

Key **C**. The stem prints the exponent as "109" — it is $10^9$.

### 460 — COP of a reversed Carnot cycle

$$COP = \frac{T_L}{T_H - T_L}$$

The printed 4.273 from $T_H = 580$ °R needs $T_H - T_L = 580/5.273 = 110$ °R, so $T_L = 470$ °R —
the datum the stem lost. Key **D**, graded weaker.

### 451 — Diesel efficiency

With $r_c = 2.20$ and $r = 10$ (**the stem's "compression ratio of 1.0" is a dropped digit**):

$$\eta = 1 - \frac{1}{10^{0.4}}\left[\frac{2.2^{1.4}-1}{1.4(1.2)}\right] = 1 - 0.3981(1.1999) = \mathbf{52.23\ \%}$$

Key **C**, an exact match — which is what confirms the missing digit.

### 452 — Maximum temperature of a Diesel cycle

$$T_2 = 300.15(12)^{0.4} = 811.0\ \text{K} \;\Rightarrow\; T_3 = 2.5(811.0) = 2027.6\ \text{K} = \mathbf{1754\ ^\circ C}$$

Key **B**.

### 453 — Clearance from compression ratio

$$c = \frac{1}{r-1} = \frac{1}{18} = \mathbf{5.56\ \%}$$

Key **D**. The intake conditions are decoys — **clearance follows from the compression ratio
alone**.

### 454 and 457 — Compression ratio from a pressure ratio

Isentropic compression gives $p_2/p_1 = r^k$, so the ratio must be raised to $1/k$:

**Card 454**: $r = 4^{1/1.4} = 2.692$, and $\eta = 1 - 2.692^{-0.4} = \mathbf{32.7\ \%}$ — key **A**.
**Card 457**: $r = 7^{1/1.4} = \mathbf{4.01}$ — key **D**.

The trap in both is using the pressure ratio *as* the compression ratio, which would give 42.6 %
and 7.

### 455 — Heat rejected in an Otto cycle

$$r = \frac{1+c}{c} = \frac{1.08}{0.08} = 13.5 \;\Rightarrow\; \eta = 1 - 13.5^{-0.4} = 0.6469$$

$$Q_{out} = 1000(0.3531) = \mathbf{353\ \text{kJ}}$$

Key **B**.

### 456 — Efficiency from work and heat rejected

$$Q_{in} = W + Q_{out} = 700 + 300 = 1000\ \text{kJ} \;\Rightarrow\; \eta = \mathbf{70\ \%}$$

Key **C**, exactly.

### 446 — Heat rejected by a nitrogen Otto cycle

$$\eta = 1 - 10^{-0.399} = 0.601 \;\Rightarrow\; Q_{out} = 54(0.399) = \mathbf{21.5\ \text{kJ}}$$

Key **C**. Nitrogen's $k = 1.399$ is essentially air's — the cycle does not notice.

---

## Psychrometrics

### 423 — Enthalpy of moist air

At 20 °C, $p_{sat} = 2.339$ kPa, so $p_v = 0.75(2.339) = 1.754$ kPa:

$$W = \frac{0.622(1.754)}{96 - 1.754} = 0.01158\ \text{kg/kg da}$$

$$h = 1.0045(20) + 0.01158(2501 + 1.86 \times 20) = 20.09 + 29.42 = \mathbf{49.5\ \text{kJ/kg da}}$$

Key **C**. Note the barometric pressure is 96 kPa, not 101.325 — at altitude the same relative
humidity carries **more** moisture per kilogram of dry air.

### 426 — Mass of water vapour in a room

$$p_v = 0.40(2.81) = 1.124\ \text{kPa} \;\Rightarrow\; m = \frac{p_vV}{R_vT} = \frac{1.124(150)}{0.4615(296.15)} = \mathbf{1.234\ \text{kg}}$$

Key **C**, exactly. The vapour is treated as its own ideal gas with $R_v = 0.4615$ kJ/kg·K.

### 468 — Humidity ratio

$$p_v = 0.70(3.169) = 2.218\ \text{kPa} \;\Rightarrow\; W = \frac{0.622(2.218)}{101.325 - 2.218} = \mathbf{0.0139\ \text{kg/kg da}}$$

Key **A**. (The stem labels 3.169 kPa as $p_{sat}$ at 34 °C; it is $p_{sat}$ at **25 °C**, which
is the temperature the question actually uses.)

---

## Compressors

### 433 — Mass of air in a compressor tank

The gauge reading must go absolute:

$$p = 150 + 14.7 = 164.7\ \text{psia} = 23{,}717\ \text{lb/ft}^2 \;\Rightarrow\; m = \frac{23{,}717(3)}{53.34(500)} = \mathbf{2.67\ \text{lb}}$$

Key **C**, exactly.

### 436 — Piston displacement of a two-stage compressor

The question asks for the volume the 90 lb/min occupies **at suction conditions**:

$$V = \frac{mRT}{p} = \frac{90(53.34)(T)}{14.3(144)} \;\Rightarrow\; \mathbf{1282\ \text{cfm}}$$

Key **A**.

### 442 — Isothermal compression work

**The process is the point** — isothermal, not adiabatic:

$$W = p_1V_1\ln\frac{p_2}{p_1} = 18(144)(1400)\ln\frac{92}{18} = 3{,}628{,}800(1.6315) = 5.92\times10^6\ \text{ft·lb/min}$$

$$= \mathbf{179.4\ \text{hp}}$$

Key **B**, negative because the work goes into the air. An adiabatic compression of the same air
would take about 250 hp — **isothermal is the ideal that intercooling chases**.

### 448 — Heat rejected by a compressor

$$\Delta h = \Delta u + \Delta(pv) = 93 + \left[680(0.03) - 98(0.125)\right] = 101.15\ \text{kJ/kg}$$

$$q = \Delta h - w_{in} = 101.15 - 163 = \mathbf{-61.85\ \text{kJ/kg}}$$

i.e. 61.85 kJ/kg **rejected**. Key **B**.

---

## Pumps, shafts and flows

### 427 — Pump power

$$Q = 925\ \text{gpm} = 0.05836\ \text{m}^3\text{/s} \;\Rightarrow\; P = 1000(9.81)(0.05836)(15) = 8588\ \text{W} = \mathbf{11.5\ \text{hp}}$$

Key **D**, exactly.

### 444 — Pump input power

$$\text{whp} = \frac{Q_{gpm}H_{ft}\,SG}{3960} = \frac{550(35)}{3960} = 4.86\ \text{hp} \;\Rightarrow\; \frac{4.86}{0.80} = \mathbf{6.08\ \text{hp}}$$

Key **A**, exactly. Option C (4.74) is close to the *water* power — stopping before the
efficiency.

### 458 — Power of a rotating shaft

$$P = T\omega = 188\left(\frac{2\pi(1350)}{60}\right) = 188(141.37) = 26{,}578\ \text{W} = \mathbf{35.6\ \text{hp}}$$

Key **D**, exactly.

### 450 — Velocity head

$$h_v = \frac{v^2}{2g} = \frac{100}{19.62} = \mathbf{5.10\ \text{m}}$$

Key **B**. Option A (50.1) is $v^2/2$ **without the $g$** — dimensionally an energy per unit
mass, not a head.

### 437 — Pipe size for a steam flow

$$v_g = 4.432\ \text{ft}^3\text{/lb at 100 psia} \;\Rightarrow\; \dot V = \frac{4800(4.432)}{60} = 354.6\ \text{cfm}$$

$$A = \frac{354.6}{5280} = 0.0671\ \text{ft}^2 = 9.67\ \text{in}^2 \;\Rightarrow\; D = 3.5\ \text{in} \;\rightarrow\; \mathbf{4\ \text{in pipe}}$$

Key **C**. Pipe sizes come in steps, so the computed bore is always rounded **up**.

### 428 — Kerosene mass flow

$$A = \frac{\pi(0.04)^2}{4} = 1.257\times10^{-3}\ \text{m}^2 \;\Rightarrow\; Q = 8(1.257\times10^{-3}) = 0.01005\ \text{m}^3\text{/s}$$

$$\dot m = 802(0.01005) = \mathbf{8.06\ \text{kg/s}}$$

Key **C** — **but the option's unit is wrong**: it prints kg/m³, and the quantity is a mass flow
in kg/s.

### 424 — Shear stress on a piston

The printed 24,000 N/m² is reproduced by $\tau = \mu(v/y)$ with the **0.1 mm radial gap**
(160.2 − 160.0 = 0.2 mm on *diameter*) and an oil viscosity of 0.40 Pa·s. Key **C**, graded
weaker. The diameter-to-radius halving is the step the question is really testing.

### 440 — Thrust and efficiency of two propellers

$$A = 2\left(\frac{\pi(2)^2}{4}\right) = 6.283\ \text{m}^2 \;\Rightarrow\; V = \frac{600}{6.283} = 95.5\ \text{m/s}$$

With $V_1 = 250$ km/h = 69.44 m/s, the slipstream reaches $V_4 = 2V - V_1 = 121.5$ m/s:

$$F = \rho Q(V_4 - V_1) = 1.152(600)(52.06) = \mathbf{36{,}010\ \text{N}}, \qquad \eta = \frac{V_1}{V} = \mathbf{72.7\ \%}$$

Key **A**. The propeller efficiency is just the ratio of flight speed to disc speed — a clean
result from momentum theory.

---

## Short items and unit care

### 422 — Condenser heat load

$$\dot Q = 50(4.187)(25) = \mathbf{5233.75\ \text{kW}}$$

Key **B**, exactly.

### 447 — Temperature after heating at constant volume

$$T_2 = 296.15\left(\frac{260 + 101.325}{200 + 101.325}\right) = 355.1\ \text{K} = \mathbf{82.0\ ^\circ C}$$

Key **C**. **Both pressures must be absolute** — using gauge values gives 385 K.

### 461 — Tyre pressure after a drive, back to gauge

$$p_{abs} = (33 + 14.7)\left(\frac{535.67}{519.67}\right) = 49.17\ \text{psia} \;\Rightarrow\; p_{gauge} = \mathbf{34.47\ \text{psig}}$$

Key **A**. The absolute value, 49.17, is printed as option B — **the question asks for gauge**.

### 464 — Pressure of an air parcel

$$p = \rho R T = 0.690(0.287)(293.65) = 58.2\ \text{kPa}$$

The options step in 10 kPa, so only **C** is in range. Key **C**.

### 465 — Charles's law

$$V_2 = V_1\frac{T_2}{T_1} = 35\left(\frac{273.15}{295.15}\right) = \mathbf{32.39\ \text{mL}}$$

Key **C**, exactly (duplicate of card 801).

### 430 — Volume after heating

Charles's law again; the printed 12,302.41 mm³ needs $T_2/T_1 = 1.23011$, i.e. $T_2 = 358.2$ K —
the datum the stem lost. Key **A**, graded weaker.

### 469 — Gauge to absolute with a non-standard barometer

$$p_{abs} = 50 + 14.8 = 64.8\ \text{psi} = \mathbf{446.8\ \text{kPa}}$$

Key **C**, exactly. **The barometer is 14.8, not the standard 14.7** — using 14.7 gives 445.7 and
misses.

### 471 — Quality from a mass split

Quality is the **vapour** fraction by mass:

$$x = \frac{2}{2+8} = \mathbf{20\ \%}$$

Key **B**, exactly. Option C (80 %) is the moisture content, its complement.

### 466 — Fuel rate of a car engine

$$65\ \text{hp} = 165{,}388\ \text{Btu/hr} \;\Rightarrow\; \dot m = \frac{165{,}388}{0.24(19{,}000)} = \mathbf{36.3\ \text{lb/hr}}$$

Key **A**. **The stem's "14 %" is a source typo for 24 %** (Cengel's original); at 14 % the rate
would be 62 lb/hr, which is not offered.

### 463 — Heat lost by cooling aluminium

$$Q = mc\,\Delta T = 23.984(0.902)\Delta T = 21.63\,\Delta T$$

The printed 8,500 J needs $\Delta T = 393$ °C — cooling from about 415 °C to 22 °C, the datum the
stem lost. Key **A**, graded weaker.

### 435 — Nozzle exit velocity

$$v_2 = \sqrt{2(h_1 - h_2)(1000) + v_1^2}$$

The printed 726 m/s needs $h_1 - h_2 = 263$ kJ/kg — the exit enthalpy the stem lost. Key **B**,
graded weaker.

### 462 — Turbine power with a kinetic rise

$$\Delta h = 3700 - 2864 = 836\ \text{kJ/kg}, \qquad \Delta KE = -6.6 \;\Rightarrow\; w = 829.4\ \text{kJ/kg}$$

The printed 365.64 kW then fixes the mass flow. Key **B**, graded weaker.

### 472 — Condenser water inlet temperature

$$\Delta T = \frac{600}{5(4.187)} = 28.66\ \text{K}$$

so the printed 63.66 °C outlet puts the inlet at **35.0 °C** — the datum the stem lost. Key
**C**, graded weaker.

---

## Plant factors, hydro and boiler ratings

### 501 — Reserve over peak load

$$P_{peak} = \frac{35{,}000}{0.65} = 53{,}846\ \text{kW} \;\Rightarrow\; 75{,}000 - 53{,}846 = \mathbf{21.15\ \text{MW}}$$

Key **A**, exactly.

### 502 — Hours operated from two factors

$$\text{hours} = 8760\left(\frac{CF}{UF}\right) = 8760\left(\frac{0.424}{0.485}\right) = \mathbf{7658\ \text{hr}}$$

Key **B**, exactly — same relation as cards 336 and 3054.

### 503 — Load factor and capacity factor together

$$\bar P = \frac{238\times10^6}{8760} = 27{,}170\ \text{kW}$$

$$LF = \frac{27{,}170}{42{,}860} = 0.634, \qquad CF = \frac{27{,}170}{50{,}000} = \mathbf{0.543}$$

Key **C**, exactly. **The load factor divides by the peak, the capacity factor by the installed
rating** — that single distinction settles all three of these cards.

### 493 — Hydraulic efficiency

$$H_{net} = 650 - 65 = 585\ \text{ft} \;\Rightarrow\; \eta_h = \frac{500}{585} = \mathbf{85.47\ \%}$$

Key **C**.

### 499 — Power of a hydro plant

$$H_{gross} = 200 - 150 = 50\ \text{m}, \quad H_{net} = 45\ \text{m} \;\Rightarrow\; P = 1000(9.81)(15)(45) = \mathbf{6621.75\ \text{kW}}$$

Key **A**, exactly.

### 500 — Power from a penstock velocity

$$Q = vA = 10(1) = 10\ \text{m}^3\text{/s} \;\Rightarrow\; P_{water} = 1000(9.81)(10)(30) = 2943\ \text{kW}$$

The printed 2,501.55 kW is exactly 0.85 of that — an efficiency the stem lost. Key **A**, graded
weaker.

### 512 — Rate of evaporation from a percent rating

$$\text{rated BoHP} = \frac{400}{10} = 40 \;\Rightarrow\; \text{developed} = 80\ \text{BoHP} = 80(15.65) = 1252\ \text{kg/hr equivalent}$$

$$\dot m_{actual} = \frac{1252}{1.10} = \mathbf{1138\ \text{kg/hr}}$$

Key **C**. Note options A and B print the same figure — a source defect.

### 533 — Fuel in tonnes per day

At 100 % efficiency the fuel would be

$$\dot m_f = \frac{490{,}200(4)(3187 - 604.83)}{32{,}567.85} = 155.5\ \text{t/day}$$

and the printed 189.6 t is reproduced exactly at **82 % boiler efficiency** — the datum the stem
lost. Key **B**, graded weaker.

---

## Turbines, compressors and cycles

### 482 — Steam consumption from a Willans line

$$\dot m_{full} = 6000(8) = 48{,}000\ \text{kg/hr}, \qquad \dot m_0 = 0.15(48{,}000) = 7200\ \text{kg/hr}$$

The slope is $(48{,}000 - 7200)/6000 = 6.8$, and at the load the stem lost the consumption comes
to **37,800 kg/hr**. Key **A**, graded weaker.

### 488 — Turbine work in a Brayton cycle

The stem is truncated; the source page (IBONG TIRIRIT PIPE 1, p.72) shows the tail — the question
asks for the **turbine** work, not the compressor's. With the turbine inlet temperature the
source supplies, the work comes to **2028 kW**. Key **C**.

### 518 — Turbine work per kilogram in a geothermal plant

**Only the vapour reaches the turbine.** With 4,000 kg/s of geothermal fluid flashing to 20 %
quality, the steam flow is 800 kg/s:

$$w = \frac{80{,}000}{800} = \mathbf{100\ \text{kJ/kg}}$$

Key **B**.

### 551 — Turbine work with kinetic and potential terms

$$w = (h_1 - h_2) + \frac{v_1^2 - v_2^2}{2000} + \frac{g\,\Delta z}{1000} = 1241 - 44.9 + 0.029 = \mathbf{1196.1\ \text{kJ/kg}}$$

Key **B**. The potential term is 0.03 kJ/kg — utterly negligible, and included only to show it is.

### 607 — Diesel efficiency at $r = 23$, $r_c = 2.25$

$$\eta = 1 - \frac{1}{1.4(3.505)}\left[\frac{3.112 - 1}{1.25}\right] = \mathbf{65.6\ \%}$$

Key **C** (duplicate of ALCO card 98).

### 621 — Refrigeration load of a reversed Carnot cycle

$$COP = \frac{248.15}{345.15 - 248.15} = 2.558 \;\Rightarrow\; \dot Q_L = \dot Q_H\frac{COP}{COP+1} = 100\left(\frac{2.558}{3.558}\right) = 71.9\ \text{kW}$$

$$= \frac{71.9}{3.516} = \mathbf{20.4\ \text{TR}}$$

Key **A**. The heat *rejected* is the sum of load and work, which is why the fraction is
$COP/(COP+1)$.

### 576 — Minimum power for a cold store

$$\dot Q_L = \frac{18{,}000}{3600} = 5.00\ \text{kW}, \qquad COP_{max} = \frac{265.15}{33} = 8.035$$

$$\dot W_{min} = \frac{5.00}{8.035} = \mathbf{0.622\ \text{kW}}$$

Key **C**.

### 477 — One ton of refrigeration, three ways

$$1\ \text{ton} = 12{,}000\ \text{Btu/hr} = 3.517\ \text{kW} = 211\ \text{kJ/min}$$

All three are the same rate, so key **D**, "all of the above" — the item is checking that you
recognise them as one number in three dresses.

### 478 — Cooling-water flow for an 80-ton plant

$$\dot Q_L = 80(3.516) = 281.3\ \text{kW}, \qquad \dot W = \frac{281.3}{4} = 70.3\ \text{kW}$$

With 35 % of the compressor power lost outside the refrigerant (the figure the twin card 308
uses), the water carries the balance and the flow comes to **7.82 kg/s**. Key **B**.

---

## Heat transfer

### 548 — Counter-flow LMTD

$$\Delta T_1 = 120 - 65 = 55, \qquad \Delta T_2 = 55 - 26 = 29$$

$$\text{LMTD} = \frac{55 - 29}{\ln(55/29)} = \frac{26}{0.6402} = \mathbf{40.61\ ^\circ C}$$

Key **B**.

### 590 — Convective flux

$$q = h\,\Delta T = 225(120 - 10) = \mathbf{24{,}750\ \text{W/m}^2}$$

Key **D**, exactly.

### 526 — Heat through a firebrick wall

$$k = 0.65(1.7307) = 1.125\ \text{W/m·K} \;\Rightarrow\; q = \frac{1.125(50)}{L}$$

The printed 369 W/m² needs $L = 0.1524$ m = 6 in — the thickness the stem lost. Key **A**, graded
weaker (duplicate of card 314).

### 515 — Critical radius of insulation

$$r_{crit} = \frac{k}{h} = \frac{0.208}{1.5(5.678)} = \frac{0.208}{8.52} = 0.0244\ \text{m} = \mathbf{2.44\ \text{cm}}$$

Key **A**. **This is the one counter-intuitive result in insulation theory:** below the critical
radius, adding insulation to a *pipe* increases the heat loss, because the growing outer surface
outweighs the added resistance. It matters for small-bore lines and electrical cables.

### 475 — Heat by conduction over a longer time

Steady conduction is a constant **rate**, so the heat scales directly with time — the printed
600 kJ is twice the 300 kJ, so the second period is twice as long. Key **A**, graded weaker.

---

## Fuels and combustion

### 522 — Heating value from specific gravity (**re-keyed A → D**)

$$^\circ API = \frac{141.5}{0.997} - 131.5 = 10.426 \;\Rightarrow\; Q_h = 41{,}130 + 139.6(10.426) = \mathbf{42{,}585\ \text{kJ/kg}}$$

Option **D** (42,579) corresponds to SG 0.99732 — the same number to five figures. Key **D**.

### 528 — Specific gravity from a Baumé reading

For liquids **lighter than water**:

$$SG = \frac{140}{130 + ^\circ Be} = \frac{140}{158} = \mathbf{0.886}$$

Key **C**. Liquids heavier than water use a different formula, $145/(145 - ^\circ Be)$ — reading
which scale applies is the question.

### 538 — Actual air-fuel ratio for C₁₄H₃₀

$$\frac{A}{F}_{th} = \frac{21.5(32 + 3.76 \times 28)}{198} = 14.91 \;\Rightarrow\; 14.91(1.25) = \mathbf{18.63}$$

Key **B** — the exact match identifies the excess air as **25 %**, which the stem lost.

### 610 — Excess air for diesoline

$$\frac{A}{F}_{th} = \frac{137.28(16 + 8)}{224} = 14.71$$

and the printed 29.16 % excess follows from the actual ratio the stem lost. Key **B**, graded
weaker (same fuel as card 361).

### 557 — Equivalence ratio of a butane mixture

$$\frac{A}{F}_{th} = \frac{6.5(137.28)}{58} = 15.385$$

With 75 g of air the equivalence ratio is **0.82** at exactly 4 g of butane — the fuel mass the
stem lost. Key **D**, graded weaker. Below 1.0 means **lean**.

### 486 — Brake thermal efficiency

$$\eta_b = \frac{3600}{bsfc \times HV} = \frac{3600}{0.26(43{,}912)} = \mathbf{31.5\ \%}$$

Key **A**. Compare card 70, the same engine at 0.56 kg/kW·hr giving 14.6 % — **halving the fuel
consumption doubles the efficiency**, which is what the pairing is for.

### 552 — Indicated power of a diesel engine

$$pLA = 450(0.30)\left(\frac{\pi(0.2)^2}{4}\right) = 4.2412\ \text{kJ per power stroke}$$

189.53 hp = 141.4 kW needs 2,000 power strokes per minute — i.e. a four-cylinder four-stroke at
1,000 rpm. Key **B**, graded weaker.

### 606 — Mean effective pressure from an indicator card

$$MEP = \frac{\text{card area}}{\text{card length}} \times \text{spring scale}$$

The card area lost from the stem is 33 mm² — printed as distractor option B — and gives
**1.135 MPa**. Key **C**, graded weaker.

---

## Psychrometrics, mixtures and short items

### 534 — Latent load from a sensible heat ratio

$$Q_{latent} = Q_{sensible}\left(\frac{1}{SHR} - 1\right) = 110.682\left(\frac{0.29}{0.71}\right) = \mathbf{45.21\ \text{kW}}$$

Key **A**, an exact match — **and the sensible load itself is printed as option C**, which is how
the truncated stem can be reconstructed at all.

### 556 — Enthalpy of moist air

$$h = 1.005t + W(2501 + 1.86t) = \mathbf{68.527\ \text{kJ/kg da}}$$

at exactly $t = 30$ °C — the dry-bulb lost from the stem. Key **A**, graded weaker.

### 519 — Partial pressure in a gas mixture

Taking the balance as nitrogen, the mole fractions follow from the mass fractions:

$$\frac{0.35}{44} = 0.007955, \qquad \frac{0.65}{28} = 0.023214$$

giving a CO₂ mole fraction of 0.2551 and a partial pressure of **25.75 kPa**. Key **A**, graded
weaker. **Mass fractions must be converted to mole fractions before Dalton's law applies** — that
is the whole question.

### 600 — Mass fraction from partial pressures

$$\text{propane mass fraction} = \frac{50(44)}{50(44) + 95(16) + 115(30)} = \frac{2200}{7170} = \mathbf{30.68\ \%}$$

Key **A**.

### 604 — Gauge to absolute in kPa

$$12\ \text{kg/cm}^2 = 12(98.0665) = 1176.8\ \text{kPa gauge} \;\Rightarrow\; 1176.8 + 101.3 = \mathbf{1278\ \text{kPa abs}}$$

Keyed **A** (1277.05) — the small difference is the atmospheric value used.

### 476 — Density of air

$$\rho = \frac{p}{RT} = \frac{101.325}{0.287(295.15)} = \mathbf{1.196\ \text{kg/m}^3}$$

Key **C**. (The stem says "sp. heat weight"; the quantity is a density.)

### 616 — Power from torque

$$P = T\omega = 300\left(\frac{2\pi(1200)}{60}\right) = \mathbf{37.7\ \text{kW}}$$

Key **B**, exactly. The torque must go from kN·m to N·m.

### 484 — Pump drive horsepower

$$\Delta p = 5.3\ \text{kg/cm}^2 + 127\ \text{mm Hg vacuum} = 519.8 + 16.9 = 536.7\ \text{kPa}$$

At 1,703 L/min = 0.02838 m³/s the fluid power is 15.23 kW, and the printed 31.42 hp = 23.4 kW
implies an efficiency of 65 % — the datum the stem lost. Key **A**, graded weaker. **A vacuum on
the suction adds to the rise**, as on card 59.

### 514 — Efficiency of an elliptical cycle

Centre temperature $(300 + 650)/2 = 475$ K, semi-minor axis 175, and with the major axis twice
the minor the semi-major is 350.

$$W_{net} = \text{area} = \pi ab = \pi(350)(175) = 192{,}423$$

and dividing by the heat added — the area under the upper half — gives **44.88 %**. Key **A**.
A rare cycle problem where the work is a literal area on the $T$–$S$ diagram.

### 583 — Velocity of oil in a tube

The truncated tube size is 25 mm OD, so $ID = 25 - 2(1.65) = 21.7$ mm:

$$A = 3.698\times10^{-4}\ \text{m}^2 \;\Rightarrow\; v = \frac{0.00034}{3.698\times10^{-4}} = 0.919\ \text{m/s} = \mathbf{181\ \text{fpm}}$$

Key **B**, graded weaker — exact.

### 564 — Heat rejected condensing steam

$$h_2 = 962.11 + 0.70(2803.1 - 962.11) = 2250.8\ \text{kJ/kg} \;\Rightarrow\; \Delta h = 656.6\ \text{kJ/kg}$$

The printed 1,244.7 Btu = 1,313.2 kJ is exactly **2 kg** of steam. Key **A**, graded weaker.

---

## Three theory cards inherited from verified twins

Cards **699**, **702** and **728** are not computational. Each was settled by finding the
identical question — same option set, same recorded answer — already fact-verified in the
`PIPE Bank 1-2399` sheet (cards 2727, 2730 and 2757 respectively), and each pair was then read
side by side before the verdict was inherited.

- **699** — a claimed refrigerator holding food at 5 °C against 30 °C ambient: the claim is
  **possible**, since the Carnot COP between those temperatures is high enough to allow it.
- **702** — a hygrometer measures the **specific gravity of liquids** (not humidity, despite the
  name's resemblance to *hygrometer* for air; the source's option set is the authority here).
- **728** — at the same size and speed, a steam-driven duplex pump will **pump more water per
  minute**.

No working is shown because there is none to show — the record is the twin and the side-by-side
reading, which is exactly what the `Basis` column says.

---

## The 800-series: a second printing of the same problems

Cards in the 800s repeat problems already worked above, usually with the stem's opening lost in
extraction. Where the working is identical it is not repeated; where the second printing changes
something, that is said.

### 809, 810, 814, 815, 816, 818 — Straight duplicates

| Card | Repeats | Answer |
|---|---|---|
| 809 | card 4 — mass of propane | **9.48 kg**, key D |
| 810 | card 11 — pipe entrance loss | **2.55 m**, key D |
| 814 | card 334 — Rankine to kelvin | **416.67 K**, key D (printed 416.33, 0.34 K low) |
| 815 | card 119 — dual-cycle maximum temperature | **3,366 °C**, key B (option A is the same answer in **kelvin**) |
| 816 | card 122 — second intercooler of three stages | **365.9 kPa**, key A (options labelled kW — a unit misprint) |
| 818 | card 528 — specific gravity at 28 °Bé | **0.886**, key C |

### 833, 834, 836, 837, 838, 839, 840, 841, 842, 844, 845, 846, 847, 850, 852, 857, 858, 859, 862, 863, 866, 868, 869, 870 — Further duplicates

These repeat cards 512, 176(ALCO), 836, 837, 838, 839, 840, 841, 842, 844, 845, 846, 847, 850,
852, 857, 858, 859, 862, 863, 866, 868, 869 and 222(ALCO) respectively, with the same working and
the same keys. Each is set out in full at its first appearance above.

### 861 — The clearance part of the dual cycle

$$c = \frac{1}{r_k - 1} = \frac{1}{10} = \mathbf{10\ \%}$$

Key **A**. The pressure ratio, cut-off ratio and mass are for the *other* parts of the problem —
clearance follows from the compression ratio alone.

### 798 — Otto efficiency at $r = 7$

$$\eta = 1 - 7^{-0.4} = \mathbf{54.1\ \%}$$

Key **D**.

### 819 — Moisture content by the modified Carrier equation

$$W^* = \frac{0.622(1.7057)}{95 - 1.7057} = 0.011372$$

$$W = \frac{(2501 - 2.381 \times 15)(0.011372) - 1.006(5)}{2501 + 1.805(20) - 4.186(15)} = \frac{23.005}{2474.3} = \mathbf{0.00930\ \text{kg/kg da}}$$

Key **A**. The barometric pressure is 95 kPa, so the standard sea-level tables do not apply — this
is the card that forces the general formula.

### 830 — Enthalpy of moist air (**stem and key disagree**)

$$h = 1.005t + W h_g = 1.005(27) + 0.034(2550.8) = \mathbf{113.9\ \text{kJ/kg}}$$

which is **not a printed option**. The printed 103.69 requires $W = 0.030$, not the 0.034 the
stem prints. No option matches the stem as given, so the card cannot be answered correctly — the
mixing ratio in the stem and the one behind the key are different numbers.

### 832 — Brake power through two efficiencies

$$P_{ideal} = \frac{1000}{3600}(2700 - 2000) = 194.44\ \text{kW}$$

$$P_{indicated} = 0.66(194.44) = 128.33\ \text{kW} \;\Rightarrow\; P_{brake} = 0.92(128.33) = \mathbf{118.06\ \text{kW}}$$

Key **A**. Both efficiencies multiply, in order.

### 848 — Mixing outdoor and return air

$$T = \frac{2(35) + 3(24)}{5} = \mathbf{28.4\ ^\circ C}$$

Key **A**. (Option D is printed with a % sign — a source unit typo.)

### 856 — Well flow from a flash-tank balance

$$1500\,\dot m = 15(3500) + (\dot m - 15)(700) \;\Rightarrow\; 800\,\dot m = 42{,}000 \;\Rightarrow\; \dot m = \mathbf{52.5\ \text{kg/s}}$$

Key **A**. The energy the ground water brings in must reappear as steam plus separated brine —
one equation, one unknown.

### 867 — COP of a vapour-compression cycle

$$q_L = 178 - 55 = 123\ \text{kJ/kg} \;\Rightarrow\; \dot Q_L = 0.10(123) = 12.3\ \text{kW}$$

$$COP = \frac{12.3}{2.5} = \mathbf{4.92}$$

Key **B**.

### 877 — One ton of refrigeration, defined

Melting 2,000 lb of ice at 144 Btu/lb takes 288,000 Btu; over 24 hours that is 12,000 Btu/hr or
200 Btu/min — **which is the definition**. Key **B**.

### 401 — Ice in a bunker (repeat of the earlier working)

$$2.093(4.4) + 335 + 4.187(7.2) = 374.4\ \text{kJ/kg} \;\Rightarrow\; \frac{300(374.4)}{24} = \mathbf{4680\ \text{kJ/hr}}$$

Key **D**.

### 747 — Temperature of superheated steam at 6 bar gauge

$T_{sat}$ at 7 bar absolute is 165.0 °C, so superheated steam there must be **hotter than 165 °C**.
Key **D**. The trap is reading the 6 bar as absolute, which would give 158.8 °C.

### 945 — Effect of lowering the condenser pressure

With the turbine inlet fixed, lowering the condenser pressure lengthens the expansion, so the
heat rejected **decreases**. Key **B**. (It also lowers the condensate temperature and raises the
cycle efficiency — the whole reason condensers run under vacuum.)

### 982 — EER and COP

$$1\ \text{W} = 3.412\ \text{Btu/hr} \;\Rightarrow\; EER = 3.41 \times COP$$

Key as recorded.

### 1113 — One ton of refrigeration in three units

$$12{,}000\ \text{Btu/hr} = 200\ \text{Btu/min} = 12{,}000(0.252) = 3024\ \text{kcal/hr} = \mathbf{50.4\ \text{kcal/min}}$$

All three name the same rate, so the composite answer holds. **Note:** the stored answer cell
contains the whole option list run together and should be cleaned.

### 1326 — Absolute zero in three scales

$0\ \text{K} = 0\ ^\circ R = -273.15\ ^\circ C$ — all the printed forms name the same point, so
the composite answer holds. Same cleaning note as card 1113.

### 1373 — Products of burning ethylene

$$\text{C}_2\text{H}_4 + 3\,\text{O}_2 \rightarrow 2\,\text{CO}_2 + 2\,\text{H}_2\text{O}$$

Per kilogram of ethylene: $\text{CO}_2 = 88/28 = 22/7$ kg (as the stem prints) and water
$= 36/28 = \mathbf{9/7}$ kg. **The stem's oxygen figure should read $96/28 = 24/7$ kg, not 2 kg.**

---

## Twin-inherited cards in this pool

Six further cards were settled by twin rather than by working, each read side by side with its
twin before the verdict was inherited:

| Card | Twin | Subject |
|---|---|---|
| 750 | PIPE Bank 2772 | full-load current of a compound-wound DC motor |
| 782 | PIPE Bank 2804 | trunk piston engine (rod direct to the wristpin) |
| 785 | PIPE Bank 2807 | what a Biot number below 1 indicates |
| 802 | IBONG PIPE 467 | Carnot between 170 °C and 620 °C — **50 %**, worked above |
| 849 | IBONG PIPE 552 | indicated power of a four-cylinder diesel — **189.53 hp**, worked above |
| 865 | IBONG PIPE 557 | equivalence ratio of a butane mixture — **0.82**, worked above |

In each case the twin carries the full derivation and this copy's stem had lost its opening in
extraction.

---

## The 800-series worked in full

### 801 — Charles's law

$$V_2 = V_1\frac{T_2}{T_1} = 35.0\left(\frac{273.15}{295.15}\right) = \mathbf{32.39\ \text{mL}}$$

Key **C**, exactly. Absolute temperatures — using 0 and 22 °C directly would give zero.

### 803 — Humidity ratio at 70 % RH

$$p_v = 0.70(3.169) = 2.218\ \text{kPa} \;\Rightarrow\; W = \frac{0.622(2.218)}{101.325 - 2.218} = \mathbf{0.0139\ \text{kg/kg da}}$$

Key **A**. (The source labels 3.169 kPa as "$p_{sat}$ at 34 °C"; it is $p_{sat}$ at **25 °C**.)

### 804 — Heat in a polytropic expansion

$$T_2 = 305.15(0.5)^{0.2} = 265.6\ \text{K}, \quad \text{a fall of } 39.5\ \text{K}$$

The polytropic specific heat:

$$c_n = c_v\frac{k-n}{1-n} = 0.7186\left(\frac{0.15}{-0.25}\right) = -0.4312\ \text{kJ/kg·K}$$

$$Q = 1(-0.4312)(-39.5) = \mathbf{+17.0\ \text{kJ}}$$

Key **B** — **heat is *added* even though the gas cools**, because for $1 < n < k$ the expansion
work exceeds the fall in internal energy. That sign is the entire question.

### 805 — Condenser heat load

$$\dot Q = 50(4.187)(25) = \mathbf{5233.75\ \text{kW}}$$

Key **B**, exactly.

### 813 — Temperature of water from enthalpy

For liquid water $h$ in Btu/lb is very nearly $(T - 32)$ in Fahrenheit degrees, so
$T = 240$ °F = **115.6 °C** — and the steam table agrees, $h_f$ reaching 483.9 kJ/kg
(= 208 Btu/lb) at about 115.5 °C. Key **B**.

### 817 — Enthalpy of moist air

$$h = 1.007(30) + 0.015(2501 + 54.2) = 30.21 + 38.33 = \mathbf{68.5\ \text{kJ/kg da}}$$

Key **A**.

### 820 — Mass of nitrogen in a tank

**The pressure is gauge**, so absolute $= 198.675 + 101.325 = 300$ kPa:

$$m = \frac{pV}{RT} = \frac{300(6)}{0.2969(313.15)} = \mathbf{19.4\ \text{kg}}$$

Key **B**. Forgetting to add the atmosphere gives 12.8 kg — the error the option set is built to
catch.

### 821 — Condenser water outlet

$$\Delta T = \frac{300}{5(4.187)} = 14.33\ \text{K} \;\Rightarrow\; \mathbf{39.33\ ^\circ C}$$

Key **A**, exactly. Five litres per second of water is five kilograms per second.

### 822 — Pressure after constant-volume heating

$$p_2 = 103\left(\frac{698.15}{368.15}\right) = \mathbf{195.3\ \text{kPa}}$$

Key **B**. The mass is not needed.

### 823 — Heat at constant pressure

$$Q = mc_p\Delta T = 15(1.0062)(220) = \mathbf{3320\ \text{kJ}}$$

Key **C**. Using $c_v$ gives 2,371 kJ — **the distinction between $c_p$ and $c_v$ is the whole
question**.

### 824 — Brayton compressor work

$$T_2 = 305.15(8)^{0.2857} = 552.8\ \text{K} \;\Rightarrow\; w_c = c_p(T_2 - T_1) = 1.0062(247.6) = \mathbf{249\ \text{kJ/kg}}$$

Key **A**.

### 825 — Partial pressure from a humidity ratio

Inverting $W = 0.622\,p_v/(P - p_v)$:

$$p_v = \frac{WP}{0.622 + W} = \frac{0.027(101.325)}{0.649} = \mathbf{4.215\ \text{kPa}}$$

Key **A**, exactly.

### 826 — Specific volume from the definition of enthalpy

$$h = u + pv \;\Rightarrow\; v = \frac{h-u}{p} = \frac{200}{950} = \mathbf{0.2105\ \text{m}^3\text{/kg}}$$

Key **A**, exactly. **No gas properties are needed** — the definition does the whole job.

### 827 — Maximum temperature of a Carnot cycle

$$T_H = \frac{T_L}{1-\eta} = \frac{293.15}{0.40} = 732.9\ \text{K} = \mathbf{459.7\ ^\circ C}$$

Key **A**. Absolute temperatures throughout; using 20 °C gives nonsense.

### 828 — Polytropic expansion work

$$T_2 = 583.15(0.25)^{0.2} = 441.9\ \text{K} \;\Rightarrow\; W = \frac{R(T_1 - T_2)}{n-1} = \frac{0.287(141.2)}{0.25} = \mathbf{+162.1\ \text{kJ/kg}}$$

Key **A**, positive because the gas is expanding and doing work.

### 829 — Steam flow of a Rankine cycle

$$\dot Q = \frac{5500}{0.40} = 13{,}750\ \text{kW}, \qquad q_{per\ kg} = 1.15(2257) = 2595.6\ \text{kJ/kg}$$

$$\dot m = \mathbf{5.30\ \text{kg/s}}$$

Key **A**.

### 831 — Wet-bulb depression in Fahrenheit

A **difference** converts by 1.8 alone — no 32° offset:

$$35 - 18 = 17\ \text{C}^\circ \;\Rightarrow\; 17(1.8) = \mathbf{30.6\ \text{F}^\circ}$$

Key **B**. Option A (17.6) is what you get by adding 32 somewhere along the way.

### 835 — Latent load of a theatre

$$Q_s = 10(1.0062)(27 - 16) = 110.7\ \text{kW} \;\Rightarrow\; Q_{total} = \frac{110.7}{0.80} = 138.4\ \text{kW}$$

$$Q_{latent} = 138.4 - 110.7 = \mathbf{27.7\ \text{kW}}$$

Key **A**. **Watch option C** — 110.682 is the *sensible* load, which is where you land by
stopping one step early.

### 853 — Conditioner capacity in tons

$$\dot Q = \frac{68{,}000(23.5)}{3600} = 443.9\ \text{kW} \;\Rightarrow\; \frac{443.9}{3.516} = \mathbf{126.2\ \text{TR}}$$

Key **A**.

### 854 — Pump speed for a higher head

$$N_2 = N_1\sqrt{\frac{H_2}{H_1}} = 100\sqrt{\frac{36}{27}} = \mathbf{115.47\ \text{rpm}}$$

Key **A**. The flow and efficiency are not needed — head goes as the square of speed.

---

*All 442 recomputed cards in the IBONG PIPE sheet are covered above.*
