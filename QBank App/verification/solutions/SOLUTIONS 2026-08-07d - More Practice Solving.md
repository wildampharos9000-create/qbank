# Worked Solutions — More Practice Solving pool

Full working for the 161 computational cards in the `More Practice Solving` sheet. These are
**open-answer** cards — no lettered options — so the recorded answer is the value itself and the
whole burden falls on the method.

Card IDs are shortened to the item number — the full ID is `PIPE|More Practice Solving|<n>`.

---

## Energy, heat and simple conversions

### 1 — Internal energy gained by a falling block

$$\Delta U = Wh = 0.50(100) = 50\ \text{ft·lb} = \frac{50}{778} = \mathbf{0.0643\ \text{Btu}}$$

All the potential energy becomes internal energy on impact. The mechanical equivalent of heat,
778 ft·lb per Btu, is the only constant needed.

### 2 — Pressure as a head of water

$$h = \frac{p}{\gamma} = \frac{50}{9.81} = \mathbf{5.10\ \text{m}}$$

### 5 — Specific heat between systems

$$0.23\ \frac{\text{Btu}}{\text{lb·}^\circ F} \times 4.187 = \mathbf{0.963\ \text{kJ/kg·K}}$$

The factor is 4.187 exactly, because a Btu per pound per Fahrenheit degree and a kilocalorie per
kilogram per Celsius degree are the *same* quantity — the three conversions cancel.

### 6 — Temperature rise from a heat input

$$\Delta T = \frac{300(1.055)}{1(4.2)} = \mathbf{75.4\ \text{K}}$$

### 27 — Temperature of water after a heat input

$$\Delta T = \frac{500\ \text{cal}}{2000\ \text{g}} = 0.25\ ^\circ C \;\Rightarrow\; \mathbf{30.25\ ^\circ C}$$

A calorie raises one gram one degree — the definition does the whole job.

### 34 — Average specific heat

$$c_p = \frac{522}{500} = \mathbf{1.044\ \text{kJ/kg·K}}$$

### 36 — Heating energy for a tank

$$E = 1000(0.75) = \mathbf{750\ \text{kWh}} = 2.7\ \text{GJ}$$

### 37 — Temperature rise at the foot of a waterfall

$$\Delta T = \frac{h}{J c_p} = \frac{200}{778(1.0)} = 0.257\ ^\circ F = \mathbf{0.143\ ^\circ C}$$

Two hundred feet of fall raises the water a quarter of a Fahrenheit degree. **Joule used exactly
this effect to measure the mechanical equivalent of heat** — the number in the denominator is the
one he was after.

### 39 — $c_v$ from $c_p$

$$c_v = c_p - R = 0.201 - \frac{1.986}{44} = \mathbf{0.156\ \text{Btu/lb·}^\circ R}$$

The 1.986 is the universal gas constant in Btu per pound-mole per Rankine; dividing by the
molecular weight makes it specific.

### 8 — Enthalpy change of nitrogen

$$\Delta h = c_p\Delta T = 0.2483(-300) = \mathbf{-74.5\ \text{Btu/lbm}}$$

---

## Ideal-gas states

### 4 — Gauge pressure in a tank

$$p = \frac{mRT}{V} = \frac{40(0.25983)(313.15)}{2} = 1627\ \text{kPa abs} \;\Rightarrow\; \mathbf{1526\ \text{kPa gauge}}$$

### 9 — Constant-volume heating

$$p_2 = p_1\frac{T_2}{T_1} = 15\left(\frac{1260}{660}\right) = \mathbf{28.6\ \text{psia}}$$

### 22 — The same, reported as a gauge pressure

$$p_2 = 59.7\left(\frac{589.67}{539.67}\right) - 14.7 = \mathbf{50.5\ \text{psig}}$$

Absolute for the calculation, gauge for the answer — **the conversion has to happen twice**, once
in and once out.

### 26 — And again in kPa

$$p_2 = 261.19\left(\frac{333.15}{303.15}\right) - 101.19 = \mathbf{185.9\ \text{kPa gauge}}$$

### 28 — Combined gas law

$$V_2 = 450\left(\frac{740}{760}\right)\left(\frac{273.15}{293.15}\right) = \mathbf{408\ \text{cm}^3}$$

### 41 — Mass of carbon dioxide

$$R = \frac{1545}{44} = 35.11\ \text{ft·lb/lb·}^\circ R \;\Rightarrow\; m = \frac{20(144)(10)}{35.11(659.67)} = \mathbf{1.24\ \text{lb}}$$

### 43 — Moles from the litre-atmosphere constant

$$n = \frac{pV}{RT} = \frac{0.80(0.450)}{0.0821(360.15)} = \mathbf{0.0122\ \text{mol}}$$

### 44 — Work in a rigid tank

$$W = \int p\,dV = \mathbf{0}$$

A rigid vessel does no boundary work whatever happens to its temperature. The card exists to test
that the volume, not the temperature, is what work depends on.

### 45 — Final temperature at constant volume

