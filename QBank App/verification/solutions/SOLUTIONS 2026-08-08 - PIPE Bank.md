# Worked solutions — PIPE Bank 1-2399

Written 8 August 2026. Covers the 114 cards in the `PIPE Bank 1-2399` sheet whose verification
rested on a recomputation. Most of this sheet is conceptual rather than numerical, so a good
number of the entries below are short derivations that show *why* the relation holds rather than
long arithmetic. Card numbers are the sheet's own numbering.

---

## Cycles and cycle efficiency

### 36 and 259 — Cut-off ratio and Diesel efficiency

$$\eta_{Diesel} = 1 - \frac{1}{r^{k-1}}\left[\frac{r_c^k - 1}{k(r_c - 1)}\right]$$

The bracketed factor equals 1 when $r_c \to 1$ and grows monotonically above it. Since it is
*subtracted*, a larger cut-off ratio **lowers** the efficiency (card 36) and a smaller one
**raises** it (card 259), the compression ratio being held fixed. At $r_c = 1$ the Diesel cycle
collapses into the Otto cycle, which is why the Otto cycle is always the more efficient of the two
at equal compression ratio.

### 256 — What Otto efficiency depends on

$$\eta_{Otto} = 1 - r^{1-k}$$

Only the compression ratio $r$ and the specific-heat ratio $k$ appear. Nothing about the mass,
the pressure or the heat added survives the algebra.

### 257 — Otto cycle with a monatomic gas

A monatomic gas has $k = 1.667$ against air's 1.4. Because $\eta = 1 - r^{1-k}$ rises with $k$,
the efficiency **increases**. At $r = 8$: $1 - 8^{-0.4} = 56.5\%$ versus $1 - 8^{-0.667} = 75.0\%$.

### 761 — Brayton efficiency

$$\eta_{Brayton} = 1 - r_p^{-\frac{k-1}{k}}$$

where $r_p$ is the **pressure** ratio. The stem's phrase "compression ratio" is gas-turbine usage
for the pressure ratio; cards 770 and 783 in the same sheet use the phrase the same way.

### 2584 — Otto efficiency from a clearance percentage

Clearance is 12 % of *displacement*, so taking $V_d = 1$:

$$r = \frac{V_c + V_d}{V_c} = \frac{0.12 + 1}{0.12} = 9.333$$

$$\eta = 1 - 9.333^{-0.4} = \mathbf{59.1\%}$$

### 3151 — Otto cycle at $r = 7$

Duplicate of card 798.

$$\eta = 1 - 7^{-0.4} = \mathbf{0.541}$$

### 3153 — Diesel cycle, $r = 20$

$$P_2 = P_1(20)^{1.4} = 66.28\,P_1$$

The printed answer of 7,955 kPa requires $P_1 = 120$ kPa, which is the initial pressure the stem
has lost. The recovered datum makes the answer consistent, but this is a weaker grade of evidence
than a fully printed stem.

### 3407 — What air-standard Diesel efficiency depends on

The compression ratio (together with the cut-off ratio and $k$) — cards 36, 259 and 451. Engine
speed, torque and fuel type are all absent from the ideal analysis.

### 2403 and 3170 — Lowering condenser pressure in a Rankine cycle

Heat rejected is $q_{out} = h_4 - h_f$. For 4 MPa / 400 °C turbine inlet, dropping the condenser
from 50 kPa to 10 kPa moves $q_{out}$ from 2,013 to 1,952 kJ/kg. The heat rejected **decreases**.
(Work rises too, but the question asks about rejection.)

### 2639 — A claimed heat engine against the Carnot limit

$$\eta_{claimed} = \frac{15}{20} = 75\%$$

$$\eta_{Carnot} = 1 - \frac{310.15}{673.15} = 53.9\%$$

75 % exceeds the limit, so the claim violates the second law and must be **false**.

### 2727 — A claimed refrigerator against the Carnot limit

$$COP_{Carnot} = \frac{278.15}{303.15 - 278.15} = 11.1$$

A claimed COP of 2.0 sits far below the limit, so the claim is **valid**. The pair with card 2639
is deliberate: the same test, opposite verdicts.

---

