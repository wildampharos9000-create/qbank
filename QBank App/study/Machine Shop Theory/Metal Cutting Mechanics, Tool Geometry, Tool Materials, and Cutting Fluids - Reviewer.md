---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Machine Shop Theory
topic: "Machine tools & operations"
drill: mshop-metal-cutting-mechanics-tool
board-subject: MD
tags:
  - machine-shop-theory
  - metal-cutting
  - tool-geometry
  - tool-materials
  - cutting-fluids
  - taylor-tool-life
  - reviewer
---
# Metal Cutting Mechanics, Tool Geometry, Tool Materials, and Cutting Fluids - Reviewer

> [!abstract] What this lesson asks for
> - Solve orthogonal wedge angles, chip ratio, shear plane angle, shear strain, and cutting velocities.
> - Resolve forces on Merchant's circle for shear stress, friction, power split, and specific cutting energy.
> - Decode the ASA 7-element tool signature, choose rake and clearance angles, and compute ideal turning roughness.
> - Match tool materials, CVD/PVD coatings, and cutting fluids to workpiece alloys and operations.
> - Calibrate Taylor's tool-life law, find minimum-cost and maximum-production speeds, and compute rpm, MRR, and motor power.

Full treatment, derivations, and worked steps: [[Metal Cutting Mechanics, Tool Geometry, Tool Materials, and Cutting Fluids]].

## 1. Terms

- **Orthogonal cutting wedge:** A 2D edge perpendicular to cutting velocity. Three angles sum to $90^\circ$: rake ($\alpha$, face to cut normal), lip/wedge ($\beta$, solid tool), and clearance/relief ($\gamma$, flank to cut surface). Deformation occurs in the primary shear zone (chip), secondary zone (rake friction), and tertiary zone (flank rubbing).
- **Chip types:** **Continuous** (ductile metals, high speed, fine feed, positive rake; best finish, needs chip breakers); **discontinuous** (brittle metals like cast iron, or ductile metals at low speed/heavy feed); **built-up edge (BUE)** (welded metal on rake face at low-to-medium speed; rough finish, pulls out tool particles); **serrated** (adiabatic shear bands in titanium, nickel superalloys, hardened steel).

![[mcm-01-orthogonal-cutting-chip-zones.webp|420]]
*Orthogonal cutting wedge, deformation zones, and velocity triangle.*

- **ASA 7-element signature:** Strict order $\alpha_b\text{-}\alpha_s\text{-}\theta_e\text{-}\theta_s\text{-}C_e\text{-}C_s\text{-}r_n$: back rake, side rake, end relief, side relief, end cutting edge angle (ECEA, $8^\circ$ to $15^\circ$), side cutting edge angle (SCEA, $0^\circ$ to $30^\circ$), and nose radius ($r_n$). Raising $C_s$ thins the chip and cushions entry shock, but raises radial force.
- **Rake and relief angles:** Positive rake ($+5^\circ$ to $+35^\circ$) cuts force and BUE on steel ($8^\circ$ to $15^\circ$) and aluminum ($20^\circ$ to $35^\circ$). Zero rake ($0^\circ$) prevents digging in on free-cutting brass. Negative rake ($-5^\circ$ to $-10^\circ$) holds brittle carbides, ceramics, and CBN in compression. Relief is $5^\circ$ to $7^\circ$ (HSS on steel); small shafts need larger front clearance than large shafts.

![[mcm-03-asa-single-point-tool-geometry.webp|420]]
*Three-view ASA single-point tool geometry and seven signature elements.*

- **Tool materials (toughness falls, red hardness and speed rise down the table):**

| Material | Red hardness | Typical use |
|---|---|---|
| Carbon steel ($0.8$ to $1.3\%$ C) | $200$ to $250{}^\circ\text{C}$ | Hand tools, low-speed taps/dies |
| HSS (T 18-4-1 W-Cr-V; M Mo) | $\sim 600{}^\circ\text{C}$ ($\sim 62\text{ HRC}$) | Drills, taps, broaches, end mills, interrupted cuts |
| Cast cobalt (Stellite, Co-Cr-W) | $\sim 800{}^\circ\text{C}$ | Deep continuous roughing; not heat-treatable |
| Cemented carbide (WC-Co; +TiC/TaC) | $900$ to $1000{}^\circ\text{C}$ | Production cuts at $2\times$ to $5\times$ HSS speed |
| Cermets (TiC/TiCN in Ni/Co) | $1000$ to $1100{}^\circ\text{C}$ | High-speed steel finishing |
| Ceramics ($\text{Al}_2\text{O}_3$, $\text{Si}_3\text{N}_4$) | $1200{}^\circ\text{C}+$ | High-speed dry cutting, negative rake; brittle |
| CBN | $>1000{}^\circ\text{C}$ ($>1800{}^\circ\text{F}$) | Hard turning steels ($>45\text{ HRC}$) and superalloys |
| Diamond (PCD / single-crystal) | $\sim 700{}^\circ\text{C}$ | Nonferrous (Al, Cu, brass) and composites only; dissolves in iron |

