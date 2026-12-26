---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Engineering Drawing
topic: "Projections, sections & working drawings"
drill: edraw-dimensioning-conventions-welding
board-subject: MD
tags:
  - engineering-drawing
  - reviewer
---

# Dimensioning Conventions, Welding-Fastener Symbols, and Assembly Working Drawings - Reviewer

> [!abstract] What this lesson asks for
> - Functional vs. non-functional vs. reference dimensions, conical taper ratio, and worst-case vs. RSS tolerance stack-up.
> - ASME Y14.5 Feature Control Frames, 3-2-1 datums, Rule #1 vs. ISO 8015, MMC bonus tolerance, and Virtual Condition.
> - Blind tapped hole depths, hex fastener proportions, `NPT`/`NPTF` pipe tapers, and power thread profiles.
> - AWS A2.4 vs. ISO 2553 System A welding symbols, fillet throat conversion, and staggered intermittent weld capacity.
> - Surface texture callouts, lay codes, discrete $R_a$ and $R_t$, and assembly working drawing audits (hatching, BOM, ECO).

Full treatment, derivations, and every worked step: [[Dimensioning Conventions, Welding-Fastener Symbols, and Assembly Working Drawings]].

## 1. Terms

- **Functional / non-functional / reference dimensions:** Functional (F) dims control mating fit with direct tolerances. Non-functional (NF) dims use the title block general tolerance. Reference dims sit in parentheses `(140)` with zero inspection tolerance.
- **Ordinate vs. coordinate dimensioning:** Ordinate runs arrowless extension lines from a `0` origin; coordinate tags holes (`A1`, `B1`) and lists `X`, `Y`, `DIA`, `DEPTH` in a table.
- **Keyseat dimensions:** Measure shaft keyseat depth from the opposite side of the shaft ($S$), and hub bore keyseat depth from the opposite side of the bore ($T$).
- **Counterbore vs. spotface:** `CBORE` cuts a deep pocket to recess a bolt head flush; `SF` cuts a shallow flat seat ($1\text{ to }2\text{ mm}$) on a rough casting.
- **Feature Control Frame (FCF):** Read left to right: geometric symbol, tolerance zone ($\varnothing$ if cylindrical, total width, optional `(M)` or `(L)`), and datums `A | B | C`.
- **3-2-1 Datum Reference Frame:** Primary `A` (3 points, 3 DOF), secondary `B` (2 points, 2 DOF), tertiary `C` (1 point, 1 DOF).
- **Rule #1 vs. ISO 8015:** ASME Y14.5 requires perfect form at MMC by default; ISO 8015 uses independence unless `Ⓔ` is specified.
- **MMC and LMC:** External feature (pin/shaft): MMC is largest, LMC is smallest. Internal feature (hole/slot): MMC is smallest, LMC is largest.
- **Fasteners:** Through bolts use clearance holes and a nut; cap screws enter a tapped mating part; studs stay threaded in a soft casting; set screws lock a hub to a shaft flat.
- **Special threads:** `NPT`/`NPTF` ($60^\circ$, $1:16$ diametral taper; `NPTF` seals metal-to-metal). Acme ($29^\circ$) / Metric Trapezoidal ($30^\circ$) suit split nuts; Square ($90^\circ$) maximizes efficiency; Buttress ($7^\circ$/$45^\circ$) takes one-way thrust.
- **Welding side rule:** AWS A2.4 (single line): below = arrow side, above = other side. ISO 2553 System A (dual line): solid line = arrow side, dashed line = other side, regardless of top or bottom position.
- **Surface texture base symbols:** Open V = any process; closed triangle = machining required; circle inside V = no material removal.
- **Lay codes:** `=` parallel, `⊥` perpendicular, `X` crossed, `M` multidirectional, `C` circular, `R` radial, `P` particulate.
- **Assembly sectioning & BOM:** Reverse $45^\circ$ hatch on adjacent parts; fill thin gaskets solid black; leave shafts, bolts, keys, pins, and webs unhatched longitudinally. ASME Y14.1 BOM builds upward from Item 1 above the title block; commercial hardware gets no detail drawing. Post-release changes need an ECO in the Revision Block, zone coordinate, revision triangle, and updated Title Block `REV`.

![[ed3-06-assembly-working-drawing-audit.webp|420]]
*Sectioned bearing housing subassembly showing hatching, gasket, balloons, upward BOM, zoning, and Revision Block. Section 6.3.*

## 2. Formulas

### Functional Dimensioning and Stack-Up

$$C=\frac{D-d}{L},\quad \tan\left(\frac{\alpha}{2}\right)=\frac{C}{2},\quad S=\frac{H-h}{L}$$ $$T_{\text{WC}}=\sum_{i=1}^{n}|t_i|,\quad T_{\text{RSS}}=\sqrt{\sum_{i=1}^{n}t_i^2}$$

- $D,d,L,H,h$: taper/slope dims (mm); $\alpha$: included angle (deg); $t_i$: bilateral half-tolerances (mm).

