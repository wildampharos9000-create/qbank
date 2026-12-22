---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Power Plant Design with Renewable Energy
topic: "Machine foundations & installation"
drill: ppe-foundations-alco
board-subject: PIPE
tags:
  - power-plant-engineering
  - machine-foundations
  - reviewer
---

# Machine Foundations - Reviewer

> [!abstract] What this lesson asks for
> - Functions of a machine foundation, clearance rules, and PSME Code installation limits.
> - Plan dimensions ($L$, $a$), foundation weight ($W_f$) by three empirical rules, and volume ($V_f$).
> - Lower width ($b$) from soil bearing capacity (with or without $FS=5$), rectangular fallback ($b<a \Rightarrow b=a$), and depth ($h$).
> - Concrete mix quantities (table, volume parts, cubic-yard rule) and steel bar weight or count.

Full treatment, derivations, and complete worked steps: [[Machine Foundations]].

## 1. Terms

- **Machine foundation:** Reinforced concrete block supporting a machine and bedplate. Three functions: supports and distributes combined weight over a safe soil area, absorbs vibrations, and maintains shaft alignment.
- **Bedplate:** Steel base mounting the prime mover and driven unit, leveled with wedges and a spirit level, then grouted ($1:1$ cement to sand).
- **Clearance ($c$):** Margin from bedplate edge to foundation edge, 150 to 300 mm (6 to 12 in) on every side to protect embedded bolts.[^1]
- **Soil bearing capacity ($S_b$):** Maximum soil pressure ($\text{kPa}$, $\text{kg/m}^2$, or $\text{t/m}^2$; $1\ \text{t/m}^2 = 9.81\ \text{kPa}$). Safe bearing capacity is $S_b/FS$ ($FS=5$).
- **Isolation gap:** Perimeter gap $\ge 25\ \text{mm}$ separating the foundation from floor slabs and building footings.
- **Cofferdam / Frame:** A cofferdam excludes water during foundation excavation; a frame mounts a unit rigidly and supports its bearings.
- **Stack foundation:** Maximum soil pressure equals weight pressure plus wind-moment pressure. Guyed steel stacks seldom exceed 1.83 m diameter and 30.48 m (100 ft) height; guy wires sit in sets of three ($120^\circ$ in plan) at $60^\circ$ to the stack.

![[9.15-08-anchor-bolt-sleeve-grout.webp|420]]
*Anchor bolt, pipe sleeve, leveling wedges, 1:1 grout, floor height, and 25 mm isolation gap. After Capote & Mandawe pp. 583, 586.*

| Installation rule (PSME Code / ALCO) | Keyed value |
| :---- | :---- |
| Top face above floor or soil | $\ge 150\ \text{mm}$ (6 in); theory keys print 120 mm[^2] |
| Anchor bolt diameter $d$ / embedment | $d \ge 12\ \text{mm}$; embedment $\ge 30d$ |
| Pipe sleeve ID / length | $\text{ID} \ge 3d$; length $\ge 18d$ |
| Steel reinforcement placement | Vertical and horizontal (prevents thermal cracking) |
| Combined center of gravity | Below top face of foundation |
| Standard mix / diesel stone limit | $1:2:4$; max 50 mm broken stone, single pour |
| Curing wait (general / diesel) | $7+7$ days / $10+10$ days (forms off day 3 or 4) |
| Steam turbine loads / max pressure | Machine load $+25\%$; max $17.62\ \text{kg/cm}^2$ |

## 2. Formulas

### Plan dimensions and weight

$$L = L_B + 2c, \qquad a = w + 2c, \qquad h_{\text{stroke}} = (3.2 \text{ to } 4.2)\times\text{stroke}$$

![[9.15-02-foundation-geometry-and-symbols.webp|420]]
*Side elevation ($L_B$, $c$, $L$, $h$, floor height, embedment) and trapezoidal cross-section ($a$, $b$). After Capote & Mandawe pp. 583, 586.*

$$W_f = (3 \text{ to } 5),W_m, \qquad W_f = (10 \text{ to } 20),F_{\text{unbal}}, \qquad W_f = e,W_e\sqrt{N}$$

- $W_m, W_e$ = machine or engine weight (kg); $N$ = speed (rpm); default $e = 0.11$.

