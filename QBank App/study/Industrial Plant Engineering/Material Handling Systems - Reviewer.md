---
type: reviewer
area: Power and Industrial Plant Engineering
subject: Industrial Plant Engineering
topic: "Materials handling & industrial equipment"
drill: ipe-material-handling
board-subject: PIPE
tags:
  - industrial-plant-engineering
  - reviewer
  - material-handling-systems
---

# Material Handling Systems - Reviewer

> [!abstract] What this lesson asks for
> - Belt conveyor hardware (idlers, snub pulley, take-ups), capacity (TPH), effective tension, wrap ratio, and motor power.
> - Screw conveyors (capacity, friction power, Philippine OSHS Rule 1200 guarding), chain/apron/roller/pivoted-bucket conveyors, bucket elevators, and pneumatic conveying.
> - Crane and hoist classifications, parts, hoisting power, rated-load and brake rules, and ASME B30.5 hand signals.
> - Traction vs. drum elevators, wire ropes, ASME A17.1 limits, startup kinematics, PSME Code platform/occupancy sizing, escalators, forklifts, and AS/RS.

Full treatment, derivations, and worked steps: [[Material Handling Systems]].

## 1. Terms

- **Belt conveyor:** Endless belt on 3-roll **troughing idlers** (carrying) and flat **return idlers**, friction-driven at the head pulley; handles coal, copra, ores, and packages *(Labra, p. 28)*.[^1]
- **Snub pulley & take-up:** A **snub pulley** behind the head pulley raises wrap angle $\theta$ (from $180^\circ$ to $210^\circ\text{--}220^\circ$), lowering required belt tension. A **take-up** holds minimum $T_2$ and absorbs stretch (**gravity** for long belts; **screw** for short belts).
- **Screw (auger) conveyor:** Helicoid blade on a central shaft inside a stationary U-trough; dust-tight for flour, cement, grain, and pulverized coal, but wears fast on abrasives.
- **OSHS Rule 1200 screw guarding:** Conveyors **$\le 2{,}100\ \text{mm}$** above floor require **substantial lids**; those **$\le 600\ \text{mm}$** above or below floor may use **standard railings** or covers/gratings *(Labra, p. 28)*.
- **Chain & roller conveyors:** **Flight/scraper** drags solids with chain flights (low first cost, high power, heavy wear); **apron** uses overlapping slats on chains for heavy, sharp, or hot solids; **roller** moves flat cartons/pallets (**accordion roller** has an extensible curved lattice frame, *Capote and Mandawe, p. VII-23*); **pivoted bucket carrier** lifts vertically and conveys horizontally in one loop; **weigh larry** feeds coal from overhead bunkers while leaving the boiler aisle clear *(Labra, p. 28)*.
- **Bucket elevators:** **Centrifugal** runs at **high speed** with **spaced** buckets to fling free-flowing grain or sand; **continuous** runs at **low speed** with **closely spaced** triangular buckets pouring fragile or lumpy solids gently over the prior bucket back.

![[ipe-mh-02-screw-and-bucket-elevator.png|420]]
*Screw conveyor ($D, d, p, \phi$, OSHS lid) and centrifugal vs. continuous bucket elevator discharge.*

- **Pneumatic conveying:** **Dilute phase** suspends solids at $15\text{--}35\ \text{m/s}$, solids/air $<15$, $<100\ \text{kPa}$ or vacuum (low speed causes **saltation**). **Dense phase** pushes plugs at $2\text{--}10\ \text{m/s}$, solids/air $>20\text{--}100$, $100\text{--}600\ \text{kPa}$ for fragile or abrasive solids.
- **Crane vs. hoist & parts *(Labra, p. 28)*:** **Hoist** lifts vertically only (no car); **crane** lifts and traverses. **Jib** stays horizontal (fixed inclination); **boom** luffs. **Trolley** carries the hoist on a track. **Cab** houses operator, hoist, and controls; **cage** houses operator and controls only. **Buffer** cushions impact; **bumper** is a rigid travel stop.
- **Crane types:** **EOT bridge** spans elevated runways (rectangular bay coverage); **gantry** stands on movable legs on ground rails; **jib** has a fixed column and swinging horizontal arm; **pillar** is supported only at its base; **derrick** uses a mast and luffing boom; **crawler** runs on endless tracks *(ASME B30.5)*; **locomotive** runs on rails; **monorail** runs a hoist on one I-beam.

![[ipe-mh-03-cranes-eot-jib.png|420]]
*EOT bridge crane on elevated runways and fixed-inclination jib crane vs. luffing boom.*

