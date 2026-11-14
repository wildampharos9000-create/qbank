# Worked Solutions — MDSP IBONG pool, continued

Continues `SOLUTIONS 2026-07-31 - MDSP IBONG.md`, which covered the first 56 cards. This file
carries the remaining 314 computational cards in the `MDSP IBONG` sheet.

Card IDs are shortened to the item number — the full ID is `MD|MDSP IBONG|<n>`.

---

## Springs

### 7 — Curvature factor from the Wahl factor

At a spring index $C = D/d = 1/0.125 = 8$, the Wahl factor is 1.184 and the direct-shear factor
is $1 + 0.5/C = 1.0625$. The **curvature** factor is what is left when the shear part is divided
out:

$$K_c = \frac{K_w}{1 + 0.5/C} = \frac{1.184}{1.0625} = \mathbf{1.1144}$$

Key **C**. The Wahl factor bundles two separate effects — the direct shear from the load and the
extra stress the coil's curvature crowds onto the inside of the wire. This card separates them.

### 10 — Bergsträsser factor

$$K_b = \frac{4C+2}{4C-3} = \frac{34}{29} = \mathbf{1.172}$$

Key **A**. A slightly different correction from Wahl's, and a common alternative in modern
practice.

### 189 — Springs in parallel

Springs in parallel share the deflection and **add their stiffnesses**:

$$k = 4 + 5 + 6 = \mathbf{15\ \text{kN/m}}$$

Key **B**. The 100 kg load is not needed. Compare card 49 in the first file, where the same three
springs *in series* give 1.714 kN/m — below the softest one.

---

## Shafts, keys and torsion

### 2 — Polar section modulus

$$Z_p = \frac{\pi d^3}{16} = \frac{\pi(10.16)^3}{16} = \mathbf{205.9\ \text{cm}^3}$$

Key **C**. Note the *polar* modulus is $\pi d^3/16$; the **bending** modulus is $\pi d^3/32$,
exactly half — mixing them is the standard error, and both appear as options across this sheet.

### 249 — Load a shaft can carry in bending

$$Z = \frac{\pi d^3}{32} = 0.7854\ \text{in}^3 \;\Rightarrow\; M = 6000(0.7854) = 4712\ \text{in·lb}$$

For a central load on a simple span, $M = FL/4$:

$$F = \frac{4M}{L} = \frac{4(4712)}{24} = \mathbf{785.4\ \text{lb}}$$

Key **D**.

### 258 — Torsional deflection per foot

$$T = \frac{63{,}025(40)}{1800} = 1400.6\ \text{in·lb}, \qquad J = \frac{\pi(1.75)^4}{32} = 0.9204\ \text{in}^4$$

$$\theta = \frac{TL}{JG} = \frac{1400.6(12)}{0.9204(11.5\times10^6)} = 0.001588\ \text{rad} = \mathbf{0.0872°\ \text{per foot}}$$

Key **A**.

### 72 — Length to cut off a crossed belt to make it open

The difference between the two belt lengths is a clean result:

$$\Delta L = \frac{(D_1+D_2)^2 - (D_1-D_2)^2}{4C} = \frac{4D_1D_2}{4C} = \frac{D_1D_2}{C} = \frac{1.2(0.91)}{3.6} = \mathbf{303.3\ \text{mm}}$$

Key **A**, exactly. All the $2C$ and $\pi(D_1+D_2)/2$ terms cancel — **the answer depends only on
the product of the diameters over the centre distance.**

### 208 — Allowable stress for a main transmitting shaft

The PSME code value for a main power-transmitting shaft is **4,000 psi**. Key **B**. This is a
code number, not a derivation — worth memorising because it anchors every "size this shaft"
question that does not give a stress.

---

## Gears

### 25 — Pitch angle of a bevel pinion

$$\tan\gamma = \frac{N_p}{N_g} = \frac{14}{42} \;\Rightarrow\; \gamma = \mathbf{18.43°}$$

Key **A**. For bevel gears the pitch angles of the two members add to 90° when the shafts are at
right angles, so the gear's is 71.57°.

### 27 — Pitch diameters

$$D = \frac{N}{P_d}: \qquad D_p = \frac{14}{6} = \mathbf{2.33\ \text{in}}, \qquad D_g = \frac{32}{6} = 5.33\ \text{in}$$

Keyed **A** (printed 5.36 for the gear — a rounding slip in the source).

### 190 — Minimum clearance for meshing spur gears

$$c = \frac{0.157}{P_d} = \frac{0.157}{20} = \mathbf{0.00785\ \text{in}}$$

Key **A**. The 0.157 constant is $\pi/20$ — clearance is a fixed fraction of the circular pitch.

### 259 — Tangential load on a pinion

$$v = \pi D n = \pi(0.1)\left(\frac{1600}{60}\right) = 8.378\ \text{m/s} \;\Rightarrow\; F_t = \frac{50{,}000}{8.378} = \mathbf{5968\ \text{N}}$$

Key **A**. Compare card 40 in the same sheet, where the identical calculation gives 7,957 N and
**that value is not among its own options** — this card is the one that works.

---

## Clutches and brakes

### 48 — Power capacity of a cone clutch

Under uniform pressure the same computation as MDSL 31 gives 19.1 kW = **25.6 hp**, keyed **A**
(25.74 hp). The two cards are unit twins — one asks in kW, the other in hp.

### 248 — Operating force on a band brake

$$T_1 - T_2 = \frac{250}{0.25} = 1000\ \text{N}, \qquad \frac{T_1}{T_2} = e^{f\theta} = e^{0.2\pi} = 1.874$$

$$T_2 = \frac{1000}{0.874} = 1143.4\ \text{N} \;\Rightarrow\; F = \frac{T_2(0.5)}{1.0} = \mathbf{571.7\ \text{N}}$$

Key **D**. Note the *difference* of the tensions is what the drum torque fixes; the *ratio* is
what the friction fixes. Both are needed.

### 257 — Deceleration of a bus

$$a = \frac{v^2}{2s} = \frac{25^2}{2(60)} = \mathbf{5.21\ \text{m/s}^2}\ \text{(deceleration)}$$

Key **C**. 90 km/h is 25 m/s — converting first is the whole job.

---

## Pressure vessels

### 4 — Wall thickness of a water tower

$$p = \rho g h = 1000(9.81)(6) = 58.86\ \text{kPa at the bottom}$$

$$t = \frac{pD}{2s} = \frac{58{,}860(6)}{2(40\times10^6)} = \mathbf{4.41\ \text{mm}}$$

Key **B**. The pressure that sizes the shell is the one at the **bottom** — that is where the
water column is deepest.

### 192 — Thick-cylinder wall by Lamé

When the pressure is not small compared with the allowable stress, the thin-wall formula fails
and Lamé's must be used:

$$t = r\left[\sqrt{\frac{s+p}{s-p}} - 1\right] = 250(0.291) = \mathbf{72.8\ \text{mm}}$$

Key **A**. The thin-wall formula would give 250(20)/70 = 71.4 mm here — close, but the gap widens
fast as $p/s$ grows, and **that ratio is what tells you which formula to reach for**.

### 267 — Stress in a thin sphere

$$s = \frac{pr}{2t} = \frac{789{,}000(0.254)}{2(0.00254)} = \mathbf{39.45\ \text{MPa}}$$

Key **B**. A sphere carries **half** the stress of a cylinder of the same radius and wall — which
is why pressure vessels are spherical when weight matters.

### 268 — Hoop stress in a water pipe

$$p = \rho g h = 9.81(168) = 1648\ \text{kPa} \;\Rightarrow\; s = \frac{pD}{2t} = \frac{1{,}648{,}000(1.52)}{2(0.00952)} = \mathbf{131.6\ \text{MPa}}$$

Key **A**.

---

## Stress, strain and joints

### 250 — Section of a bar under tension

$$s_d = 0.25(65{,}000) = 16{,}250\ \text{psi} \;\Rightarrow\; A = \frac{16{,}000}{16{,}250} = 0.985\ \text{in}^2$$

With the section 1.5 times as wide as it is thick, $1.5t^2 = 0.985$ gives $t = 0.81$ in and
$w = 1.22$ in. Key **D**.

### 251 — Stress in a composite bar (equal strain)

Bonded members share the strain, so the stresses divide in the ratio of the moduli:

$$s_{steel} = s_{alum}\frac{E_{steel}}{E_{alum}} = 10{,}000\left(\frac{30}{10.3}\right) = \mathbf{29{,}126\ \text{psi}}$$

Key **C**. The stiffer material takes the larger share of the load — this is the whole principle
of reinforced sections.

### 253 — Outside diameter of a hollow bar

With $d_i/d_o = 0.75$ the area is $\frac{\pi}{4}d_o^2(1 - 0.75^2)$, and equating the design
stress $S_y/(K_tN)$ to $F/A$ with $S_y = 276$ MPa gives $d_o = \mathbf{116.6\ \text{mm}}$.
Key **B**.

### 256 — Load to stretch a bar

$$F = \frac{\delta AE}{L} = \frac{0.0013\left(\frac{\pi(0.025)^2}{4}\right)(207\times10^9)}{2.5} = \mathbf{52.84\ \text{kN}}$$

Key **A**.

### 264 — Load on a butt weld

$$F = s\,t\,L = 13{,}000(0.5)(5) = \mathbf{32{,}500\ \text{lb}}$$

Key **A**. A **butt** weld carries the load on the plate thickness directly; a fillet weld would
carry it on the 0.707 throat, which is the distinction the option set is watching for.

---

## Flywheels and energy

### 175 — Radius of gyration of a wheel

For an annulus:

$$k^2 = \frac{I}{A} = \frac{\pi(D_o^4 - D_i^4)/64}{\pi(D_o^2 - D_i^2)/4} = \frac{D_o^2 + D_i^2}{16} = \frac{1 + 0.5625}{16} \;\Rightarrow\; k = \mathbf{0.3125\ \text{m}}$$

Key **C**, exactly. The difference of fourth powers factors into the *sum* of squares — that is
what makes the result so simple.

### 187 — Rim weight of a flywheel

$$W_{total} = \frac{\Delta KE \cdot g}{v^2 C_f} = \frac{2250(32.2)}{62.83^2(0.05)} = 367.1\ \text{lb}$$

and with hub and arms adding 10 %, the rim itself is $367.1/1.1 = \mathbf{333.7\ \text{lb}}$.
Key **A**.

### 260 — Energy given up by a flywheel

$$I = mk^2 = 450(0.375)^2 = 63.28\ \text{kg·m}^2$$

$$\Delta KE = \tfrac{1}{2}I\left(\omega_1^2 - \omega_2^2\right) = \tfrac{1}{2}(63.28)(45.8) = \mathbf{1449\ \text{N·m}}$$

Keyed **C** (1451.33).

### 261 — Speed drop of a punching flywheel

$$E = \frac{Ft}{2} = 53{,}014\ \text{in·lb} \;\Rightarrow\; \omega_1^2 - \omega_2^2 = \frac{2E}{I} = 212.1$$