$$c_v = \frac{58.8}{0.26(778)} = 0.2907\ \text{Btu/lb·}^\circ R \;\Rightarrow\; \Delta T = \frac{20}{10(0.2907)} = 6.9\ ^\circ F \;\Rightarrow\; \mathbf{96.9\ ^\circ F}$$

### 23 — Fraction of air discharged from a tank

$$\frac{\Delta m}{m} = \frac{520}{700} = \mathbf{74.3\ \%}$$

### 38 — Final temperature of gas pumped into a vessel

Summing $pV/T$ for the two charges:

$$\frac{137.8(0.31)}{297.15} + \frac{101.325(2.83)}{289.15} = 1.1354 \;\Rightarrow\; T_2 = \frac{1171.8(0.31)}{1.1354} = \mathbf{319.9\ \text{K}}$$

---

## Work in closed systems

### 3 — Heat in a polytropic expansion

$$c_n = c_v\frac{k-n}{1-n} = -0.4312\ \text{kJ/kg·K}, \qquad T_2 = 305.15(0.5)^{0.2} = 265.7\ \text{K}$$

$$Q = c_n\Delta T = \mathbf{+17.0\ \text{kJ (added)}}$$

Heat is added while the gas **cools** — for $1 < n < k$ the expansion work exceeds the fall in
internal energy, which is what makes the polytropic specific heat negative.

### 10 — Isothermal compression horsepower

$$W = p_1V_1\ln\frac{p_2}{p_1} = 2116.8(800)(2.10) = 3.556\times10^6\ \text{ft·lb/min} = \mathbf{107.7\ \text{hp}}$$

### 12 — Isothermal compression of oxygen

$$W = nRT\ln 20 = 19.53(8.314)(303.15)(3.00) = \mathbf{147.5\ \text{kJ}} = 35{,}230\ \text{cal}$$

### 13 — Isothermal expansion work

$$W = p_1V_1\ln\frac{V_2}{V_1} = 982.5(0.6845) = \mathbf{672.5\ \text{kJ}}$$

### 14 — Adiabatic compression work

$$W = \frac{p_1V_1 - p_2V_2}{k-1} = \frac{736.3 - 982.5}{0.4} = \mathbf{-615.5\ \text{kJ}}$$

Negative because the work goes *into* the gas — 615.5 kJ done on it.

### 15 and 16 — One cylinder, two processes

**Card 15**, constant pressure: $W = p\,\Delta V = 200(0.06) = \mathbf{12\ \text{kJ}}$.

**Card 16**, isothermal to the same volume ratio: $W = p_1V_1\ln 2.5 = 8(0.9163) = \mathbf{7.33\ \text{kJ}}$.

The pair is the point: **the same end volumes give different work on different paths**, and the
isothermal path gives less because the pressure falls as the gas expands.

### 24 — Work to compress air adiabatically

$$T_2 = 293.15(20)^{0.4} = 971.6\ \text{K}, \qquad m = 0.2377\ \text{kg} \;\Rightarrow\; W = mc_v\Delta T = \mathbf{115.7\ \text{kJ}}$$

### 29 — Volume before an isothermal compression

$$V_1 = \frac{p_2V_2}{p_1} = \frac{42(6)}{2} = \mathbf{126\ \text{m}^3}$$

### 35 — Constant-pressure work on ammonia

$$W = mR\,\Delta T = 22(0.4882)(62) = \mathbf{666\ \text{kJ}}$$

---

## Isentropic and adiabatic processes

### 17 — Pressure ratio of an isentropic expansion

$$\frac{p_1}{p_2} = \left(\frac{T_1}{T_2}\right)^{k/(k-1)} = \left(\frac{1080}{520}\right)^{3.5} = \mathbf{12.9}$$

Nitrogen's $k = 1.4$, so the exponent is 3.5 — **temperature ratios are gentler than pressure
ratios by that power**, which is why a modest temperature drop implies a large expansion.

### 19 — Temperature after adiabatic expansion

$$T_2 = 600\left(\frac{1705}{4500}\right)^{0.2857} = \mathbf{455\ ^\circ R}$$

---

## Second law

### 18 — Efficiency of an engine

$$P_{out} = 110(42.41) = 4665\ \text{Btu/min} \;\Rightarrow\; \eta = \frac{4665}{11{,}000} = \mathbf{42.4\ \%}$$

### 25 — Carnot limit

$$\eta = 1 - \frac{533.15}{1643.15} = \mathbf{67.6\ \%}$$

### 33 — Heat needed for a stated output

$$Q = \frac{1200}{0.35} = 3429\ \text{Wh} = \mathbf{3.43\ \text{kWh}} = 12{,}343\ \text{kJ}$$

### 40 — Entropy generated by a heat transfer

$$\Delta S = \frac{4000}{659.67} - \frac{4000}{1259.67} = 6.06 - 3.18 = \mathbf{+2.89\ \text{Btu/}^\circ R}$$

The cold body gains more entropy than the hot body loses — **that inequality is the second law**,
and it is what makes the transfer irreversible.

### 31 — Effectiveness of a turbine

$$w = 283.4\ \text{kJ/kg}, \qquad \Delta\Psi = w + T_0\Delta s = 283.4 + 288.15(0.2518) = 356.0\ \text{kJ/kg}$$

