---
type: reviewer
area: Machine Design, Materials and Shop Practice
subject: Manufacturing and Industrial Processes
topic: "Forming, forging & other processes"
drill: mfg-non-traditional-machining-and
board-subject: MD
tags:
  - manufacturing-and-industrial-processes
  - reviewer
  - non-traditional-machining
  - additive-manufacturing
---

# Non-Traditional Machining and Additive Manufacturing - Reviewer

> [!abstract] What this lesson asks for
> - Match mechanical, thermal, chemical, and electrochemical NTM processes to conductivity, HAZ limits, MRR, and geometry.
> - Solve ECM Faraday's law, feed rate, and machining time problems.
> - Solve sinker EDM electrode sizing, MRR, and Wire-EDM kerf and cut time.
> - Solve chemical milling etch time, undercut, and maskant opening size.
> - Identify the six-stage AM workflow, seven ISO/ASTM 52900 categories, support rules, and post-processing (sintering, HIP).
> - Compute AM layer count, staircase cusp height, volumetric rate, VED, and build time.

Full treatment, derivations and every worked step: [[Non-Traditional Machining and Additive Manufacturing]].

## 1. Terms

- **Non-traditional machining (NTM):** Material removal by mechanical impact, thermal melting, chemical etching, or electrochemical dissolution rather than shear by a sharp tool. Hardness does not limit EDM, ECM, USM, or AWJM.

![[d4b-7-ntm-classification.png|420]]
*NTM energy classification and MRR versus $R_a$. Groover, Ch. 26.*

- **Ultrasonic machining (USM):** A $20\ \text{kHz}$ horn ($0.015\text{ to }0.075\ \text{mm}$ stroke) hammers abrasive slurry ($\text{B}_4\text{C}$, $\text{SiC}$, $\text{Al}_2\text{O}_3$) into hard, brittle non-conductors (glass, ceramics, carbides); zero HAZ, unsuited to soft metals.
- **Water jet (WJM) and abrasive water jet (AWJM):** Pure water ($200\text{ to }400\ \text{MPa}$, up to $900\ \text{m/s}$) through a $0.1\text{ to }0.4\ \text{mm}$ jewel orifice cuts soft non-metals. Adding garnet in a carbide focusing tube (AWJM) cuts metals, stone, and composites with zero HAZ.
- **Abrasive jet machining (AJM):** Dry gas ($0.2\text{ to }1.4\ \text{MPa}$) drives $10\text{ to }50\ \mu\text{m}$ grit ($150\text{ to }300\ \text{m/s}$) for deburring, glass frosting, and thin brittle cuts; grit embeds in soft metals.
- **Electrical discharge machining (EDM):** Sparks ($10^3\text{ to }10^6\ \text{Hz}$, $8,000\text{ to }12,000\ ^\circ\text{C}$) across a $0.01\text{ to }0.10\ \text{mm}$ dielectric gap erode conductive metals, leaving a recast layer and HAZ. Sinker EDM uses a graphite or copper electrode in hydrocarbon oil for blind 3D cavities; Wire-EDM feeds $0.05\text{ to }0.30\ \text{mm}$ brass wire in deionized water for through-cuts (zero wear offset).
- **Laser (LBM) and electron beam machining (EBM):** LBM focuses $\text{CO}_2$ ($10.6\ \mu\text{m}$) or fiber ($1.06\ \mu\text{m}$) light with assist gas ($\text{O}_2$ for mild steel; $\text{N}_2$/Ar for stainless or Ti) in air. EBM accelerates electrons ($50\text{ to }150\ \text{kV}$) in a $10^{-4}\text{ to }10^{-5}\ \text{Torr}$ vacuum to drill $\sim 25\ \mu\text{m}$ holes ($> 10:1$ depth-to-diameter) and emits X-rays.
- **Plasma arc cutting (PAC):** A constricted DC arc ($10,000\text{ to }28,000\ ^\circ\text{C}$) cuts any conductive metal up to $150\ \text{mm}$ thick at the highest NTM MRR, with wide kerf and wide HAZ.

![[d4b-7-thermal-ntm.png|420]]
*Thermal NTM: sinker EDM, Wire-EDM, LBM vs. vacuum EBM, and PAC. Groover, Ch. 26.*

