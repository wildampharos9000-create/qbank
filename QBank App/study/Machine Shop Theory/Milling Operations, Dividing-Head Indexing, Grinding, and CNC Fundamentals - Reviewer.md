---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Machine Shop Theory
topic: "Machine tools & operations"
drill: mshop-milling-operations-dividing-head
board-subject: MD
tags:
  - machine-shop-theory
  - milling
  - dividing-head-indexing
  - grinding
  - abrasive-finishing
  - cnc-machining
  - reviewer
---
# Milling Operations, Dividing-Head Indexing, Grinding, and CNC Fundamentals - Reviewer

> [!abstract] What this lesson asks for
> - Identify milling machine types, cutter resharpening, up vs. down milling, and milling operations.
> - Compute milling rpm, table feed rate, approach distance, machining time, MRR, and motor power.
> - Set up 40:1 Brown & Sharpe dividing-head indexing (direct, simple, angular, compound, differential) and helical gears.
> - Decode the 5-element ANSI/ISO wheel code, apply the grade rule, and compute wheel rpm, MRR, $G$-ratio, and centerless feed.
> - Distinguish grinders, superfinishing, jigs vs. fixtures (3-2-1 locating), gear cutting, CNC BLU, axes, and G/M codes.

Full treatment and derivations: [[Milling Operations, Dividing-Head Indexing, Grinding, and CNC Fundamentals]].

## 1. Terms

- **Milling machines:** **Column-and-knee** mills stack knee ($Z$), saddle ($Y$), and table ($X$). **Plain horizontal** uses an **overarm** and **arbor support**; **universal horizontal** adds a $\pm 45^\circ$ swiveling table for helical cuts (typical motor 11 to 15 kW); **vertical** holds the spindle vertical. **Planer-type (bed-type)** uses a fixed bed for **heavy-duty** cuts.
- **Cutters:** HSS end mills run near **62 HRC**. **Profile-sharpened** cutters are ground on the flank on a **tool and cutter grinder**; **form-relieved** cutters (gear, radius) are ground only on the **front face of the teeth**. Helical teeth reduce chatter.
- **Up vs. down milling:** **Up (conventional)** cuts opposite to feed; chip goes zero-to-max (rubbing at entry), force lifts work, safe with backlash, preferred on hard scale, highest chatter with straight teeth. **Down (climb)** cuts with feed; chip goes max-to-zero, force seats work for better finish and tool life, needs a **backlash eliminator** or CNC ballscrew. Full-width face milling combines both.

![[mgc-02-up-vs-down-milling-mechanics.webp|420]]
*Up (conventional) versus down (climb) milling mechanics.*

- **Milling operations:** **Plain (slab)** (flat horizontal), **face** (flat perpendicular to spindle), **end** (slots, keyways, pockets), **straddle** (two side cutters for two parallel opposite faces), **gang** (two+ different cutters for stepped profiles), **form** (form-relieved contour), **saw/slitting** (narrow slots), **angular** (dovetails), **abreast** (row of identical parts), **helical** (swiveled table geared to dividing head).
- **Dividing head (40:1):** Single-start worm and 40-tooth wheel; 1 crank turn $= 9^\circ = 540'$. **Direct** disengages worm (24/30/36-hole plate); **simple** locks plate ($40/N_{\text{div}}$); **angular** indexes $\theta$; **compound** uses two crank moves on two circles; **differential** unlocks plate and drives it via change gears for primes.
- **Grinding and ANSI/ISO code:** High-speed ($25$ to $35\,\text{m/s}$) negative-rake micro-cutting ($\approx 10\times$ milling specific energy; accuracy $\approx 0.0025\,\text{mm}$, $R_a = 0.2$ to $0.8\,\mu\text{m}$). Size: $D_s \times T_s \times H$ (OD $\times$ width $\times$ bore). In `51 A 46 L 5 V 23` (skip prefix `51`, suffix `23`): (1) **Abrasive:** `A` aluminum oxide (high-tensile steel), `C` silicon carbide (cast iron, brass, aluminum, carbides), `D` diamond (carbides/ceramics, 5000–6000 fpm), `B` CBN (steel $> 50\,\text{HRC}$); (2) **Grit:** coarse 10–24, medium 30–60, fine 70–180, very fine 220–600; (3) **Grade:** `A` softest to `Z` hardest (**soft grade for hard work**, **hard grade for soft work**); (4) **Structure:** `1` densest to `16` open; (5) **Bond:** `V` vitrified (clay + water, most common), `B` resinoid, `R` rubber (regulating wheels), `E` shellac, `S` silicate (cool wet edge grinding), `M` metal.

