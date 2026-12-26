---
type: drill-set
generated: drill_to_md
drill: mshop-machine-tools-and-operations
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Machine Shop Theory
semester: 3rd Year - 1st Semester
topic: "Machine tools & operations"
companion: "[[Machine tools & operations - Reviewer]]"
tags:
  - drill
---
# Machine tools & operations - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Machine tools & operations - Reviewer]].

## Formulas from memory

> [!question]- MTOF1. Orthogonal cutting wedge angle relation, lead angle from SCEA, and chip thickness ratio $r$
> $$\alpha + \beta + \gamma = 90^\circ, \qquad \text{Lead} = 90^\circ - \text{SCEA}, \qquad r = \frac{t_0}{t_c} < 1$$ where $\alpha$ is clearance, $\beta$ is lip (wedge), $\gamma$ is rake, $t_0$ is uncut chip thickness, and $t_c$ is deformed chip thickness.

> [!question]- MTOF2. Taylor's tool-life equation, formula for exponent $n$ from two test points, and typical $n$ ranges
> $$V T^n = C, \qquad n = \frac{\ln(V_2 / V_1)}{\ln(T_1 / T_2)}$$ with $V$ in m/min, $T$ in min, and typical $n$: HSS $0.08$ to $0.15$, cemented carbide $0.20$ to $0.30$, ceramics $0.40$ to $0.60$.

> [!question]- MTOF3. Cutting speed $V$ and spindle speed $N$ in both SI and US customary units
> $$N = \frac{1000 V}{\pi D} \quad (\text{SI: } V\text{ in m/min, } D\text{ in mm}), \qquad N = \frac{12 V}{\pi D} \approx \frac{4 V}{D} \quad (\text{US: } V\text{ in fpm, } D\text{ in in.})$$

> [!question]- MTOF4. Shop turning material removal rate ($\text{MRR}$), net cutting power ($P_c$), tangential force ($F_c$), and motor power ($P_m$)
> $$\text{MRR} \approx 1000 V f d \ (\text{mm}^3/\text{min}), \qquad P_c = u \cdot \text{MRR}_s = F_c \frac{V}{60} \ (\text{W}), \qquad P_m = \frac{P_c}{\eta_m}$$ where $\text{MRR}_s = \text{MRR}/60$ ($\text{mm}^3/\text{s}$), $u$ is specific cutting energy ($\text{J/mm}^3$), and $1\text{ hp} = 0.7457\text{ kW}$.

> [!question]- MTOF5. Lathe turning/boring machining time $t_m$ and solid-bar facing time at constant rpm
> $$t_m = \frac{L}{f N} \quad (\text{turning/boring}), \qquad t_{m,\text{face}} = \frac{D}{2 f N} \quad (\text{facing solid bar})$$ with radial depth of cut $d = (D_1 - D_2)/2$.

> [!question]- MTOF6. Taper per unit length, taper half-angle $\alpha$, and tailstock set-over $S$
> $$\text{Taper} = \frac{D - d}{l}, \qquad \tan\alpha = \frac{D - d}{2l}, \qquad S = \frac{L(D - d)}{2l} = L\sin\alpha$$ where $L$ is the total bar length between centers and $l$ is the tapered length.

> [!question]- MTOF7. Through-hole twist drill cone approach allowance $A$ (general and $118^\circ$ rule) and drilling time $t_m$
> $$A = \frac{D}{2\tan(\theta/2)} \approx 0.30 D \ (\text{for } \theta = 118^\circ), \qquad t_m = \frac{L + A}{f N}$$ where $L$ is the plate thickness.

> [!question]- MTOF8. Tapping machining time $t_{\text{tap}}$ and approximate 75% thread tap drill size ($\text{TDS}$)
> $$t_{\text{tap}} = \frac{L}{p N} \quad (p = 25.4/\text{TPI in mm}), \qquad \text{TDS}_{\text{metric}} \approx D - p, \qquad \text{TDS}_{\text{US}} \approx D - \frac{1}{\text{TPI}}$$

> [!question]- MTOF9. Milling table feed rate $f_m$ and approach distance $A$ for slab milling and centered face milling
> $$f_m = f_t n_t N, \qquad A_{\text{slab}} = \sqrt{d(D - d)}, \qquad A_{\text{face,full}} = \frac{D}{2}, \qquad A_{\text{face,min}} = \frac{1}{2}\left(D - \sqrt{D^2 - W^2}\right)$$

