# Worked Solutions — ALCO Problem Sets

Full working for the 229 computational cards in the `ALCO Problem Sets` sheet that were solved
during verification but whose derivation existed only in the spreadsheet's `Basis` column.
Every item was recomputed from the printed stem; where the reviewer's own printed solution
disagrees, that is said so.

Card IDs are shortened to the item number — the full ID is `PIPE|ALCO Problem Sets|<n>`.
Source: `DONE/PIPE Reviewer/PIPE ALCO/Problem Set PPE Day 1–8.pdf`.

---

## Units, temperature and pressure

### 1 — Vacuum gauge to absolute pressure

Barometer 755 mm Hg, vacuum gauge reads 30 kPa.

A *vacuum* gauge reads how far **below** atmospheric the vessel is, so it is subtracted:

$$p_{atm} = 755\ \text{mm Hg} \times 0.13332\ \frac{\text{kPa}}{\text{mm Hg}} = 100.6\ \text{kPa}$$

$$p_{abs} = p_{atm} - p_{vac} = 100.6 - 30 = \mathbf{70.6\ \text{kPa}}$$

Key **A**. The trap is adding, which gives 130.6 kPa — the same arithmetic a *pressure* gauge
would need.

### 4 — Where the Fahrenheit reading is three times the Celsius reading

$$F = 1.8C + 32, \qquad \text{require } F = 3C$$

$$3C = 1.8C + 32 \;\Rightarrow\; 1.2C = 32 \;\Rightarrow\; C = \mathbf{26.67\ ^\circ C}, \quad F = \mathbf{80\ ^\circ F}$$

Key **B**. Check it: $1.8(26.67) + 32 = 80$, and $80 = 3(26.67)$. ✓

### 5 — Temperature *difference* across two scales

Inlet 30 °C, outlet 150 °F. Convert the outlet, then subtract:

$$150\ ^\circ F = \frac{150 - 32}{1.8} = 65.56\ ^\circ C, \qquad \Delta T = 65.56 - 30 = \mathbf{35.56\ ^\circ C}$$

Key **B**. Watch the distinction that runs through this whole pool: a **temperature** converts
with the 32° offset, a **difference** converts by 1.8 alone. Here the conversion is of a
temperature, so the offset applies.

### 14 — Gauge to absolute in metres of water

Vessel at 200 kPag; atmosphere given as 10 m of water.

$$h_{gauge} = \frac{200{,}000}{1000 \times 9.81} = 20.39\ \text{m}, \qquad h_{abs} = 20.39 + 10 = \mathbf{30.39\ \text{m H}_2\text{O}}$$

Key **B**.

### 39 — Isothermal compression of an ideal gas

$p_1 = 100$ kPa, $V_1 = 100$ L, $p_2 = 800$ kPa, temperature constant.

Boyle's law:

$$V_2 = V_1 \frac{p_1}{p_2} = 100 \times \frac{100}{800} = \mathbf{12.5\ \text{L}}$$

Key **B**.

### 40 — Tyre pressure after a drive

35 psig at 54 °F, warms to 80 °F, volume constant. Both pressure and temperature must be
**absolute**:

$$p_1 = 35 + 14.7 = 49.7\ \text{psia}, \quad T_1 = 514\ ^\circ R, \quad T_2 = 540\ ^\circ R$$

$$p_2 = 49.7 \times \frac{540}{514} = 52.21\ \text{psia} \;\Rightarrow\; \mathbf{37.51\ \text{psig}}$$

Key **B**. Working in gauge pressure throughout gives 36.8 psig — close enough to look right,
which is exactly why the option set is spaced 1 psi apart. (Twin: Bluebook 93.)

### 41 — Depth of a lake from a rising bubble

The bubble triples in volume between bottom and surface at constant temperature, so by Boyle's
law the pressure at the bottom is three times the surface pressure:

$$p_{bottom} = 3 \times 101.325 = 304\ \text{kPa (abs)} \;\Rightarrow\; p_{gauge} = 202.65\ \text{kPa}$$

$$h = \frac{202{,}650}{1000 \times 9.81} = \mathbf{20.66\ \text{m}}$$

Key **C**.

### 43 — Combined gas law

Volume halved, absolute temperature doubled, from $p_1 = 110$ kPa:

$$p_2 = p_1 \cdot \frac{V_1}{V_2} \cdot \frac{T_2}{T_1} = 110 \times 2 \times 2 = \mathbf{440\ \text{kPa}}$$

Key **D**.

---

## Density, specific volume and mass

### 7 — Mass of air in a room

$V = 15 \times 20 \times 20 = 6000$ ft³ at $\rho = 0.0724$ lb/ft³:

$$W = 6000 \times 0.0724 = 434.4\ \text{lb} \;\Rightarrow\; m = \frac{434.4}{32.2} = \mathbf{13.49\ \text{slugs}}$$

Key **B**. The slug is the imperial *mass* unit: one slug weighs 32.2 lb at standard gravity.

### 12 — Specific volume of a water–alcohol mixture

200 kg water plus 4000 kg alcohol at SG 0.8. Volumes add, masses add:

$$V = \frac{200}{1000} + \frac{4000}{800} = 0.2 + 5.0 = 5.2\ \text{m}^3, \qquad m = 4200\ \text{kg}$$

$$v = \frac{5.2}{4200} = \mathbf{0.00124\ \text{m}^3\text{/kg}}$$

Key **A**. Note options A and C are printed identically, so the item does not discriminate
between them.

### 23 — Same idea in grams and cubic centimetres

100 g water plus 150 g alcohol at $\rho = 790$ kg/m³ = 0.79 g/cm³:

$$V = \frac{100}{1.0} + \frac{150}{0.79} = 100 + 189.9 = 289.9\ \text{cm}^3, \qquad v = \frac{289.9}{250} = 1.16\ \text{cm}^3\text{/g}$$

Keyed **A** (1.2 cm³/g) as the nearest option offered.

### 13 — Cement per cubic yard of concrete

Batch: 240 lb fine + 380 lb coarse aggregate (SG 2.65), 100 lb cement (SG 3.10), 5 gal water.

Each ingredient's volume is its weight over its own density (water = 62.4 lb/ft³):

$$V = \frac{620}{2.65(62.4)} + \frac{100}{3.10(62.4)} + \frac{5}{7.48} = 3.749 + 0.517 + 0.669 = 4.935\ \text{ft}^3$$

Scaling the 100 lb of cement up to a full cubic yard (27 ft³):

$$\frac{100 \times 27}{4.935} = \mathbf{547.1\ \text{lb/yd}^3}$$

Key **A**.

### 25 — Weight of water in long tons

$V = 18 \times 24 \times 4 = 1728$ ft³:

$$W = 1728 \times 62.4 = 107{,}827\ \text{lb} \;\Rightarrow\; \frac{107{,}827}{2240} = \mathbf{48.1\ \text{long tons}}$$

Key **B**. A **long** ton is 2,240 lb; the short ton (2,000 lb) would give 53.9, which is
option C — so the question is really testing which ton you reached for.

### 36 — Mass of air in a tank

$$m = \frac{pV}{RT} = \frac{500 \times 10}{0.287 \times 313.15} = \mathbf{55.6\ \text{kg}}$$

Key **B**.

### 37 — Density of air from state

$$\rho = \frac{p}{RT} = \frac{380}{0.287 \times 333.15} = \mathbf{3.97\ \text{kg/m}^3}$$

Key **A**.

### 38 — Specific volume in imperial units

Air at 15 psia and 90 °F, with $R = 53.34$ ft·lb/lb·°R:

$$v = \frac{RT}{p} = \frac{53.34 \times 550}{15 \times 144} = \mathbf{13.58\ \text{ft}^3\text{/lb}}$$

Key **A**. The 144 converts psi to lb/ft², and the temperature must be in Rankine.

### 42 — Mass of ammonia in a tank

$V = 100$ ft³ at 70 psia and 120 °F. Ammonia's gas constant is $R = 1545/17 = 90.9$ ft·lb/lb·°R:

$$m = \frac{pV}{RT} = \frac{70(144)(100)}{90.73 \times 579.67} = \mathbf{19.2\ \text{lb}}$$

Key **B**.

---

## Flow, energy accounting and the steady-flow equation

### 8 — Volume flow through a rectangular channel

$$Q = A v = (0.200 \times 0.300)(2) = 0.12\ \text{m}^3\text{/s} = 0.12 \times 35.315 = \mathbf{4.24\ \text{ft}^3\text{/s}}$$

Key **D**.

### 9 — Mixing two streams: conservation of mass

Stream 1: $D = 120$ mm, SG 0.86, $v = 5$ m/s. Stream 2: $D = 150$ mm, $\rho = 890$ kg/m³, $v = 2$ m/s.

$$\dot m = \rho_1 A_1 v_1 + \rho_2 A_2 v_2 = 860(0.011310)(5) + 890(0.017671)(2) = 48.6 + 31.4 = \mathbf{80\ \text{kg/s}}$$

Key **D**. The 200 mm exit diameter is not needed — mass in equals mass out whatever the exit
area; the exit diameter only fixes the exit *velocity*.

### 24 — Volume flow through a tube bundle

20 tubes, 40 mm bore, 5 m/s:

$$Q = 20 \times \frac{\pi (0.040)^2}{4} \times 5 = 20(0.0012566)(5) = 0.1257\ \text{m}^3\text{/s}$$

$$= 0.1257 \times 15{,}850\ \frac{\text{gpm}}{\text{m}^3\text{/s}} = \mathbf{1992\ \text{gpm}}$$

Key **D**. The fluid density is a distractor — a volume flow does not care what is flowing.

### 10 — Enthalpy of a liquid from internal energy

$$h = u + pv = 20 + 1500(0.001) = \mathbf{21.5\ \text{kJ/kg}}$$

Key **A**. Water's specific volume is essentially 0.001 m³/kg, so the flow-work term is small
but not negligible at 1.5 MPa.

### 18 — Internal energy change from enthalpy change

$$h = u + pV \;\Rightarrow\; \Delta U = \Delta H - \Delta(pV)$$

$$\Delta(pV) = 1034.48(0.0745) - 103.448(0.4772) = 77.07 - 49.37 = 27.70\ \text{kJ}$$

$$\Delta U = 141.9 - 27.70 = \mathbf{114.2\ \text{kJ}}$$

Key **B**. Note the flow-work term went *up* even though the volume fell sharply, because the
pressure rose by a factor of ten.

### 16 — Heating water on an electric range

1.5 kW for 18 min with 70 % reaching the water, 15 → 85 °C:

$$Q = 1.5(0.70)(18 \times 60) = 1134\ \text{kJ}, \qquad m = \frac{1134}{4.187 \times 70} = \mathbf{3.87\ \text{kg}}$$

Key **B** (3.9 kg).

### 20 — How much steam 500 kcal will raise

2 kg of water at 80 °C. First bring it to boiling, then evaporate what is left over:

$$Q = 500\ \text{kcal} = 500 \times 4.187 = 2093.5\ \text{kJ}$$

$$Q_{sensible} = 2(4.187)(100 - 80) = 167.5\ \text{kJ} \;\Rightarrow\; Q_{latent} = 1926\ \text{kJ}$$

$$m_{steam} = \frac{1926}{2257} = \mathbf{0.853\ \text{kg}}$$

Key **A**. Forgetting to heat the water to boiling first gives 0.93 kg — nearer option B.

### 28 — Heat added to a water heater

5 kg of water, 25 °C to 180 °F (= 82.2 °C):

$$Q = 5(4.187)(82.2 - 25) = \mathbf{1197.5\ \text{kJ}}$$

Key **A**. The source labels the answer kW; the *value* is right but the unit is a slip — this
is an energy, not a rate, since no time is given.

### 29 — Condenser water outlet temperature

$$t_2 = t_1 + \frac{Q}{\dot m c_p} = 30 + \frac{100}{3 \times 4.187} = \mathbf{37.96\ ^\circ C}$$

Key **A**.

### 30 — Heat loss from a compressor

Enthalpy rise 140 kJ/kg at 16.42 kg/min, power in 48.2 kW. Steady-flow energy balance:

$$\dot Q_{loss} = \dot W_{in} - \dot m \Delta h = 48.2 - \frac{16.42}{60}(140) = 48.2 - 38.3 = \mathbf{9.9\ \text{kW}}$$

Key **A**. What the gas does not carry away as enthalpy must have left as heat.

### 11 — Heat from an entropy change at constant temperature

$$Q = T\,\Delta S = (150 + 273.15)(0.5) = \mathbf{211.6\ \text{kJ}}$$

Key **B**. The temperature must be absolute — using 150 gives 75 kJ.

### 19 — Entropy change at constant temperature

$$\Delta S = \frac{Q}{T} = \frac{120}{38 + 273.15} = \frac{120}{311.15} = \mathbf{0.386\ \text{kJ/K}}$$

Key **B**. Option A, 0.683, is the same digits reversed.

### 26 — Kinetic energy

$$KE = \tfrac{1}{2}mv^2 = \tfrac{1}{2}(500)(20)^2 = \mathbf{100\ \text{kJ}}$$

Key **D**.

### 27 — Potential energy

$$PE = mgh = 300(9.81)(50) = \mathbf{147.15\ \text{kJ}}$$

Key **C**.

---

## Turbines: the steady-flow energy equation with velocity terms

### 31 — Turbine output including kinetic energy and heat loss

80 lb/min of steam, $h_1 = 1700$, $h_2 = 1400$ Btu/lb, $v_1 = 98$, $v_2 = 880$ ft/s,
heat loss 90,000 Btu/hr.

Enthalpy drop:

$$\dot m \Delta h = 80(1700 - 1400) = 24{,}000\ \text{Btu/min}$$

The steam *gains* kinetic energy, so that comes out of the work. In imperial units the KE term
is $v^2/(2g_c J)$ with $g_c = 32.174$ and $J = 778$ ft·lb/Btu:

$$\Delta KE = \frac{880^2 - 98^2}{2(32.174)(778)} = \frac{764{,}796}{50{,}063} = 15.28\ \text{Btu/lb} \;\Rightarrow\; 80(15.28) = 1222\ \text{Btu/min}$$

Heat loss: $90{,}000/60 = 1500$ Btu/min.

$$\dot W = 24{,}000 - 1222 - 1500 = 21{,}278\ \text{Btu/min} = \frac{21{,}278}{42.41} = \mathbf{501.7\ \text{hp}}$$

Key **C**. (1 hp = 42.41 Btu/min.)

### 32 — Work done by steam through one stage

$h_1 = 3620$, $h_2 = 2800$ kJ/kg, $v_1 = 75$, $v_2 = 128$ m/s, adiabatic:

$$w = (h_1 - h_2) + \frac{v_1^2 - v_2^2}{2000} = 820 + \frac{5625 - 16{,}384}{2000} = 820 - 5.38 = \mathbf{814.6\ \text{kJ/kg}}$$

Key **D**. The division by 2000 turns m²/s² into kJ/kg. The velocity term is small here — five
parts in eight hundred — but the sign matters: the steam speeds up, so it takes energy that the
shaft does not get.

### 33 — Working backwards to an exit velocity

2372.20 hp from 200 lb/min, $h_1 = 1300$, $h_2 = 800$ Btu/lb, $v_1 = 400$ ft/s.

$$\dot m \Delta h = 200(500) = 100{,}000\ \text{Btu/min}, \qquad \dot W = 2372.20(42.41) = 100{,}605\ \text{Btu/min}$$

The output *exceeds* the enthalpy drop, so the steam must be **slowing down** and giving up
kinetic energy. Testing the keyed 50 ft/s:

$$\Delta KE = \frac{400^2 - 50^2}{2(32.174)(778)} = 3.15\ \text{Btu/lb} \;\Rightarrow\; 200(3.15) = 629\ \text{Btu/min}$$

$$\dot W = 100{,}000 + 629 = 100{,}629\ \text{Btu/min} = 2372.8\ \text{hp}$$

against the printed 2372.20 — agreement to three figures. Key **A** is the consistent value.

---

## Closed-system gas processes

### 44 — Weight, not mass

10 m³ of air at 300 kPa and 127 °C:

$$m = \frac{pV}{RT} = \frac{300(10)}{0.287 \times 400.15} = 26.12\ \text{kg} \;\Rightarrow\; W = mg = 26.12(9.81) = \mathbf{256\ \text{N}}$$

Key **D**. The question asks for **weight in newtons**; stopping at 26 kg lands on no option,
which is how the item tells you it wants a force.

### 45 — Constant-pressure heating

1 L of air at 400 kPa, 27 → 227 °C. Pressure constant, so volume follows absolute temperature:

$$V_2 = V_1 \frac{T_2}{T_1} = 1 \times \frac{500.15}{300.15} = 1.67\ \text{L} = \mathbf{0.00167\ \text{m}^3}$$

Key **B**. The 400 kPa never enters — it is there only to tell you the process is isobaric.

### 47 — Entropy change at constant volume

$R = 58.8$ ft·lb/lb·°R, $k = 1.26$, 20 Btu into 5 lb from 90 °F.

$$c_v = \frac{R}{(k-1)J} = \frac{58.8}{0.26 \times 778} = 0.2907\ \text{Btu/lb}\cdot^\circ R$$

$$\Delta T = \frac{Q}{mc_v} = \frac{20}{5(0.2907)} = 13.76\ ^\circ R \;\Rightarrow\; T_2 = 549.7 + 13.76 = 563.4\ ^\circ R$$

$$\Delta S = mc_v \ln\frac{T_2}{T_1} = 1.4535 \ln\frac{563.4}{549.7} = \mathbf{0.0359\ \text{Btu}/^\circ R}$$

Keyed **C** (0.0350) — the source's rounding chain, but the option is unambiguous.

### 52 — Heat to raise air to 527 °C

The stem lost its initial temperature. The printed 500 kJ/kg is reproduced by
$c_p \Delta T$ at constant pressure with $c_p \approx 1.0$:

$$\Delta T = \frac{500}{1.0} = 500\ \text{K} \;\Rightarrow\; \text{from } 27\ ^\circ C \text{ to } 527\ ^\circ C$$

Key **C**, with the 27 °C recovered rather than read. At constant *volume* the same rise would
take $0.7186(500) = 359$ kJ/kg, which is not offered — so the option set itself says the process
is isobaric.

### 53 — Boundary work, and why the option set gives the game away

1 kg of hydrogen heated 10 °C in a piston-cylinder. At constant pressure the **boundary work**
is

$$W = p\,\Delta V = mR\,\Delta T = 1(4.124)(10) = \mathbf{41.2\ \text{kJ}}$$

Key **D**. Look at what the other options are: $mc_p\Delta T = 143$ kJ (option A, the heat added)
and $mc_v\Delta T = 102$ kJ (option B, the internal energy change). All three quantities of the
first law are printed side by side, and only the work matches the key — this is the clearest
example in the pool of **distractors that are the intermediate steps**.

### 55 — Hydraulic hoist displacement

$$W = mgh = 1750(9.81)(1.8) = 30{,}901\ \text{J} \;\Rightarrow\; V = \frac{W}{p} = \frac{30{,}901}{800{,}000} = \mathbf{0.0386\ \text{m}^3}$$

Key **A**. Work at constant pressure is $p\,\Delta V$, so the displacement follows directly.

### 57 — Initial temperature from reversible adiabatic work

Reversible work $-63$ kJ/kg (done **on** the air), final temperature 190 °C. For a closed
adiabatic system $w = -\Delta u = -c_v(T_2 - T_1)$:

$$T_1 = T_2 - \frac{63}{c_v} = 463.15 - \frac{63}{0.7186} = 463.15 - 87.7 = 375.5\ \text{K} = \mathbf{102.3\ ^\circ C}$$

Key **B**.

### 58 — Reversible adiabatic compression to a tenth the volume

Oxygen, $k = 1.4$, $T_1 = 300$ K:

$$T_2 = T_1\left(\frac{V_1}{V_2}\right)^{k-1} = 300(10)^{0.4} = 300(2.512) = \mathbf{753.6\ \text{K}}$$

Key **A**. The initial pressure and the 3 ft³ are not needed for a temperature ratio.

### 59 — Enthalpy change through an adiabatic compressor

17.6 m³/min at 277 K and 101 kPa, compressed to 700 kPa.

$$\dot m = \frac{pV}{RT} = \frac{101(17.6/60)}{0.287(277)} = 0.3727\ \text{kg/s}$$

$$T_2 = 277\left(\frac{700}{101}\right)^{0.2857} = 277(1.7397) = 481.9\ \text{K}$$

$$\Delta \dot H = \dot m c_p \Delta T = 0.3727(1.0045)(204.9) = \mathbf{76.7\ \text{kW}}$$

Key **C** (76.24 kW).

### 60 and 61 — Two parts of one compression

Air from 300 K and 120 kPa to 480 kPa, reversible adiabatic. Pressure ratio 4:

$$T_2 = 300(4)^{0.2857} = 300(1.4860) = \mathbf{445.8\ \text{K}}$$

Card **60**, key **B**. Note the options print °C where the value is in **kelvin** — a source
unit misprint; the number is right.

$$w = -\Delta u = -c_v(T_2 - T_1) = -0.7186(145.8) = \mathbf{-104.8\ \text{kJ/kg}}$$

Card **61**, key **C**. Negative because the work goes *into* the gas.

### 62 — Polytropic compression, and a quirk worth knowing

1 kg/s of air, 101 kPa and 300 K to 1380 kPa, $pV^{1.3} = C$ (the stem's "11.3" is a mangled
exponent).

$$T_2 = 300\left(\frac{1380}{101}\right)^{0.3/1.3} = 300(1.8283) = 548.5\ \text{K}$$

$$W_{non\text{-}flow} = \frac{R(T_1 - T_2)}{n-1} = \frac{0.287(-248.5)}{0.3} = \mathbf{-237.7\ \text{kW}}$$

Key **C**. **The quirk:** the *steady-flow* form, $n/(n-1) \cdot R\Delta T$, gives 309 kW — and
that is not offered. This reviewer uses the non-flow form for compressors throughout, so match
the form to the option set when the two differ by the factor $n$.

### 63 — Internal energy change from polytropic work

$pV^2 = C$, so $n = 2$ and the denominator $n - 1$ is unity:

$$W = \frac{R(T_1 - T_2)}{n-1} = R\,\Delta T \;\Rightarrow\; \Delta T = \frac{180}{0.287} = 627\ \text{K}$$

$$\Delta u = c_v \Delta T = 0.7186(627) = \mathbf{451\ \text{kJ/kg}}$$

against the printed 449.06 — agreement to within the $c_v$ used. Key **A**.

### 64 — Polytropic expansion work

1 MPa and 327 °C down to 200 kPa with $pV^{1.2} = C$:

$$T_2 = 600.15(0.2)^{0.1667} = 600.15(0.7647) = 458.9\ \text{K}$$

$$W = \frac{R(T_1 - T_2)}{n-1} = \frac{0.287(141.25)}{0.2} = \mathbf{202.7\ \text{kJ/kg}}$$

Key **A**, exactly.

### 65 — Compressor work with heat loss, in imperial units

3 lb/s, $\Delta h = 35$ Btu/lb, heat loss 466.62 Btu/min:

$$\dot W = \dot m \Delta h + \dot Q_{loss} = 3(35) + \frac{466.62}{60} = 105 + 7.78 = 112.78\ \text{Btu/s}$$

$$= \frac{112.78 \times 60}{42.41} = \mathbf{159.6\ \text{hp}}$$

Key **C**. The heat loss **adds** to the work required — the compressor must supply both the
enthalpy rise and what leaks away. (Unit twin: IBONG PIPE 412.)

---

## Second law, Carnot limits and the Otto cycle

### 67 — Carnot efficiency

$$\eta = 1 - \frac{T_L}{T_H} = 1 - \frac{293.15}{493.15} = \mathbf{40.56\ \%}$$

Key **D**.

### 69 — Source temperature from a Carnot engine's output

$$\eta = \frac{W}{Q_H} = \frac{20}{40} = 0.50 \;\Rightarrow\; T_H = \frac{T_L}{1-\eta} = \frac{299.15}{0.50} = 598.3\ \text{K} = \mathbf{325\ ^\circ C}$$

Key **D**.

### 70 — Carnot limit in Fahrenheit

Both temperatures to Rankine by adding 460:

$$\eta = 1 - \frac{740}{1860} = \mathbf{60.22\ \%}$$

Key **C**, exactly.

### 71 — Carnot between 1380 °C and 230 °C

$$\eta = 1 - \frac{503.15}{1653.15} = \mathbf{69.56\ \%}$$

Keyed **D** (69.32) — loose printing, but the only option in range. The 14,142 kJ per kWh is a
distractor; it describes the *actual* engine, not the Carnot limit.

### 73 — Heat supplied for a given work output

$$W = 1500\ \text{W}\cdot\text{hr} = 1.5 \times 3600 = 5400\ \text{kJ}, \qquad Q = \frac{W}{\eta} = \frac{5400}{0.45} = \mathbf{12{,}000\ \text{kJ}}$$

Key **B**, exactly.

### 85 — Efficiency from the two heat rates

$$\eta = 1 - \frac{Q_{out}}{Q_{in}} = 1 - \frac{20}{60} = \mathbf{66.7\ \%}$$

Key **C**.

### 86 — Carnot between 527 °C and 27 °C

$$\eta = 1 - \frac{300}{800} = \mathbf{62.5\ \%}$$

Key **B**. Note how clean the arithmetic goes when the reservoirs land on round kelvin figures —
that is usually the sign you have converted correctly.

### 66 — Otto efficiency from percent clearance

Clearance is 12 % of the **displacement**, so on a displacement of 1:

$$r = \frac{V_d + V_c}{V_c} = \frac{1.12}{0.12} = 9.33, \qquad \eta = 1 - \frac{1}{9.33^{0.4}} = 1 - 0.409 = \mathbf{59.1\ \%}$$

Keyed **D** (0.60). Read the clearance carefully: 12 % of *displacement* gives $r = 9.33$, while
12 % of *total* volume would give $r = 8.33$ and 56.6 %.

### 68 — Otto efficiency from bore, stroke and clearance

$$V_d = \frac{\pi}{4}(15)^2(48) = 8482\ \text{cm}^3, \qquad r = \frac{8482 + 2200}{2200} = 4.856$$

$$\eta = 1 - 4.856^{-0.4} = \mathbf{46.9\ \%}$$

Keyed **A** (46.2) — loosely printed, but the only option within range.

### 75 — Percent clearance from cycle performance

$$\eta = \frac{550}{1000} = 0.55 \;\Rightarrow\; r^{k-1} = \frac{1}{1-\eta} = 2.222 \;\Rightarrow\; r = 2.222^{2.5} = 7.36$$

$$c = \frac{1}{r-1} = \frac{1}{6.36} = \mathbf{15.72\ \%}$$

Key **D**, exactly. The chain runs backwards through the whole cycle: efficiency → compression
ratio → clearance.

### 76 — Work from efficiency and heat added

$$W = \eta Q_{in} = 0.54(400) = \mathbf{216\ \text{kJ}}$$

