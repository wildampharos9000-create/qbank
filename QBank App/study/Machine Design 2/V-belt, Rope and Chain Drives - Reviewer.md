---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Machine Design 2
topic: "Belts, chains & wire ropes"
drill: md2-vbelt-rope-chain
board-subject: MD
tags:
  - machine-design-2
  - reviewer
  - v-belts
  - wire-ropes
  - chains
---

# V-belt, Rope and Chain Drives - Reviewer

> [!abstract] What this lesson asks for
> - V-belt sections A to E, pitch-length additions, matching grades, and groove wedging.
> - V-belt and fibre-rope tensions, belt count, pitch length, exact centre distance, and max-power speed.
> - Wire rope constructions, lays, preforming, sheave ratios, fasteners, and Khurmi vs. Faires hoisting FS.
> - ANSI roller chain numbering, exact pitch diameter, link count, centre distance, chordal action, and chain sizing.

Full treatment, derivations, and every worked step: [[V-belt, Rope and Chain Drives]].

## 1. Terms

- **V-belt:** Endless trapezoidal cord-and-rubber belt for short centres. Included angle is $30^\circ$ to $40^\circ$; pulley groove angle is $32^\circ$ to $38^\circ$. Power transfers by flank wedging with bottom clearance; if one belt in a set breaks, replace the whole matched set.
- **V-belt designation and pitch length:** Section letter plus nominal inside length (`A-914-50` IS 2494, or `A-60` US inches). Pitch length equals inside length plus $36\text{ mm}$ (A), $43\text{ mm}$ (B), $56\text{ mm}$ (C), $79\text{ mm}$ (D), or $92\text{ mm}$ (E). Grade `50` is standard; each unit shifts pitch length by $2.5\text{ mm}$.
- **V-flat drive:** V-belts on a small grooved sheave and a large flat pulley, used in flat-to-V conversions where the large wheel already has a wide wrap arc.
- **Fibre rope drive:** Hemp, manila, or cotton ropes ($38$ to $50\text{ mm}$, specified by girth) wedged in $45^\circ$ grooves for centres up to $60\text{ m}$ (flat belts $8\text{ m}$, wire ropes $150\text{ m}$). Hemp and manila are dressed with tar, tallow, or graphite against internal abrasion and moisture.

![[15.6-01-v-belt-and-groove.webp|420]]
*Fig. 20.1. V-belt cross-section and V-grooved pulley with groove angle $2\beta$, pitch line, and face width $B$. (Khurmi Ch. 20, p. 728)*

- **Wire rope construction:** Cold-drawn steel wires ($1200$ to $2400\text{ MPa}$; smaller wire gives higher tensile strength) twisted into strands around a hemp, jute, asbestos, or steel core (IWRC). Asbestos or wire cores resist heat and drum crushing. Wire ropes rest on the rounded groove bottom so steel strands are not crushed.
- **Wire rope lay and preforming:** **Regular (cross) lay** twists wires opposite to strands to resist kinking and spinning (most common). **Lang's (parallel) lay** twists both the same way for better wear resistance and flexibility, but spins under free load and requires guide ways. **Preformed** strands are helically shaped before assembly so cut ropes do not fly apart.
- **Wire rope designations:** $6\times 7$ coarse haulage; $6\times 19$ standard hoisting; $6\times 37$ and $8\times 19$ extra flexible (small sheaves, cranes, high-speed elevators).

![[15.6-05-wire-rope-lays.webp|420]]
*Fig. 20.8. Wire rope lays: (a) regular lay, (b) Lang's lay, and (c) composite lay. (Khurmi Ch. 20, p. 745)*

