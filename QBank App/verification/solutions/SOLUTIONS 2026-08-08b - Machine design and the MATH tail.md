# Worked solutions — machine design, the MATH tail, and the small pools

Written 8 August 2026. Covers the cards left over after the four big pools: the 24 MATH items the
29 July file did not reach, all 36 `MDSL Problems` and 20 `MDSP Practice` cards, and the short
tails in `Pinoybix REFRI`, `MD Elements & MCQ` and `IBONG PIPE`.

Headings carry the full CardID because this file crosses several sheets.

---

## MATH — the remainder

### `MATH|MATH|7` — Polytropic exponent from two states

$$\frac{T_2}{T_1} = \left(\frac{V_1}{V_2}\right)^{n-1}
\;\Rightarrow\; n = 1 + \frac{\ln(T_2/T_1)}{\ln(V_1/V_2)}$$

$$n = 1 + \frac{\ln(294/420)}{\ln(0.06/0.21)} = 1 + \frac{-0.3567}{-1.2528} = \mathbf{1.285}$$

Temperatures must be absolute: 147 °C = 420 K, 21 °C = 294 K.

### `MATH|MATH|21` — Mass of one hydrogen atom

$$m = \frac{1\ \text{g/mol}}{6.022\times10^{23}\ \text{/mol}} = \mathbf{1.66\times10^{-24}\ \text{g}}$$

This is the atomic mass unit itself, which is the point of the question.

### `MATH|MATH|25` — Extension ladder

The top currently reaches $\sqrt{5^2 - 3^2} = 4$ m. To reach 5 m with the foot still 3 m out, the
ladder must be

$$\sqrt{3^2 + 5^2} = \sqrt{34} = 5.831\ \text{m}$$

$$\text{extension} = 5.831 - 5 = \mathbf{0.831\ \text{m}}$$

### `MATH|MATH|26` — Stone dropped from a rising balloon

Take *down* as positive. The stone leaves with an upward velocity of 7.5 m/s, so

$$h = -7.5(6) + \tfrac{1}{2}(9.81)(6)^2 = -45 + 176.6 = \mathbf{131.6\ \text{m}}$$

The recorded 131.81 comes from $g = 9.81$ carried to more places, or from $g = 9.82$; the
difference is rounding, not method.

### `MATH|MATH|43` — Arithmetic mean

$$\frac{18+24+27+30+35+42+50}{7} = \frac{226}{7} = \mathbf{32.29}$$

### `MATH|MATH|44` — Root mean square

$$\sqrt{\frac{11^2 + 23^2 + 35^2}{3}} = \sqrt{\frac{121+529+1225}{3}} = \sqrt{625} = \mathbf{25}$$

The three values happen to make the radicand a perfect square, which is how you know you have not
slipped.

### `MATH|MATH|85` — Polygon with 27 diagonals

$$\frac{n(n-3)}{2} = 27 \;\Rightarrow\; n^2 - 3n - 54 = 0 \;\Rightarrow\; n = 9$$

A **nonagon**.

### `MATH|MATH|111` — Hollow tube in tension

With $d_i = 0.8 D$:

$$A = \frac{\pi}{4}D^2\!\left(1 - 0.8^2\right) = 0.2827 D^2$$

$$0.2827 D^2 = \frac{500{,}000}{140} = 3{,}571\ \text{mm}^2
\;\Rightarrow\; D = 112.4 \approx \mathbf{113\ \text{mm}}$$

### `MATH|MATH|131` and `MATH|MATH|248` — EOQ

$$Q^* = \sqrt{\frac{2DS}{H}}$$

$Q^*$ rises when the carrying cost $H$ **falls** or when demand $D$ **rises**. Both listed
conditions qualify, so the combined option is the answer. Card 248 is the same question repeated.

### `MATH|MATH|147` — Which statement is false

A body turning at constant angular velocity still has **centripetal** acceleration
$a = \omega^2 r$ directed inward. Its *angular* acceleration is zero, but its linear acceleration
is not. The statement "acceleration is zero" is therefore the false one.

### `MATH|MATH|201` — Double integral

$$\int_0^2\!\!\int_0^y (3x^2 + 9y^2)\,dx\,dy
= \int_0^2 \Big[x^3 + 9y^2x\Big]_0^y dy
= \int_0^2 (y^3 + 9y^3)\,dy$$