Key **A**.

### 77 — Heat rejected from efficiency and work

$$Q_{in} = \frac{W}{\eta} = \frac{700}{0.60} = 1166.7\ \text{kJ} \;\Rightarrow\; Q_{out} = 1166.7 - 700 = \mathbf{466.7\ \text{kJ}}$$

Key **A**.

### 79 — Temperature after expansion in an Otto cycle

Expansion runs through the same ratio as compression:

$$T_4 = \frac{T_3}{r^{k-1}} = \frac{1473.15}{10^{0.4}} = \frac{1473.15}{2.512} = 586.5\ \text{K} = \mathbf{313.3\ ^\circ C}$$

Key **D**. **Worth remembering:** card 91 in this same sheet asks the identical question and keys
4,081 °C, which matches no state in the cycle — this card is the correct one of the pair.

---

## Diesel, dual and Brayton cycles

The Diesel-cycle efficiency is the one formula in this group worth carrying:

$$\eta = 1 - \frac{1}{k\,r^{k-1}}\left[\frac{r_c^{\,k} - 1}{r_c - 1}\right]$$

The bracket is always greater than 1, which is why a Diesel cycle is always *less* efficient
than an Otto cycle of the same compression ratio — and why the gap widens as the cut-off ratio
grows (that is, as the engine is loaded harder).

### 89 — Diesel efficiency, $r = 8$, $r_c = 2.5$

$$8^{0.4} = 2.297, \qquad 2.5^{1.4} = 3.607$$

$$\eta = 1 - \frac{1}{1.4(2.297)}\left[\frac{3.607-1}{1.5}\right] = 1 - 0.3110(1.738) = \mathbf{46.0\ \%}$$

Key **C**.

### 90 — Heat rejected, $r = 6$, $r_c = 2$

$$6^{0.4} = 2.048, \qquad 2^{1.4} = 2.639$$

$$\eta = 1 - \frac{1}{1.4(2.048)}\left[\frac{1.639}{1}\right] = 0.4283$$

$$Q_{out} = Q_{in}(1-\eta) = 1500(0.5717) = \mathbf{857.6\ \text{kJ}}$$

Key **A**, exactly.

### 95 — Work from efficiency

$$W = \eta Q_{in} = 0.58(1600) = \mathbf{928\ \text{kJ/kg}}$$

Key **A**.

### 98 — Diesel efficiency, $r = 23$, $r_c = 2.25$

$$23^{0.4} = 3.505, \qquad 2.25^{1.4} = 3.112$$

$$\eta = 1 - \frac{1}{1.4(3.505)}\left[\frac{2.112}{1.25}\right] = 1 - 0.2038(1.690) = \mathbf{65.6\ \%}$$

Key **C**, exactly. (Duplicate: IBONG PIPE 607.)

### 99 — Dual (limited-pressure) cycle

$r = 23$, $p_1 = 100$ kPa, $T_1 = 25$ °C, pressure limited to 12 MPa, $q_{in} = 1500$ kJ/kg.

$$T_2 = 298.15(23)^{0.4} = 1045.5\ \text{K}, \qquad p_2 = 100(23)^{1.4} = 8064\ \text{kPa}$$

$$r_p = \frac{12{,}000}{8064} = 1.488 \;\Rightarrow\; T_3 = 1045.5(1.488) = 1555.7\ \text{K}$$

The constant-volume leg absorbs $c_v(T_3 - T_2) = 366$ kJ/kg, leaving 1134 kJ/kg for the
constant-pressure leg:

$$T_4 = T_3 + \frac{1134}{1.0045} = 2684\ \text{K} \;\Rightarrow\; r_c = \frac{2684}{1555.7} = 1.725$$

$$\eta = 1 - \frac{1}{r^{k-1}}\cdot\frac{r_p r_c^{\,k} - 1}{(r_p - 1) + k r_p (r_c - 1)} = \mathbf{0.687}$$

Key **A**. This is the pool's fullest cycle problem — every state has to be carried through.

### 101 — A three-process cycle

5 kg of air; 1-2 constant volume, 2-3 constant pressure, 3-1 isothermal.
$p_1 = 100$ kPa, $T_1 = 300$ K, $V_1/V_3 = 6$.

Since 3-1 is isothermal, $T_3 = T_1 = 300$ K, and since 2-3 is isobaric with $V_2 = V_1$:

$$T_2 = T_3 \frac{V_2}{V_3} = 300(6) = 1800\ \text{K}$$

Heat added on the constant-volume leg:

$$Q_{12} = mc_v \Delta T = 5(0.7186)(1500) = 5390\ \text{kJ}$$

Heat added on the isothermal leg 3-1 (the gas is compressed from $V_3$ to $V_1$… in the direction
that *absorbs* heat here):

$$Q_{31} = mRT\ln 6 = 5(0.287)(300)(1.7918) = 771\ \text{kJ}$$

$$Q_{added} = 5390 + 771 = \mathbf{6161\ \text{kJ}}$$

Keyed **A** (6141) — the difference is the $c_v$ used.

### 103 — Brayton efficiency, ratio 9

$$\eta = 1 - \frac{1}{r_p^{(k-1)/k}} = 1 - \frac{1}{9^{0.2857}} = 1 - 0.534 = \mathbf{46.62\ \%}$$

Key **C**, exactly.

### 107 — Brayton "compression ratio" read as a volume ratio

$$\eta = 1 - 10^{-0.4} = \mathbf{60.19\ \%}$$

Key **A**. Compare card 110 below, where the same number 10 is a *pressure* ratio and gives
48.21 % — the two readings differ by twelve points, so which ratio is meant matters more than
the arithmetic.

### 110 — Brayton with pressure ratio 10

$$\eta = 1 - \frac{1}{10^{0.2857}} = 1 - 0.518 = \mathbf{48.21\ \%}$$

Key **A**, exactly. **The inlet temperature and the 1000 °C maximum do not enter** — the ideal
Brayton efficiency depends on the pressure ratio alone. They are there to be ignored.

### 111 — Air-fuel ratio from a combustor energy balance

Air in at 227 °C and 40 m/s; products out at 1007 °C and 150 m/s; fuel 43,000 kJ/kg;
combustor efficiency 92 %.

Per kilogram of air, the energy the gas gains:

$$\Delta h \approx c_p \Delta T = 1.168(780) \approx 911\ \text{kJ/kg}, \qquad \Delta KE = \frac{150^2 - 40^2}{2000} = 10.45\ \text{kJ/kg}$$

$$\frac{A}{F} = \frac{43{,}000(0.92)}{911 + 10.45} \approx \mathbf{43.4}$$

Key **B**.

### 114 — Air flow from a gas turbine's heat input

Pressure ratio 8, limits 20 °C and 1000 °C, 200 kW into the high-temperature exchanger:

$$T_2 = 293.15(8)^{0.2857} = 531\ \text{K}$$

$$\dot m = \frac{\dot Q}{c_p (T_3 - T_2)} = \frac{200}{1.0045(1273.15 - 531)} = 0.268\ \text{kg/s} = \mathbf{966\ \text{kg/hr}}$$

Keyed **C** (970).

---

## Steam properties and steam processes

### 115 — Quality from entropy

At 180 °C: $s_f = 2.1396$, $s_{fg} = 4.4447$ kJ/kg·K.

$$x = \frac{s - s_f}{s_{fg}} = \frac{5.2 - 2.1396}{4.4447} = \mathbf{0.6886}$$

Key **B** (68.83 %).

### 116 — Internal energy of a two-phase system

The stem survived only as a fragment, but its twin (More Practice Solving 126) gives the state:

$$U = m_f u_f + m_g u_g = 4794(417.3) + 2.95(2506) = 2.008 \times 10^6\ \text{kJ}$$

Keyed **D** ($2\times10^6$ kJ). Note how completely the liquid dominates — the vapour is 2.95 kg
against 4,794 kg of water, and contributes well under a percent of the total.

### 117 — Mass of vapour in a fixed volume

Liquid: 1 kg at $v_f = 0.001101$ occupies 0.0011 m³, leaving 0.9989 m³ for the vapour:

$$m_g = \frac{0.9989}{0.3157} = \mathbf{3.16\ \text{kg}}$$

Key **D**. Using the whole 1 m³ gives 3.17 — the same answer here, but the habit matters when
the liquid fraction is larger.

### 118 — Heat rejected cooling superheated steam into the dome

At 2 MPa and 250 °C the steam is superheated ($T_{sat} = 212.4$ °C), $h_1 = 2902.5$ kJ/kg.
Cooling at constant pressure to $x = 0.5$:

$$h_2 = h_f + 0.5 h_{fg} = 908.8 + 945.4 = 1854.1\ \text{kJ/kg}$$

$$q = h_1 - h_2 = \mathbf{1048\ \text{kJ/kg}}$$

Key **C**. At constant pressure the heat is exactly the enthalpy change — no work term to carry.

### 119 — Work at constant pressure

$$w = p\,\Delta v = 1700(0.13796 - 0.09596) = 1700(0.042) = \mathbf{71.4\ \text{kJ/kg}}$$

Key **A**, exactly — and no steam table is needed at all, which is the point of the question.

### 120 — Internal energy change at constant pressure

$$\Delta u = \Delta h - p\,\Delta v = -787.4 + 900(0.0907) = \mathbf{-705.7\ \text{kJ/kg}}$$

Keyed **A** ($-703.2$) — steam-table rounding.

### 122 — Constant-volume heating out of the dome

At 121 °C, $v_g \approx 0.868$ m³/kg, so with 10 % moisture:

$$v_1 = 0.001 + 0.9(0.867) = 0.781\ \text{m}^3\text{/kg}$$

At 0.28 MPa the saturated vapour volume is only 0.646 m³/kg, so $v_1 > v_g$ and the state has
left the dome. The superheat table at 0.28 MPa reaches $v = 0.781$ m³/kg at about **206 °C**.

Key **C**. The step worth noticing is checking $v_1$ against $v_g$ *before* reaching for a
quality formula — the answer is superheated, so quality does not apply.

### 123 — Quality after constant-volume cooling

$$x = \frac{v - v_f}{v_g - v_f} = \frac{0.50 - 0.001043}{1.6940 - 0.001043} = \mathbf{0.2947}$$

Key **C**, exactly.

### 124 — Entropy change of an isothermal expansion

At 2.75 MPa and 316 °C, $s_1 = 6.657$; at 0.68 MPa and the same 316 °C, $s_2 = 7.373$ kJ/kg·K.

$$\Delta \dot S = \dot m \Delta s = 2.27(0.716) = \mathbf{1.63\ \text{kJ/min}\cdot\text{K}}$$

Key **A**. Isothermal does not mean isentropic — dropping the pressure at fixed temperature
spreads the molecules out and the entropy rises.

### 125 — Work of an isothermal expansion inside and out of the dome

At 200 °C with $s = 5.6105$ the steam is **wet**:

$$x_1 = \frac{5.6105 - 2.3309}{4.1014} = 0.800 \;\Rightarrow\; u_1 = 850.7 + 0.800(1744.7) = 2246\ \text{kJ/kg}$$

At 0.515 MPa and 200 °C it is superheated: $s_2 = 7.045$, $u_2 = 2642$ kJ/kg.

Reversible and isothermal, so $q = T\Delta s$:

$$q = 473.15(1.435) = 679\ \text{kJ/kg}, \qquad w = q - \Delta u = 679 - 396 = 283\ \text{kJ/kg}$$

$$W = 5(283) = \mathbf{1415\ \text{kJ}}$$

Key **D** (1408.2), within table interpolation.

### 126 — Quality after an isentropic expansion

$s_1 = 7.015$ kJ/kg·K at 2.1 MPa and 374 °C. At 93 °C, $s_f = 1.227$, $s_{fg} = 6.214$:

$$x_2 = \frac{7.015 - 1.227}{6.214} = \mathbf{0.9315}$$

Key **C**, exactly.

### 127 — Volume flow change through a nozzle

At 1.5 MPa and 288 °C: $v_1 = 0.1654$ m³/kg, $s_1 = 6.868$ kJ/kg·K. Isentropic to 0.96 MPa lands
near 233 °C with $v_2 = 0.2351$ m³/kg.

$$\Delta \dot V = \dot m (v_2 - v_1) = 0.454(0.0697) = \mathbf{0.0316\ \text{m}^3\text{/s}}$$

Key **A**.

### 128 — Stage efficiency of an irreversible expansion

Inlet 0.52 MPa, 300 °C: $h_1 = 3064$ kJ/kg, $s_1 = 7.442$ kJ/kg·K.
Actual exhaust is dry saturated at 0.012 MPa: $h_2 = h_g = 2591$ kJ/kg.

$$w_{actual} = 3064 - 2591 = 472\ \text{kJ/kg}$$

Ideal expansion to the same pressure at constant entropy:

$$x_{2s} = \frac{7.442 - 0.696}{7.389} = 0.913 \;\Rightarrow\; h_{2s} = 2384\ \text{kJ/kg}, \quad w_{ideal} = 680\ \text{kJ/kg}$$

$$\eta_{stage} = \frac{472}{680} = \mathbf{69.5\ \%}$$

Key **B**, exactly. The losses reappear as heat in the steam, which is why the *actual* exhaust
is drier (saturated) than the ideal one ($x = 0.913$).

### 129 — Entropy rise across a throttle

Throttling holds enthalpy: $h = 2971$ kJ/kg at both 1.4 MPa and 0.7 MPa.

$$\Delta s = s(0.7\ \text{MPa},\,h) - s_1 = 7.135 - 6.831 = \mathbf{0.30\ \text{kJ/kg}\cdot\text{K}}$$