- **Crane safety & ASME B30.5 signals:** Mark **rated load capacity** legibly on the hoist/load block; inspect brakes **periodically**. **Stop:** one arm horizontal, palm down, rigid (emergency: both arms swung horizontally). Two-hand **Hoist:** both arms horizontal at sides, moved upward and back (**Lower:** downward).[^2]
- **Elevators & wire ropes:** **Traction** loops ropes over a driving sheave to a counterweight (slips if the car hits pit **buffers**); **winding-drum** anchors ropes to a drum (slow, low-rise). Ropes *(MD Ref, p. 56)*: **$6\times 7$** stiff haulage; **$6\times 19$** general hoisting/elevators; **$6\times 37$** extra-flexible cranes/high-speed elevators; **$8\times 19$** traction elevators.
- **Escalators, forklifts & AS/RS:** Escalator slope $\le 30^\circ$, speed $\le 38\ \text{m/min}$ ($125\ \text{fpm}$) *(ASME A17.1)*.[^3] Forklift CG must stay inside the **stability triangle** (front wheels and rear pivot); loads past $600\ \text{mm}$ ($24\ \text{in}$) reduce capacity. **AS/RS** uses computer-guided S/R cranes in high-bay narrow aisles.

>
> [!tip] Quick fact
> 

> - **ASME A17.1 ropes:** min **3** (traction) or **2** (drum); min diameter **$9.5\ \text{mm}$ ($3/8\ \text{in}$)** for hoisting and counterweight ropes.
> - **Passenger rope FS (ASME A17.1):** $7.60$ ($50\ \text{fpm}$), $8.20$ ($150$), $9.50$ ($350$), $10.00$ ($450$), $10.60$ ($600$), $11.55$ ($1{,}000$), **$11.90$ ($1{,}400\text{--}1{,}500+\ \text{fpm}$)**.
> - **Hoistways (PD 1096):** $\ge 4$ elevators in one zone need $\ge 2$ hoistways (max 4/hoistway); residential buildings $\ge 5$ storeys need $\ge 1$ 24-hour passenger elevator.

## 2. Formulas

**Belt conveyors** $$Q_v = 3600,A,v\ [\text{m}^3/\text{h}], \quad \dot{m} = 3.6,\rho,A,v = \frac{\rho Q_v}{1000}\ [\text{t/h}], \quad m_{\text{mat}} = \rho A\ [\text{kg/m}]$$ $$T_e = P_1+P_2+P_3 = m_{\text{mat}}gH + fLg(m_{\text{mat}}+m_{\text{parts}})\ [\text{N}]$$ $$\frac{T_1}{T_2} \le e^{\mu\theta}, \quad T_2 = \frac{T_e}{e^{\mu\theta}-1}, \quad T_1 = T_2+T_e, \quad P_{\text{motor}} = \frac{T_e v}{1000,\eta_{\text{drive}}}\ [\text{kW}]$$ $A$ ($\text{m}^2$), $v$ ($\text{m/s}$), $\rho$ ($\text{kg/m}^3$), $L,H$ ($\text{m}$), $f$ ($0.02\text{--}0.03$), $m_{\text{parts}}$ ($\text{kg/m}$), $\theta$ (**rad**), $\mu$, $\eta_{\text{drive}}$.

![[ipe-mh-01-belt-conveyor-geometry.png|420]]
*Inclined belt conveyor, 3-roll troughed load cross-section ($\beta, \alpha$), and head-pulley wrap ($T_1, T_2, \theta$).*

**Screw conveyors & bucket elevators** $$Q_v = 60\frac{\pi}{4}(D^2-d^2)pN\phi\ [\text{m}^3/\text{h}], \quad P_m = \frac{\dot{m}_{\text{kg/s}}gLF_m}{1000}\ [\text{kW}]$$ $$N_1 T_1 = N_2 T_2, \quad v_{\text{chain}} = \frac{pT_1 N_1}{12}\ [\text{fpm}], \quad N_c = \frac{30}{\pi}\sqrt{\frac{g}{R}}\ [\text{rpm}]$$ $D,d,p$ ($\text{m}$, or $p$ in $\text{in}$ for $v_{\text{chain}}$), $N$ ($\text{rpm}$), $\phi$ ($0.15\text{--}0.45$), $F_m$ material factor, $T$ teeth, $R$ ($\text{m}$).

**Cranes & hoists** $$P_{\text{hp}} = \frac{Wh}{550t}\ [\text{hp}], \qquad P_{\text{W}} = \frac{mgh}{t}\ [\text{W}]$$ $W$ ($\text{lb}$), $h$ ($\text{ft}$ or $\text{m}$), $t$ ($\text{s}$), $m$ ($\text{kg}$), $1\ \text{hp} = 550\ \text{ft}\cdot\text{lb/s}$.

