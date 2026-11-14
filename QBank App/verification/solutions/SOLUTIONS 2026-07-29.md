# Worked Solutions — Verification Session 2026-07-29

Every item below was independently recomputed this session; the card's `Basis` column points here. Card IDs are the bank's `CardID` values. Arithmetic was re-verified numerically (script pass, tolerance 1%). Where the computed value and the keyed option differ only by rounding, the keyed option is noted.

---

## Part I — Cross-source conflict batch (MD / PIPE)

### `MD|MDSL Problems|23` and `MD|MDSP IBONG|72` — Crossed belt cut to open belt

Two shafts, $C = 3.6$ m centre distance, pulleys $D_1 = 1.2$ m and $D_2 = 0.91$ m.

Approximate belt lengths:

$$L_{open} = 2C + \frac{\pi}{2}(D_1 + D_2) + \frac{(D_1 - D_2)^2}{4C}, \qquad L_{cross} = 2C + \frac{\pi}{2}(D_1 + D_2) + \frac{(D_1 + D_2)^2}{4C}$$

The piece to cut off is the difference:

$$\Delta L = \frac{(D_1+D_2)^2 - (D_1-D_2)^2}{4C} = \frac{4D_1 D_2}{4C} = \frac{D_1 D_2}{C} = \frac{(1.2)(0.91)}{3.6} = 0.3033\ \text{m} = \mathbf{303.3\ mm}$$

IBONG keys the exact value (A, 303.3 mm); MDSL keys the rounded option (A, 300 mm). Same fact, both correct.

### `MD|MDSL Problems|31`, `MD|MDSP IBONG|48`, `MD|MDSP Practice|25` — Cone clutch, uniform pressure

$D = 250$ mm, $d = 200$ mm, conical face $b = 125$ mm, $N = 870$ rpm, $f = 0.30$, $p = 70$ kPa.

$$\sin\alpha = \frac{R - r}{b} = \frac{125 - 100}{125} = 0.2$$

Axial force (uniform pressure): $W = p\,\pi(R^2 - r^2) = 70{,}000 \cdot \pi(0.125^2 - 0.100^2) = 1237\ \text{N}$

$$T = \frac{2}{3}\,\frac{fW}{\sin\alpha}\cdot\frac{R^3 - r^3}{R^2 - r^2} = \frac{2}{3}\cdot\frac{0.3 \times 1237}{0.2}\cdot\frac{0.125^3 - 0.100^3}{0.125^2 - 0.100^2} = 209.6\ \text{N·m}$$

$$P = T\omega = 209.6 \cdot \frac{2\pi \cdot 870}{60} = 19.1\ \text{kW} = 25.6\ \text{hp}$$

The three copies key 19.2 kW, 19.2 kW and 25.74 Hp — one answer in two units, not a conflict.

### `MD|MDSL Problems|34`, `MD|MDSP IBONG|187` — Flywheel rim weight

$D_m = 4$ ft, $\Delta KE = 2250$ ft·lb, $N = 300$ rpm, $C_f = 0.05$, arms + hub $= 10\%$ of rim weight.

$$v_m = \frac{\pi D N}{60} = \frac{\pi (4)(300)}{60} = 62.83\ \text{ft/s}$$

$$\Delta KE = \frac{W}{g}\,v_m^2\,C_f \;\Rightarrow\; W = \frac{2250 \times 32.2}{0.05 \times 62.83^2} = 367\ \text{lb (total effective)}$$

$$W_{rim} = \frac{367}{1.10} = \mathbf{333.7\ lb}$$

Keys 334 lb (rounded) and 333.7 lb agree.

### `PIPE|PIPE Bank 1-2399|275` (and twins 2403 / 3170 / IBONG 945) — Rankine cycle, lowering condenser pressure

Fixed turbine inlet 4 MPa / 400 °C: $h_3 = 3213.6$ kJ/kg, $s_3 = 6.7690$ kJ/kg·K.

At $P_c = 50$ kPa: $x = \dfrac{6.7690 - 1.0910}{6.5029} = 0.873$, $h_4 = 340.49 + 0.873(2305.4) = 2353.6$; $q_{out} = h_4 - h_f = 2013.1$ kJ/kg.

At $P_c = 10$ kPa: $x = \dfrac{6.7690 - 0.6493}{7.5009} = 0.816$, $h_4 = 191.83 + 0.816(2392.8) = 2144.1$; $q_{out} = 1952.3$ kJ/kg.

