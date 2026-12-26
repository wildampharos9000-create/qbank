---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Machine Shop Theory
topic: "Machine tools & operations"
drill: mshop-machine-tools-and-operations
board-subject: MD
tags:
  - machine-shop-theory
  - machine-tools
  - reviewer
---

# Machine tools & operations - Reviewer

> [!abstract] What this lesson asks for
> - Cutting wedge angles, ASA tool signature, tool materials, and Taylor tool life ($VT^n=C$).
> - Cutting speed, spindle rpm (SI and US), MRR, cutting force, and motor power.
> - Lathe workholding, turning time, and tailstock taper offset.
> - Twist drill geometry ($118^\circ$), approach allowance, hole-finishing ops, drilling time, and tapping time.
> - Up vs. down milling, approach distance, milling feed/power, and 40:1 dividing head indexing.
> - Shaper quick-return time, broaching, grinding wheel codes, jigs vs. fixtures, gear cutting, and CNC G/M codes.

Full treatment: [[Machine tools & operations]].

## 1. Terms

- **Orthogonal cutting wedge:** Tool shears metal into chips ($t_c>t_0$); clearance $\alpha$, lip $\beta$, and rake $\gamma$ satisfy $\alpha+\beta+\gamma=90^\circ$.
- **ASA signature:** Back rake, side rake, end relief, side relief, ECEA, SCEA, nose radius.
- **Chip types:** Continuous (ductile, high speed), discontinuous (brittle, cast iron), built-up edge (low speed, rough finish).
- **Tool materials (low to high hot hardness):** Carbon steel, HSS, cast cobalt (Stellite), cemented carbide, ceramic, CBN, PCD diamond.
- **Cutting fluids:** Soluble oil emulsion (1 oil to 10-20 water) cools general cuts; neat oil lubricates low-speed threading/tapping.
- **Lathe workholding:** 3-jaw universal chuck self-centers round stock; 4-jaw independent chuck handles eccentric or irregular work; faceplates, mandrels, and rests support flat, bored, or slender parts.
- **Hole operations:** Drilling (rough hole), boring (corrects axis drift), reaming (size/finish), counterboring (flat socket-head seat), countersinking (conical seat), spotfacing (flat cast boss), tapping (internal thread).
- **Up vs. down milling:** Up feeds against cutter rotation (lifts work). Down (climb) feeds with rotation (pushes down; needs zero backlash).
- **Reciprocating & broaching:** Shaper reciprocates the tool; planer reciprocates the work table; slotter cuts vertically; broach cuts in one stroke with progressively taller teeth.
- **Grinding care:** Glazing (dull grains, wheel too hard), loading (clogged pores on soft metal), dressing (restores sharpness), truing (restores roundness).
- **Abrasive finishing:** Honing (oscillating sticks, trues bores), lapping (loose slurry, optical flatness), polishing/buffing (luster only).
- **Jig vs. fixture:** Jig holds work and guides the tool with bushings (slip bushings swap drill/reamer). Fixture only locates and holds work via 3-2-1 locating (6 DOF).
- **Gear cutting & CNC:** Form milling (indexing), hobbing (continuous), shaping (internal/shoulder gears). Core codes: `G00` rapid, `G01` linear, `G02`/`G03` CW/CCW arc, `G90`/`G91` abs/inc, `M03`/`M05` spindle CW/stop, `M08`/`M09` coolant on/off, `M30` end/rewind.

| Code (`51 A 46 L 5 V 23`) | Element | Rule |
| :---- | :---- | :---- |
| `A` / `C` | Abrasive | `A` aluminum oxide (steel); `C` silicon carbide (cast iron, carbide) |
| `46` | Grit (8-600) | Coarse = fast removal; fine = smooth finish |
| `L` | Grade (`A`-`Z`) | Hard wheel for soft work; soft wheel for hard work |
| `5` | Structure (1-16) | Open resists loading on soft ductile metals |
| `V` | Bond | `V` vitrified (general); `B`/`R` resinoid/rubber (cut-off) |

![[mto-07-grinding-wheel-marking-centerless.webp|420]]
*ANSI/ISO 5-element grinding wheel code and centerless grinding geometry. Machinery's Handbook; Krar Sec. 13.*

## 2. Formulas

### Cutting geometry and tool life

![[mto-01-cutting-tool-geometry-merchant.webp|420]]
*Orthogonal cutting wedge ($\alpha+\beta+\gamma=90^\circ$) and ASA single-point tool. Groover Ch. 21; MDSP Ref. p. 62.*

$$\alpha+\beta+\gamma=90^\circ,\qquad\text{Lead}=90^\circ-\text{SCEA},\qquad r=\frac{t_0}{t_c}$$

$$VT^n=C,\qquad n=\frac{\ln(V_2/V_1)}{\ln(T_1/T_2)}$$

Symbols: $V$ ($\text{m/min}$), $T$ ($\text{min}$), $n\in[0.08,0.60]$, $C$ ($\text{m/min}$).

### Speeds, feeds, MRR, and power