$$\varepsilon = \frac{283.4}{356.0} = \mathbf{79.6\ \%}$$

---

## Steam and plant

### 30 — Condenser cooling water

$$\dot Q = 10(2410) = 24{,}100\ \text{kW} \;\Rightarrow\; \dot m = \frac{24{,}100}{4.187(11)} = \mathbf{523\ \text{kg/s}}$$

### 32 — Heat added in a superheater

$$h_1 = 962.11 + 0.98(1841.9) = 2767.2\ \text{kJ/kg} \;\Rightarrow\; q = 3171.8 - 2767.2 = \mathbf{404.6\ \text{kJ/kg}}$$

### 42 — Temperature of water from its enthalpy

$h_f = 208.4$ Btu/lb at **240 °F** — and the imperial shortcut $t \approx h + 32$ gives the same
thing in one step.

### 11 — Cooling water for a heat load

$$\dot m = \frac{27.78}{4.187(20)} = 0.332\ \text{kg/s} = \mathbf{5.3\ \text{gpm}}$$

---

## Fluid statics

### 7 — Buoyant force on a bubble

$$V = \frac{\pi d^3}{6} = 3.03\times10^{-4}\ \text{ft}^3 \;\Rightarrow\; F = 1.03(62.4)V = \mathbf{0.0195\ \text{lb}}$$

### 21 — Expansion of a rising bubble

$$\frac{V_2}{V_1} = \frac{p_1}{p_2}\cdot\frac{T_2}{T_1} = 1.4831(1.0067) = 1.493 \;\Rightarrow\; \mathbf{+49.3\ \%}$$

Both effects act the same way, but the **pressure** term does nearly all the work — the
temperature contributes less than one part in a hundred and fifty.

### 46 — Pressure at altitude, isothermal atmosphere

$$p = p_1e^{-\rho gh/p_1} = 14.7\,e^{-0.4325} = \mathbf{9.5\ \text{psia}}$$

Note this is the **exponential** model. IBONG PIPE cards 276 and 300 ask the same question but
instruct you to hold the density constant, which gives 7.17 psia — a 25 % difference, and the
stem is what tells you which model is wanted.

### 20 — Mixing three quantities of liquid

The two pairwise mixtures fix the ratios: $8x = 4y$ so $y = 2x$, and $7y = 10z$ so $z = 1.4x$.
The three-way balance is then

$$t - 9 = 1.4(38 - t) \;\Rightarrow\; t = \mathbf{25.9\ ^\circ C}$$

---

## More ideal-gas states and properties

### 47 — Specific volume

$$v = \frac{RT}{p} = \frac{53.34(800)}{3200} = \mathbf{13.33\ \text{ft}^3\text{/lb}}$$

### 48 — Isentropic compression with $k$ from the specific heats

$$k = \frac{0.847}{0.659} = 1.285 \;\Rightarrow\; V_2 = 280\left(\frac{0.8355}{5}\right)^{1/k} = \mathbf{69.6\ \text{L}}$$

### 59 — Mass in an oxygen cylinder

$$m = \frac{2214.7(144)(2.3)}{48.29(529.67)} = \mathbf{28.7\ \text{lb}}$$

Oxygen's $R = 1545/32 = 48.29$ ft·lb/lb·°R. The gauge pressure must go absolute first.

### 60 — Heated closed vessel

$$p_2 = 241.19\left(\frac{313.15}{293.15}\right) - 101.19 = \mathbf{156.5\ \text{kPa gauge}}$$

### 63 — Polytropic compression with $n = 2$

$$p_2 = p_1\left(\frac{V_1}{V_2}\right)^2 = 100(3)^2 = \mathbf{900\ \text{kPa}}$$

### 69 — Temperature of a gas mixture

$$T = \frac{pV}{nR_u} = \frac{220(1)}{0.06(8.314)} = \mathbf{441\ \text{K}}$$

Only the **total** mole count matters — the two gases share the volume.

### 76 — Mass of CO₂ sharing a tank with air

The air fixes the temperature: $T = 1723.7(0.085)/(0.454 \times 0.287) = 1125$ K. Then

$$m_{CO_2} = \frac{344.74(0.085)}{0.1889(1125)} = \mathbf{0.138\ \text{kg}}$$

Each gas fills the whole volume at its own partial pressure — that is Dalton's law doing the work.

### 94 and 95 — Mass fraction and apparent gas constant

$$\text{mass fraction CO}_2 = \frac{264}{264+56} = \mathbf{0.825}$$

$$M_{app} = \frac{320}{8} = 40 \;\Rightarrow\; R = \frac{8.314}{40} = \mathbf{0.208\ \text{kJ/kg·K}}$$

The apparent molecular weight is total **mass** over total **moles** — not an average of the two
molecular weights.

### 75 and 73 — Specific heats from $R$ and $k$

$$c_p = \frac{kR}{k-1} = \mathbf{0.998}, \qquad c_v = \frac{R}{k-1} = \mathbf{0.721\ \text{kJ/kg·K}}$$