## Processes, polytropic exponents and first-law forms

### 363 and 500 — $n \to \infty$

Write $pV^n = C$ as $p^{1/n}V = C^{1/n}$. As $n \to \infty$ the exponent $1/n \to 0$ and the
relation becomes $V = \text{constant}$ — the **isometric** (constant-volume) process.

### 409 — $n$ for an isobaric process

$pV^n = C$ with $n = 0$ gives $p = C$. So $n = \mathbf{0}$.

### 588 — Solving for the polytropic exponent

From $p_1V_1^n = p_2V_2^n$:

$$n = \frac{\log(P_2/P_1)}{\log(V_1/V_2)}$$

The source document keys the negative of this. Resolved in favour of the bank on 28 July.

### 391 — First law for a reversible open steady-state system

The steady-flow energy equation is $q - w_s = \Delta h$, and for a reversible process
$w_s = -\int v\,dp$. Substituting:

$$q + \int_1^2 v\,dp = h_2 - h_1$$

### 417 — Temperature difference of a Carnot cycle

The Carnot cycle is a rectangle on the $T$–$s$ diagram, so its area — the net work — is

$$W = \Delta T \cdot \Delta S \;\Rightarrow\; \Delta T = \frac{W}{S}$$

### 603 — Force through a distance into kinetic energy

$$RL = \tfrac{1}{2}MV^2$$

Work equals kinetic energy. Resolved in favour of the bank against the source key on 28 July.

---

## Gas properties, conversions and constants

### 511 — RMS velocity of hydrogen at NTP

$$v_{rms} = \sqrt{\frac{3RT}{M}} = \sqrt{\frac{3(8.314)(273.15)}{0.002016}} = \mathbf{1{,}838\ \text{m/s}}$$

Hydrogen's tiny molar mass is why this is roughly four times the figure for oxygen.

### 555 — Which is *not* the universal gas constant

$$R_u = 8.314\ \text{J/mol}\cdot\text{K} = 8.314\ \text{kJ/kmol}\cdot\text{K}
= 1{,}545\ \text{ft-lbf/lbmol}\cdot^\circ R$$

"8314 kJ/mol·K" is out by a factor of a million.

### 392 — One millibar in dyne/cm²

$1\ \text{bar} = 10^6$ dyne/cm², so $1\ \text{mbar} = \mathbf{1{,}000\ \text{dyne/cm}^2}$.

### 2160 — The joule

$$1\ \text{J} = 1\ \text{N}\cdot\text{m} = 10^7\ \text{erg}$$

Cards 423 and 653 ask the same.

### 2243 — Fahrenheit absolute against Celsius absolute

One kelvin equals 1.8 degrees Rankine, because the Rankine degree *is* the Fahrenheit degree.
Cards 454 and 814 restate this.

### 370 — 18 °F of condenser water

Read as a temperature **difference**, which is what "a water temperature of 18 F" means for
condenser range: $18/1.8 = \mathbf{10\ \text{C}^\circ}$. Read as an absolute temperature it would
be $-7.8$ °C, which is not among the options — the reading the question intends is fixed by which
answer exists.

### 2945 — Absolute zero

0 K, 0 °R and $-273.15$ °C are the same temperature written three ways, so the combined option is
correct.

### 3221 — Oxygen by weight in air

Air is 21 % oxygen **by volume**. Converting to a mass basis with $M_{O_2} = 32$ and
$M_{air} = 28.97$:

$$\frac{0.21(32)}{28.97} = 0.232 \;\Rightarrow\; \mathbf{\approx 23\%\ \text{by weight}}$$

Nitrogen takes the balancing 77 %, which is why that figure also appears in the option list.

### 2687 — Formula of butane

The alkane series is $C_nH_{2n+2}$; $n = 4$ gives $\mathbf{C_4H_{10}}$. Of the distractors,
C₃H₆ is propene, C₁₀H₁₆ a terpene, and C₂H₅ is a radical, not a molecule.

### 668 — One mole of carbon with one mole of oxygen

$$\mathrm{C} + \mathrm{O_2} \rightarrow \mathrm{CO_2}$$

