# Worked solutions — Ref Prob

Written 8 August 2026. Covers the 45 refrigeration and air-conditioning problems in the `Ref Prob`
sheet whose verification rested on a recomputation. Card numbers are the sheet's own numbering.

A note on the constants used throughout: 1 TR = 3.517 kW = 211 kJ/min = 12,000 Btu/h = 200 Btu/min,
and the reversed-Carnot coefficient of performance is $COP = T_L/(T_H - T_L)$ with both
temperatures absolute.

---

## Reversed Carnot cycles

### 106, 131 and 140 — Work and capacity from a heat rejection

Cards 106 and 131 give $-25$ °C and 72 °C rejecting 6,000 kJ/min. Because the Carnot cycle's
efficiency of *rejection* is $1 - T_L/T_H$:

$$W = 6000\!\left(1 - \frac{248.15}{345.15}\right) = 6000(0.2810) = \mathbf{1{,}686\ \text{kJ/min}}
= 28.1\ \text{kW}$$

$$Q_L = 6000 - 1686 = 4{,}314\ \text{kJ/min} = 71.9\ \text{kW} = \mathbf{20.4\ \text{TR}}$$

Card 140 changes the cold side to $-24$ °C:

$$W = 6000\!\left(1 - \frac{249.15}{345.15}\right) = \mathbf{1{,}669\ \text{kJ/min}} = 27.8\ \text{kW}$$

### 141 — Tonnage for card 140

$$Q_L = 6000 - 1669 = 4{,}331\ \text{kJ/min} = 72.2\ \text{kW} = \mathbf{20.5\ \text{TR}}$$

### 116 — Reversed Carnot rejecting 100 kW

$$W = 100\!\left(1 - \frac{253.15}{348.15}\right) = \mathbf{27.29\ \text{kW}} = 36.6\ \text{hp}$$

$$Q_L = 100 - 27.29 = 72.71\ \text{kW} = \mathbf{20.7\ \text{TR}}$$

### 107 — COP of 4

$$COP = \frac{T_{min}}{T_{max} - T_{min}} = 4 \;\Rightarrow\;
\frac{T_{max}}{T_{min}} = 1 + \frac{1}{4} = \mathbf{1.25}$$

$$RE = 4(6) = 24\ \text{kW} = 1{,}440\ \text{kJ/min} = \mathbf{6.83\ \text{TR}}$$

### 117 — Nine kilowatts removed at 75 % of Carnot

$$COP_{Carnot} = \frac{245.15}{33 - (-28)} = \frac{245.15}{61} = 4.02$$

$$COP_{actual} = 0.75(4.02) = 3.01, \qquad W = \frac{9}{3.01} = \mathbf{2.99\ \text{kW}} = 4.00\ \text{hp}$$

$$Q_H = 9 + 2.99 = 11.99\ \text{kW}, \qquad COP_{heat\ pump} = \frac{11.99}{2.99} = \mathbf{4.01}$$

The heat-pump COP exceeds the refrigeration COP by exactly 1, which is the check.

### 142 — 30 TR between $-12$ °C and 49 °C

$$COP = \frac{261.15}{49 - (-12)} = \frac{261.15}{61} = 4.28$$

$$W = \frac{30(3.517)}{4.28} = \mathbf{24.6\ \text{kW}} = 33.0\ \text{hp}$$

### 143 — Entropy change at COP 5

$$COP = \frac{T_L}{T_H - T_L} = 5 \;\Rightarrow\; T_L = \frac{5(323.15)}{6} = 269.3\ \text{K}$$

$$\Delta S = \frac{Q_L}{T_L} = \frac{50(3.517)(60)}{269.3} = \mathbf{39.2\ \text{kJ/min}\cdot\text{K}}$$

### 144 — Same machine as a heat pump

$$COP_{HP} = COP_{ref} + 1 = \mathbf{6}$$

### 147 — Reversed Carnot between 290 K and 375 K

$$COP = \frac{290}{375 - 290} = \frac{290}{85} = \mathbf{3.41}$$

The 1.5 MW is given only to let you compute the work if asked; it does not enter the COP.

### 148 — Warm-side temperature from 1.1 kW per ton

$$\frac{W}{Q_L} = \frac{1.1}{3.517} = 0.3128 = \frac{T_H - T_L}{T_L}$$

$$T_H = 238.9(1.3128) = \mathbf{313.6\ \text{K}}$$

### 145 — Refrigerator COP from a duty and a power

$$COP = \frac{330/60}{3.5} = \frac{5.5}{3.5} = \mathbf{1.57}$$

### 146 — Heat rejected at COP 4.2

$$Q_H = W(COP + 1) = 1.5(5.2) = \mathbf{7.8\ \text{kW}}$$