Card 73 runs it backwards from the given relations: $c_p = 0.60$ and
$c_v = 0.60 - 95/778 = \mathbf{0.478}$ Btu/lb·°R.

### 74 — Enthalpy change from a $c_p$ polynomial

Integrating the given polynomial from 1000 K gives 19,524 kJ/kmol, and dividing by 28:

$$\Delta h = \mathbf{697\ \text{kJ/kg}}$$

Over a wide temperature range $c_p$ is **not** constant, and the polynomial is the honest way to
handle it.

### 62 — Average $c_p$ from a steam table

$$c_p = \frac{2588.1 - 2581.1}{47.7 - 43.8} = \mathbf{1.795\ \text{kJ/kg·K}}$$

### 72 — Internal energy change of oxygen

$$\Delta U = mc_v\Delta T = 5(0.157)(20) = \mathbf{15.7\ \text{Btu}}$$

### 67 — Specific heat from a measured heat input

$$c = \frac{240}{8(150)} = \mathbf{0.20\ \text{Btu/lb·}^\circ F}$$

---

## Work, entropy and processes

### 49 — Isothermal expansion of nitrogen

$$W = p_1V_1\ln 5 = 2070(0.17)(1.609) = \mathbf{566\ \text{kJ}}$$

### 64 — Work of evaporation at constant pressure

$$W = p\,\Delta V = 2116.8(288.1 - 0.16) = \mathbf{609{,}500\ \text{ft·lb}} = 783\ \text{Btu}$$

The liquid's volume is a **thousandth** of the vapour's, which is why the 0.16 barely matters —
but leaving it out is still the wrong habit.

### 66 — Work along $pV = C$

$$pV = 100\ \text{psia·ft}^3 = 14{,}400\ \text{ft·lb} \;\Rightarrow\; W = 14{,}400\ln(0.1) = \mathbf{-33{,}157\ \text{ft·lb}}$$

### 78 — Isothermal compression of helium

$$W = RT\ln\tfrac14 = 0.4968(527.67)(-1.386) = \mathbf{-363.6\ \text{Btu/lbm}}$$

### 79 — Isothermal compression of oxygen, smaller charge

$$W = nRT\ln 20 = 0.625(8.314)(303.15)(3.00) = \mathbf{4.72\ \text{kJ}}$$

### 81 — Work of a piston at constant pressure

$$W = pAd = 1200\pi(1) = \mathbf{3770\ \text{ft·lb}}$$

### 71 — Internal energy change from heat and work

$$\Delta U = Q - W = 10 - \frac{1500}{778} = \mathbf{8.07\ \text{Btu}}$$

### 83 — Isentropic temperature rise

$$T_2 = 700(1.5)^{0.2857} = \mathbf{786\ ^\circ R}$$

### 85 — Isentropic work on nitrogen

$$W = \frac{R(T_1 - T_2)}{k-1} = \frac{0.07887(560)}{0.4} = \mathbf{110.4\ \text{Btu/lbm}}$$

### 91 — Polytropic exponent from two states

$$\frac{n-1}{n} = \frac{\ln(444.15/278.15)}{\ln(827/138)} = 0.2612 \;\Rightarrow\; n = \mathbf{1.354}$$

### 88 — Work compressing saturated vapour

$$W = u_1 - u_2 = 2518.1 - 2950.1 = \mathbf{-432\ \text{kJ/kg}}$$

### 96 — Work of an expanding elastic sphere

$$p = 120D \;\Rightarrow\; W = \int p\,dV = \frac{60\pi\left(1.3^4 - 1\right)}{4} = \mathbf{87.5\ \text{kJ}}$$

### 97 — Work compressing a heavy gas

$$v_1 = \frac{RT}{p} = 0.5464\ \text{m}^3\text{/kg} \;\Rightarrow\; W = \int p\,dv = \mathbf{33.6\ \text{kJ/kg on the gas}}$$

### 77 — Entropy change over a state cycle

$$\Delta S = m(c_p + c_v)\ln 2 = 2.286(1.7856)(0.6931) = \mathbf{2.83\ \text{kJ/K}}$$

### 89 — Entropy change of an isothermal compression

$$\Delta s = -R\ln 4 = -0.4961(1.386) = \mathbf{-0.688\ \text{Btu/lbm·}^\circ R}$$

Compressing at constant temperature **lowers** entropy — the heat that must be removed carries it
away.

### 92 — Molar entropy change at constant temperature

$$\Delta \bar s = -R_u\ln\frac{150}{200} = \mathbf{+2.39\ \text{kJ/kmol·K}}$$

### 98 — Entropy change of a reversible adiabatic compression

$$\Delta S = \mathbf{0}$$

Reversible and adiabatic **is** isentropic, by definition — the temperatures and the mass are
decoys.

---

## Flow, plant and conversions

### 50 — Air velocity in a pipe

$$\rho = \frac{500}{0.287(303.15)} = 5.75\ \text{kg/m}^3 \;\Rightarrow\; v = \frac{0.1}{5.75(0.007854)} = \mathbf{2.2\ \text{m/s}}$$

### 51 — Water temperature after a heat exchanger

