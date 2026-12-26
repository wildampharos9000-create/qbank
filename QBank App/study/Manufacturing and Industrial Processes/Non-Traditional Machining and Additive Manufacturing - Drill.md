---
type: drill-set
generated: drill_to_md
drill: mfg-non-traditional-machining-and
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Manufacturing and Industrial Processes
semester: 4th Year - 2nd Semester
topic: "Non-Traditional Machining and Additive Manufacturing"
companion: "[[Non-Traditional Machining and Additive Manufacturing - Reviewer]]"
tags:
  - drill
---
# Non-Traditional Machining and Additive Manufacturing - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Non-Traditional Machining and Additive Manufacturing - Reviewer]].

## Formulas from memory

> [!question]- NTM1F1. Groover's SI correlation for sinker EDM volumetric material removal rate $MRR_{\text{EDM}}$
> $$MRR_{\text{EDM}} = \frac{664\,I}{T_m^{1.23}}$$ in $\text{mm}^3/\text{s}$, with average discharge current $I$ in A and workpiece melting temperature $T_m$ in $^\circ\text{C}$ (US customary form: $5.08\,I / T_m^{1.23}$ in $\text{in}^3/\text{min}$ with $T_m$ in $^\circ\text{F}$).

> [!question]- NTM1F2. Sinker EDM tool electrode dimension $L_{\text{elec}}$ for a target cavity dimension $L_{\text{cav}}$ and radial spark gap $\delta_{\text{gap}}$
> $$L_{\text{elec}} = L_{\text{cav}} - 2\delta_{\text{gap}}$$ because the spark jumps across $\delta_{\text{gap}}$ on both opposite faces of the cavity.

> [!question]- NTM1F3. Wire-EDM kerf width $w_k$, linear cutting speed $v_f$, and cutting time $t_{\text{wire}}$
> $$w_k = d_w + 2\delta_{\text{gap}}, \qquad v_f = \frac{R_A}{t}, \qquad t_{\text{wire}} = \frac{L_{\text{cut}}}{v_f} = \frac{L_{\text{cut}}\,t}{R_A}$$ with wire diameter $d_w$, plate thickness $t$, cut perimeter $L_{\text{cut}}$, and area cutting rate $R_A$ ($\text{mm}^2/\text{min}$).

> [!question]- NTM1F4. Chemical milling etch factor $EF$, etching time $t_m$, and required maskant opening $L_{\text{mask}}$
> $$EF = \frac{d}{u}, \qquad t_m = \frac{d}{v_e}, \qquad L_{\text{mask}} = L_{\text{final}} - 2u = L_{\text{final}} - \frac{2d}{EF}$$ where $d$ is cut depth, $u$ is lateral undercut beneath the maskant, and $v_e$ is vertical etch rate.

> [!question]- NTM1F5. Faraday's law for dissolved mass $m$ in Electrochemical Machining (ECM)
> $$m = \frac{I\,t\,A_w}{z\,F}$$ with current $I$ (A), time $t$ (s), atomic weight $A_w$ (g/mol), dissolution valence $z$, and Faraday's constant $F = 96,485\ \text{C/mol}$.

> [!question]- NTM1F6. ECM specific removal rate $C_{\text{ECM}}$ and actual volumetric material removal rate $MRR_{\text{ECM}}$
> $$C_{\text{ECM}} = \frac{A_w}{\rho\,z\,F}, \qquad MRR_{\text{ECM}} = \eta_c\,C_{\text{ECM}}\,I = \eta_c\frac{I\,A_w}{\rho\,z\,F}$$ with $\rho$ in $\text{g/mm}^3$ ($\rho_{\text{g/cm}^3}/1000$) giving $C_{\text{ECM}}$ in $\text{mm}^3/(\text{A}\cdot\text{s})$ and $MRR_{\text{ECM}}$ in $\text{mm}^3/\text{s}$.