| Engine arrangement | Cylinders | $e$ |
| :---- | :---- | :---- |
| Single-acting, vertical | 1 / 2 / 3 / 4, 6, 8 | 0.15 / 0.14 / 0.12 / 0.11 |
| Single-acting, horizontal | 1 / 2 (duplex) / 4 (twin duplex) | 0.25 / 0.24 / 0.23 |
| Double-acting, horizontal | 1, 2 / 4 (twin tandem) | 0.32 / 0.20 |

![[9.15-06-foundation-weight-rules.webp|420]]
*Weight ratio $W_f/W_e = e\sqrt{N}$ across speed and cylinder arrangement versus the 3-to-5 times weight band.*

- **By brake metric hp** ($1\ \text{bhp}=0.7355\ \text{kW}$): $W_f = (\text{kg/bhp})(\text{bhp})$. Single/multi-cyl: Gas 1135/730; Diesel 910/570; Steam 320/230 kg/bhp.

### Volume, lower width, and depth

$$V_f = \frac{W_f}{\rho}, \qquad V_f = (\text{m}^3/\text{kW})(\text{kW})$$

- Reinforced stone concrete $\rho = 2403\ \text{kg/m}^3$ ($150\ \text{lb/ft}^3$); some problems state $2400$ or $2406\ \text{kg/m}^3$.
- Volume per kW (1/2/3/4/5 to 8 cyl): high-speed 0.152/0.095/0.076/0.065/0.057; medium 0.190/0.118/0.095/0.080/0.072; low 0.228/0.152/0.114/0.099/0.087 $\text{m}^3/\text{kW}$.

$$b = \frac{FS,(W_m + W_f)}{S_b,L} \quad (b < a \Rightarrow b = a), \qquad A = \frac{W_m + W_f}{S_b}\ (\text{no } FS)$$ $$h = \frac{2V_f}{(a + b),L} \qquad \left(\text{rectangle } b=a:\ h = \frac{V_f}{aL}\right)$$

- Consistent force units: N with Pa, kN with kPa ($0.00981\ \text{kN/kg}$), kg with $\text{kg/m}^2$, or t with $\text{t/m}^2$.

![[9.15-07-soil-bearing-trapezoid.webp|420]]
*Trapezoidal section when $b > a$ (left) and rectangular fallback $b = a$ when computed $b < a$ (right).*

### Concrete materials and steel reinforcement

- **Ch. 15 table (per $\text{m}^3$):** $1:2:3$ (9.2 sacks, 0.51 sand, 0.77 stone); $1:2:4$ (7.8 sacks, 0.44 sand, 0.88 stone); $1:3:5$ (6.2 sacks, 0.52 sand, 0.86 stone).
- **ALCO cubic-yard rule ($1:2:4$):** 6 sacks cement, $0.44\ \text{yd}^3$ sand, $0.88\ \text{yd}^3$ stone per $\text{yd}^3$ ($1\ \text{m}^3 = 1.308\ \text{yd}^3$, $1\ \text{yd}^3 = 27\ \text{ft}^3$).
- **Volume-parts method (when $\rho_c$ is given; 40 kg/bag):** $$V_{\text{cement}} = V_f,\frac{c}{c+s+g}, \qquad \text{bags} = \frac{\rho_c,V_{\text{cement}}}{40\ \text{kg/bag}}$$
- **Steel bars:** $W_{SB} = (0.005 \text{ to } 0.01),W_f$; $n_{\text{bars}} = \lceil W_{SB} / (w_{\text{steel}}\frac{\pi}{4}d^2 L_{\text{bar}}) \rceil$ with $w_{\text{steel}} = 0.283\ \text{lb/in}^3$.

>
> [!tip] Quick fact Round cement sacks and reinforcing bar counts up to the next whole number.

## 3. Worked answers

**1. Complete design** (6-cyl vertical diesel, $W_e=12{,}000\ \text{kg}$, $N=720\ \text{rpm}$, $4.20\times 1.50\ \text{m}$, $c=0.30\ \text{m}$, $S_b=190\ \text{kPa}$, $FS=5$, $\rho=2403\ \text{kg/m}^3$, $1:2:4$, 25 mm bolts)

