---
type: reviewer
area: Machine Design, Materials and Shop Practice
subject: Manufacturing and Industrial Processes
topic: "Forming, forging & other processes"
drill: mfg-sheet-metal-forming-processes
board-subject: MD
tags:
  - manufacturing-and-industrial-processes
  - sheet-metal
  - press-work
  - shearing
  - bending
  - deep-drawing
  - reviewer
---

# Sheet Metal Forming Processes - Reviewer

> [!abstract] What this lesson asks for
> - Classify foil, sheet, plate, formability traits, and press dies (simple, compound, combination, progressive).
> - Distinguish shearing operations, sheared-edge zones, and blanking-versus-piercing clearance sizing.
> - Solve cutting force ($F=StL$), mild-steel shop tonnage ($80dt$), max holes per stroke, punching energy, flywheel power, and energy-limited dimensions.
> - Solve bend allowance ($BA$), blank length, V-bending/edge-bending forces, and springback radius ($R_f$).
> - Solve deep-drawing blank diameter ($D_b$), $DR$, $r$, $t/D_b$, drawing and blank-holder forces, and match cup defects to causes and remedies.
> - Match stretch forming, roll forming, conventional/shear spinning (sine law), hydroforming, ironing, embossing, coining, and HERF to parts.

Full treatment, derivations and every worked step: [[Sheet Metal Forming Processes]].

## 1. Terms

- **Foil, sheet, and plate:** Foil is thinner than $0.15,\text{mm}$ ($0.006,\text{in}$). Sheet spans $0.4,\text{mm}$ ($\frac{1}{64},\text{in}$) to $6,\text{mm}$ ($\frac{1}{4},\text{in}$), almost always cold worked for tight tolerances and scale-free finish. Plate exceeds $6,\text{mm}$ ($\frac{1}{4},\text{in}$).
- **Formability and anisotropy:** High ductility, low $Y/TS$, fine grain size, and high strain-hardening exponent ($n$) aid forming. Cold rolling causes planar anisotropy ($\Delta R$, directional ductility in-plane) and normal anisotropy ($\bar{R}$, resistance to thinning).
- **Presses and tooling:** Mechanical flywheel presses run fast blanking; hydraulic presses give steady force for deep drawing. Tooling includes the punch (male, on ram), die (female, on bolster), stripper plate (holds strip on return), and stops or pilots (strip registration).

| Die Type | Stations | Operations per Stroke | Primary Use |
| :---- | :---- | :---- | :---- |
| **Simple** | 1 | 1 cut or 1 bend | Low cost; low-to-medium runs |
| **Compound** | 1 | 2+ cuts simultaneously (pierce + blank) | High concentricity (washers) |
| **Combination** | 1 | Cut + form simultaneously (blank + draw) | Shearing + forming in 1 hit |
| **Progressive** | 2+ | 1 finished part/stroke once strip fills | Mass production; uses pilots |

![[d4b-4-die-types.png|420]]
*Simple, compound, and progressive press dies. Adapted from Groover, Ch. 20, and Kalpakjian & Schmid, Ch. 16.*

- **Blanking vs. piercing:** Blanking keeps the cut-out piece (blank); the surrounding skeleton is scrap. Piercing (punching) keeps the holed sheet and discards the slug.
- **Other shearing cuts:** Parting removes a scrap bridge between blanks; cutoff splits along one line with zero scrap. Slitting uses rotary blades on wide coils. Notching cuts strip edges; trimming removes excess flange; shaving takes a $\sim 10\%,t$ finishing cut; lancing partially cuts and bends a tab without detaching it; dinking punches soft sheet against a block; nibbling takes rapid overlapping bites. Fine blanking uses a V-ring, counter-pressure pad, and $\sim 1\%,t$ clearance for a square burnished edge.
- **Sheared-edge zones:** Top to bottom: rollover ($5\%$ to $15\%,t$), smooth burnish ($20\%$ to $40\%,t$), angled fracture zone, and sharp burr. Die bores have a straight die land plus $0.25^\circ$ to $1.5^\circ$ angular draft so slugs drop freely.

![[d4b-4-shearing-clearance.png|420]]
*Die clearance, sheared-edge zones, and punch-versus-die sizing rules. Adapted from Groover, Ch. 20.*