> [!question]- MTOF10. Milling machining time $t_m$, milling $\text{MRR}$, and net cutting power $P_c$
> $$t_m = \frac{L + A + O}{f_m}, \qquad \text{MRR} = W d f_m \ (\text{mm}^3/\text{min}), \qquad P_c = u \left(\frac{\text{MRR}}{60}\right) \ (\text{W})$$

> [!question]- MTOF11. Simple indexing and angular indexing crank turns $T$ on a standard 40:1 Brown & Sharpe dividing head
> $$T = \frac{40}{N_{\text{div}}} \quad (\text{simple}), \qquad T = \frac{\theta^\circ}{9^\circ} = \frac{\theta'}{540'} \quad (\text{angular})$$ since 1 full crank turn rotates the spindle by $360^\circ/40 = 9^\circ$.

> [!question]- MTOF12. Shaper or planer time per double stroke $t_{\text{stroke}}$ and machining time per pass $t_m$
> $$t_{\text{stroke}} = \frac{L_s}{V_c} + \frac{L_s}{V_r} = \frac{L_s}{V_c}\left(1 + \frac{V_c}{V_r}\right), \qquad t_m = \left(\frac{W}{f}\right) t_{\text{stroke}}$$ with $L_s$ in m, $V_c, V_r$ in m/min, $W$ in mm, and cross-feed $f$ in mm/stroke.


## Problems with fresh numbers

### MTOP1

(a) A single-point cutting tool has a clearance angle $\alpha = 7^\circ$ and a lip (wedge) angle $\beta = 70^\circ$. (b) In a turning test, a tool lasts $T_1 = 100\text{ min}$ at $V_1 = 25\text{ m/min}$ and $T_2 = 8\text{ min}$ at $V_2 = 55\text{ m/min}$.

> [!question]- Part 1. Find the rake angle $\gamma$ in degrees.
> **Hint**
>
> $\alpha + \beta + \gamma = 90^\circ$
>
> **Work**
>
> $\gamma = 90^\circ - 7^\circ - 70^\circ = 13^\circ$
>
> **Answer:** $gamma = 13.00$ deg

> [!question]- Part 2. Find the Taylor exponent $n$ and the Taylor constant $C$ (in m/min).
> **Hint**
>
> $n = \ln(V_2/V_1)/\ln(T_1/T_2)$ and $C = V_1 T_1^n$
>
> **Work**
>
> $n = \ln(55/25)/\ln(100/8) = 0.3122$, $C = 25(100)^{ 0.3122 } = 105.26\text{ m/min}$
>
> **Answer:** $n = 0.3122$; $C = 105.26$ m/min

> [!question]- Part 3. Find the cutting speed $V_3$ (m/min) for a $3\text{-min}$ tool life, and the expected tool life $T_4$ (min) at $35\text{ m/min}$.
> **Hint**
>
> $V_3 = C/T_3^n$ and $T_4 = (C/V_4)^{1/n}$
>
> **Work**
>
> $V_3 = 105.26/3^{ 0.3122 } = 74.70\text{ m/min}$; $T_4 = (105.26/35)^{1/0.3122} = 34.03\text{ min}$
>
> **Answer:** $V3 = 74.70$ m/min; $T4 = 34.03$ min

### MTOP2

(a) A mild steel bar of diameter $D = 50\text{ mm}$ is turned at cutting speed $V = 35\text{ m/min}$, feed $f = 0.15\text{ mm/rev}$, and depth of cut $d = 3.5\text{ mm}$. Specific cutting energy is $u = 2.6\text{ J/mm}^3$ and drive efficiency is $\eta_m = 78\%$. (Use the standard shop approximation $\text{MRR} = 1000 V f d$ and $1\text{ hp} = 0.7457\text{ kW}$.) (b) In a US shop check, a $10\text{-in.}$ cast-iron cylinder is turned at $V = 80\text{ fpm}$.

