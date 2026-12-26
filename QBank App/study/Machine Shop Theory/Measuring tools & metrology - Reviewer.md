---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Machine Shop Theory
topic: "Measuring tools & metrology"
drill: mshop-measuring-tools-and-metrology
board-subject: MD
tags:
  - machine-shop-theory
  - measuring-tools
  - metrology
  - reviewer
---

# Measuring tools & metrology - Reviewer

> [!abstract] What this lesson asks for
> - Accuracy, repeatability (precision), least count, sensitivity, traceability, line vs. end standards, and ISO 1 ($20\ {}^\circ\text{C}$).
> - Abbe, cosine, parallax, and differential thermal expansion errors.
> - Vernier calipers, micrometers (outside, inside, depth, thread), zero error, and dial indicators.
> - M87 gauge-block stacking, Vernier bevel protractors, sine bars ($45^\circ$ limit), and taper per foot (TPF).
> - Taylor's principle and unilateral GO/NOT-GO limit plug gauge sizing ($10\%$ tolerance and wear allowance).
> - Surface roughness ($R_a$, $R_q$), waviness, lay, optical flats, and shop instrument matching.

Full treatment and derivations: [[Measuring tools & metrology]].

## 1. Terms

- **Accuracy:** Closeness to the true size; limited by systematic error (bias).
- **Repeatability (precision):** Same reading repeatedly under identical conditions. Most critical characteristic of a measuring instrument because bias can be calibrated out, while scatter cannot.
- **Resolution (least count, LC):** Smallest readable increment.
- **Sensitivity:** Ratio of output movement to input change.
- **Calibration traceability:** Unbroken chain linking a shop tool to SI standards.
- **Rule of 10 (10:1):** Instrument resolution should be at least 10 times finer than the part tolerance.
- **Line vs. end standards:** Line standards use engraved lines (steel rule, Vernier; parallax error, no contact wear). End standards use flat parallel end faces (gauge blocks, pin gauges; highest accuracy, no parallax, wear with use).
- **ISO 1 reference temperature:** $20\ {}^\circ\text{C}$ ($68\ {}^\circ\text{F}$).

![[mt-01-metrology-errors-and-abbe-principle.webp|420]]
*Abbe offset tilt in calipers versus in-line micrometers, cosine error, and differential thermal expansion at $20\ {}^\circ\text{C}$. Jain Ch. 1 to 2; ISO 1.*