- **Chain drive:** Positive, zero-slip drive (efficiency up to $98\%$, centres up to $8\text{ m}$, ratios $8$ to $10$) with lower radial shaft load than belts.
- **Chain classes:** Hoisting ($\le 0.25\text{ m/s}$), malleable cast-iron conveyor ($\le 2\text{ m/s}$), **bush roller** (pins, bushes, free-turning rollers, simplex/duplex/triplex, $\le 20\text{ m/s}$ enclosed), and **silent (inverted-tooth)** (angled flanks ride outward to self-compensate for pitch stretch, $\le 40\text{ m/s}$).
- **ANSI roller chain numbering:** Drop the last digit ($0$ standard roller, $1$ lightweight, $5$ rollerless) and divide by $8$ for pitch in inches (No. 60 $= 3/4\text{ in}$; No. 80 $= 1\text{ in}$).
- **Chordal action:** Polygon wrapping makes the effective sprocket radius oscillate between $d/2$ and $(d/2)\cos(\theta/2)$ once per tooth.

>
> [!tip] Quick fact V-belt limits: $5$ to $50\text{ m/s}$, V.R. $\le 10$, life $3$ to $5$ years. Wire rope splicing cuts strength by $25$ to $30\%$; fastener efficiencies: zinc socket $100\%$, thimble with tucks or offset clips $90\%$, regular thimble with clips $85\%$, three-bolt clamps $75\%$. Chain lubrication: Type I manual ($\le 300\text{ fpm}$), II drip ($\le 1300$), III oil bath ($\le 2300$), IV oil stream ($> 2300\text{ fpm}$).

## 2. Formulas

### V-belts and fibre ropes

![[15.6-02-v-belt-reactions.webp|420]]
*Fig. 20.2. Free-body section of a V-belt in a groove of angle $2\beta$ showing side reactions $R_1$. (Khurmi Ch. 20, p. 730)*

$$\frac{T_1}{T_2}=e^{\mu\theta\operatorname{cosec}\beta} \qquad P_{\text{belt}}=(T_1-T_2)v \qquad P=nP_{\text{belt}}$$

$$T_C=mv^2 \qquad T=\sigma A=T_1+T_C \qquad v_{\max}=\sqrt{\frac{T}{3m}}\quad\left(T_C=\frac{T}{3},;T_1=\frac{2T}{3}\right)$$

- $\beta$ = half groove angle; $\theta=\pi-2\arcsin[(d_2-d_1)/(2x)]$ in radians on small pulley; $m=A\rho$ ($\text{kg/m}$); $v$ ($\text{m/s}$); tensions in $\text{N}$.
- Pulley face width: $B=(n-1)e+2f$. Fibre rope sheave: $D=40d$ proper ($36d$ min.), $\le 24$ grooves.
- Exact V-belt centre distance from stock pitch length $L$: $C=\dfrac{B_{\text{len}}+\sqrt{B_{\text{len}}^2-32(D_2-D_1)^2}}{16}$, where $B_{\text{len}}=4L-6.28(D_2+D_1)$. Min. $C=\max[(D_1+D_2)/2+D_1,;D_2]$.
- Catalog V-belt count (Faires/PSME): $n=(N_{sf}\times\text{hp})/(K_\theta K_L\times\text{rated hp})$, rounded up.

### Wire ropes

![[15.6-12-wire-rope-hoist-loads.webp|420]]
*Fig. 20.11. Hoisting wire rope over head sheave $D$ and effective load cases against breaking load $W_u$. (Khurmi Ch. 20, pp. 749-752)*

$$\sigma_d=\frac{W+w}{A} \qquad \sigma_b=\frac{E_r d_w}{D} \qquad W_b=\frac{E_r d_w A}{D} \qquad W_a=\frac{W+w}{g}a \quad\left(a=\frac{v}{60t}\right) \qquad W_{st}=2(W+w)$$