![[mcm-04-tool-materials-hardness-toughness.webp|420]]
*Hot hardness versus temperature and hardness-toughness trade-off.*

- **Coatings:** **CVD** ($900$ to $1050{}^\circ\text{C}$) deposits thick multilayers ($\text{TiCN}+\text{Al}_2\text{O}_3+\text{TiN}$) for continuous turning. **PVD** ($400$ to $550{}^\circ\text{C}$) keeps sharp edges with compressive stress ($\text{TiAlN}$) for milling, drills, and interrupted cuts.
- **Tool wear and ISO 3685:** Mechanisms: abrasion, adhesion, diffusion ($>800{}^\circ\text{C}$), and oxidation (notch wear). **Flank wear ($V_B$)** follows break-in, steady linear, and rapid failure stages; ISO 3685 tool life is uniform $V_B=0.30\text{ mm}$ ($V_{B,\max}=0.60\text{ mm}$). **Crater wear ($K_T$)** hollows the rake face via diffusion.
- **Machinability (AISI B1112):** Cold-drawn AISI B1112 steel is the $100\%$ baseline ($180\text{ fpm}$ with HSS). Sulfur (MnS) and lead act as internal chip breakers and lubricants.
- **Cutting heat and fluids:** Primary shear generates $70\%$ to $75\%$ of heat; rake friction generates $20\%$ to $25\%$. At high carbide speed, $75\%$ to $85\%$ leaves in the chip, $10\%$ to $15\%$ enters the tool, and $5\%$ to $10\%$ enters the work. **Straight oils** (mineral + fatty + EP S/Cl/P) lubricate best for tapping, threading, and broaching. **Soluble oils (emulsions)** balance cooling and lubrication at 1:10 to 1:20 oil-to-water for general turning/drilling (1:4 to 1:80 across heavy-to-grinding). **Semi-synthetics** ($5\%$ to $30\%$ oil) suit CNC; **synthetics** ($0\%$ oil) cool best for grinding. Plain water cools best ($c_p=4.18\text{ kJ/(kg}\cdot\text{K)}$) but rusts iron without sal soda ($\text{Na}_2\text{CO}_3$) or oil.

> [!tip] Quick fact
> Machine gray cast iron dry or with compressed air; its graphite flakes self-lubricate, while liquid coolant turns iron dust into an abrasive paste that scores machine ways.

![[mcm-06-cutting-heat-partition-and-fluids.webp|420]]
*Cutting heat partition by speed and cooling-versus-lubrication fluid classes.*

## 2. Formulas

### Orthogonal cutting and Merchant's circle
Rake $\alpha$, lip $\beta$, clearance $\gamma$, thicknesses $t_0, t_c$, width $w$, shear angle $\phi$, speed $V$, forces $F_c, F_t$ ($\text{N}$):
$$\alpha+\beta+\gamma=90^\circ,\qquad \theta_{\text{cut}}=\beta+\gamma=90^\circ-\alpha$$
$$r=\frac{t_0}{t_c}=\frac{V_c}{V}<1,\qquad r_c=\frac{1}{r}>1,\qquad \tan\phi=\frac{r\cos\alpha}{1-r\sin\alpha}$$
$$\gamma_s=\cot\phi+\tan(\phi-\alpha),\qquad V_c=Vr,\qquad V_s=\frac{V\cos\alpha}{\cos(\phi-\alpha)}$$

![[mcm-02-merchant-force-circle.webp|420]]
*Merchant's force circle linking $(F_c, F_t)$, $(F_s, F_n)$, and $(F, N)$ on diameter $R$.*

