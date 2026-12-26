---
type: drill-set
generated: drill_to_md
drill: mfg-advanced-joining-and-welding
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Manufacturing and Industrial Processes
semester: 4th Year - 2nd Semester
topic: "Advanced Joining and Welding Processes"
companion: "[[Advanced Joining and Welding Processes - Reviewer]]"
tags:
  - drill
---
# Advanced Joining and Welding Processes - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Advanced Joining and Welding Processes - Reviewer]].

## Formulas from memory

> [!question]- WLD1F1. Linear oxy-fuel cutting or electric arc welding travel time $t$ (with lengthwise cut convention and key length conversions)
> $$t = \frac{L}{v}$$ where $L$ is the cut or seam length (for a lengthwise plate cut, use the longer dimension) and $v$ is linear travel speed in matching units ($1\text{ ft} = 12\text{ in} = 30.48\text{ cm} = 304.8\text{ mm}$).

> [!question]- WLD1F2. Total combined oxy-acetylene gas consumption $V_{\text{tot}}$ in $\text{ft}^3$ and conversion to $\text{m}^3$
> $$V_{\text{tot}} = L_{\text{ft}} \left(\dot{v}_{\text{O}_2} + \dot{v}_{\text{C}_2\text{H}_2}\right)$$ with $L_{\text{ft}} = L_{\text{in}} / 12$ and $1\text{ ft}^3 = (0.3048\text{ m})^3 = 0.0283168\text{ m}^3$ ($1\text{ m}^3 = 35.3147\text{ ft}^3$).

> [!question]- WLD1F3. Gross electrical arc power $P_{\text{gross}}$ and AWS nominal heat input per unit length $H_{\text{nom}}$
> $$P_{\text{gross}} = V \cdot I, \qquad H_{\text{nom}} = \frac{V \cdot I}{v}$$ with arc voltage $V$ in $\text{V}$, current $I$ in $\text{A}$, travel speed $v$ in $\text{mm/s}$, $P_{\text{gross}}$ in $\text{W}$ ($\text{J/s}$), and $H_{\text{nom}}$ in $\text{J/mm}$ (divide by $1000$ for $\text{kJ/mm}$).

> [!question]- WLD1F4. Net arc heat input per unit weld length $H_{\text{net}}$ transferred to the workpiece
> $$H_{\text{net}} = \frac{\eta \, V \, I}{v}$$ where $\eta$ is arc thermal efficiency ($0.60\text{ to }0.75$ GTAW, $0.75\text{ to }0.85$ SMAW/GMAW, $0.90\text{ to }0.99$ SAW), $v$ is in $\text{mm/s}$, and $H_{\text{net}}$ is in $\text{J/mm}$.

> [!question]- WLD1F5. Expected weld-metal cross-sectional area $A_w$ from melting efficiency $\eta_m$, net heat input $H_{\text{net}}$, and unit melting energy $u_m$
> $$A_w = \frac{\eta_m \, H_{\text{net}}}{u_m} = \frac{\eta_m \, \eta \, V \, I}{u_m \, v}$$ with $A_w$ in $\text{mm}^2$, $\eta_m \approx 0.30\text{ to }0.65$, and $u_m \approx 10.0\text{ J/mm}^3$ for mild steel ($\approx 2.9\text{ J/mm}^3$ for aluminum).

> [!question]- WLD1F6. Resistance welding Joule heat generation $H$ and AC cycle-to-seconds weld time conversion
> $$H = I^2 R t, \qquad t = \frac{N_{\text{cycles}}}{f}$$ with RMS current $I$ in $\text{A}$, total inter-electrode resistance $R$ in $\Omega$ ($1\ \mu\Omega = 10^{-6}\ \Omega$), weld duration $t$ in $\text{s}$ ($f = 60\text{ Hz}$ standard), and $H$ in $\text{J}$.