- Khurmi SI ($E_r=84\text{ GPa}$ steel, $77\text{ GPa}$ wrought iron): $W_{\text{work}}=W+w+W_b$, $W_{\text{acc}}=W_{\text{work}}+W_a$, $W_{\text{start}}=W_{st}+W_b$, $\text{FS}=W_u/W_{\text{eff}}$.
- Faires US: $\sigma_b=ED_w/D_s$ with solid-wire $E=30\times 10^6\text{ psi}$ ($E_r=12\times 10^6\text{ psi}$ for stretch $\delta=FL/(A_mE_r)$), static $N=(F_u-F_b)/F_t$.
- $6\times 19$ SI rules ($d$ in $\text{mm}$, $1800\text{ MPa}$ wire): $W_u=595d^2\text{ N}$, $w_{\text{unit}}=0.0363d^2\text{ N/m}$, $d_w=0.063d$, $A=0.38d^2$. Preferred/min. sheave $D$: $6\times 7$ ($72d/42d$), $6\times 19$ ($45d/30d$; hoists $100d/60d$), $6\times 37$ ($27d/18d$).
- Elevator traction drive: $F_1/F_2=e^{f\theta}$ ($f=0.12$ dry iron/steel, $0.235$ wood, $0.495$ rubber/leather).

### Chain drives

![[15.6-06-chain-terms.webp|420]]
*Fig. 21.2. Chain pitch $p$ as a chord of pitch circle $D$, pitch angle $\theta=360^\circ/T$. (Khurmi Ch. 21, p. 761)*

$$D=p\operatorname{cosec}\left(\frac{180^\circ}{T}\right) \qquad D_o=D+0.8d_1 \qquad \text{V.R.}=\frac{N_1}{N_2}=\frac{T_2}{T_1} \qquad v=\frac{\pi DN}{60}\approx\frac{TpN}{60}$$

$$K=\frac{T_1+T_2}{2}+\frac{2x}{p}+\left(\frac{T_2-T_1}{2\pi}\right)^2\frac{p}{x} \qquad L=Kp$$

$$x=\frac{p}{4}\left[K-\frac{T_1+T_2}{2}+\sqrt{\left(K-\frac{T_1+T_2}{2}\right)^2-8\left(\frac{T_2-T_1}{2\pi}\right)^2}\right]$$

$$W=\frac{P}{v}+mv^2+kmgx \qquad K_S=K_1K_2K_3 \qquad P_{\text{design}}=PK_S \qquad \text{FS}=\frac{W_B}{W}$$

- Round $K$ up to an even integer; subtract $2$ to $5\text{ mm}$ from $x$ for sag (target $30p$ to $50p$).
- Quick breaking load ($p$ in $\text{mm}$): $W_B\approx 106p^2\text{ N}$ (roller); $106p\text{ N/mm}$ width (silent).
- Service factors: $K_1$ ($1.0$ constant, $1.25$ mild, $1.5$ heavy shock), $K_2$ ($0.8$ continuous, $1.0$ drop, $1.5$ periodic), $K_3$ ($1.0/1.25/1.5$ for $8/16/24\text{ h/day}$).
- Max pitch (Faires): $p\le(900/n)^{2/3}$ ($p$ in inches, $n$ r.p.m.).
- Chordal speed: $v_{\min}=v_{\max}\cos(\theta/2)$ ($4\%$ at $11$ teeth, $1.6\%$ at $17$, $1\%$ at $24$). Min. pinion teeth: $17$ (moderate), $21$ (high speed).

![[15.6-11-chordal-action.webp|420]]
*Fig. 21.11. Chordal action: link AB at radius $d/2$ in (a) and $(d/2)\cos(\theta/2)$ in (b). (Khurmi Ch. 21, p. 769)*

## 3. Worked answers

### 1. Number of V-belts and length (Khurmi Ex. 20.1)

Given: $P=90\text{ kW}$, $N_1=750\text{ r.p.m.}$, $N_2=250\text{ r.p.m.}$, $d_2=1.0\text{ m}$, $x=1.75\text{ m}$, $v=1600\text{ m/min}$, $A=375\text{ mm}^2$, $\rho=1000\text{ kg/m}^3$, $\sigma=2.5\text{ MPa}$, $2\beta=35^\circ$, $\mu=0.25$.

