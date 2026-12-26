---
type: drill-set
generated: drill_to_md
drill: mfg-metal-casting-processes
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Manufacturing and Industrial Processes
semester: 4th Year - 2nd Semester
topic: "Metal Casting Processes"
companion: "[[Metal Casting Processes - Reviewer]]"
tags:
  - drill
---
# Metal Casting Processes - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Metal Casting Processes - Reviewer]].

## Formulas from memory

> [!question]- MCF1. Total heating energy $H$ required to heat, melt, and superheat a metal charge of volume $V$ and density $\rho$
> $$H = \rho V \left[ c_s (T_m - T_o) + H_f + c_l (T_p - T_m) \right]$$ with $\rho$ in $\text{kg/m}^3$, $V$ in $\text{m}^3$, $c_s, c_l$ in $\text{kJ/(kg}\cdot\text{K)}$, $H_f$ in $\text{kJ/kg}$, and temperatures in ${}^\circ\text{C}$ or $\text{K}$.

> [!question]- MCF2. Superheat $\Delta T_s$ of molten metal at pouring
> $$\Delta T_s = T_p - T_m$$ where $T_p$ is pouring temperature and $T_m$ is melting (or liquidus) temperature, in ${}^\circ\text{C}$, $\text{K}$, or ${}^\circ\text{F}$.

> [!question]- MCF3. Chvorinov's rule for total solidification time $t_s$ and casting modulus $M$
> $$t_s = C_m \left(\frac{V}{A}\right)^n = C_m M^n, \qquad M = \frac{V}{A}$$ where $C_m$ is the mold constant ($\text{s/cm}^2$ or $\text{min/in}^2$) and $n \approx 2$ by board default.

> [!question]- MCF4. Casting modulus $M = V/A$ for a sphere of diameter $D$, a cube of side $s$, and an uninsulated $H = D$ cylinder
> $$M_{\text{sphere}} = \frac{r}{3} = \frac{D}{6}, \qquad M_{\text{cube}} = \frac{s}{6}, \qquad M_{\text{cyl }(H=D,\text{ all faces})} = \frac{D}{6}$$ (If the top face of the $H = D$ cylindrical riser is insulated, $M_r = D/5$.)

> [!question]- MCF5. Riser modulus criterion (thermal rule) and feeding volume criterion
> Thermal rule: $$\frac{t_{s,r}}{t_{s,c}} = \left(\frac{M_r}{M_c}\right)^2 > 1 \quad (\text{conservative rule: } M_r \ge 1.20\,M_c)$$ Volume rule: $$V_{\text{usable}} = \eta_r V_r > \beta V_c$$ where $\eta_r \approx 14\text{ to }20\%$ for an open sand riser and $\beta$ is volumetric solidification shrinkage.

> [!question]- MCF6. Free-fall metal velocity $v$ at depth $h$ below the pouring-cup free surface (Bernoulli / Torricelli)
> $$v = \sqrt{2 g h}$$ with $g = 9.81\text{ m/s}^2 = 981\text{ cm/s}^2 = 32.174\text{ ft/s}^2$ and $h$ measured from the free liquid surface in the pouring cup.

> [!question]- MCF7. Parabolic sprue taper relation (continuity) to prevent air aspiration
> $$\frac{A_2}{A_1} = \sqrt{\frac{h_1}{h_2}} \iff A_1 = A_2 \sqrt{\frac{h_2}{h_1}}$$ where $h_1$ is metal depth in the pouring cup above the sprue top, $h_2 = h_t$ is total head to the sprue base, and $A_1 > A_2$.

> [!question]- MCF8. Volumetric flow rate $Q$, mold filling time $t_f$, and Reynolds number $Re$ at the choke
> $$Q = A_c v_c = A_c \sqrt{2 g h_t}, \qquad t_f = \frac{V_{\text{cavity}}}{Q}, \qquad Re = \frac{\rho v d}{\mu}$$ where $A_c$ is the choke cross-sectional area and $d = \sqrt{4 A_c / \pi}$ for a circular choke.

