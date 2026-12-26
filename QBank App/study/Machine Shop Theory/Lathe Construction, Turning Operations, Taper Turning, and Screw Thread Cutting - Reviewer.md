---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Machine Shop Theory
topic: "Machine tools & operations"
drill: mshop-lathe-construction-turning
board-subject: MD
tags:
  - machine-shop-theory
  - lathe
  - turning
  - taper-turning
  - screw-threading
  - reviewer
---

# Lathe Construction, Turning Operations, Taper Turning, and Screw Thread Cutting - Reviewer

> [!abstract] What this lesson asks for
> - Identify engine lathe assemblies, size ratings, and production lathe variants.
> - Select chucks, centers, mandrels, and slender-shaft rests, and compare shaft bending deflection.
> - Distinguish turning operations (knurling as cold forming) and compute center-height angle shifts.
> - Compute taper ratio, TPF, half-angle, tailstock set-over, and standard taper dimensions.
> - Size inch and 127-tooth metric change gears, compound infeed ($29^\circ$ to $29.5^\circ$), and chasing dial rules.
> - Compute turning, facing, and threading times, exact vs. approximate MRR, motor power, and ideal roughness.

Full treatment, derivations, and worked steps: [[Lathe Construction, Turning Operations, Taper Turning, and Screw Thread Cutting]].

## 1. Terms

- **Bed and ways:** Cast from **gray cast iron** for vibration damping, compressive strength, and wear resistance; inverted-V and flat ways guide carriage and tailstock.
- **Headstock and back gear:** Holds hollow spindle and speed gears; **back gear** lowers rpm and multiplies torque for heavy cuts, large diameters, or threading.
- **Quick-change gearbox:** Links spindle to feed rod and lead screw via tumbler gears to select feeds or pitches.
- **Carriage:** **Saddle** (rides ways), **cross-slide** (radial cut/facing), **compound rest** (swiveling graduated slide), **tool post**, and **apron** (feed clutches and **split half-nut**).
- **Tailstock:** Right-end support with Morse taper quill; offsets laterally for shallow external tapers.
- **Feed rod vs. lead screw:** **Feed rod** drives routine feeds; **lead screw** (precision Acme) engages only via the split half-nut for threading.
- **Lathe size:** **Swing over bed** ($= 2H_c$) and **max distance between centers**. Example: "$14 \times 40$" means $14\text{ in}$ swing and $40\text{ in}$ between centers.

![[ltt-01-engine-lathe-anatomy.webp|420]]
*Engine lathe assemblies, center height $H_c$, and swing over bed. Krar Sec. 10; Chapman Pt. 2.*

| Variant | Distinction | Use |
| :---- | :---- | :---- |
| **Bench** | Small workbench unit ($<250\text{ mm}$ swing) | Instrument parts, pins |
| **Toolroom** | Tighter bearings, finer lead screw, taper attachment | Gauges, dies, prototypes |
| **Turret (saddle)** | 6-station hex turret on bed ways | Heavy batch work |
| **Capstan (ram)** | Hex turret on sliding ram over clamped saddle | Fast light bar work |
| **Automatic screw** | Cam/CNC bar feed; multi-spindle cuts 4 to 8 bars | Mass fasteners, bushings |
| **Swiss-type** | Sliding headstock feeds bar through guide bushing | Ultra-slender shafts |
| **Vertical turret** | Vertical spindle with horizontal rotary chuck | Massive wide short parts |

- **Chucks and faceplate:** **3-jaw universal** self-centers round/hex stock ($\sim 0.05$ to $0.10\text{ mm}$ runout). **4-jaw independent** holds irregular work and trues to $<0.01\text{ mm}$ (or eccentric setups). **Collet** grips smooth bar ($<0.015\text{ mm}$ runout, $\pm 0.1\text{ mm}$ range). **Faceplate** clamps asymmetric castings with T-bolts and counterweights.
- **Between $60^\circ$ centers:** Uses $60^\circ$ center-drilled ends, drive plate, and **lathe dog** for concentric end-to-end turning. **Dead center** is stationary (must lubricate); **live center** rotates on bearings; **half center** clears facing tools; **pipe center** supports hollow tubes.
- **Lathe mandrel:** Hardened shaft ($\sim 0.0005\text{ in/in}$, $1:2000$ taper) pressed into a finished bore to turn OD concentric between centers. Valid types: **solid (plain), expanding, gang, and taper**.
- **Slender-shaft rests ($L/D > 10$):** **Steady rest** = **3 jaws** bolted to **bed** (stationary). **Follower rest** = **2 jaws** bolted to **saddle** (travels with tool).