> [!question]- WLD1F7. Cylindrical resistance spot-weld nugget volume $V_n$, melting energy $H_{\text{melt}}$, and conductive heat-loss fraction
> $$V_n = \frac{\pi}{4} d^2 h, \qquad H_{\text{melt}} = u_m V_n, \qquad \text{Loss}\% = \frac{H - H_{\text{melt}}}{H} \times 100\%$$ where $d$ and $h$ are nugget diameter and height in $\text{mm}$ and $u_m$ is unit melting energy in $\text{J/mm}^3$.

> [!question]- WLD1F8. International Institute of Welding (IIW) Carbon Equivalent ($CE$) formula and weldability thresholds
> $$CE = \%\text{C} + \frac{\%\text{Mn}}{6} + \frac{\%\text{Cr} + \%\text{Mo} + \%\text{V}}{5} + \frac{\%\text{Ni} + \%\text{Cu}}{15}$$ Thresholds: $CE \le 0.40\%$ good weldability; $0.40\% < CE \le 0.60\%$ moderate (preheat + low-H rod); $CE > 0.60\%$ poor (high preheat + low-H + PWHT).

> [!question]- WLD1F9. Balanced exothermic Thermit welding (TW) aluminothermic reactions for magnetite ($\text{Fe}_3\text{O}_4$) and ferric oxide ($\text{Fe}_2\text{O}_3$)
> $$8\text{Al} + 3\text{Fe}_3\text{O}_4 \longrightarrow 9\text{Fe} + 4\text{Al}_2\text{O}_3 + \text{heat}, \qquad 2\text{Al} + \text{Fe}_2\text{O}_3 \longrightarrow 2\text{Fe} + \text{Al}_2\text{O}_3 + \text{heat}$$ Reaches roughly $2500\text{ to }3000^\circ\text{C}$ without electrical power.

> [!question]- WLD1F10. Oxy-acetylene welding (OAW) primary (inner cone) and secondary (outer envelope) combustion reactions
> Primary (inner cone, $\sim 3100\text{ to }3400^\circ\text{C}$): $$\text{C}_2\text{H}_2 + \text{O}_2 \longrightarrow 2\text{CO} + \text{H}_2 + \text{heat}$$ Secondary (outer envelope, $\sim 1260\text{ to }2100^\circ\text{C}$): $$2\text{CO} + \text{O}_2 \longrightarrow 2\text{CO}_2, \qquad 2\text{H}_2 + \text{O}_2 \longrightarrow 2\text{H}_2\text{O}$$

> [!question]- WLD1F11. AWS temperature boundary separating brazing from soldering and optimal capillary joint clearance
> $$T_L > 450^\circ\text{C}\ (840^\circ\text{F}) \text{ for brazing}, \qquad T_L \le 450^\circ\text{C}\ (840^\circ\text{F}) \text{ for soldering}$$ Base metals never melt in either process; optimal capillary clearance is $0.025\text{ to }0.20\text{ mm}$ ($0.001\text{ to }0.008\text{ in}$).


## Problems with fresh numbers

### WLD1P1

A $5\text{ ft} \times 10.0\text{ ft} \times 3\text{ in}$ thick carbon steel plate is cut lengthwise by an automatic oxy-acetylene cutting machine at a steady travel speed of $20.0\text{ cm/min}$.

> [!question]- Part 1. Find the lengthwise cut distance in $\text{cm}$.
> **Hint**
>
> Lengthwise selects the longer plate dimension $L$, with $1\text{ ft} = 30.48\text{ cm}$.
>
> **Work**
>
> $L_{\text{cm}} = (10.0\text{ ft})(30.48\text{ cm/ft}) = 304.80\text{ cm}$
>
> **Answer:** $L = 304.80$ cm

> [!question]- Part 2. Compute the average cutting time in seconds.
> **Hint**
>
> Ignore plate thickness once speed is given: $t = (L_{\text{cm}} / v) \times 60$.
>
> **Work**
>
> $t = \frac{ 304.80\text{ cm} }{ 20.0\text{ cm/min} } = 15.24\text{ min} = (15.24)(60) = 914.4\text{ s}$
>
> **Answer:** $t = 914.4$ s