> [!question]- MCF9. Pattern dimension with linear shrinkage allowance $s$ and external draft change $\Delta\text{OD}_{\text{draft}}$
> $$L_{\text{pattern}} = L_{\text{rough}}(1 + s), \qquad \Delta\text{OD}_{\text{draft}} = 2 H \tan\theta$$ where $s$ is the linear shrinkage fraction ($\text{mm/mm}$) and $\theta$ is the draft angle ($0.5^\circ\text{ to }3^\circ$).

> [!question]- MCF10. Net upward Archimedes buoyancy force $F_b$ acting on a submerged sand core
> $$F_b = (\rho_{\text{metal}} - \rho_{\text{core}})\,g\,V_{\text{core}}$$ in newtons ($\text{N}$) with densities in $\text{kg/m}^3$, $g = 9.81\text{ m/s}^2$, and $V_{\text{core}}$ in $\text{m}^3$.

> [!question]- MCF11. Dimensionless G-factor for centrifugal casting in terms of angular velocity $\omega$ or tangential velocity $v$
> $$G = \frac{F_c}{W} = \frac{\omega^2 R}{g} = \frac{v^2}{g R}$$ Typically $G = 60\text{ to }80$ for horizontal true centrifugal casting in metal molds.

> [!question]- MCF12. Required rotational speed $N$ (in rpm) for true horizontal centrifugal casting from $G$ and bore diameter $D$
> $$N = \frac{30}{\pi} \sqrt{\frac{g G}{R}} = \frac{30}{\pi} \sqrt{\frac{2 g G}{D}}$$ with $D$ in $\text{m}$ and $g = 9.81\text{ m/s}^2$ (usually referenced to the inside bore $D_i$).


## Problems with fresh numbers

### MCP1

A foundry melts 15 kg of pure aluminum ($\rho = 2{,}700\text{ kg/m}^3$, $T_m = 660^\circ\text{C}$, $c_s = 0.90\text{ kJ/(kg}\cdot\text{K)}$, $H_f = 397\text{ kJ/kg}$, $c_l = 1.08\text{ kJ/(kg}\cdot\text{K)}$) starting from $T_o = 30^\circ\text{C}$ and pours at $T_p = 800^\circ\text{C}$. Assume 100% thermal transfer to the metal.

> [!question]- Part 1. Find the superheat $\Delta T_s$ in ${}^\circ\text{C}$.
> **Hint**
>
> $\Delta T_s = T_p - T_m$
>
> **Work**
>
> $\Delta T_s = 800 - 660 = 140^\circ\text{C}$
>
> **Answer:** $\Delta T_s = 140.0$ °C

> [!question]- Part 2. Find the total heat required $H$ in kJ.
> **Hint**
>
> $H = m[c_s(T_m - T_o) + H_f + c_l(T_p - T_m)]$
>
> **Work**
>
> $q_{\text{total}} = 0.90(660 - 30) + 397 + 1.08(140) = 1,115.20\text{ kJ/kg}$; $H = (15)(1,115.20) = 16,728.0\text{ kJ}$
>
> **Answer:** $H = 16,728.0$ kJ

> [!question]- Part 3. Find the energy required per unit volume $H/V$ in $\text{J/cm}^3$.
> **Hint**
>
> Compute $V = (m/\rho)\times 10^6\text{ cm}^3$ and divide $H\times 10^3\text{ J}$ by $V$.
>
> **Work**
>
> $V = 15/2700 \times 10^6 = 5,555.6\text{ cm}^3$; $H/V = (16,728.0 \times 10^3)/5,555.6 = 3,011.0\text{ J/cm}^3$
>
> **Answer:** $H/V = 3,011.0$ J/cm^3

### MCP2