Keyed **A** (0.31). Throttling is the textbook irreversible process — no work, no heat, and yet
entropy rises every time.

### 130 — Throttling calorimeter

The calorimeter conserves enthalpy. At 0.1 MPa with 20 degrees of superheat the steam sits at
119.6 °C with $h = 2715.5$ kJ/kg. Carrying that back to the 2 MPa pipe:

$$x = \frac{2715.5 - 908.8}{1890.7} = \mathbf{0.9556}$$

Key **D**, exactly. This *is* how pipe steam quality is measured in practice — throttle a sample
into superheat, where a thermometer and a pressure gauge fix the state.

### 131 — Enthalpy change of an isobaric steam-generating process

Isobaric and inside the dome means isothermal too, at $T_{sat}$ for 20 psia = 227.96 °F = 687.6 °R.
The stem sets $\Delta s = s_f = 0.3359$ Btu/lb·°R:

$$\Delta h = T\,\Delta s = 687.6(0.3359) = \mathbf{231\ \text{Btu/lb}}$$

Key **D**, positive because heat is being added. The printed $h_{fg} = 960.2$ is **not needed** —
it is there to tempt a quality calculation.

### 132 — Work of an adiabatic compression, from the tables

Saturated vapour at 110 °C: $u_1 = 2518.1$ kJ/kg, $s_1 = 7.2387$ kJ/kg·K. Reversible and
adiabatic means constant entropy, and at 1.6 MPa that entropy puts the steam near 400 °C in the
superheat region with $u_2 = 2951$ kJ/kg.

$$w = -(u_2 - u_1) = \mathbf{-433\ \text{kJ/kg}}$$

Key **C** — negative because the work goes into the steam.

---

## The Rankine cycle and plant equipment

### 133 — Power to overcome drag

$v = 80$ km/h = 22.22 m/s; air at 20 °C has $\rho = 1.204$ kg/m³:

$$F_d = 0.225 A \rho v^2 = 0.225(2)(1.204)(22.22)^2 = 268\ \text{N}, \qquad P = Fv = 268(22.22) = \mathbf{5.95\ \text{kW}}$$

Key **D**. Power goes as $v^3$ — doubling the speed costs eight times the power, which is the
whole reason for the question.

### 134 — Condenser cooling water in gpm

Steam in at 150 kPa, $x = 0.9$; out as saturated liquid:

$$h_{in} = 467.1 + 0.9(2226.5) = 2471\ \text{kJ/kg} \;\Rightarrow\; \dot Q = 2(2003.9) = 4008\ \text{kW}$$

$$\dot m_w = \frac{4008}{4.187(12)} = 79.8\ \text{kg/s} = 79.8\ \text{L/s} = \mathbf{1264\ \text{gpm}}$$

Key **D** (1274.48), within the rounding of $c_p$.

### 135 — Maximum boiler pressure a feed pump can reach

$$\dot W_{water} = 20(0.85) = 17\ \text{kW}$$

For an incompressible fluid $W = \dot m v\,\Delta p$, and at 40 °C $v = 0.001008$ m³/kg:

$$\Delta p = \frac{17}{2(0.001008)} = 8433\ \text{kPa} \;\Rightarrow\; p_2 = 8433 + 7.4 = \mathbf{8440\ \text{kPa}}$$

Key **C**. Pump efficiency **multiplies** here, because the 20 kW is what goes *into* the motor.

### 136 — Developed boiler horsepower

Feed at 5 MPa and 200 °C is compressed liquid, $h = 853.9$; steam at 5 MPa and 380 °C is
superheated, $h = 3144.8$ kJ/kg:

$$\dot Q = 10(2290.9) = 22{,}909\ \text{kW} \;\Rightarrow\; \frac{22{,}909}{9.8095} = \mathbf{2335\ \text{bhp}}$$

Key **D**. One boiler horsepower is 9.8095 kW — that is 34.5 lb of steam per hour from and at
100 °C, a definition worth carrying.

### 137 — Steam evaporated from output and factor of evaporation

$$\dot Q = \frac{5000}{0.65} = 7692\ \text{kW}, \qquad q_{per\ kg} = 1.2(2257) = 2708\ \text{kJ/kg}$$

$$\dot m = \frac{7692}{2708} = 2.840\ \text{kg/s} = \mathbf{10{,}225\ \text{kg/hr}}$$

Key **B**. The factor of evaporation is exactly the device for converting actual conditions to
the standard 2,257 kJ/kg.

### 138 — Rankine cycle efficiency

At 4 MPa and 400 °C: $h_1 = 3213.6$ kJ/kg, $s_1 = 6.769$ kJ/kg·K. Expanding to 1 atm:

$$x_2 = \frac{6.769 - 1.3026}{6.0568} = 0.9025 \;\Rightarrow\; h_2 = 2455\ \text{kJ/kg}, \quad w_t = 758\ \text{kJ/kg}$$

$$w_p = v\,\Delta p = 0.001043(3900) = 4.1\ \text{kJ/kg}, \qquad q_{in} = 3213.6 - 421.5 = 2792\ \text{kJ/kg}$$

$$\eta = \frac{758 - 4.1}{2792} = \mathbf{27.0\ \%}$$

Key **B**. The pump work is half a percent of the turbine work — small, but it belongs in both
the numerator *and* the feedwater enthalpy.

### 139 — Heat added, with the two efficiencies pulling opposite ways

$$w_t = 600(0.88) = 528\ \text{kJ/kg}, \qquad w_p = \frac{3}{0.75} = 4\ \text{kJ/kg}$$

$$q_{in} = \frac{528 - 4}{0.26} = \mathbf{2015\ \text{kJ/kg}}$$

Key **C**, exactly. **The turbine's efficiency multiplies its work; the pump's divides its own.**
A turbine delivers less than ideal, a pump demands more — get that backwards and you land on
option A.

### 140 — Enthalpy change of the feed

$$\Delta h = 1200 - h_f(75\ ^\circ C) = 1200 - 314.03 = \mathbf{886\ \text{kJ/kg}}$$

Key **D**. The printed answer is the per-kilogram value; the 15 kg is not used by the source.

### 141 — Net output of a Rankine system

$$w_{net} = 3300 - 25 = 3275\ \text{kJ/kg} \;\Rightarrow\; \dot W = 3(3275) = \mathbf{9825\ \text{kW}}$$

Key **D**, exactly.

### 142 — Cycle efficiency from the state points

$$w_t = 3126 - 2103 = 1023\ \text{kJ/kg}, \qquad q_{in} = 3126 - 233 = 2893\ \text{kJ/kg}$$

$$\eta = \frac{1023}{2893} = \mathbf{35.4\ \%}$$

Key **B**. The 82 % quality and the entropy are given only so you can check $h_2$ independently.

### 143 — Heat lost in the connecting pipe

$$\dot Q = \dot m\,\Delta h = 3.5(2900 - 2870) = \mathbf{105\ \text{kW}}$$

Key **A**. No work crosses a pipe, so the whole enthalpy drop is heat.

### 151 — Turbine output with a heat loss

$$\dot W = \dot m (h_1 - h_2) - \dot Q_{loss} = 10(3137 - 2675.5) - 10 = 4615 - 10 = \mathbf{4605\ \text{kW}}$$

Key **C**, exactly. Adding the loss gives 4,625 and forgetting it gives 4,615 — both of which
sit closer to the key than the other options, so the sign has to be got right deliberately.

---

## Fuels: gravity, heating value and volume correction

Three relations carry this whole group:

$$SG_{15.6} = \frac{141.5}{131.5 + ^\circ API}, \qquad Q_h = 41{,}130 + 139.6\,(^\circ API)\ \text{kJ/kg}$$

$$V_t = V_{15.6}\left[1 + 0.0007(t - 15.6)\right] \quad \text{(oil expands about 0.07 \% per °C)}$$

### 144 — Fuel cost per kWh

At 28 °API, $SG = 141.5/159.5 = 0.8872$. The 220 gal = 832.8 L measured at 28 °C shrink at the
purchase temperature:

$$V_{15.6} = 832.8\left[1 - 0.0007(28 - 15.6)\right] = 825.6\ \text{L}$$

$$\text{cost} = 825.6(15.50) = ₱12{,}797 \;\Rightarrow\; \frac{12{,}797}{4000} = \mathbf{₱3.20/kWh}$$

Key **C**.

### 145 — Day-tank volume

$$m = 750(0.75)(24) = 13{,}500\ \text{lb/day} = 6124\ \text{kg}$$

At 30 °API, $SG_{15.6} = 0.8762$; warming to 45 °C thins it:

$$SG_{45} = 0.8762\left[1 - 0.0007(45 - 15.6)\right] = 0.8581 \;\Rightarrow\; V = \frac{6124}{858.1} = \mathbf{7.14\ \text{m}^3}$$

Key **C**. The tank must be sized at the **hot** density — that is the whole point of naming an
ambient temperature.

### 146 — Heating value from density

$$SG = 0.8933 \;\Rightarrow\; ^\circ API = \frac{141.5}{0.8933} - 131.5 = 26.9$$

$$Q_h = 41{,}130 + 139.6(26.9) = 44{,}885\ \text{kJ/kg} = \mathbf{19{,}297\ \text{Btu/lb}}$$

Key **B** (dividing by 2.326 converts kJ/kg to Btu/lb).

### 147 — Density from heating value

$$^\circ API = \frac{45{,}038.8 - 41{,}130}{139.6} = 28.0 \;\Rightarrow\; SG_{15.6} = 0.8871$$

$$\rho_{30} = 0.8871\left[1 - 0.0007(30 - 15.6)\right] = \mathbf{0.878\ \text{kg/L}}$$

Key **D**. Note options B and D differ by one part in a thousand — the temperature correction is
the *only* thing that separates them.

### 148 — Fuel cost per day

The 940 L are measured at 30 °C but paid for at 15 °C:

$$V_{15} = 940\left[1 - 0.0007(30 - 15)\right] = 930.1\ \text{L} \;\Rightarrow\; \text{cost} = \mathbf{₱3720}$$

Key **C** (₱3,721.98). The API gravity is **not needed** — only the volume correction is.

### 149 — Days a storage tank will last

$$V = \pi(1)^2(3) = 9.425\ \text{m}^3, \qquad SG = \frac{141.5}{158.5} = 0.8927 \;\Rightarrow\; m = 8415\ \text{kg}$$

$$\frac{8415}{65} = 129.5\ \text{hr} = \mathbf{5.39\ \text{days}}$$

Key **B**.

### 150 — Specific gravity from heating value

$$^\circ API = \frac{44{,}899.2 - 41{,}130}{139.6} = 27.0 \;\Rightarrow\; SG = \frac{141.5}{158.5} = \mathbf{0.893}$$

Key **D**, exactly.

---

## Combustion

### 152 — Air for a stated mass of fuel

C₅H₈ has $M = 68$, so 0.17 kg is 0.0025 kmol.

$$O_2^{stoich} = 5 + \tfrac{8}{4} = 7\ \text{kmol}, \qquad O_2^{actual} = 1.4(7) = 9.8\ \text{kmol}$$

$$\text{air} = \frac{9.8}{0.21} = 46.67\ \text{kmol} = 46.67(28.97) = 1352\ \text{kg per kmol fuel}$$

$$m_{air} = 0.0025(1352) = \mathbf{3.38\ \text{kg}}$$

Key **A**, exactly.

### 153 — Actual air-fuel ratio from an Orsat analysis

Per 100 mol of dry products, the **nitrogen fixes the air** and the **carbon fixes the fuel**:

$$n_{air} = \frac{83.24}{0.79} = 105.4\ \text{mol} = 3039\ \text{kg (using } M = 28.84)$$

$$n_C = 12 + 1.75 = 13.75\ \text{mol} \;\Rightarrow\; n_{fuel} = \frac{13.75}{6} = 2.292\ \text{mol} = 206.3\ \text{kg}$$

$$\frac{A}{F} = \frac{3039}{206.3} = \mathbf{14.73}$$

Key **D**, exactly. **Warning:** the printed formula C₆H₁₈ is not a real hydrocarbon — six
carbons carry at most fourteen hydrogens — and the answer only reproduces if it is taken at face
value with $M = 90$. Read as octane the ratio would be 15.6.

### 154 — Molal air-fuel ratio

$$O_2 = 14 + \tfrac{30}{4} = 21.5, \quad \times 1.15 = 24.7 \;\Rightarrow\; \frac{24.7}{0.21} = \mathbf{117.7\ \text{mol air / mol fuel}}$$

Key **B**. The question asks for the **molal** ratio; the mass ratio would be about 20, which is
what options A and D are baiting.

### 155 — Air-fuel ratio from an ultimate analysis

$$\frac{A}{F}_{th} = 11.5C + 34.5\left(H - \frac{O}{8}\right) + 4.3S$$

$$= 11.5(0.71) + 34.5(0.04 - 0.00375) + 4.3(0.05) = 8.165 + 1.251 + 0.215 = 9.63$$

$$\frac{A}{F}_{actual} = 9.63(1.2) = \mathbf{11.56}$$

Key **A**, exactly. The nitrogen, ash and moisture take no part — the $O/8$ term is the oxygen
already in the fuel, which the air does not have to supply.

### 156 — Dulong's formula, and a units trap

$$HHV = 33{,}820C + 144{,}212\left(H - \frac{O}{8}\right) + 9304S$$

$$= 33{,}820(0.70) + 144{,}212(0.020625) + 9304(0.07) = 23{,}674 + 2974 + 651 = 27{,}300\ \text{kJ/kg}$$

The question asks for **Btu/lb**:

$$\frac{27{,}300}{2.326} = \mathbf{11{,}736\ \text{Btu/lb}}$$

Key **B**. **Watch option A** — 27,299.65 is the same answer left in kJ/kg, which is exactly the
mistake the option set is built to catch.

### 157 — Partial pressure of water vapour in the products

Per mol of fuel gas: water formed $= 0.68(2) + 0.32(3) = 2.32$ mol; oxygen needed
$= 0.68(2) + 0.32(3.5) = 2.48$ mol, so with 15 % excess the air is $2.852/0.21 = 13.58$ mol, of
which 10.73 is nitrogen, and 0.372 mol of oxygen passes through.

$$n_{total} = 1.32 + 2.32 + 0.372 + 10.73 = 14.74\ \text{mol}$$

$$p_v = \frac{2.32}{14.74}(101.325) = \mathbf{15.95\ \text{kPa}}$$

Key **D**. This **ignores the moisture the 27/21 °C air brings in** — counting it would raise the
answer to about 17.4 kPa, so the wet-bulb data belong to another part of the problem.

### 158 — Excess air from the flue-gas mass

C₁₂H₂₆ has $M = 170$ and needs 18.5 mol of oxygen:

$$\frac{A}{F}_{th} = \frac{18.5(32)}{0.232 \times 170} = 15.0$$

Mass is conserved, so 23 kg of flue gas per kg of fuel means 22 kg of air:

$$\text{excess} = \frac{22 - 15.0}{15.0} = \mathbf{46.7\ \%}$$

Key **A**.

### 159 — Volume change on burning benzene

$$\text{C}_6\text{H}_6 + 7.5\,\text{O}_2 \rightarrow 6\,\text{CO}_2 + 3\,\text{H}_2\text{O}, \qquad N_2 = 7.5\left(\tfrac{79}{21}\right) = 28.21\ \text{mol (unchanged)}$$

$$\text{reactants} = 1 + 7.5 + 28.21 = 36.71, \qquad \text{products} = 6 + 3 + 28.21 = 37.21$$

At the same pressure and temperature the volume follows the mole count:

$$\frac{0.5}{36.71} = \mathbf{1.36\ \%\ \text{increase}}$$

Key **A**.

### 160 — Air for one kilogram of octane

$$O_2 = 8 + \tfrac{18}{4} = 12.5\ \text{mol} \;\Rightarrow\; \text{air} = \frac{12.5}{0.21} = 59.52\ \text{mol} = 1724\ \text{kg per } 114\ \text{kg fuel}$$

$$\frac{A}{F} = \mathbf{15.1}$$

Key **C**, exactly. This is the number worth memorising — 15.1 for octane is quoted constantly,
and it anchors every "is this rich or lean" judgement.

### 161 — Mass of products from a stated fuel mass

C₁₆H₃₀, $M = 222$, needs 23.5 mol of oxygen:

$$\frac{A}{F}_{th} = \frac{23.5(32)}{0.232(222)} = 14.6, \qquad \frac{A}{F} = 1.3(14.6) = 18.98$$

Mass is conserved, so the products weigh fuel plus air:

$$m = 12(1 + 18.98) = \mathbf{240\ \text{kg}}$$

Keyed **D** (235.44) — 1.9 % below, which I cannot account for, but option D is the only value
within 13 %.

### 162 — Water formed by burning octane

$$\text{C}_8\text{H}_{18} + 12.5\,\text{O}_2 \rightarrow 8\,\text{CO}_2 + 9\,\text{H}_2\text{O} \;\Rightarrow\; 5(9) = \mathbf{45\ \text{kg-mol}}$$

Key **D**. The air quantity never enters — the **hydrogen in the fuel fixes the water**, full stop.

### 163 — Unburned oxygen with excess air

$$\text{CH}_3\text{OH} + 1.5\,\text{O}_2 \rightarrow \text{CO}_2 + 2\,\text{H}_2\text{O}$$

Thirty per cent excess is $0.30(1.5) = \mathbf{0.45}$ kg-mol, and with complete combustion all of
it passes through. Key **B**, exactly.

### 164 — Air-fuel ratio at 150 % excess air

$$O_2 = 2.5(18.5) = 46.25\ \text{mol} \;\Rightarrow\; \text{air} = \frac{46.25}{0.21} = 220.2\ \text{mol} = 6380\ \text{kg per } 170\ \text{kg fuel}$$

$$\frac{A}{F} = \mathbf{37.5}$$

Key **A**. The trap is reading "150 % excess" as "150 % of theoretical", which would give 22.5.

### 165 — Excess air from the product mass

$$\frac{A}{F}_{th} = \frac{24(32)}{0.232(224)} = 14.8, \qquad \frac{A}{F}_{actual} = 20 - 1 = 19$$

$$\text{excess} = \frac{19 - 14.8}{14.8} = \mathbf{28.6\ \%}$$

Keyed **A** (29.16), within the oxygen mass fraction used.

### 166 — Dulong in imperial units

$$HHV = 14{,}544(0.75) + 62{,}028(0.05 - 0.0075) + 4050(0.03) = 10{,}908 + 2636 + 122 = \mathbf{13{,}666\ \text{Btu/lb}}$$

Key **B**. Nitrogen, water and ash contribute nothing; option A is the answer with a decimal
slipped.

---

## Plant load factors, boilers and engine testing

### 167, 168, 169 — One situational problem in three parts

Header: load factor 58.50 %, capacity factor 40.95 %, use factor 45.20 %, reserve over peak
8,900 kW.

**Installed capacity.** Capacity factor over load factor is peak load over installed capacity:

$$\frac{CF}{LF} = \frac{40.95}{58.50} = 0.70 = \frac{P_{peak}}{P_{installed}}$$

With $P_{installed} = P_{peak} + 8900$ and $P_{peak} = 0.70 P_{installed}$:

$$0.30\,P_{installed} = 8900 \;\Rightarrow\; P_{installed} = \mathbf{29{,}667\ \text{kW}}$$

Card **167**, key **D**.

**Annual energy.** $P_{peak} = 0.70(29{,}667) = 20{,}767$ kW, so the average load is
$0.585(20{,}767) = 12{,}149$ kW:

$$E = 12{,}149 \times 8760 = \mathbf{106.4 \times 10^6\ \text{kW-hr}}$$

Card **168**, key **A**.

**Hours out of service.** The **use** factor divides by the hours actually *in service*, not by
all 8,760:

$$0.4520 = \frac{106.4\times10^6}{29{,}667\,h} \;\Rightarrow\; h = 7937\ \text{hr} \;\Rightarrow\; 8760 - 7937 = \mathbf{823\ \text{hr out}}$$

Card **169**, key **B**. That distinction — **capacity factor over all 8,760 hours, use factor
over hours in service** — is the whole point of the three-part problem.

### 170 — Percent rating of a water tube boiler

A water tube boiler rates one boiler horsepower per 0.91 m² of heating surface:

$$\text{rated} = \frac{500}{0.91} = 549.5\ \text{bhp} \;\Rightarrow\; \frac{933}{549.5} = \mathbf{169.8\ \%}$$

Key **A**.

### 171 — Developed boiler horsepower

$$\text{equivalent evaporation} = 0.73(1.12) = 0.8176\ \text{kg/s} \;\Rightarrow\; 0.8176(2257) = 1845\ \text{kW}$$

$$\frac{1845}{9.8095} = \mathbf{188.1\ \text{bhp}}$$

Key **B**. Options A and C are the same figure with the 100 dropped.

### 172 — Rate of evaporation from percent rating

$$\text{rated} = \frac{300}{0.91} = 329.7\ \text{bhp} \;\Rightarrow\; \text{developed} = 2(329.7) = 659.3\ \text{bhp} = 6468\ \text{kW}$$

$$\dot m = \frac{6468}{1.1(2257)} = 2.605\ \text{kg/s} = \mathbf{9378\ \text{kg/hr}}$$

Key **C**.

### 173 — Boiler efficiency from specific evaporation

$$\eta = \frac{(\text{sp. evap})(FE)(2257)}{\text{heating value}} = \frac{8(1.15)(2257)}{26{,}000} = \mathbf{79.9\ \%}$$

Key **D**.

### 174 — *Net* boiler efficiency

The auxiliaries take 2.5 MW = 9,000,000 kJ/hr:

$$\eta_{net} = \frac{24{,}827{,}500 - 9{,}000{,}000}{32{,}000{,}000} = \mathbf{49.46\ \%}$$

Key **A**. The **gross** efficiency, 77.6 %, is what you get by forgetting the auxiliaries — the
word "net" is doing all the work in this question.

### 175 — Days two boilers will run on a coal pile

$$\frac{150{,}000}{350 + 100} = 333.3\ \text{hr} = 13.9\ \text{days} \;\Rightarrow\; \mathbf{14}$$

Key **B**.

### 176 — Fuel in short tons per day

Steam per day: $995{,}000(24/5) = 4.776\times10^6$ lb.

$$m_{fuel} = \frac{4.776\times10^6 (1400 - 250)}{0.825(14{,}850)} = 448{,}313\ \text{lb} = \mathbf{224.16\ \text{short tons}}$$

Key **C**. Note the stem gives 5 hours of data and asks for a day — the 24/5 scaling is the first
step and easy to skip.

### 177 — Net station efficiency

$$\dot Q_{coal} = \frac{10\times10^6\ \text{kg}(6500)(4.187)}{86{,}400} = 3.15\times10^6\ \text{kW}$$

$$\eta = \frac{1.2\times10^6}{3.15\times10^6} = \mathbf{38\ \%}$$

Key **D**. (The 10 % internal load and 85 % generator efficiency would take the *net* station
efficiency lower still; the option set is built on the gross figure.)

### 178 — Hours two boilers will run on a bunker

Each boiler's fuel rate is $\dot m_s \cdot FE \cdot 2257 / (\eta \cdot HV)$, with the source's
7,600 kcal/kg = 31,821 kJ/kg:

$$\text{Boiler 1: } \frac{1600(1.2)(2257)}{0.65} = 6.667\times10^6\ \text{kJ/hr} \;\Rightarrow\; 209.5\ \text{kg/hr}$$

$$\text{Boiler 2: } \frac{1464(1.15)(2257)}{0.60} = 6.334\times10^6\ \text{kJ/hr} \;\Rightarrow\; 199.0\ \text{kg/hr}$$

$$\frac{94{,}000}{408.5} = \mathbf{230.1\ \text{hr}}$$

Key **C**.

### 179 — Air required by a steam generator

$$\dot Q_{steam} = 10(3034.8 - 125.79) = 29{,}090\ \text{kW} \;\Rightarrow\; \dot Q_{fuel} = \frac{29{,}090}{0.75} = 38{,}787\ \text{kW}$$

$$\dot m_{fuel} = \frac{38{,}787}{42{,}150} = 0.920\ \text{kg/s} \;\Rightarrow\; \dot m_{air} = 14(0.920) = 12.88\ \text{kg/s} = \mathbf{46{,}378\ \text{kg/hr}}$$

Key **D**.

### 180 — Boiler horsepower from evaporation

$$\dot Q = 20{,}000(2706.3 - 461.3) = 44.9\times10^6\ \text{kJ/hr} = 12{,}472\ \text{kW} \;\Rightarrow\; \frac{12{,}472}{9.8095} = \mathbf{1271\ \text{bhp}}$$

Key **A**. The coal rate and heating value belong to the *efficiency* part of the problem — they
are not needed for the rating.

### 181 — Fuel rate in kg/hr

$$SG_{26} = 0.8872\left[1 - 0.0007(26 - 15.6)\right] = 0.8807 \;\Rightarrow\; m = 650(0.8807) = 572\ \text{kg}$$

$$\frac{572}{24} = \mathbf{23.85\ \text{kg/hr}}$$

Key **A**.

### 182 — Steam flow of a small plant

$$w_{turbine} = 3500 - 2200 = 1300\ \text{kJ/kg} \;\Rightarrow\; \dot m = \frac{2800}{1300} = \mathbf{2.154\ \text{kg/s}}$$

Keyed **D** (2.145) — 0.4 % below, the difference being the feedwater-pump term the stem is
truncated before giving. The next option is 18 % away, so D is plainly intended.

### 183 — Utilization factor of a cogeneration plant

Everything useful over the heat in — and the heat in is recovered from the energy balance,
since what goes in must leave as work, process heat or rejection:

$$UF = \frac{40 + 50}{40 + 50 + 60} = \frac{90}{150} = \mathbf{60\ \%}$$

Key **B**. Compare the *thermal* efficiency, $40/150 = 27$ %: cogeneration's whole case is the
difference between those two numbers.

### 184 — Indicated engine efficiency

$$\text{IP} = \frac{60}{0.90} = 66.7\ \text{hp} = 49.71\ \text{kW}$$

Ideal Rankine expansion from saturated steam at 1,034 kPa ($h_g = 2779.3$, $s_g = 6.575$) to
124 kPa:

$$x_2 = \frac{6.575 - 1.374}{5.910} = 0.880 \;\Rightarrow\; h_2 = 2416\ \text{kJ/kg}, \quad w_{ideal} = 362.9\ \text{kJ/kg}$$

$$\dot W_{ideal} = 0.2045(362.9) = 74.2\ \text{kW} \;\Rightarrow\; \eta_i = \frac{49.71}{74.2} = \mathbf{67.0\ \%}$$

Keyed **C** (66.74), within steam-table interpolation. The four options are spaced one point
apart, so the tables have to be read carefully.

### 185 — Indicated horsepower of a double-acting engine

$$p_{mep} = 4.5\ \text{kg/cm}^2 = 441.3\ \text{kPa}, \qquad A = \frac{\pi(0.3)^2}{4} = 0.07069\ \text{m}^2$$