$$= \int_0^2 10y^3\,dy = \Big[\tfrac{10}{4}y^4\Big]_0^2 = 2.5(16) = \mathbf{40}$$

### `MATH|MATH|230` — Lease against outright purchase

Leasing gives **more** protection against obsolescence, not less — the lessee can walk away at the
end of the term. The option claiming otherwise is the incorrect statement the question asks for.

### `MATH|MATH|236` — Driving then walking

Let $x$ be the hours driven at 40 kph, the rest walked at 5 kph:

$$40x + 5(4 - x) = 55 \;\Rightarrow\; 35x = 35 \;\Rightarrow\; x = 1\ \text{h}$$

So 40 km of the 55 were driven, a fraction of $\mathbf{8/11}$.

### `MATH|MATH|237` — Fill and drain

Pipe A fills in $a$ hours, pipe B empties in $2a$. Working together the net fill takes 1.2 h:

$$\frac{1}{a} - \frac{1}{2a} = \frac{1}{1.2} \;\Rightarrow\; \frac{1}{2a} = 0.8333
\;\Rightarrow\; a = \mathbf{0.6\ \text{h}}$$

### `MATH|MATH|239` — Border planted round a field

A uniform border of width $w$ leaves an inner rectangle

$$(30 - 2w)(40 - 2w) = 600$$

$$1200 - 140w + 4w^2 = 600 \;\Rightarrow\; w^2 - 35w + 150 = 0
\;\Rightarrow\; w = 5\ \text{or}\ 30$$

Only $w = \mathbf{5\ \text{m}}$ fits inside the field.

### `MATH|MATH|240` — Rate of filling at $t = 9$

$$V = t + \sqrt{t} \;\Rightarrow\; \frac{dV}{dt} = 1 + \frac{1}{2\sqrt{t}}
= 1 + \frac{1}{6} = \frac{7}{6}\ \text{gal/h}$$

$$\frac{7/6}{60} = \mathbf{0.0194\ \text{gal/min}}$$

### `MATH|MATH|241` — Leaning pole and its shadow

The triangle formed by pole, shadow and sun ray has angles 61° (sun), 105° (at the pole's base,
being $90° + 15°$) and therefore 14° at the top.

$$\frac{L}{\sin 61°} = \frac{15}{\sin 14°} \;\Rightarrow\; L = \mathbf{54.23\ \text{m}}$$

### `MATH|MATH|242` — Supplement of an angle whose complement is 62°

$$\theta = 90 - 62 = 28°, \qquad 180 - 28 = \mathbf{152°}$$

One option prints 28° itself, which is the trap — it answers a question that was not asked.

### `MATH|MATH|243` — Supplement five times the complement

$$180 - x = 5(90 - x) \;\Rightarrow\; 180 - x = 450 - 5x \;\Rightarrow\; 4x = 270
\;\Rightarrow\; x = \mathbf{67.5°}$$

### `MATH|MATH|249` — What does not affect owner's equity

Paying cash for a licence converts one asset into another — an asset exchange with no equity
effect. Expensing the licence, contributing new capital and paying dividends all move equity.

### `MATH|MATH|254` — Apparent weight loss on submersion

Archimedes: the loss of weight equals the **weight of the fluid displaced**.

### `MATH|MATH|271` — The angle-bisector length relation

For a cevian bisecting an angle, with adjacent sides $b$ and $c$ and the third side cut into
segments $m$ and $n$:

$$t^2 = bc - mn$$

so the bisector length is the square root of (the product of the adjacent sides) minus (the
product of the segments) — which is the wording the option gives.

### `MATH|MATH|290` — A US dry barrel

7,056 in³, which is the figure printed in the stem. The unit is the **US dry barrel**.

---

## Pinoybix REFRI

### `PIPE|Pinoybix REFRI|15` — Absolute zero in Fahrenheit

$$-273.15(1.8) + 32 = \mathbf{-459.67\ ^\circ F}$$

about 460 degrees below zero. One distractor prints 144, which is the latent heat of ice in
Btu/lb and has nothing to do with the question.

### `PIPE|Pinoybix REFRI|27` — A ton of refrigeration in kN·m per hour

$$1\ \text{TR} = 3.516\ \text{kW} = 3.516\ \text{kJ/s} \times 3600 = 12{,}658\ \text{kJ/h}$$