Lowering condenser pressure **decreases** the heat rejected (2013 → 1952 kJ/kg). Key B. The listahan copy's printed key D ("none of these") was superseded on this computation.

### `PIPE|IBONG PIPE|412`, `PIPE|More Practice Solving|198` — Compressor work input

$h_1 = 35$, $h_2 = 70$ Btu/lb, $\dot m = 3$ lb/s, $Q_{loss} = 466.62$ Btu/min.

$$W_{in} = \dot m (h_2 - h_1) + Q_{loss} = 3(70-35) + \frac{466.62}{60} = 105 + 7.78 = 112.78\ \tfrac{\text{Btu}}{\text{s}} = \mathbf{159.6\ hp} \approx 119\ \text{kW}$$

Key C (159.59 HP) and the open card's 112.8 Btu/s are the same answer in different units.

### `PIPE|IBONG PIPE|747` — Superheated steam at 6 bar g

$T_{sat}$ at 7 bar abs $= 165.0$ °C. Superheated steam at that pressure must therefore have $T > 165$ °C. Key D.

---

## Part II — MATH batch (76 items recomputed)

### Units, mechanics, physics

**`MATH|MATH|2`** — $1\ \text{rad} = \dfrac{180°}{\pi} = 57.30°$. **B**

**`MATH|MATH|3`** — $6400$ mils $= 360°$, so $4800\ \text{mils} = \dfrac{4800}{6400}(360°) = 270°$. **D**

**`MATH|MATH|4`** — $\gamma = \rho g = 0.003 \cdot 32.174 = 0.0965\ \text{lbf/ft}^3 = 0.0965 \times 157.09 = 15.2\ \text{N/m}^3$. **A**

**`MATH|MATH|5`** — $SG = \dfrac{58.5}{62.43} = 0.9371$, so $v = \dfrac{1}{0.9371\ \text{g/cm}^3} = 1.067\ \text{cm}^3/\text{g}$. **A**

**`MATH|MATH|20`** — $W = F\cos\theta \cdot d = 200\cos 28° \times 2 = 353.2\ \text{ft·lb} \times 1.3558 = 479\ \text{J} \approx 480$ J. **A**

**`MATH|MATH|22`** — $v = at = 6 \times 4 = 24$ m/s. **C**

**`MATH|MATH|23`** — from rest at $a = 3\ \text{ft/s}^2$: $v_{10} = 30$ fps, $\bar v = \tfrac{0+30}{2} = 15$ fps. **A**

**`MATH|MATH|24`** — $t = \sqrt{\dfrac{2h}{g}} = \sqrt{\dfrac{2(60)}{9.81}} = 3.50$ s. **B**

**`MATH|MATH|159`** — $V = \dfrac{W}{Q} = \dfrac{-30}{2} = -15$ V. **A**

### Engineering economy

**`MATH|MATH|8`** — $12{,}100 = P\left(1 + 0.168 \cdot \tfrac{15}{12}\right) = 1.21P \Rightarrow P = 10{,}000$. **C**

**`MATH|MATH|9`** — $F = 2000(1.0275)^{20} = 3440.9$. **A**

**`MATH|MATH|10`** — $i_{eff} = (1.01)^4 - 1 = 4.06\%$. **B**

**`MATH|MATH|11`** — $CV = 80{,}000 + \dfrac{150{,}000}{(1.035)^8} = 80{,}000 + 113{,}912 = 193{,}912$. **C**

**`MATH|MATH|12`** — $(1.03)^{4n} = \tfrac{5800}{2500} \Rightarrow n = \dfrac{\ln 2.32}{4\ln 1.03} = 7.12$ yr. **B**

**`MATH|MATH|13`** — $(1.03)^4 - 1 = 12.55\%$. **A**

**`MATH|MATH|14`** — $(1 + \tfrac{i}{4})^4 = (1.07)^2 \Rightarrow i = 4[(1.07)^{1/2} - 1] = 13.76\%$. **D**

**`MATH|MATH|15`** — at year 6 with $i = 7\%$/period: $500(1.07)^6 + \dfrac{800}{(1.07)^2} = 750.4 + 698.8 = 1449.1$. **A**

**`MATH|MATH|16`** — $d = \dfrac{2000 - 1950}{2000} = 2.5\%$. **C**

