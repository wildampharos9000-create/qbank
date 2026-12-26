---
type: drill-set
generated: drill_to_md
drill: mshop-metal-cutting-mechanics-tool
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Machine Shop Theory
semester: 3rd Year - 1st Semester
topic: "Metal Cutting Mechanics, Tool Geometry, Tool Materials, and Cutting Fluids"
companion: "[[Metal Cutting Mechanics, Tool Geometry, Tool Materials, and Cutting Fluids - Reviewer]]"
tags:
  - drill
---
# Metal Cutting Mechanics, Tool Geometry, Tool Materials, and Cutting Fluids - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Metal Cutting Mechanics, Tool Geometry, Tool Materials, and Cutting Fluids - Reviewer]].

## Formulas from memory

> [!question]- MCMF1. Orthogonal cutting wedge identity relating rake angle $\alpha$, lip angle $\beta$, and clearance angle $\gamma$, plus the cutting angle $\theta_{\text{cut}}$
> $$\alpha + \beta + \gamma = 90^\circ \qquad\text{and}\qquad \theta_{\text{cut}} = \beta + \gamma = 90^\circ - \alpha$$

> [!question]- MCMF2. Chip thickness ratio $r$, chip compression ratio $r_c$, and shear plane angle $\phi$ in orthogonal cutting
> $$r = \frac{t_0}{t_c} = \frac{V_c}{V} < 1, \qquad r_c = \frac{1}{r} > 1, \qquad \tan\phi = \frac{r\cos\alpha}{1 - r\sin\alpha}$$

> [!question]- MCMF3. Shear strain $\gamma_s$, chip velocity $V_c$, and shear velocity $V_s$ in orthogonal cutting
> $$\gamma_s = \cot\phi + \tan(\phi - \alpha), \qquad V_c = V r, \qquad V_s = \frac{V\cos\alpha}{\cos(\phi - \alpha)}$$

> [!question]- MCMF4. Merchant's circle equations for shear force $F_s$, normal shear-plane force $F_n$, and dynamic shear stress $\tau_s$
> $$F_s = F_c\cos\phi - F_t\sin\phi, \qquad F_n = F_c\sin\phi + F_t\cos\phi, \qquad \tau_s = \frac{F_s}{A_s} = \frac{F_s\sin\phi}{t_0 w}$$

> [!question]- MCMF5. Tool-chip friction force $F$, normal force $N$, coefficient of friction $\mu$, and Merchant's minimum-energy shear angle $\phi$
> $$F = F_c\sin\alpha + F_t\cos\alpha, \quad N = F_c\cos\alpha - F_t\sin\alpha, \quad \mu = \tan\beta_f = \frac{F}{N}, \quad \phi = 45^\circ + \frac{\alpha}{2} - \frac{\beta_f}{2}$$

> [!question]- MCMF6. Cutting power balance ($P_c, P_s, P_f$) and specific cutting energy $u$
> $$P_c = F_c V = F_s V_s + F V_c = u \cdot \text{MRR}, \qquad u = \frac{P_c}{\text{MRR}} = \frac{F_c}{t_0 w}$$ with $u$ in $\text{J/mm}^3 = \text{W}\cdot\text{s/mm}^3$.

> [!question]- MCMF7. ASA 7-element single-point tool signature in strict order and its conversion to ISO entering angle $\kappa_r$
> $$\alpha_b\text{-}\alpha_s\text{-}\theta_e\text{-}\theta_s\text{-}C_e\text{-}C_s\text{-}r_n \qquad\text{and}\qquad \kappa_r = 90^\circ - C_s$$ (back rake, side rake, end relief, side relief, ECEA, SCEA, nose radius).

> [!question]- MCMF8. Ideal turning surface roughness: peak-to-valley $R_{\max}$ and arithmetic average $R_a$ in terms of feed $f$ and nose radius $r_n$
> $$R_{\max} \approx \frac{f^2}{8 r_n} \qquad\text{and}\qquad R_a \approx \frac{f^2}{32 r_n}$$ in the same length units as $f$ and $r_n$.

> [!question]- MCMF9. Basic Taylor tool-life equation, two-point formula for $n$, and extended Taylor equation
> $$V T^n = C, \qquad n = \frac{\ln(V_2/V_1)}{\ln(T_1/T_2)}, \qquad V T^n f^a d^b = K$$ with $T$ in min and exponent hierarchy $1 > a > b$.