![[ltt-02-workholding-and-rests.webp|420]]
*Chucks, between-centers drive, tapered mandrel, and steady vs. follower rests. Krar Sec. 10; Chapman Pt. 2.*

- **Operations:** **Turning** cuts OD axially. **Facing** feeds radially ($V \to 0$ at center). **Boring** enlarges holes with a single-point bar and corrects axis drift (unlike reaming). **Necking** undercuts shoulders; **parting-off** severs stock at $\sim 50\%$ turning speed. **Chamfering** bevels corners ($45^\circ$). **Knurling** is **cold plastic forming** (no chips) that slightly increases OD.
- **Chasing dial (inch on even-TPI lead screw):** **Even TPI**: any line. **Odd TPI**: any numbered line. **Half-threads** ($11\frac{1}{2}$ TPI): opposite numbered lines. **Metric on inch lead screw**: never open half-nut; retract tool and reverse spindle.
- **Defects:** Unintended taper (misaligned tailstock or shaft bending); chatter (excess overhang or loose gibs); facing center pip (off-center tool); torn ductile finish (built-up edge at low speed or dull edge).

## 2. Formulas

### Size, depth of cut, and center-height shift

$$\text{Swing}=2H_c,\qquad d_{\text{cut}}=\frac{D_1-D_2}{2},\qquad \theta=\arcsin!\left(\frac{2h}{D}\right)$$

Above center ($+h$): $\alpha_{\text{eff}}=\alpha_0+\theta$, $\gamma_{\text{eff}}=\gamma_0-\theta$ (rubbing risk). Below center ($-h$): $\alpha_{\text{eff}}=\alpha_0-\theta$, $\gamma_{\text{eff}}=\gamma_0+\theta$.

![[ltt-03-lathe-operations-center-height.webp|420]]
*Lathe operations and center-height shift $\theta = \arcsin(2h/D)$. Krar Sec. 10; Chapman Pt. 2.*

### Tapers and tailstock set-over

$$T=\frac{D-d}{l},\qquad \text{TPF}=12!\left(\frac{D-d}{l}\right),\qquad \tan\alpha=\frac{D-d}{2l}=\frac{T}{2}=\frac{\text{TPF}}{24}$$

$$S=\frac{L(D-d)}{2l}=\frac{L\cdot\text{TPF}}{24}\ (\text{shop}),\qquad S_{\text{exact}}=L\sin\alpha$$

Here $D$ = large dia, $d$ = small dia, $l$ = tapered length, $L$ = **total length between centers**, $\alpha$ = half-angle ($2\alpha$ included). Set-over handles shallow external tapers ($\alpha \lesssim 8^\circ$); compound rest cuts short steep tapers; taper attachment cuts accurate external/internal tapers.