**`MATH|MATH|17`** — $CV = 30{,}000 + 5000\,\dfrac{1 - (1.01)^{-60}}{0.01} = 30{,}000 + 224{,}775.19 = 254{,}775.19$. **D**

**`MATH|MATH|18`** — $A = \dfrac{25{,}000(0.03)}{(1.03)^{32} - 1} = 476.17$. **B**

**`MATH|MATH|50`** — monthly $i = (1.06)^{1/12} - 1 = 0.4868\%$; $A = \dfrac{50{,}000\,i}{1 - (1+i)^{-120}} = 551.1 \approx$ keyed 550.90 (rounding in source). **B**

**`MATH|MATH|52`** — $PV = \dfrac{5000}{(1.06)^{16}} = 1968.23$. **D**

**`MATH|MATH|187`** — $\dfrac{45{,}937.5}{37{,}500} = 1.225 = 1 + i(1.5) \Rightarrow i = 15\%$. **A**

### Algebra, word problems

**`MATH|MATH|27`** — levels form a 5% GP; $L_2[(1.05)^3 - 1] = 3000 \Rightarrow L_2 = 19{,}032.5$; present salary $L_5 = L_2(1.05)^3 = 22{,}032.5$. **A**

**`MATH|MATH|45`** — $F-5 = 3(S-5)$, $F+10 = 2(S+10) \Rightarrow S = 20$; twelve years hence $= 32$. **A**

**`MATH|MATH|49`** — $\dfrac{2x - 6}{2} = 20 \Rightarrow x = 23$. **C**

**`MATH|MATH|166`** — $z = \sqrt{1 - z} \Rightarrow z^2 + z - 1 = 0 \Rightarrow z = \dfrac{\sqrt 5 - 1}{2} = 0.618$. **B**

**`MATH|MATH|170`** — $y = \tfrac{3x}{4}$: $\dfrac{3x^2}{4y^2} = \dfrac{3x^2}{4\cdot\frac{9x^2}{16}} = \dfrac{4}{3}$. **A**

**`MATH|MATH|174`** — perfect square needs $(3k)^2 = 4(k)(9) \Rightarrow 9k^2 = 36k \Rightarrow k = 4$. **B**

**`MATH|MATH|175`** — $2M = 6D + 8$ and $(M-10) + (D-10) = 44 \Rightarrow M + D = 64$; $M = 3D + 4 \Rightarrow D = 15$. **A**

**`MATH|MATH|177`** — hourly wages $\dfrac{2}{8} : \dfrac{1}{6} = \dfrac{1}{4} : \dfrac{1}{6} = 3 : 2$. **C**

**`MATH|MATH|180`** — $2\log_b 6 - \log_b 4 = \log_b\dfrac{36}{4} = \log_b 9 = 2\log_b 3$. **A**

**`MATH|MATH|181`** — salt is fixed at 4 kg: $\dfrac{4}{100 - w} = 0.05 \Rightarrow w = 20$ kg. **A**

**`MATH|MATH|182`** — rates: Tukmol $t$, Kikoy $\tfrac{t}{1.5}$, Tiburcio $\tfrac{t}{1.2}$; $t(1 + \tfrac{2}{3} + \tfrac{5}{6}) = \tfrac{1}{4} \Rightarrow t = \tfrac{1}{10}$ → 10 h alone. **D**

**`MATH|MATH|183`** — at 3:$m$, hour hand leads by $90 - 5.5m$; twenty minutes later minute hand leads by $5.5m + 20$. Equal: $11m = 70 \Rightarrow m = 6.36$ → **3:06.36**. **A**

**`MATH|MATH|191`** — reversal condition $99(a - c) = 594 \Rightarrow a - c = 6$; check 852: $2(5) = 8 + 2$ ✓, $852 = 56(15) + 12$ ✓, $852 - 258 = 594$ ✓. **A**

**`MATH|MATH|192`** — driving time $5.5 - 1 = 4.5$ h at 50 kph → 225 km. **A**

**`MATH|MATH|193`** — $x = k\dfrac{y}{z}$: $14 = k\dfrac{7}{2} \Rightarrow k = 4$; $x = 4\cdot\dfrac{16}{4} = 16$. **D**

**`MATH|MATH|194`** — $80(0.30) - 20(0.40) = 24 - 8 = +16\%$ of stock. **C**

**`MATH|MATH|228`** — drain $x$ L of 60% brine, add water: $24 - 0.6x = 0.45(40) \Rightarrow x = 10$ L. **C**