A cylindrical test casting of diameter $D = 75\text{ mm}$ and height $H = 140\text{ mm}$ solidifies in $t_s = 180\text{ s}$ in a green-sand mold. Using Chvorinov's rule with $n = 2$ and uniform heat transfer across all outer surfaces, consider a $180\text{ mm} \times 160\text{ mm} \times 30\text{ mm}$ rectangular plate poured in the same alloy and mold.

> [!question]- Part 1. Find the mold constant $C_m$ in $\text{s/cm}^2$.
> **Hint**
>
> Convert cylinder dimensions to cm, find $M_{\text{cyl}} = V/A$, then $C_m = t_s / M_{\text{cyl}}^2$.
>
> **Work**
>
> $V_{\text{cyl}} = 618.50\text{ cm}^3$, $A_{\text{cyl}} = 418.22\text{ cm}^2$, $M_{\text{cyl}} = 1.4789\text{ cm}$; $C_m = 180/(1.4789)^2 = 82.30\text{ s/cm}^2$
>
> **Answer:** $C_m = 82.30$ s/cm^2

> [!question]- Part 2. Find the solidification time of the rectangular plate in seconds.
> **Hint**
>
> Find $V_{\text{plate}}$, $A_{\text{plate}}$, $M_{\text{plate}} = V/A$, then $t_{s,\text{plate}} = C_m M_{\text{plate}}^2$.
>
> **Work**
>
> $V_{\text{plate}} = 864.0\text{ cm}^3$, $A_{\text{plate}} = 780.0\text{ cm}^2$, $M_{\text{plate}} = 1.1077\text{ cm}$; $t_{s,\text{plate}} = (82.30)(1.1077)^2 = 101.0\text{ s}$
>
> **Answer:** $t_{s,\text{plate}} = 101.0$ s

> [!question]- Part 3. Find the solidification time of a sphere with the same volume as the plate, in seconds.
> **Hint**
>
> $r = (3V_{\text{plate}}/(4\pi))^{1/3}$, $M_{\text{sphere}} = r/3$, $t_{s,\text{sphere}} = C_m M_{\text{sphere}}^2$.
>
> **Work**
>
> $r = 5.908\text{ cm}$, $M_{\text{sphere}} = 1.9695\text{ cm}$; $t_{s,\text{sphere}} = (82.30)(1.9695)^2 = 319.2\text{ s}$
>
> **Answer:** $t_{s,\text{sphere}} = 319.2$ s

### MCP3

A mold cavity of volume $V_c = 4000\text{ cm}^3$ is poured through a pouring cup of metal depth $h_1 = 60\text{ mm}$ feeding a vertical sprue of height $220\text{ mm}$. The sprue base is the choke with circular area $A_2 = 4.5\text{ cm}^2$. Neglect friction and take $g = 9.81\text{ m/s}^2$.

> [!question]- Part 1. Find the molten-metal velocity $v_2$ at the sprue base in m/s.
> **Hint**
>
> Total head $h_2 = h_1 + h_{\text{sprue}}$ from the pouring-cup surface; $v_2 = \sqrt{2 g h_2}$.
>
> **Work**
>
> $h_2 = (60 + 220)/10 = 28.0\text{ cm}$; $v_2 = \sqrt{2(981)(28.0)}/100 = 2.34\text{ m/s}$
>
> **Answer:** $v_2 = 2.344$ m/s

> [!question]- Part 2. Find the minimum sprue top area $A_1$ in $\text{cm}^2$ to avoid air aspiration.
> **Hint**
>
> Continuity: $A_1 = A_2\sqrt{h_2 / h_1}$.
>
> **Work**
>
> $A_1 = (4.5)\sqrt{28.0/6.0} = 9.72\text{ cm}^2$
>
> **Answer:** $A_1 = 9.721$ cm^2