![[mgc-05-grinding-wheel-marking-code.webp|420]]
*ANSI/ISO 5-element wheel code and sharp, glazed, and loaded grains.*

- **Wheel care:** **Glazing** is shiny grain dulling (too hard, fine, or fast); **loading** is pore clogging with soft chips. **Dressing** exposes sharp grains; **truing** restores concentricity; **balancing** stops chatter. Fluid cuts friction, flushes chips, and prevents burn.
- **Grinders and superfinishing:** **Surface** (magnetic chuck), **plain cylindrical** (loose centers cause out-of-roundness), **internal** (wheel and work rotate opposite), **universal** (external/internal), **snagging** (casting fins), **fluting** (drill/tap grooves; taps ground in flutes; tool bits oilstoned). **Centerless** supports work above centerline on an angled blade between grinding wheel and tilted rubber regulating wheel (through-feed, in-feed, end-feed). **Honing** uses bonded sticks ($< 0.125\,\text{mm}$) for cross-hatch bores; **lapping** uses loose slurry on a **softer lap** ($R_a < 0.1\,\mu\text{m}$); **superfinishing** oscillates a fine stone; **polishing** removes scratches; **buffing** gives mirror luster.
- **Jigs, fixtures, gears, CNC:** A **jig** locates work and **guides the tool** (drill/slip bushings); a **fixture** locates without guiding. **3-2-1 locating** constrains 6 DOF. **Hobbing** generates external gears; **Fellows shaping** cuts **internal gears**. **Open-loop** CNC uses steppers; **closed-loop** uses servos with encoders/scales. **MDI** is Manual Data Input. Right-Hand Rule puts $+Z$ along spindle away from work. Codes: `G00` rapid, `G01` linear, `G02/03` CW/CCW arc, `G04` dwell, `G17/18/19` $XY/XZ/YZ$, `G20/21` in./mm, `G28` home, `G40/41/42` cutter comp, `G43` tool length, `G54` work zero, `G81/83/80` drill/peck/cancel, `G90/91` absolute/incremental, `M00/01` stop, `M03/04/05` spindle CW/CCW/stop, `M06` tool change, `M08/09` coolant, `M30` end/rewind.

![[mgc-07-cnc-axes-closed-loop-gcode.webp|420]]
*VMC right-hand axes, closed-loop feedback, and Worked Example 6 contour.*

## 2. Formulas

**Milling.** $V$ ($\text{m/min}$ or $\text{fpm}$), $D$ ($\text{mm}$ or $\text{in.}$), $N$ ($\text{rpm}$), $f_t$ (feed/tooth), $n_t$ (teeth), $f_m$ (table feed), $L,W,d,A,O$, $u$ ($\text{J/mm}^3$), $K_p$ ($\text{hp}/(\text{in.}^3/\text{min})$), $\eta_m$ ($0.75$–$0.85$):

$$N=\frac{1000V}{\pi D}\text{ (SI)} \qquad N=\frac{12V}{\pi D}\approx\frac{4V}{D}\text{ (US)} \qquad f_m=f_t n_t N$$

Arbor rule: $D\approx 2.5d_{\text{arbor}}\text{ to }3d_{\text{arbor}}$. Empirical US teeth ($D,d$ in in., helix $A$): $T=\frac{12.6D\cos A}{D+4d}$.