### Sequences, probability, combinatorics

**`MATH|MATH|6`** — $P = \dfrac{13 + 12 - 3}{52} = \dfrac{22}{52} = 42.31\%$. **B**

**`MATH|MATH|53`** — $\dfrac{11!}{3!\,3!\,2!\,2!} = 277{,}200$. **A**

**`MATH|MATH|158`** — sum of coefficients: set $x{=}y{=}z{=}1$: $(2+3-1)^8 = 4^8 = 65{,}536$. **A**

**`MATH|MATH|160`** — $P(5,3) = 60$. **B**

**`MATH|MATH|195`** — $\dfrac{n}{2}[-18 + 3(n-1)] = 66 \Rightarrow n^2 - 7n - 44 = 0 \Rightarrow n = 11$. **A**

**`MATH|MATH|196`** — 8 terms, $4r^7 = 8748 \Rightarrow r^7 = 2187 = 3^7 \Rightarrow r = 3$; $S = 4\dfrac{3^8 - 1}{3 - 1} = 13{,}120$. **D**

**`MATH|MATH|197`** — $\dfrac{\binom{3}{2}}{\binom{8}{2}} = \dfrac{3}{28} = 0.10714$. **B**

### Geometry, trigonometry, analytic geometry

**`MATH|MATH|28`** — interior angle $= \dfrac{(5-2)180°}{5} = 108°$. **A**

**`MATH|MATH|29`** — marbles $d = 25.4$ mm: $V_w = 50.8^3 - 8\cdot\tfrac{4}{3}\pi(12.7)^3 = 131{,}096.5 - 68{,}642.0 = 62{,}454.5\ \text{mm}^3$. **B**

**`MATH|MATH|46`** — $120 = d(\tan 28° + \tan 46°) \Rightarrow d = 76.57$ m; $h_A = d\tan 28° = 40.7$ m. **A**

**`MATH|MATH|48`** — $a = 5$, $b = 4$: $2c = 2\sqrt{a^2 + b^2} = 2\sqrt{41} = 12.8$ m. **B**

**`MATH|MATH|51`** — $(x-3)^2 + (y+2)^2 = 25 \Rightarrow r = 5$, $D = 10$. **D**

**`MATH|MATH|162`** — $\theta_{rad} = \dfrac{\pi}{180}x$. **A**

**`MATH|MATH|165`** — areas scale as the square: $\dfrac{640 \times 10^4\ \text{cm}^2}{25.6\ \text{cm}^2} = 250{,}000 = x^2 \Rightarrow x = 500$. **C**

**`MATH|MATH|200`** — $A + B = C$ with $A + B + C = 180° \Rightarrow C = 90°$. **C**

### Vectors, matrices, complex numbers

**`MATH|MATH|32`, `MATH|MATH|41`** — rotation matrix is orthogonal: $A^{-1} = A^T = \begin{bmatrix}\cos\theta & \sin\theta\\ -\sin\theta & \cos\theta\end{bmatrix}$. **A**

**`MATH|MATH|34`** — $\mathbf R = (18, 6, 9)$, $|\mathbf R| = \sqrt{324 + 36 + 81} = \sqrt{441} = 21$. **A**

**`MATH|MATH|35`** — $\mathbf A \times \mathbf B = (2, -3, 5)$; $(\mathbf A \times \mathbf B)\cdot \mathbf C = 10 + 0 + 10 = 20$. **A**

**`MATH|MATH|36`** — $\dfrac{(6 + 2.5i)(3 - 4i)}{25} = \dfrac{28 - 16.5i}{25} = 1.12 - 0.66i$. **A**

**`MATH|MATH|54`** — $|\mathbf A - \mathbf B| = \sqrt{10^2 + 20^2 - 2(10)(20)\cos 60°} = \sqrt{300} = 17.32$. **D**

**`MATH|MATH|198`** — $|3 + 4i| = 5$. **B**

**`MATH|MATH|199`** — $i^{1997} = i$, $i^{1999} = -i$; sum $= 0$. **A**

### Calculus

**`MATH|MATH|37`, `MATH|MATH|42`** — $g(x) = 5\sqrt{10} - 35$ is a constant; $g'(x) = 0$. **B**

**`MATH|MATH|38`** — $y = -x^2$, $y' = -2x$; at $x = 2$: $-4$. (The stated point (2, 3) is a source typo — it is not on the curve — but the asked slope at $x=2$ is unambiguous.) **B**