> [!question]- MCMF10. Gilbert's optimum tool lives for minimum cost per piece ($T_{\min}$) and maximum production rate ($T_{\max}$)
> $$T_{\min} = \left(\frac{1}{n} - 1\right)\left(t_c + \frac{C_t}{C_o}\right), \qquad T_{\max} = \left(\frac{1}{n} - 1\right) t_c, \qquad V_{\text{opt}} = \frac{C}{T_{\text{opt}}^n}$$

> [!question]- MCMF11. Spindle speed $N$ in SI and US customary units, turning MRR, and required motor power $P_m$
> $$N = \frac{1000V}{\pi D}\;(\text{SI}), \quad N = \frac{12V}{\pi D} \approx \frac{4V}{D}\;(\text{US}), \quad \text{MRR} = V f d, \quad P_m = \frac{P_c}{\eta_m}$$

> [!question]- MCMF12. Machinability rating formula referenced to AISI B1112 and coolant bulk temperature rise $\Delta T$
> $$\text{MR} = \frac{V_{60,\text{workpiece}}}{V_{60,\text{B1112}}} \times 100\% \qquad\text{and}\qquad \Delta T = \frac{\dot{Q}_{\text{cool}}}{\dot{m} c_p}$$


## Problems with fresh numbers

### MCMP1

In an orthogonal cutting test on mild steel, uncut chip thickness is $t_0 = 0.20\text{ mm}$, deformed chip thickness is $t_c = 0.40\text{ mm}$, and cutting speed is $V = 80\text{ m/min}$. The tool has clearance angle $\gamma = 7^\circ$ and lip angle $\beta = 70^\circ$.

> [!question]- Part 1. Find the rake angle $\alpha$ (in degrees) and chip thickness ratio $r$.
> **Hint**
>
> Use $\alpha + \beta + \gamma = 90^\circ$ and $r = t_0 / t_c$.
>
> **Work**
>
> $\alpha = 90^\circ - 70^\circ - 7^\circ = 13^\circ$; $r = 0.20 / 0.40 = 0.500$
>
> **Answer:** $alpha = 13.00$ deg; $r = 0.5000$

> [!question]- Part 2. Find the shear plane angle $\phi$ (in degrees) and shear strain $\gamma_s$.
> **Hint**
>
> $\tan\phi = r\cos\alpha / (1 - r\sin\alpha)$ and $\gamma_s = \cot\phi + \tan(\phi - \alpha)$.
>
> **Work**
>
> $\phi = \arctan\left(\frac{0.500\cos 13^\circ}{1 - 0.500\sin 13^\circ}\right) = 28.76^\circ$; $\gamma_s = \cot(28.76^\circ) + \tan(28.76^\circ - 13^\circ) = 2.10$
>
> **Answer:** $phi = 28.76$ deg; $gamma_s = 2.104$

> [!question]- Part 3. Find the chip velocity $V_c$ and shear velocity $V_s$ in $\text{m/min}$.
> **Hint**
>
> $V_c = V r$ and $V_s = V\cos\alpha / \cos(\phi - \alpha)$.
>
> **Work**
>
> $V_c = (80)(0.500) = 40.0\text{ m/min}$; $V_s = \frac{(80)\cos 13^\circ}{\cos(28.76^\circ - 13^\circ)} = 81.0\text{ m/min}$
>
> **Answer:** $Vc = 40.00$ m/min; $Vs = 81.00$ m/min

### MCMP2

An orthogonal turning test on carbon steel uses $t_0 = 0.20\text{ mm}$, $w = 2.5\text{ mm}$, rake angle $\alpha = 14^\circ$, and cutting speed $V = 120\text{ m/min}$. The chip thickness ratio is $r = 0.50$, and the dynamometer reads $F_c = 775\text{ N}$ and $F_t = 340\text{ N}$.

> [!question]- Part 1. Find the shear force $F_s$ (in N) and dynamic shear stress $\tau_s$ (in MPa).
> **Hint**
>
> Find $\phi$ first, then $F_s = F_c\cos\phi - F_t\sin\phi$ and $\tau_s = F_s\sin\phi / (t_0 w)$.
>
> **Work**
>
> $\phi = 28.89^\circ$, $A_s = 1.035\text{ mm}^2$, $F_s = 775\cos 28.89^\circ - 340\sin 28.89^\circ = 514.2\text{ N}$, $\tau_s = 514.2/1.035 = 497.0\text{ MPa}$
>
> **Answer:** $Fs = 514.2$ N; $tau_s = 497.0$ MPa