> [!question]- NTM1F7. ECM frontal current density $J$ and equilibrium tool feed rate $f_r$ from Ohm's law
> $$J = \frac{\kappa(V - \Delta V)}{h}, \qquad f_r = \frac{MRR_{\text{ECM}}}{A_{\text{tool}}} = \eta_c\,C_{\text{ECM}}\,J = \frac{\eta_c\,C_{\text{ECM}}\,\kappa(V - \Delta V)}{h}$$ with electrolyte conductivity $\kappa$ in $(\Omega\cdot\text{mm})^{-1}$, applied voltage $V$, overpotential $\Delta V$, and frontal gap $h$ (mm).

> [!question]- NTM1F8. ECM alloy effective specific removal rate $C_{\text{ECM, alloy}}$ from element weight fractions $w_i$
> $$C_{\text{ECM, alloy}} = \frac{1}{\rho_{\text{alloy}}\,F\sum_i \left(\dfrac{w_i\,z_i}{A_{w,i}}\right)}$$ using each constituent's weight fraction $w_i$, valence $z_i$, and atomic weight $A_{w,i}$.

> [!question]- NTM1F9. Additive manufacturing staircase cusp height $h_{\text{cusp}}$ and horizontal step width $s_x$ on a surface sloped at angle $\theta$ from horizontal
> $$h_{\text{cusp}} = t_L\cos\theta, \qquad s_x = t_L\cot\theta$$ where $t_L$ is layer thickness. Vertical walls ($\theta = 90^\circ$) give $h_{\text{cusp}} = 0$.

> [!question]- NTM1F10. Additive manufacturing layer count $N_L$ and total build time $T_{\text{build}}$
> $$N_L = \left\lceil \frac{H}{t_L} \right\rceil, \qquad T_{\text{build}} = \frac{V_{\text{total}}}{\dot{V}} + N_L\,t_{\text{overhead}}$$ where $H$ is Z-axis build height, $V_{\text{total}} = V_{\text{part}} + V_{\text{support}}$, $\dot{V}$ is volumetric build rate, and $t_{\text{overhead}}$ is non-printing time per layer.

> [!question]- NTM1F11. Volumetric build rate $\dot{V}_{\text{MEX}}$ for Material Extrusion (FDM) and $\dot{V}_{\text{PBF}}$ for Powder Bed Fusion (LPBF)
> $$\dot{V}_{\text{MEX}} = w\,t_L\,v, \qquad \dot{V}_{\text{PBF}} = h_s\,t_L\,v_{\text{scan}}$$ with bead width $w$, hatch spacing $h_s$, layer thickness $t_L$, and print/scan speed $v$ or $v_{\text{scan}}$.

> [!question]- NTM1F12. Volumetric Energy Density ($VED$) in laser Powder Bed Fusion (LPBF/SLM)
> $$VED = \frac{P}{h_s\,t_L\,v_{\text{scan}}} = \frac{P}{\dot{V}_{\text{PBF}}}$$ in $\text{J/mm}^3$, with laser power $P$ (W), hatch spacing $h_s$ (mm), layer thickness $t_L$ (mm), and scan speed $v_{\text{scan}}$ (mm/s).


## Problems with fresh numbers

### NTM1P1

A square through-hole $27.0\text{ mm} \times 27.0\text{ mm}$ is trepanned through a $16.0\text{ mm}$ thick pure nickel plate ($A_w = 58.69\text{ g/mol}$, $z = 2$, $\rho = 8.90\text{ g/cm}^3$) using ECM. Applied voltage is $V = 10.0\text{ V}$, overpotential is $\Delta V = 1.5\text{ V}$, electrolyte conductivity is $\kappa = 0.14\ (\Omega\cdot\text{cm})^{-1}$, equilibrium frontal gap is $h = 0.25\text{ mm}$, and current efficiency is $\eta_c = 85\%$. Use $F = 96,485\text{ C/mol}$.

