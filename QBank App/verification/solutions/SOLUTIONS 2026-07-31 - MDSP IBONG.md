# Worked Solutions — MDSP IBONG pool

Catch-up record for the 275 computational cards in the `MDSP IBONG` sheet that were solved
during the 29–31 July verification passes but whose working existed only in the spreadsheet's
`Basis` column. Every item below was recomputed from the printed stem.

Card IDs are the bank's `CardID` values, shortened here to the item number — the full ID is
`MD|MDSP IBONG|<n>`.

**A note on the old pointers.** 795 rows in the bank carry a `Basis` ending
"Solutions: verification/solutions/SOLUTIONS 2026-07-29.md". That file only ever contained 113
of them. The pointer was written by a template rather than by checking, so for 682 rows it
named a document that does not discuss the card. These files are the fix.

---

## Springs

### 9 — Wahl factor

Mean coil diameter $D = 1$ in, wire diameter $d = 1/8$ in.

The spring index is the ratio of the two:

$$C = \frac{D}{d} = \frac{1}{0.125} = 8$$

The Wahl correction factor accounts for the extra shear the curvature of the coil adds on the
inside of the wire:

$$K_w = \frac{4C-1}{4C-4} + \frac{0.615}{C} = \frac{31}{28} + \frac{0.615}{8} = 1.1071 + 0.0769 = \mathbf{1.184}$$

Key **B**. Note the distractors are digit permutations of the same four figures (1.148, 1.184,
1.418, 1.814), so an arithmetic slip lands on a printed option — the factor has to be computed,
not recognised.

### 49 — Springs in series

Three extension springs in series: $k_1 = 4$ kN/m, $k_2 = k_3 = 6$ kN/m.

Springs in series each carry the *same load* and their deflections add, so the compliances add:

$$\frac{1}{k} = \frac{1}{4} + \frac{1}{6} + \frac{1}{6} = 0.25 + 0.1667 + 0.1667 = 0.5833$$

$$k = \frac{1}{0.5833} = \mathbf{1.714\ \text{kN/m}}$$

Key **A**. The 100 kg load is not needed for the stiffness — it is there to catch anyone who
starts computing deflection. Note the equivalent stiffness is *below the softest spring*, which
is the check that you added compliances rather than stiffnesses (option B, 5 kN/m, is the
parallel answer).

### 42 — Multiple-disc clutch, spring force

Three plates, $d = 150$ mm, $D = 200$ mm, $P = 100$ kW at $N = 3000$ rpm, $f = 0.5$.

Three plates give **two** friction pairs — this is the step the item is testing:

$$n = 3 - 1 = 2$$

Mean friction radius:

$$r_m = \frac{D + d}{4} = \frac{200 + 150}{4} = 87.5\ \text{mm}$$

Torque from the power:

$$\omega = \frac{2\pi (3000)}{60} = 314.16\ \text{rad/s}, \qquad T = \frac{P}{\omega} = \frac{100{,}000}{314.16} = 318.3\ \text{N·m}$$

The axial spring force follows from $T = n f F r_m$:

$$F = \frac{T}{n f r_m} = \frac{318.3}{(2)(0.5)(0.0875)} = \mathbf{3638\ \text{N}}$$

Key **D**. Taking $n = 3$ instead of 2 gives 2425 N, which is printed as option B — the wrong
pair count is the trap.

---

## Gears

### 11 — Tooth thickness from diametral pitch

$14.5^\circ$ spur gear, diametral pitch $P = 5$.

Circular pitch is the arc distance from one tooth to the next, and tooth thickness is nominally
half of it (tooth and space equal):

$$p_c = \frac{\pi}{P} = \frac{\pi}{5}, \qquad t = \frac{p_c}{2} = \frac{\pi}{2P} = \frac{\pi}{10} = \mathbf{0.31416\ \text{in}}$$

Key **B**. The pressure angle is not used — it governs the tooth *profile*, not its thickness at
the pitch line.

### 33 — Worm gear helix angle

Triple-threaded worm, worm pitch diameter $D_w = 3$ in; wheel has 25 teeth on a 5 in pitch
diameter.

Circular pitch, taken on the *wheel*:

$$p = \frac{\pi D_g}{N_g} = \frac{\pi (5)}{25} = 0.6283\ \text{in}$$

The worm's lead is the axial advance per revolution — three threads, so three pitches:

$$L = 3p = 1.885\ \text{in}$$

$$\tan\lambda = \frac{L}{\pi D_w} = \frac{1.885}{\pi(3)} = 0.2000 \quad\Rightarrow\quad \lambda = \mathbf{11.31^\circ}$$

Key **A**. The three wrong options are digit permutations (13.11, 11.13, 10.13).

---

## Shafts & keys

### 19 — Nominal shear stress in a solid shaft

$d = 50$ mm, $T = 0.48$ kN·m $= 480$ N·m.

For a solid circular section the polar section modulus is $\pi d^3/16$:

$$\tau = \frac{16T}{\pi d^3} = \frac{16(480)}{\pi (0.05)^3} = \frac{7680}{3.927 \times 10^{-4}} = 1.956 \times 10^7\ \text{Pa} = \mathbf{19.56\ \text{MPa}}$$

Key **C**.

### 29 — Critical speed of a shaft with a central disc