**`MATH|MATH|39`** — $\sum roots = -\dfrac{b}{a} = -\dfrac{5}{2} = -2.5$. **A**

**`MATH|MATH|40`** — $s = \displaystyle\int_{0.2}^{0.3}\!\left(12t^4 + \tfrac{7}{t}\right)dt = \tfrac{12}{5}t^5\Big|_{0.2}^{0.3} + 7\ln\tfrac{0.3}{0.2} = 0.0051 + 2.838 = 2.84$ cm. **B**

**`MATH|MATH|154`** — $y' = 0$ and $y'' = 0$ → point of inflection (board-exam convention; strictly, a higher-derivative test is needed, but no other option fits). **C**

**`MATH|MATH|185`** — $y = x + \tfrac{1}{x}$, $y' = 1 - \tfrac{1}{x^2} = 0 \Rightarrow x = 1$, $y = 2$: minimum at $(1, 2)$. **A**

**`MATH|MATH|186`** — $\dot V = 3s^2\dot s = 5 \Rightarrow \dot s = \tfrac{1}{60}$; $\dot S = 12s\dot s = \tfrac{120}{60} = 2\ \text{m}^2/\text{min}$. **D**

**`MATH|MATH|189`** — $\lim_{x\to\infty}\dfrac{x^2 - 1}{x^3 - 1} = \lim \dfrac{1}{x} = 0$. **A**

### Definitions (typed as problem-solving in the source)

**`MATH|MATH|172`** — $\log(-N) = \log N + i\pi$: a complex number. **A**

**`MATH|MATH|206`, `MATH|MATH|231`** — all-zero roots → trivial solution. **B**

### Left open (defective as printed)

**`MATH|MATH|30`, `MATH|MATH|31`** — the stems say "the 2 × 2 / 3 × 3 matrix," but the matrix itself was lost in extraction. Unverifiable without the operand; both marked UNKNOWN with the defect named rather than guessed.

---

## Part III — Ref Prob batch (refrigeration board problems)

**`PIPE|Ref Prob|105`–`108`, `116`, `117`** — reversed Carnot items, all recompute directly from $COP = \dfrac{T_L}{T_H - T_L}$, $W = Q_H\!\left(1 - \dfrac{T_L}{T_H}\right)$, $1\ \text{TR} = 3.517$ kW. Details in each card's Basis.

**`PIPE|Ref Prob|102`/`114`** — ideal gas compression, $k = 1.16$:

$$W = \frac{k}{k-1} P_1 \dot V_1\!\left[\left(\frac{P_2}{P_1}\right)^{\frac{k-1}{k}} - 1\right] = 7.25(330.86)(0.038 \times 0.071)(3^{0.1379} - 1) = 1.06\ \text{kW}$$

$$T_2 = 261.15 \cdot 3^{0.1379} = 303.9\ \text{K} = 30.7\ °\text{C}$$

**`PIPE|Ref Prob|103`/`115`** — air-cycle expander:

$$T_2 = 305.15\left(\frac{82.73}{496.29}\right)^{0.2857} = 182.9\ \text{K} = -90.3\ °\text{C}$$

$P = \dot m c_p \Delta T = 0.91(1.0045)(122.25) = 111.8$ kW; useful refrigeration warming to 21 °C: $0.91(1.0045)(294.15 - 182.9) = 101.7$ kW $= 28.9$ TR.

**`PIPE|Ref Prob|118`** — quality before evaporator: $x = \dfrac{h_{f,40} - h_{f,-10}}{h_{g,-10} - h_{f,-10}} = \dfrac{249.69 - 188.43}{401.60 - 188.43} = 0.287$.

**`PIPE|Ref Prob|123`** — $COP = \dfrac{178 - 55}{203 - 178} = \dfrac{123}{25} = 4.92$ (check: $\dot m \, w = 0.1 \times 25 = 2.5$ kW ✓).

**`PIPE|Ref Prob|124`** — *left open.* The source prints "a20 gpm" (a garbled **120**). With 120 gpm: $\dot m = 7.57$ kg/s, $Q = 7.57(4.187)(5.6) = 177.5$ kW $= 50.46$ TR $=$ the printed key 50.5 TR. With the card's 20 gpm the load is only 8.4 TR. The key is right for 120; the stem needs a one-character repair (your call).