- **Beveled punch:** Grinding a shear angle onto the punch or die cuts progressively, cutting peak force while keeping total work energy nearly unchanged.
- **V-bending vs. edge bending:** V-bending uses air bending, bottoming, or coining in a V-die. Edge (wiping) bending clamps one end with a pressure pad ($F_h$) and wipes the flange ($\le 90^\circ$ without cams). Related bends: flanging, hemming ($180^\circ$ fold), seaming, curling, U-bending.
- **Neutral axis and springback:** Outer fibers stretch and inner fibers compress, shifting the neutral axis inward from $0.5t$. Bending perpendicular to the rolling direction allows a tighter $R_{\min}$. Elastic recovery (springback) opens the unloaded bend ($\alpha_b<\alpha'_b$, $R_f>R_i$); counter it by overbending, bottoming/coining, or stretch bending.

![[d4b-4-bending-mechanics.png|420]]
*V-bending vs. edge bending, neutral axis shift, and springback recovery. Adapted from Groover, Ch. 20.*

- **Deep drawing:** A blank ($D_b$) pulls over die radius $R_d$ into a cup ($D_p$, height $h$) under blank-holder force $F_h$. Flange hoop compression causes wrinkling; wall tension near punch nose $R_p$ causes tearing if $DR>\text{LDR}$.

| Defect | Primary Cause | Remedy |
| :---- | :---- | :---- |
| **Wrinkling (flange)** | Low $F_h$ or $t/D_b<1\%$ | Raise $F_h$; add draw beads or thicker blank |
| **Wrinkling (wall)** | Wrinkled flange pulled in, or large $c$ | Raise $F_h$; tighten $c$ toward $1.1t$ |
| **Tearing** | $DR>\text{LDR}$, high $F_h$, sharp $R_d/R_p$, poor lube | Redraw in stages, lower $F_h$, enlarge $R_d/R_p$, lube |
| **Earing** | Planar anisotropy ($\Delta R$) of rolled sheet | Annealed/isotropic sheet; trim ears |
| **Galling / scratches** | Rough tooling or lubricant breakdown | Polish radii; use EP lubricant |
| **Stretcher strains** | Yield-point elongation (Lüders bands) | Cold temper (skin) pass ($0.5\%$ to $1.5\%$) |

![[d4b-4-deep-drawing.png|420]]
*Deep-drawing tooling geometry and five characteristic cup defects. Adapted from Groover, Ch. 20, and Kalpakjian & Schmid, Ch. 16.*

- **Specialty forming:** Stretch forming pulls sheet past yield $Y$ over a form block (minimal springback; aircraft skins). Roll forming bends strip through progressive stands for long uniform profiles (channels, gutters). Conventional spinning keeps $t_f\approx t_0$ on a mandrel; shear spinning thins cones via the sine law; tube spinning thins cylinders axially. Hydroforming expands tubes or sheet with fluid pressure ($100$ to $400,\text{MPa}$). Ironing thins cup walls ($c<t$); embossing forms shallow ribs at constant $t$; coining stamps sharp relief with local thinning. Explosive forming uses underwater shock waves into a female die (large domes); electromagnetic forming uses pulsed Lorentz forces on high-conductivity metals (Al, Cu).

![[d4b-4-other-forming.png|420]]
*Stretch forming, shear spinning (sine law), roll forming, and explosive forming. Adapted from Groover, Ch. 20, and Kalpakjian & Schmid, Ch. 16.*

## 2. Formulas

### Shearing, clearance, energy, and press power

$$c=a,t$$

- $c$: radial clearance/side ($\text{mm},\text{in}$); $a=0.045$ (soft Al), $0.060$ (cold-rolled steel, brass, soft SS), $0.075$ (hard SS). Diametral clearance is $2c$.
- **Blanking** ($D_b$): $D_{\text{die}}=D_b$, $D_{\text{punch}}=D_b-2c$. **Piercing** ($D_h$): $D_{\text{punch}}=D_h$, $D_{\text{die}}=D_h+2c$.

$$F=S,t,L=\tau_{\text{ult}},t,L \qquad (S\approx 0.7,TS\text{ if }S\text{ omitted})$$

- $L$: perimeter ($\pi d$ round, $4s$ square, $2(a+b)$ rectangle, $w$ straight); $\tau_{\text{ult}}$ in $\text{MPa}$ ($\text{N/mm}^2$) or $\text{psi}$.
- **Cleveland mild-steel shop rule** (no $\tau_{\text{ult}}$ given; implied $\tau_{\text{ult}}\approx 50.93,\text{ksi}$): $F_{\text{tons}}=80,d,t$ ($d,t$ in inches; short tons of $2{,}000,\text{lb}$).
- **Max holes/stroke:** $n_{\max}=\lfloor F_{\text{press}}/F_1\rfloor$ (truncate down).

$$E=\frac{1}{2}F_{\max}t=\frac{1}{2}\tau_{\text{ult}}Lt^2 \qquad P=\frac{E,n}{60}$$

- $E$: cut energy ($\text{J}$ with $F$ in $\text{N}$, $t$ in $\text{m}$; board $c_p=0.50$; textbook $E=c_p F_{\max}t$); $n$: holes/min; $P$: power ($\text{W}$, or $\text{kW}$ for $E$ in $\text{kJ}$). From $E=P,\Delta\tau$: $s=E/(2\tau_{\text{ult}}t^2)$, $w=2E/(\tau_{\text{ult}}t^2)$, $t=\sqrt{2E/(\tau_{\text{ult}}\pi d)}$.

![[d4b-4-shearing-force-energy.png|420]]
*Punch force vs. stroke with the board triangular work model and beveled-punch force reduction. Adapted from Kalpakjian & Schmid, Ch. 16.*

### Bending, deep drawing, and shear spinning

$$BA=2\pi\frac{A}{360}(R+K_{ba}t) \qquad F_b=K_{bf}\frac{TS,w,t^2}{D}$$

- $A$: bend rotation ($^\circ$); $K_{ba}=0.33$ ($R<2t$) or $0.50$ ($R\ge 2t$); $K_{bf}=1.33$ (V), $0.33$ (edge), $0.67$ (U); $w$: bend width; $D$: die span.
- **Min radius & springback:** $R_{\min}\approx t(50/r_{\text{RA}}-1)$, $SB=(\alpha'_b-\alpha_b)/\alpha_b$, and

$$\frac{R_i}{R_f}=4\left(\frac{R_i Y}{E t}\right)^3-3\left(\frac{R_i Y}{E t}\right)+1$$

$$D_b=\sqrt{D_p^2+4D_p h} \qquad DR=\frac{D_b}{D_p}\le 2.0 \qquad r=1-\frac{1}{DR}\le 0.50$$

- Single-stage limits: $DR\le 2.0$ ($\text{LDR}$), $r\le 50\%$, $t/D_b\ge 1\%$, cup clearance $c\approx 1.1t$.

$$F_{\max}=\pi D_p t,(TS)\left(\frac{D_b}{D_p}-0.7\right) \qquad F_h=0.015,Y,\pi\left[D_b^2-(D_p+2.2t+2R_d)^2\right]$$

- **Shear spinning sine law:** $t_f=t_0\sin\alpha$ ($\alpha$ = cone half-angle).

## 3. Worked answers

**1. Washer sizing** ($D_b=50.0,\text{mm}$, $D_h=22.0,\text{mm}$, $t=3.0,\text{mm}$, $a=0.060$): $c=(0.060)(3.0,\text{mm})=0.180,\text{mm}$; $2c=0.360,\text{mm}$ Blanking: die $=\boxed{50.000,\text{mm}}$; punch $=50.000-0.360=\boxed{49.640,\text{mm}}$ Piercing: punch $=\boxed{22.000,\text{mm}}$; die $=22.000+0.360=\boxed{22.360,\text{mm}}$

**2. Punching force with FS decoy:** (a) $d=25,\text{mm}$, $t=0.9525,\text{mm}$, $\tau_{\text{ult}}=400,\text{MPa}$: $F=(400,\text{N/mm}^2)(\pi)(25,\text{mm})(0.9525,\text{mm})=29{,}924,\text{N}=\boxed{29.92,\text{kN}}$ (b) $d=2.0,\text{in}$, $t=0.50,\text{in}$, $\tau_{\text{ult}}=200,\text{MPa}$, $FS=4$ (ignore $FS$): $\tau_{\text{ult}}=(200,\text{MPa})(145.0377,\text{psi/MPa})=29{,}007.55,\text{psi}$ $F=(29{,}007.55,\text{lb/in}^2)(\pi)(2.0,\text{in})(0.50,\text{in})=\boxed{91{,}130,\text{lb}}$

**3. Cleveland $80dt$ rule** (mild steel, no $\tau_{\text{ult}}$): (a) $d=3,\text{in}$, $t=0.25,\text{in}$: $F_{\text{tons}}=80(3,\text{in})(0.25,\text{in})=\boxed{60.0,\text{tons}}$ (b) $6$ holes, $d=2,\text{in}$, $t=0.50,\text{in}$: $F_{\text{total}}=6\times 80(2,\text{in})(0.50,\text{in})=\boxed{480.0,\text{tons}}$

**4. Max holes/stroke** ($d=0.50,\text{in}$, $t=0.125,\text{in}$, $F_{\text{press}}=50,\text{tons}$, $\tau_{\text{ult}}=52,\text{ksi}$, $FS=3$ ignored): $F_{\text{press}}=(50,\text{tons})(2{,}000,\text{lb/ton})=100{,}000,\text{lb}$ $F_1=(52{,}000,\text{lb/in}^2)(\pi)(0.50,\text{in})(0.125,\text{in})=10{,}210.18,\text{lb}$ $n_{\max}=\lfloor 100{,}000/10{,}210.18\rfloor=\lfloor 9.794\rfloor=\boxed{9,\text{holes}}$

**5. Punching energy and flywheel power:** (a) $10,\text{holes/min}$, $d=30,\text{mm}$, $t=25,\text{mm}$, $\tau_{\text{ult}}=400,\text{MPa}$: $F=(400,\text{N/mm}^2)(\pi)(30,\text{mm})(25,\text{mm})=942{,}478,\text{N}=\boxed{942.48,\text{kN}}$ $E=\frac{1}{2}(942{,}478,\text{N})(0.025,\text{m})=11{,}781,\text{J}=\boxed{11.78,\text{kJ}}$ $P=(11.781,\text{kJ})(10,\text{holes/min})/(60,\text{s/min})=\boxed{1.96,\text{kW}}$ (b) $15,\text{holes/min}$, $d=3,\text{in}=0.0762,\text{m}$, $t=1.5,\text{in}=0.0381,\text{m}$, $\tau_{\text{ult}}=250,\text{MPa}$: $F=(250\times 10^6,\text{Pa})(\pi)(0.0762,\text{m})(0.0381,\text{m})=2{,}280{,}184,\text{N}$ $E=\frac{1}{2}(2{,}280{,}184,\text{N})(0.0381,\text{m})=43{,}437.5,\text{J}=43.44,\text{kJ}$ $P=(43.4375,\text{kJ})(15)/(60,\text{s})=\boxed{10.86,\text{kW}}$

**6. Energy-limited sizing** ($\tau_{\text{ult}}=420,\text{MPa}$): (a) Square, $t=25,\text{mm}$, $E=8,\text{kJ}$: $s=8{,}000,\text{J}/[2(420\times 10^6,\text{Pa})(0.025,\text{m})^2]=0.01524,\text{m}=\boxed{15.24,\text{mm}}$ (b) Straight shear, $t=50,\text{mm}$, $P=5,\text{kW}$, $\Delta\tau=10,\text{s}$: $E=(5{,}000,\text{W})(10,\text{s})=50{,}000,\text{J}$ $w=2(50{,}000,\text{J})/[(420\times 10^6,\text{Pa})(0.050,\text{m})^2]=0.09524,\text{m}=\boxed{95.24,\text{mm}}$ (c) Round, $d=25,\text{mm}$, $E=7,\text{kJ}$: $t=\sqrt{2(7{,}000,\text{J})/[(420\times 10^6,\text{Pa})(\pi)(0.025,\text{m})]}=0.02060,\text{m}=\boxed{20.60,\text{mm}}$

**7. V-bending** ($w=250,\text{mm}$, $t=3.2,\text{mm}$, $A=90^\circ$, $D=25,\text{mm}$, $R_i=4.8,\text{mm}$, legs $35,55,\text{mm}$, $TS=450,\text{MPa}$, $Y=300,\text{MPa}$, $E=207,\text{GPa}$): $R_i/t=4.8/3.2=1.50<2.0\implies K_{ba}=0.33$ $BA=2\pi(90/360)[4.8+(0.33)(3.2)],\text{mm}=\boxed{9.20,\text{mm}}$; $L_{\text{blank}}=35+55+9.20=\boxed{99.20,\text{mm}}$ $F_b=1.33(450,\text{N/mm}^2)(250,\text{mm})(3.2,\text{mm})^2/(25,\text{mm})=61{,}286,\text{N}=\boxed{61.29,\text{kN}}$ $u=(4.8)(300)/[(207{,}000)(3.2)]=0.002174$; $R_i/R_f=4u^3-3u+1=0.99348$ $R_f=4.8,\text{mm}/0.99348=\boxed{4.832,\text{mm}}$

**8. Deep drawing** ($D_p=75,\text{mm}$, $h=40,\text{mm}$, $t=2.0,\text{mm}$, $Y=175,\text{MPa}$, $TS=350,\text{MPa}$, $R_d=6.0,\text{mm}$, $R_p=3.0,\text{mm}$): $D_b=\sqrt{(75,\text{mm})^2+4(75,\text{mm})(40,\text{mm})}=\boxed{132.76,\text{mm}}$ $DR=132.76/75=\boxed{1.770}\le 2.0$; $r=(132.76-75)/132.76=\boxed{43.51\%}\le 50\%$; $t/D_b=2.0/132.76=\boxed{1.51\%}\ge 1.0\%$ $F_{\max}=\pi(75,\text{mm})(2.0,\text{mm})(350,\text{N/mm}^2)(1.7701-0.7)=176{,}499,\text{N}=\boxed{176.50,\text{kN}}$ $F_h=0.015(175,\text{N/mm}^2)(\pi)[132.76^2-(75+4.4+12.0)^2],\text{mm}^2=76{,}455,\text{N}=\boxed{76.46,\text{kN}}$

## 4. Traps

- **Factor of Safety on punching force:** Ignore any stated $FS$ ($3$ or $4$) for punching force or hole count; punching fractures the sheet at $\tau_{\text{ult}}$.
- **Circle area vs. sheared perimeter:** Use wall area $A_s=\pi d t$, not punch face area $\frac{\pi}{4}d^2$.
- **Rounding up hole count:** Always truncate down ($\lfloor 9.79\rfloor=9$ holes, never $10$).
- **Using $80dt$ when $\tau_{\text{ult}}$ is given:** $80dt$ assumes $\tau_{\text{ult}}\approx 50.93,\text{ksi}$; if $\tau_{\text{ult}}$ is stated, use $F=\tau_{\text{ult}}\pi d t$.
- **Millimeters vs. meters in energy:** Keeping $t$ in $\text{mm}$ with $F$ in $\text{N}$ yields $\text{mJ}$ (off by $1{,}000\times$); convert $t$ to meters before $E=\frac{1}{2}Ft$.
- **Energy convention split:** Board items default to $E=\frac{1}{2}F_{\max}t$ ($c_p=0.50$); textbooks may specify $E=c_p F_{\max}t$ ($c_p=0.35$ to $0.85$).
- **Swapping blanking/piercing or using $c$ instead of $2c$:** Blanking sets die $=D_b$, punch $=D_b-2c$; piercing sets punch $=D_h$, die $=D_h+2c$. Diametral clearance is $2c$.
- **Wrong $K_{ba}$ or $K_{bf}$:** $K_{ba}=0.33$ for $R<2t$, $0.50$ for $R\ge 2t$. $K_{bf}=1.33$ (V-bending), $0.33$ (edge bending).
- **Shearing vs. deep-drawing clearance:** Shearing uses $0.045t$ to $0.075t$; deep drawing uses $c\approx 1.1t$.
- **Earing vs. wrinkling:** Earing comes from planar anisotropy ($\Delta R$); wrinkling comes from hoop compression with low $F_h$ or $t/D_b<1\%$.