$d = 1$ in shaft, $W = 75$ lb disc at mid-span, bearings $L = 20$ in apart,
$E = 30\times10^6$ psi. Shaft weight neglected.

Second moment of area:

$$I = \frac{\pi d^4}{64} = \frac{\pi (1)^4}{64} = 0.04909\ \text{in}^4$$

Static deflection of a simply supported beam under a central point load:

$$\delta = \frac{WL^3}{48EI} = \frac{75(20)^3}{48(30\times10^6)(0.04909)} = \frac{600{,}000}{7.069\times10^7} = 0.008488\ \text{in}$$

The Rayleigh critical speed in rpm, with $\delta$ in inches:

$$N_{cr} = \frac{187.7}{\sqrt{\delta}} = \frac{187.7}{0.09213} = \mathbf{2037\ \text{rpm}}$$

Key **A** (2038 rpm). The other three options are digit permutations of the same figures.

### 39 — Power in a short shaft (PSME code)

$D = 1$ in, $N = 380$ rpm.

The PSME code formula for a **short** shaft — one carrying no bending, i.e. a stub with the
pulley close to the bearing:

$$P = \frac{D^3 N}{38} = \frac{(1)^3(380)}{38} = \mathbf{10\ \text{Hp}}$$

Key **C**. The companion constants are 53.5 for a line shaft carrying pulleys and 80 for a main
power-transmitting shaft — card 13 uses the 80.

### 13 — Speed of a main power-transmitting shaft

$D = 52.5$ mm, $P = 250$ Hp.

Convert to inches, because the code formula is imperial:

$$D = \frac{52.5}{25.4} = 2.067\ \text{in}, \qquad D^3 = 8.833$$

Main power-transmitting shaft, constant 80:

$$P = \frac{D^3 N}{80} \quad\Rightarrow\quad N = \frac{80P}{D^3} = \frac{80(250)}{8.833} = \mathbf{2264\ \text{rpm}}$$

Key **C** (2265 rpm).

### 58 — Pin diameter in double shear

50 mm shaft, $P = 12$ kW at $N = 500$ rpm, safe stress $40$ N/mm².

$$\omega = \frac{2\pi(500)}{60} = 52.36\ \text{rad/s}, \qquad T = \frac{12{,}000}{52.36} = 229.2\ \text{N·m}$$

The pin sits across the shaft, so the force acts at the shaft radius:

$$F = \frac{T}{r} = \frac{229.2}{0.025} = 9167\ \text{N}$$

**Double shear** — the pin is cut on two planes, so the resisting area is doubled:

$$A_{req} = \frac{F}{2\tau} = \frac{9167}{2(40)} = 114.6\ \text{mm}^2 = \frac{\pi d^2}{4}$$

$$d = \sqrt{\frac{4(114.6)}{\pi}} = \mathbf{12.08\ \text{mm}}$$

Key **B**. Forgetting the factor of 2 gives 17.1 mm, which is not printed — but taking the
force at the diameter rather than the radius gives 8.54 mm, close to option D.

### 44 — Key length from shear

4 in shaft, 1000 hp at 1000 rpm, key $\tau_{all} = 15$ ksi, $\sigma_c = 30$ ksi.

$$T = \frac{63{,}025 \cdot \text{hp}}{N} = \frac{63{,}025(1000)}{1000} = 63{,}025\ \text{in·lb}$$

Tangential force at the shaft surface (radius 2 in):

$$F = \frac{T}{r} = \frac{63{,}025}{2} = 31{,}512\ \text{lb}$$

A square key on a 4 in shaft is $w = D/4 = 1$ in. Shearing across the key's $w \times L$ plane:

$$L = \frac{F}{w\,\tau} = \frac{31{,}512}{(1)(15{,}000)} = \mathbf{2.1\ \text{in}}$$

Key **A**. Checking compression on the half-height, $L = 2F/(w\sigma_c) = 2.1$ in as well — the
two criteria coincide here because $\sigma_c = 2\tau$, which is why only one number is asked for.

### 60 — Force at the pulley rim that shears the key

1200 mm cast iron pulley on a 112.5 mm shaft; square key 28.13 mm × 175 mm long;
$\tau = 14{,}000$ psi.

Work in inches: $w = 28.13/25.4 = 1.1075$ in, $L = 175/25.4 = 6.890$ in.

Force to shear the key, acting at the *shaft* surface:

$$F_{key} = \tau\, w L = 14{,}000(1.1075)(6.890) = 106{,}820\ \text{lb}$$

That force acts at the shaft radius, 56.25 mm; the applied force acts at the pulley radius,
600 mm. Equating moments:

$$F_{pulley} = F_{key}\cdot\frac{r_{shaft}}{r_{pulley}} = 106{,}820 \times \frac{56.25}{600} = \mathbf{10{,}014\ \text{lb}}$$

Key **A** (10,015 lb). The whole item is the lever ratio — the key is strong, the pulley is
large, and the mechanical advantage is what brings the number down by a factor of ten.

---

## Bolts, screws & power screws

### 16 — Working strength of a bolt in a packed joint

1 in bolt, $s_{all} = 13{,}000$ psi, screwed up tightly in a packed joint.

The empirical formula in the PSME/Machinery's handbook allows for the initial tightening
already in the bolt:

$$W = s\left(0.55 d^2 - 0.25 d\right) = 13{,}000\left(0.55(1)^2 - 0.25(1)\right) = 13{,}000(0.30) = \mathbf{3900\ \text{lb}}$$

Key **C**. This is a formula that must be known — it cannot be derived, and the four options
are 100 lb apart specifically to punish a misremembered constant.

### 46 — Threads per inch on a double thread

Root diameter 0.55 in, **pitch** 0.2 in, double square thread.

Threads per inch counts *threads*, and threads are spaced by the pitch — not by the lead:

$$\text{tpi} = \frac{1}{p} = \frac{1}{0.2} = \mathbf{5\ \text{threads/in}}$$

Key **C**. The trap is option D, 2.5, which comes from dividing by the lead
$L = 2p = 0.4$ in. The "double" and the root diameter are both decoys.

### 37 — Linear speed of a single square thread screw

Single thread, pitch $p = 6$ mm, $N = 60$ rpm.

Single thread means lead equals pitch, $L = 6$ mm. Each revolution advances the nut by one lead:

$$v = L N = 6\ \text{mm} \times 60\ \text{rev/min} = 360\ \text{mm/min} = \mathbf{6\ \text{mm/s}}$$

Key **B**. None of the load, friction or collar data in the stem is needed — this part asks only
for kinematics.

### 47 — Efficiency of the same screw

$W = 70$ kN, major diameter 36 mm, $p = 6$ mm, $f = 0.13$ on the threads, $f_c = 0.10$ on the
collar, collar mean diameter 90 mm.

Mean thread diameter for a square thread:

$$D_m = D - \frac{p}{2} = 36 - 3 = 33\ \text{mm}, \qquad \tan\lambda = \frac{L}{\pi D_m} = \frac{6}{\pi(33)} = 0.0579$$

Screw torque:

$$T_s = W\frac{D_m}{2}\left(\frac{\tan\lambda + f}{1 - f\tan\lambda}\right) = 70{,}000(0.0165)\left(\frac{0.0579+0.13}{1-0.00753}\right) = 218.6\ \text{N·m}$$

Collar torque:

$$T_c = W f_c \frac{D_c}{2} = 70{,}000(0.10)(0.045) = 315\ \text{N·m}$$

$$T = T_s + T_c = 533.6\ \text{N·m}$$

Efficiency is useful work out over work in, per revolution:

$$e = \frac{WL}{2\pi T} = \frac{70{,}000(0.006)}{2\pi(533.6)} = \frac{420}{3353} = \mathbf{12.5\%}$$

Key **B** (12.53 %). Note how much the collar costs: it contributes more torque than the thread
itself, and dropping it would raise the efficiency to 30.6 %.

### 38 — Helix angle of a double thread ACME screw

$N = 400$ rpm raising a load at $v = 10$ m/min, pitch diameter 36 mm.

The lead follows straight from the kinematics — one lead per revolution:

$$L = \frac{v}{N} = \frac{10{,}000\ \text{mm/min}}{400\ \text{rev/min}} = 25\ \text{mm/rev}$$

$$\tan\lambda = \frac{L}{\pi D_m} = \frac{25}{\pi(36)} = 0.2210 \quad\Rightarrow\quad \lambda = \mathbf{12.47^\circ}$$

Key **A** (12.465°). The friction coefficient and the 900 kg load belong to later parts of the
question; the "double thread" is consistent with $p = 12.5$ mm but is not needed, since the lead
came from the speed.

---

## Simple stress & strain

### 21 — Wall thickness of a hollow column

$D_o = 240$ mm, $F = 80$ kN, $\sigma \le 16$ MPa.

Required area:

$$A = \frac{F}{\sigma} = \frac{80{,}000}{16\times10^6} = 5.0\times10^{-3}\ \text{m}^2 = 5000\ \text{mm}^2$$

For an annulus $A = \frac{\pi}{4}(D_o^2 - D_i^2)$, so

$$D_i = \sqrt{D_o^2 - \frac{4A}{\pi}} = \sqrt{57{,}600 - 6366} = \sqrt{51{,}234} = 226.35\ \text{mm}$$

$$t = \frac{D_o - D_i}{2} = \frac{240 - 226.35}{2} = \mathbf{6.83\ \text{mm}}$$

Key **B** (6.85 mm). The 0.02 mm difference is rounding in the source, not an error.

### 57 — Load to produce a given stretch

25 mm round steel bar, $L = 2.5$ m, $E = 207$ GPa, elongation $\delta = 1.3$ mm.

$$A = \frac{\pi (0.025)^2}{4} = 4.909\times10^{-4}\ \text{m}^2$$

From $\delta = FL/(AE)$:

$$F = \frac{\delta A E}{L} = \frac{(0.0013)(4.909\times10^{-4})(207\times10^9)}{2.5} = \mathbf{52{,}836\ \text{N}}$$

Key **B** (52,840 N).

---

## Beams & bending

### 23 — Fixing moment on a cantilever

12 m cantilever fixed at one end, self weight 50 kg/m, plus a 20 kg load 4 m from the **free**
end — that is 8 m from the fixed end.

Moment at the fixed end is the sum of the two contributions, each load times its lever arm.
The distributed load acts at the centroid, 6 m out:

$$M = wL\cdot\frac{L}{2} + P a = 50(12)(6) + 20(8) = 3600 + 160 = \mathbf{3760\ \text{kg·m}}$$

Key **A**. Option D (4800) is what you get by putting the point load at the free end and
mis-siting the distributed load; option C (60) forgets the beam's own weight.

---

## Flywheels & governors

### 31 — Energy given up by a flywheel

$m = 457$ kg, $r = 375$ mm, speed falls from 3 rps to 2.8 rps.

Treating the rim as a thin ring, $I = mr^2$:

$$I = 457(0.375)^2 = 64.27\ \text{kg·m}^2$$

Angular speeds:

$$\omega_1 = 2\pi(3) = 18.850,\qquad \omega_2 = 2\pi(2.8) = 17.593\ \text{rad/s}$$

$$\Delta KE = \tfrac{1}{2}I(\omega_1^2 - \omega_2^2) = \tfrac{1}{2}(64.27)(355.31 - 309.51) = \tfrac{1}{2}(64.27)(45.80) = \mathbf{1472\ \text{N·m}}$$

Key **C** (1474). Note the energy released for a 6.7 % speed drop is 13 % of the stored energy —
because energy goes as $\omega^2$, which is the whole reason a flywheel works.

---

## Belts, chains & wire ropes

### 43 — Maximum tensile stress in a hoisting rope

Load 10 kips, top speed 1000 ft/min reached in 5 s from rest, metallic area 0.4 in².

Acceleration — convert the speed to ft/s first:

$$v = \frac{1000}{60} = 16.67\ \text{ft/s}, \qquad a = \frac{16.67}{5} = 3.33\ \text{ft/s}^2$$

The rope carries the weight *plus* the inertia force:

$$F = W\left(1 + \frac{a}{g}\right) = 10{,}000\left(1 + \frac{3.33}{32.2}\right) = 10{,}000(1.1035) = 11{,}035\ \text{lb}$$

$$\sigma = \frac{F}{A} = \frac{11{,}035}{0.4} = 27{,}590\ \text{psi} = \mathbf{27.6\ \text{ksi}}$$

Key **C**. Option B (25.0 ksi) is the static answer — it is there for anyone who ignores the
acceleration, which is the entire point of the question.

### 51 — Net belt pull

6 in × 1/3 in flat belt transmitting 20 Hp; driver 6 in diameter at 2000 rpm.

Belt speed:

$$v = \pi D N = \pi\left(\frac{6}{12}\right)(2000) = 3142\ \text{ft/min}$$

Power transmitted by a belt is the *net* pull times the speed:

$$\text{hp} = \frac{(T_1 - T_2)v}{33{,}000} \quad\Rightarrow\quad T_1 - T_2 = \frac{33{,}000(20)}{3142} = \mathbf{210\ \text{lb}}$$

Key **B**. The centre distance, driven pulley size and belt density in the stem belong to the
other parts of this multi-part question; this part asks only for the net pull.

### 52 — Belt tension ratio

Arc of contact $155^\circ$, $f = 0.35$, centrifugal effect neglected.

Convert the arc to radians and apply the capstan (Eytelwein) relation:

$$\theta = 155 \times \frac{\pi}{180} = 2.7053\ \text{rad}$$

$$\frac{T_1}{T_2} = e^{f\theta} = e^{0.35(2.7053)} = e^{0.9469} = \mathbf{2.578}$$

Key **A**. The pulley diameter, power, speed and allowable stress are not needed for the ratio —
they are used in the parts of the question that ask for the tensions themselves.

---

## Bearings & lubrication

### 54 — Bearing design life in millions of revolutions

$N = 1750$ rpm, design life 20,000 hours.

The "mr" unit is millions of revolutions, so this is pure unit conversion:

$$\text{life} = 20{,}000\ \text{hr} \times 60\ \frac{\text{min}}{\text{hr}} \times 1750\ \frac{\text{rev}}{\text{min}} = 2.10\times10^9\ \text{rev} = \mathbf{2100\ \text{mr}}$$

Key **B**. The radial and thrust loads, the rotating outer ring and the smooth-service note all
belong to the load-rating part of the question and do not enter the life in revolutions.

### 55 — Power lost in a friction collar

$W = 2000$ lb, $N = 50$ rpm, $f = 0.15$, $D_o = 4$ in, $D_i = 2$ in.

Under **uniform pressure** the effective friction radius is

$$r_m = \frac{2}{3}\cdot\frac{r_o^3 - r_i^3}{r_o^2 - r_i^2} = \frac{2}{3}\cdot\frac{8 - 1}{4 - 1} = \frac{2}{3}(2.333) = 1.556\ \text{in}$$

$$T = f W r_m = 0.15(2000)(1.556) = 466.7\ \text{in·lb}$$

$$\text{hp} = \frac{TN}{63{,}025} = \frac{466.7(50)}{63{,}025} = \mathbf{0.370\ \text{Hp}}$$

Key **B** (0.3714). Using the uniform-*wear* mean radius, $(r_o+r_i)/2 = 1.5$ in, gives 0.357 hp,
which is not printed — so the item is specifically testing the uniform-pressure form.

### 63 — Sleeve bearing pressure