> [!question]- Part 1. Find the frontal current density $J$ ($\text{A/mm}^2$) and total current $I$ (A).
> **Hint**
>
> Convert $\kappa$ to $(\Omega\cdot\text{mm})^{-1}$ by dividing by $10$, then use $J = \kappa(V - \Delta V)/h$ and $I = J A_{\text{tool}}$.
>
> **Work**
>
> $\kappa = 0.0140\ (\Omega\cdot\text{mm})^{-1}$, $A_{\text{tool}} = (27.0)^2 = 729.0\text{ mm}^2$. $J = (0.0140)(10.0 - 1.5)/0.25 = 0.4760\text{ A/mm}^2$; $I = (0.4760)(729.0) = 347.0\text{ A}$.
>
> **Answer:** $J = 0.4760$ A/mm^2; $I = 347.0$ A

> [!question]- Part 2. Find the actual material removal rate $MRR$ in $\text{mm}^3/\text{min}$.
> **Hint**
>
> $C_{\text{ECM}} = A_w / (\rho z F)$ with $\rho = 0.00890\text{ g/mm}^3$, then $MRR = 60\,\eta_c\,C_{\text{ECM}}\,I$.
>
> **Work**
>
> $C_{\text{ECM}} = 58.69 / (0.00890 \times 2 \times 96485) = 0.03417\text{ mm}^3/(\text{A}\cdot\text{s})$. $MRR = (85/100)(0.03417)(347.0) = 10.079\text{ mm}^3/\text{s} = 604.8\text{ mm}^3/\text{min}$.
>
> **Answer:** $MRR = 604.8$ mm^3/min

> [!question]- Part 3. Find the equilibrium feed rate $f_r$ ($\text{mm/min}$) and machining time $t_m$ (min).
> **Hint**
>
> $f_r = MRR / A_{\text{tool}}$ and $t_m = \text{depth} / f_r$.
>
> **Work**
>
> $f_r = 604.8 / 729.0 = 0.830\text{ mm/min}$; $t_m = 16.0 / 0.830 = 19.3\text{ min}$.
>
> **Answer:** $f_r = 0.8296$ mm/min; $t_m = 19.29$ min

### NTM1P2

A blind rectangular mold cavity $48.00\text{ mm} \times 32.00\text{ mm}$ and $12.0\text{ mm}$ deep is machined by sinker EDM into hardened tool steel ($T_m = 1450\ ^\circ\text{C}$) at average discharge current $I = 32\text{ A}$ and radial overcut $\delta_{\text{gap}} = 0.02\text{ mm}$.

> [!question]- Part 1. Find the required tool electrode length $L_{\text{elec}}$ and width $W_{\text{elec}}$ in mm.
> **Hint**
>
> Undersize each cavity dimension by $2\delta_{\text{gap}}$.
>
> **Work**
>
> $L_{\text{elec}} = 48.00 - 2(0.02) = 47.96\text{ mm}$; $W_{\text{elec}} = 32.00 - 2(0.02) = 31.96\text{ mm}$.
>
> **Answer:** $L_elec = 47.96$ mm; $W_elec = 31.96$ mm

> [!question]- Part 2. Find the theoretical $MRR$ ($\text{mm}^3/\text{s}$) and cavity machining time $t_m$ (min) using Groover's SI correlation.
> **Hint**
>
> $MRR = 664\,I / T_m^{1.23}$ in $\text{mm}^3/\text{s}$ ($T_m$ in $^\circ\text{C}$), then $t_m = V_{\text{cav}} / (60\,MRR)$.
>
> **Work**
>
> $MRR = 664(32) / 1450^{1.23} = 2.747\text{ mm}^3/\text{s} = 164.8\text{ mm}^3/\text{min}$. $V_{\text{cav}} = (48.00)(32.00)(12.0) = 18,432\text{ mm}^3$; $t_m = 18,432 / 164.8 = 111.8\text{ min}$.
>
> **Answer:** $MRR = 2.747$ mm^3/s; $t_m = 111.8$ min

### NTM1P3

A $210\text{ mm}$ perimeter punch profile is cut from a $40\text{ mm}$ thick tool-steel plate by Wire-EDM using a $0.15\text{ mm}$ brass wire, radial spark gap $\delta_{\text{gap}} = 0.025\text{ mm}$, and area cutting rate $R_A = 90\text{ mm}^2/\text{min}$.