$$R=\sqrt{F_c^2+F_t^2}=\sqrt{F_s^2+F_n^2}=\sqrt{F^2+N^2}$$
$$F_s=F_c\cos\phi-F_t\sin\phi,\qquad F_n=F_c\sin\phi+F_t\cos\phi,\qquad \tau_s=\frac{F_s}{A_s}=\frac{F_s\sin\phi}{t_0 w}$$
$$F=F_c\sin\alpha+F_t\cos\alpha,\qquad N=F_c\cos\alpha-F_t\sin\alpha,\qquad \mu=\tan\beta_f=\frac{F}{N}$$
$$\phi_{\text{Merchant}}=45^\circ+\frac{\alpha}{2}-\frac{\beta_f}{2}$$
$$P_c=F_c V=F_s V_s+FV_c=u\cdot\text{MRR},\qquad u=\frac{P_c}{\text{MRR}}=\frac{F_c}{t_0 w}$$
Units: $1\text{ J/mm}^3=1\text{ W}\cdot\text{s/mm}^3=1000\text{ N/mm}^2=1\text{ GPa}$.

### Surface roughness, Taylor tool life, and economics
Feed $f$, nose radius $r_n$, life $T$ ($\text{min}$), change time $t_c$ ($\text{min}$), edge cost $C_t$, rate $C_o$ ($\text{cost/min}$):
$$R_{\max}\approx\frac{f^2}{8r_n},\qquad R_a\approx\frac{f^2}{32r_n},\qquad \kappa_r=90^\circ-C_s$$
$$VT^n=C,\qquad n=\frac{\ln(V_2/V_1)}{\ln(T_1/T_2)},\qquad VT^n f^a d^b=K$$
Typical $n$: HSS $0.08$ to $0.20$ ($0.125$), carbide $0.20$ to $0.35$ ($0.25$), ceramic $0.40$ to $0.70$ ($0.50$).
$$T_{\min}=\left(\frac{1}{n}-1\right)\left(t_c+\frac{C_t}{C_o}\right),\qquad T_{\max}=\left(\frac{1}{n}-1\right)t_c,\qquad V_{\text{opt}}=\frac{C}{T_{\text{opt}}^n}$$

![[mcm-05-tool-wear-taylor-life-curve.webp|420]]
*Flank wear stages with ISO 3685 limit and log-log Taylor lines.*

### Spindle rpm, feed rate, MRR, and motor power
Diameter $D$, depth $d$, efficiency $\eta_m$ ($0.75$ to $0.85$), coolant flow $\dot{m}$ ($\text{kg/s}$):
$$N=\frac{1000V}{\pi D}\ \text{(SI: m/min, mm)},\qquad N=\frac{12V}{\pi D}\approx\frac{4V}{D}\ \text{(US: fpm, in)}$$
$$v_f=fN,\qquad \text{MRR}=Vfd,\qquad P_m=\frac{P_c}{\eta_m},\qquad \dot{Q}_{\text{cool}}=\dot{m}c_p\Delta T$$

## 3. Worked answers

### 1. Orthogonal wedge, shear angle, strain, and velocities
Given: $t_0=0.25\text{ mm}$, $t_c=0.55\text{ mm}$, $V=120\text{ m/min}$, $\gamma=6^\circ$, $\beta=74^\circ$.
$$\alpha=90^\circ-74^\circ-6^\circ=\boxed{10^\circ},\qquad \theta_{\text{cut}}=74^\circ+6^\circ=\boxed{80^\circ}$$
$$r=\frac{0.25\text{ mm}}{0.55\text{ mm}}=\boxed{0.455},\qquad r_c=\frac{0.55\text{ mm}}{0.25\text{ mm}}=\boxed{2.20}$$
$$\phi=\arctan\!\left(\frac{0.4545\cos 10^\circ}{1-0.4545\sin 10^\circ}\right)=\boxed{25.9^\circ}$$
$$\gamma_s=\cot(25.92^\circ)+\tan(25.92^\circ-10^\circ)=\boxed{2.34}$$
$$V_c=(120\text{ m/min})(0.4545)=\boxed{54.6\text{ m/min}},\qquad V_s=\frac{(120\text{ m/min})\cos 10^\circ}{\cos(15.92^\circ)}=\boxed{122.9\text{ m/min}}$$

