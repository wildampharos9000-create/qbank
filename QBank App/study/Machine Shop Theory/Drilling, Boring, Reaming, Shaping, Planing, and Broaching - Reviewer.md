---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Machine Shop Theory
topic: "Machine tools & operations"
drill: mshop-drilling-boring-reaming-shaping
board-subject: MD
tags:
  - machine-shop-theory
  - reviewer
---

# Drilling, Boring, Reaming, Shaping, Planing, and Broaching - Reviewer

> [!abstract] What this lesson asks for
> - Classify drilling machines, Morse taper workholding, and twist drill geometry.
> - Compute drilling rpm, cone approach, machining time, MRR, torque, and power.
> - Distinguish boring from reaming, name secondary hole operations, and compute tap drill size and tapping time.
> - Contrast shaper, planer, and slotter kinematics, quick-return ratios, and pass time.
> - Compute broach pitch, engaged teeth, peak force, stroke time, and saw blade TPI.

Full treatment, derivations, and worked steps: [[Drilling, Boring, Reaming, Shaping, Planing, and Broaching]].

## 1. Terms

- **Drilling machines:** Sensitive press (hand feed, $\le 12\text{ mm}$); upright press (power feed, $12$ to $50\text{ mm}$); radial drill (swiveling arm moves spindle over heavy castings); gang drill (independent spindles in a row); multi-spindle head (bolt circles in one stroke); gun drill (pressurized internal coolant, $L/D > 5$).
- **Taper workholding:** Drills above $13\text{ mm}$ use a self-holding Morse taper ($\approx 1:20$) with a tang for torque. A sleeve adapts a smaller shank, a socket adapts a larger shank, and a tapered steel drift ejects the shank through the spindle slot.
- **Twist drill geometry:** Helical flutes ($\approx 30{}^\circ$ standard) form the rake face and clear chips; the narrow full-diameter margin sets hole size, and body clearance stops rubbing. The central web thickens toward the shank for stiffness and ends in the flat chisel edge ($\approx -55{}^\circ$ rake), requiring web thinning after resharpening.
- **Point angle ($\theta$) and lip clearance:** Standard $\theta = 118{}^\circ$ (mild steel, cast iron), $135{}^\circ$ to $140{}^\circ$ (hard or stainless steel), and $90{}^\circ$ (plastics, thin sheet). Lip clearance is $8{}^\circ$ to $12{}^\circ$.

![[dbr-01-twist-drill-geometry-and-point-angles.webp|420]]
*Twist drill nomenclature and point angle geometry with cone approach allowance $A$.*

- **Boring:** Enlarges a hole with a single-point bar aligned to the spindle (IT7 to IT9). It is the only standard hole-finishing process that corrects a misaligned axis; steel bars chatter above overhang $L/D \approx 4$ (carbide reaches $6$ to $7$).
- **Reaming:** Sizes and smooths a hole with a multi-flute tool to IT6 to IT7 ($0.1$ to $0.4\text{ mm}$ stock). It follows the existing axis; machine spiral reamers use left-hand spirals to prevent corkscrewing, cut at $50\%$ to $65\%$ of drilling speed and $2\times$ to $3\times$ drilling feed, and never reverse on withdrawal.
- **Secondary hole operations:** Center drilling ($60{}^\circ$ dimple or center seat); counterboring (flat $90{}^\circ$ shoulder for cap screws); countersinking (bevel: $82{}^\circ$ US, $90{}^\circ$ metric, $60{}^\circ$ center); spotfacing (shallow flat pad on rough castings); trepanning (annular cut for holes $> 50\text{ mm}$ leaving a solid core).
- **Three-tap set:** Taper tap (8 to 10 chamfered threads) starts the thread, plug tap (3 to 5 threads) cuts through-holes, and bottoming tap (1 to 1.5 threads) finishes blind holes.

![[dbr-03-hole-finishing-profiles-and-taps.webp|420]]
*Secondary hole cross-sections and three-tap chamfer lengths.*