- $W_f = (0.11)(12{,}000\ \text{kg})\sqrt{720} = \boxed{35{,}419\ \text{kg}}$
- $L = 4.20 + 2(0.30) = \boxed{4.80\ \text{m}}$; $a = 1.50 + 2(0.30) = \boxed{2.10\ \text{m}}$
- $b = \dfrac{5(12{,}000+35{,}419.3\ \text{kg})(9.81\ \text{m/s}^2)}{(190{,}000\ \text{N/m}^2)(4.80\ \text{m})} = \boxed{2.55\ \text{m}}$ ($b>a$, trapezoid)
- $V_f = 35{,}419.3 / 2403 = 14.74\ \text{m}^3$; $h = \dfrac{2(14.740\ \text{m}^3)}{(2.10+2.550\ \text{m})(4.80\ \text{m})} = \boxed{1.32\ \text{m}}$
- $W_{SB} = (0.005\text{ to }0.01)(35{,}419\ \text{kg}) = \boxed{177\text{ to }354\ \text{kg}}$; embedment $\ge 30(25\ \text{mm}) = \boxed{750\ \text{mm}}$
- Materials ($1:2:4$): cement $7.8(14.740)=\boxed{115\ \text{sacks}}$; sand $\boxed{6.49\ \text{m}^3}$; stone $\boxed{12.97\ \text{m}^3}$

**2. Rectangular fallback** ($W_m=2000\ \text{kg}$, $W_f=3W_m$, $2.00\times 0.80\ \text{m}$, $c=0.15\ \text{m}$, $S_b=25\ \text{t/m}^2$, $FS=5$, $\rho=2403\ \text{kg/m}^3$)

- $W_f = 6.0\ \text{t}$; $L = 2.30\ \text{m}$; $a = 1.10\ \text{m}$
- $b = \dfrac{5(2.0+6.0\ \text{t})}{(25\ \text{t/m}^2)(2.30\ \text{m})} = 0.696\ \text{m} < a \Rightarrow \boxed{b = 1.10\ \text{m}}$
- $V_f = 6000/2403 = 2.497\ \text{m}^3$; $h = \dfrac{2.497\ \text{m}^3}{(1.10\ \text{m})(2.30\ \text{m})} = \boxed{0.99\ \text{m}}$

**3. Base area without $FS$** ($N=1200\ \text{rpm}$, $W_e=11{,}000\ \text{kg}$, $S_b=48\ \text{kPa}$, $e=0.12$; ALCO PS 8 No. 1)

- $W_f = (0.12)(11{,}000\ \text{kg})\sqrt{1200} = 45{,}726\ \text{kg}$
- $A = \dfrac{(11{,}000+45{,}726.1\ \text{kg})(9.81\ \text{m/s}^2)}{48{,}000\ \text{N/m}^2} = 11.593\ \text{m}^2 = \boxed{124.8\ \text{ft}^2}$

**4. Engine speed from base area** ($W_e=23{,}750\ \text{lb}$, $A=150\ \text{ft}^2$, $S_b=0.45\ \text{kg/cm}^2$, $e=0.11$; ALCO PS 8 No. 2)

- $W_e = 23{,}750(0.45359) = 10{,}772.8\ \text{kg}$; $A = 150(929.03) = 139{,}354.6\ \text{cm}^2$
- $W_f = (0.45\ \text{kg/cm}^2)(139{,}354.6\ \text{cm}^2) - 10{,}772.8\ \text{kg} = 51{,}936.7\ \text{kg}$
- $N = \left[\dfrac{51{,}936.7}{(0.11)(10{,}772.8)}\right]^2 = (43.828)^2 = \boxed{1921\ \text{rpm}}$

**5. Cement by volume parts** ($V_f=12\ \text{m}^3$, $1:3:5$, $\rho_c=1500\ \text{kg/m}^3$, 40 kg bags; ALCO PS 8 No. 9)

- $V_{\text{cement}} = (12\ \text{m}^3)\dfrac{1}{1+3+5} = 1.3333\ \text{m}^3$
- $\text{bags} = \dfrac{(1500\ \text{kg/m}^3)(1.3333\ \text{m}^3)}{40\ \text{kg/bag}} = \boxed{50\ \text{bags}}$

**6. Materials per $\text{yd}^3$ ($1:2:4$; ALCO Nos. 31 to 33)**