> [!question]- Part 1. Compute the SI spindle speed $N$ (rpm) and material removal rate $\text{MRR}$ ($\text{mm}^3/\text{min}$).
> **Hint**
>
> $N = 1000V/(\pi D)$ and $\text{MRR} = 1000Vfd$
>
> **Work**
>
> $N = 1000(35)/(\pi \cdot 50) = 222.82\text{ rpm}$; $\text{MRR} = 1000(35)(0.15)(3.5) = 18,375\text{ mm}^3/\text{min}$
>
> **Answer:** $N = 222.82$ rpm; $MRR = 18,375$ mm^3/min

> [!question]- Part 2. Compute net cutting power $P_c$ (kW), tangential force $F_c$ (N), and required motor power $P_m$ (kW and hp).
> **Hint**
>
> $P_c = u(\text{MRR}/60)/1000$, $F_c = 1000 P_c/(V/60)$, $P_m = P_c/\eta_m$
>
> **Work**
>
> $P_c = 2.6(18,375/60)/1000 = 0.796\text{ kW}$; $F_c = 1,365.0\text{ N}$; $P_m = 0.796/(78/100) = 1.021\text{ kW} = 1.37\text{ hp}$
>
> **Answer:** $Pc = 0.7963$ kW; $Fc = 1,365.0$ N; $Pm = 1.021$ kW

> [!question]- Part 3. Compute the motor power in hp and the exact US spindle speed $N_{\text{US}}$ (rpm) for the cast-iron cylinder.
> **Hint**
>
> $P_{m,\text{hp}} = P_m/0.7457$ and $N_{\text{US}} = 12V/(\pi D)$
>
> **Work**
>
> $P_{m,\text{hp}} = 1.021/0.7457 = 1.37\text{ hp}$; $N_{\text{US}} = 12(80)/(\pi \cdot 10) = 30.56\text{ rpm}$
>
> **Answer:** $Pm_hp = 1.369$ hp; $N_US = 30.56$ rpm

### MTOP3

(a) A brass shaft of diameter $30\text{ mm}$ and length $80\text{ mm}$ is turned in one pass at cutting speed $V = 48\text{ m/min}$ and feed $f = 0.50\text{ mm/rev}$ (neglect approach). (b) A steel bar of total length $L = 320\text{ mm}$ held between centers requires an external taper of length $l = 120\text{ mm}$ with large diameter $D = 54\text{ mm}$ and small diameter $d = 36\text{ mm}$.

> [!question]- Part 1. Find the spindle speed $N$ (rpm) and turning machining time $t_m$ (in seconds).
> **Hint**
>
> $N = 1000V/(\pi D_s)$ and $t_m = 60 L_s/(f N)$
>
> **Work**
>
> $N = 1000(48)/(\pi \cdot 30) = 509.30\text{ rpm}$; $t_m = 60(80)/(0.50 \cdot 509.30) = 18.85\text{ s}$
>
> **Answer:** $N = 509.30$ rpm; $tm = 18.85$ s

> [!question]- Part 2. Find the taper per unit length (mm/mm), tailstock offset $S$ (mm), and taper half-angle $\alpha$ (deg).
> **Hint**
>
> $\text{Taper} = (D-d)/l$, $S = L(D-d)/(2l)$, $\tan\alpha = (D-d)/(2l)$
>
> **Work**
>
> $\text{Taper} = (54-36)/120 = 0.150\text{ mm/mm}$; $S = 320(54-36)/(2 \cdot 120) = 24.00\text{ mm}$; $\alpha = \arctan(0.150/2) = 4.29^\circ$
>
> **Answer:** $Taper = 0.1500$ mm/mm; $S = 24.00$ mm; $alpha = 4.289$ deg

### MTOP4

(a) A through-hole of diameter $D = 28\text{ mm}$ is drilled in a steel plate $L = 27\text{ mm}$ thick using a standard $118^\circ$ twist drill at $V = 36\text{ m/min}$ and $f = 0.20\text{ mm/rev}$. (b) A $70\text{ mm}$ deep hole is tapped using a tap with $13\text{ TPI}$ turning at $N_{\text{tap}} = 80\text{ rpm}$.