$$\Delta T = \frac{2.8\times10^6}{55{,}000(4.187)} = 12.2\ \text{K} \;\Rightarrow\; 95 - 12.2 = \mathbf{82.8\ ^\circ C}$$

### 52 — Volume a gas company sells per unit bought

$$\frac{V_2}{V_1} = \left(\frac{721.3}{102.27}\right)\left(\frac{271.15}{297.15}\right) = \mathbf{6.44}$$

Buy compressed and warm, sell near-atmospheric and cold — **six and a half cubic metres out for
each one in**, which is the whole commercial point of the question.

### 53 — Temperature rise of a falling container

$$\Delta T = \frac{gh}{c_v} = \frac{9.81(4000)}{3116} = \mathbf{12.6\ \text{K}}$$

### 54 — Cycle efficiency

$$\eta = \frac{52.5}{350} = \mathbf{15\ \%}$$

### 55 — Turbine output with a heat loss

$$\dot W = 10(438.5) - 10 = \mathbf{4375\ \text{kW}}$$

### 56 — Heat loss from a compressor

$$\dot Q = 48.2 - \left(\frac{16.42}{60}\right)(139.586) = \mathbf{10.0\ \text{kW}}$$

### 61 — Volume flow into a boiler tube

$$\dot m = \frac{Av}{v_2} = \frac{4.909\times10^{-4}(100)}{0.06081} = 0.807\ \text{kg/s} \;\Rightarrow\; \dot V_1 = \dot m v_1 = \mathbf{8.2\times10^{-4}\ \text{m}^3\text{/s}}$$

The water enters as a **liquid** — 8.2 × 10⁻⁴ m³/s in, 0.049 m³/s out, a sixtyfold expansion.

### 90 — Boiler heat rate

$$\dot Q = 500(600 - 50) = \mathbf{275{,}000\ \text{kcal/hr}}$$

### 57 and 70 — Gauge to absolute with a non-standard barometer

$$50 + 14.25 = \mathbf{64.25\ \text{psia}}, \qquad 64.8(6.895) = \mathbf{446.8\ \text{kPa}}$$

### 58 — Condenser vacuum

$$(757 - 715)(0.13332) = \mathbf{5.6\ \text{kPa}}$$

### 65 — Pressure of a water column in dynes

$$p = \rho gh = 1(980.66)(100) = \mathbf{98{,}066\ \text{dyne/cm}^2}$$

### 68 — Specific weight of air

$$\gamma = \rho g = 1.196(9.81) = \mathbf{11.74\ \text{N/m}^3}$$

### 86 — Where Fahrenheit reads twice Celsius

$$2C = 1.8C + 32 \;\Rightarrow\; C = 160 \;\Rightarrow\; F = \mathbf{320\ ^\circ F}$$

### 87 and 93 — Temperature *differences* between scales

$$30(1.8) = \mathbf{54\ \text{F}^\circ}, \qquad 55(1.8) = \mathbf{99\ \text{F}^\circ}$$

Differences convert by 1.8 alone — **no 32° offset**. This distinction appears on at least eight
cards across the bank.

### 80, 82, 84 — Duplicates

Card 80 repeats card 15 (**12 kJ**), card 82 repeats card 16 (**7.33 kJ**), and card 84 repeats
card 17 (**12.9**).

---

## Gas properties and the ideal-gas equation (second block)

### 99 and 162 — Enthalpy of helium from its internal energy

Helium is monatomic, so $c_v = \tfrac{3}{2}R = 3.116$ kJ/kg·K and $R = 2.077$ kJ/kg·K.

$$T = \frac{u}{c_v} = \frac{200}{3.116} = 64.2\ \text{K}$$

$$h = u + Pv = u + RT = 200 + 2.077(64.2) = \mathbf{333.4\ \text{kJ/kg}}$$

Equivalently $h = c_pT = 5.193(64.2) = 333.4$. The two routes agree, which is the check.

### 100 — Lifting force of a helium balloon

A 10 m sphere has $V = \tfrac{\pi}{6}(10)^3 = 523.6$ m³. Buoyancy is the *difference* of the two
densities, not the air density alone:

$$\Delta\rho = 1.181 - 0.163 = 1.018\ \text{kg/m}^3$$

$$F = \Delta\rho\, g V = 1.018(9.81)(523.6) = 5{,}229\ \text{N} = \mathbf{5.23\ \text{kN}}$$

### 101 and 124 — Isentropic compression of 1 ft³ of air

$$V_2 = V_1\!\left(\frac{P_1}{P_2}\right)^{1/k} = 1\!\left(\frac{20}{100}\right)^{1/1.4}
= 0.2^{0.7143} = \mathbf{0.317\ \text{ft}^3}$$

### 102 — Adiabatic non-flow process, 2 kg

Adiabatic means $Q = 0$, so $W = -\Delta U$. The internal energy *rises* by 5,000 kJ, therefore
work is done **on** the substance:

$$w = \frac{-5{,}000}{2} = \mathbf{-2.5\ \text{MJ/kg}}$$

### 103 — Work of vaporising 1 kgmole of water at 100 °C

Treating the vapour as ideal and neglecting the liquid volume,