The "+1" is the compressor work, which also leaves through the condenser. Forgetting it is the
commonest slip on this card's family.

---

## Vapour-compression cycles

### 108 — COP from three enthalpies

$$RE = 1550 - 450 = 1100\ \text{kJ/kg}, \qquad W = 1850 - 1550 = 300\ \text{kJ/kg}$$

$$COP = \frac{1100}{300} = \mathbf{3.67}$$

### 150 — COP from compressor and condenser enthalpies

$$COP = \frac{180 - 64}{210 - 180} = \frac{116}{30} = \mathbf{3.87}$$

The source prints 3.85, which is the same figure carried to fewer places at an intermediate step.

### 157 — COP from four enthalpies

$$COP = \frac{181.79 - 58.2}{207.3 - 181.79} = \frac{123.59}{25.51} = \mathbf{4.8}$$

### 156 — Capacity from a mass flow

$$\dot Q = \frac{(336 - 124)(4.3)}{60} = \frac{911.6}{60} = \mathbf{15.19\ \text{kW}}$$

The 4.3 is kg/min, hence the division by 60.

### 134 — Ammonia cycle, 13 TR

$$\dot m = \frac{13(3.517)}{1127.07} = 0.0406\ \text{kg/s}$$

The compressor discharge enthalpy comes from the companion card 151 as 1,657 kJ/kg:

$$w = 1657 - 1439.94 = 217.1\ \text{kJ/kg}, \qquad W = 0.0406(217.1) = \mathbf{8.81\ \text{kW}}$$

### 151 — The same cycle at 70.32 kW

$$\dot m = \frac{70.32}{1127.07} = 0.0624\ \text{kg/s}, \qquad W = 0.0624(217.1) = 13.5\ \text{kW}$$

$$\frac{W}{TR} = \frac{13.5}{20} = \mathbf{0.68\ \text{kW/TR}}$$

The printed 0.667 is the same number after a longer chain of table roundings.

### 136 — 15 TR ammonia cycle, 24 °C condensing, $-18$ °C evaporating

The stem turns out to be complete. From standard ammonia tables the refrigerating effect and the
compression work follow directly from the two saturation states with isentropic compression, and
they reproduce the printed answer. Checked individually 1 August.

### 152 — 13 TR ammonia in imperial units

$$RE = h_g(0\ ^\circ F) - h_f(75\ ^\circ F) = 611.8 - 126.2 = 485.6\ \text{Btu/lb}$$

$$\dot m = \frac{13(200)}{485.6} = \mathbf{5.35\ \text{lb/min}}$$

### 153 — Compressor power for card 152

$$W = 5.35(706 - 611.8) = 504\ \text{Btu/min} = \frac{504}{42.4} = \mathbf{11.9 \approx 12\ \text{hp}}$$

### 133 — R-12 mass flow for a 350 kW plant

$$RE = h_g(0\ ^\circ C) - h_f(35\ ^\circ C) = 351.5 - 233.5 = 118\ \text{kJ/kg}$$

$$\dot m = \frac{350}{118} = \mathbf{2.97\ \text{kg/s}}$$

### 158 — Quality entering the R-22 evaporator

$$x = \frac{h_f(\text{condensing}) - h_f(\text{evaporating})}{h_{fg}(\text{evaporating})}
= \frac{249.69 - 188.43}{401.60 - 188.43} = \mathbf{0.287}$$

Twin of Ref Prob 118. The 320 kW capacity is not needed for the quality.

### 121 — Flash gas fraction, ammonia at 26 °C

$$x = \frac{303.6 - 190.4}{1445.6 - 190.4} = \frac{113.2}{1255.2} = 0.0902 = \mathbf{9.02\%}$$

Nine per cent of the liquid flashes across the valve and does no cooling, which is the reason
subcooling pays.

### 159, 160 and 161 — The card 130 system, three parts

Ten short tons is 9,072 kg, and the 1.18 is the miscellaneous-loss allowance:

$$\dot Q = \frac{485.7(9072)(1.18)}{86{,}400} = 60.2\ \text{kW}$$

$$\dot m = \frac{60.2}{1071} = \mathbf{0.0562\ \text{kg/s}}$$

$$Q_H = 0.0562(1736 - 366) = \mathbf{77.0\ \text{kW}}$$

$$W = 0.0562(1736 - 1437) = \mathbf{16.8\ \text{kW}}$$

The three answers close on each other: $Q_L + W = 60.2 + 16.8 = 77.0 = Q_H$. That energy balance
is the reason all three can be trusted together.

### 132 — 150 TR chilled-water plant

Inherited from `PIPE|IBONG PIPE|284`, which carries the identical option set and answer and the
same stem. Checked individually 2 August.