so about **12,660 kN·m/h**. The distractors are 2,545 Btu/h (one horsepower) and 3,413 Btu/h
(one kilowatt).

### `PIPE|Pinoybix REFRI|28` — Boiling point of R-22

R-22's normal boiling point is $-40.8$ °C $= -41.4$ °F. The option printing $-41.04$ is nearest by
a wide margin and is plainly the intended figure with two digits transposed. Graded weaker because
the confirmation rests on reading through a typographical slip.

### `PIPE|Pinoybix REFRI|29` — A ton in Btu per 24 hours

$$2{,}000\ \text{lb} \times 144\ \text{Btu/lb} = \mathbf{288{,}000\ \text{Btu/24 h}}$$

---

## MD Elements & MCQ

### `MD|MD Elements & MCQ|65` — Density of leather belting

Leather runs near 0.95 g/cm³:

$$0.95\ \text{g/cm}^3 \times 0.03613 = 0.0343 \approx \mathbf{0.035\ \text{lb/in}^3}$$

### `MD|MD Elements & MCQ|66` — Density of flat rubber belting

Rubber belting runs near 1.25 g/cm³:

$$1.25 \times 0.03613 = \mathbf{0.045\ \text{lb/in}^3}$$

---

## IBONG PIPE — three cards inherited from PIPE Bank twins

### `PIPE|IBONG PIPE|699` — COP claim at 5 °C against 30 °C ambient

Same problem as `PIPE|PIPE Bank 1-2399|2727`.

$$COP_{Carnot} = \frac{278.15}{303.15 - 278.15} = 11.1$$

A claimed COP of 2.0 is well inside the limit, so the claim is **valid**.

### `PIPE|IBONG PIPE|702` — Hygrometer

Same problem as `PIPE|PIPE Bank 1-2399|2730`. The instrument that floats in a liquid and reads its
specific gravity is the **hydrometer**; the near-homonym is the whole test.

### `PIPE|IBONG PIPE|728` — Duplex double-acting against triplex single-acting

Same problem as `PIPE|PIPE Bank 1-2399|2757`. Four discharge strokes per cycle against three, so
the duplex delivers **more** water at equal bore and speed.

---

## Shafts and keys

### `MD|MDSL Problems|1` — Polar section modulus of a 4 in solid shaft

$$Z_p = \frac{\pi d^3}{16} = \frac{\pi(64)}{16} = \mathbf{12.57\ \text{in}^3}$$

### `MD|MDSL Problems|2` — Hollow shaft, $d_o = 1.25 d_i$

$$T = \frac{\pi\tau}{16}\cdot\frac{d_o^4 - d_i^4}{d_o}$$

With $d_o = 1.25 d_i$ this reduces to $T = 0.2264\,\tau\,d_i^3$, so

$$d_i^3 = \frac{3{,}400{,}000}{0.2264(55)} = 273{,}100\ \text{mm}^3
\;\Rightarrow\; d_i = \mathbf{64.9\ \text{mm}}$$

### `MD|MDSL Problems|3` — 0.75 hp at 1,750 rpm

$$T = \frac{63{,}025(0.75)}{1750} = 27\ \text{in-lb}$$

$$d = \left(\frac{16T}{\pi\tau}\right)^{1/3} = \left(\frac{16(27)}{\pi(7000)}\right)^{1/3}
= \mathbf{0.270\ \text{in}}$$

### `MD|MDSL Problems|4` — Equivalent torque and moment

$$T_e = \sqrt{T^2 + M^2} = \sqrt{275^2 + 415^2} = 497.8\ \text{N-m}$$

$$M_e = \frac{M + T_e}{2} = \frac{415 + 497.8}{2} = \mathbf{456.4\ \text{N-m}}$$

### `MD|MDSL Problems|5` — Shaft diameter, bending governing

$$T = \frac{187{,}000(60)}{2\pi(200)} = 8{,}930\ \text{N-m}$$

$$T_e = \sqrt{2712^2 + 8930^2} = 9{,}332, \qquad M_e = \frac{2712 + 9332}{2} = 6{,}022\ \text{N-m}$$

Bending governs, so

$$d = \left(\frac{32 M_e}{\pi\sigma}\right)^{1/3}
= \left(\frac{32(6022)}{\pi(46.7\times10^6)}\right)^{1/3} = \mathbf{109.5\ \text{mm}}$$

### `MD|MDSL Problems|6` — Propeller shaft with thrust and torque