**`PIPE|Ref Prob|125`** — *left open, wrong key.* From the printed data: $\dot m = \dfrac{40}{352.755 - 202.78} = 0.267$ kg/s, $\dot V = 0.267 \times 0.05047 = 0.0135\ \text{m}^3/\text{s}$. The printed answer (0.172 m³/s) is off by more than 10× and **no** printed option is correct.

`99`, `100`, `101` stay source-only: they require full R-12/ammonia table interpolation the stem does not supply; not recomputed this session.

---

## Part IV — Bluebook batch (91 of 94 settled)

Each confirmed card's Basis carries its own one-line recomputation; this section records only the items where something was found.

**`PIPE|Bluebook|3`** — the stem's final clause ("find the mechanical efficiency") is a misprint: options and key are all in TR. The capacity recomputes: $28{,}800$ kWh/mo $= 40$ kW average; motor output $36$ kW; less 20 % cooling loss $= 28.8$ kW; $RE = 6(28.8) = 172.8$ kW $= 49.1$ TR $=$ keyed C.

**`PIPE|Bluebook|7`** — keyed −1265.02 kJ/kg reproduces the reviewer's solution ($u_2$ taken at 2 MPa, $x = 0.3$): $q = 1414.5 - 2679.6 = -1265$. That path ignores the *rigid* constraint; the strict constant-volume solution lands near −1460 kJ/kg, which is not offered. Confirmed as the exam-expected answer, caveat recorded.

**`PIPE|Bluebook|16`** — brake power via polytropic path: $n = 1.249$ from the printed $T, P$ pairs; $W = \dfrac{n}{n-1}(P_2 \dot V_2 - P_1 \dot V_1) = 5.01(45.59 - 33.10) = 62.6$ kW ✓ (a plain $\dot m c_p \Delta T$ energy balance gives only ≈ 44 kW — the keyed answer is the compression work).

**`PIPE|Bluebook|47`** — **key corrected B → A.** The printed key neglects the SG = 1.05 the stem itself supplies: $m = 20{,}000(1.05) = 21{,}000$ kg; $Q = \dfrac{21{,}000(3.9)(27)(1.10)}{5\ \text{h}} = 135.1$ kW $= 38.4$ TR $=$ option A.

**`PIPE|Bluebook|52`** — all four options are "89.5" in different units; the item tests dimensional analysis: $pLAN \Rightarrow \text{kPa·m·m}^2\text{·s}^{-1} = \text{kW}$. Key B stands even though the $p$ and $L$ values were lost from the stem.

**`PIPE|Bluebook|60`** — *left open.* With the printed $k_{pine} = 0.133$: interface $T = 30 - 65.7(0.1504) = 20.1$ °C — not an option. Keyed 19.31 °C follows the true white-pine conductivity $k ≈ 0.112$ (Holman); the stem's 0.133 is a transposition of 0.113.

**`PIPE|Bluebook|67`** — *left open, wrong key.* Keyed 528.57 m puts the gross head (28.57 m) below the net head (30 m) — impossible. Correct: gross $= 30/0.95 = 31.58$ m → headwater $531.58$ m, not among the options.

**`PIPE|Bluebook|71`** — *left open.* $P_x = \sqrt{90 \times 700} = 251$ kPa; $\dfrac{n-1}{n} = \dfrac{\ln(373.15/293.15)}{\ln(251/90)} = 0.2353 \Rightarrow n = 1.308$. Neither keyed 1.29 nor any option matches the stem as printed.

**`PIPE|Bluebook|80`** — *left open.* $T_2 = 2450(14.7/63)^{0.31} = 1560$ °R; $W = \dfrac{n}{n-1}\dot m R \Delta T = 29{,}500$ Btu/s. The keyed 52,343.16 does not follow from any standard form tried.

**`PIPE|Bluebook|8`, `62`, `56`** — *left open:* stems lost their data blocks (coal ultimate analysis; conductivity values). For 56, the classic textbook values (1.15 / 0.04 / 0.06 W/m·K) reproduce the keyed 330 W, so the key is sound but the card is unanswerable as printed.

**`PIPE|Bluebook|75`** — left source-only: the keyed 33.77 kW corresponds to a 33 m lift reading (35 − 2); a 37 m reading gives 37.7 kW. Interpretation-dependent, not decided.

---

## Part V — MDSP IBONG batch (185 of 188 settled)