> [!question]- Part 1. Find the kerf width $w_k$ in mm.
> **Hint**
>
> $w_k = d_w + 2\delta_{\text{gap}}$.
>
> **Work**
>
> $w_k = 0.15 + 2(0.025) = 0.200\text{ mm}$.
>
> **Answer:** $w_k = 0.2000$ mm

> [!question]- Part 2. Find the linear cutting speed $v_f$ ($\text{mm/min}$) and total cutting time $t_{\text{wire}}$ (min).
> **Hint**
>
> $v_f = R_A / t$ and $t_{\text{wire}} = L_{\text{cut}} / v_f$.
>
> **Work**
>
> $v_f = 90 / 40 = 2.25\text{ mm/min}$; $t_{\text{wire}} = 210 / 2.25 = 93.3\text{ min}$.
>
> **Answer:** $v_f = 2.250$ mm/min; $t_wire = 93.33$ min

### NTM1P4

A $8.5\text{ mm}$ thick 2024 aluminum aerospace skin panel requires a rectangular weight-reduction pocket measuring $90.0\text{ mm} \times 75.0\text{ mm}$ and depth $d = 4.0\text{ mm}$. Using an alkaline $\text{NaOH}$ etchant with vertical etch rate $v_e = 0.025\text{ mm/min}$ and etch factor $EF = 1.20$, analyze the chemical milling step.

> [!question]- Part 1. Find the immersion etching time $t_m$ (min) and lateral undercut $u$ (mm).
> **Hint**
>
> $t_m = d / v_e$ and $u = d / EF$.
>
> **Work**
>
> $t_m = 4.0 / 0.025 = 160.0\text{ min}$; $u = 4.0 / 1.20 = 3.33\text{ mm}$.
>
> **Answer:** $t_m = 160.0$ min; $u = 3.333$ mm

> [!question]- Part 2. Find the maskant opening dimensions $L_{\text{mask}}$ and $W_{\text{mask}}$ (mm) and the remaining web thickness $t_{\text{rem}}$ (mm).
> **Hint**
>
> Undersize each pocket dimension by $2u$, and $t_{\text{rem}} = t_0 - d$.
>
> **Work**
>
> $L_{\text{mask}} = 90.0 - 2(3.33) = 83.33\text{ mm}$; $W_{\text{mask}} = 75.0 - 2(3.33) = 68.33\text{ mm}$; $t_{\text{rem}} = 8.5 - 4.0 = 4.5\text{ mm}$.
>
> **Answer:** $L_mask = 83.33$ mm; $W_mask = 68.33$ mm; $t_rem = 4.500$ mm

### NTM1P5

A polymer bracket of height $H = 39.0\text{ mm}$, solid part volume $V_{\text{part}} = 56000\text{ mm}^3$ ($100\%$ infill), and support volume equal to $12\%$ of part volume is printed by Material Extrusion (FDM) with layer thickness $t_L = 0.15\text{ mm}$, bead width $w = 0.40\text{ mm}$, print speed $v = 60\text{ mm/s}$, and non-printing layer overhead $t_{\text{oh}} = 2.0\text{ s/layer}$.

> [!question]- Part 1. Find the layer count $N_L$ and the staircase cusp height $h_{\text{cusp}}$ (mm) on a $65^\circ$ incline measured from horizontal.
> **Hint**
>
> $N_L = H / t_L$ and $h_{\text{cusp}} = t_L \cos\theta$.
>
> **Work**
>
> $N_L = 39.0 / 0.15 = 260\text{ layers}$; $h_{\text{cusp}} = (0.15)\cos 65^\circ = 0.063\text{ mm}$.
>
> **Answer:** $N_L = 260.0$ layers; $h_cusp = 0.06339$ mm