### 2. Merchant's circle, shear stress, friction, and power
Given: $t_0=0.20\text{ mm}$, $w=3.0\text{ mm}$, $\alpha=12^\circ$, $V=150\text{ m/min}=2.50\text{ m/s}$, $r=0.48$, $F_c=820\text{ N}$, $F_t=340\text{ N}$.
$$\phi=\arctan\!\left(\frac{0.48\cos 12^\circ}{1-0.48\sin 12^\circ}\right)=\boxed{27.5^\circ},\qquad A_s=\frac{(0.20\text{ mm})(3.0\text{ mm})}{\sin 27.54^\circ}=\boxed{1.30\text{ mm}^2}$$
$$R=\sqrt{(820\text{ N})^2+(340\text{ N})^2}=\boxed{888\text{ N}}$$
$$F_s=820\cos 27.54^\circ-340\sin 27.54^\circ=\boxed{570\text{ N}},\qquad F_n=820\sin 27.54^\circ+340\cos 27.54^\circ=\boxed{681\text{ N}}$$
$$\tau_s=\frac{569.8\text{ N}}{1.297\text{ mm}^2}=\boxed{439\text{ MPa}}$$
$$F=820\sin 12^\circ+340\cos 12^\circ=\boxed{503\text{ N}},\qquad N=820\cos 12^\circ-340\sin 12^\circ=\boxed{731\text{ N}}$$
$$\mu=\frac{503.1\text{ N}}{731.4\text{ N}}=\boxed{0.688},\qquad \beta_f=\arctan(0.688)=\boxed{34.5^\circ},\qquad \phi_{\text{Merchant}}=45^\circ+\frac{12^\circ-34.52^\circ}{2}=\boxed{33.7^\circ}$$
$$P_c=(820\text{ N})(2.50\text{ m/s})=\boxed{2.05\text{ kW}}\quad(P_f=603.7\text{ W},\ P_s=1446.3\text{ W})$$
$$u=\frac{2050\text{ W}}{(2500\text{ mm/s})(0.20\text{ mm})(3.0\text{ mm})}=\boxed{1.37\text{ J/mm}^3}\ (1367\text{ MPa})$$

### 3. ASA signature and ideal roughness
Given: ASA `8-14-6-6-10-15-1.2` ($\text{mm}$), $f=0.20\text{ mm/rev}$.
Elements: $\alpha_b=8^\circ$, $\alpha_s=14^\circ$, $\theta_e=6^\circ$, $\theta_s=6^\circ$, $C_e=10^\circ$, $C_s=15^\circ$, $r_n=1.2\text{ mm}$.
$$\kappa_r=90^\circ-15^\circ=\boxed{75^\circ}$$
$$R_{\max}=\frac{(0.20\text{ mm})^2}{8(1.2\text{ mm})}=\boxed{4.17\,\mu\text{m}},\qquad R_a=\frac{(0.20\text{ mm})^2}{32(1.2\text{ mm})}=\boxed{1.04\,\mu\text{m}}$$

### 4. Two-point Taylor calibration
Given: $(30\text{ m/min},80\text{ min})$, $(60\text{ m/min},8\text{ min})$.
$$n=\frac{\ln(60/30)}{\ln(80/8)}=\boxed{0.301},\qquad C=(30\text{ m/min})(80)^{0.3010}=\boxed{112.2\text{ m/min}}$$
$$V_3=\frac{112.2\text{ m/min}}{(4)^{0.3010}}=\boxed{73.9\text{ m/min}}$$
At $+25\%$ speed ($V_{\text{new}}=37.5\text{ m/min}$):
$$T_{\text{new}}=\left(\frac{112.2}{37.5}\right)^{1/0.3010}=\boxed{38.1\text{ min}}\ (\boxed{52.3\%}\text{ drop})$$

### 5. Minimum-cost and maximum-production speeds
Given: $n=0.125$, $C=70\text{ m/min}$, $t_c=3.0\text{ min}$, $C_o=10\text{ PHP/min}$, $C_t=120\text{ PHP}$; $\frac{1}{n}-1=7$.
$$T_{\min}=7\!\left(3.0+\frac{120}{10}\right)\text{ min}=\boxed{105\text{ min}},\qquad V_{\min}=\frac{70\text{ m/min}}{(105.0)^{0.125}}=\boxed{39.1\text{ m/min}}$$
$$T_{\max}=7(3.0\text{ min})=\boxed{21.0\text{ min}},\qquad V_{\max}=\frac{70\text{ m/min}}{(21.0)^{0.125}}=\boxed{47.8\text{ m/min}}$$