$$\tau = \frac{16T}{\pi d^3} = \frac{16(150{,}000)}{\pi(125)} = 6{,}111.5\ \text{psi}$$

$$\sigma = \frac{12{,}000}{\pi(6.25)/4 \cdot \ldots} \;\Rightarrow\; \frac{\sigma}{2} = 305.6\ \text{psi}$$

$$\tau_{max} = \sqrt{(305.6)^2 + (6111.5)^2} = \mathbf{6{,}119.2\ \text{psi}}$$

$$\sigma_{c,max} = 305.6 + 6119.2 = \mathbf{6{,}424.8\ \text{psi}}$$

### `MD|MDSL Problems|7` — Shaft sized by angular deflection

$$\theta = \frac{TL}{JG} = \frac{\tau L}{rG} \;\Rightarrow\;
r = \frac{\tau L}{G\theta}$$

$$r = 111.2\ \text{mm} \;\Rightarrow\; d = \mathbf{222.3\ \text{mm}}$$

Twin of `MD|MDSP IBONG|69`. Note the 1° must be converted to radians before dividing.

### `MD|MDSL Problems|8` — Key stress from a 3 in shaft's full torque

$$T = \frac{\pi\tau d^3}{16} = \frac{\pi(12{,}500)(27)}{16} = 66{,}268\ \text{in-lb}$$

$$\tau_{key} = \frac{T}{r\,w\,L} = \frac{66{,}268}{1.5(0.75)(5)} = 11{,}781\ \text{psi}$$

Applying a factor of safety of 2 and the shear-to-tension ratio of 2:

$$S_y = 11{,}781(2)(2) = \mathbf{47{,}124\ \text{psi}}$$

### `MD|MDSL Problems|9` and `MD|MDSP Practice|1` — Square key of equal strength

Key shear capacity: $T = \tau_{key}\,w\,L\,\dfrac{d}{2}$. Shaft capacity:
$T = \dfrac{\pi\tau_{shaft} d^3}{16}$. Setting them equal with $w = d/4$ and
$\tau = S_y/2$ for both materials:

$$\frac{S_y}{2}\cdot\frac{d}{4}\cdot L\cdot\frac{d}{2} = \frac{\pi}{16}\cdot\frac{S_y}{2}\,d^3
\;\Rightarrow\; L = \frac{\pi d}{2} = \mathbf{1.571 d}$$

### `MD|MDSL Problems|11` — Bolts in a heavy-duty coupling

$$T = 34{,}457\ \text{N-m} \;\Rightarrow\; F = \frac{T}{0.15} = 229.7\ \text{kN}$$

Each 25 mm bolt carries 49.1 kN in shear, so

$$n = \frac{229.7}{49.1} = 4.68 \;\Rightarrow\; \mathbf{5\ \text{bolts}}$$

Always round **up**; four bolts would be overstressed.

### `MD|MDSP Practice|15` — Solid shaft, 75 kW at 550 rpm

$$T = \frac{75{,}000(60)}{2\pi(550)} = 1{,}302\ \text{N-m}$$

$$d = \left(\frac{16T}{\pi(26\times10^6)}\right)^{1/3} = \mathbf{63.4\ \text{mm}}$$

Twin of `MD|MDSP IBONG|273`.

### `MD|MDSP Practice|16` — PSME line shaft

$$P = \frac{D^3 N}{53.5} \;\Rightarrow\;
D = \left(\frac{53.5(200)}{900}\right)^{1/3} = \mathbf{2.28\ \text{in}}$$

### `MD|MDSP Practice|17` — PSME main transmitting shaft

$$P = \frac{D^3 N}{80}, \qquad 350\ \text{kW} = 469.3\ \text{hp}$$

$$D = \left(\frac{80(469.3)}{2500}\right)^{1/3} = 2.47\ \text{in} = \mathbf{62.7\ \text{mm}}$$

The three PSME shaft constants — 53.5 for line shafts, 80 for main shafts, 38 for short shafts —
are the whole content of these three cards.

### `MD|MDSP Practice|20` — PSME short shaft

$$P = \frac{D^3 N}{38} = \frac{27(280)}{38} = \mathbf{199\ \text{hp}}$$

### `MD|MDSP Practice|18` — Factor of safety on a 1.998 in shaft