> [!question]- Part 2. Find the volumetric print rate $\dot{V}_{\text{MEX}}$ ($\text{mm}^3/\text{s}$) and total build time $T_{\text{build}}$ (h).
> **Hint**
>
> $\dot{V}_{\text{MEX}} = w\,t_L\,v$, $V_{\text{total}} = V_{\text{part}}(1 + \text{support fraction})$, and $T_{\text{build}} = V_{\text{total}}/\dot{V} + N_L t_{\text{oh}}$.
>
> **Work**
>
> $\dot{V}_{\text{MEX}} = (0.40)(0.15)(60) = 3.60\text{ mm}^3/\text{s}$; $V_{\text{total}} = 62,720\text{ mm}^3$; $T_{\text{build}} = 62,720/3.60 + (260)(2.0) = 17,942\text{ s} = 4.98\text{ h}$.
>
> **Answer:** $V_dot = 3.600$ mm^3/s; $T_build = 4.984$ h

### NTM1P6

A $36.0\text{ mm}$ tall Ti-6Al-4V bracket of volume $V = 35000\text{ mm}^3$ is built by laser Powder Bed Fusion (LPBF) using laser power $P = 200\text{ W}$, scan speed $v_{\text{scan}} = 1200\text{ mm/s}$, hatch spacing $h_s = 0.12\text{ mm}$, layer thickness $t_L = 0.030\text{ mm}$, and recoater time $t_r = 6.0\text{ s/layer}$.

> [!question]- Part 1. Compute the volumetric scan rate $\dot{V}_{\text{PBF}}$ ($\text{mm}^3/\text{s}$) and Volumetric Energy Density $VED$ ($\text{J/mm}^3$).
> **Hint**
>
> $\dot{V}_{\text{PBF}} = h_s\,t_L\,v_{\text{scan}}$ and $VED = P / \dot{V}_{\text{PBF}}$.
>
> **Work**
>
> $\dot{V}_{\text{PBF}} = (0.12)(0.030)(1200) = 4.32\text{ mm}^3/\text{s}$; $VED = 200 / 4.32 = 46.3\text{ J/mm}^3$.
>
> **Answer:** $V_dot = 4.320$ mm^3/s; $VED = 46.30$ J/mm^3

> [!question]- Part 2. Compute the total LPBF build time $T_{\text{LPBF}}$ in hours.
> **Hint**
>
> $N_L = H / t_L$ and $T_{\text{LPBF}} = (V / \dot{V}_{\text{PBF}} + N_L t_r) / 3600$.
>
> **Work**
>
> $N_L = 36.0 / 0.030 = 1200\text{ layers}$; $T_{\text{LPBF}} = 35000 / 4.32 + (1200)(6.0) = 15,302\text{ s} = 4.25\text{ h}$.
>
> **Answer:** $T_LPBF = 4.251$ h

### NTM1P7

A pure copper block ($A_w = 63.55\text{ g/mol}$, valence $z = 2$, density $\rho = 8.96\text{ g/cm}^3$) is machined by ECM at steady current $I = 300\text{ A}$ and current efficiency $\eta_c = 98\%$ for $20\text{ min}$. Use $F = 96,485\text{ C/mol}$.

> [!question]- Part 1. Find the actual volumetric material removal rate $MRR$ in $\text{mm}^3/\text{s}$ and $\text{mm}^3/\text{min}$.
> **Hint**
>
> Convert $\rho$ to $0.00896\text{ g/mm}^3$, compute $C_{\text{ECM}} = A_w / (\rho z F)$, then $MRR = \eta_c\,C_{\text{ECM}}\,I$.
>
> **Work**
>
> $C_{\text{ECM}} = 63.55 / (0.00896 \times 2 \times 96485) = 0.03676\text{ mm}^3/(\text{A}\cdot\text{s})$; $MRR = (98/100)(0.03676)(300) = 10.81\text{ mm}^3/\text{s} = 648.4\text{ mm}^3/\text{min}$.
>
> **Answer:** $MRR (s) = 10.81$ mm^3/s; $MRR (min) = 648.4$ mm^3/min

> [!question]- Part 2. Find the actual mass of copper dissolved $m$ in grams over the $20\text{ min}$ cut.
> **Hint**
>
> $m = \eta_c\,I\,t\,A_w / (z\,F)$ with $t$ in seconds.
>
> **Work**
>
> $m = (98/100)(300)(20 \times 60)(63.55) / (2 \times 96485) = 116.2\text{ g}$.
>
> **Answer:** $m = 116.2$ g