- $d_1=(1.0\text{ m})(250/750)=0.3333\text{ m}$; $\sin\alpha=(1.0-0.3333)/(2\times 1.75)=0.1905 \implies \alpha=10.98^\circ$
- $\theta=180^\circ-2(10.98^\circ)=158.04^\circ=2.758\text{ rad}$; $\beta=17.5^\circ$
- $v=1600/60=26.67\text{ m/s}$; $m=(375\times 10^{-6}\text{ m}^2)(1000\text{ kg/m}^3)=0.375\text{ kg/m}$
- $T_C=(0.375)(26.67)^2=266.7\text{ N}$; $T=(2.5\text{ MPa})(375\text{ mm}^2)=937.5\text{ N}$; $T_1=937.5-266.7=670.8\text{ N}$
- $T_1/T_2=e^{0.25(2.758)/\sin 17.5^\circ}=9.906 \implies T_2=67.7\text{ N}$
- $P_{\text{belt}}=(670.8-67.7\text{ N})(26.67\text{ m/s})=16.08\text{ kW}$; $n=90/16.08=5.60 \implies \boxed{6\text{ belts}}$
- $L=\frac{\pi}{2}(1.0+0.3333)+2(1.75)+\frac{(1.0-0.3333)^2}{4(1.75)}=\boxed{5.66\text{ m}}$

### 2. Fibre rope pulley at maximum power (Khurmi Ex. 20.6)

Given: $D=3.6\text{ m}$, $n=15$, $2\beta=45^\circ$, $\theta=170^\circ=2.967\text{ rad}$, $\mu=0.28$, $T=960\text{ N}$, $m=1.5\text{ kg/m}$.

- $v=\sqrt{960/(3\times 1.5)}=14.61\text{ m/s}$; $N=60(14.61)/(\pi\times 3.6)=\boxed{77.5\text{ r.p.m.}}$[^1]
- $T_1=\frac{2}{3}(960\text{ N})=640\text{ N}$; $T_1/T_2=e^{0.28(2.967)/\sin 22.5^\circ}=8.766 \implies T_2=73.0\text{ N}$
- $P=15(640-73.0\text{ N})(14.61\text{ m/s})=\boxed{124.2\text{ kW}}$

### 3. Rope tensions on the point of slipping (Khurmi Ex. 20.7)

Given: $n=10$, $v=1500/60=25\text{ m/s}$, $P=115\text{ kW}$, $\theta=\pi\text{ rad}$, $2\beta=45^\circ$, $\mu=0.2$, $m=0.6\text{ kg/m}$.

- $T_1-T_2=115,000/(10\times 25)=460\text{ N}$; $T_1/T_2=e^{0.2\pi/\sin 22.5^\circ}=5.165$
- $T_2=460/(5.165-1)=110.4\text{ N}$; $T_1=460+110.4=570.4\text{ N}$; $T_C=0.6(25)^2=375.0\text{ N}$
- $T_{t1}=570.4+375.0=\boxed{945.4\text{ N}}$; $T_{t2}=110.4+375.0=\boxed{485.4\text{ N}}$

### 4. Mine-hoist wire rope design (Khurmi Ex. 20.10)

Given: $W=55\text{ kN}$, depth $300\text{ m}$, $v=500\text{ m/min}$ in $t=10\text{ s}$; $6\times 19$ rope ($W_u=595d^2\text{ N}$, $w_{\text{unit}}=0.0363d^2\text{ N/m}$, $d_w=0.063d$, $A=0.38d^2$, $D=100d$, $E_r=84\text{ GPa}$).

- Working FS for $300$ to $600\text{ m}$ is $7$; use design FS $=15$: $W_{\text{des}}=15(55,000\text{ N})=825,000\text{ N}$
- $595d^2=825,000 \implies d=37.24\text{ mm} \implies \boxed{d=38\text{ mm}}$ ($D=3800\text{ mm}$, $d_w=2.394\text{ mm}$, $A=548.7\text{ mm}^2$)
- $w=0.0363(38)^2(300)=15,725\text{ N}$; $W_b=(84,000\text{ MPa})(2.394\text{ mm})(548.7\text{ mm}^2)/(3800\text{ mm})=29,038\text{ N}$
- $a=500/(60\times 10)=0.8333\text{ m/s}^2$; $W_a=(70,725/9.81)(0.8333)=6008\text{ N}$; $W_{st}=2(70,725)=141,450\text{ N}$
- $W_{\text{work}}=99,763\text{ N}$, $W_{\text{acc}}=105,771\text{ N}$, $W_{\text{start}}=170,488\text{ N}$
- Against $W_{\text{des}}=825,000\text{ N}$: $\boxed{\text{FS}_{\text{work}}=8.27}$, $\boxed{\text{FS}_{\text{acc}}=7.80}$, $\boxed{\text{FS}_{\text{start}}=4.84}$[^2]