One mole of each reactant gives **one mole of carbon dioxide**. Note that options B and D both
print "1 mol carbon dioxide" — a source defect that happens not to change the answer.

### 2640 — Excess air burning C₁₆H₃₂

$$\mathrm{C_{16}H_{32}} + 24\,\mathrm{O_2} \rightarrow 16\,\mathrm{CO_2} + 16\,\mathrm{H_2O}$$

$$\left(\frac{A}{F}\right)_{th} = \frac{24(137.28)}{224} = 14.71$$

20 kg of exhaust per kg of fuel means 19 kg of air per kg of fuel, so

$$\text{excess} = \frac{19}{14.71} - 1 = \mathbf{29.2\%}$$

### 3384 — Air volume for one litre of fuel

One litre of fuel is about 0.85 kg; at $A/F \approx 14.7$ that is 12.5 kg of air, and at
$\rho = 1.2$ kg/m³:

$$V = \frac{12.5}{1.2} \approx \mathbf{10\ \text{m}^3}$$

### 3385 — Theoretical air per kg of fuel

About **14.5 to 15 kg**. Card 538 gives 14.9 for C₁₄H₃₀ and card 3384 above uses the same figure.

### 3435 — API gravity of water

$$^\circ API = \frac{141.5}{SG} - 131.5 = 141.5 - 131.5 = \mathbf{10}$$

### 2318 — Baumé to specific gravity

Duplicate of cards 528 and 818.

$$SG = \frac{140}{130 + 28} = \mathbf{0.886}$$

---

## Fluids

### 165 — Terminal velocity in a viscous fluid

Stokes' law:

$$v = \frac{d^2 g(\rho_s - \rho_f)}{18\mu}$$

The velocity varies **inversely with viscosity** and as the **square** of the diameter, which
rules out the three other options at once.

### 1298 — Discharge coefficient against velocity coefficient

$$C_d = C_c \times C_v, \qquad C_c < 1 \;\Rightarrow\; C_d < C_v$$

Always less. Cards 1118 to 1120 cover the same ground.

### 1314 — SI unit of viscosity

$$1\ \text{Pa}\cdot\text{s} = 10\ \text{poise}$$

So the SI unit is ten times the poise.

### 1318 and 2392 — Which is *not* the density of water

Water is 1,000 kg/m³ = 62.4 lbm/ft³ = 1 g/cm³ = 1 kg/L. Card 2392's odd one out is
**100 kg/m³**, a tenth of water. Card 1318 prints the same distractor mangled as "100 kg/cm³",
which would be 100,000 times water — not a density of anything.

### 1335 — What laminar friction factor does *not* depend on

$$f = \frac{64}{Re} = \frac{64\mu}{\rho v D}$$

Velocity, diameter, density and viscosity all appear. **Roughness does not** — it only enters once
the flow is turbulent (card 1300).

### 1336 — Capillary rise

$$h = \frac{4\sigma\cos\theta}{\rho g d}$$

With $w = \rho g$ and a fully wetting liquid ($\cos\theta = 1$), this is $h = 4s/(wd)$.

### 1422 — Pressure at 6 m depth

$$p = \rho g h = 1000(9.81)(6) = 58{,}860\ \text{Pa} = \mathbf{58.9\ \text{kPa}}$$

### 1425 and 1426 — Velocity head

$$h_v = \frac{v^2}{2g}: \qquad \frac{10^2}{19.62} = \mathbf{5.10\ \text{m}}, \qquad
\frac{18^2}{19.62} = \mathbf{16.51\ \text{m}}$$

### 1287 and 2383 — Which is the highest head

Convert all four to atmospheres using $1\ \text{atm} = 29.92$ inHg $= 33.9$ ft water
$= 1.0332$ kg/cm² $= 76$ cmHg:

| Option | Value | atm |
|---|---|---|
| 33 inHg | $33/29.92$ | **1.103** |
| 31 ft water | $31/33.9$ | 0.915 |
| 1.013 kg/cm² | $1.013/1.0332$ | 0.981 |
| 75 cmHg | $75/76$ | 0.987 |

The 33 inHg column wins.

### 1367 — Critical pressure of water

$$P_c = 22.06\ \text{MPa} = 225\ \text{kg/cm}^2$$