## Terms

> [!question]- NTM1T1. Non-Traditional Machining (NTM)
> Material removal processes that do not rely on a sharp solid cutting edge inducing bulk plastic shear; instead they use mechanical impact/erosion, thermal melting/vaporization, chemical dissolution, or electrochemical anodic dissolution.

> [!question]- NTM1T2. Ultrasonic Machining (USM)
> A mechanical NTM process where a $\sim 20\text{ kHz}$ horn ($0.015$ to $0.075\text{ mm}$ stroke) hammers abrasive water slurry ($\text{B}_4\text{C}$, $\text{SiC}$, or $\text{Al}_2\text{O}_3$) into hard, brittle, non-conductive materials (glass, ceramics, carbides) with zero HAZ.

> [!question]- NTM1T3. Water Jet (WJM) vs. Abrasive Water Jet Machining (AWJM)
> Pure WJM ($200$ to $400\text{ MPa}$ through a $0.1$ to $0.4\text{ mm}$ jewel orifice) cuts soft non-metals; AWJM entrains garnet grit downstream in a carbide focusing tube to cut metals, stone, and composites with zero HAZ.

> [!question]- NTM1T4. Abrasive Jet Machining (AJM)
> A mechanical NTM process using dry compressed gas ($0.2$ to $1.4\text{ MPa}$) to propel $10$ to $50\ \mu\text{m}$ abrasive powder at $150$ to $300\text{ m/s}$ for deburring, frosting glass, and cutting thin brittle wafers.

> [!question]- NTM1T5. Electrical Discharge Machining (EDM) and its recast (white) layer
> Thermal erosion of conductive workpieces by discrete sparks ($10^3$ to $10^6\text{ Hz}$, $8,000$ to $12,000\ ^\circ\text{C}$) across a $0.01$ to $0.10\text{ mm}$ dielectric gap, leaving a thin resolidified recast (white) layer with micro-cracks and a HAZ.

> [!question]- NTM1T6. Laser Beam Machining (LBM) vs. Electron Beam Machining (EBM)
> LBM focuses coherent light ($\text{CO}_2$ $10.6\ \mu\text{m}$ or fiber $1.06\ \mu\text{m}$) with optical lenses and assist gas in ambient air; EBM accelerates electrons ($50$ to $150\text{ kV}$) with magnetic lenses inside a $10^{-4}$ to $10^{-5}\text{ Torr}$ vacuum to drill high-aspect-ratio micro-holes and emits X-rays.

> [!question]- NTM1T7. Plasma Arc Cutting (PAC)
> A thermal cutting process using a constricted transferred DC arc ($10,000$ to $28,000\ ^\circ\text{C}$) to cut any electrically conductive metal up to $150\text{ mm}$ thick at the highest NTM MRR, with wide kerf and wide HAZ.

> [!question]- NTM1T8. Chemical Milling (CHM) and Photochemical Machining (PCM)
> CHM immerses masked stock in heated etchant ($\text{NaOH}$ for Al, $\text{HF-HNO}_3$ for Ti) to etch shallow pockets ($< 12\text{ mm}$) with zero HAZ and lateral undercut; PCM uses UV photoresist and double-sided spraying on thin foils ($0.01$ to $1.5\text{ mm}$) for burr-free shims and lead frames.

> [!question]- NTM1T9. Electrochemical Machining (ECM)
> Reverse electroplating with the conductive workpiece as anode ($+$) and shaped tool as cathode ($-$) at $5$ to $25\text{ V}$ DC and $500$ to $40,000\text{ A}$; pressurized $\text{NaCl}$ or $\text{NaNO}_3$ electrolyte flushes hydroxide sludge, yielding zero tool wear and zero HAZ.

> [!question]- NTM1T10. Electrochemical Grinding (ECG)
> A hybrid process where a rotating conductive abrasive wheel (cathode $-$) against an anode ($+$) workpiece removes roughly $90\%$ of material electrochemically and $10\%$ mechanically for burr-free, zero-burn carbide and honeycomb grinding.