> [!question]- Part 3. Find the mold filling time $t_f$ in seconds.
> **Hint**
>
> $Q = A_2 v_2$ (with $v_2$ in cm/s), then $t_f = V_c / Q$.
>
> **Work**
>
> $Q = (4.5)(234.38) = 1,054.7\text{ cm}^3/\text{s}$; $t_f = 4000/1,054.7 = 3.79\text{ s}$
>
> **Answer:** $t_f = 3.792$ s

### MCP4

A rectangular cast-steel bar measures $14\text{ cm} \times 12\text{ cm} \times 24\text{ cm}$ and has a solidification shrinkage of $\beta = 4.5\%$. An uninsulated cylindrical riser with $H = D$ (heat transfer across all outer surfaces) is sized by Chvorinov's rule ($n = 2$) so that $t_{s,\text{riser}} = 1.40\,t_{s,\text{casting}}$. Assume $14\%$ usable feed efficiency.

> [!question]- Part 1. Find the casting modulus $M_c$ in cm.
> **Hint**
>
> $M_c = V_c / A_c$
>
> **Work**
>
> $V_c = 4,032\text{ cm}^3$, $A_c = 1,584\text{ cm}^2$; $M_c = 4,032/1,584 = 2.545\text{ cm}$
>
> **Answer:** $M_c = 2.545$ cm

> [!question]- Part 2. Find the required riser diameter $D$ (equal to height $H$) in cm.
> **Hint**
>
> $M_r = \sqrt{t_{s,r}/t_{s,c}}\,M_c$, and for an uninsulated $H = D$ cylinder, $M_r = D/6$.
>
> **Work**
>
> $M_r = \sqrt{1.40}(2.545) = 3.012\text{ cm}$; $D = 6 M_r = 18.07\text{ cm}$
>
> **Answer:** $D = 18.07$ cm

> [!question]- Part 3. Find the usable feed volume $V_{\text{usable}}$ of the riser in $\text{cm}^3$.
> **Hint**
>
> $V_r = \pi D^3 / 4$ and $V_{\text{usable}} = 0.14 V_r$.
>
> **Work**
>
> $V_r = \pi(18.07)^3/4 = 4,634.8\text{ cm}^3$; $V_{\text{usable}} = 0.14(4,634.8) = 648.9\text{ cm}^3$ (exceeds shrinkage demand $181.4\text{ cm}^3$)
>
> **Answer:** $V_{\text{usable}} = 648.9$ cm^3

### MCP5

A cast bushing has finished machined dimensions: outer diameter $\text{OD} = 220\text{ mm}$, cored bore $\text{ID} = 70\text{ mm}$, and height $H = 150\text{ mm}$. Machining allowance is $3.0\text{ mm}$ per machined surface (applied to OD, bore, top, and bottom faces), linear shrinkage allowance is $10\text{ mm/m}$, and external draft is $2.0^\circ$ added radially outward toward the parting plane over the full pattern height.

> [!question]- Part 1. Find the base pattern outer diameter $\text{OD}_{\text{pat,base}}$ (after machining and shrinkage, before draft) in mm.
> **Hint**
>
> Add $2\times$ machining stock to OD, then multiply by $(1 + s)$.
>
> **Work**
>
> $\text{OD}_{\text{rough}} = 220 + 2(3.0) = 226.0\text{ mm}$; $\text{OD}_{\text{pat,base}} = 226.0(1 + 0.010) = 228.26\text{ mm}$
>
> **Answer:** $\text{OD}_{\text{pat,base}} = 228.26$ mm

> [!question]- Part 2. Find the core-box bore diameter $\text{ID}_{\text{core}}$ (after machining and shrinkage) in mm.
> **Hint**
>
> Subtract $2\times$ machining stock from the finished bore ID before multiplying by $(1 + s)$.
>
> **Work**
>
> $\text{ID}_{\text{rough}} = 70 - 2(3.0) = 64.0\text{ mm}$; $\text{ID}_{\text{core}} = 64.0(1 + 0.010) = 64.64\text{ mm}$
>
> **Answer:** $\text{ID}_{\text{core}} = 64.64$ mm