$$W = P(V_g - V_f) \approx PV_g = nRT = 8.314(373.15) = \mathbf{3{,}102\ \text{kJ}}$$

### 105 — Internal energy of steam at 100 psia, 400 °F

$$u = h - Pv = 1227.5 - \frac{100(144)(4.934)}{778} = 1227.5 - 91.3 = \mathbf{1{,}136.2\ \text{Btu/lb}}$$

The 778 converts ft·lbf to Btu; forgetting it is the classic slip here.

### 106 and 119 — Closed system, 1 lb of ideal gas

$c_v = c_p - R = 0.24 - 0.07 = 0.17$ Btu/lb·°R.

$$Q = \Delta U + W = 1(0.17)(10) + 5 = \mathbf{6.7\ \text{Btu}}$$

### 107 — Water-cooled air compressor

Steady flow, so $w = q - \Delta h$. Both the heat and the enthalpy rise work against the shaft:

$$w = -21.4 - 0.24(140) = -21.4 - 33.6 = \mathbf{-55\ \text{Btu/lb}}$$

Negative because the compressor absorbs work.

### 108 — Fluid changing state with flow work and kinetic energy

$$\Delta u = q - w + \Delta(Pv) + \Delta KE = -10 - 250.6 + 18.5 - 15.0 = \mathbf{-257\ \text{Btu/lb}}$$

Internal energy **decreases**. Note that the flow-work term enters with a plus sign because it is
$Pv$ leaving minus $Pv$ entering, already folded into the balance.

### 109 — Average kinetic energy of a gas molecule at 0 °F

0 °F = 255.4 K. Kinetic theory gives $\overline{KE} = \tfrac{3}{2}kT$:

$$\overline{KE} = 1.5(1.3807\times10^{-23})(255.4) = \mathbf{5.3\times10^{-21}\ \text{J}}$$

This depends on temperature alone — the gas species is irrelevant.

### 110 — Isothermal compression of 20 g of oxygen

Duplicate of card 79. $W = \mathbf{4.72\ \text{kJ}}$.

### 111 — Radiator flow for a 30 bhp engine

The stem's heat rejection is 40 hp:

$$\dot Q = 40(42.4) = 1{,}696\ \text{Btu/min}$$

$$\dot m = \frac{1696}{1(10)} = 169.6\ \text{lb/min} \;\Rightarrow\;
\frac{169.6}{8.33} = \mathbf{20.4\ \text{gpm}}$$

### 112 — Exit temperature of 55,000 gallons through a heat exchanger

$$m = 55{,}000(8.33) = 458{,}150\ \text{lb}$$

$$\Delta T = \frac{28\times10^6}{458{,}150(1)} = 61.1\ \text{F}^\circ
\;\Rightarrow\; 110 - 61.1 = \mathbf{48.9\ ^\circ F}$$

### 113 — Cooling water for a Freon-12 heat exchanger

$$\dot Q = 10(76) = 760\ \text{Btu/min} \;\Rightarrow\;
\dot m_w = \frac{760}{1(10)} = \mathbf{76\ \text{lb/min}}$$

### 114 — Specific heat of aluminium by calorimetry

Heat lost by the aluminium equals heat gained by water, calorimeter and stirrer. With
$\Delta T_{Al} = 98.3 - 23.6 = 74.7$ and the rise of the bath $= 8.8$ C°:

$$53.8\,c(74.7) = 76.2(1)(8.8) + 123(0.092)(8.8) + 6.5(8.8)$$

$$4018\,c = 670.6 + 99.6 + 57.2 = 827.4 \;\Rightarrow\; c = \mathbf{0.217\ \text{cal/g}\cdot^\circ C}$$

The published value for aluminium is 0.215, so the experiment closes to about 1 %.

### 115 — Kinetic energy of a high-velocity gas stream

$$KE = \frac{v^2}{2g_cJ} = \frac{800^2}{2(32.174)(778)} = \frac{640{,}000}{50{,}103}
= \mathbf{12.8\ \text{Btu/lb}}$$

### 117 and 120 — Enthalpy change from shaft work and heat

Steady flow with negligible kinetic and potential terms:

$$\Delta h = q - w = -10 - (-15) = \mathbf{+5\ \text{Btu/lb}}$$

The work is negative (done on the fluid) and exceeds the heat rejected, so enthalpy rises.

### 118 — Mass of air in a 700 ft³ tank after isentropic expansion

$$T_2 = 535\!\left(\frac{250}{500}\right)^{0.2857} = 535(0.8203) = 438.9\ ^\circ R$$

$$m = \frac{P_2V}{RT_2} = \frac{250(144)(700)}{53.3(438.9)} = \mathbf{1{,}077\ \text{lb}}$$

### 123 — Polytropic compression, $n = 1.21$

$$W = \frac{P_2V_2 - P_1V_1}{1-n} = \frac{(22.5 - 15)(144)}{1 - 1.21}
= \frac{1080}{-0.21} = \mathbf{-5{,}143\ \text{ft-lb}}$$

Negative: work into the gas. The heat-capacity ratio 1.4 is given only to tempt you into the
isentropic formula, which does not apply when $n = 1.21$.