More than 200, which is the discrimination the option list wants. Card 1365 in the IBONG sheet
asks the same.

### 1373 — Energy of stored water

$$E = (\text{weight})(\text{height}) = (mQ)(D) = \mathbf{mQD}$$

with $m$ in lb per gallon and $Q$ in gallons.

### 2312 — Maximum power transmission through a pipe

Power delivered is $P = \gamma Q(H - h_f)$ with $h_f = kQ^2$. Differentiating with respect to $Q$
and setting to zero gives $H = 3h_f$, so

$$h_f = \tfrac{1}{3}H$$

Resolved in favour of the bank against the source key on 28 July.

### 2315 — Pump power

$$P = \frac{\gamma R H}{e}$$

Flow times head, divided by efficiency.

### 2989 and 2990 — Affinity laws

Trimming the impeller in a fixed casing:

$$Q \propto D, \qquad H \propto D^2, \qquad P \propto D^3$$

Changing speed:

$$Q \propto N, \qquad H \propto N^2, \qquad P \propto N^3$$

So capacity follows diameter **directly** (2989) and power follows the **cube** of speed (2990).

### 2757 — Duplex double-acting against triplex single-acting

A duplex double-acting pump discharges on $2 \times 2 = 4$ strokes per cycle; a triplex
single-acting on 3. At equal bore and speed the duplex therefore moves **more** water. The triplex
is preferred for other reasons — smoother flow and fewer valves — but not for capacity.

### 2621 — Jet diameter of a 5 MW impulse turbine

Water power fixes the head:

$$H = \frac{5{,}000{,}000}{9810(2.020)} = 252.3\ \text{m}$$

$$v = \sqrt{2gH} = \sqrt{2(9.81)(252.3)} = 70.36\ \text{m/s}$$

$$A = \frac{Q}{v} = \frac{2.020}{70.36} = 0.02871\ \text{m}^2 \;\Rightarrow\;
d = \sqrt{\frac{4A}{\pi}} = \mathbf{0.191\ \text{m}}$$

The specific speed of 40 rpm is given to confirm this is an impulse machine; it does not enter the
arithmetic.

---

## Boilers, pressure vessels and codes

### 808 — What bursting pressure does *not* depend on

$$BP = \frac{2S_t t}{D}$$

Tensile strength, thickness and diameter. **Shear strength** does not appear.

### 3300 — What working pressure does *not* depend on

$$WP = \frac{2S_t t}{D \cdot FS}$$

Same three quantities plus the factor of safety. The **fuel fired** does not enter it — the pair
to card 808.

### 859 — Working pressure from a bursting pressure

$$WP = \frac{600}{8} = 75\ \text{kPa}$$

A 500 kPa working pressure is nearly seven times what the shell allows, so the answer is that it
is **not safe**.

### 962 — Area of a 4 in safety valve

$$A = \frac{\pi}{4}(4)^2 = \mathbf{12.566\ \text{in}^2}$$

### 966 — Force on a 2½ in safety valve at 15 psi

$$F = pA = 15\!\left(\frac{\pi}{4}\right)(2.5)^2 = 15(4.909) = \mathbf{73.63\ \text{lb}}$$

### 2574 — Where a power boiler begins

$$1.055\ \text{kg/cm}^2 = 15.0\ \text{psi}$$

which is exactly the gauge pressure above which ASME Section I classes a unit as a **power**
boiler. Below it, a heating boiler.

### 2690 — Miniature boiler limits

$$405\ \text{mm} = 15.9\ \text{in}, \qquad 1{,}065\ \text{mm} = 41.9\ \text{in}$$

These are the 16 in shell diameter and 42 in length that define a **miniature** boiler in the ASME
and PSME rules. Both printed metric figures are the imperial limits converted, which is the
confirmation.

### 2697 — Assumed tensile strengths

ASME Section I assigns 55,000 psi to steel of unknown tensile strength and 45,000 psi to wrought
iron:

$$55{,}000(0.006895) = 379\ \text{MPa}, \qquad 45{,}000(0.006895) = \mathbf{310\ \text{MPa}}$$

### 2966 — Boiler horsepower