> [!question]- Part 3. Find the pattern outer diameter at the parting plane $\text{OD}_{\text{pat,parting}}$ after adding draft, in mm.
> **Hint**
>
> Compute $H_{\text{pat}} = (H + 2\cdot\text{mach})(1+s)$, then add $2 H_{\text{pat}} \tan(\theta)$ to $\text{OD}_{\text{pat,base}}$.
>
> **Work**
>
> $H_{\text{pat}} = 157.56\text{ mm}$; $\Delta\text{OD}_{\text{draft}} = 2(157.56)\tan(2.0^\circ) = 11.00\text{ mm}$; $\text{OD}_{\text{pat,parting}} = 228.26 + 11.00 = 239.26\text{ mm}$
>
> **Answer:** $\text{OD}_{\text{pat,parting}} = 239.26$ mm

### MCP6

A cylindrical dry-sand core of diameter $d = 120\text{ mm}$, length $L = 500\text{ mm}$, and density $\rho_{\text{core}} = 1700\text{ kg/m}^3$ sits horizontally and completely submerged inside a mold poured with molten metal of density $\rho_{\text{metal}} = 7200\text{ kg/m}^3$. Take $g = 9.81\text{ m/s}^2$.

> [!question]- Part 1. Find the core volume $V_{\text{core}}$ in $\text{cm}^3$.
> **Hint**
>
> $V_{\text{core}} = \pi d^2 L / 4$
>
> **Work**
>
> $V_{\text{core}} = \pi(0.120)^2(0.500)/4 \times 10^6 = 5,654.9\text{ cm}^3$
>
> **Answer:** $V_{\text{core}} = 5,654.9$ cm^3

> [!question]- Part 2. Find the core weight $W_{\text{core}}$ in N.
> **Hint**
>
> $W_{\text{core}} = \rho_{\text{core}} g V_{\text{core}}$ (with $V$ in $\text{m}^3$).
>
> **Work**
>
> $W_{\text{core}} = (1700)(9.81)(0.00565) = 94.3\text{ N}$
>
> **Answer:** $W_{\text{core}} = 94.31$ N

> [!question]- Part 3. Find the net upward buoyancy force $F_b$ that core prints and chaplets must resist, in N.
> **Hint**
>
> $F_b = (\rho_{\text{metal}} - \rho_{\text{core}}) g V_{\text{core}}$
>
> **Work**
>
> $F_b = (7200 - 1700)(9.81)(0.00565) = 305.1\text{ N}$
>
> **Answer:** $F_b = 305.1$ N

### MCP7

A cast-iron pressure pipe of inside diameter $D_i = 200\text{ mm}$ and outside diameter $D_o = 230\text{ mm}$ is produced by horizontal true centrifugal casting using a design G-factor of $G = 60$ referenced to the inside bore. Take $g = 9.81\text{ m/s}^2$.

> [!question]- Part 1. Find the required mold rotational speed $N$ in rpm.
> **Hint**
>
> $N = (30/\pi)\sqrt{2 g G / D_i}$ with $D_i$ in meters.
>
> **Work**
>
> $N = (30/\pi)\sqrt{2(9.81)(60)/0.200} = 732.6\text{ rpm}$
>
> **Answer:** $N = 732.6$ rpm

> [!question]- Part 2. Find the inner-wall tangential velocity $v_i$ in m/s.
> **Hint**
>
> $\omega = 2\pi N / 60$ and $v_i = \omega R_i$.
>
> **Work**
>
> $\omega = 2\pi(732.6)/60 = 76.72\text{ rad/s}$; $v_i = (76.72)(0.100) = 7.67\text{ m/s}$
>
> **Answer:** $v_i = 7.672$ m/s