### 5. Roller chain drive for a compressor (Khurmi Ex. 21.1)

Given: $P=15\text{ kW}$, $N_1=1000\text{ r.p.m.}$, $N_2=350\text{ r.p.m.}$, $x_{\min}=500\text{ mm}$, $16\text{ h/day}$, heavy shock, drop lubrication.

- $\text{V.R.}=1000/350=2.86\approx 3 \implies T_1=25$; $T_2=25(1000/350)=71.4 \implies \boxed{T_2=72\text{ teeth}}$
- $K_S=(1.5)(1.0)(1.25)=1.875$; $P_{\text{design}}=15(1.875)=28.13\text{ kW} \implies \boxed{\text{duplex 12B}}$ ($p=19.05\text{ mm}$, $W_B=57.8\text{ kN}$)
- $d_1=19.05/\sin(180^\circ/25)=152.0\text{ mm}$; $d_2=19.05/\sin(180^\circ/72)=436.7\text{ mm}$
- $v=\pi(0.1520\text{ m})(1000)/60=7.958\text{ m/s}$; $W=15,000/7.958=1885\text{ N}$; $\text{FS}=57,800/1885=\boxed{30.7}$[^3]
- $x=30(19.05)-4=\boxed{567.5\text{ mm}}$; $K=\frac{25+72}{2}+\frac{2(567.5)}{19.05}+\left(\frac{72-25}{2\pi}\right)^2\frac{19.05}{567.5}=109.96 \implies \boxed{110\text{ links}}$
- $L=110(19.05\text{ mm})=\boxed{2.096\text{ m}}$

## 4. Traps

- **Full groove angle used as $\beta$:** Given angles of $32^\circ$ to $38^\circ$ (V-belt) and $45^\circ$ (fibre rope) are included angles $2\beta$; halve them before taking $\operatorname{cosec}\beta$.
- **Degrees inside the exponential:** Wrap angle $\theta$ in $e^{\mu\theta\operatorname{cosec}\beta}$ must be in radians on the smaller pulley.
- **Groove bottom contact:** V-belts and fibre ropes wedge on the sidewalls with bottom clearance; wire ropes rest on the rounded groove bottom.
- **Khurmi vs. Faires wire-rope FS:** Khurmi uses $E_r=84\text{ GPa}$ with $W_b$ in the denominator ($W_u/(W+w+W_b)$); Faires uses $E=30\times 10^6\text{ psi}$ with $F_b$ subtracted in the numerator ($(F_u-F_b)/F_t$).
- **Missing hanging rope weight or start doubling:** Include full depth in $w$, convert $v$ from $\text{m/min}$ to $\text{m/s}$ before dividing by $t$, and check $W_{st}=2(W+w)$ as the governing lowest FS.
- **Arc instead of chord for chain pitch diameter:** Always use $D=p\operatorname{cosec}(180^\circ/T)$, not $Tp/\pi$.
- **Link and tooth parity:** Round link count $K$ up to an even integer to avoid a weak offset link, and pick an odd pinion tooth count ($T_1\ge 17$ moderate, $\ge 21$ high speed) for even wear.

[^1]: Khurmi rounds $v$ early and prints $76.8\text{ r.p.m.}$

[^2]: Using the full $38\text{ mm}$ breaking load $595(38)^2=859.2\text{ kN}$ gives $\text{FS}=8.61$, $8.12$, and $5.04$.

[^3]: Khurmi transposes $15,000/7.958=1885\text{ N}$ as $1.844\text{ kN}$ and uses $W_B=59\text{ kN}$ instead of its Table 21.1 value of $57.8\text{ kN}$, printing $\text{FS}=32$.