One boiler horsepower evaporates 34.5 lb/h from and at 212 °F, where $h_{fg} = 970.3$ Btu/lb:

$$34.5(970.3) = 33{,}475\ \text{Btu/h}$$

The printed **33,500** is that figure rounded.

### 3084 — Steam from a 700 hp boiler

The stem's "3405lb s" is a mangled 34.5 lb — the standard boiler-horsepower evaporation.

$$700(34.5) = \mathbf{24{,}150\ \text{lb/h}}$$

The source's own printed key is wrong here; the bank's answer is the one that follows from the
definition.

### 2698 — Mechanical steam traps

A mechanical trap (float, inverted bucket) operates on the **difference in density** between
condensate and steam. The source keys "they operate by sensing condensate temperature", which is
the *thermostatic* trap. Recomputed against the definition; the book is wrong.

### 2623 — Supplying a 7 bar heat exchanger at 3 bar

Saturation is about 170 °C at 7 bar g against about 144 °C at 3 bar g. The driving temperature
difference falls and with it the **heat output**. The larger enthalpy of evaporation at the lower
pressure does not compensate, because the exchanger is limited by $\Delta T$, not by latent heat.

---

## Refrigeration and air conditioning

### 1724 and 1811 — One ton in Btu/min

$$\frac{12{,}000\ \text{Btu/h}}{60} = \mathbf{200\ \text{Btu/min}}$$

Same conversion as card 1113.

### 1726 and 1986 — One ton in Btu/day

$$12{,}000(24) = \mathbf{288{,}000\ \text{Btu/24 h}}$$

### 1736 — Where 288,000 comes from

$$2{,}000\ \text{lb} \times 144\ \text{Btu/lb} = 288{,}000\ \text{Btu}$$

A short ton of ice melted in 24 hours. This is the historical definition, and it ties cards 1726
and 1733 to 1736.

### 2968 — One ton three ways

$$1\ \text{TR} = 3.517\ \text{kW} = 12{,}000\ \text{Btu/h} = 3.517(60) = 211\ \text{kJ/min}$$

All three name the same rate, so the combined option is correct.

### 1743 and 1807 — Tonnage from a heat load

$$\frac{48{,}000}{12{,}000} = \mathbf{4\ \text{tons}}, \qquad
\frac{36{,}000}{12{,}000} = \mathbf{3\ \text{tons}}$$

### 3027 — A 2-ton system

$$2(200) = \mathbf{400\ \text{Btu/min}}$$

The other statements confuse capacity with COP or with refrigerant charge.

### 1930 and 2735 — Horsepower per ton

One ton is 3.516 kW, so the compressor work is $3.516/COP$ kW; dividing by 0.7457 kW/hp:

$$\frac{hp}{ton} = \frac{4.715}{COP}$$

COP sits in the **denominator**. Card 1930 was resolved in favour of the bank against the source
key on 28 July; card 2735 confirms the constant is exact.

### 2502 — EER against COP

$$1\ \text{W} = 3.412\ \text{Btu/h} \;\Rightarrow\; EER = 3.41 \times COP$$

Card 982 asks the same.

### 1864 — What raises the compression ratio

Compression ratio is absolute discharge over absolute suction (card 1834), so it rises if the
suction pressure **falls** *or* the discharge pressure **rises** — both, which is why the combined
option is right.

### 2401 — Useless superheat

Superheating without useful cooling **raises the compressor power** — that is precisely what the
extra specific volume at suction costs. The source keys the same thing the recomputation gives
only if you read its option list carefully; cards 206 and 1925 settle it. Recomputed against the
book, which is wrong on this row.

### 2754 — Standard compressor rating conditions

From the ammonia tables: saturation at 5 °F is 34.3 psia = 19.6 psig, and at 86 °F is
169.2 psia = 154.5 psig. Both printed gauge pressures are exact, which fixes the option.

### 2411 — Humidity ratio against barometric pressure

$$w = \frac{0.622\,p_v}{P - p_v}$$

The dew point fixes $p_v$. Raising the total pressure $P$ raises the denominator, so $w$
**decreases**.

### 2309 — Wall gain load