> [!question]- Part 2. Find the tool-chip friction coefficient $\mu$ and Merchant's theoretical shear angle $\phi_{\text{Merchant}}$ (in degrees).
> **Hint**
>
> $F = F_c\sin\alpha + F_t\cos\alpha$, $N = F_c\cos\alpha - F_t\sin\alpha$, $\mu = F/N = \tan\beta_f$, $\phi_{\text{Merchant}} = 45^\circ + \alpha/2 - \beta_f/2$.
>
> **Work**
>
> $F = 517.4\text{ N}$, $N = 669.7\text{ N}$, $\mu = 0.773$, $\beta_f = 37.69^\circ$, $\phi_{\text{Merchant}} = 45^\circ + 14/2 - 37.69/2 = 33.16^\circ$
>
> **Answer:** $mu = 0.7725$; $phi_Merchant = 33.16$ deg

> [!question]- Part 3. Find the total cutting power $P_c$ (in kW) and specific cutting energy $u$ (in $\text{J/mm}^3$).
> **Hint**
>
> $P_c = F_c (V/60) / 1000$ and $u = P_c / \text{MRR} = F_c / (1000 t_0 w)$.
>
> **Work**
>
> $P_c = (775)(120/60)/1000 = 1.55\text{ kW}$; $u = 775 / (1000 \times 0.20 \times 2.5) = 1.55\text{ J/mm}^3$
>
> **Answer:** $Pc = 1.550$ kW; $u = 1.550$ J/mm^3

### MCMP3

A right-hand HSS single-point lathe tool has the ASA signature `12-16-6-5-15-19-0.4` (with nose radius in mm). It finishes a mild steel shaft at a feed of $f = 0.26\text{ mm/rev}$.

> [!question]- Part 1. Find the equivalent ISO entering angle $\kappa_r$ in degrees.
> **Hint**
>
> The 6th element is SCEA $C_s$, and $\kappa_r = 90^\circ - C_s$.
>
> **Work**
>
> $C_s = 19^\circ$, so $\kappa_r = 90^\circ - 19^\circ = 71^\circ$
>
> **Answer:** $kappa_r = 71.00$ deg

> [!question]- Part 2. Find the ideal peak-to-valley roughness $R_{\max}$ and average roughness $R_a$ in $\mu\text{m}$.
> **Hint**
>
> $R_{\max} = f^2/(8 r_n)$ and $R_a = f^2/(32 r_n)$; multiply mm by $1000$ to get $\mu\text{m}$.
>
> **Work**
>
> $R_{\max} = \frac{(0.26)^2}{8(0.4)} \times 1000 = 21.12\,\mu\text{m}$; $R_a = \frac{(0.26)^2}{32(0.4)} \times 1000 = 5.28\,\mu\text{m}$
>
> **Answer:** $R_max = 21.12$ um; $R_a = 5.281$ um

### MCMP4

In a turning test with a carbide insert on alloy steel, tool life is $T_1 = 115\text{ min}$ at $V_1 = 45\text{ m/min}$ and $T_2 = 24\text{ min}$ at $V_2 = 80\text{ m/min}$.

> [!question]- Part 1. Find the Taylor exponent $n$ and Taylor constant $C$ (in $\text{m/min}$).
> **Hint**
>
> $n = \ln(V_2/V_1) / \ln(T_1/T_2)$ and $C = V_1 T_1^n$.
>
> **Work**
>
> $n = \frac{\ln(80/45)}{\ln(115/24)} = 0.367$; $C = (45)(115)^{0.367} = 257.0\text{ m/min}$
>
> **Answer:** $n = 0.3672$; $C = 257.0$ m/min

> [!question]- Part 2. Find the cutting speed $V_3$ (in $\text{m/min}$) that yields a tool life of $T_3 = 4\text{ min}$.
> **Hint**
>
> $V_3 = C / T_3^n$.
>
> **Work**
>
> $V_3 = 257.0 / (4)^{0.367} = 154.5\text{ m/min}$
>
> **Answer:** $V3 = 154.5$ m/min

> [!question]- Part 3. Find the percentage drop in tool life if cutting speed is raised by $20\%$ above $V_1$.
> **Hint**
>
> Find $T_{\text{new}} = (C / V_{\text{new}})^{1/n}$, then compute $(T_1 - T_{\text{new}})/T_1 \times 100\%$.
>
> **Work**
>
> $V_{\text{new}} = 54.00\text{ m/min}$, $T_{\text{new}} = 69.99\text{ min}$, $\text{Drop} = \frac{115 - 69.99}{115} \times 100\% = 39.1\%$
>
> **Answer:** $Drop = 39.14$ %