![[ed3-01-functional-dimensioning-and-stackup.webp|420]]
*Conical taper (1:10), opposite-side keyseats, and 1D axial gap stack-up. Section 1.3.*

### GD&T Bonus Tolerance and Virtual Condition

$$t_{\text{bonus}}=|d_{\text{act}}-\text{MMC}|,\quad t_{\text{total}}=t_{\text{FCF}}+t_{\text{bonus}}$$ $$VC_{\text{hole}}=\text{MMC}-t_{\text{FCF}},\quad VC_{\text{pin}}=\text{MMC}+t_{\text{FCF}},\quad D_{\text{pos}}=2\sqrt{\Delta x^2+\Delta y^2}$$

- Lengths in mm. No `(M)`/`(L)` modifier defaults to RFS (zero bonus).

![[ed3-02-gdt-fcf-and-mmc-zone.webp|420]]
*ASME Y14.5 Feature Control Frame and MMC circular tolerance zone. Section 2.3.*

### Blind Tapped Holes, Hex Fasteners, and NPT

$$D_{\text{tap}}\approx d-P,\quad h_{\text{cone}}=\frac{D_{\text{tap}}/2}{\tan 59^\circ}\approx 0.300,D_{\text{tap}}$$

- Engagement $L_e$: $1.0D$ steel, $1.5D$ cast iron, $2.0D$ aluminum. Add $3P$ to $5P$ runout; exclude $h_{\text{cone}}$ from depth.
- Hex proportions: $W=1.5D$, $H=\frac{2}{3}D$, $T=\frac{7}{8}D$. NPT: $1:16$ diametral taper, $\theta_{\text{half}}=1.79^\circ$, $P=1/\text{TPI}$.

![[ed3-03-fastener-and-thread-conventions.webp|420]]
*M12 blind tapped hole, hex proportions, thread profiles, and schematic spring. Section 3.3.*

### Welding Symbols and Intermittent Fillets

$$t=0.7071,s,\quad e=P-L,\quad n_1=\left\lfloor\frac{L_{\text{joint}}-L}{P}\right\rfloor+1,\quad n_2=\left\lfloor\frac{L_{\text{joint}}-P/2-L}{P}\right\rfloor+1$$ $$F_{\text{allow}}=\tau_{\text{allow}},t,(n_1+n_2)L$$

- $s$: leg (mm); $t$: throat (mm); $L$: bead length; $P$: pitch; $e$: clear gap. ISO: `a` = throat, `z` = leg.

![[ed3-04-aws-iso-welding-symbols.webp|420]]
*AWS A2.4 anatomy, ISO 2553 System A dual-line split, and staggered layout. Section 4.3.*

### Surface Texture Roughness

$$R_a=\frac{1}{L}\int_0^L|y(x)|,dx\approx\frac{1}{N}\sum_{i=1}^N|y_i|,\quad R_t=y_{\max}-y_{\min}$$

- $1\ \mu\text{m}=39.37\ \mu\text{in}$ (divide by $0.0254$). Default cutoff: $0.8\text{ mm}$.

![[ed3-05-surface-texture-and-lay.webp|420]]
*ASME B46.1 / ISO 1302 symbol zones, lay codes, and shop process Ra ranges. Section 5.3.*

## 3. Worked answers

### 1. Taper Ratio and Gap Stack-Up

$C=(48.0-36.0)/120.0=0.1000=1:10$ $\alpha=2\arctan(0.0500)=5.72^\circ$ $G_{\text{nom}}=80.00-(24.00+31.50+24.00)=0.50\text{ mm}$ $T_{\text{WC}}=0.12+0.05+0.08+0.05=0.30\text{ mm}$ $T_{\text{RSS}}=\sqrt{0.12^2+0.05^2+0.08^2+0.05^2}=0.161\text{ mm}$ $$\boxed{C=1:10,\ \alpha=5.72^\circ,\ G_{\text{WC}}=0.50\pm0.30\text{ mm},\ G_{\text{RSS}}=0.50\pm0.16\text{ mm}}$$

### 2. True Position at MMC

Given: `Ø12.20 +0.20/-0.10`, Position `Ø0.25 (M)`, $d_{\text{act}}=12.28\text{ mm}$, $\Delta x=+0.16$, $\Delta y=-0.12\text{ mm}$. $\text{MMC}=12.20-0.10=12.10\text{ mm}$ $VC=12.10-0.25=11.85\text{ mm}$ $t_{\text{bonus}}=12.28-12.10=0.18\text{ mm}$, $t_{\text{total}}=0.25+0.18=0.43\text{ mm}$ $D_{\text{pos}}=2\sqrt{0.16^2+(-0.12)^2}=0.400\text{ mm}\le0.430\text{ mm}$ $$\boxed{VC=11.85\text{ mm},\ t_{\text{total}}=\varnothing0.43\text{ mm},\ D_{\text{pos}}=\varnothing0.40\text{ mm (PASS)}}$$