### WLD1P2

A $5\text{ ft} \times 10\text{ ft} \times 2.0\text{ cm}$ thick steel plate is cut lengthwise by hand using an oxy-acetylene torch at a manual cutting speed of $3.1\text{ to }3.7\text{ mm/s}$.

> [!question]- Part 1. Find the mean manual cutting speed in $\text{mm/s}$.
> **Hint**
>
> Take the arithmetic mean of the stated speed range: $v_{\text{avg}} = (v_1 + v_2)/2$.
>
> **Work**
>
> $v_{\text{avg}} = \frac{ 3.1 + 3.7 }{2} = 3.40\text{ mm/s}$
>
> **Answer:** $v_avg = 3.400$ mm/s

> [!question]- Part 2. Compute the manual cutting time in minutes.
> **Hint**
>
> Convert the longer dimension $L$ to mm ($1\text{ ft} = 304.8\text{ mm}$), divide by $v_{\text{avg}}$ to get seconds, then divide by $60$.
>
> **Work**
>
> $L = (10)(304.8) = 3,048.00\text{ mm}$; $t = \frac{ 3,048.00 }{ 3.40 } = 896.47\text{ s} = 14.94\text{ min}$
>
> **Answer:** $t = 14.94$ min

### WLD1P3

An oxy-acetylene weld joins a $69\text{ in}$ long seam in a $0.375\text{ in}$ steel plate at a consumption rate of $9.5\text{ ft}^3/\text{ft}$ of oxygen and $6.0\text{ ft}^3/\text{ft}$ of acetylene.

> [!question]- Part 1. Find the total combined gas consumption in $\text{ft}^3$.
> **Hint**
>
> Convert seam length to feet ($L_{\text{ft}} = L_{\text{in}}/12$) and multiply by $(q_{\text{O}_2} + q_{\text{C}_2\text{H}_2})$.
>
> **Work**
>
> $L = 69/12 = 5.75\text{ ft}$; $V_{\text{tot}} = (5.75)(9.5 + 6.0) = 89.12\text{ ft}^3$
>
> **Answer:** $V_tot = 89.12$ ft^3

> [!question]- Part 2. Convert the total combined gas volume to $\text{m}^3$.
> **Hint**
>
> Multiply by $(0.3048)^3 = 0.0283168\text{ m}^3/\text{ft}^3$.
>
> **Work**
>
> $V_{\text{tot}} = (89.12\text{ ft}^3)(0.0283168\text{ m}^3/\text{ft}^3) = 2.52\text{ m}^3$
>
> **Answer:** $V_tot = 2.524$ m^3

### WLD1P4

An electric arc welding pass runs at a steady travel rate of $23\text{ in/min}$ along a $6.25\text{ ft}$ long seam on a $0.375\text{ in}$ thick steel plate.

> [!question]- Part 1. Find the single-pass welding time in minutes.
> **Hint**
>
> Convert seam length to inches ($L_{\text{in}} = 12 L_{\text{ft}}$) and compute $t = L_{\text{in}} / v$.
>
> **Work**
>
> $L = (6.25)(12) = 75.0\text{ in}$; $t = \frac{ 75.0\text{ in} }{ 23\text{ in/min} } = 3.26\text{ min}$
>
> **Answer:** $t = 3.261$ min

> [!question]- Part 2. Express the same welding time in seconds.
> **Hint**
>
> Multiply the time in minutes by $60\text{ s/min}$.
>
> **Work**
>
> $t = (3.261\text{ min})(60\text{ s/min}) = 195.7\text{ s}$
>
> **Answer:** $t = 195.7$ s

### WLD1P5

A GMAW operation on carbon steel runs at $V = 26\text{ V}$ and $I = 200\text{ A}$ at a travel speed of $v = 5.5\text{ mm/s}$. Take arc thermal efficiency $\eta = 0.75$, melting efficiency $\eta_m = 0.55$, and unit melting energy $u_m = 10.0\text{ J/mm}^3$.