### 125 — Volume of 3 lb of air at 25 psia, 100 °F

$$V = \frac{mRT}{P} = \frac{3(53.35)(559.67)}{25(144)} = \mathbf{24.9\ \text{ft}^3}$$

### 126 — Internal energy of a two-phase vessel

At the saturation state given, $v_f = 0.001043$ and $v_g = 1.694$ m³/kg:

$$m_f = \frac{5}{0.001043} = 4{,}794\ \text{kg}, \qquad m_g = \frac{5}{1.694} = 2.95\ \text{kg}$$

$$U = 4794(417.3) + 2.95(2506) = 2.000\times10^6 + 7{,}393
= \mathbf{2.008\times10^6\ \text{kJ}}$$

Half the *volume* is vapour but only 0.06 % of the *mass* — the point of the problem.

### 127, 160 and 188 — Air heated in a rigid vessel

Cards 127 and 160 repeat card 9. Card 188 states the initial pressure as **0.3 psig**, so
$P_1 = 0.3 + 14.7 = 15.0$ psia and

$$P_2 = 15\!\left(\frac{1260}{660}\right) = \mathbf{28.6\ \text{psia}}$$

which lands on the same figure as the 15 psia version — a coincidence of rounding, not an error.

### 128 — Enthalpy change of nitrogen

Duplicate of card 74. $\Delta h = \mathbf{697\ \text{kJ/kg}}$.

### 133 — Reversible polytropic expansion of 1 kg of air

Duplicate of card 3. $\mathbf{+17.0\ \text{kJ}}$.

### 140 — Root-mean-square velocity of oxygen at 20 °C

$$v_{rms} = \sqrt{\frac{3RT}{M}} = \sqrt{\frac{3(8.314)(293.15)}{0.032}}
= \sqrt{228{,}500} = \mathbf{478\ \text{m/s}}$$

Note this uses the **universal** gas constant with molar mass in kg/mol.

### 148 — Enthalpy of water at 90 °C

Read straight from the saturation table: $h_f(90\ ^\circ C) = \mathbf{376.9\ \text{kJ/kg}}$.
The approximation $c_p\Delta T = 4.187(90) = 376.8$ agrees to four figures, which is why the
question says *approximate*.

### 161 — Entropy change heating and vaporising 200 g of water

$$\Delta S = mc\ln\frac{T_2}{T_1} + \frac{mh_{fg}}{T_{sat}}
= 200\ln\frac{373.15}{278.15} + \frac{200(539.2)}{373.15}$$

$$= 200(0.2941) + 289.0 = 58.8 + 289.0 = \mathbf{348\ \text{cal/K}}$$

The phase change alone carries five sixths of the entropy rise.

### 165 — Flow work of helium at 20 °C

The stem reads "work posses", which is garbled. The recorded answer is the flow-work value:

$$Pv = RT = 2.077(293.15) = \mathbf{609\ \text{kJ/kg}}$$

### 166 and 186 — Specific volume of air at 800 °R

Card 166 gives the pressure as 3,200 lbf/ft²:

$$v = \frac{RT}{P} = \frac{53.3(800)}{3200} = \mathbf{13.3\ \text{ft}^3/\text{lbm}}$$

Card 186 gives 22.22 psia, which is 3,200 lbf/ft² — the same problem in different clothes:

$$v = \frac{53.34(800)}{22.22(144)} = \mathbf{13.34\ \text{ft}^3/\text{lb}}$$

### 167 — Internal energy of steam in ft·lbf units

$$u = h - Pv = 9{,}800 - 1000(6.5) = \mathbf{3{,}300\ \text{ft-lbf/lbm}}$$

Everything is already in ft·lbf, so no 778 appears.

### 168 — Internal energy change of 5 lbm of oxygen

Duplicate of card 72. $\mathbf{15.7\ \text{Btu}}$.

### 169 — Heating rate of water by a 1.5 kW heater

$$\frac{dT}{dt} = \frac{\dot Q}{mc_v} = \frac{1500}{1(4200)} = \mathbf{0.357\ \text{K/s}}$$

### 170 — Power of a steam turbine

$$P = \frac{1014(251)}{2544.4} = \frac{254{,}514}{2544.4} = \mathbf{100\ \text{hp}}$$

2,544.4 Btu/hr is one horsepower.

### 171 — Isothermal compression of 4 lb of air to half volume

$$W = mRT\ln\frac{V_2}{V_1} = \frac{4(53.34)(699.67)\ln(0.5)}{778}
= \frac{-103{,}470}{778} = \mathbf{-133\ \text{Btu}}$$

133 Btu (140 kJ) must be removed as heat, since $\Delta U = 0$ at constant temperature.

### 172 — Water heated by 300 Btu

Duplicate of card 6. $\mathbf{75.4\ \text{K}}$.

### 173 and 194 — Enthalpy change of nitrogen over a 300 °R drop

$$\Delta h = c_p\Delta T = 0.2483(-300) = \mathbf{-74.5\ \text{Btu/lbm}}$$

### 174 — Gauge 50 psi, barometer 29 inHg

