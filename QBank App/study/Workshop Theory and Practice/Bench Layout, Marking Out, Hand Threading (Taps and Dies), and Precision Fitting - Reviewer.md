---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Workshop Theory and Practice
topic: "Hand tools & bench work"
drill: wshop-bench-layout-marking-out-hand
board-subject: MD
tags:
  - workshop-theory-and-practice
  - bench-layout
  - hand-threading
  - precision-fitting
  - reviewer
---
# Bench Layout, Marking Out, Hand Threading (Taps and Dies), and Precision Fitting - Reviewer

> [!abstract] What this lesson asks for
> - Select surface plate grades (AA, A, B) and match layout coatings to workpiece materials.
> - Compute bolt-circle coordinates, divider chord lengths, and $90^\circ$ V-block centerline heights.
> - Distinguish ISO metric, Unified ($60^\circ$), Whitworth ($55^\circ$), and NPT/BSPT ($1:16$) thread forms.
> - Pick the right tap flute type, size cutting vs. forming tap drills, and compute blind-hole depths.
> - Size external die blanks and calculate NPT taper reductions and taper-pin diameters.
> - Apply hand-reaming allowances, ISO clearance fit limits, scraping pass counts, and bearing-area checks.

Full treatment, derivations and every worked step: [[Bench Layout, Marking Out, Hand Threading (Taps and Dies), and Precision Fitting]].

## 1. Terms

- **Surface plate grades:** Black granite plates are non-magnetic, rust-free, thermally stable, and chip inward without raising a burr. Grade **AA** is laboratory ($1\times$ baseline), Grade **A** is inspection ($2\times$ AA), and Grade **B** is tool room ($4\times$ AA).
- **Layout coatings:** **Layout dye** coats bright steel, brass, and cast iron. **Copper sulfate** ($\text{CuSO}_4$) plates clean steel chemically (rinse after use). **Chalk/whitewash** marks rough castings. **Soft lead pencil** marks aluminum so a steel scriber never scores it.
- **Combination set:** Blade, square head ($90^\circ/45^\circ$), center head, and protractor head (never a dial gauge).
- **Punching sequence:** Strike a $30^\circ\text{ to }60^\circ$ **prick punch** first to preserve layout dots, then a $90^\circ$ **center punch** to seat the drill.

![[bl-01-surface-plate-and-vblock-layout.webp|420]]
*Datum-based layout on a granite surface plate (a), and $90^\circ$ V-block shaft centerline height geometry (b). (Krar Sec. 4; Chapman Pt. 1, Ch. 3.)*

- **Thread forms:** **ISO metric** (`M12 × 1.75 - 6H`) and **Unified** (`1/2-13 UNC - 2B`) use $60^\circ$ flanks. **Whitworth** (`BSW/BSF`) uses $55^\circ$ rounded crests and roots. **NPT** ($60^\circ$) and **BSPT** ($55^\circ$) sit on a $1:16$ taper on diameter.