| Standard taper | Taper (in/ft) | Rule / use |
| :---- | :---- | :---- |
| **Morse (#0 to #7)** | $\approx 0.600$ to $0.631$ ($\sim 1:20$) | Self-holding; drills, centers, quills |
| **Brown & Sharpe (#1 to #18)** | $0.500$ ($1:24$), except #10 ($0.5161$) | Self-holding; older milling arbors |
| **Jarno (#2 to #20)** | Exactly $0.600$ ($1:20$) | $D=N/8$, $d=N/10$, $l=N/2$ (in) |
| **Taper pins / Jacobs** | $0.250$ ($1:48$) / $0.591$ to $0.979$ | Locking pins / chuck arbors |
| **ASA / NMTB / CAT steep** | $3.500$ ($7:24$, $16^\circ 35'39''$ incl.) | **Self-releasing**; CNC/mill spindles |

![[ltt-04-taper-turning-methods.webp|420]]
*Tailstock set-over ($L$, $l$, $S$, $\alpha$), compound rest, and taper attachment. Krar Sec. 10; MDSP Ref. p. 62.*

### Screw threads and change gears

$$L_t=kp,\qquad \tan\lambda=\frac{L_t}{\pi D_p},\qquad d_{\text{comp}}=\frac{h_{\text{ext}}}{\cos 29.5^\circ}\approx 1.149,h_{\text{ext}}$$

$$\frac{\text{Drivers}}{\text{Driven}}=\frac{L_t}{L_{\text{ls}}}=\frac{\text{TPI}_{\text{ls}}}{\text{TPI}_{\text{work}}}\ (\text{1-start inch}),\qquad \frac{\text{Drivers}}{\text{Driven}}=\frac{5,L_t,\text{TPI}_{\text{ls}}}{127}\ (\text{metric on inch})$$

Here $k$ = starts, $p$ = pitch, $L_t$ = lead (mm in metric formula; $25.4=127/5$), $D_p$ = pitch dia, $\lambda$ = helix angle. ISO $60^\circ$ external: $H=0.86603p$, $h_{\text{ext}}=0.61343p$, $D_p=D-0.64952p$ (compound at $29^\circ$ to $29.5^\circ$). Whitworth ($55^\circ$): $0.6403p$; Acme ($29^\circ$): $0.5p+\text{clearance}$; Square: $0.5p$.

![[ltt-05-thread-cutting-kinematics.webp|420]]
*ISO $60^\circ$ profile with $29.5^\circ$ infeed and change-gear train. Krar Sec. 10; Machinery's Handbook 31st ed.*

### Machining time, MRR, power, and roughness

$$N=\frac{1000V}{\pi D}\ (\text{SI}),\qquad N=\frac{12V}{\pi D}\approx\frac{4V}{D}\ (\text{US}),\qquad n_p=\left\lceil\frac{D_1-D_2}{2d_{\max}}\right\rceil$$

$$t_m=\frac{L+A+O}{fN},\qquad t_{\text{face}}=\frac{D/2+A}{fN}\ (\text{solid})\ \text{or}\ \frac{(D_o-D_i)/2+A}{fN}\ (\text{tube}),\qquad t_{\text{thread}}=n_{\text{passes}}!\left(\frac{L+A+O}{L_t N_{\text{thread}}}\right)$$

$$\text{MRR}_{\text{exact}}=\pi D_{\text{avg}}d_{\text{cut}}fN,\qquad \text{MRR}_{\text{approx}}=1000Vfd_{\text{cut}},\qquad P_c=u\cdot\text{MRR},\qquad P_m=\frac{P_c}{\eta_m}$$

$$R_{\max}\approx\frac{f^2}{8r_n},\qquad R_a\approx\frac{f^2}{32r_n}$$

Divide $\text{MRR}$ ($\text{mm}^3/\text{min}$) by $60$ for $\text{mm}^3/\text{s}$ before multiplying by $u$ ($\text{J/mm}^3$) to get $P_c$ (W). $D_{\text{avg}}=(D_1+D_2)/2$; $r_n$ = nose radius.

![[ltt-06-turning-time-mrr-passes.webp|420]]
*Multi-pass turning geometry ($A$, $L$, $O$, $d_{\text{cut}}$) and rpm vs. diameter. Groover Ch. 21.*

## 3. Worked answers

### 3.1 Slender-shaft deflection

Given: $E=200,000\text{ N/mm}^2$, $D=25\text{ mm}$, $L=320\text{ mm}$, $F_r=350\text{ N}$.

- $L/D=320/25=\boxed{12.80}>10$; $I=\frac{\pi(25\text{ mm})^4}{64}=19,174.76\text{ mm}^4$
- Cantilever: $\delta_{\text{cant}}=\frac{(350\text{ N})(320\text{ mm})^3}{3(200,000\text{ N/mm}^2)(19,174.76\text{ mm}^4)}=\boxed{0.997\text{ mm}}$
- Between centers: $\delta_{\text{ss}}=\frac{0.9969\text{ mm}}{16}=\boxed{0.0623\text{ mm}}$
- Centers + midspan steady rest ($L/2$): $\delta_{\text{rest}}=\frac{0.0623\text{ mm}}{8}=\boxed{0.0078\text{ mm}}$ ($7.8\ \mu\text{m}$)

### 3.2 Center-height error and depth of cut

Given: (a) $\alpha_0=8^\circ$, $\gamma_0=7^\circ$, $h=2.0\text{ mm}$, $D=40\text{ mm}$; (b) $64\text{ mm}\to 52\text{ mm}$ in 2 passes.

- $\theta=\arcsin!\left(\frac{2(2.0\text{ mm})}{40\text{ mm}}\right)=\boxed{5.74^\circ}$
- Above ($+h$): $\alpha_{\text{eff}}=8^\circ+5.74^\circ=\boxed{13.74^\circ}$, $\gamma_{\text{eff}}=7^\circ-5.74^\circ=\boxed{1.26^\circ}$
- Below ($-h$): $\alpha_{\text{eff}}=8^\circ-5.74^\circ=\boxed{2.26^\circ}$, $\gamma_{\text{eff}}=7^\circ+5.74^\circ=\boxed{12.74^\circ}$
- Depth/pass: $d_{\text{cut}}=\frac{64-52\text{ mm}}{2(2)}=\boxed{3.00\text{ mm/pass}}$

### 3.3 Tailstock set-over and Jarno #12

Given: (a) $L=360\text{ mm}$, $l=150\text{ mm}$, $D=54\text{ mm}$, $d=42\text{ mm}$; (b) Jarno #$12$.

- $T=\frac{54-42\text{ mm}}{150\text{ mm}}=0.0800\text{ mm/mm}=\boxed{1:12.5}$
- $\alpha=\arctan!\left(\frac{54-42}{2(150)}\right)=\boxed{2.29^\circ}$, $2\alpha=\boxed{4.58^\circ}$
- $S_{\text{std}}=\frac{(360\text{ mm})(54-42\text{ mm})}{2(150\text{ mm})}=\boxed{14.40\text{ mm}}$ ($S_{\text{exact}}=360\sin 2.291^\circ=14.39\text{ mm}$)
- Jarno #$12$: $D=\frac{12}{8}=\boxed{1.500\text{ in}}$, $d=\frac{12}{10}=\boxed{1.200\text{ in}}$, $l=\frac{12}{2}=\boxed{6.000\text{ in}}$, $\text{TPF}=\boxed{0.600\text{ in/ft}}$

### 3.4 Change gears and `M20 x 2.5` infeed

Given: $4\text{ TPI}$ lead screw; gears $20$ to $120\text{T}$ (step $5$) + $127\text{T}$.

- $11\text{ TPI}$ simple: $\frac{4}{11}=\boxed{\frac{20\text{T}}{55\text{T}}}$ (or $40\text{T}/110\text{T}$)
- $18\text{ TPI}$ compound ($20$ to $100\text{T}$): $\frac{4}{18}=\frac{2}{9}=\left(\frac{1}{3}\right)!\left(\frac{2}{3}\right)=\boxed{\frac{20\text{T}\times 30\text{T}}{60\text{T}\times 45\text{T}}}$
- `M20 x 2.5` ($L_t=2.5\text{ mm}$): $\frac{5(2.5)(4)}{127}=\boxed{\frac{50\text{T}}{127\text{T}}}$
- $h_{\text{ext}}=0.61343(2.5\text{ mm})=\boxed{1.534\text{ mm}}$, $d_{\text{comp}}=\frac{1.5336\text{ mm}}{\cos 29.5^\circ}=\boxed{1.762\text{ mm}}$
- $D_p=20.0-0.64952(2.5)=18.376\text{ mm}$; $\lambda=\arctan!\left(\frac{2.5}{\pi\times 18.376}\right)=\boxed{2.48^\circ}$

### 3.5 Multi-pass turning, facing, MRR, power, and roughness

Given: $u=2.4\text{ J/mm}^3$, $D_1=60\to D_2=48\text{ mm}$, $L=240\text{ mm}$, $A+O=10\text{ mm}$, $r_n=0.80\text{ mm}$, $V=100\text{ m/min}$ (constant/pass), $f=0.25\text{ mm/rev}$, $d_{\max}=3.0\text{ mm}$, $\eta_m=0.80$, $A_{\text{face}}=2\text{ mm}$ on $48\text{ mm}$ end.

- $n_p=\frac{60-48\text{ mm}}{2(3.0\text{ mm})}=\boxed{2\text{ passes}}$ ($60\to 54\to 48\text{ mm}$)
- Pass 1: $N_1=\frac{1000(100)}{\pi(60)}=530.52\text{ rpm}$; $t_1=\frac{250\text{ mm}}{(0.25)(530.52)}=1.885\text{ min}$
- Pass 2: $N_2=\frac{1000(100)}{\pi(54)}=589.46\text{ rpm}$; $t_2=\frac{250\text{ mm}}{(0.25)(589.46)}=1.696\text{ min}$; $t_{\text{turn}}=\boxed{3.58\text{ min}}$ ($215\text{ s}$)
- Facing: $N_{\text{face}}=\frac{1000(100)}{\pi(48)}=663.15\text{ rpm}$; $t_{\text{face}}=\frac{24+2\text{ mm}}{(0.25)(663.15)}=\boxed{0.157\text{ min}}$ ($9.4\text{ s}$)
- Pass 1 MRR ($D_{\text{avg}}=57\text{ mm}$): $\text{MRR}_{\text{exact}}=\pi(57)(3.0)(0.25)(530.52)=\boxed{71,250\text{ mm}^3/\text{min}}$ ($1187.5\text{ mm}^3/\text{s}$)
- Power: $P_c=(2.4\text{ J/mm}^3)(1187.5\text{ mm}^3/\text{s})=2.85\text{ kW}$; $P_m=\frac{2.85}{0.80}=\boxed{3.56\text{ kW}}$ (approx: $3.75\text{ kW}$, $+5.3\%$)
- Roughness: $R_{\max}=\frac{(0.25\text{ mm})^2}{8(0.80\text{ mm})}=\boxed{9.77\ \mu\text{m}}$; $R_a=\frac{9.77\ \mu\text{m}}{4}=\boxed{2.44\ \mu\text{m}}$

## 4. Traps

1. **Tapered length $l$ vs. total length $L$:** Always put **total bar length $L$** in the numerator of $S=\frac{L(D-d)}{2l}$.
2. **Half-angle $\alpha$ vs. included angle $2\alpha$:** Compound rest and taper attachment both set to $\alpha$, never $2\alpha$.
3. **"Contraction mandrel" distractor:** Valid mandrels are solid, expanding, gang, and taper; contraction mandrel does not exist.
4. **Knurling as cutting:** Knurling is **cold plastic forming** (no chips) and slightly increases OD.
5. **Full diameter $D$ in facing time:** Solid-bar facing travels only the radius $D/2+A$, not $D+A$.
6. **Inverted change-gear ratio:** Put lead screw TPI on top ($\text{TPI}_{\text{ls}}/\text{TPI}_{\text{work}}$); finer threads give ratio $<1$.
7. **Pitch $p$ instead of lead $L_t=kp$:** Multi-start change gears and threading time always use lead $L_t$.
8. **Opening the half-nut on metric-on-inch threading:** Keep the half-nut locked and reverse the spindle between passes.
9. **Using the lead screw for routine turning:** Use the **feed rod** for normal feeds so the lead screw stays accurate.
10. **Swapping steady and follower rests:** Steady rest = **3 jaws** on **bed**; follower rest = **2 jaws** on **saddle**.
11. **Depth of cut vs. diameter reduction:** Removing $6\text{ mm}$ off diameter is a **$3\text{ mm}$ radial depth of cut**.
12. **Swing over bed and MRR units:** Swing $=2H_c$ (diameter, not radius); divide $\text{MRR}$ ($\text{mm}^3/\text{min}$) by $60$ before multiplying by $u$ ($\text{J/mm}^3$).