Duplicate of card 70. $\mathbf{446.8\ \text{kPa}}$.

### 175 — Tyre pressure after driving

Absolute at the start: $35 + 14.7 = 49.7$ psia. Constant volume, so pressures scale with
absolute temperature ($54\ ^\circ F = 514\ ^\circ R$, $80\ ^\circ F = 540\ ^\circ R$):

$$P_2 = 49.7\!\left(\frac{540}{514}\right) = 52.21\ \text{psia}
\;\Rightarrow\; 52.21 - 14.7 = \mathbf{37.51\ \text{psig}}$$

Matches Bluebook card 93, the same problem in another sheet.

### 176 — Air added to a tyre

$$m_1 = \frac{34.7(144)(0.53)}{53.34(549.67)} = 0.0903\ \text{lb}, \qquad
m_2 = \frac{44.7(144)(0.53)}{53.34(549.67)} = 0.1163\ \text{lb}$$

$$\Delta m = \mathbf{0.026\ \text{lb}}$$

Temperature is unchanged, so the masses are simply in the ratio of the absolute pressures.

### 178 — Volume before expansion into vacuum

Isothermal, so $P_1V_1 = P_2V_2$ with $P_1 = 760$ mmHg:

$$V_1 = \frac{10(500)}{760} = \mathbf{6.58\ \text{m}^3}$$

### 179 — Work in a rigid tank

Duplicate of card 44. A rigid vessel cannot change volume, so $W = \mathbf{0}$ regardless of how
far the temperature moves.

### 180 — Volume of 1.5 kg of air at 175 kPa, 40 °C

$$V = \frac{1.5(0.287)(313.15)}{175} = \mathbf{0.77\ \text{m}^3}$$

### 181 — Isothermal compression power

$$\dot W = P_1\dot V_1\ln\frac{P_2}{P_1}
= 101.325\!\left(\frac{25}{60}\right)\ln(8.18) = 42.22(2.103) = \mathbf{88.8\ \text{kW}}$$

The 25/60 converts m³/min to m³/s.

### 182 — Mass of propane

$$R = \frac{8.314}{44.1} = 0.1885\ \text{kJ/kg}\cdot\text{K}$$

$$m = \frac{280(2)}{0.1885(313.15)} = \frac{560}{59.03} = \mathbf{9.49\ \text{kg}}$$

### 183 — Barometric pressure where $g$ is not standard

$$P = \rho g h = 13{,}570(9.7)(0.740) = \mathbf{97.4\ \text{kPa}}$$

The reduced $g$ matters: at 9.81 the same column would read 98.5 kPa.

### 184 — Moles of an ideal gas

Duplicate of card 43. $\mathbf{0.0122\ \text{mol}}$.

### 185 — Saturation temperature at 420 psig

$$P = 420 + 14.7 = 434.7\ \text{psia} \;\Rightarrow\; T_{sat} \approx \mathbf{455\ ^\circ F}$$

Read from the steam table. The stem's mention of 212 °F at atmospheric is only there to remind
you that boiling point tracks pressure.

### 187 — Specific volume from specific weight

Same method as card 5 (and identical to `MATH|MATH|5`):

$$v = \frac{1}{\gamma/g} \;\Rightarrow\; \mathbf{1.067\ \text{cm}^3/\text{g}}$$

### 189 — Isentropic compression of a helium–oxygen mixture

Mass-weighted $c_p$ and $c_v$ give $k \approx 1.40$ for this particular 0.4/0.2 split, so

$$T_2 = 520\!\left(\frac{60}{14.7}\right)^{0.2857} = 520(1.4947) = \mathbf{777.2\ ^\circ R}$$

### 190 — Work during a working stroke

Heat is transferred **out** ($-150$) while internal energy **falls** by 400:

$$w = q - \Delta u = -150 - (-400) = \mathbf{+250\ \text{kJ/kg}}$$

Positive: the gas does work on the piston, which is what a working stroke means.

### 191 — Absolute from gauge, in bar

$$P_{abs} = 9 + 0.9 = \mathbf{9.9\ \text{bar}}$$

### 192 — Mass of vapour in a 1 m³ vessel

The liquid occupies 0.0011 m³, leaving

$$V_g = 1 - 0.0011 = 0.9989\ \text{m}^3 \;\Rightarrow\;
m_g = \frac{0.9989}{0.3157} = \mathbf{3.16\ \text{kg}}$$

### 195 — Mass of air in a compressor tank

$$m = \frac{164.7(144)(3)}{53.34(499.67)} = \frac{71{,}150}{26{,}652} = \mathbf{2.67\ \text{lb}}$$

150 psig becomes 164.7 psia; 40 °F becomes 499.67 °R.

### 196 — Mass of acetylene

Duplicate of Bluebook card 87. $\mathbf{0.829\ \text{lb}}$.

### 197 — Pressure on a diver 30 m down in seawater

$$P = 101 + 1.03(9.81)(30) = 101 + 303.1 = \mathbf{404\ \text{kPa}}$$

Seawater's 1.03 relative density adds about 9 kPa over fresh water at this depth.