$$N=\frac{1000V}{\pi D};(\text{SI}),\qquad N=\frac{12V}{\pi D}\approx\frac{4V}{D};(\text{US})$$

$$\text{MRR}\approx 1000Vfd,\qquad P_c=u\cdot\text{MRR}_{\text{s}}=F_c\frac{V}{60},\qquad P_m=\frac{P_c}{\eta_m}$$

SI units: $V$ ($\text{m/min}$), $D,d$ ($\text{mm}$), $f$ ($\text{mm/rev}$), $\text{MRR}_{\text{s}}=\text{MRR}/60$ ($\text{mm}^3/\text{s}$), $u$ ($\text{J/mm}^3$), $P$ ($\text{W}$), $F_c$ ($\text{N}$). US: $V$ ($\text{fpm}$), $D$ ($\text{in.}$). Conversion: $1\text{ hp}=0.7457\text{ kW}$.

### Lathe, drilling, and tapping

![[mto-03-engine-lathe-taper-setup.webp|420]]
*Engine lathe assemblies and tailstock set-over taper geometry. Krar Sec. 10; MDSP Ref. p. 62.*

$$t_m=\frac{L}{fN},\qquad\text{Taper}=\frac{D-d}{l},\qquad S=\frac{L(D-d)}{2l},\qquad\tan\alpha=\frac{D-d}{2l}$$

![[mto-04-twist-drill-geometry-operations.webp|420]]
*Twist drill $118^\circ$ point with approach $A$ and four hole profiles. MDSP Ref. p. 62; Krar Sec. 9.*

$$A=\frac{D}{2\tan(\theta/2)}\approx 0.30D;(\theta=118^\circ),\qquad t_m=\frac{L+A}{fN},\qquad t_{\text{tap}}=\frac{L}{pN}$$

Here $S$ uses total bar length $L$ and taper length $l$; tap pitch $p=25.4/\text{TPI}$ ($\text{mm/rev}$); metric tap drill $\text{TDS}\approx D-p$.

### Milling, indexing, and shaping

![[mto-05-up-vs-down-milling-indexing.webp|420]]
*Up (conventional) vs. down (climb) milling chip thickness and force directions. Groover Ch. 22; Krar Sec. 11.*

$$f_m=f_tn_tN,\qquad t_m=\frac{L+A+O}{f_m},\qquad\text{MRR}=Wdf_m$$

Slab $A=\sqrt{d(D-d)}$; centered face $A=D/2$. Dividing head (40:1): $T=40/N_{\text{div}}=\theta/9^\circ$.

![[mto-06-shaper-quick-return-broach.webp|420]]
*Horizontal shaper quick-return mechanism and progressive broach profile. Chapman Pt. 2; Groover Ch. 22.*

$$t_{\text{stroke}}=\frac{L_s}{V_c}+\frac{L_s}{V_r},\qquad N_s=\frac{1}{t_{\text{stroke}}},\qquad t_m=\left(\frac{W}{f}\right)t_{\text{stroke}}$$

Here $L_s$ ($\text{m}$) includes approach and overtravel; $W$ ($\text{mm}$); $f$ ($\text{mm/stroke}$).

## 3. Worked answers

**1. Wedge angle & Taylor.** Given $\alpha=6^\circ$, $\beta=74^\circ$; $(V_1,T_1)=(30\text{ m/min},80\text{ min})$, $(V_2,T_2)=(60,8)$. $\gamma=90^\circ-6^\circ-74^\circ=\boxed{10^\circ}$ $n=\ln(60/30)/\ln(80/8)=\boxed{0.3010}$ $C=30(80)^{0.3010}=\boxed{112.20\text{ m/min}}$ $V_3=112.20/4^{0.3010}=\boxed{73.92\text{ m/min}}$ ($T_3=4\text{ min}$) $T_4=(112.20/45)^{1/0.3010}=\boxed{20.80\text{ min}}$ ($V_4=45\text{ m/min}$)

**2. Speed, MRR, force & power.** Given $D=80\text{ mm}$, $V=45\text{ m/min}$, $f=0.25\text{ mm/rev}$, $d=3.0\text{ mm}$, $u=2.4\text{ J/mm}^3$, $\eta_m=0.80$; US: $D=6\text{ in.}$, $V=50\text{ fpm}$. $N=1000(45)/(\pi\cdot80)=\boxed{179.05\text{ rpm}}$ $\text{MRR}=1000(45)(0.25)(3.0)=\boxed{33{,}750\text{ mm}^3/\text{min}}=562.50\text{ mm}^3/\text{s}$ $P_c=(2.4)(562.50)=1350\text{ W}=\boxed{1.350\text{ kW}}$ $F_c=1350/(45/60)=\boxed{1800\text{ N}}$ $P_m=1.350/0.80=\boxed{1.688\text{ kW}}=\boxed{2.26\text{ hp}}$ $N_{\text{US}}=12(50)/(\pi\cdot6)=\boxed{31.83\text{ rpm}}$