### MCMP5

A turning tool has Taylor parameters $n = 0.150$ and $C = 110\text{ m/min}$. Changing the edge takes $t_c = 4.0\text{ min}$, the machine-plus-operator rate is $C_o = 420\text{ PHP/hr}$, and each cutting edge costs $C_t = 160\text{ PHP}$.

> [!question]- Part 1. Find the tool life $T_{\min}$ (min) and cutting speed $V_{\min}$ (m/min) for minimum cost per piece.
> **Hint**
>
> Convert $C_o$ to PHP/min first; $T_{\min} = (1/n - 1)(t_c + C_t/C_o)$ and $V_{\min} = C / T_{\min}^n$.
>
> **Work**
>
> $C_o = 7.0\text{ PHP/min}$, $T_{\min} = (1/0.150 - 1)(4.0 + 160/7.0) = 152.2\text{ min}$, $V_{\min} = 110 / 152.2^{0.150} = 51.8\text{ m/min}$
>
> **Answer:** $T_min = 152.2$ min; $V_min = 51.76$ m/min

> [!question]- Part 2. Find the tool life $T_{\max}$ (min) and cutting speed $V_{\max}$ (m/min) for maximum production rate.
> **Hint**
>
> $T_{\max} = (1/n - 1) t_c$ and $V_{\max} = C / T_{\max}^n$.
>
> **Work**
>
> $T_{\max} = (1/0.150 - 1)(4.0) = 22.7\text{ min}$, $V_{\max} = 110 / 22.7^{0.150} = 68.9\text{ m/min}$
>
> **Answer:** $T_max = 22.67$ min; $V_max = 68.88$ m/min

### MCMP6

A $40\text{ mm}$ diameter AISI 1045 steel bar is rough-turned at $V = 115\text{ m/min}$, feed $f = 0.25\text{ mm/rev}$, and depth of cut $d = 4.0\text{ mm}$. Take specific cutting energy $u = 2.6\text{ J/mm}^3$ and machine drive efficiency $\eta_m = 0.75$.

> [!question]- Part 1. Find the spindle speed $N$ (rpm) and linear feed rate $v_f$ (mm/min).
> **Hint**
>
> $N = 1000V / (\pi D)$ and $v_f = f N$.
>
> **Work**
>
> $N = \frac{1000(115)}{\pi(40)} = 915.1\text{ rpm}$; $v_f = (0.25)(915.1) = 228.8\text{ mm/min}$
>
> **Answer:** $N = 915.1$ rpm; $vf = 228.8$ mm/min

> [!question]- Part 2. Find the material removal rate $\text{MRR}$ (in $\text{mm}^3/\text{s}$) and tangential cutting force $F_c$ (in N).
> **Hint**
>
> $\text{MRR} = (1000 V f d)/60$ in $\text{mm}^3/\text{s}$, $P_c = u\cdot\text{MRR}$, and $F_c = P_c / (V/60)$.
>
> **Work**
>
> $\text{MRR} = \frac{1000(115)(0.25)(4.0)}{60} = 1,916.7\text{ mm}^3/\text{s}$; $F_c = \frac{4.98 \times 1000}{115/60} = 2,600\text{ N}$
>
> **Answer:** $MRR = 1,916.7$ mm^3/s; $Fc = 2,600$ N

> [!question]- Part 3. Find the cutting power $P_c$ and required motor power $P_m$ in kW.
> **Hint**
>
> $P_c = u \cdot \text{MRR} / 1000$ and $P_m = P_c / \eta_m$.
>
> **Work**
>
> $P_c = (2.6)(1,916.7)/1000 = 4.98\text{ kW}$; $P_m = 4.98 / 0.75 = 6.64\text{ kW}$
>
> **Answer:** $Pc = 4.983$ kW; $Pm = 6.644$ kW

### MCMP7

A continuous carbide turning cut draws $P_c = 2.7\text{ kW}$ at the cutting edge. Heat partitions $80\%$ into the chip, $15\%$ into the tool, and $5\%$ into the workpiece. A water-based emulsion ($c_p = 4.18\text{ kJ/(kg}\cdot\text{K)}$, $\rho = 1.0\text{ kg/L}$) flows at $Q = 4.5\text{ L/min}$ and absorbs $55\%$ of total cutting heat.