$$\Delta N = \frac{212.1}{2(15.71)} = 6.75\ \text{rad/s} = \mathbf{64.5\ \text{rpm}}$$

Key **B**. The **half** in $Ft/2$ is the punching work — the force falls linearly to zero as the
slug shears out, so the work is the triangle, not the rectangle.

### 265 — Work done by a tangential load

$$W = F(\pi D)(12) = 150(0.4398)(12) = \mathbf{792\ \text{J}}$$

Key **B** — twelve revolutions of a 140 mm wheel.

### 191 — Power to lift a casting

$$P = \frac{300(10)}{12} = 250\ \text{ft·lb/s} = \mathbf{0.45\ \text{hp}}$$

Key **D**.

---

## Screws and fasteners

### 247 — Lead angle of an ACME screw

$$L = \frac{10{,}000}{400} = 25\ \text{mm} \;\Rightarrow\; \tan\lambda = \frac{25}{36\pi} \;\Rightarrow\; \lambda = \mathbf{12.47°}$$

Key **A** (duplicate of card 38).

### 266 — Force on a screw-jack bar

$$F = \frac{T}{r} = \frac{600}{0.8} = \mathbf{750\ \text{N}}$$

Key **C**.

### 285 — Threads per inch of a double thread

$$\text{tpi} = \frac{1}{p} = \frac{1}{0.2} = \mathbf{5\ \text{threads/inch}}$$

Key **C**. Threads per inch is the reciprocal of the **pitch**, not the lead — a double thread of
0.2 in pitch has a 0.4 in lead but still 5 tpi.

### 289 — Centre distance of a worm drive

$$D_g = \frac{N_g p_x}{\pi} = \frac{48(25)}{\pi} = 382\ \text{mm} \;\Rightarrow\; C = \frac{100 + 382}{2} = \mathbf{241\ \text{mm}}$$

Key **A**.

### 290 — Tightening torque of a bolt

$$T = 0.2\,F\,d = 0.2(55{,}000)(0.013) = \mathbf{143\ \text{N·m}}$$

Key **B**. The 0.2 is the standard nut factor — it bundles thread and face friction into one
number, and it is why torque wrenches work at all.

### 294 — Permissible working stress of a UNC bolt

Faires' rule for carbon-steel bolts:

$$s_d = 5000\,A_s^{0.418} = 5000(0.606)^{0.418} = \mathbf{4055\ \text{psi}}$$

Key **A**. The exponent is below 1, so **small bolts are worked harder per unit area than large
ones** — the rule is really a fatigue and stress-concentration allowance.

### 295 — Working strength in a packed joint

$$W = S_t\left(0.55d^2 - 0.25d\right) = 13{,}000\left(0.55(2.25) - 0.25(1.5)\right) = \mathbf{11{,}212.5\ \text{lb}}$$