> [!question]- NTM1T11. STL vs. 3MF / AMF file formats in additive manufacturing
> STL approximates a 3D surface as a triangle mesh (vertices and outward normals) with no units, color, or material metadata; XML-based 3MF and AMF embed units, materials, colors, and lattice definitions.

> [!question]- NTM1T12. Hot Isostatic Pressing (HIP)
> A post-processing treatment applying simultaneous high inert gas pressure ($100$ to $200\text{ MPa}$ argon) and high temperature to close internal gas and lack-of-fusion pores in metal AM parts and boost fatigue life.


## Theory check

> [!question]- NTM1C1. Which NTM processes cannot cut electrically non-conductive ceramics or glass, and which ones should you choose instead?
> EDM, Wire-EDM, ECM, ECG, and PAC all require an electrically conductive workpiece. For non-conductive ceramics or glass, choose USM, AWJM, AJM, LBM, or CHM (use USM or AWJM when zero HAZ is required).

> [!question]- NTM1C2. Why do USM and AJM perform poorly on soft, ductile metals despite excelling on hard, brittle ceramics?
> Both rely on kinetic abrasive microchipping; soft ductile metals absorb impact energy by plastic denting and allow abrasive grit to embed in the surface instead of fracturing off clean chips.

> [!question]- NTM1C3. What are the four functions of the dielectric fluid in EDM, and how does the fluid differ between sinker EDM and Wire-EDM?
> It insulates the gap until breakdown voltage, confines the plasma channel, cools tool and workpiece, and flushes eroded debris. Sinker EDM normally uses hydrocarbon oil/kerosene, whereas Wire-EDM uses deionized (DI) water.

> [!question]- NTM1C4. Why does raising discharge current $I$ in sinker EDM increase MRR while worsening surface finish $R_a$?
> Higher current puts more thermal energy into each spark, melting a larger crater volume ($MRR \propto I / T_m^{1.23}$); deeper craters create rougher peaks and valleys (higher $R_a$) and a thicker recast layer and HAZ.

> [!question]- NTM1C5. In ECM, which electrode is the workpiece, and why does dissolved metal not plate onto the tool cathode?
> The workpiece is the anode ($+$) so it oxidizes and dissolves ('Anode dissolves Away'), and the tool is the cathode ($-$). High-pressure salt electrolyte precipitates dissolved metal ions as insoluble hydroxide sludge and flushes them out before plating can occur.

> [!question]- NTM1C6. Why can Plasma Arc Cutting (PAC) cut stainless steel and aluminum cleanly while conventional oxy-fuel cutting cannot?
> Oxy-fuel cutting depends on exothermic oxidation of iron and fails when refractory chromium or aluminum oxides refuse to melt and flow; PAC uses a $10,000$ to $28,000\ ^\circ\text{C}$ plasma jet to melt and blow out any electrically conductive metal.

> [!question]- NTM1C7. What happens to staircase cusp height $h_{\text{cusp}}$ and total layer count $N_L$ when you halve layer thickness $t_L$ in AM?
> Cusp height $h_{\text{cusp}} = t_L\cos\theta$ cuts in half ($0.5\times$), smoothing inclined surfaces, while layer count $N_L = \lceil H/t_L \rceil$ doubles ($2\times$), doubling layer-change overhead and lengthening build time.

> [!question]- NTM1C8. Why are additively manufactured parts typically weaker in the Z (build) direction than in the X-Y plane?
> Intra-layer rasters or melt tracks fuse continuously within each layer, whereas Z-axis bonds form sequentially across partially cooled previous layers, creating weaker inter-layer interfaces (most pronounced in FDM and un-HIPped metal AM).

> [!question]- NTM1C9. Which ISO/ASTM 52900 AM processes do not need dedicated support structures, and which category is designed to repair worn turbine blades?
> Polymer SLS and Binder Jetting (BJT) are self-supported by the surrounding powder bed (and Sheet Lamination by waste sheet), unlike SLA, FDM, and metal LPBF (which needs welded metal supports as heat sinks and tie-downs). Directed Energy Deposition (DED) repairs worn turbine blades by melting blown powder or wire onto an existing 3D part.