Double acting means **two** power strokes per revolution:

$$n = \frac{2(220)}{60} = 7.333\ \text{s}^{-1}, \qquad IP = pLAn = 441.3(0.47)(0.07069)(7.333) = 107.5\ \text{kW} = \mathbf{144.2\ \text{hp}}$$

Key **B**. **Watch options A and B** — they print the same number in kW and in hp, and only the
hp reading is right.

### 186 — Equivalent Rankine efficiency of a steam engine

At 2 MPa and 230 °C the steam is just superheated: $h_1 = 2847.7$, $s_1 = 6.4365$.

$$x_2 = \frac{6.4365 - 1.3026}{6.0568} = 0.848 \;\Rightarrow\; h_2 = 2331.4\ \text{kJ/kg}$$

$$\eta = \frac{2847.7 - 2331.4}{2847.7 - 417.5} = \frac{516.3}{2430.2} = \mathbf{21.25\ \%}$$

Key **B**. The steam consumption is not needed for an efficiency.

### 187 — Brake power through two efficiencies

$$\dot W_{ideal} = \frac{3000}{3600}(2600 - 2100) = 416.7\ \text{kW}$$

$$\dot W_{indicated} = 0.65(416.7) = 270.8\ \text{kW} \;\Rightarrow\; \dot W_{brake} = 0.90(270.8) = \mathbf{243.75\ \text{kW}}$$

Key **C**, exactly. Both efficiencies multiply, in that order: ideal → indicated → brake.

### 188 — Mechanical efficiency from an indicator card and a Prony brake

Head end: $mep = (1.96/3.5)(800) = 448$ psi on $\pi(18)^2/4 = 254.5$ in².
Crank end: $(1.86/3.5)(800) = 425.1$ psi on $254.5 - \pi(3.5)^2/4 = 244.9$ in².

$$IP = \frac{pLAN}{33{,}000}: \quad 1727 + 1577 = 3304\ \text{hp}$$

The stem is truncated before the brake reading; 6,400 lb on the 10 ft arm gives

$$BP = \frac{2\pi(250)(64{,}000)}{33{,}000} = 3046\ \text{hp} \;\Rightarrow\; \eta_m = \frac{3046}{3304} = \mathbf{92.19\ \%}$$

Key **C**. The recovered 6,400 lb is a round figure but is fitted to the answer, so this one is
graded weaker. Note the **crank end has less area** than the head end by the piston rod — that
is why the two cards give different meps and both must be counted.

### 189 — Brake power from brake thermal efficiency

$$\dot Q = \frac{750}{3600}(2800 - 450) = 489.6\ \text{kW} \;\Rightarrow\; \dot W = 0.10(489.6) = \mathbf{48.96\ \text{kW}}$$

Key **C**.

### 190 — Steam rate per kilowatt-hour

$$w_{actual} = 1200(0.75) = 900\ \text{kJ/kg} \;\Rightarrow\; \frac{3600}{900} = \mathbf{4.0\ \text{kg/kW-hr}}$$

Key **C**, exactly. The 4,300 kW capacity is not needed — **steam rate per kW-hr is independent
of plant size**, which is what makes it a useful figure of merit.

### 191 — Condenser cooling water flow

$$\dot Q = 12(2670 - 260) = 28{,}920\ \text{kW} \;\Rightarrow\; \dot m_w = \frac{28{,}920}{4.187(15)} = \mathbf{460.5\ \text{kg/s}}$$

Key **C**. Note the ratio: 38 kg of cooling water for every kilogram of steam.

### 192 — Effectiveness (second-law efficiency) of a turbine

At 350 kPa and 240 °C: $h_2 = 2945.5$ kJ/kg, $s_2 = 7.4065$ kJ/kg·K.

$$w_{actual} = 3239.3 - 2945.5 = 293.8\ \text{kJ/kg}$$

The **availability** lost is the actual work plus the irreversibility $T_0\Delta s$:

$$\Delta\Psi = w + T_0(s_2 - s_1) = 293.8 + 288.15(0.3917) = 406.7\ \text{kJ/kg}$$

$$\varepsilon = \frac{293.8}{406.7} = \mathbf{72.2\ \%}$$

Key **B**. The entropy *rise* is what separates effectiveness from plain isentropic efficiency —
this is the pool's one genuine availability problem.

### 193 — Heat exchanger exit temperature

$$R = \frac{8.3143}{28} = 0.2969, \qquad c_p = \frac{kR}{k-1} = \frac{1.32(0.2969)}{0.32} = 1.225\ \text{kJ/kg}\cdot\text{K}$$

$$\dot Q = 0.80(1.225)(80) = 78.4\ \text{kW} \;\Rightarrow\; \Delta T_w = \frac{78.4}{0.50(4.187)} = 37.4\ \text{K}$$

$$t_{out} = 14 + 37.4 = \mathbf{51.4\ ^\circ C}$$

Key **D**. The molecular weight and $k$ are there to make you build $c_p$ from scratch.

### 194 — Turbine work at 90 % stage efficiency

$$x_{2s} = \frac{7.1218 - 1.0910}{6.5029} = 0.9274 \;\Rightarrow\; h_{2s} = 340.49 + 0.9274(2305.4) = 2478.5\ \text{kJ/kg}$$

$$w = 0.90(3550.3 - 2478.5) = \mathbf{964.6\ \text{kJ/kg}}$$

Key **C**, exactly.

### 195 — Actual exhaust enthalpy

$$x_{2s} = \frac{6.9486 - 0.8320}{7.0766} = 0.8643 \;\Rightarrow\; h_{2s} = 2289.8\ \text{kJ/kg}, \quad w_{ideal} = 1241.1\ \text{kJ/kg}$$

$$h_2 = h_1 - 0.92(1241.1) = 3530.9 - 1141.8 = \mathbf{2389.1\ \text{kJ/kg}}$$

Key **B**. The answer is the **actual** exhaust enthalpy, which is *higher* than the isentropic
one — the losses reappear as heat in the steam.

### 196 — Willan's line at part load

$$\dot m = 5.5(0.73 \times 6000) + 3200 = 24{,}090 + 3200 = \mathbf{27{,}290\ \text{kg/hr}}$$

Key **A**, exactly.

### 202 — Steam *rate* from a Willan's line

Slope and intercept from the two given points:

$$a = \frac{700{,}000 - 22{,}000}{150{,}000} = 4.52\ \text{kg/kW-hr}, \qquad b = 22{,}000\ \text{kg/hr}$$

At 75 % load (112,500 kW):

$$\dot m = 4.52(112{,}500) + 22{,}000 = 530{,}500\ \text{kg/hr} \;\Rightarrow\; \text{steam rate} = \frac{530{,}500}{112{,}500} = \mathbf{4.72\ \text{kg/kW-hr}}$$

Key **B**. **The rate is not the slope** — the no-load term is still being carried, which is why
part-load steam rates are always worse than the slope suggests.

### 203 — Half-load consumption

$$\dot m_{full} = 5.5(10{,}000) = 55{,}000, \quad \dot m_0 = 5500 \;\Rightarrow\; a = \frac{49{,}500}{10{,}000} = 4.95$$

$$\dot m = 4.95(5000) + 5500 = \mathbf{30{,}250\ \text{kg/hr}}$$

Key **A**, exactly.

### 204 — Sixty per cent load

$$a = \frac{30{,}000 - 3000}{5000} = 5.4 \;\Rightarrow\; \dot m = 5.4(3000) + 3000 = \mathbf{19{,}200\ \text{kg/hr}}$$

Key **B**, exactly.

### 201 — Actual enthalpy after expansion, imperial

$$x_{2s} = \frac{1.5466 - 0.3359}{1.3963} = 0.8671 \;\Rightarrow\; h_{2s} = 196.3 + 0.8671(960.2) = 1028.8\ \text{Btu/lb}$$

$$h_2 = 1199.3 - 0.8(170.5) = \mathbf{1062.9\ \text{Btu/lb}}$$

Key **D**. **Watch option C** — 1,028.7 is the *isentropic* enthalpy, which is what you get by
forgetting to apply the efficiency at all.

---

## Geothermal plants

The pattern in all four: the **flash quality fixes the well flow**, and the well flow times the
ground-water enthalpy is the energy the plant is charged with.

### 197 — Overall efficiency

$$\dot m_{well} = \frac{20}{0.25} = 80\ \text{kg/s} \;\Rightarrow\; \dot Q = 80(750) = 60{,}000\ \text{kW}$$

$$\eta = \frac{10{,}000}{60{,}000} = \mathbf{16.67\ \%}$$

Key **C**, exactly.

### 199 — Steam to the turbine

$$\dot m_{steam} = 46(0.12) = \mathbf{5.52\ \text{kg/s}}$$

Key **A**. Only the vapour fraction goes forward; the liquid is reinjected.

### 200 — Efficiency with options half a point apart

$$\dot m_{well} = \frac{27}{0.23} = 117.4\ \text{kg/s} \;\Rightarrow\; \dot Q = 117.4(730) = 85{,}696\ \text{kW}$$

$$\eta = \frac{13{,}000}{85{,}696} = \mathbf{15.17\ \%}$$

Key **C**. All four options sit within 0.6 percentage points, so nothing can be rounded early.

### 198 — Well flow of a single-flash plant

Water at 204 °C has $h_f = 870.4$ kJ/kg. Flashing to 1.04 MPa ($h_f = 770.2$, $h_{fg} = 2009.3$):

$$x = \frac{870.4 - 770.2}{2009.3} = 0.0499$$

The separated steam leaves dry at $h = 2779.5$, $s = 6.573$; expanding to 0.034 MPa:

$$x_{2s} = 0.831 \;\Rightarrow\; h_{2s} = 2238\ \text{kJ/kg}, \quad w_{ideal} = 541\ \text{kJ/kg}, \quad w = 0.85(541) = 460\ \text{kJ/kg}$$

$$\dot m_{steam} = \frac{40{,}000}{460} = 86.9\ \text{kg/s} \;\Rightarrow\; \dot m_{well} = \frac{86.9}{0.0499} \approx \mathbf{1740\ \text{kg/s}}$$

Key **C** (1725.31), within one per cent. Note the scale: **twenty tonnes of well water a second
for 40 MW** — the 5 % flash fraction is what makes geothermal plants so large.

---

## Chimneys and draught

### 205 — Mass of gas entering the chimney

Mass in equals mass out; the ash stays behind:

$$\dot m_{gas} = 2400(0.90) + 2400(15) = 2160 + 36{,}000 = \mathbf{38{,}160\ \text{kg/hr}}$$

Key **B**.

### 206 — Chimney height for a given draught

$$\Delta p = (\rho_{air} - \rho_{gas})gH \;\Rightarrow\; H = \frac{260}{(1.167 - 0.75)(9.8066)} = \mathbf{63.6\ \text{m}}$$

Key **B**.

### 207 — Chimney diameter

$$\rho = \frac{p}{RT} = \frac{97}{0.287(298.15)} = 1.134\ \text{kg/m}^3 \;\Rightarrow\; \dot V = \frac{53{,}000/3600}{1.134} = 12.99\ \text{m}^3\text{/s}$$

$$A = \frac{12.99}{5} = 2.597\ \text{m}^2 \;\Rightarrow\; D = \mathbf{1.82\ \text{m}}$$

Key **A**.

### 208 — Chimney diameter with a flue-gas molecular weight

$$\dot m = 3000(1 - 0.11 + 15.5)/3600 = 13.66\ \text{kg/s}, \qquad R = \frac{8.3143}{30} = 0.2771$$

$$\rho = \frac{98.2}{0.2771(558.15)} = 0.635\ \text{kg/m}^3 \;\Rightarrow\; A = \frac{13.66}{0.635(8.5)} = 2.53\ \text{m}^2, \quad D = \mathbf{1.795\ \text{m}}$$

Key **A**.

---

## Internal combustion engines

### 209 — Efficiency from a dynamometer test

$$\dot W = T\omega = 2.5\left(\frac{2\pi(600)}{60}\right) = 157.1\ \text{kW}, \qquad \dot Q = \frac{40(43{,}300)}{3600} = 481.1\ \text{kW}$$

$$\eta = \frac{157.1}{481.1} = \mathbf{32.65\ \%}$$

Key **B**.

### 210 — Otto efficiency when the clearance is given as a *rate*

The clearance figure is 0.0527 **m³/s**, so the displacement must be a rate too:

$$V_d = \frac{\pi(0.4)^2}{4}(0.45) = 0.056549\ \text{m}^3 \;\Rightarrow\; \dot V_d = 0.056549\left(\frac{375}{60}\right) = 0.35343\ \text{m}^3\text{/s}$$

$$r = \frac{0.35343 + 0.0527}{0.0527} = 7.71 \;\Rightarrow\; \eta = 1 - 7.71^{-0.4} = \mathbf{55.8\ \%}$$

Key **A**. A four-stroke fires once every two revolutions, hence 375 cycles a minute at 750 rpm.

### 211 — Fuel rate

$$SG = \frac{141.5}{156.5} = 0.9042 \;\Rightarrow\; m = 240(0.9042) = 217\ \text{kg}$$

900 kW-hr from a 3 MW engine takes 0.30 hr = 1,080 s:

$$\dot m = \frac{217}{1080} = \mathbf{0.20\ \text{kg/s}}$$

Key **A**.

### 212 — Displacement per brake kilowatt

$$V_d = \frac{\pi(0.20)^2}{4}(0.35)(4) = 0.043982\ \text{m}^3 \;\Rightarrow\; \dot V_d = 0.043982(125) = 5.498\ \text{m}^3\text{/min}$$