**3. Turning time & taper offset.** (a) $D=50\text{ mm}$, $L=100\text{ mm}$, $V=36\text{ m/min}$, $f=0.40\text{ mm/rev}$. (b) $L=300\text{ mm}$, $l=120\text{ mm}$, $D=48\text{ mm}$, $d=36\text{ mm}$. $N=1000(36)/(\pi\cdot50)=229.18\text{ rpm}$ $t_m=100/(0.40\cdot229.18)=1.0908\text{ min}=\boxed{65.45\text{ s}}$ $\text{Taper}=(48-36)/120=0.100\text{ mm/mm}=\boxed{1:10}$ $S=300(48-36)/(2\cdot120)=\boxed{15.00\text{ mm}}$ $\alpha=\arctan(12/240)=\boxed{2.86^\circ}$

**4. Drilling & tapping time.** (a) $D=20\text{ mm}$, $L=25\text{ mm}$, $118^\circ$ drill, $V=30\text{ m/min}$, $f=0.20\text{ mm/rev}$. (b) $L=90\text{ mm}$, $6\text{ TPI}$, $N=60\text{ rpm}$. $N=1000(30)/(\pi\cdot20)=477.46\text{ rpm}$ $A=20/(2\tan 59^\circ)=6.01\text{ mm},\quad L_{\text{eff}}=25+6.01=31.01\text{ mm}$ $t_m=31.01/(0.20\cdot477.46)=0.3247\text{ min}=\boxed{19.48\text{ s}}$ $p=25.4/6=4.2333\text{ mm/rev}$ $t_{\text{tap}}=90/(4.2333\cdot60)=0.3543\text{ min}=\boxed{21.26\text{ s}}$

**5. Slab milling & indexing.** (a) $L=500\text{ mm}$, $W=100\text{ mm}$, $d=5\text{ mm}$, $D=120\text{ mm}$, $n_t=10$, $V=30\text{ m/min}$, $f_t=0.15\text{ mm/tooth}$, $u=2.8\text{ J/mm}^3$, $\eta_m=0.80$. (b) 40:1 head for 36 divisions and $38^\circ40'$. $N=1000(30)/(\pi\cdot120)=79.58\text{ rpm}$ $f_m=(0.15)(10)(79.58)=119.37\text{ mm/min}$ $A=\sqrt{5(120-5)}=23.98\text{ mm}$ $t_m=(500+23.98)/119.37=\boxed{4.39\text{ min}}$ $\text{MRR}_{\text{s}}=(100)(5)(119.37)/60=994.7\text{ mm}^3/\text{s}$ $P_c=(2.8)(994.7)=\boxed{2.785\text{ kW}},\quad P_m=2.785/0.80=\boxed{3.482\text{ kW}}$ $T_{36}=40/36=1\frac{2}{18}\implies\boxed{\text{1 turn + 2 holes, 18-hole circle}}$ $T_{38^\circ40'}=(38+40/60)/9=4\frac{8}{27}\implies\boxed{\text{4 turns + 8 holes, 27-hole circle}}$

**6. Shaper time.** Given $L_w=250\text{ mm}$, allowance $50\text{ mm}$, $W=180\text{ mm}$, $V_c=15\text{ m/min}$, ratio $3:2$ ($V_r=22.5\text{ m/min}$), $f=0.50\text{ mm/stroke}$, 2 passes. $L_s=250+50=300\text{ mm}=0.300\text{ m}$ $t_{\text{stroke}}=0.300/15+0.300/22.5=0.03333\text{ min/stroke}$ $N_s=1/0.03333=\boxed{30.0\text{ strokes/min}}$ $t_{1\text{ pass}}=(180/0.50)(0.03333)=\boxed{12.00\text{ min}}$ $t_{2\text{ passes}}=2(12.00)=\boxed{24.00\text{ min}}$

## 4. Traps

- **Lead angle vs. side rake:** Lead angle is $90^\circ-\text{SCEA}$; side rake is a face slope.
- **Negative rake:** HSS uses positive rake; carbides and ceramics use negative rake to load the edge in compression.
- **Diamond (PCD) on steel:** Never use PCD on ferrous steels (carbon diffuses into hot iron); use CBN.
- **Knurling:** Cold-forms ridges without chips and slightly increases diameter.
- **Reaming vs. boring:** Reaming fixes size/finish, not location; boring fixes axis drift. Never turn a reamer backward.
- **Drill angle:** $118^\circ$ included point angle equals $59^\circ$ per lip.
- **Through-hole approach $A$:** Omitting $A\approx 0.30D$ underestimates thin-plate time by 20% to 35%.
- **Tailstock offset length:** $S=L(D-d)/(2l)$ uses total center-to-center length $L$, not taper length $l$.
- **Milling units:** Use $f_m=f_tn_tN$ in $t_m$; divide $\text{mm}^3/\text{min}$ by 60 before multiplying by $u$.
- **Shaper vs. planer & ratio:** Shaper moves tool; planer moves table. For 3:2, return is faster ($V_r=1.5V_c$). Include approach/overtravel in $L_s$.
- **Wheel grade & coolant:** Hard wheel for soft work; soft wheel for hard work. Soluble oil is 1 oil to 10-20 water.
- **Form-relieved cutters:** Reground on the front face of teeth, never on the outer periphery.