$$\tau = \frac{16T}{\pi d^3} = \frac{16(40{,}000)}{\pi(7.976)} = 25{,}540\ \text{psi}$$

$$FS = \frac{50{,}000}{25{,}540} = \mathbf{1.96}$$

### `MD|MDSP Practice|19` — Moment of inertia of a 30 cm radius shaft

$$I = \frac{\pi r^4}{4} = \frac{\pi(30)^4}{4} = \mathbf{636{,}173\ \text{cm}^4}$$

This is the **area** moment about a diameter. The polar moment $J = \pi r^4/2$ would be twice as
large; the recorded answer is the first, so read the question carefully.

### `MD|MDSP Practice|21` — Flat key length

$$F = \frac{T}{r} = \frac{63{,}000}{2} = 31{,}500\ \text{lb}$$

$$L = \frac{F}{\tau w} = \frac{31{,}500}{5{,}000(1)} = \mathbf{6.3\ \text{in}}$$

---

## Bearings and friction

### `MD|MDSL Problems|12` — Friction power in sleeve bearings

$$T = fWr = 0.1(2800)(0.875) = 245\ \text{in-lb}$$

$$hp = \frac{245(200)}{63{,}025} = \mathbf{0.78}$$

Twin of `MD|MDSP IBONG|283`.

### `MD|MDSL Problems|13` — Collar friction

Uniform pressure gives the mean radius

$$r_m = \frac{2}{3}\cdot\frac{r_o^3 - r_i^3}{r_o^2 - r_i^2} = 1.556\ \text{in}$$

$$T = 0.15(1000)(1.556) = 233\ \text{in-lb}, \qquad
hp = \frac{233(25)}{63{,}025} = \mathbf{0.0926}$$

### `MD|MDSL Problems|14` — Petroff's law for a lightly loaded bearing

$$T = \frac{(hp)(550)(12)}{2\pi N} = 105.042\ \text{in-lb}$$

$$\mu = \frac{Tc}{4\pi^2 N r^3 L} = 1.6424\times10^{-6}\ \text{reyn}$$

matching the printed 1.641 × 10⁻⁶. The source document keys otherwise; resolved in favour of the
bank on 28 July.

### `MD|MDSL Problems|15` — Sleeve bearing pressure

Projected area uses the **inside** diameter and the length:

$$p = \frac{W}{L D_i} = \frac{450}{2(1.125)} = \mathbf{200\ \text{psi}}$$

### `MD|MDSP Practice|13` — Thrust washer capacity

$$A = \frac{\pi}{4}(3^2 - 0.5^2) = \frac{\pi}{4}(8.75) = 6.872\ \text{in}^2$$

$$W = 90(6.872) = \mathbf{618.5\ \text{lb}}$$

---

## Pressure vessels and screws

### `MD|MDSL Problems|16` and `MD|MDSP Practice|22` — Cylindrical water tank

$$p = \rho g h = 9.81(45) = 441.5\ \text{kPa}$$

$$t = \frac{pD}{2\sigma} = \frac{441.45(30)}{2(120)} = \mathbf{55.2\ \text{mm}}$$

The pressure is taken at the **bottom**, where the head is greatest — that is what "consider the
pressure variation" is asking for.

### `MD|MDSL Problems|17` — Bursting pressure of a hemispherical shell

A sphere carries half the stress of a cylinder at the same pressure, so

$$P = \frac{4 t \sigma E}{D} = \frac{4(2.5)(60{,}000)(0.7)}{100} = \mathbf{4{,}200\ \text{psi}}$$

with $t = 0.0635$ m expressed as 2.5 in and $E = 0.7$ the joint efficiency.

### `MD|MDSL Problems|18` — Thick cylinder by Lamé

At the inner face, with $a = 254$ mm and $b = 457.2$ mm:

$$\sigma_t = \frac{p_i(b^2 + a^2) - 2p_o b^2}{b^2 - a^2}
= \frac{69(b^2+a^2) - 2(14)b^2}{b^2 - a^2} = \mathbf{90.1\ \text{MPa}}$$

The thin-wall formula would be badly wrong here — the wall is 40 % of the bore.

### `MD|MDSL Problems|19` — Double square thread

$$\text{major} = \text{root} + p = 0.55 + 0.2 = \mathbf{0.75\ \text{in}}, \qquad
\text{threads per inch} = \frac{1}{0.2} = \mathbf{5}$$