**Elevators & wire ropes *(MD Ref, p. 56; PSME Code)*** $$a = \frac{v_2^2-v_1^2}{2S}, \quad F_t = \left(1+\frac{a}{g}\right)(W_L+W_r)+F_b, \quad T = m(g+a)$$ $$\text{B.S.} \approx \frac{D_{\text{mm}}^2}{20}\ [\text{t}], \qquad F_u = 76{,}000,d_r^2\ [\text{lb}]$$ $$W = 35.10A^2+326.224A\ (A \le 4.65\ \text{m}^2), \quad W = 2.458A^2+611.36A-621.4\ (A > 4.65\ \text{m}^2)$$ $$\text{Persons} = \frac{A_F}{9.3}, \qquad N_{\text{elev}} = \left\lceil\frac{\text{Persons}}{220}\right\rceil$$ $S$ ($\text{m}$), $D_{\text{mm}}$ ($\text{mm}$), $d_r$ ($\text{in}$), $A$ net platform area ($\text{m}^2$), $W$ ($\text{kg}$), $A_F$ occupied area above 1st floor ($\text{m}^2$).

![[ipe-mh-04-traction-elevator.png|420]]
*Traction elevator hoistway with sheaves, three ropes, car, counterweight, and pit buffers.*

## 3. Worked answers

**1. Belt conveyor capacity, tensions, and motor power** Given: $L=120\ \text{m}$, $H=12\ \text{m}$, $A=0.065\ \text{m}^2$, $v=2.2\ \text{m/s}$, $\rho=850\ \text{kg/m}^3$, $m_{\text{parts}}=38\ \text{kg/m}$, $f=0.025$, $\theta=210^\circ=3.6652\ \text{rad}$, $\mu=0.35$, $\eta_{\text{drive}}=0.85$. $$Q_v = 3600(0.065\ \text{m}^2)(2.2\ \text{m/s}) = \boxed{514.8\ \text{m}^3/\text{h}}, \quad \dot{m} = 3.6(850\ \text{kg/m}^3)(0.065\ \text{m}^2)(2.2\ \text{m/s}) = \boxed{437.6\ \text{t/h}}$$ $$m_{\text{mat}} = (850\ \text{kg/m}^3)(0.065\ \text{m}^2) = 55.25\ \text{kg/m}$$ $$T_e = (55.25)(9.81)(12) + (0.025)(120)(9.81)(55.25+38) = 6{,}504.0+2{,}744.3 = \boxed{9.25\ \text{kN}}$$ $$e^{\mu\theta} = e^{(0.35)(3.6652)} = 3.6068, \quad T_2 = \frac{9{,}248.4\ \text{N}}{3.6068-1} = \boxed{3.55\ \text{kN}}, \quad T_1 = 3{,}547.8+9{,}248.4 = \boxed{12.80\ \text{kN}}$$ $$P_{\text{motor}} = \frac{(9{,}248.4\ \text{N})(2.2\ \text{m/s})}{1000(0.85)} = \boxed{23.94\ \text{kW}}$$

**2. Bucket elevator sprocket & chain *(MDSP Weekly Exam 10, Item 8)*** Given: $p=1.75\ \text{in}$, $N_1=120\ \text{rpm}$, $T_1=11$, $N_2=38\ \text{rpm}$. $$T_2 = \frac{(120\ \text{rpm})(11\ \text{teeth})}{38\ \text{rpm}} = 34.74 \approx \boxed{35\ \text{teeth}}, \quad v_{\text{chain}} = \frac{(1.75\ \text{in})(11)(120\ \text{rpm})}{12\ \text{in/ft}} = \boxed{192.5\ \text{fpm}}$$

**3. Screw conveyor capacity & material power** Given: $L=18\ \text{m}$, $D=0.300\ \text{m}$, $d=0.075\ \text{m}$, $p=0.300\ \text{m}$, $N=60\ \text{rpm}$, $\phi=0.30$, $\rho=750\ \text{kg/m}^3$, $F_m=0.8$. $$Q_v = 60\frac{\pi}{4}(0.300^2-0.075^2)(0.300)(60)(0.30) = \boxed{21.47\ \text{m}^3/\text{h}}, \quad \dot{m} = \frac{(750)(21.47)}{1000} = \boxed{16.10\ \text{t/h}}$$ $$P_m = \frac{(4.473\ \text{kg/s})(9.81\ \text{m/s}^2)(18\ \text{m})(0.8)}{1000} = \boxed{0.632\ \text{kW}}$$