> [!question]- Part 1. Compute the drill spindle speed $N$ (rpm), cone approach $A$ (mm), and through-hole drilling time $t_m$ (s).
> **Hint**
>
> $N = 1000V/(\pi D)$, $A = D/(2\tan 59^\circ)$, $t_m = 60(L+A)/(fN)$
>
> **Work**
>
> $N = 1000(36)/(\pi \cdot 28) = 409.26\text{ rpm}$; $A = 28/(2\tan 59^\circ) = 8.41\text{ mm}$; $t_m = 60(27+8.41)/(0.20 \cdot 409.26) = 25.96\text{ s}$
>
> **Answer:** $N = 409.26$ rpm; $A = 8.412$ mm; $tm = 25.96$ s

> [!question]- Part 2. Compute the tap pitch $p$ (mm/rev) and forward tapping time $t_{\text{tap}}$ (s).
> **Hint**
>
> $p = 25.4/\text{TPI}$ and $t_{\text{tap}} = 60 L_{\text{tap}}/(p N_{\text{tap}})$
>
> **Work**
>
> $p = 25.4/13 = 1.954\text{ mm/rev}$; $t_{\text{tap}} = 60(70)/(1.954 \cdot 80) = 26.87\text{ s}$
>
> **Answer:** $p = 1.954$ mm/rev; $t_tap = 26.87$ s

### MTOP5

A mild steel block $350\text{ mm}$ long and $60\text{ mm}$ wide is slab-milled in one pass at depth $d = 3\text{ mm}$ using a $80\text{ mm}$ diameter plain milling cutter with $12$ teeth. Cutting speed is $V = 36\text{ m/min}$, feed per tooth is $f_t = 0.20\text{ mm/tooth}$, specific cutting energy is $u = 2.8\text{ J/mm}^3$, and machine efficiency is $\eta_m = 80\%$ (neglect overtravel).

> [!question]- Part 1. Compute cutter spindle speed $N$ (rpm), table feed rate $f_m$ (mm/min), and approach distance $A$ (mm).
> **Hint**
>
> $N = 1000V/(\pi D)$, $f_m = f_t n_t N$, $A = \sqrt{d(D-d)}$
>
> **Work**
>
> $N = 1000(36)/(\pi \cdot 80) = 143.24\text{ rpm}$; $f_m = 0.20(12)(143.24) = 343.77\text{ mm/min}$; $A = \sqrt{3(80-3)} = 15.20\text{ mm}$
>
> **Answer:** $N = 143.24$ rpm; $fm = 343.77$ mm/min; $A = 15.20$ mm

> [!question]- Part 2. Compute machining time $t_m$ (min), net cutting power $P_c$ (kW), and motor power $P_m$ (kW).
> **Hint**
>
> $t_m = (L+A)/f_m$, $P_c = u(W d f_m/60)/1000$, $P_m = P_c/\eta_m$
>
> **Work**
>
> $t_m = (350+15.20)/343.77 = 1.06\text{ min}$; $P_c = 2.888\text{ kW}$; $P_m = 2.888/(80/100) = 3.610\text{ kW}$
>
> **Answer:** $tm = 1.062$ min; $Pc = 2.888$ kW; $Pm = 3.610$ kW

### MTOP6

A workpiece is mounted on a standard $40:1$ Brown & Sharpe dividing head.

> [!question]- Part 1. Find the required index crank turns $T_1$ per division for $32$ equal gear teeth.
> **Hint**
>
> $T_1 = 40 / N_{\text{div}}$
>
> **Work**
>
> $T_1 = 40 / 32 = 1.250\text{ turns}$
>
> **Answer:** $T1 = 1.250$ turns

> [!question]- Part 2. Find the required index crank turns $T_2$ for an angular spacing of $58^\circ\ 40'$.
> **Hint**
>
> One full crank turn equals $9^\circ$, so $T_2 = (\text{deg} + \text{min}/60)/9$
>
> **Work**
>
> $T_2 = (58 + 40/60)/9 = 6.519\text{ turns}$
>
> **Answer:** $T2 = 6.519$ turns

### MTOP7

A cast-iron block $350\text{ mm}$ long and $160\text{ mm}$ wide is machined on a horizontal shaper. Approach plus overtravel totals $40\text{ mm}$, cutting speed is $V_c = 21\text{ m/min}$, return speed is $V_r = 1.4\,V_c$, and cross-feed is $f = 0.40\text{ mm/stroke}$.