Each confirmed card's Basis carries its one-line recomputation (spring factors, shaft/key/coupling sizing, belts, worm and bevel geometry, clutches, brakes, bearings, screws — all standard MDSP formulas: $T = \frac{63{,}025\,hp}{N}$, $\tau = \frac{16T}{\pi d^3}$, PSME shaft ratings $P = \frac{D^3N}{80}$ / $\frac{D^3N}{38}$, Wahl $K_w = \frac{4C-1}{4C-4} + \frac{0.615}{C}$, Euler/Rayleigh critical speeds, $e^{f\theta}$ belt/band relations, Buckingham $F_d = F_t\frac{78+\sqrt v}{78}$, etc.). Items where something was found:

**`MD|MDSP IBONG|346`** — **key corrected D → A.** Flange coupling, 300 kW at 600 rpm: $T = 4774.6$ N·m; six 18 mm bolts at 27.5 MPa carry 41,988 N → $D_{bc} = 227.4$ mm = option A. Twin card 320 (identical numbers) prints 227.4 mm (8.95 in). The keyed 272.6 mm does not follow from any variant tried.

**`MD|MDSP IBONG|5`** — keyed 0.0073 is the torsional deflection per *inch* (0.0872°/ft ÷ 12) although the stem says per foot; twin card 258 carries the per-foot option set (0.0871). Confirmed as the exam-expected answer with the unit slip recorded.

**`MD|MDSP IBONG|255`** — keyed 3667 lb requires plate width 3 **ft** (2 × 0.75 × 36 × 240 × 0.283); read as 3 in the plates weigh 306 lb, not offered. Source means feet.

**`MD|MDSP IBONG|277`** — keyed 1355.1 kg requires the clutch ID to be 12.7 **cm**; the stem prints mm. As printed the area gives 1606 kg, not offered.

**`MD|MDSP IBONG|308`** — the FS = 4 clause is inert: keyed 30 mm equals the no-FS twin (card 306); actually applying FS to the energy gives ≈ 7.4 mm, not offered.

**`MD|MDSP IBONG|300`/`271`** — recomputations land 0.7 % and 4 % from the keyed values (2428 vs 2445 in·lb; 8.4 vs 8.1 coils); in both cases the keyed option is the only one in range — reviewer rounding, confirmed.

**`MD|MDSP IBONG|1064`/`1065`/`1127`/`1129`** — options lost in extraction, but the answers are recoverable: sprocket minimum-teeth trio 12/17/25 (Faires, matching keyed twin 1066), $N_2 = 23 \times 1500/500 = 69$ teeth, and $F_d = 274$ lb (twin 366). Answers recorded in the Answer-text cell with the loss noted.

**Left open (3):** card 311 (beam length and modulus lost from stem), card 343 (stem breaks off mid-sentence — gear-train data gone), card 1130 (options lost *and* underdetermined as printed).

---

## Part VI — More Practice Solving batch (all 186 confirmed)

Open cards (no options); each carried an answer transcribed by an earlier pass. **Every one of the 186 recorded answers survived independent recomputation** — basic and applied thermodynamics: ideal-gas state changes, closed/flow work forms ($W = P_1V_1\ln\frac{V_2}{V_1}$, $\frac{P_1V_1 - P_2V_2}{k-1}$, $\frac{n(P_1V_1-P_2V_2)}{n-1}$), first-law balances, entropy changes, steam-table lookups, mixtures, calorimetry, availability (card 31: $\varepsilon = \frac{283.4}{283.4 + 288.15(0.2518)} = 79.6\%$). Each card's Basis holds its one-line recomputation. Only notes:

- Card 165's stem is garbled ("work posses for a Helium gas") — the recorded 609 kJ/kg is the **flow work** $Pv = RT = 2.077(293.15)$; confirmed as such.
- Card 193 references a p–V diagram that was never extracted; the answer (shaded area = boundary work) is definitional and stands.
- Stragglers also closed: `MD|MDSP Practice|1/16/19` (key length $\pi d/2$, PSME line-shaft $d = (53.5P/N)^{1/3}$, $I = \pi r^4/4$) and `PIPE|IBONG PIPE|541/591` (manipulated variable = steam supply; low-end U for fouled coils).

**The computational layer of the bank is now closed.** Remaining computational source-only rows: 4 (Bluebook 75 — height-interpretation dependent; Ref Prob 99–101 — require full refrigerant-table interpolation), each with the reason written in its Basis.