> [!question]- Part 1. Find the gross arc power in $\text{kW}$ and the nominal heat input in $\text{kJ/mm}$.
> **Hint**
>
> $P_{\text{gross}} = VI/1000$ ($\text{kW}$) and $H_{\text{nom}} = (VI/v)/1000$ ($\text{kJ/mm}$).
>
> **Work**
>
> $P_{\text{gross}} = (26)(200) = 5,200\text{ W} = 5.20\text{ kW}$; $H_{\text{nom}} = \frac{ 5,200 }{ 5.5 \times 1000 } = 0.945\text{ kJ/mm}$
>
> **Answer:** $P_gross = 5.200$ kW; $H_nom = 0.9455$ kJ/mm

> [!question]- Part 2. Find the net heat input transferred to the plate in $\text{kJ/mm}$.
> **Hint**
>
> $H_{\text{net}} = \eta H_{\text{nom}}$.
>
> **Work**
>
> $H_{\text{net}} = (0.75)(0.945) = 0.709\text{ kJ/mm}$
>
> **Answer:** $H_net = 0.7091$ kJ/mm

> [!question]- Part 3. Compute the expected weld-metal cross-sectional area $A_w$ in $\text{mm}^2$.
> **Hint**
>
> $A_w = \eta_m (H_{\text{net}} \times 1000) / u_m$ with $H_{\text{net}}$ converted to $\text{J/mm}$.
>
> **Work**
>
> $A_w = \frac{ (0.55)(0.75)(5,200) }{ (10.0)(5.5) } = 39.00\text{ mm}^2$
>
> **Answer:** $A_w = 39.00$ mm^2

### WLD1P6

A resistance spot weld joins two low-carbon steel sheets using $I = 13000\text{ A}$ for $t = 0.18\text{ s}$ across a total inter-electrode resistance $R = 90\ \mu\Omega$. The cylindrical weld nugget has diameter $d = 5.0\text{ mm}$ and height $h = 2.0\text{ mm}$. Take $u_m = 10.0\text{ J/mm}^3$ for steel.

> [!question]- Part 1. Compute the total Joule heat generated in $\text{J}$.
> **Hint**
>
> Convert $R$ from $\mu\Omega$ to $\Omega$ ($\times 10^{-6}$) and compute $H = I^2 R t$.
>
> **Work**
>
> $H = (13000)^2(90 \times 10^{-6})(0.18) = 2,737.8\text{ J}$
>
> **Answer:** $H = 2,737.8$ J

> [!question]- Part 2. Find the cylindrical nugget volume in $\text{mm}^3$ and the melting energy $H_{\text{melt}}$ in $\text{J}$.
> **Hint**
>
> $V_n = (\pi/4) d^2 h$ and $H_{\text{melt}} = u_m V_n$.
>
> **Work**
>
> $V_n = \frac{\pi}{4}(5.0)^2(2.0) = 39.27\text{ mm}^3$; $H_{\text{melt}} = (10.0)(39.27) = 392.70\text{ J}$
>
> **Answer:** $V_n = 39.27$ mm^3; $H_melt = 392.70$ J

> [!question]- Part 3. Determine the percentage of generated heat lost by conduction into the surrounding sheets and water-cooled electrodes.
> **Hint**
>
> $\text{Loss}\% = ((H - H_{\text{melt}}) / H) \times 100\%$.
>
> **Work**
>
> $H_{\text{lost}} = 2,737.8 - 392.70 = 2,345.10\text{ J}$; $\text{Loss}\% = \frac{ 2,345.10 }{ 2,737.8 } \times 100\% = 85.66\%$
>
> **Answer:** $Loss = 85.66$ %

### WLD1P7

A structural/machinery steel has chemical composition (wt%): $0.32\%\text{ C}$, $0.65\%\text{ Mn}$, $0.05\%\text{ Cr}$, $0.00\%\text{ Mo}$, $0.00\%\text{ V}$, $0.00\%\text{ Ni}$, and $0.00\%\text{ Cu}$.