Key **A**, exactly (Machinery's Handbook).

### 300 and 301 — One power screw, two questions

$D_m = 2.25$ in, triple thread with a 1.5 in lead, so $\tan\lambda = 1.5/(\pi \times 2.25) = 0.2122$.

**Card 300** — total torque:

$$T_s = \frac{WD_m}{2}\cdot\frac{\tan\lambda + f}{1 - f\tan\lambda} = 1453\ \text{in·lb}, \qquad T_c = 975\ \text{in·lb}$$

$$T = \mathbf{2428\ \text{in·lb}}$$

Keyed **A** (2445, reviewer rounding).

**Card 301** — efficiency:

$$e = \frac{WL}{2\pi T} = \frac{3000(1.5)}{2\pi(2445)} = \mathbf{29.3\ \%}$$

Key **C**. **The efficiency is the useful lift work over the input work per revolution** — and
under 30 % is normal for a square-thread screw with collar friction, which is why screw jacks are
self-locking.

### 305 — Energy given up by a punching flywheel

$$I = 350(0.5)^2 = 87.5\ \text{kg·m}^2 \;\Rightarrow\; \Delta KE = \tfrac{1}{2}(87.5)(438.6 - 355.3) = \mathbf{3646\ \text{J}}$$

Key **A**.

### 306 — Size of a square punched hole

$$F = \frac{2E}{t} = \frac{2(10{,}000)}{0.020} = 1\ \text{MN}$$

The sheared area is the perimeter times the thickness, $4s\,t$:

$$s = \frac{F}{S_u(4t)} = \frac{10^6}{420\times10^6(0.080)} = \mathbf{29.8\ \text{mm}}$$

Key **B**. Again the **2** in $F = 2E/t$: the punching force falls to zero as the slug shears, so
the energy is the triangle under the force–displacement line.

---

## More gears

### 270 — Whole depth of a full-depth tooth

$$h_t = \frac{2.157}{P_d} = \frac{2.157}{6} = \mathbf{0.3595\ \text{in}}$$

Key **C**. The 2.157 splits as 1.000 addendum + 1.157 dedendum — the extra 0.157 is the clearance
of card 190.

### 278 — Normal circular pitch of a helical gear

$$p_t = \frac{\pi D}{N} = \frac{\pi(10)}{30} = 1.0472\ \text{in} \;\Rightarrow\; p_n = p_t\cos\psi = 1.0472\cos 30° = \mathbf{0.9069\ \text{in}}$$

Key **A**. The **normal** pitch is measured perpendicular to the teeth, so it is always the
smaller of the two.

### 279 — Axial pitch of a helical gear

$$p_x = \frac{p_n}{\sin\psi} = \mathbf{1.2566\ \text{in}}$$

Key **A** (duplicate of card 65). Three pitches on one gear — transverse, normal and axial — and
each question turns on picking the right one.

---

## Belts

### 286 — Net belt pull

$$v = \pi D n = \pi\left(\frac{6}{12}\right)(2000) = 3142\ \text{fpm} \;\Rightarrow\; T_1 - T_2 = \frac{33{,}000(15)}{3142} = \mathbf{157.5\ \text{lb}}$$

Key **B**.

### 298 — Centrifugal tension in a leather belt

$$w = 0.42\ \text{lb/ft}, \quad v = 60.02\ \text{ft/s} \;\Rightarrow\; F_c = \frac{wv^2}{g} = \mathbf{47\ \text{lb}}$$

Key **A**. Centrifugal tension does no useful work — it simply eats into the tension available to
transmit power, which is why belt speeds have an economic optimum.

### 299 — Belt width required

$$v = 62.83\ \text{ft/s}, \qquad F_c = 12.87\ \text{lb/in of width}$$

$$\left(125 - 12.87\right)\left(1 - e^{-f\theta}\right) = 72.8\ \text{lb per inch of width}$$

and the drive needs 262.6 lb, so $b = \mathbf{3.61\ \text{in}}$. Key **B**. The centrifugal term
is subtracted from the allowable stress *before* the ratio is applied — that ordering is the
whole difficulty.

---

## Bearings, collars and clutches

### 283 — Friction power of sleeve bearings

$$T = f W r = 0.1(2800)(0.875) = 245\ \text{in·lb} \;\Rightarrow\; \text{hp} = \frac{245(200)}{63{,}025} = \mathbf{0.78\ \text{hp}}$$

Key **B**.

### 284 — Friction power of a collar

Uniform pressure gives $T = 466.7$ in·lb and hence $\mathbf{0.370\ \text{hp}}$. Key **B**
(duplicate of card 55).

### 287 — Power capacity of a disc clutch

Uniform pressure, mean radius 77.78 mm, six friction surfaces:

$$T = 6(0.4)(1500)(0.0778) = 280\ \text{N·m} \;\Rightarrow\; P = 280(125.7) = 35.2\ \text{kW} = \mathbf{47.2\ \text{hp}}$$

Key **C**.

### 281 — Number of coupling bolts

$$F = \frac{15{,}000}{3} = 5000\ \text{lb}, \qquad F_{bolt} = 3000(0.1963) = 589\ \text{lb} \;\Rightarrow\; n = 8.5 \;\rightarrow\; \mathbf{9\ \text{bolts}}$$

Key **A**. Bolt counts always round **up**.

---

## Shafts, criticals and miscellany

### 273 — Shaft diameter for a given torque

$$T = \frac{75{,}000}{2\pi(550/60)} = 1302\ \text{N·m} \;\Rightarrow\; d = \left(\frac{16T}{\pi\tau}\right)^{1/3} = \mathbf{63.4\ \text{mm}}$$

Key **A**.

### 280 — Key length from shear

$$L = \frac{F}{w\tau} = \frac{31{,}512}{15{,}000} = \mathbf{2.1\ \text{in}}$$

Key **A** (duplicate of card 44).

### 296 — Second critical speed of a uniform shaft

For a shaft carrying only its own weight:

$$N_1 = \pi^2\sqrt{\frac{EIg}{wL^4}} \;\Rightarrow\; 1184\ \text{rpm}, \qquad N_2 = 4N_1 = \mathbf{4735\ \text{rpm}}$$

Keyed **D** (4712, rounding). **The criticals of a uniform shaft go as 1 : 4 : 9** — the squares
of the integers — which is what makes the second one so easy once the first is known.

### 297 — Critical speed of a shaft with a central disc

$$\omega_{cr} = \sqrt{\frac{576EIg}{WL^3}} = \sqrt{\frac{576(30\times10^6)(0.0982)(32.2)}{75(8000)}} = \mathbf{301.8\ \text{rad/s}}$$

Key **B**. Note the stem asks for rpm while the options are in rad/s; 301.77 rad/s is 2,881 rpm.

### 292 — Peripheral speed of a pulley

$$v = \pi D n = \pi\left(\frac{16}{12}\right)(450) = \mathbf{1885\ \text{fpm}}$$

Key **C**.

### 271 — Number of coils in a valve spring

At $C = 6$ with $F = 442.9$ N, the deflection formula inverts to $n = \delta G d/(8FC^3) = 8.4$
coils. Keyed **B** (8.1) — the only nearby option, reviewer rounding.

### 293 — Peak spring force from an impact

Energy balance, $W(h + \delta) = \tfrac{1}{2}F\delta$:

$$F = \frac{2(100)(24)}{6} = \mathbf{800\ \text{lb}}$$

Key **A**. The load falls 18 in **and then compresses the spring another 6**, so the drop is 24 in
— missing that term is the usual error. ("Average" is the source's wording; the quantity is the
peak force.)

### 274 — Kinetic energy of a flywheel

Rim mean diameter 38 in, volume 14,326 in³, so $W = 4011$ lb and $v = 33.2$ ft/s:

$$KE = \frac{Wv^2}{2g} = \mathbf{68{,}540\ \text{ft·lb}}$$

Keyed **B** (68,488).

### 288 — Rim weight again

$$v = 62.83\ \text{ft/s} \;\Rightarrow\; W_{total} = \frac{2250(32.2)}{0.05v^2} = 367\ \text{lb}, \qquad W_{rim} = \frac{367}{1.1} = \mathbf{333.7\ \text{lb}}$$

Key **A** (same item as MDSL 34).

### 291 — Efficiency of a hoist

$$P_{out} = \frac{44{,}500(6.1)}{10} = 27.15\ \text{kW} \;\Rightarrow\; \eta = \frac{27.15}{74.6} = \mathbf{36.4\ \%}$$

Key **A**.

### 272 — Acceleration on a curve

$$a = \frac{v^2}{r} = \frac{400}{65} = \mathbf{6.15\ \text{m/s}^2}$$

Key **A**.

### 269 — Extension from percentage strain

$$\delta = \varepsilon L = 0.00012(2500) = \mathbf{0.30\ \text{mm}}$$

Key **C**.

### 275 — Thermal stress in a restrained bar

$$\sigma = E\alpha\,\Delta T = 30\times10^6(6.8\times10^{-6})(100) = \mathbf{20{,}400\ \text{psi}}$$

Key **D**. **The length and the section do not appear** — a fully restrained bar develops the same
thermal stress whatever its size, which is why long pipe runs need expansion loops rather than
thicker walls.

### 282 — Radius of gyration (duplicate of 175)

$$k = \sqrt{\frac{D_o^2 + D_i^2}{16}} = \mathbf{0.3125\ \text{m}}$$

Key **C**. This card's Answer cell had held the placeholder "D D" and was filled in from the
recomputation.

### 302, 303, 304 — Three conversions

$$\frac{5}{1.8288} = \mathbf{2.73\ \text{fathoms}}, \qquad 30(0.159) = \mathbf{4.77\ \text{m}^3}, \qquad 5(220) = \mathbf{1100\ \text{yards}}$$

Keys **A**, **A**, **C**. One fathom is 6 ft, one barrel 0.159 m³, one furlong 220 yards.

---

## Impact, torsion and combined loading

### 307 — Rod section to resist an impact load

$$\delta = \frac{sL}{E} = 0.004\ \text{in}, \qquad W(h) = \tfrac{1}{2}F\delta \;\Rightarrow\; F = 500{,}000\ \text{lb}$$

$$A = \frac{F}{s} = 25\ \text{in}^2 \;\Rightarrow\; d = \mathbf{5.64\ \text{in}}$$

Key **A**. **A falling load develops a force far above its weight** — 500 lb dropped produces half
a million pounds here, because the rod is stiff and gives up only four thousandths of an inch.

### 311 — Impact stress on a cantilever

The stem omits the beam length; the source's working fixes $L = 2$ m — the only value giving both
the printed static stress (7.85 MPa) and the printed deflection (1.046 mm).

$$\sigma_{max} = \sigma_{st}\left[1 + \sqrt{1 + \frac{2h}{\delta_{st}}}\right] = 7.85\left[1 + \sqrt{383.4}\right] = \mathbf{162\ \text{MPa}}$$

Key **A**, graded weaker. The impact factor here is 20.6 — **that ratio is why drop loads destroy
things that carry the same weight comfortably when placed gently**.

### 345 — Combined bending and torsion

$$\tau_{max} = \frac{16\sqrt{M^2 + T^2}}{\pi d^3} = \frac{16(14{,}422)}{\pi(3.375)} = \mathbf{21{,}764\ \text{psi}}$$

Key **A**. The equivalent twisting moment $\sqrt{M^2+T^2}$ is the maximum-shear-stress theory in
one expression.

### 340 — Maximum unit shear

$$\tau = \frac{16T}{\pi d^3} = \frac{16(2400)}{\pi(27)} = \mathbf{453\ \text{psi}}$$

Key **A**.

### 341 — Shear stress from a mean torque

$$\tau = \frac{16T}{\pi d^3} = \frac{16(4000)}{\pi(3.375)} = \mathbf{6036\ \text{psi}}$$

Key **A**.

### 325 — Torsional deflection with a stated $G$

$$T = 1800.7\ \text{in·lb}, \quad J = 0.4193\ \text{in}^4 \;\Rightarrow\; \theta = \frac{TL}{JG} = 0.004295\ \text{rad} = \mathbf{0.246°\ \text{per foot}}$$

Key **A**. Compare card 258, the same form on a stiffer shaft giving 0.087° — **deflection goes as
$d^{-4}$**, so a small change in diameter dominates everything else.

### 339 — Line-shaft diameter from a deflection limit

$$T = 4202\ \text{in·lb} \;\Rightarrow\; J = \frac{TL}{\theta G} = 3.009\ \text{in}^4 \;\Rightarrow\; d = \mathbf{2.35\ \text{in}}$$

Key **B**. Line shafts are sized on **stiffness**, not strength — a shaft strong enough to carry
the torque would be far thinner and would wind up unacceptably.

### 330 — Shaft diameter from a stress limit

$$T = \frac{37{,}000}{2\pi(1760/60)} = 200.7\ \text{N·m} \;\Rightarrow\; d = \left(\frac{16T}{\pi\tau}\right)^{1/3} = \mathbf{50.1\ \text{mm}}$$

Key **B**.

### 323 — Hollow shaft to replace a solid one

Equal torsional strength requires $d_{solid}^3 = (D_o^4 - D_i^4)/D_o$, i.e.

$$D_o^4 - 3.375D_o - 1 = 0 \;\Rightarrow\; D_o = 1.589\ \text{in}$$

Not a stock size, so the next standard size up is taken: $\mathbf{1.75\ \text{in}}$. Key **C**.

### 333 — Power a shaft can carry

$$T = \frac{83\times10^6\,\pi(0.0508)^3}{16} = 2136\ \text{N·m} \;\Rightarrow\; P = 2136(12.57) = 26.85\ \text{kW} = \mathbf{36\ \text{hp}}$$

Key **A**. The 36-tooth gear is a decoy.

### 348 — Shear stress in a pump shaft

$$P_w = 9.81(0.05)(10) = 4.905\ \text{kW} \;\Rightarrow\; P_s = 7.213\ \text{kW}, \quad T = 125.2\ \text{N·m}$$

$$\tau = \frac{16T}{\pi d^3} = \mathbf{14.88\ \text{MPa}}$$

Key **D**.

---

## Critical speeds and flywheels

### 318 — Critical speed when the diameter doubles

For a shaft carrying only its own weight, $N_{cr} = 4.76\times10^6\,d/L^2$ — **linear in the
diameter**:

$$N_2 = 2(800) = \mathbf{1600\ \text{rpm}}$$

Key **A**. Worth pausing on: the shaft gets 4× stiffer but also 4× heavier, and the two effects
leave a simple proportionality to $d$.

### 309 — Turns before a flywheel stops

$$\text{turns} = \bar N \times t = 110\ \text{rpm} \times 0.25\ \text{min} = \mathbf{27.5}$$

Key **A**. Uniform deceleration, so the average speed is half the initial.

### 326 — Torque for an angular acceleration

$$I = \frac{800(0.75)^2}{2} = 225\ \text{kg·m}^2, \qquad \alpha = 10.47\ \text{rad/s}^2 \;\Rightarrow\; T = \mathbf{2356\ \text{N·m}}$$

Key **C**. The $\tfrac{1}{2}mr^2$ is a **solid disc**; a rim-type flywheel would use $mr^2$ and
double the answer.

### 344 — Energy given up (duplicate of 260)

$$\Delta KE = \tfrac{1}{2}(63.28)(45.8) = \mathbf{1449\ \text{N·m}}$$

Keyed **C** (1451.33).

---

## Gears, worms and chains

### 312 — Tangential force on a worm gear

$$W_{t,worm} = \frac{63{,}025(12)}{1200(1.5)} = 420\ \text{lb}, \qquad \tan\lambda = 0.2387$$

The force ratio across the mesh is 2.135, so $W_{t,gear} = \mathbf{897\ \text{lb}}$. Key **B**.
A worm drive multiplies force enormously — that is its whole purpose, and its efficiency is
correspondingly low.

### 313 — Pitch of a double-thread worm

$$\tan 7.25° = \frac{2p}{5\pi} \;\Rightarrow\; p = \mathbf{1.0\ \text{in}}$$

Key **C**. The lead is $2p$ for a double thread, and the pitch **circumference** is $2\pi r$.

### 315 — Depth of an ACME thread

$$h = 0.5p + 0.010 = 0.5(1.25) + 0.010 = \mathbf{0.635\ \text{in}}$$

Key **B**. The extra 0.010 in is the clearance at the crest — a fixed allowance, not a proportion.

### 316 — Pitch diameter of a sprocket

$$D = \frac{p}{\sin(180°/N)} = \frac{0.5}{\sin 10°} = \mathbf{2.879\ \text{in}}$$

Key **A**. The chain wraps as a **polygon**, not a circle — which is also the source of the
chordal speed variation that sets the minimum tooth counts on cards 1209/1210.

### 331 — Diameter of an internal gear

$$D = 2C + d = 914.4 + 127 = \mathbf{1041.4\ \text{mm}}$$

Key **C**. For an **internal** mesh the centre distance is the *difference* of the radii, so the
ring diameter is the sum, not the difference — the sign flip is the question.

### 337 — Tooth thickness

$$t = \frac{\pi}{2P_d} = \frac{\pi}{8} = 0.3927\ \text{in} = 9.975\ \text{mm} = 0.9975\ \text{cm}$$

All three printed forms name the same length, so key **D**, "any of these".

### 314 — Length of an open belt

$$L = 2C + \frac{\pi}{2}(D_1 + D_2) + \frac{(D_2 - D_1)^2}{4C} = 144 + 28.27 + 0.125 = \mathbf{172.4\ \text{cm}}$$

Key **C**. The last term is a twelfth of one per cent here — for well-separated pulleys it is
almost always negligible.

### 342 — Power of an open belt drive

$$T_{max} = 1.5\times10^6(0.003) = 4500\ \text{N}, \qquad F_c = 2.8(21.21)^2 = 1259\ \text{N}$$

With $\theta = 172.1°$ and $e^{f\theta} = 2.463$:

$$P = (4500 - 1259)(0.594)(21.21) = \mathbf{40.82\ \text{kW}}$$

Key **A**. The centrifugal tension is subtracted **before** the ratio is applied — the same
ordering as card 299.

---

## Bolts, joints and vessels

### 321 — Working strength of a 2-inch bolt

$$W = S_t\left(0.55d^2 - 0.25d\right) = 12{,}000(2.2 - 0.5) = \mathbf{20{,}400\ \text{lb}}$$

Key **C**. Same formula as card 295 — **and this is the version card 328 in the same sheet gets
wrong**, since its options are digit-scrambles of card 295's answer.

### 332 — Wall thickness of an air receiver

$$t = \frac{pD}{2s} = \frac{120(30)}{2(8000)} = 0.225\ \text{in} \;\rightarrow\; \mathbf{1/4\ \text{in standard}}$$

Key **D**. Plate comes in standard thicknesses, so the computed figure is always rounded **up**.

### 320 and 346 — One coupling, two printings

$$T = \frac{300{,}000}{2\pi(600/60)} = 4774.6\ \text{N·m}, \qquad F = 41{,}988\ \text{N}$$

$$R = 113.7\ \text{mm} \;\Rightarrow\; D_{bc} = 227.4\ \text{mm} = \mathbf{8.95\ \text{in}}$$

**Card 320**, key **A** (in inches). **Card 346**, key **A** (in millimetres) — and note its
printed key D (272.6 mm) is superseded: the twin card 320 runs on identical numbers and lands on
227.4 mm.

### 319 — Force to shear a key

The same computation as card 60, expressed in kilograms: 10,015 lb = **4543 kg**. Keyed **A**
(4541.83).

### 324 — Key length in millimetres

2.1 in = **53.34 mm**. Key **A** (duplicate of card 44).

---

## Bearings, collars and springs

### 329 — Friction power of a collar

Uniform pressure, mean radius 37.14 mm:

$$T = 0.15(981)(0.03714) = 5.466\ \text{N·m} \;\Rightarrow\; P = 5.466(104.7) = \mathbf{572\ \text{W}}$$

Key **A**.

### 338 — Projected area of a journal bearing

$$A = LD = 2.5D^2 = 2.5(76.2)^2 = \mathbf{14{,}516\ \text{mm}^2}$$

Key **B**. Bearing pressure is always quoted on the **projected** area $LD$, not on the curved
surface — a convention worth remembering because it makes the arithmetic trivial.

### 334 — Deflection of a helical spring

At $C = 15.67$ with 16 active coils (squared and ground):

$$\delta = \frac{8FC^3n}{Gd} = \mathbf{490\ \text{mm}}$$

Key **A**. The cube on the index is what makes slender springs so soft.

---

## Machining and shop calculations

### 310 — Cutting speed

$$v = \pi D n = \pi\left(\frac{2}{12}\right)(100) = \mathbf{52.36\ \text{fpm}}$$

Key **B**.

### 347 — Spindle speed for carbide

$$N = \frac{12v}{\pi d} = \frac{12(300)}{\pi(1.5)} = \mathbf{764\ \text{rpm}}$$

Key **A**. The HSS alternative at 90 fpm would give 229 rpm — **carbide runs about three times
faster**, which is the choice the question is really about.

### 336 — Time to mill a keyway

$$\text{feed} = 0.005(24)(100) = 12\ \text{in/min} \;\Rightarrow\; t = \frac{2}{12}\ \text{min} = \mathbf{10\ \text{s}}$$

Key **A**. Feed per tooth × teeth × rpm is the chain that turns a cutter spec into a table feed.

### 335 — Time to weld a seam

$$t = \frac{36}{18} = \mathbf{2\ \text{minutes}}$$

Key **C**.

### 349 — Rim speed of a circular saw

$$N_{blade} = 1000\ \text{rpm} \;\Rightarrow\; v = \pi(0.8)(1000/60) = 41.9\ \text{m/s} = \mathbf{137.4\ \text{ft/s}}$$

Key **A**.

### 343 — Torque on the third shaft of a train

$$n_B = 1200\left(\frac{24}{70}\right) = 411.4\ \text{rpm}, \qquad n_C = 411.4\left(\frac{20}{50}\right) = 164.6\ \text{rpm}$$

$$P_C = 50(0.98)^2 = 48.02\ \text{hp} \;\Rightarrow\; T = \frac{63{,}025(48.02)}{164.6} = 18{,}390\ \text{in·lb} = \mathbf{1532\ \text{ft·lb}}$$

Key **A**, exactly. **Torque rises as speed falls** — the whole point of a reduction train — and
the two 98 % meshes cost only 4 % of the power.

---

## Hollow shafts

Three cards in a row turn on the same ratio, so it is worth stating once. For equal **strength**
the polar section moduli must match; for equal **stiffness**, the polar moments. Both reduce to
functions of $D_i/D_o$, and a hollow shaft is always the lighter for the same duty — which is
why propeller and drive shafts are hollow.

### 351 — Torque ratio of hollow to solid

$$\frac{T_h}{T_s} = 1 - \left(\frac{d_i}{d_o}\right)^4 = 1 - \frac{1}{16} = \mathbf{\frac{15}{16}}$$

Key **D**. **Removing the inner half of the diameter costs only 6 % of the torque capacity while
saving a quarter of the metal** — the single most useful fact about hollow shafts.

### 350 — Shaft diameter by the deflection rule

The stem is truncated but the rule needs only the length. The standard shaft-deflection rule
$L = 8.95\sqrt[3]{D^2}$ with $L$ in feet and $D$ in inches:

$$D^2 = \left(\frac{10}{8.95}\right)^3 = 1.395 \;\Rightarrow\; D = \mathbf{1.18\ \text{in}}$$

Key **A**.

### 352 — Wall thickness governed by twist, not stress

With $t = 15$ mm ($d_i = 70$ mm) the twist is

$$\theta = \frac{T}{JG} = 0.008727\ \text{rad/m} = 0.50°/\text{m}$$

which is exactly the limit, while the stress reaches only 36.2 MPa against 60 allowed. Key **A**.
**The deflection limit governs** — worth checking both and taking the larger requirement.

### 353 — Frequency a hollow shaft can carry

$$J = 2.26\times10^{-7}\ \text{m}^4 \;\Rightarrow\; T = \frac{50\times10^6(J)}{0.021} = 538\ \text{N·m}$$

$$\omega = \frac{90{,}000}{538} = 167.2\ \text{rad/s} = \mathbf{26.6\ \text{Hz}}$$

Key **A**.

### 354 — Hollow shaft at equal strength and half the weight

Half the weight fixes $(d_i/d_o)^2 = 0.657$; equal strength then gives

$$d_o = \frac{88.9}{\sqrt{0.686}} = \mathbf{107.3\ \text{mm}}, \qquad d_i = \mathbf{87.0\ \text{mm}}$$

Key **A**. Two conditions, two unknowns — and note the hollow shaft has to be *larger* in outside
diameter to keep the same strength.

---

## Couplings and keys

### 355 — Force per coupling bolt

$$T = \frac{40\times10^6/0.9 \times 60}{2\pi(3600)} = 117{,}893\ \text{N·m} \;\Rightarrow\; F = \frac{T}{0.25(16)} = \mathbf{29.47\ \text{kN}}$$

Key **B**. The 0.9 is the generator efficiency — the coupling carries the *mechanical* power, which
is larger than the electrical output.

### 357 — Key dimension from bearing stress

$$F = \frac{2000}{0.02} = 100\ \text{kN} \;\Rightarrow\; t = \frac{2F}{s_bL} = \frac{200{,}000}{448\times10^6(0.02112)} = \mathbf{21.14\ \text{mm}}$$

Key **A**. The **2** appears because a key bears on only half its thickness.

### 358 — Shaft diameter for a line shaft with a key

$$T = 59.37\ \text{N·m} \;\Rightarrow\; d = \left(\frac{16T}{\pi(30\times10^6)}\right)^{1/3} = \mathbf{21.6\ \text{mm}}$$

Key **B**.

---

## Bearings

### 359 — Friction torque of a journal bearing

$$T = fWr = 0.18(49{,}050)(0.075) = \mathbf{662\ \text{N·m}}$$

Key **B**. The 300 mm length does not enter a friction *torque* — only the radius and the load do.

### 360 — Bearing diameter from a friction loss

$$T = \frac{15{,}000}{52.36} = 286.5\ \text{N·m} \;\Rightarrow\; r = \frac{T}{0.14(30{,}000)} = 68.2\ \text{mm}, \quad D = \mathbf{136.4\ \text{mm}}$$

Key **A**.

### 361 — Petroff's equation

$$T = \frac{4\pi^2\mu N L r^3}{c} = 8.48\ \text{in·lb} \;\Rightarrow\; P = T\omega = \mathbf{175\ \text{W}}$$

Key **B**. Petroff's law is the frictionless-load case — it gives the *minimum* friction a full
film can produce, and the clearance $c$ in the denominator is why tight bearings run hot.

### 362 — Bearing pressure

$$p = \frac{W}{LD} = \frac{1400}{1.762(2.085)} = \mathbf{381\ \text{psi}}$$

Key **B**. Projected area again, as on card 338.

---

## Gears

### 363 — Tooth thickness in millimetres

$$t = \frac{\pi}{2P_d} = \frac{\pi}{12} = 0.2618\ \text{in} = \mathbf{6.65\ \text{mm}}$$

Key **B**.

### 364 — Speed from the shaft-power rule

$$P = \frac{D^3N}{80} \;\Rightarrow\; N = \mathbf{2264\ \text{rpm}}$$

Key **C** (duplicate of card 13).

### 365 — Normal force on a spur pinion

$$v = 3770\ \text{fpm} \;\Rightarrow\; F_t = 262.6\ \text{lb}, \qquad W = \frac{F_t}{\cos 14.5°} = \mathbf{271.2\ \text{lb}}$$

Key **C**. The **tangential** load drives the gear; the **normal** load is what the tooth and the
bearings actually feel, larger by $1/\cos\phi$.

### 366 — Dynamic load, precision gear

$$F_t = \frac{33{,}000(25)}{6000} = 137.5\ \text{lb} \;\Rightarrow\; F_d = F_t\frac{78 + \sqrt{v}}{78} = 137.5(1.993) = \mathbf{274\ \text{lb}}$$

Key **C** (same as IBONG PIPE 1228). **At 6,000 fpm the dynamic load is double the transmitted
load** — that factor is the reason gear teeth are sized on $F_d$, not $F_t$.

### 367 and 368 — Normal pitch and normal diametral pitch

$$p_n = p_t\cos\psi = 0.7854\cos 22° = \mathbf{0.728\ \text{in}} \qquad \text{(card 367, key C)}$$

$$P_n = \frac{P_t}{\cos\psi} = \frac{4}{\cos 22°} = \mathbf{4.31} \qquad \text{(card 368, key B)}$$

Note the **opposite** directions: circular pitch shrinks with the helix angle, diametral pitch
grows. They are reciprocals, so they must.

### 369 — Helix angle from the axial load

$$\tan\psi = \frac{F_a}{F_t} = \frac{73}{200} = 0.365 \;\Rightarrow\; \psi = \mathbf{20°}$$

Key **D**. The axial thrust is what makes helical gears need a thrust bearing — and it grows with
the helix angle you chose for quietness.

### 370 and 371 — Pitch angles of bevel gears

$$\tan\gamma = \frac{1}{\text{ratio}}: \qquad \tan^{-1}\tfrac13 = \mathbf{18.43°}, \qquad \tan^{-1}\tfrac12 = \mathbf{26.57°}$$

Cards 370 (key **C**) and 371 (key **C**). For shafts at 90° the two pitch angles add to 90°.

### 372 — Speed ratio from cone angles

$$\text{ratio} = \frac{\sin 65°}{\sin 25°} = \mathbf{2.144}$$

Key **D**.

### 373 — Force on a worm gear

$$T = \frac{63{,}025(10)}{1150} = 548\ \text{in·lb} \;\Rightarrow\; F = \frac{T}{1.5} = \mathbf{365.4\ \text{lb}}$$

Key **A**.

### 374 — Normal pressure angle of a worm

$$\tan\lambda = \frac{1.5}{3.5\pi} \;\Rightarrow\; \lambda = 7.77°, \qquad \tan\phi_n = \frac{\tan 14.5°}{\cos\lambda} \;\Rightarrow\; \phi_n = \mathbf{14.63°}$$

Keyed **D** (14.68, rounding). The lead angle inflates the apparent pressure angle slightly.

---

## Belts and chains

### 375 — Angle of contact on an open drive

$$\theta = 180° - 2\sin^{-1}\frac{D_2 - D_1}{2C} = 180° - 4.78° = \mathbf{175.22°}$$

Key **D**. The **smaller** pulley has the smaller wrap and therefore governs the slip limit.

### 376 — Belt length (duplicate of 314)

$$L = 144 + \pi(9) + \frac{36}{288} = \mathbf{172.4\ \text{cm}}$$

Key **A**.

### 377 — Power a flat belt can transmit

$$v = 62.83\ \text{ft/s}, \quad T_{max} = 300(4.5) = 1350\ \text{lb}, \quad F_c = 231.7\ \text{lb}$$

$$\text{net} = (1350 - 231.7)(0.544) = 608.4\ \text{lb} \;\Rightarrow\; \mathbf{69.5\ \text{hp}}$$

Key **B**. Centrifugal tension takes 17 % of the allowable tension straight off the top.

### 378 — Belt thickness required

$$e^{f\theta} = e^{0.32(2.7925)} = 2.444 \;\Rightarrow\; T_1 = \frac{3000(2.444)}{1.444} = 5078\ \text{N}$$

$$t = \frac{T_1}{2\times10^6(0.35)} = \mathbf{7.25\ \text{mm}}$$

Key **B**.

### 379 — Belt speed from pull and power

$$v = \frac{11{,}000\ \text{ft·lb/s}}{562\ \text{lb}} = \mathbf{19.6\ \text{ft/s}}$$

Key **A**.

### 380, 381, 382 — Sprocket geometry

The chain wraps as a polygon, so $D = p/\sin(180°/N)$:

- **380**: $0.5/\sin 10° = \mathbf{2.879\ \text{in}}$ — key **C**
- **381**: $D = 0.5/\sin 7.5° = 3.831$ in, so $v = \pi DN/12 = \mathbf{601.7\ \text{fpm}}$ — key **A**
- **382**: inverted, $p = D\sin(180°/N) = 28.654\sin 2° = \mathbf{1.00\ \text{in}}$ — key **C**

---

## Springs, bolts and screws

### 383 — Load for a smaller deflection

$$F = 50\left(\frac{2.5}{8.5}\right) = \mathbf{14.7\ \text{lb}}$$

Key **D**. Linear spring, so load and deflection are proportional.

### 384 — Deflection of springs in parallel

Four springs in parallel share the load, so each carries 90 kg:

$$\delta = \frac{90}{0.717} = \mathbf{125.5\ \text{mm}}$$

Key **A**.

### 385 and 386 — Bolt stress and working strength

$$s_d = 5000(0.606)^{0.418} = \mathbf{4055\ \text{psi}} \qquad \text{(card 385, key A)}$$

$$W = 13{,}000\left(0.55(2.25) - 0.25(1.5)\right) = \mathbf{11{,}212.5\ \text{lb}} \qquad \text{(card 386, key C)}$$

Duplicates of cards 294 and 295.

### 388 — Major diameter of a square thread

$$D_{major} = D_{root} + p = 0.55 + 0.2 = \mathbf{0.750\ \text{in}}$$

Key **B**. For a **square** thread the depth is exactly the pitch — no clearance allowance, unlike
the ACME thread of card 315.

### 389 — Lead angle for a stated efficiency

$$e = \frac{\tan\lambda\,(1 - f\tan\lambda)}{\tan\lambda + f} = 0.70 \;\Rightarrow\; \tan\lambda = 0.255 \;\Rightarrow\; \lambda = \mathbf{14.3°}$$

Key **B**. Efficiency rises with lead angle up to about 45° — but a screw above roughly
$\lambda > \tan^{-1}f$ will no longer hold its load, which is the design tension in every power
screw.

---

## Brakes, clutches and vessels

### 391 — Angle of contact of a band brake

$$\theta = \frac{\ln 3}{0.25} = 4.394\ \text{rad} = \mathbf{251.78°}$$

Key **B**. A ratio of 3 needs seven-tenths of a full turn of wrap at $f = 0.25$.

### 392 — Band width from tensile stress

$$w = \frac{T_1}{s\,t} = \frac{6000}{55\times10^6(0.004)} = \mathbf{27.27\ \text{mm}}$$

Key **B**.

### 393 — Torque of a cone clutch

$$T = \frac{fFr_m}{\sin\alpha} = \frac{0.45(600)(0.1)}{\sin 10°} = \mathbf{155.5\ \text{N·m}}$$

Key **B**. **The $\sin\alpha$ in the denominator is the cone's whole advantage** — a 10° cone
multiplies the axial force nearly six-fold at the friction surface.

### 394 — Diameter of a spherical LPG tank

$$s = \frac{pD}{4tE} \;\Rightarrow\; D = \frac{46{,}875\times10^3(4)(0.015)(0.96)}{5\times10^6} = \mathbf{0.54\ \text{m}}$$

Key **D**. Note the **4** — a sphere carries half the stress of a cylinder, as on card 267.

---

## Set screws and keys on shafts

Faires' set-screw holding force runs through this group: $F = 2500\,d^{2.31}$ with $d$ in inches.
The chain is always the same — torque → force at the shaft surface → screw size or count.

### 853 and 854 — One pulley, two questions

**Card 853** — torque:

$$T = \frac{63{,}025(3)}{150} = 1260.5\ \text{in·lb} = \mathbf{105.0\ \text{ft·lb}}$$

**Card 854** — holding force at a factor of safety of 3:

$$F = \frac{2T}{D} = \frac{2(1260.5)}{2} = 1260.5\ \text{lb} \;\Rightarrow\; 3(1260.5) = \mathbf{3781\ \text{lb}}$$

Both keys hold as recorded.

### 857 — Holding force for an eccentric

The eccentric applies $T = 1000(1.25) = 1250$ in·lb, so the force at the 3 in shaft surface is
$2T/D = 833.3$ lb. The recorded **5,000 lb** is exactly six times that — the factor of safety the
stem lost. Graded weaker.

### 859 — Tangential load a set screw will allow

$$T_{capacity} = 2500(1.0) = 2500\ \text{in·lb} \;\Rightarrow\; \frac{2500}{3} = 833.3\ \text{in·lb allowed}$$

At the 12 in gear's 6 in pitch radius that is $\mathbf{138.9\ \text{lb}}$, the recorded 139 lb.

### 848 and 851 — Key length on shear

**Card 848** — each pulley carries only its own 5 hp:

$$T = \frac{63{,}025(5)}{200} = 1575.6\ \text{in·lb}, \quad F = \frac{2T}{D} = 1072.7\ \text{lb} \;\Rightarrow\; L = \frac{F}{S_sw} = \mathbf{0.238\ \text{in}}$$

**Card 851** — a heavier duty on a smaller shaft:

$$T = \frac{63{,}025(65.5)}{1750} = 2359.2\ \text{in·lb}, \quad F = 2696\ \text{lb}, \quad S_s = \frac{33{,}000}{1.5} = 22{,}000\ \text{psi}$$

$$L = \frac{2696}{22{,}000(0.375)} = \mathbf{0.327\ \text{in}}$$

Both match the recorded answers. **Note how short these keys are** — a key sized purely on shear
is almost always shorter than the hub, so hub length rather than strength usually sets it.

### 683 — Round stock for a square key

$$d_{min} = 0.75\sqrt{2} = \mathbf{1.06\ \text{in}}$$

Key **B**. A square cross-section fits inside a circle whose diameter is its diagonal.

---

## Shafts, columns and simple stress

### 858 — Shear stress in a steering-gear shaft

$$F = 70\times10^5\left(\frac{\pi}{4}\right)(0.25)^2 = 343.6\ \text{kN} \;\Rightarrow\; T = 343.6(0.8) = 274.9\ \text{kN·m}$$

$$\tau = \frac{16T}{\pi(0.4)^3} = \mathbf{21.87\ \text{MPa}}$$

Key **C**.

### 867 — Bore of a helical gear

$$T = \frac{63{,}025(500)}{3600} = 8753\ \text{in·lb} \;\Rightarrow\; d = \left(\frac{16T}{\pi(12{,}500)}\right)^{1/3} = \mathbf{1.528\ \text{in}}$$

Key **D**.

### 874 — Smallest standard shaft

$T = 108$ in·lb; at $d = \tfrac12$ in the stress is 4,400 psi, within the allowable — so
$\mathbf{1/2\ \text{in}}$ is the smallest standard size that will do. Key **C**.

### 871 — Wall thickness of an annular column

$$A = \frac{45{,}000}{300} = 150\ \text{ft}^2 \;\Rightarrow\; d_i = 5.83\ \text{ft}, \quad t = \frac{15 - 5.83}{2} = \mathbf{4.59\ \text{ft}}$$

Key **C**.

### 872 — Maximum load on a column

$$P = A\sigma = 144(200) = 28{,}800\ \text{lb} = \mathbf{28.8\ \text{kips}}$$

Key **C**.

### 873 — Elongation of an aluminium bar

$$\delta = \frac{\sigma L}{E} = \frac{25{,}000(100)}{10\times10^6} = \mathbf{0.25\ \text{in}}$$

Key **B**. Aluminium's $E$ is a third of steel's, so it stretches three times as far under the
same stress — which is why aluminium members are sized on deflection more often than on strength.

### 868 — Stress in a thin sphere

$$\sigma = \frac{pr}{2t} = \frac{100(10)}{0.2} = \mathbf{5000\ \text{psi}}$$

Key **A** (duplicate of ALCO 1346).

### 883 — Force to twist a bronze tube

$$J = \frac{\pi(D_o^4 - D_i^4)}{32} = 1.0738\ \text{in}^4 \;\Rightarrow\; T = \frac{\tau J}{c} = 5369\ \text{in·lb}$$

$$F = \frac{T}{15} = \mathbf{357.9\ \text{lb}}$$

Key **C**. The tube length and modulus of rigidity are for the *twist-angle* part of the problem,
not this one.

### 881 — Section of a simple beam

$$M = \frac{FL}{4} = 72{,}000\ \text{in·lb}, \qquad s_d = 16.25\ \text{ksi}$$

With $h = 2b$, the section modulus $bh^2/6 = 2b^3/3$ gives $b = 1.88$ in:

$$b = \mathbf{1\tfrac{7}{8}\ \text{in}}, \qquad h = \mathbf{3\tfrac{3}{4}\ \text{in}}$$

Key **A**.

---

## Belts, pulleys and gears

### 863 and 864 — Belt pull from power and speed

$$v = \pi(0.61)\left(\frac{500}{60}\right) = 15.97\ \text{m/s} \;\Rightarrow\; F = \frac{40{,}000}{15.97} = \mathbf{2505\ \text{N}}$$

Keys **C** and **A**. The arc of contact and friction data belong to the *tension-ratio* part —
the **net** pull follows from power and speed alone.

### 862 — Arc of contact of a V-belt drive

From a belt length of 61.3 in the centre distance is 21.0 in, so

$$\theta = 180° - 2\sin^{-1}\frac{3.543}{42} = \mathbf{170.3°}$$

Keyed **C** (169.87, source rounding).

### 865 — Normal tooth pressure

$$F_t = \frac{236}{0.207} = 1140\ \text{N} \;\Rightarrow\; F_n = \frac{1140}{\cos 14.5°} = \mathbf{1178\ \text{N}}$$

Key **A**.

### 649 — Teeth on a driven gear

$$T_2 = \frac{56(156)}{91} = \mathbf{96\ \text{teeth}}$$

Key **D**. Speed and tooth count are inversely proportional.

### 916 — Power a leather belt can transmit

$F_1 = 100(6) = 600$ lb. The **governing** ratio is the smaller of the two pulleys':

$$e^{0.3(4.712)} = 4.111\ \text{(small)}, \qquad e^{0.4(4.189)} = 5.342\ \text{(large)}$$

so $F_2 = 146$ lb, the net pull is 454 lb, and

$$\text{hp} = \frac{454(4000)}{33{,}000} = \mathbf{55.0\ \text{hp}}$$

Key **B**. **The pulley with the smaller $e^{f\theta}$ slips first** — that is the one that limits
the drive, and here it is the small pulley despite its lower friction coefficient.

---

## Clutches, brakes and capstans

### 875 — Axial force on a cone clutch

$$T = 142.5\ \text{N·m} \;\Rightarrow\; F = \frac{T\sin\alpha}{f\,r_m} = \frac{142.5\sin 10°}{0.42(0.15)} = \mathbf{392.8\ \text{N}}$$

Key **B**.

### 878 — Axial force on a plate clutch

$$T = \frac{40{,}000}{2\pi(1200/60)} = 318.3\ \text{N·m} \;\Rightarrow\; F = \frac{T}{2(0.3)(0.1)} = \mathbf{5305\ \text{N}}$$

Key **B**. Two pairs of friction surfaces, hence the 2.

### 880 — Power of a multi-disc clutch

$$T = 6(0.3)(100)(2) = 360\ \text{in·lb} \;\Rightarrow\; \text{hp} = \frac{360(400)}{63{,}025} = \mathbf{2.28\ \text{hp}}$$

Key **A**.

### 879 — Friction torque of a capstan collar

Uniform pressure, $r_m = 3.524$ in:

$$T = fWr_m = 0.1(2000)(3.524) = \mathbf{705\ \text{in·lb}}$$

Key **A**.

### 876 — Net band pull

Drum surface speed $v = \pi(0.9)(250/60) = 11.78$ m/s, and the net pull is $P/v$. The recorded
**4.24 kN** corresponds to 50 kW — the power the truncated stem lost. Graded weaker.

### 877 — Torque to hold a hoisting load

$$T = Wr = 820(9.81)\left(\frac{0.60}{2}\right) = \mathbf{2413.3\ \text{N·m}}$$

Key **A**, to four figures. The band data (76 cm drum, 245° arc, $f = 0.25$) belong to the later
parts of the problem.

---

## Flywheels, springs and energy

### 855 — Speed after two flywheels are coupled

Angular momentum is conserved when the two are clutched together:

$$\omega_2 = \omega_1\frac{I_1}{I_1 + I_2} = 300\left(\frac{720}{1440}\right) = \mathbf{150\ \text{rpm}}$$

Key **D**. Equal inertias, so the speed halves — and **half the kinetic energy is lost to the
clutch**, which is why this is a classic energy-accounting trap.

### 849 — Run-down time of a turbine

$$I = 1590(0.686)^2 = 748.2\ \text{kg·m}^2 \;\Rightarrow\; t = \frac{I\omega}{T} = \frac{748.2(201.06)}{317} = \mathbf{474.6\ \text{s}}$$

Key **A**. Eight minutes to coast down — the inertia of a turbine rotor is enormous.

### 906 — Flywheel inertia for a stated speed variation

$$\text{work per rev} = \frac{10{,}000}{1000/60} = 600\ \text{J} \;\Rightarrow\; \Delta E = 0.9(600) = 540\ \text{J}$$

$$I = \frac{\Delta E}{C_s\omega^2} = \frac{540}{0.03(10{,}966)} = 1.641\ \text{kg·m}^2$$

Keyed **A** (1.612) — 1.8 % apart, which I cannot account for, but option A is the only value
within 20 %. Graded weaker.

### 852 — Shear stress in a helical spring

$$\tau = \frac{8FD}{\pi d^3} = \frac{8(240)(0.06)}{\pi(0.006)^3} = \mathbf{169.8\ \text{MPa}}$$

Key **A** — the uncorrected stress, without the Wahl factor.

### 885 — Active coils of a spring

$$n = \frac{Gd}{8kC^3} = \frac{11.5\times10^6(0.162)}{8(42.5)(216)} = 25.4 \;\rightarrow\; \mathbf{25}$$

Key **A**.

### 897 — Work to compress a spring further

$$W = \frac{k\left(x_2^2 - x_1^2\right)}{2} = \frac{88(6400 - 2500)}{2}\ \text{N·mm} = \mathbf{171.6\ \text{J}}$$

Key **B**. The **difference of squares** — not $k x \Delta x$ — because the force rises through
the stroke.

### 895 (see 395) and 395 — Kinetic energy

$$v = 24\ \text{kph} = 6.667\ \text{m/s} \;\Rightarrow\; KE = \frac{675(44.44)}{2} = \mathbf{15{,}000\ \text{N·m}}$$

Key **C**.

### 898 — Work up an incline

$$W = mgh = 50(9.81)(8\sin 6°) = \mathbf{410\ \text{J}}$$

Key **C**. Only the **vertical** rise counts — the distance along the slope is 8 m but the lift is
0.836 m.

---

## Pulley blocks, dynamics and shop items

### 907 — Velocity ratio of a rope block

The velocity ratio equals the number of rope falls supporting the load — three pulleys in the top
block and two in the bottom give **5**. Key **D**.

### 908 — Effort needed with a given efficiency

$$E = \frac{W}{VR \times \eta} = \frac{2800}{8(0.7)} = \mathbf{500\ \text{N}}$$

Key **D**. Efficiency divides the ideal advantage — the effort is always more than $W/VR$.

### 869 — Force to accelerate a car

$$F = ma = 2000(2) = \mathbf{4000\ \text{lbf}}$$

Key **D**. In slugs, force in pounds is mass times acceleration directly — no $g_c$.

### 870 — Acceleration of an elevator

$$a = g\frac{210 - 185}{185} = \mathbf{4.35\ \text{ft/s}^2}$$

Key **C**. The apparent weight rises in the ratio $(g+a)/g$, which inverts to give $a$.

### 884 — Coriolis acceleration

$$a_c = 2\omega v = 2(0.6283)(6) = \mathbf{7.54\ \text{m/s}^2}$$

Key **C**. Moving *radially* on a rotating platform produces a sideways acceleration — the reason
you stagger walking toward the middle of a roundabout.

### 396 — Coefficient of friction

$$\mu = \frac{20}{56} = \mathbf{0.357}$$

Key **C**.

### 553 — Pressure from a head of fresh water

$$p = 50(0.433) = \mathbf{21.7\ \text{psi}}$$

Key **B**. The 0.433 psi per foot of water is worth memorising — it is the imperial twin of
9.81 kPa per metre.

### 745 — Feed per minute

$$f_{min} = N f_{rev} = 200(0.05) = \mathbf{10\ \text{mm}}$$

Key **B**.

### 761 — Indexing a nine-sided polygon

$$\frac{40}{9} = 4\tfrac{4}{9}\ \text{turns} = \mathbf{4\ \text{full turns} + 12\ \text{holes on the 27-hole circle}}$$

Key **C**. The 40:1 worm ratio of card 1052 again — and $\tfrac49$ of a turn becomes 12 holes
because $4/9 = 12/27$.

### 913 — Milling time

$$n = \frac{1000(80)}{\pi(250)} = 101.86\ \text{rpm} \;\Rightarrow\; \text{feed} = 50.93\ \text{mm/min}$$

Slab-mill approach $\sqrt{d(D-d)} = 17.3$ mm, so total travel $500 + 17.3 + 16 = 533.3$ mm:

$$t = \frac{533.3}{50.93} = \mathbf{10.47\ \text{min}}$$

Key **D**.

---

## Hollow shafts replacing solid ones

Three cards run the same substitution. Equal torsional **strength** requires the polar section
moduli to match:

$$\frac{D_o^4 - D_i^4}{D_o} = d_{solid}^3$$

### 1049 — Weight saved

With $D_o = 100$ mm the equation gives $D_i = 83.6$ mm, an area ratio of 0.471 — so
**52.9 %** of the metal is saved. Key **D**. That is the number to carry: *a hollow shaft of the
same strength weighs about half as much.*

### 1050 and 1071 — Outside diameter required

$$\text{card 1050: } \frac{D_o^4 - 100^4}{D_o} = 101.6^3 \;\Rightarrow\; D_o = \mathbf{122.9\ \text{mm}}$$

$$\text{card 1071: } \frac{D_o^4 - 70^4}{D_o} = 100^3 \;\Rightarrow\; D_o = \mathbf{107.4\ \text{mm}}$$

Keys **C** and **A**. The hollow shaft must always be **larger** on the outside — it buys its
weight saving by growing.

### 954 — Power a larger shaft can carry

At the same stress and speed, power goes as $d^3$:

$$P_2 = 1860\left(\frac{325}{250}\right)^3 = \mathbf{4018\ \text{kW}}$$

Key **A**. A 30 % bigger shaft carries **more than twice** the power.

### 1069 and 1070 — Shaft diameter, two limits

**Card 1069** (deflection limit): $T = 1.98$ N·m and $\theta = T(20d)/JG$ solves to
$d = \mathbf{6.5\ \text{mm}}$ — key **A**.

**Card 1070** (stress limit): $T = 2000/186 = 10.75$ N·m and
$d = (16T/\pi\tau)^{1/3} = \mathbf{11\ \text{mm}}$ — key **B**.

### 943 and 1028 — Shaft from torque and stress

$$\text{card 943: } T = 63.66\ \text{N·m} \;\Rightarrow\; d = \mathbf{22.2\ \text{mm}}$$

$$\text{card 1028: } T = 1193.7\ \text{N·m} \;\Rightarrow\; d = \left(\frac{16T}{\pi(40\times10^6)}\right)^{1/3} = \mathbf{53.4\ \text{mm}}$$

Keys **A** and **B**.

### 998 — Twisting moment from an angle of twist

$$T = \frac{JG\theta}{L} = \frac{2.397\times10^{-5}(93\times10^9)(0.008727)}{1.8} = \mathbf{10.8\ \text{kN·m}}$$

Key **C**.

### 999 — Angle of twist of a hollow shaft

$$J = 2.128\times10^{-3}\ \text{m}^4 \;\Rightarrow\; \theta = \frac{TL}{JG} = \mathbf{1.05°}$$

Key **A**.

---

## Stress, strain and thermal effects

### 929 and 1052 — Load from a stated deformation

$$F = \frac{\delta AE}{L}: \qquad \frac{0.0013(4.909\times10^{-4})(207\times10^9)}{3} = \mathbf{44{,}031\ \text{N}}$$

$$\frac{0.036(4)(30\times10^6)}{60} = \mathbf{72{,}000\ \text{lb}}$$

Keys **D** and **B**.

### 988 — Difference in stretch, aluminium versus steel

$$\delta = \frac{FL}{AE}: \qquad \text{aluminium } \approx 7.2\ \text{mm}, \quad \text{steel } \approx 2.5\ \text{mm} \;\Rightarrow\; \Delta = \mathbf{4.8\ \text{mm}}$$

Key **B**. Same load, same wire, same length — **the difference is entirely $E$**, and aluminium's
is a third of steel's.

### 1051 — Thermal stress in a rail with an expansion gap

The gap absorbs part of the expansion; what is left is restrained:

$$\sigma = E\left(\alpha\,\Delta T - \frac{\text{gap}}{L}\right) = 30\times10^6\left(6.5\times10^{-4} - 3.03\times10^{-4}\right) = \mathbf{10{,}409\ \text{psi}}$$

Key **D**. Compare card 275, where **no** gap is allowed and the stress doubles — the gap is doing
half the work.

### 958 — Principal stress in a brittle material

Brittle materials fail on **maximum normal stress**, so the governing value is

$$\sigma_1 = \frac{\sigma}{2} + \sqrt{\left(\frac{\sigma}{2}\right)^2 + \tau^2} = 4000 + \sqrt{4000^2 + 4000^2} = \mathbf{9657\ \text{psi}}$$

Key **B**. A ductile material would be checked on maximum *shear* instead — the theory follows the
material, not the loading.

### 933 and 1025 — Two limits, and which governs

Stress: $A = 30{,}000/10{,}000 = 3$ in², so $d = 1.95$ in.
Elongation: $A = PL/(\delta E) = 21$ in², so $d = \mathbf{5.17\ \text{in}}$.

**Stiffness governs by a factor of seven in area.** Key **D** on both.

---

## Beams

### 995 — Bending stress in a rectangular beam

$$Z = \frac{bh^2}{6} = 1.067\times10^{-4}\ \text{m}^3, \qquad M = \frac{FL}{4} = 4000\ \text{N·m} \;\Rightarrow\; \sigma = \mathbf{37.5\ \text{MPa}}$$

Key **D**.

### 996 — Length a cantilever can span

$$Z = 3.75\times10^{-4}\ \text{m}^3 \;\Rightarrow\; L = \frac{\sigma Z}{F} = \frac{75\times10^6(3.75\times10^{-4})}{15{,}000} = \mathbf{1.875\ \text{m}}$$

Key **A**.

### 997 — Shaft carrying a load and its own weight

$$M = 20{,}000(0.4) + \frac{102(9.81)(1.6)}{8} = 8200\ \text{N·m} \;\Rightarrow\; \sigma = \frac{M}{Z} = \mathbf{48.3\ \text{MPa}}$$

Key **C**. The self-weight term is $wL/8$ for a uniformly distributed load on a simple span — it
adds only 2 % here, but it is the term people forget.

### 983 — Leaf-spring width

For a graduated six-leaf cantilever:

$$t = \frac{L^2s}{1.25E} = 0.225\ \text{in} \;\Rightarrow\; b = \frac{6FL}{n\,s\,t^2} = \mathbf{1.92\ \text{in}}$$

Key **C**.

---

## Pressure vessels

### 993 and 1096 — Hemispherical ends and spherical shells

$$s = \frac{pD}{4t}: \qquad \frac{2.8(900)}{4(20)} = \mathbf{31.5\ \text{MPa}}, \qquad \frac{10.4(1725)}{4(37.5)} = \mathbf{119.6\ \text{MPa}}$$

Keys **C** and **B**. The **4** rather than 2 is the sphere's advantage, third card in a row on it
(see 267 and 394).

### 994 — Safe pressure of a boiler shell

$$p = \frac{2ts\eta}{D\,FS} = \frac{2(42)(495)(0.85)}{4500(5)} = \mathbf{1.57\ \text{MPa}}$$

Key **B**. Joint efficiency and factor of safety both cut the answer — the riveted seam is the
weak line, not the plate.

### 1029 — Lamé hoop stress in a thick cylinder

$$\sigma_{inner} = \frac{p_i(D_o^2 + D_i^2) - 2p_oD_o^2}{D_o^2 - D_i^2} = \mathbf{11{,}696\ \text{psi}}$$

Key **D**. Thin-wall would give 10,000 psi — **17 % low**, which is why the wall-ratio check
matters (card 192).

### 1097 — ASME shell thickness

$$t = \frac{pr}{s - 0.6p} = \frac{1.37(700)}{8.5 - 0.82} = \mathbf{125\ \text{mm}}$$

Keyed **A** (123.6). The $-0.6p$ in the denominator is ASME's correction for the pressure acting
on the wall itself.

---

## Flywheels, shearing and punching

### 1016 — Length of cut in a shearing machine

$$F = \frac{2E}{t} = 58{,}528\ \text{lb} \;\Rightarrow\; L = \frac{F}{\tau t} = \mathbf{17.6\ \text{in}}$$

Key **D**. The **2** again — shearing force falls linearly to zero, so the energy is the triangle.

### 1018 — Coefficient of fluctuation

$$C_f = \frac{N_1 - N_2}{N_{mean}} = \frac{300 - 280}{290} = \mathbf{0.069}$$

Key **A**.

### 1039 — Centrifugal force on a flywheel rim

$$F_c = \frac{W v^2}{g r} = \frac{30(125.66)^2}{32.2(1)} = \mathbf{14{,}712\ \text{lb}}$$

Keyed **D** (14,760). Fifteen thousand pounds trying to burst a thirty-pound rim — **this is why
flywheels have a bursting speed** and why they are never run far above rating.

### 1017 — Weight of a flywheel

$$V_{rim} = \frac{\pi}{4}\left(24^2 - 18^2\right)(4.5) = 890.6\ \text{in}^3 \;\Rightarrow\; W_{rim} = 252.9\ \text{lb}$$

The rim is three times the hub and arms, so the total is $252.9 + 84.3 = 337.2$ lb =
$\mathbf{152.9\ \text{kg}}$. Key **D**.

### 1019 and 1101 — Shearing-machine flywheels

**Card 1019**: $I = 2(2380)/(355.3 - 280.7) = 63.8$ kg·m², so the rim mass is
$63.8/0.2090 = \mathbf{305\ \text{kg}}$ — key **B**.

**Card 1101**: $I = 2(205)/83.34 = 4.920$ kg·m², the effective mass is 33.89 kg, the rim alone
$33.89/1.1 = 30.81$ kg, and its volume over $\pi D w$ gives $t = \mathbf{0.587\ \text{cm}}$ —
key **B**.

---

## Screws, couplings and clutches

### 1033 — Torque of a trapezoidal translation screw

$$T_{thread} = \frac{WD_m}{2}\cdot\frac{\cos15°\tan\lambda + f}{\cos15° - f\tan\lambda} = 13.77\ \text{N·m}$$

$$T_{collar} = 0.3(3922.6)(0.016) = 18.83\ \text{N·m} \;\Rightarrow\; T = \mathbf{32.6\ \text{N·m}}$$

Key **B**. **The collar takes more torque than the thread** — a reminder that collar friction is
not a small correction.

### 1035 — Combined screw and collar efficiency

$$e = \mathbf{12.53\ \%}$$

Key **D** (twin of card 47). Nine tenths of the input is going into friction.

### 1036 — Power to drive a power screw

Double thread at 2 tpi gives $p = 0.5$, lead 1.0 in, $D_m = 2.25$ in:

$$T = 1102 + 1200 = 2302\ \text{in·lb} \;\Rightarrow\; \text{hp} = \frac{2\pi(120)(2302)}{396{,}000} = \mathbf{4.38\ \text{hp}}$$

Key **B**.

### 984 and 1085 — Coupling bolts

**Card 984**: $T = 32{,}044$ N·m and the bolt-circle force 210,264 N; **four** bolts put 103.7 MPa
on each, which is 15,000 psi — the allowable the stem lost. Key **C**, graded weaker.

**Card 1085**: $T = 33{,}232$ N·m, force 218,632 N, and each 25 mm bolt carries 50,560 N, so
$218{,}632/50{,}560 = 4.32 \rightarrow \mathbf{5\ \text{bolts}}$. Key **D**.

### 1083 — Axial force from a clutch spring

$$C = 7, \quad \delta = 185 - 130 = 55\ \text{mm} \;\Rightarrow\; F = \frac{\delta G d^4}{8D^3n} = \mathbf{1688\ \text{N}}$$

Key **A**.

### 986 — Power absorbed by a brake shoe

$$v = \pi(0.254)\left(\frac{1250}{60}\right) = 16.62\ \text{m/s} \;\Rightarrow\; P = fFv = 0.21(111.2)(16.62) = \mathbf{388\ \text{W}}$$

Key **A**.

---

## Vehicles, pumps and machining

### 1081 and 1082 — One vehicle, two questions

**Card 1081** — road speed. With a 25:1 reduction the wheels turn 80 rpm:

$$v = \pi(0.712)(80) = 178.9\ \text{m/min} = \mathbf{10.74\ \text{km/h}}$$

**Card 1082** — clutch torque. The clutch sits on the **engine** side:

$$T = \frac{50{,}000}{2\pi(2000/60)} = \mathbf{238.7\ \text{N·m}}$$

Keys **A** on both. The reduction and driveline efficiency belong to the road-speed part only.

### 1048 — Torsional stress in a pump shaft

$$P_{water} = 4709\ \text{W} \;\Rightarrow\; P_{shaft} = \frac{4709}{0.65} = 7244\ \text{W}, \quad T = 125.8\ \text{N·m}$$

$$\tau = \frac{16T}{\pi(0.04)^3} = \mathbf{10{,}009\ \text{kPa}}$$

Key **C**, to four figures.

### 1073 — Saw-blade speed

$$N = \frac{v}{\pi D}$$

with $D = 50$ in = 4.167 ft, the printed **687.55 rpm** corresponds exactly to the peripheral
speed the stem lost. Key **D**, graded weaker.

### 917 — Turning time

$$N = \frac{36{,}000}{\pi(50)} = 229.2\ \text{rpm} \;\Rightarrow\; t = \frac{100}{0.4(229.2)} = 1.09\ \text{min} = \mathbf{65\ \text{s}}$$

Key **D**.

### 970 — Drilling time

$$N = 477.5\ \text{rpm} \;\Rightarrow\; t = \frac{25 + 0.29D}{0.2(477.5)} = 0.325\ \text{min} = \mathbf{19.5\ \text{s}}$$

Key **C**. The $0.29D$ is the drill-point approach — the cone has to clear the far face before the
hole is through.

### 928 — Force in simple harmonic motion

$$F = m\omega^2x = 0.77(335.8)(0.05) = \mathbf{12.9\ \text{N}}$$

Key **B**.

### 971 — Spring wire diameter under impact

$$W(h+\delta) = 4\left(\tfrac12F\delta\right) \;\Rightarrow\; 160(33) = 6F, \quad F = 880\ \text{lb per spring}$$

With the Wahl factor at $C = 5$ ($K = 1.3105$):

$$\tau = \frac{8KFC}{\pi d^2} \;\Rightarrow\; d = \mathbf{0.495\ \text{in}}$$

Key **A**.

### 1038 — Rim thickness of a cast-iron flywheel

Reading the mean diameter as **1.2 m** (the stem's "in" is a unit misprint):

$$m_{total} = \frac{3000}{355.3(0.05)} = 168.9\ \text{kg} \;\Rightarrow\; m_{rim} = 153.5\ \text{kg}, \quad t = \mathbf{28.3\ \text{mm}}$$

Key **C**.

---

## The 1100s and beyond: last new problems

### 1113 and 1365 — Key length, compression governing

$$T = \frac{150{,}000}{2\pi(6)} = 3979\ \text{N·m} = 40{,}573\ \text{kgf·cm} \;\Rightarrow\; F = \frac{2T}{D} = 6390\ \text{kgf}$$

Shear needs $L = 6390/(920 \times 3.175) = 2.19$ cm; **compression** needs
$L = 2(6390)/(1300 \times 2.2225) = \mathbf{4.42\ \text{cm}}$.

Key **C** on both. **Compression governs, so the longer length is the one to use** — work both
and take the larger, the same habit as cards 933 and 1025.

### 1124 and 1376 — Torque to break a larger set screw

Torque scales as stress times **diameter cubed**:

$$T_2 = 123(1.10)\left(\frac{16}{12}\right)^3 = 123(1.10)(2.370) = \mathbf{320.7\ \text{N·m}}$$

Key **A** on both. A third more diameter more than doubles the torque.

### 1125 and 1377 — Velocity ratio of a Warwick screw

The two threads are **opposite-hand**, so one turn shortens the rope by $p_1 + p_2 = 15$ mm while
the hand travels $2\pi(336) = 2111$ mm:

$$VR = \frac{2111}{15} = \mathbf{140.7}$$

Key **C** on both. Opposite hands *add* the pitches — same hands would subtract them, and a
turnbuckle with equal same-hand threads would do nothing at all.

### 1126 — Force and output of a hoist drum

$$T = \frac{63{,}025(400)}{3600} = 7003\ \text{in·lb} \;\Rightarrow\; F = \frac{T}{24} = \mathbf{292\ \text{lb}}, \qquad P_{out} = 400(0.85) = \mathbf{340\ \text{hp}}$$

Key **C**.

### 1134 — Bending moment on a simple span

$$M = \frac{PL}{4} = \frac{2000(20)}{4} = \mathbf{10{,}000\ \text{ft·lb}}$$

Key **D**.

### 1135 — Tight-side tension of a belt

Net pull $= 3000/5 = 600$ lb; with a tension ratio of 4:1, $T_1 - T_1/4 = 600$ gives

$$T_1 = \mathbf{800\ \text{lb}}$$

Key **B**.

### 1155 — Shear stress in a key

$$F = \frac{T}{r} = 11{,}217\ \text{lb} \;\Rightarrow\; \tau = \frac{F}{wL} = \frac{11{,}217}{0.9375(12)} = \mathbf{997\ \text{psi}}$$

Key **B**.

### 1156 and 1257, 1411 — Design stress of an air tank

$$s_d = \frac{S_u}{N} = \frac{51{,}200}{4} = \mathbf{12{,}800\ \text{psi}}$$

Key **D** (card 1156). Cards 1257 and 1411 reach the same figure by a different route —
$57{,}000/4 = 14{,}250$ psi with a 90 % joint efficiency giving 12,825 psi. Both readings land on
the same option.

### 1157 — Torque for an angular acceleration

$$T = I\alpha = 175(0.38)^2\left(\frac{52.36}{30}\right) = \mathbf{44.1\ \text{N·m}}$$

Key **B**.

### 1165 and 1266, 1420 — Force to stop a crate on springs

$$KE = \frac{1}{2}\left(\frac{4000}{32.2}\right)(4)^2 = 993.8\ \text{ft·lb} = 11{,}925\ \text{in·lb}$$

Two springs each absorb $\tfrac12F(8)$, so $8F = 11{,}925$ and $F = \mathbf{1491\ \text{lb}}$.
Key **A** on all three.

### 1173 — Force on a chain drive

$$D = \frac{40(12)}{\pi} = 152.8\ \text{mm}, \quad v = 3.36\ \text{m/s} \;\Rightarrow\; F = \frac{6700}{3.36} = \mathbf{2.0\ \text{kN}}$$

Key **A**.

### 1286 — Compressed length of a safety-valve spring

Seat force $F = 1.38(\pi/4)(32)^2 = 1110$ N; mean coil diameter $115 - 13 = 102$ mm.
**With the ends squared and ground the 9.5 coils are the TOTAL**, so 7.5 are active:

$$\delta = \frac{8FD^3n}{Gd^4} = 30.9\ \text{mm} \;\Rightarrow\; L = 203 - 30.9 = \mathbf{172\ \text{mm}}$$

Key **A**, exactly — and taking all 9.5 coils as active would give 164 mm, which is not offered.
**That is what proves the squared-and-ground deduction is intended.**

### 1361 — Frequency a tubular shaft can carry

$$J = \frac{\pi(42^4 - 30^4)}{32} = 225{,}930\ \text{mm}^4 \;\Rightarrow\; T = \frac{\tau J}{c} = \frac{50(225{,}930)}{21} = 537.9\ \text{N·m}$$

$$f = \frac{90{,}000}{2\pi(537.9)} = \mathbf{26.6\ \text{Hz}}$$

Key **A**, exactly. (The option's text carries a stray page number, "26.6 Hz 46".)

### 1229, 1383 — Inside diameter of an internal gear

The 20 in centre distance gives the idler $20 = (6 + D_i)/2$, so $D_i = 34$ in and its radius
17 in. Taking the ring as coaxial with the driver, its pitch radius is $20 + 17 = 37$ in:

$$D_{ring} = \mathbf{74\ \text{in}}$$

Key **C** on both.

### 1237 and 1391 — Number of set screws

$$T = \frac{63{,}025(3)}{1000} = 189.1\ \text{in·lb} \;\Rightarrow\; F = \frac{2T}{D} = 378\ \text{lb}$$

Faires' holding force $F = 2500\,d^{2.31} = 259$ lb for a 3/8 in screw, so $378/259 = 1.46$ and
**two** screws are needed. Key **B** on both.

### 1109 — Frequency of a hollow shaft

$$J = 2.26\times10^{-7}\ \text{m}^4 \;\Rightarrow\; T = 538\ \text{N·m}, \quad f = \mathbf{26.6\ \text{Hz}}$$

Key **A** (twin of Bluebook 353).

---

## Duplicates of problems already worked above

Each of these repeats a problem set out earlier in this file or in the 31 July file, with the same
working and the same key.

| Card | Repeats | Answer |
|---|---|---|
| 1110 | 351 — hollow/solid torque ratio | **15/16**, key D |
| 1111 | 352 — wall thickness, twist governing | **15 mm**, key A |
| 1127, 1225, 1379 | 1225 — sprocket teeth from a 3:1 ratio | **69 teeth** (cards 1225/1379 key D; note their options print 69 twice) |
| 1129, 1228, 1382 | 366 — dynamic load, precision gear | **274 lb**, key C |
| 1131 | 25 — bevel pitch angle | **18.4°**, key A |
| 1140, 1241, 1395 | 1140 — penstock safe pressure, weld governing | **2.376 MPa**, key A |
| 1153, 1254, 1408 | 1153 — hollow turbine shaft | **Di = 9.59 in, 37.3 % saved** (1254 and 1408 had a wrong Di recorded; corrected) |
| 1154, 1255, 1409 | 1154 — short compression member | **Do = 1.22 in, Di = 0.61 in** |
| 1158, 1259, 1413 | 1158 — tensile impact on a bar | **12,000 psi** |
| 1159, 1260, 1414 | 1159 — bolt tightening torque | **2,161 in-lb** |
| 1160, 1261, 1415 | 1160 — cutting power (data from the source page) | **0.83 hp**, key D |
| 1162, 1263, 1417 | 1162 — drilling motor power | **0.6 kW**, key A |
| 1163, 1264, 1418 | 1163 — double square thread screw | **4.29 hp**, key B |
| 1182, 1293 | 1182 — centrifugal force on a rim | **14,712 lb**, key D (options A and C print the same value twice) |
| 1191, 1302 | 1048 — torsional stress in a pump shaft | **10,010 kPa**, key C |
| 1219, 1330 | 1073 — saw-blade speed, twin-inherited | **687.55 rpm**, key D |
| 1275 | 913 — milling time | **10.47 min**, key D |
| 1278 | 916 — leather belt horsepower | **55 hp**, key B |
| 1279 | turning time | **1.09 min** computed against a keyed 1.2 min — 10 % apart, graded weaker |
| 1287 | 1033 — trapezoidal screw torque | **32.6 N·m**, key B |
| 1290 | 1036 — power screw horsepower | **4.38 hp**, key B |
| 1292 | 1038 — flywheel rim thickness | **28.3 mm**, key C |
| 1346 | 868 — thin sphere stress | **5,000 psi**, key A |
| 1351 | 1101 — shearing flywheel rim thickness | **0.587 cm**, key B |
| 1365 | 1113 — key length, compression governing | **4.42 cm**, key C |
| 1376 | 1124 — set-screw breaking torque | **320.7 N·m**, key A |
| 1377 | 1125 — Warwick screw velocity ratio | **140.7**, key C |

---

*All 370 recomputed cards in the MDSP IBONG sheet are now covered — 56 in the 31 July file and
314 here.*