> [!question]- Part 1. Find the heat rates entering the chip ($\dot{Q}_{\text{chip}}$) and tool ($\dot{Q}_{\text{tool}}$) in watts.
> **Hint**
>
> Multiply $P_c \times 1000$ by each percentage fraction.
>
> **Work**
>
> $\dot{Q}_{\text{chip}} = (80/100)(2.7 \times 1000) = 2,160\text{ W}$; $\dot{Q}_{\text{tool}} = (15/100)(2.7 \times 1000) = 405\text{ W}$
>
> **Answer:** $Q_chip = 2,160$ W; $Q_tool = 405.0$ W

> [!question]- Part 2. Find the bulk temperature rise $\Delta T$ of the coolant stream in ${}^\circ\text{C}$.
> **Hint**
>
> $\dot{m} = Q\rho / 60$ (kg/s) and $\Delta T = \dot{Q}_{\text{cool}} / (\dot{m} c_p)$ with $c_p = 4180\text{ J/(kg}\cdot\text{K)}$.
>
> **Work**
>
> $\dot{Q}_{\text{cool}} = 1,485\text{ W}$, $\dot{m} = 0.0750\text{ kg/s}$, $\Delta T = \frac{1,485}{(0.0750)(4180)} = 4.74{}^\circ\text{C}$
>
> **Answer:** $Delta T = 4.737$ degC


## Terms

> [!question]- MCMT1. Orthogonal cutting vs. oblique cutting
> Orthogonal cutting is a 2D model with a straight edge perpendicular to cutting velocity $V$; oblique cutting has an inclined cutting edge so the chip flows sideways at an angle (true of most real turning, drilling, and milling).

> [!question]- MCMT2. Primary, secondary, and tertiary deformation zones
> Primary shear zone: plastic shear forming the chip ($70\%$ to $75\%$ of heat). Secondary zone: chip sliding/sticking friction on the rake face ($20\%$ to $25\%$ of heat, drives crater wear). Tertiary zone: flank rubbing on the machined surface (governs flank wear and finish).

> [!question]- MCMT3. Built-up edge (BUE)
> Workpiece metal that pressure-welds onto the tool rake face at low-to-medium speeds, strain-hardens, and periodically breaks off, leaving a rough torn surface and pulling out tool particles.

> [!question]- MCMT4. Chip breaker
> A step or groove ground into the tool face (or molded into a carbide insert) that curls continuous ductile chips tightly until they strike the workpiece or flank and snap into short, safe segments.

> [!question]- MCMT5. Side cutting edge angle (SCEA, $C_s$) vs. ISO entering angle ($\kappa_r$)
> ASA SCEA ($C_s$) is the angle of the main cutting edge relative to the shank axis ($0^\circ$ to $30^\circ$); ISO entering angle is its complement $\kappa_r = 90^\circ - C_s$. Raising $C_s$ thins the chip and cushions entry shock, but raises radial force.

> [!question]- MCMT6. Red hardness (hot hardness)
> The ability of a cutting tool material to retain its hardness and cutting edge strength at elevated cutting temperatures ($600{}^\circ\text{C}$ for HSS, $900$ to $1000{}^\circ\text{C}$ for carbide, $> 1200{}^\circ\text{C}$ for ceramics).

> [!question]- MCMT7. 18-4-1 High-Speed Steel (T-series) vs. M-series HSS
> Classic T-series HSS contains $18\%$ tungsten (W), $4\%$ chromium (Cr), and $1\%$ vanadium (V) (around $62\text{ HRC}$, red hardness $\sim 600{}^\circ\text{C}$); M-series replaces most tungsten with molybdenum (Mo) for tougher, lower-cost drills and end mills.

> [!question]- MCMT8. CVD vs. PVD tool coatings
> CVD ($900$ to $1050{}^\circ\text{C}$) deposits thick multilayer coatings ($\text{TiCN}+\text{Al}_2\text{O}_3+\text{TiN}$) for continuous turning; PVD ($400$ to $550{}^\circ\text{C}$) keeps sharp edges with compressive stress ($\text{TiAlN}$) for milling, drills, and interrupted cuts.