$$\frac{5.498}{160} = \mathbf{0.0344\ \text{m}^3\text{/min-kW}}$$

Key **D**. The trap is using all 250 rev/min, which doubles the answer.

### 213 — Kilowatts registered per horsepower delivered

$$8.5\ \text{hp} = 6.34\ \text{kW at the shaft} \;\Rightarrow\; \text{metered} = \frac{6.34}{0.70} = 9.06\ \text{kW}$$

$$\frac{9.06}{8.5} = \mathbf{1.07\ \text{kW/hp}} \;\rightarrow\; \text{option A}$$

Keyed **A**, graded weaker because the stem's wording is garbled and the reading is inferred.

### 214 — Indicated thermal efficiency, working back from the switchboard

One barrel = 158.99 L; at 25 °API ($SG = 0.9042$) that is 143.8 kg with
$Q_h = 41{,}130 + 139.6(25) = 44{,}620$ kJ/kg:

$$Q_{fuel} = 143.8(44{,}620) = 6{,}414{,}600\ \text{kJ per } 550\ \text{kW-hr}$$

Now walk backwards through the machine:

$$550\ \text{kW-hr} = 1{,}980{,}000\ \text{kJ} \xrightarrow{\ \div\,0.90\ } 2{,}200{,}000\ \text{kJ at the brake} \xrightarrow{\ \div\,0.83\ } 2{,}650{,}600\ \text{kJ indicated}$$

$$\eta_i = \frac{2{,}650{,}600}{6{,}414{,}600} = \mathbf{41.33\ \%}$$

Key **B**. Both efficiencies **divide** here, because we are moving from output back toward the
cylinder.

### 215 — Brake mean effective pressure

$$\dot V_d = \frac{\pi(0.22)^2}{4}(0.28)(4)(3.125) = 0.13305\ \text{m}^3\text{/s}$$

$$T = 115(9.8066)(1.00) = 1127.8\ \text{N·m} \;\Rightarrow\; BP = \frac{2\pi(375)(1127.8)}{60} = 44.28\ \text{kW}$$

$$bmep = \frac{44{,}281}{0.13305} = \mathbf{332.8\ \text{kPa}}$$

Key **B**. The indicated mep of 500 kPa and the fuel data belong to the other parts — and note
$332.8/500 = 67$ %, a believable mechanical efficiency, which is the sanity check.

### 216 — Indicated and brake power of a double-acting two-stroke

$$A_{head} = \frac{\pi(0.75)^2}{4} = 0.44179\ \text{m}^2, \qquad A_{crank} = 0.44179 - \frac{\pi(0.24)^2}{4} = 0.39655\ \text{m}^2$$

A double-acting **two-stroke** fires both ends once per revolution, so at 120 rpm each end sees
2 power strokes a second. Per cylinder:

$$600(1.45)(0.44179)(2) + 500(1.45)(0.39655)(2) = 768.7 + 575.0 = 1343.7\ \text{kW}$$

$$IP = 12(1343.7) = 16{,}124\ \text{kW}$$

The keyed 12,900 is **exactly 80 %** of that, so the truncated stem gives a mechanical efficiency
of 80 % and asks for **brake** power. Key **C**, graded weaker because the 80 % is recovered
from the answer.

### 217 — Output of a diesel plant

$$Q_h = 41{,}130 + 139.6(25) = 44{,}620\ \text{kJ/kg} \;\Rightarrow\; \dot Q = 0.08(44{,}620) = 3569.6\ \text{kW}$$

$$\dot W = 3569.6(0.80)(0.96) = \mathbf{2741.5\ \text{kW}}$$

Key **A**.

### 218 — Indicated power of a four-stroke

$$\dot V_d = \frac{\pi(0.20)^2}{4}(0.25)(4)\left(\frac{500}{60}\right) = 0.031416(8.333) = 0.2618\ \text{m}^3\text{/s}$$

$$IP = p\,\dot V_d = 350(0.2618) = \mathbf{91.63\ \text{kW}}$$

Key **D**. The other three options are this figure times 1.25, 2 and 2.5 — the errors of using
all 1,000 rev/min or the wrong cylinder count.

### 219 — Brake thermal efficiency from a Prony brake

$$BP = \frac{2\pi N F L}{60} = \frac{2\pi(2000)(180)(1.25)}{60} = 47.12\ \text{kW}, \qquad \dot Q = \frac{14(53{,}000)}{3600} = 206.1\ \text{kW}$$

$$\eta_b = \frac{47.12}{206.1} = \mathbf{0.2286}$$

Key **D**. The cylinder count and stroke cycle are not needed — a Prony brake measures the shaft
directly.

### 221 — Horsepower-hours generated

$$m = 400(0.860) = 344\ \text{kg} \;\Rightarrow\; Q = 344(42{,}500) = 14.62\times10^6\ \text{kJ}$$

$$W = 0.35(14.62\times10^6) = 5.117\times10^6\ \text{kJ} = 1421\ \text{kW-hr} = \mathbf{1906\ \text{hp-hr}}$$

Key **D**.

### 222 — Brake power from fuel and efficiency

$$Q_h = 41{,}130 + 139.6(25) = 44{,}620\ \text{kJ/kg} \;\Rightarrow\; \dot Q = \frac{40(44{,}620)}{3600} = 495.8\ \text{kW}$$

$$\dot W = 0.35(495.8) = \mathbf{173.5\ \text{kW}}$$

Key **B**.

### 223 — Fuel heat from torque

$$BP = T\omega = 5\left(\frac{2\pi(1800)}{60}\right) = 942.5\ \text{kW} \;\Rightarrow\; \dot Q = \frac{942.5}{0.31} = \mathbf{3040\ \text{kW}}$$

Key **B**.

### 224 — Derating for altitude

Power falls with the air the engine can breathe, so it scales with the **pressure ratio**:

$$P_2 = 500\left(\frac{93}{101.3}\right) = \mathbf{459\ \text{kW}}$$

Key **C**, exactly. Both the temperatures and the mechanical efficiency **cancel** — they are
distractors, and adding a temperature correction would only move it to about 462 kW.

### 225 — Brake thermal efficiency of a gas engine

$$\dot V = 50(10) = 500\ \text{ft}^3\text{/hr} = 14.16\ \text{m}^3\text{/hr} \;\Rightarrow\; \dot Q = 14.16(33{,}700) = 132.5\ \text{kW}$$

$$\eta = \frac{50(0.7457)}{132.5} = \mathbf{28.1\ \%}$$

Key **A**.

### 226 — The same dynamometer test on a different heating value

$$\eta = \frac{157.1}{40(44{,}000)/3600} = \frac{157.1}{488.9} = \mathbf{32.13\ \%}$$

Key **B**. The source page prints this same problem with 43,300 kJ/kg — that is card 209, keyed
32.65 % — so the two cards are consistent, each with its own fuel.

### 227 — Derating a gas engine for altitude

$$p = 101.325\left(1 - 2.2557\times10^{-5}(1981.2)\right)^{5.2559} = 79.7\ \text{kPa}$$

$$P = 2.81\left(\frac{79.7}{101.325}\right) = \mathbf{2.21\ \text{MW}}$$

Key **B**, within the atmosphere model used.

### 228 — Waste-heat recovery boiler

$$\dot Q = 6(1.0045)(954 - 343) = 3682\ \text{kW}, \qquad \Delta h_{steam} = 2796 - 436 = 2360\ \text{kJ/kg}$$

$$\dot m = \frac{3682}{2360} = \mathbf{1.56\ \text{kg/s}}$$

Keyed **C** (1.55).

### 229 — Water flow through a water brake

$$\dot m = \frac{90}{4.187(12)} = 1.791\ \text{kg/s} = \mathbf{107.5\ \text{kg/min}}$$

Key **A**. A water brake turns all the shaft power into heat in the water — that is how it
absorbs.

### 231 — Brake thermal efficiency from specific fuel consumption

$$\dot m_f = 0.28(170) = 47.6\ \text{kg/hr} \;\Rightarrow\; \dot Q = \frac{47.6(43{,}912)}{3600} = 580.6\ \text{kW}$$

$$\eta = \frac{170}{580.6} = \mathbf{29.28\ \%}$$

Key **C**. The bore, stroke and speed are not needed.

### 232 — The Morse test

All six firing: $BP = 2\pi(1800)(163.5)/60 = 30.82$ kW.
With one cut out: $2\pi(1800)(133)/60 = 25.07$ kW.

$$IP_{one\ cylinder} = 30.82 - 25.07 = 5.75\ \text{kW} \;\Rightarrow\; IP_{engine} = 6(5.75) = \mathbf{34.5\ \text{kW}}$$

Key **C**. **Why the test works:** the friction does not change when a cylinder stops firing —
it is still being dragged round — so the drop in brake power is pure *indicated* power.

### 233 — Efficiency over a ten-minute run

$$W = 25(600) = 15{,}000\ \text{kJ}, \qquad Q = 1.25(43{,}000) = 53{,}750\ \text{kJ} \;\Rightarrow\; \eta = \mathbf{27.9\ \%}$$

Key **B**.

### 234 — Power from a cold-air Otto model

$$\eta = 1 - 8^{-0.4} = 0.5647 \;\Rightarrow\; w = 0.5647(2000) = 1129\ \text{kJ/kg}$$

The engine takes 2 L of air per revolution, which at 1.2 kg/m³ is 0.0024 kg:

$$\dot m = 0.0024\left(\frac{2500}{60}\right) = 0.10\ \text{kg/s} \;\Rightarrow\; P = 1129(0.10) = 112.9\ \text{kW} = \mathbf{151.4\ \text{hp}}$$

Key **D**.

### 235 — Heat input to a Diesel cycle

$$\eta = 1 - \frac{1}{1.4}(15)^{-0.4}\left[\frac{2.5^{1.4}-1}{1.5}\right] = 1 - 0.7143(0.3385)(1.7378) = 0.5798$$

$$\dot Q = \frac{300(0.7457)}{0.5798} = \mathbf{386\ \text{kJ/s}}$$

Key **B**.

### 236 — Brake mean effective pressure, eight cylinders

$$T = 120(9.8066)(1.016) = 1196\ \text{N·m} \;\Rightarrow\; BP = \frac{2\pi(1200)(1196)}{60} = 150.3\ \text{kW}$$

$$\dot V_d = \frac{\pi(0.1524)^2}{4}(0.2286)(8)(10) = 0.3336\ \text{m}^3\text{/s} \;\Rightarrow\; bmep = \frac{150{,}290}{0.3336} = \mathbf{450.5\ \text{kPa}}$$

Key **A**.

### 237 — Indicated versus brake thermal efficiency

$$IP = 250 + 25 = 275\ \text{kW}, \qquad \dot Q = 0.018(44{,}000) = 792\ \text{kW} \;\Rightarrow\; \eta_i = \frac{275}{792} = \mathbf{0.347}$$

Key **C**. Option B, 0.333, is the **brake** thermal efficiency — the distinction is the whole
question.

### 238 — Volumetric efficiency

$$\dot V_d = \frac{\pi(0.085)^2}{4}(0.095)(6)\left(\frac{2000}{2}\right) = 3.234\ \text{m}^3\text{/min}$$

$$\eta_v = \frac{2.0}{3.234} = \mathbf{0.62}$$

Key **D**.

---

## Hydroelectric plants

### 239 — Headwater elevation

The loss is 5 % of the **gross** head, so the net is 95 % of it:

$$H_{gross} = \frac{27}{0.95} = 28.421\ \text{m} \;\Rightarrow\; 480 + 28.421 = \mathbf{508.421\ \text{m}}$$

Key **C**. Option A is what you get by taking the loss off the *net* head instead.

### 240 — Water power

$$H_{net} = (195-160)(0.96) = 33.6\ \text{m} \;\Rightarrow\; P = \gamma Q H = 9.81(10)(33.6) = \mathbf{3296.2\ \text{kW}}$$

Key **C**.

### 241 — Specific speed

$$N_s = \frac{N\sqrt{P}}{H^{1.25}} = \frac{450\sqrt{1850}}{30^{1.25}} = 275.7\ \text{(metric, kW)} \;\Rightarrow\; \frac{275.7}{3.813} = \mathbf{72.3}$$

Keyed **C** (72.41 rpm). **Which unit system the specific speed is quoted in matters** — the
metric-kW and English-hp values differ by the factor 3.813, and this sheet uses the English one.

### 242 and 252 — Net head at a Francis turbine

The net head is the sum of the three heads at the gauge point:

$$H = \frac{p}{\gamma} + z + \frac{v^2}{2g}$$

Card **242**: $400/9.81 + 3 + 64/19.62 = 40.78 + 3 + 3.26 = \mathbf{47.0}$ m — key **D**.
Card **252**: $385/9.81 + 3.5 + 81/19.62 = 39.25 + 3.5 + 4.13 = \mathbf{46.9}$ m — key **C**.

### 243 — Turbine power with friction *and* exit kinetic energy

Water leaves the blades at 4.75 m/s (from the source page):

$$P_{water} = 9.81(0.85)(65) = 542.0\ \text{kW}$$

$$P_{friction} = \frac{2\pi(170)(540)}{60} = 9.61\ \text{kW}, \qquad P_{KE} = \tfrac{1}{2}(850)(4.75)^2 = 9.59\ \text{kW}$$

$$P = 542.0 - 9.61 - 9.59 = \mathbf{522.8\ \text{kW}}$$

Key **C**, exactly. Compare card 254 below, which is the same problem **without** an exit
velocity — so its answer is the simple difference.

### 254 — The same problem without the kinetic-energy term