> [!question]- Part 1. Compute the IIW Carbon Equivalent $CE$ in percent.
> **Hint**
>
> Plug weight percentages directly into $CE = \text{C} + \text{Mn}/6 + (\text{Cr}+\text{Mo}+\text{V})/5 + (\text{Ni}+\text{Cu})/15$.
>
> **Work**
>
> $CE = 0.32 + \frac{ 0.65 }{6} + \frac{ 0.05 + 0.00 + 0.00 }{5} + \frac{ 0.00 + 0.00 }{15} = 0.438\%$
>
> **Answer:** $CE = 0.4383$ %

> [!question]- Part 2. Compute the deviation $\Delta CE = CE - 0.40$ relative to the $0.40\%$ good-weldability preheat threshold (negative if below threshold).
> **Hint**
>
> Subtract $0.40$ from $CE$; a negative value means good weldability without preheat on moderate sections.
>
> **Work**
>
> $\Delta CE = 0.438 - 0.40 = 0.038\%$
>
> **Answer:** $dCE = 0.03833$ %


## Terms

> [!question]- WLD1T1. Coalescence, autogenous weld, and weldability
> **Coalescence** is the union of two surfaces into one continuous metallic crystal structure across the interface. An **autogenous weld** is a fusion weld made without added filler metal (common in thin-sheet GTAW, LBW, and EBW). **Weldability** is a metal's capacity to be welded into a defect-free structure under fabrication conditions.

> [!question]- WLD1T2. Five basic welding joint geometries and the difference between groove and fillet welds
> The five basic joints are **butt, lap, T-joint, corner, and edge**. **Groove welds** (square, V, bevel, U, J) join plates edge-to-edge in butt and corner assemblies, whereas **fillet welds** deposit triangular beads along lap, T, and corner intersections.

> [!question]- WLD1T3. AWS A5.1 SMAW electrode designation (`EXXYZ`), contrasting E6010 and E7018
> **E** = electrode, **XX** = minimum weld UTS in $\text{ksi}$, **Y** = position (`1` all, `2` flat/horizontal fillet, `4` flat/horizontal/overhead/vertical-down), **Z** = flux chemistry and current. **E6010** ($60\text{ ksi}$, cellulose sodium, DCEP only) gives deep root penetration; **E7018** ($70\text{ ksi}$, low-hydrogen iron-powder, AC/DCEP) must be stored in a heated rod oven.

> [!question]- WLD1T4. DCEP, DCEN, AC polarity, and arc blow
> **DCEP** (electrode $+$, legacy reverse polarity) gives deep SMAW penetration and cathodic oxide cleaning; **DCEN** (electrode $-$, legacy straight polarity) protects the tungsten tip in GTAW on steel; **AC** balances heat/cleaning and stops **arc blow** (deflection of a DC arc by asymmetric magnetic fields).

> [!question]- WLD1T5. GMAW (MIG vs. MAG) and its four metal transfer modes
> **MIG** uses inert gas ($\text{Ar/He}$); **MAG** uses active gas ($\text{CO}_2$ or $\text{Ar-CO}_2$). Transfer modes: **short-circuiting** (low $I/V$, thin sheet, all positions), **globular** (medium $I$, $\text{CO}_2$, high spatter, flat/horizontal), **spray** (high $I$, $\ge 80\%\text{ Ar}$, deep penetration, flat/horizontal), and **pulsed-spray** (spray quality out of position).

> [!question]- WLD1T6. Submerged Arc Welding (SAW) versus Electroslag Welding (ESW)
> **SAW** buries a continuous bare wire arc under a granular flux mound ($\eta = 90\%\text{ to }99\%$, no UV/spatter, flat/horizontal only). **ESW** uses an arc at startup only to melt conductive flux, then welds thick vertical plates ($25\text{ to }300+\text{ mm}$) upward by $I^2 R$ resistance heating of the molten slag bath.