### 6. Spindle rpm, MRR, force, and motor power
Part A (SI): $D=75\text{ mm}$, $V=95\text{ m/min}$, $f=0.30\text{ mm/rev}$, $d=2.5\text{ mm}$, $u=2.4\text{ W}\cdot\text{s/mm}^3$, $\eta_m=0.80$.
$$N=\frac{1000(95\text{ m/min})}{\pi(75\text{ mm})}=\boxed{403\text{ rpm}},\qquad v_f=(0.30\text{ mm/rev})(403.2\text{ rpm})=\boxed{121\text{ mm/min}}$$
$$\text{MRR}=(95\,000\text{ mm/min})(0.30\text{ mm})(2.5\text{ mm})=\boxed{71.25\text{ cm}^3/\text{min}}\ (1187.5\text{ mm}^3/\text{s})$$
$$P_c=(2.4\text{ W}\cdot\text{s/mm}^3)(1187.5\text{ mm}^3/\text{s})=\boxed{2.85\text{ kW}},\qquad F_c=\frac{2850\text{ W}}{95/60\text{ m/s}}=\boxed{1800\text{ N}}$$
$$P_m=\frac{2.85\text{ kW}}{0.80}=\boxed{3.56\text{ kW}}\ (\boxed{4.78\text{ hp}})$$
Part B (US): $D=2.5\text{ in}$, $V=225\text{ fpm}$.
$$N_{\text{exact}}=\frac{12(225\text{ fpm})}{\pi(2.5\text{ in})}=\boxed{344\text{ rpm}},\qquad N_{\text{shop}}=\frac{4(225)}{2.5}=\boxed{360\text{ rpm}}\ (+4.7\%)$$

### 7. Heat partition and coolant rise
Given: $P_c=4200\text{ W}$ ($75\%$ chip, $15\%$ tool, $10\%$ work); $Q=4.0\text{ L/min}$, $\rho=1.0\text{ kg/L}$, $c_p=4180\text{ J/(kg}\cdot\text{K)}$, $60\%$ absorbed.
$$\dot{Q}_{\text{chip}}=\boxed{3150\text{ W}},\qquad \dot{Q}_{\text{tool}}=\boxed{630\text{ W}},\qquad \dot{Q}_{\text{work}}=\boxed{420\text{ W}}$$
$$\dot{m}=\frac{(4.0\text{ L/min})(1.0\text{ kg/L})}{60\text{ s/min}}=0.06667\text{ kg/s}$$
$$\Delta T=\frac{0.60(4200\text{ J/s})}{(0.06667\text{ kg/s})(4180\text{ J/(kg}\cdot\text{K)})}=\boxed{9.04{}^\circ\text{C}}$$

## 4. Traps

- **Inverting the Taylor log ratio:** Use $n=\ln(V_2/V_1)/\ln(T_1/T_2)$ with opposite indices; $\ln(T_2/T_1)$ gives a negative $n$.
- **Minutes vs. seconds in $P_c=u\cdot\text{MRR}$:** Divide $\text{MRR}$ ($\text{mm}^3/\text{min}$) by $60$ before multiplying by $u$ ($\text{W}\cdot\text{s/mm}^3$).
- **Lead angle vs. SCEA vs. entering angle:** *Machinery's Handbook* lead angle matches ASA SCEA $C_s$ (from feed normal), while ISO entering angle is $\kappa_r=90^\circ-C_s$.
- **Positive rake everywhere:** Brass requires $0^\circ$ rake to stop digging in; carbides and ceramics use negative rake to load the edge in compression.
- **Diamond on steel:** Diamond dissolves into hot iron; use **CBN** for hardened steel ($>45\text{ HRC}$) and diamond only for nonferrous alloys and composites.
- **Soluble oil dilution:** General steel cutting uses **1:10 to 1:20** oil-to-water (often keyed **1:20**); full shop range spans **1:4 to 1:80**.
- **Front clearance vs. diameter:** Small-diameter shafts need **larger** front clearance; large-diameter shafts allow **smaller** clearance.
- **Motor power efficiency:** Divide cutting power by $\eta_m$ ($P_m=P_c/\eta_m>P_c$); never multiply.