- **Chemical milling (CHM) and photochemical machining (PCM):** CHM immerses masked stock in etchant ($\text{NaOH}$ for Al, $\text{HF-HNO}_3$ for Ti) for shallow pockets ($< 12\ \text{mm}$) with zero HAZ and lateral undercut. PCM sprays photoresist-masked foils ($0.01\text{ to }1.5\ \text{mm}$) from both sides for burr-free shims and lead frames.
- **Electrochemical machining (ECM):** Reverse electroplating with workpiece as **anode ($+$)** and tool as **cathode ($-$)** at $5\text{ to }25\ \text{V}$ DC ($500\text{ to }40,000\ \text{A}$). Pressurized $\text{NaCl}$ or $\text{NaNO}_3$ flushes hydroxide sludge, giving zero tool wear and zero HAZ.
- **Electrochemical grinding (ECG):** A conductive abrasive wheel (cathode $-$) against an anode ($+$) removes $\sim 90\%$ electrochemically and $\sim 10\%$ mechanically for burr-free carbide grinding.

![[d4b-7-chemical-ecm.png|420]]
*CHM undercut, ECM reverse-plating cell, and ECG wheel. Groover, Ch. 26.*

- **AM workflow, staircase effect, and HIP:** Six stages: CAD, tessellation to `STL` (triangle mesh, no units) or `3MF`/`AMF` (units, materials), orientation and supports (overhangs $< 45^\circ$), slicing ($t_L$), fabrication, and post-processing. Layers create cusp height $h_{\text{cusp}} = t_L\cos\theta$ and weaker Z-axis strength. **HIP** ($100\text{ to }200\ \text{MPa}$ gas at high temperature) closes pores in metal AM parts.

![[d4b-7-am-workflow-staircase.png|420]]
*AM workflow, staircase cusp $h_{\text{cusp}}$, and Z-axis anisotropy. Groover, Ch. 32.*

### ISO/ASTM 52900 seven AM categories

| Category | Examples | Mechanism & Support Rule |
| :---- | :---- | :---- |
| **Vat Photopolymerization (VPP)** | SLA, DLP, MSLA | UV-cured resin; supports, IPA wash, UV post-cure |
| **Material Extrusion (MEX)** | FDM, FFF | Heated filament; breakaway or PVA/HIPS supports; lowest Z-strength |
| **Powder Bed Fusion (PBF)** | SLS, SLM/DMLS, EBM | Laser/e-beam powder; **SLS needs no supports**; LPBF welded supports; EBM hot vacuum |
| **Binder Jetting (BJT)** | Metal/Sand BJT | Inkjet binder; **no supports**; metal shrinks $15\text{ to }20\%$ on sintering |
| **Material Jetting (MJT)** | PolyJet, MultiJet | UV-cured droplets; wax/gel supports; smooth multi-material |
| **Directed Energy Deposition (DED)** | LENS, WAAM | Blown powder/wire + laser/arc; multi-axis blade/die repair |
| **Sheet Lamination (SHL)** | LOM, UAM | Bonded sheets/foils; waste sheet acts as support |

![[d4b-7-am-iso-categories.png|420]]
*ISO/ASTM 52900 AM process families. Groover, Ch. 32.*

## 2. Formulas

### EDM and Wire-EDM (Groover, Ch. 26)

Current $I$ ($\text{A}$), melting point $T_m$ ($^\circ\text{C}$ SI, $^\circ\text{F}$ US), overcut $\delta_{\text{gap}}$, wire diameter $d_w$, perimeter $L_{\text{cut}}$, thickness $t$, area rate $R_A$ ($\text{mm}^2/\text{min}$): $$MRR_{\text{EDM}} = \frac{664,I}{T_m^{1.23}}\ (\text{mm}^3/\text{s}), \qquad MRR_{\text{EDM,US}} = \frac{5.08,I}{T_m^{1.23}}\ (\text{in}^3/\text{min})$$ $$L_{\text{elec}} = L_{\text{cavity}} - 2\delta_{\text{gap}}, \qquad w_k = d_w + 2\delta_{\text{gap}}, \qquad v_f = \frac{R_A}{t}, \qquad t_m = \frac{L_{\text{cut}}}{v_f}$$

### Chemical milling (CHM)

Depth $d$, undercut $u$, vertical etch rate $v_e$: $$EF = \frac{d}{u}, \qquad t_m = \frac{d}{v_e}, \qquad L_{\text{mask}} = L_{\text{final}} - 2u = L_{\text{final}} - \frac{2d}{EF}$$

### Electrochemical machining (ECM)

Atomic weight $A_w$ ($\text{g/mol}$), valence $z$, density $\rho$ ($\text{g/mm}^3$), efficiency $\eta_c$, $F = 96,485\ \text{C/mol}$, conductivity $\kappa$ ($\Omega^{-1}\text{mm}^{-1}$), gap $h$ ($\text{mm}$), overpotential $\Delta V$, area $A_{\text{tool}}$: $$m = \frac{I,t,A_w}{z,F}, \qquad C_{\text{ECM}} = \frac{A_w}{\rho,z,F}, \qquad C_{\text{ECM,alloy}} = \frac{1}{\rho_{\text{alloy}},F \sum_i \left(\dfrac{w_i,z_i}{A_{w,i}}\right)}$$ $$J = \frac{\kappa(V - \Delta V)}{h}, \qquad I = J,A_{\text{tool}}, \qquad MRR = \eta_c,C_{\text{ECM}},I, \qquad f_r = \frac{MRR}{A_{\text{tool}}}, \qquad t_m = \frac{\text{depth}}{f_r}$$