> [!question]- MCMT9. Flank wear ($V_B$) and ISO 3685 tool-life criterion vs. crater wear ($K_T$)
> Flank wear is a flat wear land on the tool flank; ISO 3685 defines tool life at $V_B = 0.30\text{ mm}$ uniform (or $0.60\text{ mm}$ max localized). Crater wear is a diffusion-driven concave hollow on the rake face behind the edge.

> [!question]- MCMT10. AISI B1112 machinability rating (MR)
> A relative benchmark assigning cold-drawn AISI B1112 free-machining resulfurized steel $100\%$ machinability (at $180\text{ fpm}$ with HSS); alloys above $100\%$ (brass, aluminum) cut faster, while those below $100\%$ (stainless, titanium) cut slower.

> [!question]- MCMT11. Soluble oil emulsion vs. straight (neat) cutting oil
> Soluble oil emulsions (typically $1$ part oil to $10$ to $20$ parts water) balance cooling and lubrication for general turning, drilling, and milling; straight oils ($100\%$ oil with EP additives) give maximum lubrication for slow, heavy-pressure tapping, broaching, and threading.


## Theory check

> [!question]- MCMC1. Why is the deformed chip thickness $t_c$ always larger than $t_0$, and what does that mean for chip velocity $V_c$?
> Metal deforms plastically at nearly constant volume (incompressibility) with nearly constant width $w$, so mass continuity $V t_0 w = V_c t_c w$ forces $r = t_0/t_c = V_c/V < 1$. The chip thickens and slows down below $V$.

> [!question]- MCMC2. How does increasing rake angle $\alpha$ or reducing friction angle $\beta_f$ affect the shear plane angle $\phi$ and cutting force?
> By Merchant's relation $\phi = 45^\circ + \alpha/2 - \beta_f/2$, higher $\alpha$ or lower $\beta_f$ increases $\phi$, which shortens the shear plane, lowers shear strain, and reduces cutting force and power.

> [!question]- MCMC3. When do you select positive rake, zero rake, and negative rake?
> Positive rake ($+5^\circ$ to $+35^\circ$) for HSS on ductile steels and aluminum to lower force and BUE; zero rake ($0^\circ$) for free-cutting brass so the tool does not dig in; negative rake ($-5^\circ$ to $-10^\circ$) for brittle carbides, ceramics, and CBN to keep the edge in compression.

> [!question]- MCMC4. Why is diamond never used to machine hardened steel, even though diamond is harder than CBN?
> Carbon has strong chemical affinity for iron above $700{}^\circ\text{C}$, so diamond rapidly graphitizes and dissolves into hot steel chips. Cubic boron nitride (CBN) stays chemically inert with iron above $1000{}^\circ\text{C}$ ($1800{}^\circ\text{F}$).

> [!question]- MCMC5. In the extended Taylor equation $V T^n f^a d^b = K$ ($1 > a > b$), which parameter should you increase first to raise MRR with the smallest tool-life penalty?
> Increase depth of cut $d$ first and feed $f$ second while keeping cutting speed $V$ down, because $T \propto V^{-1/n} f^{-a/n} d^{-b/n}$ makes $V$ far more damaging to tool life than $f$ or $d$.

> [!question]- MCMC6. Should front (end) clearance angle be smaller for a small-diameter shaft or a large-diameter shaft?
> Smaller for a large-diameter shaft: a small shaft curves away steeply below the tool nose and needs larger front clearance to prevent flank rubbing, whereas a large shaft is flatter at the contact zone.

> [!question]- MCMC7. How does cutting heat partition between chip, tool, and workpiece shift when moving from low HSS speeds to high carbide speeds?
> At low speeds heat conducts back into the tool and work (roughly $50\%$ chip, $25\%$ tool, $25\%$ work); at high carbide speeds the fast-moving chip carries away $75\%$ to $85\%$ of the heat, leaving only $10\%$ to $15\%$ in the tool and $5\%$ to $10\%$ in the workpiece.

> [!question]- MCMC8. Why is gray cast iron normally machined dry instead of with flood coolant?
> Free graphite flakes in gray cast iron provide natural solid lubrication and short discontinuous chips; flooding it with coolant turns fine iron dust and graphite into an abrasive paste that clogs and scores machine ways.

> [!question]- MCMC9. Why can intermittent flood cooling crack a ceramic or carbide face-milling insert, and what alternatives prevent it?
> Rapid alternating heating in the cut and quenching by water-based coolant causes thermal shock cracking. Run dry (letting the hot chip carry away $>80\%$ of the heat), use minimum quantity lubrication (MQL), or maintain uninterrupted flood coverage.