- **Shaper, planer, and slotter:** On a shaper, the ram (tool) reciprocates horizontally and the table feeds. On a planer (double-housing, open-side, or divided-table), the table reciprocates and the tool head feeds. On a slotter, the ram reciprocates vertically over a table with longitudinal, cross, and rotary feeds.
- **Clapper box and shaper tools:** The hinged clapper box locks during the cut and lifts the tool clear on return; cross-feed ($\text{mm/stroke}$) occurs at the end of the return stroke. Reciprocating tools use smaller clearance ($3{}^\circ$ to $5{}^\circ$) than lathe tools for impact strength, short overhang ($\le 15\text{ mm}$), or a gooseneck finishing tool.
- **Broaching:** A multi-tooth bar with progressive rise per tooth ($\text{RPT} = t_c$) completes roughing, semi-finishing, and equal-height finishing teeth ($\text{RPT} = 0$) in one linear stroke (IT6 to IT8). Pull broaches load in tension (long cuts); push broaches load in compression (short cuts).
- **Power sawing:** Hacksaws reciprocate, bandsaws cut continuously with the narrowest kerf, and circular cold saws cut bars square. Blade set (alternate, raker, wavy) widens the kerf; keep at least 2 to 3 teeth engaged (4 to 6 TPI thick soft stock, 10 to 14 TPI steel, 18 to 32 TPI thin tubing).

## 2. Formulas

### Drilling

Diameter $D$, speed $V$ ($\text{m/min}$ or $\text{fpm}$), feed $f$, point angle $\theta$, depth $L$, specific cutting energy $u$ ($\text{W}\cdot\text{s/mm}^3$), efficiency $\eta_m$:

$$N = \frac{1000 V}{\pi D}\text{ (SI)}, \quad N = \frac{12 V}{\pi D}\text{ (US)}, \quad v_f = f N, \quad A = \frac{D}{2\tan(\theta/2)}\ (\approx 0.30,D\text{ at }118{}^\circ)$$

$$t_m = \frac{L + A}{f N}\text{ (through)}, \qquad t_m = \frac{L}{f N}\text{ (blind to shoulder)}$$

$$\text{MRR} = \frac{\pi D^2}{4} f N, \qquad P_c = u \cdot \text{MRR}, \qquad P_m = \frac{P_c}{\eta_m}, \qquad T = \frac{60 P_c}{2\pi N}$$

Divide $\text{MRR}$ ($\text{mm}^3/\text{min}$) by $60$ to get $\text{mm}^3/\text{s}$ before multiplying by $u$; $P_c$ in $\text{W}$ and $N$ in $\text{rpm}$ give $T$ in $\text{N}\cdot\text{m}$.

![[dbr-02-drilling-approach-and-force-profile.webp|420]]
*Through-hole versus blind-hole travel and torque/thrust split across lips, chisel edge, and margins.*

### Tapping

Major diameter $D$, pitch $p$, threads per inch $\text{TPI}$, percent thread $n_{\%}$ (standard $75\%$), depth $L$, rpm $N$:

$$\text{TDS}_{\text{metric}} \approx D - p, \qquad \text{TDS}_{\text{US}} = D - \frac{n_{\%}}{76.98 \times \text{TPI}} \approx D - \frac{1}{\text{TPI}}, \qquad t_{\text{tap}} = \frac{L}{p N}$$

### Shaping and planing

Crank radius $r$, center distance $C$, return angle $\alpha_r$, cutting angle $\alpha_c$, stroke $L_s = L_{\text{work}} + a + o$, width $W_{\text{eff}}$, cross-feed $f$, depth $d$, speeds $V_c, V_r$:

$$\cos!\left(\frac{\alpha_r}{2}\right) = \frac{r}{C}, \qquad \alpha_c = 360{}^\circ - \alpha_r, \qquad R_t = \frac{t_c}{t_r} = \frac{\alpha_c}{\alpha_r} = \frac{V_r}{V_c}\text{ (std. 3:2)}$$

$$t_{\text{stroke}} = \frac{L_s}{V_c} + \frac{L_s}{V_r} = \frac{L_s}{V_c}\left(1 + \frac{1}{R_t}\right), \qquad N_s = \frac{1}{t_{\text{stroke}}}, \qquad t_m = \frac{W_{\text{eff}}}{f}, t_{\text{stroke}}$$

$$\text{MRR}_c = V_c f d, \qquad P_c = u \cdot \text{MRR}_c, \qquad P_m = \frac{P_c}{\eta_m}$$

Older US board references add a $0.025\text{ min/stroke}$ belt-reversal constant: $T = (W/f)[L(1/V_c + 1/V_r) + 0.025]$ ($L$ in $\text{ft}$, $V$ in $\text{fpm}$). Use the kinematic form unless a pause is stated.

![[dbr-04-shaper-quick-return-and-clapper-box.webp|420]]
*Crank-and-slotted-lever quick-return geometry and clapper-box return lift.*

### Broaching

Work length $L_w$, width $w$, roughing depth $H_{\text{rough}}$, rise per tooth $t_c$, pitch $p$, specific energy $u$ ($\text{N/mm}^2$), total teeth $n_{\text{total}}$, speed $V_b$:

$$p \approx 1.75\sqrt{L_w}\text{ (mm)}, \qquad p \approx 0.35\sqrt{L_w}\text{ (in)}, \qquad n_{e,\max} = \left\lceil \frac{L_w}{p} \right\rceil \ge 2\text{ to }3$$

$$n_{\text{rough}} = \left\lceil \frac{H_{\text{rough}}}{t_c} \right\rceil, \qquad F_{\max} = n_{e,\max}, w, t_c, u, \qquad P_b = F_{\max} V_b, \qquad t_b = \frac{n_{\text{total}}, p + L_w}{V_b}$$

![[dbr-05-broach-tooth-geometry-and-saw-set.webp|420]]
*Pull broach progressive tooth zones and power-saw tooth engagement rule.*

## 3. Worked answers

**1. Drilling time, MRR, power, and torque.** Given: $D=24\text{ mm}$, $\theta=118{}^\circ$, $V=28\text{ m/min}$, $f=0.25\text{ mm/rev}$, $u=2.2\text{ W}\cdot\text{s/mm}^3$, $\eta_m=0.80$, $L_{\text{through}}=36\text{ mm}$, $L_{\text{blind}}=30\text{ mm}$ (shoulder). $$N = \frac{1000(28\text{ m/min})}{\pi(24\text{ mm})} = \boxed{371\text{ rpm}}, \qquad v_f = (0.25\text{ mm/rev})(371.36\text{ rpm}) = \boxed{92.8\text{ mm/min}}$$ $$A = \frac{24\text{ mm}}{2\tan 59{}^\circ} = 7.21\text{ mm}, \qquad t_{m,\text{through}} = \frac{36+7.21\text{ mm}}{92.84\text{ mm/min}} = \boxed{27.9\text{ s}}, \qquad t_{m,\text{blind}} = \frac{30\text{ mm}}{92.84\text{ mm/min}} = \boxed{19.4\text{ s}}$$ $$\text{MRR} = \frac{\pi(24\text{ mm})^2}{4}(0.25\text{ mm/rev})(371.36\text{ rpm}) = \boxed{42.0\text{ cm}^3/\text{min}}\ (700.0\text{ mm}^3/\text{s})$$ $$P_c = (2.2\text{ W}\cdot\text{s/mm}^3)(700.0\text{ mm}^3/\text{s}) = \boxed{1.54\text{ kW}}, \qquad P_m = \frac{1.54\text{ kW}}{0.80} = \boxed{1.93\text{ kW}}\ (\boxed{2.58\text{ hp}})$$ $$T = \frac{60(1540\text{ W})}{2\pi(371.36\text{ rpm})} = \boxed{39.6\text{ N}\cdot\text{m}}$$

**2. Reaming setup, tap drill size, and tapping time.** Given: $D_{\text{ream}}=20.0\text{ mm}$, $L=40\text{ mm}$, stock $0.30\text{ mm}$, $V_{\text{drill}}=30\text{ m/min}$, $f_{\text{drill}}=0.20\text{ mm/rev}$, $V_{\text{ream}}=0.60,V_{\text{drill}}$, $f_{\text{ream}}=2,f_{\text{drill}}$, $A_{\text{ream}}=2.0\text{ mm}$; $\text{M16}\times 2.0$ ($L=32\text{ mm}$, $120\text{ rpm}$); $3/4\text{-}10\text{ UNC}$ ($75\%$). $$D_{\text{pre}} = 20.0-0.30 = \boxed{19.70\text{ mm}}, \qquad N_{\text{ream}} = \frac{1000(18.0\text{ m/min})}{\pi(20.0\text{ mm})} = \boxed{286\text{ rpm}}$$ $$t_{\text{ream}} = \frac{40+2.0\text{ mm}}{(0.40\text{ mm/rev})(286.48\text{ rpm})} = \boxed{22.0\text{ s}}, \qquad t_{\text{tap}} = \frac{32\text{ mm}}{(2.0\text{ mm/rev})(120\text{ rpm})} = \boxed{8.00\text{ s}}$$ $$\text{TDS}_{\text{M16}\times 2.0} = 16.0-2.0 = \boxed{14.0\text{ mm}}, \qquad \text{TDS}_{3/4\text{-}10} = 0.750-\frac{75}{76.98(10)} = \boxed{0.653\text{ in}}\ (\approx 21/32\text{ in})$$