### `MD|MDSL Problems|21` — Braking torque on a square-thread screw

From $e = 0.65$ the lead angle follows as $\tan\lambda = 0.3234$. Lowering (braking) reverses the
friction term:

$$T = \frac{W d_m}{2}\cdot\frac{\tan\lambda - f}{1 + f\tan\lambda}
= 88{,}290(0.035)\frac{0.3234 - 0.15}{1.0485} = \mathbf{510.9\ \text{N-m}}$$

### `MD|MDSL Problems|22` — ACME screw raising 10,000 lb

$$T_{screw} = 2{,}355\ \text{in-lb}, \qquad T_{collar} = 1{,}969\ \text{in-lb}$$

$$T_{total} = 4{,}323\ \text{in-lb}$$

$$N = \frac{10(12)}{1/3} = 360\ \text{rpm}, \qquad
hp = \frac{4323(360)}{63{,}025} = \mathbf{24.7}$$

### `MD|MDSP Practice|12` — Compressive stress in a hollow support

$$A = \frac{\pi}{4}(6^2 - 4.5^2) = \frac{\pi}{4}(15.75) = 12.37\ \text{in}^2$$

$$\sigma = \frac{2000}{12.37} = \mathbf{161.7\ \text{psi}}$$

### `MD|MDSP Practice|14` — Air cylinder push force

$$p = 90\ \text{psi} = 620.5\ \text{kPa}, \qquad
A = \frac{\pi}{4}(0.025)^2 = 4.909\times10^{-4}\ \text{m}^2$$

$$F = 620{,}500(4.909\times10^{-4}) = \mathbf{305\ \text{N}}$$

---

## Belts, chains and clutches

### `MD|MDSL Problems|25` and `MD|MDSP Practice|2` — Centrifugal force in a flat belt

$$w = 6(1/3)(12)(0.035) = 0.84\ \text{lb/ft}, \qquad v = 52.36\ \text{ft/s}$$

$$F_c = \frac{w v^2}{g} = \frac{0.84(52.36)^2}{32.2} = \mathbf{71.5\ \text{lb}}$$

### `MD|MDSL Problems|26` — Open belt length

$$L = 2C + \frac{\pi}{2}(D_1 + D_2) + \frac{(D_1 - D_2)^2}{4C}$$

$$= 160 + \pi(27.5) + \frac{625}{320} = 160 + 86.4 + 1.95 = \mathbf{248.3\ \text{cm}}$$

### `MD|MDSL Problems|27` — Belt tension ratio

$$\frac{F_1}{F_2} = e^{f\theta} = e^{0.35(144\pi/180)} = e^{0.8796} = \mathbf{2.41}$$

The arc of contact must be in radians: 144° = 2.513 rad.

### `MD|MDSL Problems|28`, `MD|MDSL Problems|29` and `MD|MDSP Practice|3` — Chain sprocket and length

Driven sprocket teeth:

$$T_2 = \frac{11(120)}{38} = 34.7 \;\Rightarrow\; \mathbf{35\ \text{teeth}}$$

With the minimum centre distance equal to the large sprocket's pitch diameter,
$C = 19.52$ in $= 11.15$ pitches, so

$$L = 2C + \frac{T_1 + T_2}{2} + \frac{(T_2 - T_1)^2}{4\pi^2 C}
= 22.31 + 23 + 1.31 = 46.6$$

Chain length must be an **even** number of pitches, so $\mathbf{48\ \text{pitches}}$.

### `MD|MDSL Problems|30` — Multiple-disc clutch

Uniform pressure gives $r_m = 77.8$ mm, and there are 6 pairs of surfaces:

$$T = 6(0.4)(1500)(0.0778) = 280\ \text{N-m}$$

$$P = T\omega = 35.2\ \text{kW} = \mathbf{47.2\ \text{hp}}$$

Twin of `MD|MDSP IBONG|287`.

---

## Flywheels and gearing

### `MD|MDSL Problems|35` and `MD|MDSP Practice|5` — Flywheel rim thickness

The rim weight that stores 2,250 ft-lb at the given speeds is $W = 333.7$ lb. At 0.26 lb/in³ for
cast iron:

$$V = \frac{333.7}{0.26} = 1{,}283.5\ \text{in}^3 = \pi(48)(8)t
\;\Rightarrow\; t = \mathbf{1.064\ \text{in}}$$