> [!question]- Part 3. Find the actual G-factor $G_o$ at the outer mold wall $D_o$.
> **Hint**
>
> $G_o = \omega^2 R_o / g$ (or $G_o = G (D_o / D_i)$).
>
> **Work**
>
> $G_o = (76.72)^2(0.115)/9.81 = 69.0$
>
> **Answer:** $G_o = 69.00$


## Terms

> [!question]- MCT1. Cope, drag, and cheek (in a sand-molding flask)
> The **cope** is the top half of the molding flask, the **drag** is the bottom half, and the **cheek** is an optional intermediate flask section used in three-part molds for undercuts.

> [!question]- MCT2. Sprue (downgate) vs. riser
> The **sprue** is the tapered vertical passage carrying molten metal downward from the pouring basin; the **riser** is a molten-metal reservoir that feeds liquid metal into thick sections during solidification shrinkage.

> [!question]- MCT3. Choke (in a gating system)
> The narrowest cross-sectional area ($A_c$) in the gating system, which controls the volumetric flow rate $Q$ and mold filling time $t_f$.

> [!question]- MCT4. Fluidity (in foundry practice)
> The capability of molten metal to flow into and fill a mold cavity before solidifying, measured empirically by flow length in a standard fluidity spiral mold (not simply the inverse of viscosity).

> [!question]- MCT5. Sweep pattern
> A contoured wooden or metal blade rotated around a central spindle in sand to form large uniform symmetrical shapes such as bells, kettles, wheels, and cylinders without building a full 3D pattern.

> [!question]- MCT6. Core prints and chaplets
> **Core prints** are recessed sockets in the sand mold that seat and locate the ends of a sand core; **chaplets** are small metal spacers (compatible with the casting alloy) placed between the mold wall and core to resist upward buoyancy and fuse into the solidified wall.

> [!question]- MCT7. Green-sand molding ingredients (four standard constituents)
> **Silica sand** ($\sim 85\text{ to }90\%$), **bentonite clay** binder ($\sim 4\text{ to }10\%$), **flour/paste or sea coal** ($\sim 1\text{ to }5\%$), and **water** ($\sim 2\text{ to }5\%$). 'Green' means the mold contains moisture at pouring.

> [!question]- MCT8. Dilatometer (in foundry sand testing)
> A high-temperature foundry testing instrument used to measure the **thermal expansion** of molding sand (especially quartz expansion near $573^\circ\text{C}$).

> [!question]- MCT9. Slush casting
> A permanent-mold process for low-melting alloys (zinc, tin, lead) where molten metal is poured into a split metal die and, after a thin shell freezes, the mold is inverted to drain the remaining liquid core, producing hollow ornaments, lamp bases, and statuettes.

> [!question]- MCT10. Investment casting (lost-wax process)
> An expendable-mold precision process using an injection-molded wax pattern tree coated in refractory ceramic slurry and stucco; the wax is melted out (dewaxed) and the shell is fired to cast intricate, zero-parting-line parts such as turbine blades and implants.

> [!question]- MCT11. Inoculation (in melt treatment)
> Adding small amounts of nucleating agents (such as ferrosilicon $\text{FeSi}$ to gray iron or $\text{Ti-B}$ to aluminum) just before pouring to **modify the microstructure and mechanical properties** of the cast metal (refining grains and preventing hard white-iron chill).

> [!question]- MCT12. Misrun, cold shut, and hot tear
> A **misrun** is incomplete cavity filling with rounded frozen edges; a **cold shut** is a smooth seam where two streams met without fusing; a **hot tear** is a jagged intergranular crack caused by a rigid mold or core restraining solid contraction near the solidus.


## Theory check

> [!question]- MCC1. Why do pure metals and eutectic alloys have higher casting fluidity than wide-freezing-range solid-solution alloys at the same superheat?
> Pure metals and eutectic alloys freeze at a single temperature with a smooth planar skin front so the liquid core keeps flowing. Solid-solution alloys freeze over a range ($T_L - T_S$), growing branching dendrites (mushy zone) that interlock and choke flow early.