### 3. Blind Hole, Hex Proportions, and `3/4-14 NPT`

Given: `M12×1.75` in cast iron ($L_e=1.5D$, $4P$ runout). $D_{\text{tap}}=12.0-1.75=10.25\text{ mm}$ (std drill $10.2\text{ mm}$) $L_e=18.0\text{ mm}$, $L_{\text{runout}}=7.0\text{ mm}$, $L_{\text{drill,cyl}}=25.0\text{ mm}$ $h_{\text{cone}}=(10.25/2)/\tan59^\circ=3.08\text{ mm}$ $W=18.0\text{ mm}$, $H=8.0\text{ mm}$, $T=10.5\text{ mm}$ $P_{\text{NPT}}=1/14=0.0714\text{ in.}=1.814\text{ mm}$, $\theta_{\text{half}}=\arctan(1/32)=1.79^\circ$ $$\boxed{D_{\text{tap}}=10.2\text{ mm},\ L_{\text{drill,cyl}}=25.0\text{ mm},\ W=18.0,\ H=8.0,\ T=10.5\text{ mm},\ \theta_{\text{half}}=1.79^\circ}$$

### 4. Staggered Intermittent Fillet Weld

Given: $L_{\text{joint}}=950\text{ mm}$, AWS leg `6`, `50-150`, $\tau_{\text{allow}}=145\text{ MPa}$. $t=0.7071(6.0)=4.243\text{ mm}$, $e=150-50=100\text{ mm}$ $n_1=\lfloor(950-50)/150\rfloor+1=7$, $n_2=\lfloor(950-75-50)/150\rfloor+1=6$ $L_{\text{total}}=(7+6)(50)=650\text{ mm}$ $A_{\text{shear}}=(4.2426)(650)=2757.7\text{ mm}^2$ $F_{\text{allow}}=145\times2757.7=399{,}865\text{ N}=399.9\text{ kN}$ $$\boxed{t=4.24\text{ mm},\ e=100\text{ mm},\ n_1=7,\ n_2=6,\ F_{\text{allow}}=399.9\text{ kN}\ (\texttt{a4.2}/\texttt{z6})}$$

### 5. Discrete $R_a$ and $R_t$

Given: spec `1.6`/`0.8` $\mu\text{m}$; $y_i={+0.6,+1.1,+0.4,-0.7,-1.2,-0.5,+0.8,+1.0,-0.9,-0.6}\ \mu\text{m}$. $\sum|y_i|=7.8\ \mu\text{m}$, $R_a=7.8/10=0.78\ \mu\text{m}=30.7\ \mu\text{in}$ $R_t=1.1-(-1.2)=2.30\ \mu\text{m}$ $$\boxed{R_a=0.78\ \mu\text{m}\ (30.7\ \mu\text{in}),\ R_t=2.30\ \mu\text{m}\ (\text{FAIL: }<0.8\ \mu\text{m})}$$

### 6. Assembly Axial Clearance

Given: $L_{\text{hs}}=92.00\pm0.10$, $t_{\text{gk}}=0.80\pm0.10$, $L_{\text{sp}}=6.00\pm0.05$, $L_{\text{bu}}=86.20\pm0.08\text{ mm}$. $c_{\text{nom}}=92.00+0.80-6.00-86.20=0.60\text{ mm}$ $T_{\text{WC}}=0.10+0.10+0.05+0.08=0.33\text{ mm}$ $$\boxed{c=0.60\pm0.33\text{ mm}\ [0.27,\ 0.93]\text{ mm}\ (\text{no crushing})}$$

## 4. Traps

- **Keyseat depth:** Dimension from the opposite side ($S$ or $T$), never the milled-away arc.
- **Taper angle:** Use $(D-d)/(2L)$ for $\tan(\alpha/2)$; do not drop the 2.
- **Reference dims:** Never include `(140)` in a tolerance loop.
- **MMC:** Smallest hole, largest pin.
- **Positional error:** Double $r=\sqrt{\Delta x^2+\Delta y^2}$ before comparing to $\varnothing$ zone.
- **RFS default:** No `(M)`/`(L)` means zero bonus tolerance.
- **ISO 8015 vs. ASME Rule #1:** ISO defaults to independence unless `Ⓔ` appears.
- **Blind hole cone:** Exclude the $118^\circ$ drill cone from stated cylindrical depth.
- **Hex vs. square:** Draw 3 visible faces for hex, 2 for square.
- **AWS vs. ISO 2553 System A:** AWS below = arrow side; ISO solid = arrow side, dashed = other side.
- **ISO `a` vs. `z`:** `a` = throat ($0.7071s$); `z` = leg ($s$).
- **AWS `L-P`:** `P` is pitch, not gap ($e=P-L$). Fillet vertical leg stays on the left.
- **$R_a$ mean & band:** Sum $|y_i|$ (not signed $y_i$) and check lower limits in stacked pairs.
- **Sectioning:** Keep shafts, bolts, keys, pins, and webs unhatched longitudinally; fill thin gaskets solid black.