(Card `MDSP Practice|5` records 1.065 — the same figure at one more place of $\pi$.)

### `MD|MDSL Problems|36` — New pressure angle after a centre-distance change

$$\cos\phi_2 = \frac{r_{b1} + r_{b2}}{C_2} = \frac{100 + 260}{388.15} = 0.9275
\;\Rightarrow\; \phi_2 = \mathbf{23.97^\circ}$$

Base circles do not change when the centres are spread; the pressure angle does. That is the whole
idea being tested.

### `MD|MDSL Problems|37` — Circular pitch from diametral pitch

$$p_c = \frac{\pi}{P_d} = \frac{\pi}{3} = 1.047\ \text{in} = \mathbf{26.6\ \text{mm}}$$

The whole depth and tooth thickness are given only as distractions.

### `MD|MDSL Problems|38` — Helical gear centre distance

$$C = \frac{N_p + N_g}{2 P_{nd}\cos\psi} = \frac{76}{2(10)\cos 20°}
= \frac{76}{18.794} = \mathbf{4.044\ \text{in}}$$

### `MD|MDSL Problems|39` — Radial load on the same helical set

$$P_t = P_{nd}\cos\psi = 9.397, \qquad D = 2.022\ \text{in}, \qquad V = 926.35\ \text{ft/min}$$

$$F_t = 1{,}781.19\ \text{lb}, \qquad \phi_t = \arctan\!\left(\frac{\tan\phi_n}{\cos\psi}\right)
= 15.39°$$

$$F_r = F_t\tan\phi_t = \mathbf{490\ \text{lb}}$$

The **transverse** pressure angle, not the normal one, drives the radial load. Resolved in favour
of the bank against the source key on 28 July.

### `MD|MDSP Practice|6` — Separating force on the gears of problem 38

$$W_t = \frac{1800.7}{1.011} = 1{,}781\ \text{lb}, \qquad
W_s = \frac{W_t\tan 14.5°}{\cos 20°} = \mathbf{490.2\ \text{lb}}$$

### `MD|MDSL Problems|44` — Bevel pinion pitch angle

With shafts at right angles,

$$\gamma = \arctan\frac{N_p}{N_g} = \arctan\frac{14}{42} = \mathbf{18.43^\circ}$$

The document keys 14.5°, which is a *pressure* angle, not a pitch angle. Resolved in favour of the
bank on 28 July.

---

## Worm gearing — the problem 40 family

Four cards work the same drive: a single-thread worm rated 2.25 kW at 650 rpm meshing a 48-tooth
gear of 25 mm circular pitch, worm pitch diameter 100 mm.

### `MD|MDSL Problems|40` and `MD|MDSP Practice|4` — Centre distance

$$D_g = \frac{48(25)}{\pi} = 382\ \text{mm}, \qquad
C = \frac{100 + 382}{2} = \mathbf{241\ \text{mm}}$$

Twin of `MD|MDSP IBONG|289`.

### `MD|MDSL Problems|41` and `MD|MDSP Practice|7` — Tangential load on the worm

$$T = \frac{2250(60)}{2\pi(650)} = 33.05\ \text{N-m}$$

$$W_{t,worm} = \frac{T}{r} = \frac{33.05}{0.05} = \mathbf{661\ \text{N}}$$

### `MD|MDSL Problems|42` and `MD|MDSP Practice|8` — Tangential load on the gear

With $\lambda = 4.55°$ and $f = 0.085$, the force ratio between gear and worm is 5.93:

$$W_{t,gear} = 661(5.93) = \mathbf{3{,}921\ \text{N}}$$

### `MD|MDSL Problems|43` and `MD|MDSP Practice|9` — Efficiency

$$\eta = \frac{\cos\phi_n - f\tan\lambda}{\cos\phi_n + f\cot\lambda}
= \frac{0.9614}{2.0363} = 0.4721 = \mathbf{47.2\%}$$

Under 50 % — which is why single-thread worm drives are self-locking and why they run hot.

### `MD|MDSP Practice|24` — Rolling cylinders in internal contact

Speed ratio and centre distance for cylinders turning the **same** direction means internal
contact, so the radii subtract:

$$C = \frac{60.5 - 22}{2} = \mathbf{19.25\ \text{cm}}$$

Twin of `MD|MDSP IBONG|82`. External contact would add and give 41.25 cm, which is the distractor.