- **Abbe's principle:** Scale axis must be collinear with the measured dimension. Micrometers satisfy it ($d=0$); calipers violate it.
- **Transfer tools and conventions:** Spring calipers (outside, inside, hermaphrodite/jenny) transfer sizes to a steel rule. **Try square** size runs from the **inner edge of the stock to the end of the blade**. **Pipe** uses nominal ID; **tubing** uses exact OD. Wire gauges: higher numbers are thinner (#25 < #20). A 12 in. foot rule has 48 quarter-inch and 96 eighth-inch divisions.
- **Vernier calipers:** Metric (50-div $0.02\text{ mm}$; 20-div $0.05\text{ mm}$) and imperial (25-div $0.001\text{ in.}$) measure OD, ID, blind-hole depth, and steps. The **gear tooth Vernier** measures pitch-line chordal thickness.
- **Micrometers:** Outside (C-frame, anvil, spindle, lock nut, sleeve, thimble, ratchet stop for uniform pressure; anvils lapped to $1\text{ }\mu\text{in.}$ rms; imperial barrel marks $0.025\text{ in.}$ apart). Inside uses extension rods for accurate bores. **Depth micrometer** has **no anvil** and reads in reverse. Screw-thread micrometer ($60^\circ$ spindle, V-anvil) measures pitch diameter.
- **Comparators and optical projectors:** Dial calipers read $0.01\text{ mm}$ or $0.001\text{ in.}$ Dial indicators / DTIs are comparators for runout (TIR), concentricity (eccentricity $=\text{TIR}/2$), and alignment. Optical projectors ($10\times$ to $100\times$) give non-contact accuracy to $0.001\text{ mm}$.
- **Gauge blocks (Johansson):** Lapped blocks joined by sliding and twisting (**wringing**). Clean with chamois leather or lint-free linen cloth only. ISO 3650 grades: K/00 (calibration), 0 (inspection), 1 (toolroom), 2 (workshop).
- **Angular tools:** Universal Vernier bevel protractor reads to $5'$. A **sine bar** is specified by roller center distance $L$ and requires slip gauges on a surface plate. An angle iron is a $90^\circ$ fixture, not a measuring tool.
- **Limit gauges and Taylor's principle:** Fixed gauges verify pass/fail without numeric readings. **GO** checks MMC ($H_{\min}$ or $S_{\max}$) over full engagement length; **NOT-GO** checks LMC ($H_{\max}$ or $S_{\min}$) locally at a short length.

![[mt-05-limit-gauges-and-taylors-principle.webp|420]]
*Limit plug gauge (long GO at MMC vs. short NOT-GO at LMC) and unilateral tolerance inside a $25.000^{+0.050}_{-0.000}\text{ mm}$ hole. Jain Ch. 4; Galyer & Shotbolt Ch. 6.*

- **Common gauges:** Plain plug (bores), ring/snap (shafts), thread plug (internal threads), thread ring (external threads), feeler (narrow gaps, valve clearance, coupling alignment), radius, and screw pitch gauges.
- **Surface texture (ASME B46.1):** **Roughness** (fine tool marks), **waviness** (wider vibration/warping undulations), **lay** (pattern direction), **flaws** (random scratches/cracks). **Profilometer** measures $\mu\text{in.}$ rms or $\mu\text{m}$ $R_a$. Typical finishes: rough cuts $\ge 500\text{ }\mu\text{in.}$, ordinary machining $63$ to $125\text{ }\mu\text{in.}$, grinding $8$ to $32\text{ }\mu\text{in.}$, honing/lapping $2$ to $8\text{ }\mu\text{in.}$, mirror finish and micrometer anvils $\approx 1\text{ }\mu\text{in.}$ rms.
- **Surface plates, V-blocks, and optical flats:** Granite resists rust and burrs. Grey cast iron uses graphite flakes for self-lubrication and damping. V-blocks hold round stock. Optical flats check flatness under monochromatic light.

| Instrument | Quantity | Board Detail |
| :---- | :---- | :---- |
| Tachometer | Speed (rpm) | Centrifugal, eddy-current, or optical |
| Tesla dynamometer | High-speed power | Fluid-friction discs; small viscous force |
| Rotameter | Liquid/gas flow | Tapered vertical glass tube with float |
| Hot-wire anemometer | Air/gas velocity | Cooled heated wire resistance |
| Saybolt viscometer | Viscosity (ASTM) | Efflux time (SSU) for $60\text{ mL}$ |
| Pyrometer | High temperature | Non-contact radiation or optical |
| Piezoelectric crystal | Dynamic force/pressure | Very high output impedance |

## 2. Formulas

Conversions: $1\text{ }\mu\text{m}=0.001\text{ mm}=10^{-6}\text{ m}\approx 39.37\text{ }\mu\text{in.}$; $1\text{ mil}=0.001\text{ in.}=25.4\text{ }\mu\text{m}$.

Error relations ($d$ offset, $\theta$ tilt in rad, $\phi$ misalignment, $T_{\text{ref}}=20\ {}^\circ\text{C}$, $\alpha$ CTE in $/{}^\circ\text{C}$): $$e_{\text{Abbe}}=d\tan\theta\approx d\theta,\qquad L_m=\frac{L}{\cos\phi},\qquad \Delta y_m=\Delta y\cos\phi$$ $$L_p(T)=L_0[1+\alpha_p(T-T_{\text{ref}})],\qquad L_{\text{app}}=L_0[1+(\alpha_p-\alpha_g)(T-T_{\text{ref}})]$$

![[mt-02-vernier-caliper-and-scale-reading.webp|420]]
*Vernier caliper modes and magnified $0.02\text{ mm}$ reading ($28.68\text{ mm}$). Krar Sec. 3; Jain Ch. 3.*

Vernier, micrometer, and bevel protractor ($n$ VSD $=m$ MSD; subtract $+\text{ZE}$, add magnitude of $-\text{ZE}$): $$\text{LC}_{\text{vernier}}=\text{MSD}\left(\frac{n-m}{n}\right),\qquad R_{\text{true}}=\text{MSR}+(\text{VSR}\times\text{LC})-\text{ZE}$$ $$\text{LC}_{\text{mic}}=\frac{p}{N_{\text{thimble}}},\qquad \text{LC}_{\text{protractor}}=2^\circ-\frac{23^\circ}{12}=5'$$

![[mt-03-micrometer-anatomy-and-reading.webp|420]]
*Outside micrometer anatomy and $0.01\text{ mm}$ metric reading ($11.82\text{ mm}$). Krar Sec. 3; Jain Ch. 3.*

Metric mic: $p=0.50\text{ mm}, N=50\implies 0.01\text{ mm}$. Imperial mic: $40\text{ TPI}$ ($p=0.025\text{ in.}$), $N=25\implies 0.001\text{ in.}$

![[mt-04-sine-bar-and-gauge-block-stack.webp|420]]
*Sine bar right triangle ($L$ as hypotenuse) and error sensitivity past $45^\circ$. Jain Ch. 5; Galyer & Shotbolt Ch. 4.*

Sine bar ($\theta\le 45^\circ$, $\Delta\theta$ in rad) and taper ($D,d,L$ in inches for TPF in $\text{in./ft}$): $$\sin\theta=\frac{h}{L},\qquad \Delta\theta=\frac{\Delta h}{L\cos\theta},\qquad \text{TPF}=\frac{D-d}{L}\times 12,\qquad \tan\left(\frac{\alpha}{2}\right)=\frac{D-d}{2L}$$

![[mt-06-surface-texture-and-optical-flat.webp|420]]
*Roughness vs. waviness profile and monochromatic optical-flat fringes. ASME B46.1; Jain Ch. 8 to 9.*

Gauge tolerance $T_g=0.10,T_w$; wear allowance $W\approx 0.05$ to $0.10,T_w$ (GO only). Helium light: $\lambda=0.5876\text{ }\mu\text{m}$, $\lambda/2=0.2938\text{ }\mu\text{m}\approx 11.6\text{ }\mu\text{in.}$: $$R_a=\frac{1}{n}\sum_{i=1}^{n}|y_i|,\qquad R_q=\sqrt{\frac{1}{n}\sum_{i=1}^{n}y_i^2},\qquad \Delta h=N\left(\frac{\lambda}{2}\right)$$

## 3. Worked answers

**1. Thermal expansion** (Al $L_0=20.021\text{ mm}$ at $20\ {}^\circ\text{C}$, steel gauge at $30\ {}^\circ\text{C}$, $\alpha_{\text{Al}}=24.7\times 10^{-6}\ /^\circ\text{C}$, $\alpha_{\text{steel}}=10.8\times 10^{-6}\ /^\circ\text{C}$) $\Delta T=30-20=10\ {}^\circ\text{C}$ $L_{\text{Al}}=20.021[1+(24.7\times 10^{-6})(10)]=\boxed{20.026\text{ mm}}$ $L_{\text{app}}=20.021[1+(24.7-10.8)\times 10^{-6}(10)]=\boxed{20.024\text{ mm}}$

**2. Vernier caliper** (a) Metric (50-div on $49\text{ mm}$, $\text{ZE}=+2$ div, MSR $=28\text{ mm}$, VSR $=34$): $\text{LC}=1.0/50=\boxed{0.02\text{ mm}}$; $\text{ZE}=+0.04\text{ mm}$ $R_{\text{true}}=28.0+34(0.02)-(+0.04)=\boxed{28.64\text{ mm}}$ (b) Imperial (25-div on $0.600\text{ in.}$, MSR $=1.375\text{ in.}$, VSR $=14$): $\text{LC}=0.025/25=\boxed{0.001\text{ in.}}$; $R=1.375+14(0.001)=\boxed{1.389\text{ in.}}$

**3. Micrometers** (a) Metric outside ($\text{ZE}=-0.02\text{ mm}$, sleeve $11.50\text{ mm}$, thimble $32$): $R_{\text{true}}=11.50+32(0.01)-(-0.02)=\boxed{11.84\text{ mm}}$ (b) Imperial outside ($0.400+2(0.025)=0.450\text{ in.}$, thimble $18$): $R=0.450+18(0.001)=\boxed{0.468\text{ in.}}$ (c) Metric depth (reverse scale, covered mark $18.50\text{ mm}$, thimble $27$): $\text{Depth}=18.50+27(0.01)=\boxed{18.77\text{ mm}}$

**4. Gauge blocks, sine bar, and taper** (a) M87 stack for $47.385\text{ mm}$: $47.385-1.005=46.38$; $46.38-1.38=45.00$; $45.00-5.00=40.00\text{ mm}$ $\boxed{1.005+1.38+5.00+40.00\text{ mm (4 blocks)}}$ (b) $200\text{ mm}$ sine bar at $25^\circ 30'$, $\Delta h=0.005\text{ mm}$: $h=200\sin 25.5^\circ=\boxed{86.102\text{ mm}}$ $\Delta\theta_{25.5^\circ}=0.005/(200\cos 25.5^\circ)=2.770\times 10^{-5}\text{ rad}=\boxed{5.71''}$ $\Delta\theta_{60^\circ}=0.005/(200\cos 60^\circ)=5.000\times 10^{-5}\text{ rad}=\boxed{10.31''}$ (c) $D=1.125\text{ in.}$, $d=0.750\text{ in.}$, $L=2.0\text{ in.}$: $\text{TPF}=(1.125-0.750)/2.0\times 12=\boxed{2.25\text{ in./ft}}$ $\alpha/2=\arctan[(1.125-0.750)/4.0]=\boxed{5.356^\circ}$

**5. Limit plug gauge** (hole $25.000^{+0.050}_{-0.000}\text{ mm}$, $T_g=W=10\%,T_w$) $T_w=0.050\text{ mm}$; $T_g=0.005\text{ mm}$; $W=0.005\text{ mm}$ GO: $25.000+0.005=25.005$ to $25.005+0.005=\boxed{25.005\text{ to }25.010\text{ mm}}$ NOT-GO: $25.050-0.005=25.045$ to $25.050=\boxed{25.045\text{ to }25.050\text{ mm}}$

**6. Roughness and optical flat** (a) $y={+0.8,+1.4,+0.9,-0.7,-1.5,-1.0,+0.6,+1.3,-0.8,-1.0}\text{ }\mu\text{m}$: $\sum|y_i|=10.00\text{ }\mu\text{m}$, $R_a=10.00/10=\boxed{1.00\text{ }\mu\text{m}\ (39.4\text{ }\mu\text{in.})}$ $\sum y_i^2=10.84\text{ }\mu\text{m}^2$, $R_q=\sqrt{10.84/10}=\boxed{1.04\text{ }\mu\text{m}\ (41.0\text{ }\mu\text{in.})}$ (b) Optical flat, $\lambda=0.5876\text{ }\mu\text{m}$, $N=3.5$ fringes: $\Delta h=3.5(0.5876/2)=\boxed{1.028\text{ }\mu\text{m}\ (40.5\text{ }\mu\text{in.})}$

## 4. Traps

1. **Accuracy vs. repeatability vs. least count:** Closeness to truth, repeat consistency, and smallest increment are distinct terms.
2. **Sine bar:** $L$ is the hypotenuse ($\sin\theta=h/L$), never the base. Needs slip gauges; above $45^\circ$, set $90^\circ-\theta$ on an angle plate.
3. **Micrometer barrel and parts:** Imperial marks are $0.025\text{ in.}$ apart ($40\text{ TPI}$). A "head screw" is not a part; the ratchet stop gives uniform pressure.
4. **Depth micrometer:** No anvil; sleeve reads in reverse (read last *covered* mark).
5. **Thermal expansion stem:** Check whether the prompt asks for actual part length or apparent gauge reading.
6. **Gauge block cleaning:** Use chamois leather or linen cloth, never a brush or cotton waste.
7. **GO / NOT-GO:** GO enters, NOT-GO stops. Apply wear allowance only to GO.
8. **Thread gauges:** Internal threads use thread plug; external use thread ring.
9. **Angle iron:** Workholding fixture, not an angle-measuring tool.
10. **Roughness:** $R_q$ (rms) is always larger than $R_a$ ($\approx 1.11,R_a$ sine). Mirror/anvil $\approx 1\text{ }\mu\text{in.}$; rough cut $\ge 500\text{ }\mu\text{in.}$
11. **Sizing:** Pipe uses nominal ID, tubing uses OD; higher wire gauge numbers are smaller; try square runs from inner stock edge to blade tip.