**4. EOT crane hoisting power *(MD Problems 3, Items 41 and 42)*** Given: (a) $W=300\ \text{lb}$, $h=10\ \text{ft}$, $t=12\ \text{s}$; (b) $m=150\ \text{kg}$, $h=4\ \text{m}$, $t=15\ \text{s}$. $$P_a = \frac{(300\ \text{lb})(10\ \text{ft})}{(550\ \text{ft}\cdot\text{lb/s/hp})(12\ \text{s})} = \boxed{0.45\ \text{hp}}, \quad P_b = \frac{(150\ \text{kg})(9.81\ \text{m/s}^2)(4\ \text{m})}{15\ \text{s}} = \boxed{392\ \text{W}}$$

**5. Elevator acceleration & dynamic tension *(IBONG MDSP 3, p. 3)*** Given: rise $366\ \text{m}$ (unused), $v_1=0$, $v_2=5\ \text{m/s}$, $S=10.68\ \text{m}$, $m=2{,}000\ \text{kg}$. $$a = \frac{(5\ \text{m/s})^2}{2(10.68\ \text{m})} = \boxed{1.17\ \text{m/s}^2}, \quad T = (2{,}000\ \text{kg})(9.81+1.1704\ \text{m/s}^2) = \boxed{21.96\ \text{kN}}$$

**6. PSME Code platform load & occupancy *(MD Ref, p. 56)*** Given: (a) $A=4.0\ \text{m}^2$, $10.0\ \text{m}^2$; (b) $W=13{,}600\ \text{kg}$; (c) $860$ occupants. $$W(4.0) = 35.10(4.0)^2+326.224(4.0) = \boxed{1{,}866.5\ \text{kg}}, \quad W(10.0) = 2.458(10.0)^2+611.36(10.0)-621.4 = \boxed{5{,}738\ \text{kg}}$$ $$2.458A^2+611.36A-14{,}221.4=0 \implies A = \frac{-611.36+\sqrt{611.36^2-4(2.458)(-14{,}221.4)}}{2(2.458)} = \boxed{21.42\ \text{m}^2}$$ $$N_{\text{elev}} = \left\lceil\frac{860}{220}\right\rceil = \lceil 3.91 \rceil = \boxed{4\ \text{elevators}}$$

## 4. Traps

- **Wrap angle in radians:** Entering $210^\circ$ into $e^{\mu\theta}$ instead of $3.6652\ \text{rad}$ blows up $T_1/T_2$.
- **Metric vs. short ton:** $1\ \text{t} = 1{,}000\ \text{kg}$; $1\ \text{short ton} = 2{,}000\ \text{lb} = 907.2\ \text{kg}$.
- **OSHS screw guard heights:** $\le 2{,}100\ \text{mm}$ requires **substantial lids**; $\le 600\ \text{mm}$ allows railings or gratings.
- **Bucket elevator discharge:** Centrifugal is **high speed, spaced**; continuous is **low speed, closely spaced**.
- **Extra pitch in sprocket problems:** $T_2 = N_1 T_1/N_2$ ignores pitch $p$; $p$ gives chordal speed $pT_1 N_1/12$ (slightly below pitch-circle speed $\pi D_1 N_1/12$).
- **Crane term pairs:** **Jib** stays horizontal vs. **boom** luffs; **buffer** cushions energy vs. **bumper** stops travel; **cab** includes hoist vs. **cage** has operator and controls only.
- **Elevator ropes:** Min **3** (traction) vs. **2** (drum); min diameter **$9.5\ \text{mm}$ ($3/8\ \text{in}$)** (ignore $25\text{--}60\ \text{mm}$ distractors); passenger FS rises with speed ($7.60$ at $50\ \text{fpm}$ to **$11.90$ at $1{,}500\ \text{fpm}$**).
- **PSME platform cutoff & rounding:** Test $A$ against $4.65\ \text{m}^2$ ($W \approx 2{,}276\ \text{kg}$) before choosing the quadratic; always round $N_{\text{elev}}$ **up**.
- **Unused elevator givens:** Ignore total building rise ($366\ \text{m}$) when finding startup acceleration from $v$ and $S$.

[^1]: Labra (p. 28) prints "oars" for **ores**, "pivoted buck carriers" for **pivoted bucket carriers**, and "expect" for **except**.

[^2]: Older local reviewers cite **five short whistle blasts** for "lower the boom." ASME B30.2/B30.5 and OSHA 1926.1419 do not standardize whistle codes; treat it as a local convention.

[^3]: Local reviewers quote balustrade width $560\ \text{mm}$ to $1.20\ \text{m}$; ASME A17.1 step width is $560\text{--}1{,}016\ \text{mm}$ ($22\text{--}40\ \text{in}$).