### Additive manufacturing (AM)

Height $H$, layer thickness $t_L$, slope $\theta$ from horizontal, bead width $w$, speed $v$, hatch spacing $h_s$, scan speed $v_{\text{scan}}$, power $P$, overhead $t_{\text{overhead}}$: $$N_L = \left\lceil \frac{H}{t_L} \right\rceil, \qquad h_{\text{cusp}} = t_L\cos\theta, \qquad s_x = t_L\cot\theta$$ $$\dot{V}_{\text{MEX}} = w,t_L,v, \qquad \dot{V}_{\text{PBF}} = h_s,t_L,v_{\text{scan}}, \qquad VED = \frac{P}{\dot{V}_{\text{PBF}}}, \qquad T_{\text{build}} = \frac{V_{\text{total}}}{\dot{V}} + N_L,t_{\text{overhead}}$$

## 3. Worked answers

### 1. ECM trepanning of pure nickel

**Given:** $25.0 \times 25.0\text{ mm}$ hole, depth $20.0\text{ mm}$, $A_w = 58.69\text{ g/mol}$, $z = 2$, $\rho = 0.00890\text{ g/mm}^3$, $V = 12.0\text{ V}$, $\Delta V = 1.5\text{ V}$, $\kappa = 0.012\ (\Omega\cdot\text{mm})^{-1}$, $h = 0.25\text{ mm}$, $\eta_c = 0.90$. $$A_{\text{tool}} = (25.0\text{ mm})^2 = 625\text{ mm}^2$$ $$J = \frac{0.012(12.0 - 1.5)}{0.25} = \boxed{0.504\text{ A/mm}^2}, \qquad I = (0.504)(625) = \boxed{315\text{ A}}$$ $$C_{\text{ECM}} = \frac{58.69\text{ g/mol}}{(0.00890\text{ g/mm}^3)(2)(96,485\text{ A}\cdot\text{s/mol})} = \boxed{0.03417\text{ mm}^3/(\text{A}\cdot\text{s})}$$ $$MRR = (0.90)(0.034173)(315\text{ A}) = 9.688\text{ mm}^3/\text{s} = \boxed{581.3\text{ mm}^3/\text{min}}$$ $$f_r = \frac{9.688\text{ mm}^3/\text{s}}{625\text{ mm}^2} = \boxed{0.930\text{ mm/min}}, \qquad t_m = \frac{20.0\text{ mm}}{0.9301\text{ mm/min}} = \boxed{21.5\text{ min}}$$

### 2. Sinker EDM cavity and Wire-EDM punch

**Given (a):** $40.00 \times 30.00 \times 15.0\text{ mm}$ cavity, $T_m = 1420\ ^\circ\text{C}$, $I = 25\text{ A}$, $\delta_{\text{gap}} = 0.04\text{ mm}$. $$L_{\text{elec}} = 40.00 - 2(0.04) = \boxed{39.92\text{ mm}}, \qquad W_{\text{elec}} = 30.00 - 2(0.04) = \boxed{29.92\text{ mm}}$$ $$MRR = \frac{664(25)}{1420^{1.23}} = \boxed{2.202\text{ mm}^3/\text{s}} = 132.1\text{ mm}^3/\text{min}$$ $$t_m = \frac{(40.00)(30.00)(15.0)\text{ mm}^3}{132.11\text{ mm}^3/\text{min}} = \boxed{136.2\text{ min}}\ (2.27\text{ h})$$ **Given (b):** $L_{\text{cut}} = 180\text{ mm}$, $t = 30\text{ mm}$, $d_w = 0.25\text{ mm}$, $\delta_{\text{gap}} = 0.025\text{ mm}$, $R_A = 120\text{ mm}^2/\text{min}$. $$w_k = 0.25 + 2(0.025) = \boxed{0.300\text{ mm}}, \qquad v_f = \frac{120}{30} = 4.00\text{ mm/min}, \qquad t_{\text{wire}} = \frac{180}{4.00} = \boxed{45.0\text{ min}}$$

### 3. Chemical milling pocket in 2024 aluminum