> [!question]- MCC2. A thin plate, a cube, a cylinder, and a sphere of equal volume $V$ are poured in identical sand molds. Rank them from shortest to longest solidification time and explain via Chvorinov's rule.
> $t_{s,\text{plate}} < t_{s,\text{cube}} < t_{s,\text{cyl}} < t_{s,\text{sphere}}$. By $t_s = C_m (V/A)^2$, a sphere has the smallest surface area $A$ for a given volume $V$ (largest modulus $M$), so it freezes last, while a thin plate has the largest $A$ and freezes first.

> [!question]- MCC3. Why must a vertical sprue be tapered inward toward its base ($A_1 > A_2$) instead of being cylindrical?
> Gravity accelerates the falling metal ($v = \sqrt{2gh}$), so continuity ($Q = Av$) narrows the stream. A cylindrical wall leaves a sub-atmospheric gap that aspirates air and mold gases through permeable sand, causing oxide films (bifilms) and gas porosity.

> [!question]- MCC4. How do pressurized and unpressurized gating systems differ in choke location and flow behavior?
> **Pressurized gating** (e.g., $1:0.75:0.5$) puts the choke at the **ingate**, keeping the system full against aspiration but increasing exit jet velocity. **Unpressurized gating** (e.g., $1:2:2$) puts the choke at the **sprue base**, expanding downstream area to slow velocity and cut turbulence/dross in light metals.

> [!question]- MCC5. Why does gray cast iron have the smallest pattern shrinkage allowance among common cast metals?
> During eutectic solidification, low-density graphite flakes ($\rho \approx 2.25\text{ g/cm}^3$) precipitate out of denser iron/liquid ($\rho \approx 7.0\text{ g/cm}^3$), causing a volumetric expansion that offsets much of the freezing contraction ($\sim 8\text{ to }10\text{ mm/m}$ or $1/8\text{ in/ft}$).

> [!question]- MCC6. Adding extra clay and fine silica flour to green sand causes blowholes to appear. Which sand property dropped, and what grain traits maximize it?
> **Permeability** dropped because excess clay and fines clogged pore channels, trapping mold steam as blowholes. Permeability is highest for **coarse, uniform, rounded** sand grains.

> [!question]- MCC7. Why is aluminum die-cast in a cold-chamber machine rather than a hot-chamber machine, and what alloy property is essential?
> Molten aluminum ($\ge 660^\circ\text{C}$) dissolves and attacks the submerged steel gooseneck and plunger of a hot-chamber pot, so it requires a **cold-chamber** shot sleeve ladled per cycle. Die-casting aluminum alloys (such as near-eutectic Al-Si) must possess **considerable fluidity** to fill thin steel dies before freezing.

> [!question]- MCC8. Why can plaster-mold casting not be used for cast iron or steel, and what precision expendable-mold alternatives handle ferrous metals?
> Gypsum plaster ($\text{CaSO}_4\cdot 2\text{H}_2\text{O}$) decomposes chemically above $\sim 1{,}200^\circ\text{C}$, ruining ferrous castings. High-melting ferrous alloys require **ceramic-mold (Shaw)** or **investment** shells.

> [!question]- MCC9. How does a cupola furnace compare with electric arc and induction furnaces in foundry alloy selection?
> A **cupola** burns coke with limestone flux for continuous, high-tonnage **gray cast iron**; an **electric arc furnace (EAF)** handles large batches of **carbon/alloy steels** with slag refining; an **induction furnace** melts steels, ductile iron, and nonferrous alloys with zero combustion contamination and electromagnetic stirring.

> [!question]- MCC10. What is the role of an optical emission spectrometer in a foundry, and is chemical analysis an NDT method?
> A **spectrometer** gives the fastest complete elemental chemical analysis of steel or iron melt samples. **Chemical analysis is not an NDT method**; standard NDT methods for castings are VT, PT, MT, UT, and RT.