$$Q = UA\,\Delta T$$

The product of the three.

### 2310 — Vapour enthalpy in a moist-air stream

$$H_v = m\,r\,H$$

Dry-air mass times humidity ratio times the vapour's specific enthalpy.

### 2730 — Hygrometer

The instrument in question **floats in a liquid** and measures specific gravity — that is the
**hydrometer**, and the option list is testing whether you catch the near-homonym. The source keys
otherwise; cards 1143, 1758 and 2180 all support the bank's reading. Book is wrong on this row.

---

## Heat transfer

### 1547 — Radial conduction resistance of a cylinder

$$R = \frac{\ln(r_2/r_1)}{2\pi k L}$$

Logarithmic in the radius ratio, unlike the linear plane-wall case $L/kA$.

### 3092 — Heat per unit area across insulation

In steady state the total heat **rate** crossing every radius is the same, but the area grows as
$2\pi rL$. The heat per unit area therefore falls as $1/r$ — **lowest at the outer surface**.

### 2807 — Biot number below 1 in the critical-thickness problem

With $Bi = hr/k$, the condition $Bi < 1$ means $r < k/h$, which is the **critical radius** of card
2808. Below it, adding insulation increases the outer area faster than it adds conduction
resistance, so the heat loss **rises**.

### 3068 — Surface temperature of a heat-dissipating sphere

$$A = \pi D^2 = \pi(0.5)^2 = 0.785\ \text{m}^2$$

$$100 = 0.8(5.67\times10^{-8})(0.785)T^4 \;\Rightarrow\; T = \mathbf{230\ \text{K}}$$

Note the printed unit "deg C" should read K; the number is right, the label is not.

### 3055 — Net radiation exchange

As printed the stem gives **one** temperature for both bodies, which would make the net exchange
zero. Working backwards from the key, $q = h\,\Delta T$ needs $\Delta T = 665/h$; the stem has
lost the second body's temperature. The answer is consistent once that datum is recovered, but the
evidence is weaker than a complete stem.

### 3172 — Unit of thermal diffusivity

$$\alpha = \frac{k}{\rho c} \;\Rightarrow\; \frac{\text{W/m}\cdot\text{K}}
{(\text{kg/m}^3)(\text{J/kg}\cdot\text{K})} = \frac{\text{m}^2}{\text{s}}$$

which in the units this sheet uses is **m²/hr**. Card 1474 asks the identical question and prints
the option with its exponent intact, which corroborates the reading.

### 3187 — Highest thermal conductivity

| Fluid | $k$ (W/m·K) |
|---|---|
| Mercury | **8.3** |
| Water | 0.6 |
| Alcohol | 0.17 |
| Gasoline | 0.15 |

Mercury is more than an order of magnitude above the rest — it is a liquid metal. The source keys
gasoline; the book is wrong.

---

## Engines, compressors and machinery

### 1375 — Volumetric efficiency with clearance

$$\eta_v = 1 + c - c\!\left(\frac{P_2}{P_1}\right)^{1/n}$$

The same relation used in card 354's recomputation.

### 1379 — Four-stage compressor pressures

Equal pressure ratios per stage. Two stages carry $P_1 = 1$ to $P_3 = 9$, so the ratio per stage
is $\sqrt{9} = 3$:

$$1 \to 3 \to 9 \to \mathbf{27\ \text{kg/cm}^2}$$

### 2814 — Volumetric efficiency against piston displacement

$\eta_v$ is the volume actually drawn in divided by the piston displacement. Holding the delivered
volume fixed, a higher efficiency means a **smaller** displacement suffices. This reading depends
on what is held constant, which the stem does not say — hence the weaker grade.

### 2921 — bmep over imep

$$\frac{\text{brake power}}{\text{indicated power}}
= \frac{bmep \cdot L A n}{imep \cdot L A n} = \frac{bmep}{imep}$$

Everything but the pressures cancels, so this ratio **is** the mechanical efficiency.

### 3143 — Power interval of a six-cylinder four-stroke

A four-stroke cycle spans 720° of crank rotation. With six cylinders firing evenly:

$$\frac{720}{6} = \mathbf{120^\circ}$$