![[bl-02-thread-forms-and-geometry.webp|420]]
*ISO Metric and Unified $60^\circ$ basic profile (a), versus $55^\circ$ Whitworth and $1:16$ NPT taper pipe thread (b). (Machinery's Handbook; Krar Sec. 5.)*

- **Tap flute types:** **Straight-flute** taps handle general work (reverse $1/4$ turn to break chips). **Spiral-point (gun)** taps push chips forward for through-holes only. **Spiral-flute** taps pull chips upward out of blind holes. **Forming (roll)** taps are fluteless and cold-form ductile metals with no chips.
- **Tapping fluids:** Sulfurized oil for carbon steel, EP paste for stainless, kerosene for aluminum. Tap **cast iron and brass dry**.

![[bl-03-tap-geometry-and-engagement-curve.webp|420]]
*Chip flow directions for straight-flute, spiral-point, and spiral-flute taps (a), and stripping strength vs. torque across $50\ \%\text{ to }100\ \%$ engagement (b). (Machinery's Handbook; Krar Sec. 5.)*

- **Threading dies:** **Round split (button)** dies adjust ($\pm 0.1\text{ mm}$) for cutting new external threads. **Solid hex dies (die nuts)** are non-adjustable and only chase damaged threads. **Two-piece** dies align in a collet guide; **pipe die stocks** cut $1:16$ tapered threads.

![[bl-04-threading-die-and-blank-prep.webp|420]]
*Round split adjustable die (a), and die stock starting squarely on a $45^\circ$-chamfered undersized rod (b). (Krar Sec. 5; Chapman Pt. 1, Ch. 3.)*

- **Hand reamers:** Remove small allowances: $0.10\text{–}0.15\text{ mm}$ ($D \le 10\text{ mm}$), $0.15\text{–}0.25\text{ mm}$ ($10 < D \le 25\text{ mm}$), $0.25\text{–}0.40\text{ mm}$ ($D > 25\text{ mm}$). Left-hand spiral flutes prevent self-feeding during clockwise rotation. **Draw filing** smooths flat surfaces; a knife-edge straightedge checks flatness by light gap.

![[bl-05-hand-reaming-and-precision-fitting.webp|420]]
*Hand reamer with left-hand spiral flutes and starting lead (a), and straightedge light-gap plus feeler-gauge checks (b). (Krar Sec. 5; Chapman Pt. 1, Ch. 3.)*

- **Scraping, three-plate flatness, and lapping:** Scrape **Prussian blue** high spots to $20\text{–}25+$ spots per $625\text{ mm}^2$ ($25 \times 25\text{ mm}$) and $40\ \%\text{–}60\ \%$ bearing area (**frosting** holds oil). **Whitworth's three-plate method** ($A\text{–}B, B\text{–}C, C\text{–}A$) forces curvature to zero where two plates fail. **Lapping** uses loose grit on a lap **softer** than the workpiece.

![[bl-06-three-plate-method-and-scraping.webp|420]]
*Whitworth's three-plate cycle versus two-plate mating (a), and Prussian-blue spotting progression (b). (Chapman Pt. 1, Ch. 3–4; Machinery's Handbook.)*

## 2. Formulas

- **Bolt-circle chord and coordinates** ($D_{\text{PCD}}=2R$ mm, $n$ holes, center $(x_0,y_0)$, $\theta_k$ in $^\circ$):
$$c=2R\sin\!\left(\frac{180^\circ}{n}\right),\qquad x_k=x_0+R\cos\theta_k,\qquad y_k=y_0+R\sin\theta_k$$
- **V-block centerline height** ($h_v$ vertex height, $D$ shaft dia. mm, $\theta$ V-angle):
$$h_c=h_v+\frac{D}{2\sin(\theta/2)}\xrightarrow{\theta=90^\circ}h_v+\frac{D}{\sqrt{2}}$$
- **Thread lead, pitch, helix angle:** $L=mP$, $P=1/n$, $\tan\lambda=L/(\pi d_2)$.
- **Cutting TDS ($60^\circ$)** ($\%T$ engagement, std. $75$; metric rule $\text{TDS}\approx D-P$ gives $77.0\ \%$):
$$\text{TDS}_{\text{cut}}=D-0.01299(\%T)P=D-\frac{0.01299(\%T)}{n},\qquad \%T=\frac{D-d_{\text{drill}}}{1.29904P}\times100$$
- **Forming (roll) TDS ($60^\circ$):** $\text{TDS}_{\text{form}}=D-0.0068(\%T)P=D-\frac{0.0068(\%T)}{n}$.
- **Whitworth ($55^\circ$) cutting TDS:** $\text{TDS}_{\text{BSW}}=D-\frac{0.01281(\%T)}{n}$.
- **Blind-hole depth** (plug $\approx 4P$, bottoming $\approx 2P$, chip $\approx 2P\text{–}3P$; $118^\circ$ point):
$$L_{\text{cyl}}=L_{\text{full}}+L_{\text{chamfer}}+L_{\text{chip}},\qquad L_{\text{cone}}=\frac{d_{\text{drill}}}{2\tan 59^\circ}\approx 0.300d_{\text{drill}}$$
- **Die blank & minor dia.:** $d_{\text{blank}}=D-(0.05\text{–}0.15\text{ mm})$; $d_3=D-1.2269P$.
- **NPT/BSPT taper ($1:16$ on dia.):** $\Delta D=L/16$, $\alpha_{\text{taper}}=\arctan(1/32)=1^\circ 47'$.
- **Taper pin** ($T=1/50$ ISO; $T=1/48$ US): $D_{\text{small}}=D_{\text{large}}-TL$.
- **Clearance fit:** $C_{\min}=H_{\min}-S_{\max}$, $C_{\max}=H_{\max}-S_{\min}$.
- **Scraping** ($t_{\text{pass}}\approx 0.005\text{–}0.015\text{ mm}$, $A_{\text{grid}}=625\text{ mm}^2$): $N_{\text{passes}}=\lceil e_{\text{flat}}/t_{\text{pass}}\rceil$, $\%A=(n_{\text{spots}}A_{\text{spot}}/A_{\text{grid}})\times100$.

## 3. Worked answers

**1. Five-hole bolt circle ($D_{\text{PCD}}=160\text{ mm}$, center $(100,90)\text{ mm}$, $\theta_1=18^\circ$) and $90^\circ$ V-block ($D=2.500\text{ in.}$, $h_v=25.00\text{ mm}$):**
- $R=80.0\text{ mm}$, $\Delta\theta=360^\circ/5=72.0^\circ$, $c=2(80.0)\sin 36^\circ=\boxed{94.05\text{ mm}}$
- Holes: $(176.08,114.72)$, $(100.00,170.00)$, $(23.92,114.72)$, $(52.98,25.28)$, $\boxed{(147.02,25.28)\text{ mm}}$
- $D=2.500\times25.4=63.50\text{ mm}$
- $h_c=25.00+63.50/\sqrt{2}=\boxed{69.90\text{ mm}}$

**2. `M10 × 1.5` cutting/forming TDS, `3/8-16 UNC` TDS, and blind-hole depth ($L_{\text{full}}=20.0\text{ mm}$, plug tap, $2P$ chip, $8.5\text{ mm}$ drill):**
- $\text{TDS}_{\text{cut},75}=10.0-0.01299(75)(1.5)=\boxed{8.54\text{ mm}}$ ($8.5\text{ mm}$ drill: $\%T=\boxed{77.0\ \%}$)
- $\text{TDS}_{\text{form},65}=10.0-0.0068(65)(1.5)=\boxed{9.34\text{ mm}}$ ($9.3\text{ mm}$ drill: $\%T=\boxed{68.6\ \%}$)
- `3/8-16 UNC`: $\text{TDS}_{75}=0.3750-0.01299(75)/16=\boxed{0.3141\text{ in.}}$ ($5/16\text{ in.}$ gives $\boxed{77.0\ \%}$)
- $L_{\text{cyl}}=20.0+4(1.5)+2(1.5)=\boxed{29.0\text{ mm}}$
- $L_{\text{cone}}=8.5/(2\tan 59^\circ)=2.55\text{ mm}$
- $L_{\text{tip}}=29.0+2.55=\boxed{31.55\text{ mm}}$

**3. `M16 × 2.0` die blank ($0.10\text{ mm}$ undersize) and `1/2-14 NPT` taper ($D_{\text{OD}}=0.840\text{ in.}$, $L_2=0.534\text{ in.}$):**
- $d_{\text{blank}}=16.00-0.10=\boxed{15.90\text{ mm}}$
- $d_3=16.00-1.2269(2.0)=\boxed{13.55\text{ mm}}$ ($45^\circ$ chamfer to $\approx13.5\text{ mm}$)
- $\Delta D=0.534/16=\boxed{0.0334\text{ in.}}$
- $d_{\text{small}}=0.840-0.0334=\boxed{0.8066\text{ in.}}$
- $\alpha_{\text{taper}}=\arctan(1/32)=\boxed{1^\circ 47'}$

**4. `20 H7/g6` bore ($H=20.000\text{–}20.021\text{ mm}$, $S=19.980\text{–}19.993\text{ mm}$) and ISO $1:50$ taper pin ($D_{\text{large}}=8.00\text{ mm}$, $L=60.0\text{ mm}$):**
- $d_{\text{drill}}=20.00-0.20=\boxed{19.80\text{ mm}}$
- $C_{\min}=20.000-19.993=\boxed{0.007\text{ mm}}$ (diametral; radial $0.0035\text{ mm}$)[^radial-diametral]
- $C_{\max}=20.021-19.980=\boxed{0.041\text{ mm}}$ (diametral; radial $0.0205\text{ mm}$)
- $D_{\text{small}}=8.00-(1/50)(60.0)=\boxed{6.80\text{ mm}}$ (pilot drill $\approx6.6\text{–}6.7\text{ mm}$)

**5. Scraping passes ($e_{\text{flat}}=0.060\text{ mm}$, $t_{\text{pass}}=0.008\text{ mm/pass}$) and bearing area ($24$ spots, $12.5\text{ mm}^2$ each):**
- $N_{\text{passes}}=\lceil0.060/0.008\rceil=\lceil7.50\rceil=\boxed{8\text{ passes}}$
- $\%A=(24\times12.5/625.0)\times100=\boxed{48.0\ \%}$ (meets $20\text{–}25+$ spots, $40\ \%\text{–}60\ \%$)

## 4. Traps

- **Aluminum marking:** Use a **soft lead pencil**, not a steel scriber.
- **Combination set:** Blade, square head, center head, protractor head; no dial gauge.
- **Surface plates:** Grade **AA** is tightest, **A** is $2\times$ AA, **B** is $4\times$ AA.
- **Bolt-circle / V-block:** Use $R=D/2$ in $x_k,y_k$; add $0.7071D$ (not $0.5D$) to $h_v$ on a $90^\circ$ V-block.
- **Thread angles & letters:** ISO/Unified $=60^\circ$; Whitworth $=55^\circ$. Unified `A` = external, `B` = internal; ISO lowercase = external (`6g`), uppercase = internal (`6H`).
- **Taps:** Spiral-point pushes chips **forward** (through-holes); spiral-flute pulls chips **up** (blind holes). Engagement above $75\ \%$ adds $<5\ \%$ strength for $\sim 3\times$ torque. Forming taps need a **larger** drill. Tap **cast iron and brass dry**.
- **Dies:** Solid hex die nuts only **chase** existing threads.
- **Pipe taper:** $1:16$ is on **diameter**, so half-angle is $1^\circ 47'$ (never $3^\circ 35'$).
- **Taper pins:** Check units: US $=1:48$, ISO metric $=1:50$.
- **Reamers:** Never turn a hand reamer **counterclockwise**, and keep allowance $\le0.40\text{ mm}$.
- **Flatness & lapping:** **Three plates** originate a plane; a lap must be **softer** than the workpiece.

[^radial-diametral]: Source prompt asks for radial clearance, but its calculation computes diametral clearance ($H-S$). Radial clearance is half the diametral value.