**3. Shaper quick-return ratio, pass time, and motor power.** Given: $r=120\text{ mm}$, $C=300\text{ mm}$, $L_s=300\text{ mm}$, $W_{\text{eff}}=200\text{ mm}$, $V_c=18\text{ m/min}$, $f=0.40\text{ mm/stroke}$, $d=2.5\text{ mm}$, $u=1.6\text{ W}\cdot\text{s/mm}^3$, $\eta_m=0.80$. $$\cos(\alpha_r/2) = \frac{120\text{ mm}}{300\text{ mm}} = 0.400 \implies \alpha_r = \boxed{132.8{}^\circ}, \qquad \alpha_c = 360{}^\circ-132.84{}^\circ = \boxed{227.2{}^\circ}$$ $$R_t = \frac{227.16{}^\circ}{132.84{}^\circ} = \boxed{1.71}, \qquad V_r = (1.710)(18\text{ m/min}) = \boxed{30.8\text{ m/min}}$$ $$t_{\text{stroke}} = \frac{0.300\text{ m}}{18\text{ m/min}}+\frac{0.300\text{ m}}{30.78\text{ m/min}} = 0.02641\text{ min}, \qquad N_s = \frac{1}{0.02641\text{ min}} = \boxed{37.9\text{ strokes/min}}$$ $$t_m = \left(\frac{200\text{ mm}}{0.40\text{ mm/stroke}}\right)(0.02641\text{ min}) = \boxed{13.2\text{ min}}, \qquad P_m = \frac{(1.6\text{ W}\cdot\text{s/mm}^3)(300\text{ mm/s})(0.40\text{ mm})(2.5\text{ mm})}{0.80} = \boxed{0.60\text{ kW}}$$

**4. Internal keyway pull broaching.** Given: $w=10\text{ mm}$, $H=4.50\text{ mm}$, $L_w=60\text{ mm}$, $t_c=0.075\text{ mm/tooth}$, $2$ semi-finishing ($0.025\text{ mm/tooth}$), $4$ finishing ($0$ rise), $u=2800\text{ N/mm}^2$, $V_b=6.0\text{ m/min}=0.10\text{ m/s}$. $$p = 1.75\sqrt{60} = 13.56\text{ mm} \implies \boxed{14.0\text{ mm}}, \qquad n_{e,\max} = \left\lceil\frac{60\text{ mm}}{14.0\text{ mm}}\right\rceil = \boxed{5\text{ teeth}}$$ $$n_{\text{rough}} = \left\lceil\frac{4.50-2(0.025)\text{ mm}}{0.075\text{ mm/tooth}}\right\rceil = 60, \qquad n_{\text{total}} = 60+2+4 = \boxed{66\text{ teeth}}$$ $$F_{\max} = (5)(10\text{ mm})(0.075\text{ mm})(2800\text{ N/mm}^2) = \boxed{10.5\text{ kN}}, \qquad P_b = (10.5\text{ kN})(0.10\text{ m/s}) = \boxed{1.05\text{ kW}}$$ $$t_b = \frac{(66)(14.0\text{ mm})+60\text{ mm}}{100\text{ mm/s}} = \boxed{9.84\text{ s}}$$

## 4. Traps

- **Cone approach $A$ on a blind hole:** If depth $L$ is measured to the cylindrical shoulder, $L_{\text{eff}} = L$. Add $A = D/[2\tan(\theta/2)]$ only for through-holes or tip-measured depth.
- **Reaming for position:** A reamer follows the existing axis and improves diameter, roundness, and finish only. Use single-point boring to correct alignment.
- **Spiral reamer hand and withdrawal:** Machine spiral reamers use left-hand spirals to prevent corkscrewing, and must withdraw rotating forward so chips do not chip the lands.
- **Fixed rpm on a larger drill:** Raising $D$ at fixed $N$ increases peripheral speed $V = \pi D N / 1000$ and burns the outer lip corners first.
- **Unequal drill lips:** Unequal lip lengths or angles shift the chisel edge off-center and cut an oversize hole.
- **Shaper versus planer motion:** On a shaper, the tool reciprocates and the table feeds; on a planer, the table reciprocates and the tool head feeds.
- **Inverting the $3:2$ quick-return ratio:** Cutting takes more time ($t_c : t_r = 3:2$), so return speed is higher ($V_r = 1.5,V_c$).
- **Cross-feed timing and clearance:** Cross-feed occurs at the end of the return stroke; shaper and planer tools use smaller clearance ($3{}^\circ$ to $5{}^\circ$) than lathe tools.
- **Single-tooth broaching force and missing $L_w$:** Multiply single-tooth force by all engaged teeth $n_{e,\max} = \lceil L_w / p \rceil$, and add $L_w$ to $n_{\text{total}} p$ for stroke length.
- **Coarse saw blade on thin tubing:** Fewer than 2 to 3 engaged teeth lets the tube wall strip the blade; use 18 to 32 TPI for thin tubing and sheet.