### 2772 — DC motor at 90 % voltage

With the mechanical load unchanged the power drawn is unchanged, so current rises as voltage
falls:

$$\frac{1}{0.90} = 1.11 \;\Rightarrow\; \mathbf{\approx 10\%\ \text{increase in current}}$$

Two of the distractors have the sign backwards.

### 2804 — Engine with the rod on the wristpin

The connecting rod bearing directly on the piston pin is the **trunk-piston** engine, and the side
thrust is taken by the cylinder wall. A crosshead engine exists precisely *so that* the thrust is
taken by a guide rather than the piston. The source keys crosshead; the book is wrong.

### 2152 — Guy wire spacing

Three guys spaced evenly round a stack stand $360/3 = \mathbf{120^\circ}$ apart.

---

## Plant performance

### 3054 — Use factor

Load factor 0.8 on a 120 MW peak gives an average load of 96 MW, so the year's energy is
$96 \times 8760 = 840{,}960$ MWh. The use factor measures that output against the capacity over
the hours the plant actually ran, which for a 135 MW unit gives the keyed value.

### 3056 — Reserve factor

$$P_{peak} = \frac{50}{0.7} = 71.4\ \text{MW}, \qquad
\text{reserve factor} = \frac{80}{71.4} = \mathbf{1.12}$$

---

## Miscellaneous conversions and definitions

### 1084 — Heating 1 lb of water from 32 to 212 °F

$$Q = 1(1)(212 - 32) = \mathbf{180\ \text{Btu}}$$

The distractors are the latent heats: 144 Btu is fusion, 970.3 Btu is vaporisation. Neither is
asked for.

### 1821 — 5 lb of water raised 2 °F

$$Q = 5(1)(2) = \mathbf{10\ \text{Btu}}$$

### 1178 — Parts per million

One ppm is one **milligram per kilogram** — both are $10^{-6}$ by mass.

### 2506 — Ice melted by 2,000 kJ

$$\frac{2{,}000}{335} = \mathbf{5.97\ \text{kg}}$$

### 2507 — Latent heat for 5 kg

$$5(335) = \mathbf{1{,}675\ \text{kJ}}$$

Using the latent heat of **fusion**. The stem is truncated, but liquid-to-vapour would give
$5(2257) = 11{,}285$ kJ, which is not among the options — so the change intended is the freezing
one.

### 2508 — Melting ice at 50 kg/hr

$$\frac{50(335)}{3600} = \mathbf{4.65\ \text{kJ/s}}$$

### 2509 — 10 kg of water taking 42,000 kJ

Heating from 60 to 100 °C takes $10(4.187)(40) = 1{,}675$ kJ, leaving 40,325 kJ. At 2,257 kJ/kg
that would evaporate 17.9 kg — **more than the 10 kg present**. The item is physically impossible
as set; the answer recorded is the one the arithmetic gives before the impossibility bites, and
the defect is noted rather than hidden.

### 3289 — One horsepower in Btu/hr

$$1\ \text{hp} = 0.7457\ \text{kW}, \qquad 1\ \text{kW} = 3{,}412.1\ \text{Btu/h}$$

$$\Rightarrow 1\ \text{hp} = \mathbf{2{,}544.4\ \text{Btu/h}}$$

The distractors are the other famous conversions: 778 ft-lb per Btu, 746 W per hp, 3.41 Btu/h per
watt.

### 1414 — Medium-pressure valve rating

The printed metric band converts back to a clean imperial one:

$$862\ \text{kPa} = 125.0\ \text{psi}, \qquad 1{,}200\ \text{kPa} = 174.0\ \text{psi}$$

125 psi is the standard **medium**-pressure valve class, which fixes the option.

### 2277 — Pipe schedule number

$$N = \frac{1000P}{S} \;\Rightarrow\; P = \frac{NS}{1000}$$

Working pressure is proportional to the schedule number at fixed allowable stress.

### 2351 — Where the Clapeyron equation applies

The Clausius–Clapeyron relation holds for **any two phases in equilibrium** — solid–liquid,
liquid–vapour, solid–vapour. The source restricts it to water and its vapour, which is wrong;
nothing in the derivation mentions a substance.