- $3\times 4\times 5\ \text{m}$: $V = 60(1.308) = 78.48\ \text{yd}^3$; stone $= 0.88(78.48) = \boxed{69.1\ \text{yd}^3}$
- $10\times 12\times 15\ \text{ft}$: $V = 1800/27 = 66.67\ \text{yd}^3$; cement $= 6(66.67) = \boxed{400\ \text{sacks}}$
- Trapezoid ($2, 3, h=1.5, L=4\ \text{m}$): $V = 15\ \text{m}^3 = 19.62\ \text{yd}^3$; sand $= 0.44(19.62) = \boxed{8.63\ \text{yd}^3}$

**7. Heaviest engine** ($W_f=4W_e$, $S_b=60\ \text{kPa}$, base $2\times 4\ \text{m}$; ALCO No. 34)

- $5W_e = (60\ \text{kPa})(8\ \text{m}^2) = 480\ \text{kN} \Rightarrow m_e = \dfrac{96\ \text{kN}}{0.00981\ \text{kN/kg}} = \boxed{9786\ \text{kg}}$[^3]

**8. Rebar count** ($W_f=40{,}000\ \text{kg}$, 0.5 %, $d=5/8\ \text{in}$, $L_{\text{bar}}=20\ \text{ft}$, $w=0.283\ \text{lb/in}^3$; AERC #255)

- $W_{SB} = 0.005(40{,}000\ \text{kg})(2.2046\ \text{lb/kg}) = 440.92\ \text{lb}$
- $W_{\text{bar}} = (0.283\ \text{lb/in}^3)\dfrac{\pi}{4}(0.625\ \text{in})^2(240\ \text{in}) = 20.838\ \text{lb}$
- $n_{\text{bars}} = \dfrac{440.92\ \text{lb}}{20.838\ \text{lb/bar}} = 21.16 \rightarrow \boxed{22\ \text{bars}}$

## 4. Traps

- **Adding $c$ once:** Both $L$ and $a$ add $2c$, not $c$.
- **Dividing by $\sqrt{N}$:** $W_f = e,W_e\sqrt{N}$ multiplies by $\sqrt{N}$; dividing yields a block lighter than the engine.
- **Wrong $e$ row:** Horizontal engines use $e$ 1.7 to 2.1 times vertical values; default is $e=0.11$.
- **Mass vs. force units:** Convert kg to N ($\times 9.81$) or kN ($\times 0.00981$) before dividing by Pa or kPa.
- **Factor of safety split:** Theory keys use $FS=5$; ALCO calculations with bare soil bearing capacity divide directly by $S_b$. A "safe" bearing pressure already includes $FS$.
- **Keeping $b<a$:** Set $b=a$ (rectangular section) whenever computed $b$ is narrower than $a$.
- **Using $W_m+W_f$ in $V_f$:** Concrete volume uses $W_f$ alone ($V_f = W_f/\rho$).
- **Mixing concrete methods:** Use volume parts only when $\rho_c$ is given; use $6/0.44/0.88$ only with $\text{yd}^3$; use Ch. 15 table ($7.8$ or $6.2$ sacks) with $\text{m}^3$.
- **Per-bhp vs. per-kW tables:** They come from different sources and disagree sharply; use whichever the problem names (bhp is **metric** hp, $0.7355\ \text{kW}$).
- **120 mm vs. 150 mm:** Six inches is 152.4 mm (150 mm nominal), but theory keys print 120 mm for minimum clearance and floor height.
- **Curing days:** General machinery waits $7+7$ days; diesel engines wait $10+10$ days (forms off day 3 or 4).
- **Steel base and units:** Take 0.5 % to 1 % of $W_f$, not volume; convert 20 ft to 240 in before using $0.283\ \text{lb/in}^3$; round bar count up.
- **18 diameters (bolt vs. sleeve):** PSME Code keys $18d$ for sleeve length; one ALCO item prints $18d$ for bolt length.
- **Diesel soil pressure misprint:** ALCO No. 27 prints $4{,}890\ \text{kg/cm}^2$, a misprint for $4{,}890\ \text{kg/m}^2$ ($47.97\ \text{kPa}$).

[^1]: Capote & Mandawe p. 583 prints "6 in. (120 mm)" for minimum clearance and floor height; theory keys retain 120 mm.

[^2]: Capote & Mandawe p. 583 prints "6 in. (120 mm)" for minimum clearance and floor height; theory keys retain 120 mm.

[^3]: ALCO No. 34 prints $9{,}736.31\ \text{kg}$ (choice C, 9,736 kg) from transposing two digits in $96 / 0.00981 = 9{,}785.9\ \text{kg}$.