$$P = 9.81(0.85)(70) - \frac{2\pi(160)(545)}{60} = 583.7 - 9.13 = \mathbf{574.6\ \text{kW}}$$

Key **B**, exactly.

### 244 — Penstock diameter and power, Pelton

$$h_f = 0.15(31) = 4.65\ \text{m} \;\Rightarrow\; H_{net} = 26.35\ \text{m}, \qquad v = \sqrt{2gH} = 22.74\ \text{m/s}$$

Morse's friction formula $h_f = 2fLv^2/(gD)$ then fixes the pipe:

$$D = \frac{2(0.00093)(80)(517.0)}{9.81(4.65)} = \mathbf{1.686\ \text{m}}$$

$$A = 2.233\ \text{m}^2, \quad Q = Av = 50.8\ \text{m}^3\text{/s}, \quad P = 9.81(50.8)(26.35) = \mathbf{13{,}122\ \text{kW}}$$

Key **D** on both figures. The trick is that for a Pelton wheel the **jet velocity** $\sqrt{2gH}$
is also the penstock velocity used in the friction formula.

### 253 — Penstock diameter alone

$$v = \sqrt{2g(30-5)} = 22.15\ \text{m/s} \;\Rightarrow\; D = \frac{2(0.00093)(85)(490.5)}{9.81(5)} = \mathbf{1.58\ \text{m}}$$

Key **C**.

### 245 — Annual energy of a proposed site

$$Q = 4(0.5)(5.5) = 11\ \text{m}^3\text{/s}, \qquad H_{net} = 120(0.96) = 115.2\ \text{m}$$

$$P_{water} = 9.81(11)(115.2) = 12{,}431\ \text{kW}$$

Over 350 days that is 104.4 million kW-hr at 100 %; the keyed **73,304,488** is exactly 70.2 %
of it — the printed 90 % generator efficiency times a turbine efficiency of **78 %**, which the
truncated stem does not give. Key **D**, graded weaker.

### 247 — Maximum plant output

$$P = \gamma Q H \eta_t \eta_g = 9.81(25)(39)(0.86)(0.92) = \mathbf{7567.6\ \text{kW}}$$

Key **A**.

### 248 — Output with friction, leakage and generator losses

$$P = 9.81(2.50 - 0.02)(190 - 8) = 9.81(2.48)(182) = 4428\ \text{kW}$$

$$4428 - 65 = 4363\ \text{kW} \;\Rightarrow\; 0.96(4363) = \mathbf{4188\ \text{kW}}$$

Key **B**. Three separate losses, each subtracted in its own way: head loss off the head, leakage
off the flow, friction as a power, generator as a fraction.

### 249 — Maximum power from a river

$$Q = 40(5)(1.5) = 300\ \text{m}^3\text{/s} \;\Rightarrow\; P = Q\,\Delta p = 300(320) = \mathbf{96{,}000\ \text{kW}} = 96\ \text{MW}$$

Key **C**, exactly. Pressure times volume flow **is** power — no need to convert to a head first.

### 250 — Maximum power from specific speed

$$N_s(\text{metric}) = 75(3.813) = 286 \;\Rightarrow\; P = \left(\frac{286\,H^{1.25}}{N}\right)^2 = \left(\frac{286(64.42)}{450}\right)^2 = 1676\ \text{kW}$$

$$P_{gen} = 0.96(1676) = \mathbf{1609\ \text{kW}}$$

Keyed **A** (1610).

### 255 — Net head from annual consumption

$$\bar P = \frac{52{,}650{,}000}{8760} = 6010\ \text{kW}, \qquad Q = \frac{1665}{60} = 27.75\ \text{m}^3\text{/s}$$

$$H = \frac{6010}{9.81(27.75)(0.65)} = \mathbf{34.0\ \text{m}}$$

Key **D**.

### 256 — Power from a catchment area

$$V_{annual} = 120\times10^6 \times 1.35 \times 0.85 = 137.7\times10^6\ \text{m}^3 \;\Rightarrow\; Q = \frac{137.7\times10^6}{31.536\times10^6} = 4.367\ \text{m}^3\text{/s}$$

$$P = 9.81(4.367)(350)(0.85) = \mathbf{12{,}743\ \text{kW}}$$

Key **A**, exactly.

---

## Chimney height, foundations and heat transfer

### 257 — Theoretical stack height with no fan

$$\Delta p = 0.2217\ \text{m H}_2\text{O} = 2175\ \text{Pa}$$

$$\rho_{air} = \frac{101.3}{0.287(299.15)} = 1.180, \qquad \rho_{gas} = \frac{101.3}{0.287(450.15)} = 0.784\ \text{kg/m}^3$$

$$H = \frac{2175}{(0.3958)(9.8066)} = \mathbf{560\ \text{m}}$$

Key **A**. A 560 m chimney is of course impossible — **which is exactly why draught fans
exist**, and that is the lesson of the problem.

### 258 — Stack height from a gravimetric flue-gas analysis

The gas constant follows from the mass fractions:

$$R = 0.18\left(\frac{8.3143}{44}\right) + 0.07\left(\frac{8.3143}{32}\right) + 0.75\left(\frac{8.3143}{28}\right) = 0.2749\ \text{kJ/kg}\cdot\text{K}$$

At the mean stack temperature of 180 °C:

$$\rho_{gas} = \frac{96}{0.2749(453.15)} = 0.771, \qquad \rho_{air} = \frac{96}{0.287(297.15)} = 1.126\ \text{kg/m}^3$$

$$H = \frac{200}{(0.3551)(9.81)} = \mathbf{57.4\ \text{m}}$$

Key **A** (with the source's 0.20 kPa driving pressure).

### 259 — Gas to the chimney

$$\dot m = 2500(16 + 1 - 0.10) = \mathbf{42{,}250\ \text{kg/hr}}$$

Key **A**.

### 260 — Foundation base area

$$A = \frac{W(1 + e\sqrt{N})}{S_B} = \frac{107{,}873\left(1 + 0.12\sqrt{1200}\right)}{48{,}000} = \frac{107{,}873(5.157)}{48{,}000} = 11.59\ \text{m}^2 = \mathbf{124.8\ \text{ft}^2}$$

Key **C**. **Watch option A** — 11.6 is the same answer left in square metres, which is what the
option set is built around.

### 261 — Required speed from a foundation

$$A\,S_B = 13.935(44{,}130) = 614{,}950\ \text{N} \quad\text{against}\quad W = 23{,}750\ \text{lb} = 105{,}650\ \text{N}$$

$$1 + e\sqrt{N} = 5.821 \;\Rightarrow\; \sqrt{N} = 43.8 \;\Rightarrow\; N = \mathbf{1921\ \text{rpm}}$$

Key **D**.

### 268 — Cement bags for a foundation

A 1:3:5 mix is 9 parts:

$$V_{cement} = \frac{12}{9} = 1.333\ \text{m}^3 = 2000\ \text{kg} = \mathbf{50\ \text{bags}}$$

Key **D**, exactly.

### 262 — Hot-face temperature of a firebrick wall

$$k = 0.7\ \text{Btu/hr·ft·}^\circ F = 1.2115\ \text{W/m·K}, \qquad L = 5\ \text{in} = 0.127\ \text{m}$$

$$\Delta T = \frac{qL}{k} = \frac{500(0.127)}{1.2115} = 52.4\ \text{K} \;\Rightarrow\; \mathbf{82.4\ ^\circ C}$$

Key **A**.

### 263 — Interface temperature in a two-layer cold-store wall

Resistances per square metre: insulation $0.15/0.25 = 0.600$, concrete $0.10/3.2382 = 0.0309$,
total 0.6309 hr·m²·°C/kJ.

$$q = \frac{45}{0.6309} = 71.3\ \text{kJ/hr·m}^2$$

Reading the wall as a cold store — **concrete outside** against the 35 °C, insulation inside
against the −10 °C:

$$t_{interface} = 35 - 71.3(0.0309) = \mathbf{32.79\ ^\circ C}$$

Key **C**. Note the reversed order gives −7.8 °C, which is **option D** — so the option set
contains both readings, and the answer turns on taking the concrete as the outer leaf.

### 264 — Thermal conductivity from a panel test

$$q = \frac{500{,}000}{4(3600)} = 34.72\ \text{W}, \qquad \Delta T = \frac{20}{1.8} = 11.11\ \text{K}$$

$$k = \frac{qL}{A\,\Delta T} = \frac{34.72(0.025)}{4(11.11)} = \mathbf{0.0195\ \text{W/m·}^\circ C}$$

Key **D**. The Fahrenheit **interval** converts by dividing by 1.8 alone — no 32° offset.

### 265 — Surface film conductance of a steam line

The source supplies the truncated tail: 10 % moisture at discharge, 0.13 kg/s of steam. At 250 °C
the steam falls from $h_g = 2801.5$ to $h_f + 0.9h_{fg} = 2629.9$ kJ/kg:

$$\dot Q = 0.13(171.6) = 22.3\ \text{kW}$$

Insulated outside diameter $= 0.12 + 2(0.06) = 0.24$ m, so over 200 m the area is 150.8 m²:

$$h = \frac{22{,}310}{150.8(225)} = \mathbf{0.66\ \text{W/m}^2\cdot^\circ C}$$

Key **C**.

### 267 — Conduction down suspension rods

$$A = 3\frac{\pi(0.008)^2}{4} = 1.508\times10^{-4}\ \text{m}^2, \qquad \Delta T = 25 - (-190) = 215\ \text{K}$$

$$Q = \frac{kA\,\Delta T}{L} = \frac{16.3(1.508\times10^{-4})(215)}{3} = \mathbf{0.176\ \text{W}}$$

Key **D**. The point of the problem is **how little the supports leak** — which is why they are
thin rods, and why cryogenic vessels can be held up at all.

### 270 — Thickness of an intermediate brick layer

The source supplies the tail: a brick of $k = 0.28$ goes between refractory and steel, and the
loss must not exceed 750 W/m².

$$R_{total} = \frac{1350 - 42}{750} = 1.744\ \text{m}^2\text{K/W}$$

$$R_{refractory} = \frac{0.25}{1.4} = 0.1786, \qquad R_{steel} = \frac{0.01}{47} = 0.0002$$

$$R_{brick} = 1.5652 \;\Rightarrow\; t = 0.28(1.5652) = \mathbf{0.438\ \text{m}}$$

Key **A**. Note the steel contributes essentially nothing — one part in eight thousand.

### 271 — Length of a counterflow heat exchanger

$U = 90$ W/m²·K (from the source).

$$\dot Q = 0.65(3.4)(80) = 176.8\ \text{kW} \;\Rightarrow\; t_{w,out} = 20 + \frac{176.8}{0.6(4.18)} = 90.5\ ^\circ C$$

$$\text{LMTD} = \frac{59.5 - 50}{\ln(59.5/50)} = 54.6\ ^\circ C \;\Rightarrow\; A = \frac{176{,}800}{90(54.6)} = 35.9\ \text{m}^2$$

$$L = \frac{35.9}{\pi(0.035)} = \mathbf{327\ \text{m}}$$

Keyed **A** (337) — 3 % below, but the only option within 10 %.

### 272 — Average rate of heat transfer

$$\dot Q = \frac{18{,}000}{900} = \mathbf{20\ \text{W}}$$

Key **A**, exactly.

### 273 — Net energy change of a room

$$\Delta E = 1.2(1800) - 50(30) = 2160 - 1500 = \mathbf{660\ \text{kJ}}$$

Key **C**. Work in is positive, heat out is negative — the room warms up despite losing heat.

### 275 — Log mean temperature difference with a condensing side

The condensing side stays at 45 °C:

$$\Delta T_1 = 20, \quad \Delta T_2 = 5 \;\Rightarrow\; \text{LMTD} = \frac{20-5}{\ln(20/5)} = \frac{15}{1.386} = \mathbf{10.82\ ^\circ C}$$

Key **B**, exactly. Note the LMTD (10.82) is well below the arithmetic mean (12.5) — that gap is
why the log form exists.

### 276 — Convection and radiation in parallel

Two paths leave the 120 °C outer face:

$$\dot Q_{conv} = 15(20)(92) = 27{,}600\ \text{W}$$

$$\dot Q_{rad} = 0.82(5.67\times10^{-8})(20)\left(393.15^4 - 301.15^4\right) = 14{,}570\ \text{W}$$

$$\dot Q = \mathbf{42.17\ \text{kW}}$$

Key **A**. The brick's conductivity and thickness are **not needed** once the outer surface
temperature is given — and note radiation is over a third of the total at only 120 °C.

### 277 — Heating surface of an oil heater

At 27 °API the oil has $SG = 0.8927$, so 1,000 gal/hr = 3,785 L/hr weighs 3,380 kg/hr:

$$\dot Q = 3380(2.3)(74) = 575{,}200\ \text{kJ/hr} = 137{,}400\ \text{kcal/hr}$$

$$\text{LMTD} = \frac{79 - 38}{\ln(79/38)} = 56.1\ ^\circ C \;\Rightarrow\; A = \frac{137{,}400}{420(56.1)} = \mathbf{5.83\ \text{m}^2}$$

Key **D**. $U$ is given in **kcal**/hr·m²·K, so the duty has to be carried in kcal too.

### 278 — Solar collector absorption

Only what the glass passes reaches the plate, and only what the plate absorbs is collected:

$$800(0.80)(0.90) = 576\ \text{W/m}^2 \;\Rightarrow\; 5(576) = \mathbf{2880\ \text{W}}$$

Key **B**. The reflectivity of 0.12 is a distractor — the transmissivity already accounts for
what gets through.

---

*All 229 recomputed cards in the ALCO Problem Sets sheet are covered above.*