> [!question]- WLD1T7. Keyhole welding and the core differences between EBW and LBW
> **Keyhole welding** (in EBW, LBW, PAW) vaporizes a deep narrow capillary cavity for aspect ratios up to $20:1$ and minimal distortion. **EBW** accelerates electrons ($25\text{ to }200\text{ kV}$) inside a **vacuum chamber** and emits **X-rays**; **LBW** uses $\text{CO}_2$ ($10.6\ \mu\text{m}$) or fiber/Nd:YAG ($1.06\ \mu\text{m}$) lasers in **open air** with shield gas, limited by reflection on bright Al and Cu.

> [!question]- WLD1T8. Resistance Spot Welding (RSW) four-step cycle and the role of hold time
> The four timed steps are **squeeze time** (apply clamping force $F$), **weld time** (pass current $I$), **hold time** (maintain $F$ after current stops so the nugget solidifies under pressure without shrinkage porosity or expulsion cracks), and **off time** (release electrodes).

> [!question]- WLD1T9. Flash Welding (FW) versus Upset Welding (UW)
> Both join bars, rods, or tubes butt-to-butt. **UW** presses the ends tightly together first and heats solely by interface resistance until upset; **FW** brings ends lightly into contact so localized arcing (**flashing**) heats and cleans the faces before a rapid high-force upset stroke expels molten oxides outward.

> [!question]- WLD1T10. Friction Stir Welding (FSW) and Explosion Welding (EXW)
> **FSW** plunges a non-consumable rotating shoulder and profiled pin to plasticize and stir plates below $T_m$ ($0.7\text{ to }0.8\,T_m$), welding hot-crack-prone **2xxx/7xxx aluminum**. **EXW** detonates an explosive sheet for an oblique high-velocity collision that strips oxides and forms a **wavy mechanical interlock** for large dissimilar plate cladding.

> [!question]- WLD1T11. Sweating, wiping, and braze welding
> **Sweating** tins two mating surfaces with solder, applies flux, clamps them, and reheats to fuse the joint. **Wiping** joins **lead pipes** by pouring pasty high-lead solder ($\sim 30\text{Sn-}70\text{Pb}$) and molding it with a cloth pad. **Braze welding** deposits $\text{Cu-Zn}$ filler into a beveled V-groove by torch without capillary attraction.

> [!question]- WLD1T12. Fusion Zone (FZ), Partially Melted Zone (PMZ), and Coarse-Grained HAZ (CGHAZ)
> **FZ** completely melted ($T > T_m$) and solidifies as columnar dendrites. **PMZ** sits between solidus and liquidus where grain-boundary films can liquefy. **CGHAZ** ($\sim 1100\text{ to }1500^\circ\text{C}$ unmelted steel) suffers severe austenite grain growth and rapid quenching into brittle martensite, making it the most crack-sensitive zone.


## Theory check

> [!question]- WLD1C1. Why does GTAW use DCEN on steel and stainless steel, yet switch to AC on aluminum and magnesium?
> On steel, **DCEN** directs roughly two-thirds of arc heat into the workpiece rather than overheating the non-consumable tungsten tip. On **aluminum and magnesium**, refractory surface oxide ($\text{Al}_2\text{O}_3$, $T_m \approx 2050^\circ\text{C}$ vs. $660^\circ\text{C}$ for Al) requires **AC** so the positive half-cycle (DCEP) blasts away the oxide while the negative half-cycle cools the tungsten.

> [!question]- WLD1C2. Which oxy-acetylene flame is hottest, why is it avoided on carbon steel, and why is it preferred on brass and bronze?
> The **oxidizing flame** ($\text{O}_2:\text{C}_2\text{H}_2 > 1.15:1$, short pointed hissing cone) reaches the highest peak temperature ($\sim 3400^\circ\text{C}$). It decarburizes and embrittles carbon steel with iron oxides, but on **brass and bronze** it forms a protective $\text{ZnO}$ surface film that suppresses volatile zinc vaporization.