> [!question]- Part 1. Calculate the stroke rate $N_s$ (strokes/min) and number of strokes per pass.
> **Hint**
>
> $L_s = (L_w + L_{ao})/1000$, $t_{\text{stroke}} = L_s/V_c + L_s/V_r$, $N_s = 1/t_{\text{stroke}}$, $n_{\text{strokes}} = W/f$
>
> **Work**
>
> $L_s = 0.390\text{ m}$, $V_r = 29.4\text{ m/min}$, $t_{\text{stroke}} = 0.03184\text{ min/stroke}$, $N_s = 31.4\text{ strokes/min}$, $n_{\text{strokes}} = 160/0.40 = 400$
>
> **Answer:** $Ns = 31.41$ strokes/min; $n_strokes = 400.0$ strokes

> [!question]- Part 2. Calculate the machining time for one pass $t_1$ (min) and total machining time for $3$ passes (min).
> **Hint**
>
> $t_1 = (W/f) t_{\text{stroke}}$ and $t_{\text{tot}} = n_p t_1$
>
> **Work**
>
> $t_1 = 400(0.03184) = 12.73\text{ min}$; $t_{\text{tot}} = 3(12.73) = 38.20\text{ min}$
>
> **Answer:** $t1 = 12.73$ min; $t_tot = 38.20$ min


## Terms

> [!question]- MTOT1. ASA seven-element single-point tool signature (in exact order)
> Back rake (BR), side rake (SR), end relief (ER), side relief (SRf), end cutting edge angle (ECEA), side cutting edge angle (SCEA), and nose radius ($R$).

> [!question]- MTOT2. Red hardness (hot hardness) and classic T1 HSS (18-4-1) composition
> Red hardness is a cutting tool's ability to retain hardness at elevated cutting temperatures without losing temper. Classic T1 HSS (18-4-1) contains 18% tungsten, 4% chromium, and 1% vanadium (hardness around 62 to 65 HRC).

> [!question]- MTOT3. Continuous chip, discontinuous chip, and built-up edge (BUE)
> Continuous chips form on ductile metals at high speed and positive rake (best finish). Discontinuous chips fracture on brittle metals like cast iron. BUE occurs on ductile steel at low-to-medium speed when work-hardened metal pressure-welds to the tip and breaks off onto the surface, causing rough finish.

> [!question]- MTOT4. 3-jaw universal chuck, 4-jaw independent chuck, and lathe mandrel
> A 3-jaw universal chuck self-centers round or hex stock via a scroll plate. A 4-jaw independent chuck adjusts each jaw separately for square, irregular, or eccentric work with highest accuracy. A lathe mandrel is a slightly tapered hardened shaft pressed into a finished bore to turn an OD concentric with the bore.

> [!question]- MTOT5. Knurling on a lathe
> Pressing hardened patterned rollers into rotating work to raise a diamond or straight grip pattern. It is a cold-forming plastic displacement process (not chip removal) that slightly increases the shaft diameter.

> [!question]- MTOT6. Boring, reaming, counterboring, countersinking, and spotfacing
> Boring enlarges a hole and corrects axis position; reaming sizes and smooths to IT6 to IT7 without fixing position; counterboring cuts a flat-bottomed recess for socket-head screws; countersinking cuts a conical seat ($82^\circ$ US, $90^\circ$ metric); spotfacing squares a flat bearing boss on a rough casting.

> [!question]- MTOT7. Taper tap, plug tap, and bottoming tap
> A taper tap (8 to 10 chamfered threads) starts threads easily; a plug tap (3 to 5 chamfered threads) cuts general through or deep holes; a bottoming tap (1 to 1.5 chamfered threads) finishes threads to the bottom of a blind hole.

> [!question]- MTOT8. Straddle milling, gang milling, and up vs. down milling
> Straddle milling uses two side cutters on one arbor to machine opposite parallel faces simultaneously; gang milling mounts two or more different cutters on one arbor for a stepped profile. Up milling feeds against cutter rotation (lifts work); down (climb) milling feeds with rotation (pushes work down).

> [!question]- MTOT9. Shaper, planer, slotter, and broach
> A shaper reciprocates the tool horizontally; a planer reciprocates the workpiece table under a stationary tool; a slotter reciprocates the tool vertically for internal keyways; a broach pulls or pushes progressively taller teeth in a single linear stroke to finish keyways or profiles.