**Given:** $t_0 = 6.0\text{ mm}$, final $80.0 \times 50.0\text{ mm}$, $d = 3.2\text{ mm}$, $v_e = 0.040\text{ mm/min}$, $EF = 1.60$. $$t_m = \frac{3.2\text{ mm}}{0.040\text{ mm/min}} = \boxed{80.0\text{ min}}, \qquad u = \frac{3.2\text{ mm}}{1.60} = \boxed{2.00\text{ mm}}$$ $$L_{\text{mask}} = 80.0 - 2(2.00) = \boxed{76.0\text{ mm}}, \qquad W_{\text{mask}} = 50.0 - 2(2.00) = \boxed{46.0\text{ mm}}, \qquad t_{\text{rem}} = 6.0 - 3.2 = \boxed{2.8\text{ mm}}$$

### 4. AM staircase cusp and build time (FDM and LPBF)

**Given (a, FDM):** $H = 48.0\text{ mm}$, $V_{\text{part}} = 36,000\text{ mm}^3$ ($+15\%$ supports), $t_L = 0.20\text{ mm}$, $w = 0.45\text{ mm}$, $v = 50\text{ mm/s}$, $t_{\text{oh}} = 2.5\text{ s/layer}$, $\theta = 35^\circ$. $$N_L = \frac{48.0}{0.20} = \boxed{240\text{ layers}}, \qquad h_{\text{cusp}} = (0.20\text{ mm})\cos 35^\circ = \boxed{0.164\text{ mm}}$$ $$\dot{V}_{\text{MEX}} = (0.45)(0.20)(50) = \boxed{4.50\text{ mm}^3/\text{s}}, \qquad T_{\text{build}} = \frac{41,400}{4.50} + 240(2.5) = 9,800\text{ s} = \boxed{2.72\text{ h}}$$ **Given (b, LPBF):** $H = 40.0\text{ mm}$, $V = 45,000\text{ mm}^3$, $P = 280\text{ W}$, $v_{\text{scan}} = 950\text{ mm/s}$, $h_s = 0.11\text{ mm}$, $t_L = 0.040\text{ mm}$, $t_r = 8.0\text{ s/layer}$. $$N_L = \frac{40.0}{0.040} = 1,000\text{ layers}, \qquad \dot{V}_{\text{PBF}} = (0.11)(0.040)(950) = \boxed{4.18\text{ mm}^3/\text{s}}, \qquad VED = \frac{280\text{ W}}{4.18\text{ mm}^3/\text{s}} = \boxed{67.0\text{ J/mm}^3}$$ $$T_{\text{LPBF}} = \frac{45,000\text{ mm}^3}{4.18\text{ mm}^3/\text{s}} + (1,000)(8.0\text{ s}) = 18,766\text{ s} = \boxed{5.21\text{ h}}$$

## 4. Traps

- **Non-conductors:** EDM, WEDM, ECM, ECG, and PAC fail on ceramics, glass, and polymers; use USM, WJM/AWJM, AJM, LBM, or CHM.
- **Hardness:** Hardness limits conventional cutting, not EDM or ECM. EDM scales with $1/T_m^{1.23}$; ECM scales with $A_w/(\rho z)$.
- **ECM polarity and wear:** Workpiece is **anode ($+$)**; tool is **cathode ($-$)**. ECM has zero tool wear and zero HAZ.
- **Factor of 2:** Subtract $2\delta_{\text{gap}}$ for sinker electrodes, add $2\delta_{\text{gap}}$ for Wire-EDM kerf, and subtract $2u$ for CHM maskants.
- **Dielectric and vacuum:** Sinker EDM uses hydrocarbon oil; Wire-EDM uses deionized water. EBM needs a $10^{-4}\text{ to }10^{-5}\ \text{Torr}$ vacuum (emits X-rays); LBM runs in air.
- **WJM, AWJM, and AJM:** Pure WJM cuts soft non-metals; AWJM adds garnet for metals. AJM and USM embed grit in soft ductile metals.
- **Etch factor:** $EF = d/u$, so higher $EF$ means smaller undercut $u = d/EF$.
- **Unit conversions:** Convert $\rho$ to $\text{g/mm}^3$ ($\div 1000$) and $\kappa$ to $(\Omega\cdot\text{mm})^{-1}$ ($\div 10$). Use $^\circ\text{C}$ (not K) in $664,I/T_m^{1.23}$; multiply $\text{mm}^3/\text{s}$ by $60$ for per-minute rates.
- **AM angle and supports:** $\theta$ in $h_{\text{cusp}} = t_L\cos\theta$ is from horizontal (use $\sin\alpha$ if from vertical). Include $N_L t_{\text{overhead}}$ in build time. `STL` has no units; SLS and BJT need no supports, unlike SLA, FDM, and LPBF.