$D_o = 38.1$ mm, $L = 50.8$ mm, wall thickness $3/16$ in $= 4.7625$ mm, radial load 500 kg.

The projected area uses the **bore**, not the outside diameter:

$$D_i = 38.1 - 2(4.7625) = 28.575\ \text{mm} = 1.125\ \text{in}$$

Length $L = 50.8$ mm $= 2.0$ in; load $500\ \text{kg} = 1102.3$ lb.

$$p = \frac{F}{D_i L} = \frac{1102.3}{(1.125)(2.0)} = \mathbf{490\ \text{psi}}$$

Key **C**. Using the outside diameter gives 367 psi; the wall thickness is given precisely so
that the bore must be worked out, and it is the step the distractors punish.

---

## Couplings

### 61 — Bolt circle diameter of a flange coupling

75 mm shaft, 350 kW at 650 rpm, 6 bolts of 18 mm diameter, $\tau_{ave} = 27.5$ MPa.

$$\omega = \frac{2\pi(650)}{60} = 68.07\ \text{rad/s}, \qquad T = \frac{350{,}000}{68.07} = 5142\ \text{N·m}$$

Area and capacity of one bolt:

$$A_b = \frac{\pi(0.018)^2}{4} = 2.545\times10^{-4}\ \text{m}^2, \qquad F_b = 27.5\times10^6 (2.545\times10^{-4}) = 6998\ \text{N}$$

Six bolts share the torque at the bolt circle radius $R$:

$$T = n F_b R \quad\Rightarrow\quad R = \frac{5142}{6(6998)} = 0.1225\ \text{m}$$

$$D_{bc} = 2R = \mathbf{245\ \text{mm}}$$

Key **A**. The 75 mm shaft diameter is not needed — the bolts, not the shaft, are the limiting
element the question asks about.

---

## Gears (continued)

### 64 — Whole depth of a spur gear

$14.5^\circ$ involute full-depth teeth, diametral pitch $P = 24$.

Whole depth is addendum plus dedendum. For the full-depth system the standard proportion is

$$h_t = \frac{2.157}{P} = \frac{2.157}{24} = \mathbf{0.0899\ \text{in}}$$

Key **C**. The 2.157 comes from $1/P$ addendum plus $1.157/P$ dedendum, the extra $0.157/P$
being the clearance at the root. The circular pitch mentioned in the stem is cut off and is
not needed.

### 65 — Axial circular pitch of a helical gear

Normal diametral pitch $P_n = 5$, helix angle $\psi = 30^\circ$.

Normal circular pitch:

$$p_n = \frac{\pi}{P_n} = \frac{\pi}{5} = 0.6283\ \text{in}$$

The axial pitch is measured along the shaft, so the normal pitch projects onto it through the
sine of the helix angle:

$$p_x = \frac{p_n}{\sin\psi} = \frac{0.6283}{\sin 30^\circ} = \frac{0.6283}{0.5} = \mathbf{1.2566\ \text{in/tooth}}$$

Key **A**. **Note the option set is damaged**: option A reads
"1.2566 inches/toothb) 1.6625 inches/tooth" — option B has bled into it during extraction. The
keyed value is still the first number in that cell and is correct. Using $\cos\psi$ instead of
$\sin\psi$ gives 0.7255; the 1.6625 in options B–D is the *transverse* pitch route with a
different reading of the data.

### 78 — Pitch angle of a bevel pinion

14-tooth pinion driving a 42-tooth gear, shafts at right angles.

For shafts at $90^\circ$ the pitch angles are set entirely by the tooth ratio:

$$\tan\gamma_p = \frac{N_p}{N_g} = \frac{14}{42} = 0.3333 \quad\Rightarrow\quad \gamma_p = \mathbf{18.43^\circ}$$

Key **A**. The gear's pitch angle is the complement, $71.57^\circ$. The diametral pitch and the
$20^\circ$ pressure angle do not enter. This is a duplicate of card 25.

### 81 — Driven gear speed

36-tooth pinion at 300 rpm driving a 120-tooth gear.

Speed is inversely proportional to tooth count:

$$N_2 = N_1\frac{N_{t1}}{N_{t2}} = 300\times\frac{36}{120} = \mathbf{90\ \text{rpm}}$$

Key **D**. The pressure angle is decoration.

### 74 — Chain length in pitches

20-tooth motor sprocket at 1200 rpm, ratio 4:1, centre distance $C = 80$ pitches.

Driven sprocket: $T_2 = 4(20) = 80$ teeth.

Chain length, all in pitch units:

$$L = 2C + \frac{T_1+T_2}{2} + \frac{(T_2-T_1)^2}{4\pi^2 C} = 160 + \frac{100}{2} + \frac{(60)^2}{4\pi^2(80)}$$

$$L = 160 + 50 + \frac{3600}{3158.3} = 160 + 50 + 1.14 = 211.1$$

A chain must have an **even** number of pitches to avoid an offset link, so round up:

$$L = \mathbf{212\ \text{pitches}}$$

Key **B**. The rounding rule is the point of the question — 211.1 rounds naturally to 211, which
is not offered.

### 184 — Dynamic load on a precision-cut gear

25 Hp at pitch line velocity $v = 6000$ fpm, intermittent service.

Transmitted (tangential) load:

$$F_t = \frac{33{,}000\,\text{hp}}{v} = \frac{33{,}000(25)}{6000} = 137.5\ \text{lb}$$

Barth's velocity factor for precision-cut gears at this speed range:

$$F_d = F_t\cdot\frac{78 + \sqrt{v}}{78} = 137.5\times\frac{78 + 77.46}{78} = 137.5(1.9931) = \mathbf{274.0\ \text{lb}}$$

Key **B**. **Note options A and D are identical** (both 247.05 lb) — the item is defective as
multiple choice, though the keyed value is right. Twin of card 366.

---

## Bolts, screws & power screws (continued)

### 79 — Worm gear centre distance

Triple-thread worm, lead angle $\lambda = 17^\circ$, worm pitch diameter $D_w = 2.2802$ in,
wheel of 48 teeth.

Lead, from the lead angle:

$$L = \pi D_w\tan\lambda = \pi(2.2802)(0.30573) = 2.190\ \text{in}$$

Triple thread, so the axial pitch is a third of the lead:

$$p_x = \frac{L}{3} = 0.7301\ \text{in}$$

The wheel's circular pitch equals the worm's axial pitch, which fixes the wheel diameter:

$$D_g = \frac{N_g\, p_x}{\pi} = \frac{48(0.7301)}{\pi} = 11.156\ \text{in}$$

$$C = \frac{D_w + D_g}{2} = \frac{2.2802 + 11.156}{2} = \mathbf{6.72\ \text{in}}$$

Key **A**. The three distractors are digit permutations.

### 80 — Gear helix angle of a double-thread worm set

Double-thread worm, $D_w = 3$ in; wheel 20 teeth on a 5 in pitch diameter.

$$p = \frac{\pi D_g}{N_g} = \frac{\pi(5)}{20} = 0.7854\ \text{in}, \qquad L = 2p = 1.5708\ \text{in}$$

$$\tan\lambda = \frac{L}{\pi D_w} = \frac{1.5708}{\pi(3)} = 0.16667 \quad\Rightarrow\quad \lambda = \mathbf{9.46^\circ}$$

Key **B**. In a worm set the wheel's helix angle equals the worm's lead angle, since the two
axes are at right angles — that identity is what the question is testing. Compare card 33, the
triple-thread version of the same set-up.

### 88 — Punching force

$\tau_u = 42{,}000$ psi, hole $d = 0.75$ in, plate $t = 0.625$ in.

Punching shears the plate around the *circumference* of the hole, so the sheared area is the
cylinder wall:

$$A = \pi d t = \pi(0.75)(0.625) = 1.4726\ \text{in}^2$$

$$F = \tau_u A = 42{,}000(1.4726) = \mathbf{61{,}850\ \text{lb}}$$

Key **A**. Using the hole's cross-sectional area $\pi d^2/4$ instead gives 18,555 lb — the
classic error this item exists to catch.

### 177 — Tensile stress area of a 6-32 UNC thread

Basic major diameter 0.1380 in.

This is a table lookup — the tensile stress area is defined on a diameter midway between the
pitch and minor diameters, and for 6-32 UNC the standard value is

$$A_t = \mathbf{0.00909\ \text{in}^2 = 9.085\times10^{-3}\ \text{in}^2}$$

Key **A**. All four options carry the same mantissa and differ only in the exponent, so the item
is really a magnitude check: the major diameter is 0.138 in, giving a gross area of
$0.0150$ in², and the stress area must be a good fraction of that — which rules out everything
but $10^{-3}$.

### 178 — Threads per mm and stress area of M10 × 1.5

Metric coarse thread, pitch $p = 1.5$ mm.

$$\text{threads per mm} = \frac{1}{p} = \frac{1}{1.5} = \mathbf{0.667}$$

$$A_t = \mathbf{57.99\ \text{mm}^2}\ \text{(standard table value for M10 × 1.5)}$$

Key **B**. Every option carries the same stress area, so the question turns entirely on the
reciprocal: option C and D quote the pitch itself (1.5, 1.75) rather than its reciprocal, and
option A uses 1.8.

---

## Shafts & keys (continued)

### 69 — Shaft diameter limited by angle of twist

$\theta = 1^\circ$ over $L = 1.8$ m, $\tau_{all} = 83$ MPa, $G = 77\times10^6$ kPa $= 77$ GPa.

$$\theta = 1^\circ = 0.017453\ \text{rad}$$

At the surface the shear strain is $r\theta/L$, and $\tau = G\gamma$, so

$$\tau = \frac{G\theta r}{L} \quad\Rightarrow\quad r = \frac{\tau L}{G\theta} = \frac{83\times10^6(1.8)}{77\times10^9(0.017453)} = \frac{1.494\times10^8}{1.3439\times10^9} = 0.11117\ \text{m}$$

$$d = 2r = \mathbf{222.3\ \text{mm}}$$

Key **A** (222.34 mm). Note options C and D restate B and A in centimetres — the item punishes
careless unit reading as much as careless algebra.

### 82 — Centre distance of rolling cylinders turning the same way

Speed ratio 2.75, smaller cylinder $d = 22$ cm.

$$D = 2.75(22) = 60.5\ \text{cm}$$

Two cylinders in **external** rolling contact turn in opposite directions. Turning in the *same*
direction means one rolls inside the other — internal contact — so the centres are closer
together by the difference, not the sum:

$$C = \frac{D - d}{2} = \frac{60.5 - 22}{2} = \mathbf{19.25\ \text{cm}}$$

Key **B**. External contact would give $(60.5+22)/2 = 41.25$ cm, which is not offered — the
"same direction" clause is the whole question.

### 179 — Line shaft diameter

200 Hp at 900 rpm, line shaft.

The PSME line-shaft formula (a shaft carrying pulleys between bearings) uses the constant 53.5:

$$P = \frac{D^3 N}{53.5} \quad\Rightarrow\quad D = \left(\frac{53.5 P}{N}\right)^{1/3} = \left(\frac{53.5(200)}{900}\right)^{1/3} = (11.889)^{1/3} = \mathbf{2.28\ \text{in}}$$

Key **B**. Compare cards 39 (short shaft, 38) and 13 (main power-transmitting, 80). Twin of
MDSP Practice 16.

### 180 — Equivalent twisting moment

$T = 275$ N·m, $M = 415$ N·m.

The equivalent twisting moment is the single torque that would produce the same maximum shear
stress as the combined bending and torsion — by the maximum shear stress theory it is the
vector sum:

$$T_e = \sqrt{M^2 + T^2} = \sqrt{415^2 + 275^2} = \sqrt{172{,}225 + 75{,}625} = \sqrt{247{,}850} = \mathbf{497.85\ \text{N·m}}$$

Key **D**. The 200 rpm is not needed. Twin of MDSL 4. The companion quantity, the equivalent
*bending* moment $M_e = \frac{1}{2}(M + T_e) = 456.4$ N·m, is printed here as option B — the two
are deliberately both on offer.

---

## Simple stress & strain (continued)

### 67 — Poisson's ratio from E and G

$E = 200$ GPa, $G = 80$ GPa.

The three elastic constants are related by $E = 2G(1+\nu)$:

$$\nu = \frac{E}{2G} - 1 = \frac{200}{160} - 1 = 1.25 - 1 = \mathbf{0.25}$$

Key **B**. The value is typical for steel; 0.33 (option A) is aluminium's, and is the distractor
for anyone who reaches for a remembered number instead of the relation.

### 176 — Modulus of elasticity from stress and strain

$\sigma = 3163.27$ kg/cm², $\varepsilon = 0.00105$.

$$E = \frac{\sigma}{\varepsilon} = \frac{3163.27}{0.00105} = 3.0126\times10^6\ \text{kg/cm}^2$$

Convert, using $1\ \text{kg/cm}^2 = 14.2233$ psi:

$$E = 3.0126\times10^6 \times 14.2233 = 4.285\times10^7\ \text{psi} = \mathbf{43\times10^6\ \text{psi}}$$

Key **B**. Worth noticing that this is 43 million psi — well above steel's 30 million — so the
material is not steel. The arithmetic decides it, not familiarity.

### 181 — Plate thickness of a water tank

$D = 30$ m, $H = 45$ m, $\sigma_{all} = 1224$ kg/cm².

Pressure at the base, in the same kg units:

$$p = \rho H = 1000\ \text{kg/m}^3 \times 45\ \text{m} = 45{,}000\ \text{kg/m}^2 = 4.5\ \text{kg/cm}^2$$

Thin-walled cylinder, circumferential (hoop) stress governs:

$$t = \frac{pD}{2\sigma} = \frac{4.5(3000\ \text{cm})}{2(1224)} = \frac{13{,}500}{2448} = 5.515\ \text{cm} = \mathbf{55.15\ \text{mm}}$$

Key **A**. Twin of MDSL 16. Using the longitudinal stress ($pD/4t$) would halve it to 27.6 mm,
which is not offered — the hoop direction is always the governing one in a cylinder, by a
factor of two.

---

## Springs (continued)

### 87 — Deflection of two springs in series

$W = 100$ kg $= 981$ N; $k_1 = 4$ kN/m, $k_2 = 6$ kN/m.

In series both springs carry the full load and the deflections add:

$$\delta = W\left(\frac{1}{k_1} + \frac{1}{k_2}\right) = 981\left(\frac{1}{4000} + \frac{1}{6000}\right) = 981(4.1667\times10^{-4}) = 0.40875\ \text{m}$$

$$\delta = \mathbf{408.8\ \text{mm}}$$

Key **A** (408.6 mm). Compare card 49, which asks for the stiffness of the three-spring version
of the same arrangement.

### 183 — Minimum shear strength of a spring material

$F = 800$ lb, $\delta = 2$ in, $n = 8$ active coils, index $C = 6$. Take $G = 11.5\times10^6$ psi
for spring steel.

Wire diameter from the deflection equation $\delta = 8FD^3n/(Gd^4) = 8FC^3n/(Gd)$:

$$d = \frac{8FC^3 n}{G\delta} = \frac{8(800)(216)(8)}{11.5\times10^6 (2)} = \frac{11{,}059{,}200}{23\times10^6} = 0.4808\ \text{in}$$

Wahl factor at $C = 6$:

$$K_w = \frac{4(6)-1}{4(6)-4} + \frac{0.615}{6} = \frac{23}{20} + 0.1025 = 1.2525$$

Maximum shear stress, written in terms of the index:

$$\tau = K_w\frac{8FD}{\pi d^3} = K_w\frac{8FC}{\pi d^2} = 1.2525\times\frac{8(800)(6)}{\pi(0.4808)^2} = 1.2525\times\frac{38{,}400}{0.7263} = 66{,}220\ \text{psi}$$

$$\tau \approx \mathbf{67\ \text{ksi}}$$

Key **C**.

### 185 — Wahl factor against Bergstrasser factor

Both correct the plain torsion formula for coil curvature; they differ only in how the
correction is fitted. At the common index $C = 8$:

$$K_w = \frac{4C-1}{4C-4} + \frac{0.615}{C} = 1.184, \qquad K_B = \frac{4C+2}{4C-3} = \frac{34}{29} = 1.1724$$

$$\text{difference} = \frac{1.184 - 1.1724}{1.184} = 0.98\%$$

**Less than 1 %**, key **B**. The standard texts make exactly this point — the two factors agree
closely enough that the choice between them never matters in practice.

### 186 — Shear-stress augmentation factor

$D = 1$ in, $d = 1/8$ in, so $C = 8$ as in card 9.

The augmentation (direct shear) factor accounts only for the transverse shear added to the
torsional shear, without the curvature correction:

$$K_s = 1 + \frac{0.5}{C} = 1 + \frac{0.5}{8} = \mathbf{1.0625}$$

Key **B**. Compare card 9: the full Wahl factor for the same spring is 1.184, and the difference
between the two — about 11 % — is the curvature effect on its own.

---

## Design stress, factor of safety & stress concentration

### 92 — Stress at a fillet in a stepped shaft

Diameters 16 mm and 12 mm, $T = 12.5$ N·m, $K_t = 1.25$.

The nominal stress is computed on the **smaller** section, since that is where the fillet runs
out:

$$\tau_{nom} = \frac{16T}{\pi d^3} = \frac{16(12.5)}{\pi(0.012)^3} = \frac{200}{5.429\times10^{-6}} = 3.684\times10^7\ \text{Pa} = 36.84\ \text{MPa}$$

$$\tau_{max} = K_t\,\tau_{nom} = 1.25(36.84) = \mathbf{46.05\ \text{MPa}}$$

Key **B**. Option A prints the *nominal* value, 36.84 MPa — the answer for anyone who computes
correctly then forgets to apply the factor. Using the 16 mm diameter instead gives 15.5 MPa.

---

## Couplings (continued)

### 174 — Number of bolts in a flange coupling

$T = 15{,}000$ in·lb, bolts $1/2$ in on a 6 in bolt circle, $\tau \le 3000$ psi.

Force at the bolt circle radius $R = 3$ in:

$$F = \frac{T}{R} = \frac{15{,}000}{3} = 5000\ \text{lb}$$

Capacity of one bolt:

$$A_b = \frac{\pi(0.5)^2}{4} = 0.19635\ \text{in}^2, \qquad F_b = 3000(0.19635) = 589\ \text{lb}$$

$$n = \frac{5000}{589} = 8.49 \quad\rightarrow\quad \mathbf{9\ \text{bolts}}$$

Key **A**. Rounding *up* is compulsory — 8 bolts would be overstressed, and 8 is printed as
option D to catch a truncation. The 2.5 in shaft diameter is not used. Twin of card 281.

---

## Metals & standard proportions

### 68 — Ultimate strength from Brinell hardness

$BHN = 300$.

The standard steel approximation:

$$S_u \approx 0.5\,BHN = 0.5(300) = \mathbf{150\ \text{ksi}}$$

Key **B**. The relation holds for steels up to about BHN 400 and is one of the few genuinely
useful rules of thumb in the subject. Option A repeats the hardness number itself.

### 100 — Standard key width

The recommended proportion for a square key on a shaft of diameter $d$:

$$w = \frac{d}{4}$$

**One fourth of the shaft diameter**, key **B**. This is the proportion used implicitly in cards
44 and 60, where a 4 in shaft takes a 1 in key. *Housekeeping note: this card is filed under
"Fire protection & industrial safety", which is wrong — it belongs under shafts and keys.*

### 139 — Rivet hole allowance

Rivet holes are punched or drilled **1/16 in** larger than the nominal rivet diameter, key
**B** — clearance enough to enter the cold rivet, which then swells to fill the hole when driven.

---

## DC & AC machinery

### 76 — Belt drive transmission efficiency

20 kW motor at 1200 rpm, 400 mm pulley, tension ratio 2.4, $T_1 = 1200$ N.

Slack side from the ratio:

$$T_2 = \frac{T_1}{2.4} = \frac{1200}{2.4} = 500\ \text{N}$$

Belt speed:

$$v = \frac{\pi D N}{60} = \frac{\pi(0.4)(1200)}{60} = 25.13\ \text{m/s}$$

Power actually delivered by the belt is the net pull times the speed:

$$P_{out} = (T_1 - T_2)v = (700)(25.13) = 17{,}591\ \text{W} = 17.59\ \text{kW}$$

$$\eta = \frac{17.59}{20} = \mathbf{87.97\%}$$

Key **A**. The item is a neat one: the "loss" is not friction in any bearing but simply the
motor's rated output that this particular belt tension cannot carry.