![[mgc-03-milling-approach-geometry.webp|420]]
*Approach distance $A$ for slab milling (left) and centered face milling (right).*

$$A_{\text{slab}}=\sqrt{d(D-d)} \qquad A_{\text{face,min}}=\frac{1}{2}\left(D-\sqrt{D^2-W^2}\right) \qquad A_{\text{face,full}}=\frac{D}{2}$$

$$t_m=\frac{L+A+O}{f_m} \qquad \text{MRR}=Wdf_m \qquad P_c=u\left(\frac{\text{MRR}}{60}\right)\text{ (W)} \qquad P_m=\frac{P_c}{\eta_m}$$

US power: $\text{hp}_c=K_p\cdot\text{MRR}$, $\text{hp}_m=\text{hp}_c/\eta_m$ ($1\,\text{hp}=0.7457\,\text{kW}$). Keyway shortcut without $D,d$: $A=O=0$.

**Dividing head (40:1 B&S).** P1 (15–20), P2 (21,23,27,29,31,33), P3 (37,39,41,43,47,49); gears: 24,24,28,32,40,44,48,56,64,72,86,100.

![[mgc-04-dividing-head-indexing.webp|420]]
*40:1 dividing head (left) and differential indexing gear train (right).*

$$T=\frac{40}{N_{\text{div}}} \qquad T=\frac{\theta^\circ}{9^\circ}=\frac{\theta'}{540'} \qquad R=\frac{\text{Driver}}{\text{Driven}}=\frac{40(N'-N_{\text{div}})}{N'}$$

$R>0$: 1 idler (same dir.); $R<0$: 2 idlers (opposite). 3 spaces on 27-hole circle $=1^\circ$. Helical ($L_m=40p_{\text{ls}}=10\,\text{in.}$): $\frac{\text{Driven}}{\text{Driver}}=\frac{L_w}{L_m}$, $\tan\psi=\frac{\pi D}{L_w}$.

**Grinding and CNC.** $V_s$ ($\text{m/s}$), $D_s,b,d,d_r$ ($\text{mm}$), $v_w$ ($\text{m/min}$), $N_r$ ($\text{rpm}$), $\alpha_r$, $p_{\text{screw}}$ ($\text{mm/rev}$), $g_r$, $n_s$:

$$N_s=\frac{60{,}000V_s}{\pi D_s} \qquad \text{MRR}_g=bd(1000v_w) \qquad G=\frac{V_{\text{work}}}{V_{\text{wheel}}} \qquad v_f=\pi d_r N_r\sin\alpha_r$$

$$\text{BLU}=\frac{p_{\text{screw}}}{g_r n_s} \qquad f_p=\frac{f_m}{60\cdot\text{BLU}}\text{ (Hz)} \qquad N_{\text{motor}}=\left(\frac{f_m}{p_{\text{screw}}}\right)g_r$$

Arc center: $(X_c,Y_c)=(X_{\text{start}}+I,\,Y_{\text{start}}+J)$.

## 3. Worked answers

**1. Slab milling.** $L=400\,\text{mm}$, $W=80\,\text{mm}$, $d=4\,\text{mm}$, $D=100\,\text{mm}$, $n_t=12$, $V=32\,\text{m/min}$, $f_t=0.12\,\text{mm/tooth}$, $O=10\,\text{mm}$, $u=2.8\,\text{J/mm}^3$, $\eta_m=0.80$.
- $N=\frac{1000(32\,\text{m/min})}{\pi(100\,\text{mm})}=\boxed{101.9\,\text{rpm}}$
- $f_m=(0.12\,\text{mm/tooth})(12)(101.86\,\text{rpm})=\boxed{146.7\,\text{mm/min}}$
- $A=\sqrt{(4\,\text{mm})(100\,\text{mm}-4\,\text{mm})}=\boxed{19.6\,\text{mm}}$
- $t_m=\frac{400\,\text{mm}+19.60\,\text{mm}+10\,\text{mm}}{146.68\,\text{mm/min}}=\boxed{2.93\,\text{min}}$
- $\text{MRR}=(80\,\text{mm})(4\,\text{mm})(146.68\,\text{mm/min})=\boxed{46{,}937\,\text{mm}^3/\text{min}}$ ($782.28\,\text{mm}^3/\text{s}$)
- $P_c=(2.8\,\text{J/mm}^3)(782.28\,\text{mm}^3/\text{s})=\boxed{2.19\,\text{kW}}$
- $P_m=\frac{2.1904\,\text{kW}}{0.80}=\boxed{2.74\,\text{kW}}$

**2. Face milling and keyway.** (a) $D=150\,\text{mm}$, $n_t=8$, $N=200\,\text{rpm}$, $f_t=0.325\,\text{mm/tooth}$, $W=100\,\text{mm}$, $L=300\,\text{mm}$, $d=3\,\text{mm}$, $u=3.6\,\text{J/mm}^3$, $\eta_m=0.80$. (b) $L=2.0\,\text{in.}$, $n_t=24$, $N=100\,\text{rpm}$, $f_t=0.005\,\text{in./tooth}$.
- $f_m=(0.325\,\text{mm/tooth})(8)(200\,\text{rpm})=\boxed{520\,\text{mm/min}}$
- $A_{\min}=\frac{1}{2}(150\,\text{mm}-\sqrt{150^2-100^2}\,\text{mm})=\boxed{19.1\,\text{mm}}$
- $t_{m,\text{full}}=\frac{300\,\text{mm}+150\,\text{mm}}{520\,\text{mm/min}}=\boxed{0.865\,\text{min}}$
- $\text{MRR}=(100\,\text{mm})(3\,\text{mm})(520\,\text{mm/min})=156{,}000\,\text{mm}^3/\text{min}=2600\,\text{mm}^3/\text{s}$
- $P_c=(3.6\,\text{J/mm}^3)(2600\,\text{mm}^3/\text{s})=9.36\,\text{kW}$
- $P_m=\frac{9.36\,\text{kW}}{0.80}=\boxed{11.70\,\text{kW}}$ ($\boxed{15.69\,\text{hp}}$)
- $f_{m,\text{kw}}=(0.005\,\text{in./tooth})(24)(100\,\text{rpm})=12.0\,\text{in./min}$
- $t_{m,\text{kw}}=\frac{2.0\,\text{in.}}{12.0\,\text{in./min}}(60\,\text{s/min})=\boxed{10.0\,\text{s}}$

**3. Indexing (40:1 B&S).** (a) $N_{\text{div}}=36$, (b) $\theta=38^\circ 40'$, (c) $N_{\text{div}}=53$.
- (a) $T=\frac{40}{36}=1\frac{2}{18}=1\frac{3}{27}\implies\boxed{1\,\text{turn}+2\,\text{on 18 (or 3 on 27)}}$
- (b) $T=\frac{2320'}{540'}=4\frac{8}{27}\implies\boxed{4\,\text{turns}+8\,\text{on 27-hole circle}}$
- (c) $N'=55$: $T'=\frac{40}{55}=\frac{24}{33}$ (24 on 33, P2)
- (c) $R=\frac{40(55-53)}{55}=\frac{64}{44}\implies\boxed{64\text{T driver},\,44\text{T driven},\,1\,\text{idler}}$

**4. Grinding.** Wheel $350\times 50\times 127\,\text{mm}$, $V_s=30\,\text{m/s}$, $b=25\,\text{mm}$, $d=0.025\,\text{mm}$, $v_w=12\,\text{m/min}$, $V_{\text{work}}=60{,}000\,\text{mm}^3$, $D_{s,\text{after}}=349.92\,\text{mm}$.
- $N_s=\frac{60{,}000(30\,\text{m/s})}{\pi(350\,\text{mm})}=\boxed{1637\,\text{rpm}}$
- $\text{MRR}_g=(25\,\text{mm})(0.025\,\text{mm})(12{,}000\,\text{mm/min})=\boxed{7500\,\text{mm}^3/\text{min}}$
- $V_{\text{wheel}}=\frac{\pi}{4}(350.00^2-349.92^2\,\text{mm}^2)(50\,\text{mm})=2198.9\,\text{mm}^3$
- $G=\frac{60{,}000\,\text{mm}^3}{2198.9\,\text{mm}^3}=\boxed{27.3}$

**5. Centerless grinding.** $L_{\text{pin}}=120\,\text{mm}$, $d_r=250\,\text{mm}$, $N_r=35\,\text{rpm}$, $\alpha_r=3^\circ$, 50 pins.
- $v_f=\pi(250\,\text{mm})(35\,\text{rpm})\sin 3^\circ=\boxed{1439\,\text{mm/min}}$
- $t_{\text{pin}}=\frac{120\,\text{mm}}{1438.7\,\text{mm/min}}(60\,\text{s/min})=\boxed{5.00\,\text{s}}$
- $t_{\text{batch}}=50(0.0834\,\text{min})=\boxed{4.17\,\text{min}}$

**6. CNC BLU and contour.** $p_{\text{screw}}=5.0\,\text{mm/rev}$, $g_r=2$, $n_s=200\,\text{steps/rev}$, $f_m=600\,\text{mm/min}$; straight legs $240\,\text{mm}$ plus quarter-circle `G03 X60.0 Y60.0 I-20.0 J0.0` ($R=20\,\text{mm}$).
- $\text{BLU}=\frac{5.0\,\text{mm/rev}}{(2)(200\,\text{pulses/rev})}=\boxed{0.0125\,\text{mm/pulse}}$
- $f_p=\frac{600\,\text{mm/min}}{(60\,\text{s/min})(0.0125\,\text{mm/pulse})}=\boxed{800\,\text{Hz}}$
- $N_{\text{motor}}=\left(\frac{600\,\text{mm/min}}{5.0\,\text{mm/rev}}\right)(2)=\boxed{240\,\text{rpm}}$
- $L_{\text{contour}}=240\,\text{mm}+\frac{\pi(20\,\text{mm})}{2}=\boxed{271.4\,\text{mm}}$
- $t_{\text{contour}}=\frac{271.42\,\text{mm}}{600\,\text{mm/min}}(60\,\text{s/min})=\boxed{27.1\,\text{s}}$

## 4. Traps

- **Grinding rpm factor ($60{,}000$ vs. $1000$):** $V_s$ is in $\text{m/s}$, not $\text{m/min}$; using $1000$ understates rpm by $60\times$.
- **Power units and efficiency:** Divide $\text{MRR}$ ($\text{mm}^3/\text{min}$) by $60$ before multiplying by $u$. Divide $P_c$ by $\eta_m$ so $P_m>P_c$.
- **Dropping $n_t$ in milling feed:** Use $f_m=f_t n_t N$, never $f_t N$.
- **Wheel grade rule:** Hard work takes a **soft-grade wheel**; soft work takes a **hard-grade wheel**.
- **Abrasives `A` vs. `C`:** `A` (aluminum oxide) grinds high-tensile steels; `C` (silicon carbide) grinds cast iron, brass, aluminum, and carbides.
- **Wheel code prefix:** Skip factory prefix (`51`); positions 1 to 5 start at `A` (abrasive, grit, grade, structure, bond).
- **Glazing vs. loading:** Glazing is shiny grain dulling; loading is pores clogged with soft chips.
- **Indexing spaces:** Count hole *spaces* (3 spaces span 4 holes including the starting hole).
- **Straddle vs. gang milling:** Straddle uses two side cutters for two parallel faces; gang uses two+ different cutters for stepped profiles.
- **Form-relieved cutters:** Resharpen strictly on the **front face of the teeth**, never the flank.
- **Jig vs. fixture and lap:** A jig guides the tool via bushings; a fixture does not. A lap must be **softer** than the workpiece.
- **CNC G-codes and arcs:** `G02` is CW, `G03` is CCW; `G90` is absolute, `G91` is incremental; `I`, `J` are incremental from arc start even in `G90`.