> [!question]- MTOT10. Grinding wheel glazing, loading, dressing, and truing
> Glazing is shiny dulling of abrasive grains (wheel too hard); loading is clogging of wheel pores with soft metal chips. Dressing cleans and resharpens the wheel face; truing restores exact concentricity and geometric profile.

> [!question]- MTOT11. Jig vs. fixture and the 3-2-1 locating principle
> A jig holds/locates the workpiece and guides the cutting tool (via drill bushings); a fixture only holds and locates the workpiece. The 3-2-1 principle uses 3 primary base pins, 2 secondary side pins, and 1 tertiary end pin to constrain all 6 degrees of freedom without over-constraining.


## Theory check

> [!question]- MTOC1. Why do cemented carbides and ceramics use negative rake angles, and why is PCD diamond never used on ferrous steels?
> Carbides and ceramics are strong in compression but brittle in tension; negative rake puts the cutting edge in compression and thickens the wedge $\beta$ to prevent chipping. PCD diamond is never used on ferrous steels because carbon diffuses chemically into hot iron (graphitization); use CBN for hardened steels.

> [!question]- MTOC2. What cutting fluid is standard for general steel machining, aluminum, and gray cast iron?
> General steel uses soluble oil emulsion (1 part oil to 10 to 20 parts water, 1:20 standard). Aluminum uses kerosene or light mineral oil to prevent chip welding. Gray cast iron is machined dry (or with compressed air) because graphite flakes lubricate and wet dust forms an abrasive paste.

> [!question]- MTOC3. Why must a lathe facing tool be set dead on center height, and which length goes in the tailstock set-over formula?
> Setting a facing tool above or below center leaves an uncut nub at the center because the edge never crosses the spindle axis. Tailstock set-over $S = L(D-d)/(2l)$ always uses the total bar length $L$ between centers, not just the tapered length $l$.

> [!question]- MTOC4. What is the standard twist drill point angle (and lip angle), and what defect happens when the two lips have unequal lengths?
> The standard point angle is $118^\circ$ ($59^\circ$ per lip) for mild steel and cast iron. Unequal lip lengths shift the chisel point off axis so the longer lip sweeps a larger radius and cuts an oversize hole.

> [!question]- MTOC5. Why must you never reverse a reamer during withdrawal, and where are form-relieved milling cutters resharpened?
> Reversing a reamer wedges chips under the cutting edges, dulling the flutes and scratching the finished bore. Form-relieved milling cutters are always resharpened on the front face of the teeth so their contour stays unchanged.

> [!question]- MTOC6. Why is down (climb) milling avoided on older manual milling machines without a backlash eliminator?
> In down milling, cutter rotation pulls the workpiece in the feed direction; any leadscrew backlash lets the table lurch suddenly into the teeth, causing heavy gouging and tooth fracture.

> [!question]- MTOC7. What is the golden rule of grinding wheel grade selection and abrasive choice (`A` vs. `C`)?
> Use a hard-grade wheel for soft materials and a soft-grade wheel for hard materials so dulled grains break away and self-sharpen. Choose `A` (aluminum oxide) for high-tensile steels and `C` (silicon carbide) for low-tensile cast iron, non-ferrous metals, and carbides.

> [!question]- MTOC8. How do honing, lapping, polishing, and buffing differ in abrasive medium and dimensional control?
> Honing uses bonded abrasive sticks on an expanding mandrel to true internal bores with cross-hatch oil grooves. Lapping uses loose abrasive slurry on a soft lap for ultra-flat surfaces and tight size ($< 0.025\text{ mm}$). Polishing (glued abrasive wheel) and buffing (fine compound on cloth wheel) improve luster with minimal or zero dimensional control.

> [!question]- MTOC9. Which gear-cutting process cuts internal gears and shoulder-adjacent gears, and what do CNC codes `G00`, `G01`, `G02`/`G03`, `G90`/`G91`, `M03`/`M05`, `M08`/`M09`, and `M30` command?
> Gear shaping (Fellows method) cuts internal and shoulder-adjacent gears (hobbing cannot). `G00` rapid positioning, `G01` linear cutting, `G02`/`G03` CW/CCW arc, `G90`/`G91` absolute/incremental coordinates, `M03`/`M05` spindle CW/stop, `M08`/`M09` coolant on/off, `M30` program end and rewind.