> [!question]- WLD1C3. Why does oxy-fuel cutting (OFC) cut carbon steel rapidly yet fail on 304 stainless steel and aluminum, and why is acetylene dissolved in acetone?
> OFC oxidizes hot iron ($\sim 870^\circ\text{C}$) into liquid $\text{Fe}_3\text{O}_4$ that melts below steel and blows out the kerf; stainless steel forms refractory $\text{Cr}_2\text{O}_3$ ($> 2200^\circ\text{C}$) and aluminum forms $\text{Al}_2\text{O}_3$ ($2050^\circ\text{C}$) while conducting heat away too fast. Free gaseous acetylene decomposes explosively above **$15\text{ psig}$ ($103\text{ kPa}$ gauge)**, so cylinders store it dissolved in **acetone**.

> [!question]- WLD1C4. In Resistance Spot Welding, why does melting begin between the two steel sheets rather than at the copper electrodes, and why are copper or silver sheets hard to resistance-weld?
> By $H = I^2 R t$, the same current $I$ passes through all series resistances, so heat peaks at the largest resistance: the **faying interface contact resistance $R_f$** between the two sheets, while water-cooled copper electrodes keep outer surfaces cool. Copper and silver sheets match electrode conductivity too closely and leave little $R_f$.

> [!question]- WLD1C5. How does the Philippine ME board convention for joining dissimilar metals compare with modern industrial solid-state practice?
> Philippine board MCQs key **Cold welding (CW)** for joining dissimilar metals without heat or melting (such as Al-to-Cu conductors), avoiding brittle fusion intermetallics. Modern industrial practice equally relies on **Friction welding (RFW)**, **Explosion welding (EXW)**, and **Ultrasonic welding (USW)** for dissimilar-metal joints.

> [!question]- WLD1C6. When are rosin fluxes versus corrosive fluxes (such as muriatic acid) used in soldering, and what mandatory cleanup applies to muriatic acid?
> **Non-corrosive rosin fluxes** are used in electrical and electronic soldering where residue could corrode fine copper traces. **Corrosive inorganic fluxes** ($\text{ZnCl}_2$, $\text{NH}_4\text{Cl}$, **muriatic acid / $\text{HCl}$**) clean heavy oxides on galvanized iron, brass, and plumbing copper, and **muriatic acid must be washed and neutralized thoroughly immediately afterward** so remaining acid does not eat the metal.

> [!question]- WLD1C7. Contrast hot cracking (solidification) and cold cracking (Hydrogen-Induced Cracking, HIC) by timing, location, causes, and remedies.
> **Hot cracking** occurs *during solidification* along the **fusion zone centerline** from low-melting $\text{FeS}$/P liquid films (prevented by low-S/P fillers and higher Mn/S ratio). **Cold cracking (HIC)** occurs *below $\sim 200^\circ\text{C}$* (often hours later) in the **HAZ** when **hard martensite + diffusible $\text{H}_2$ + tensile residual stress** coexist (prevented by preheat, baked low-H E7018 electrodes, and PWHT).

> [!question]- WLD1C8. What residual stress state develops along a constrained fusion weld bead, and what shop methods control weld distortion and residual stress?
> Solidifying weld metal tries to contract while constrained by cold base metal, creating **high longitudinal tensile residual stresses** (approaching $\sigma_y$) in the weld balanced by compressive stresses farther out. Controls include tack welding, rigid jigs, **backstep welding**, **balanced double-sided (X-groove) welds**, pre-cambering, preheating, and **stress-relief PWHT** below $A_1$ ($595\text{ to }650^\circ\text{C}$).

> [!question]- WLD1C9. Which NDT methods pair best to inspect a 316L austenitic stainless steel nozzle for surface cracks and internal lack of fusion, and why must MT be excluded?
> Pair **Liquid Penetrant Testing (PT)** for surface-breaking cracks with **Ultrasonic Testing (UT)** for internal planar lack-of-fusion defects and exact depth (use **RT** when volumetric porosity or slag is the main target). **Magnetic Particle Testing (MT)** fails because 316L austenitic stainless steel (like aluminum and copper) is **non-ferromagnetic**.