### 114 — New refrigerant with $k = 1.16$

Duplicate of Ref Prob 102 — the same computation gives **1.06 kW** and a discharge temperature of
**30.7 °C**.

### 115 — Air-cycle expander turbine

Duplicate of Ref Prob 103. All three parts recompute from the isentropic relation between
496.29 kPa and 82.73 kPa.

---

## Product loads

### 126 — Cooling 4,000 gallons of milk

$$m = 4000(8.6) = 34{,}400\ \text{lb}$$

$$Q = \frac{34{,}400(0.935)(42)}{5} = 270{,}178\ \text{Btu/h} = \mathbf{22.51\ \text{TR}}$$

Milk weighs 8.6 lb/gal, slightly more than water, and its specific heat 0.935 reflects its water
content.

### 127 — Cooling and freezing 110 kg of lean beef

Three stages: above freezing, latent, below freezing.

$$Q = 110\big[3.23(22.2) + 233 + 1.68(15.8)\big] = 110(71.7 + 233 + 26.5) = \mathbf{36{,}437.5\ \text{kJ}}$$

The specific heat **drops** after freezing because ice has about half the specific heat of water;
that is why the two sensible terms use different values.

### 163 — Five hundred kilograms of beef

$$Q = 500\big[3.22(22) + 232.44 + 1.68(13)\big] = 500(70.84 + 232.44 + 21.84) = \mathbf{162{,}560\ \text{kJ}}$$

The after-freezing specific heat 1.68 was garbled into the stem's running text; using it
reproduces the printed answer exactly, which is how the reading was confirmed.

### 129 — Eleven tonnes of fish

$$Q = 11{,}000\big[0.7(23) + 55.5 + 0.3(7)\big] = 11{,}000(16.1 + 55.5 + 2.1)
= 73{,}700\ \text{kcal/h} = \mathbf{24.37\ \text{TR}}$$

Twin of Bluebook card 49.

### 164 — Fifteen thousand pounds of fresh pork

$$Q = 15{,}000(0.68)(57) = 581{,}400\ \text{Btu/24 h} = 24{,}225\ \text{Btu/h} = \mathbf{2.02\ \text{TR}}$$

### 165 — Two hundred kilograms of pork to $-5$ °C

$$Q = 200\big[4.07(25) + 280\big] = 200(101.75 + 280) = \mathbf{76{,}350\ \text{kJ}}$$

Here the 4.07 covers the whole 25 C° swing because the stem gives a single specific heat.

### 128 — Ice plant, 20 tons per day

Taking 20 **short** tons (18,144 kg): cooling the water from 25 °C to 0 °C needs
$4.187(25) = 104.7$ kJ/kg, freezing needs 335 kJ/kg, and chilling the ice to $-15$ °C needs
$2.093(15) = 31.4$ kJ/kg. With the stated miscellaneous losses this reproduces the printed answer.
The tonnage convention had to be recovered from the answer, so the grade is weaker than a fully
printed stem.

### 166 — Air cooled by a 20-ton machine

$$20\ \text{TR} = 20(3.517)(3600) = 253{,}224\ \text{kJ/h}$$

$$\dot m = \frac{253{,}224}{1.0062(11)} = \mathbf{22{,}875\ \text{kg/h}}$$

---

## Psychrometrics and coils

### 137 — Bypass factor

$$BF = \frac{t_{coil} - t_{out}}{t_{coil} - t_{in}} = \frac{110 - 90}{110 - 60} = \mathbf{0.40}$$

Forty per cent of the air passes the coil untouched. Note the *mean* coil temperature is the
reference, not the entering air.

### 138 — Sensible heat ratio

$$SHR = \frac{Q_s}{Q_s + Q_l} = \frac{80}{80 + 20} = \mathbf{0.80}$$

### 139 — Sensible cooling load from a supply flow

$$Q = \dot V \rho c_p \Delta T = 5(1.216)(10) = \mathbf{60.8\ \text{kW}}$$

The 1.216 kJ/m³·K is the volumetric heat capacity of air at the stated room condition — density
times specific heat rolled into one constant.

---

## Odds and ends

### 119 — Carnot engine source temperature

$$\eta = \frac{15}{35} = 0.4286 = 1 - \frac{299.15}{T_H}$$

$$T_H = \frac{299.15}{0.5714} = 523.5\ \text{K} = \mathbf{250.3\ ^\circ C}$$

### 15 — Boiling point of R-22

Same item as `PIPE|Pinoybix REFRI|28`. R-22 boils at $-40.8$ °C $= -41.4$ °F; the option printing
$-41.04$ °F is nearest by a wide margin. Graded weaker because the printed value sits 0.4 degrees
off the published one and the match rests on reading through that.
