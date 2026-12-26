---
type: drill-set
generated: drill_to_md
drill: md2-ic-engine-parts
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Machine Design 2
semester: 4th Year - 2nd Semester
topic: "Khurmi Ch. 32 Internal Combustion Engine Parts"
companion: "[[Internal Combustion Engine Parts]]"
tags:
  - drill
---
# Internal Combustion Engine Parts - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Internal Combustion Engine Parts]].

## Formulas from memory

> [!question]- ICF1. Cylinder wall thickness
> $t = \dfrac{pD}{2\sigma_c} + C$; $C$ = reboring allowance (Table 32.1); or $t = 0.045D + 1.6$ mm

> [!question]- ICF2. Bore and stroke from indicated power
> $IP = \dfrac{p_m\,l\,A\,n}{60}$, $n = N/2$ for four stroke; $l = 1.25D$ to $2D$; cylinder length $L = 1.15\,l$; $p_{max} = 9$ to $10\,p_m$

> [!question]- ICF3. Cylinder head thickness and studs
> $t_h = D\sqrt{C p/\sigma_c}$, $C = 0.1$; $\frac{\pi}{4}D^2p = n_s\frac{\pi}{4}d_c^2\sigma_t$, $d_c = 0.84d$, $n_s = 0.01D+4$ to $0.02D+4$

> [!question]- ICF4. Piston head thickness, two checks
> strength: $t_H = \sqrt{3pD^2/16\sigma_t}$; heat: $t_H = H/[12.56\,k\,(T_C - T_E)]$, $H = C\times HCV\times m\times BP$, $C = 0.05$; use the larger

> [!question]- ICF5. Piston ring thickness
> radial $t_1 = D\sqrt{3p_w/\sigma_t}$; axial $t_2 = 0.7t_1$ to $t_1$, minimum $D/(10\,n_R)$

> [!question]- ICF6. Piston skirt length and side thrust
> $R = P/10 = p_b\,D\,l$; $p_b$ = 0.25 (slow) to 0.5 N/mm² (fast); $l = 0.65D$ to $0.8D$

> [!question]- ICF7. Piston pin
> $\frac{\pi}{4}D^2p = p_{b1}\,d_0\,l_1$, $l_1 = 0.45D$, $p_{b1} = 25$ N/mm²; check $M = PD/8$ with $d_i = 0.6d_0$

> [!question]- ICF8. Connecting rod buckling (Rankine)
> $W_B = \dfrac{\sigma_cA}{1 + a(L/k_{xx})^2}$; $W_B = F_L\times FS$ (5 to 6); $a = 1/7500$; $I_{xx} \approx 3$ to $3.5\,I_{yy}$

> [!question]- ICF9. I-section proportions
> $B = 4t$, $H = 5t$, $A = 11t^2$, $I_{xx} = \frac{419}{12}t^4$, $I_{yy} = \frac{131}{12}t^4$; $H_1 = 1.1H$ to $1.25H$ (big end), $H_2 = 0.75H$ to $0.9H$ (small end)

> [!question]- ICF10. Whipping stress of the rod
> $M_{max} = \dfrac{m\omega^2 r\,l}{9\sqrt3}$, $m$ = total rod mass; $\sigma = M_{max}/Z_{xx}$

> [!question]- ICF11. Big end bolts and cap
> $F_I = m_R\omega^2r(1 + r/l)$ at TDC; $F_I = n_b\frac{\pi}{4}d_{cb}^2\sigma_t$; cap: $M = F_Ix/6$, $\sigma_b = 6M/(b_ct_c^2)$

> [!question]- ICF12. Centre crankshaft at dead centre
> $M_C = H_1b_2$, $d_c = (32M_C/\pi\sigma_b)^{1/3}$; web $t = 0.65d_c + 6.35$, $w = 1.125d_c + 12.7$

> [!question]- ICF13. Crank at maximum twisting moment
> $F_Q = F_P/\cos\phi$; $F_T = F_Q\sin(\theta+\phi)$; $F_R = F_Q\cos(\theta+\phi)$; $T_e = \sqrt{M^2+T^2} = \frac{\pi}{16}d^3\tau$

> [!question]- ICF14. Valve port, lift and stem
> $a_pv_p = av$; $h = d_p/(4\cos\alpha)$; $t = k\,d_p\sqrt{p/\sigma_b}$; $d_s = d_p/8 + 6.35$ mm

> [!question]- ICF15. Rocker arm loads
> $F_e = P + F_s + F_a$; $R_F = \sqrt{F_e^2 + F_c^2 - 2F_eF_c\cos\theta}$; pins $l = 1.25d$


## Problems with fresh numbers

### IC1

A four stroke diesel engine has brake power 10 kW at 1000 r.p.m., indicated mean effective pressure 0.4 N/mm² and mechanical efficiency 0.8. Take stroke = 1.5 bore, maximum pressure 9 times the mean, head stress 42 MPa, stud stress 65 MPa, core diameter 0.84 d.

> [!question]- Part 1. Find the cylinder bore.
> **Hint**
>
> $IP = BP/\eta_m$; $IP = p_m\,l\,A\,n/60$ with $n = N/2$
>
> **Work**
>
> $IP = 12,500$ W; $D = 147.1$ mm
>
> **Answer:** $D = 147.1$ mm

> [!question]- Part 2. Find the cylinder length (15% clearance on the stroke).
> **Hint**
>
> $L = 1.15\times1.5D$
>
> **Work**
>
> $l = 220.7$; $L = 253.7$ mm
>
> **Answer:** $L = 253.7$ mm

> [!question]- Part 3. Find the cylinder head thickness.
> **Hint**
>
> $t_h = D\sqrt{0.1\,p/\sigma_c}$
>
> **Work**
>
> $p = 3.60$; $t_h = 13.62$ mm
>
> **Answer:** $t_h = 13.62$ mm

> [!question]- Part 4. Find the stud nominal diameter (number of studs = $0.015D + 4$ rounded).
> **Hint**
>
> gas load = $n_s\frac{\pi}{4}d_c^2\sigma_t$, $d_c = 0.84d$
>
> **Work**
>
> $F = 61,182$ N; $n_s = 6$; $d = 16.83$ mm
>
> **Answer:** $d = 16.83$ mm

### IC2

A cast iron piston for a single acting four stroke engine: bore 100 mm, stroke 1.25 bore, maximum gas pressure 5 N/mm², $p_m$ = 0.7 N/mm², 2000 r.p.m., mechanical efficiency 80%, fuel 0.15 kg per BP per hour, HCV 42000 kJ/kg. Cast iron: $\sigma_t$ = 38 MPa, k = 46.6 W/m/°C, $T_C - T_E$ = 220°C. Ring gas pressure 0.035 N/mm², ring stress 90 MPa, skirt pressure 0.45 N/mm², pin bearing pressure 25 N/mm².

> [!question]- Part 1. Find the head thickness by strength.
> **Hint**
>
> $t_H = \sqrt{3pD^2/16\sigma_t}$
>
> **Work**
>
> $t_H = 15.71$ mm
>
> **Answer:** $t_H = 15.71$ mm

> [!question]- Part 2. Find the brake power and the head thickness by heat flow.
> **Hint**
>
> $H = 0.05\times HCV\times m\times BP$; $t_H = H/[12.56k(T_C - T_E)]$
>
> **Work**
>
> $IP = 11,454$ W; $BP = 9,163$ W; $H = 802$ W; $t_H = 6.23$ mm
>
> **Answer:** $t_H = 6.227$ mm

> [!question]- Part 3. Find the radial thickness of a piston ring.
> **Hint**
>
> $t_1 = D\sqrt{3p_w/\sigma_t}$
>
> **Work**
>
> $t_1 = 3.42$ mm
>
> **Answer:** $t_1 = 3.416$ mm

> [!question]- Part 4. Find the skirt length from the side thrust.
> **Hint**
>
> $R = 0.1\times\frac{\pi}{4}D^2p = p_bDl$
>
> **Work**
>
> $R = 3,927$ N; $l = 87.3$ mm
>
> **Answer:** $l = 87.27$ mm

> [!question]- Part 5. Find the piston pin outside diameter.
> **Hint**
>
> gas load = $p_{b1}\,d_0\,(0.45D)$
>
> **Work**
>
> $d_0 = 34.9$ mm
>
> **Answer:** $d_0 = 34.91$ mm

### IC3

Design an I-section connecting rod ($B = 4t$, $H = 5t$) for a 110 mm piston, maximum pressure 3.15 N/mm², rod length 400 mm, stroke 190 mm, 1800 r.p.m., reciprocating mass 2.5 kg. Factor of safety 6; Rankine constants 320 MPa and 1/7500 with $k_{xx} = 1.78t$. Big end $l/d$ = 1.3 at 10 N/mm²; small end $l/d$ = 2 at 15 N/mm²; two bolts at 60 MPa.

> [!question]- Part 1. Find the gas force and the buckling load.
> **Hint**
>
> $F_L = \frac{\pi}{4}D^2p$; $W_B = 6F_L$
>
> **Work**
>
> $F_L = 29,935$; $W_B = 179,613$ N
>
> **Answer:** $W_B = 179,613$ N

> [!question]- Part 2. Find the thickness $t$ of the section (solve Rankine for $t$).
> **Hint**
>
> $W_B = \dfrac{320\times11t^2}{1 + \frac{1}{7500}(l/1.78t)^2}$ gives a quadratic in $t^2$
>
> **Work**
>
> $t = 7.55$ mm; $B = 30.2$; $H = 37.8$ mm
>
> **Answer:** $t = 7.553$ mm

> [!question]- Part 3. Find the big end bearing diameter $d_c$.
> **Hint**
>
> $13d_c^2 = F_L$
>
> **Work**
>
> $d_c = 48.0$ mm
>
> **Answer:** $d_c = 47.99$ mm

> [!question]- Part 4. Find the small end bearing diameter $d_p$.
> **Hint**
>
> $30d_p^2 = F_L$
>
> **Work**
>
> $d_p = 31.6$ mm
>
> **Answer:** $d_p = 31.59$ mm

> [!question]- Part 5. Find the cap bolt force and nominal bolt diameter.
> **Hint**
>
> $F_I = m_R\omega^2r(1 + r/l)$; $d = d_{cb}/0.84$
>
> **Work**
>
> $F_I = 10,443$ N; $d_{cb} = 10.53$; $d = 12.53$ mm
>
> **Answer:** $F_I = 10,443$ N; $d = 12.53$ mm

### IC4

Centre crankshaft of a single cylinder four stroke engine at dead centre: bore 300 mm, maximum pressure 2.2 N/mm², bearings 1 and 2 are $b = 2D$ apart with the crankpin midway, flywheel weight 40 kN and belt pull 6.5 kN at the middle of a span $c$ = 800 mm. Allowable bending stress 75 MPa for the crankpin and 42 MPa for the shaft; crankpin bearing pressure 10 N/mm².

> [!question]- Part 1. Find the piston gas load and the bearing reaction $H_1$.
> **Hint**
>
> $F_P = \frac{\pi}{4}D^2p$; $H_1 = F_P/2$
>
> **Work**
>
> $F_P = 155.5$ kN; $H_1 = 77.8$ kN
>
> **Answer:** $F_P = 155.5$ kN

> [!question]- Part 2. Find the crankpin diameter.
> **Hint**
>
> $M_C = H_1b_2 = \frac{\pi}{32}d_c^3\sigma_b$
>
> **Work**
>
> $M_C = 23,326$ kN·mm; $d_c = 146.9$ mm
>
> **Answer:** $d_c = 146.9$ mm

> [!question]- Part 3. Find the crankpin length.
> **Hint**
>
> $l_c = F_P/(d_cp_b)$
>
> **Work**
>
> $l_c = 105.9$ mm
>
> **Answer:** $l_c = 105.9$ mm

> [!question]- Part 4. Find the crank web thickness and width.
> **Hint**
>
> $t = 0.65d_c + 6.35$; $w = 1.125d_c + 12.7$
>
> **Work**
>
> $t = 101.8$; $w = 177.9$ mm
>
> **Answer:** $t = 101.8$ mm; $w = 177.9$ mm

> [!question]- Part 5. Find the shaft diameter under the flywheel.
> **Hint**
>
> $M_S = \sqrt{M_W^2 + M_T^2}$ with $M_W = V_3c_1$, $M_T = H_3'c_1$
>
> **Work**
>
> $M_S = 8,105$ kN·mm; $d_s = 125.3$ mm
>
> **Answer:** $d_s = 125.3$ mm

### IC5

The crank of a centre crankshaft (bore 400 mm, bearings $b = 2D$ apart, crankpin midway) has turned 30° from the top dead centre, where the piston pressure is 0.9 N/mm² and the torque is maximum. $l/r$ = 5, crank radius 300 mm. Allowable shear stress 35 MPa.

> [!question]- Part 1. Find the angle $\phi$ of the connecting rod.
> **Hint**
>
> $\sin\phi = \sin\theta/(l/r)$
>
> **Work**
>
> $\phi = 5.74$°
>
> **Answer:** $φ = 5.739$ °

> [!question]- Part 2. Find the tangential force $F_T$ and the radial force $F_R$.
> **Hint**
>
> $F_Q = F_P/\cos\phi$; $F_T = F_Q\sin(\theta+\phi)$; $F_R = F_Q\cos(\theta+\phi)$
>
> **Work**
>
> $F_P = 113.1$ kN; $F_Q = 113.7$; $F_T = 66.4$; $F_R = 92.3$ kN
>
> **Answer:** $F_T = 66.39$ kN; $F_R = 92.26$ kN

> [!question]- Part 3. Find the crankpin diameter from the equivalent twisting moment.
> **Hint**
>
> $M_C = H_{R1}b_2$, $T_C = H_{T1}r$, $T_e = \sqrt{M_C^2 + T_C^2} = \frac{\pi}{16}d_c^3\tau$
>
> **Work**
>
> $M_C = 18,452$; $T_C = 9,959$; $T_e = 20,968$ kN·mm; $d_c = 145.0$ mm
>
> **Answer:** $d_c = 145.0$ mm

### IC6

Side (overhung) crankshaft of a 250 mm bore gas engine at dead centre: explosion pressure 2.1 N/mm²; crankpin $l_c = 0.8d_c$ at 10 N/mm²; web thickness $t = 0.6d_c$; allowable stress 60 MPa.

> [!question]- Part 1. Find the crankpin diameter and length.
> **Hint**
>
> $F_P = d_cl_cp_b = 0.8d_c^2p_b$
>
> **Work**
>
> $F_P = 103,084$ N; $d_c = 113.5$; $l_c = 90.8$ mm
>
> **Answer:** $d_c = 113.5$ mm; $l_c = 90.81$ mm

> [!question]- Part 2. Find the bending stress in the crankpin.
> **Hint**
>
> $M = 0.75F_Pl_c$, $Z = \frac{\pi}{32}d_c^3$
>
> **Work**
>
> $M = 7,020,856$ N·mm; $\sigma_b = 48.9$ MPa
>
> **Answer:** $σ_b = 48.89$ MPa

> [!question]- Part 3. Find the crank web width.
> **Hint**
>
> $M_w = F_P(0.75l_c + 0.5t)$; $\sigma = 6M_w/(wt^2) + F_P/(wt)$
>
> **Work**
>
> $t = 68.1$; $M_w = 10,531,284$; $w = 252.3$ mm
>
> **Answer:** $w = 252.3$ mm

### IC7

A conical steel valve ($k$ = 0.42) has port diameter 50 mm, maximum gas pressure 3.5 N/mm², safe bending stress 56 MPa and seat angle 45°.

> [!question]- Part 1. Find the valve head thickness.
> **Hint**
>
> $t = k\,d_p\sqrt{p/\sigma_b}$
>
> **Work**
>
> $t = 5.25$ mm
>
> **Answer:** $t = 5.250$ mm

> [!question]- Part 2. Find the stem diameter (lower value).
> **Hint**
>
> $d_s = d_p/8 + 6.35$
>
> **Work**
>
> $d_s = 12.60$ mm
>
> **Answer:** $d_s = 12.60$ mm

> [!question]- Part 3. Find the maximum lift.
> **Hint**
>
> $h = d_p/(4\cos\alpha)$
>
> **Work**
>
> $h = 17.68$ mm
>
> **Answer:** $h = 17.68$ mm

### IC8

Exhaust valve rocker arm of a four stroke engine: valve head 70 mm, lift 25 mm, moving mass 0.3 kg, cam action 110°, 1500 r.p.m., back pressure 0.4 N/mm², suction 0.025 N/mm² below atmosphere, equal arms 180 mm at 135°, simple harmonic motion. Pin bearing pressures 5 and 7 N/mm², $l = 1.25d$; spring stiffness 10 N/mm, $C$ = 8, $\tau$ = 420 MPa.

> [!question]- Part 1. Find the gas load plus weight, and the initial spring force.
> **Hint**
>
> $P = \frac{\pi}{4}d_v^2p_c + w$; $F_s = \frac{\pi}{4}d_v^2p_s - w$
>
> **Work**
>
> $P = 1,542.3$; $F_s = 93.3$ N
>
> **Answer:** $F_s = 93.27$ N

> [!question]- Part 2. Find the force due to valve acceleration and the maximum load $F_e$.
> **Hint**
>
> $t = \alpha/(6\times N/2)$, $a = (2\pi/t)^2(h/2)$, $F_a = ma + w$
>
> **Work**
>
> $t = 0.0244$ s; $a = 826$ m/s²; $F_a = 250.7$; $F_e = 1,886$ N
>
> **Answer:** $F_a = 250.7$ N; $F_e = 1,886$ N

> [!question]- Part 3. Find the fulcrum reaction and the fulcrum pin diameter.
> **Hint**
>
> $R_F = \sqrt{2F_e^2(1 - \cos\theta)}$; $R_F = 1.25d_1^2\times5$
>
> **Work**
>
> $R_F = 3,485$ N; $d_1 = 23.61$ mm
>
> **Answer:** $R_F = 3,485$ N; $d_1 = 23.61$ mm

> [!question]- Part 4. Find the roller pin diameter.
> **Hint**
>
> $F_c = 1.25d_2^2\times7$
>
> **Work**
>
> $d_2 = 14.68$ mm
>
> **Answer:** $d_2 = 14.68$ mm

> [!question]- Part 5. Find the valve spring wire diameter (total load $W = F_s + 10h$).
> **Hint**
>
> $K = \frac{4C-1}{4C-4} + \frac{0.615}{C}$; $d = \sqrt{8WCK/\pi\tau}$
>
> **Work**
>
> $W = 343.3$ N; $d = 4.44$ mm
>
> **Answer:** $d = 4.440$ mm


## Terms

> [!question]- ICT1. Dry liner
> Cylinder liner with no direct contact with the cooling water.

> [!question]- ICT2. Wet liner
> Liner whose outer surface is in direct contact with the cooling water.

> [!question]- ICT3. Trunk piston
> Piston open at one end with head, rings, skirt and pin.

> [!question]- ICT4. Gudgeon pin
> Piston pin (wrist pin) joining piston and small end; usually hollow, $d_i = 0.6d_0$.

> [!question]- ICT5. Piston slap
> Knock of a cold piston in its cylinder when the clearance is too large; more likely with aluminium.

> [!question]- ICT6. Whipping stress
> Bending stress in the connecting rod from its own inertia, largest when crank and rod are at right angles.

> [!question]- ICT7. Shims
> Thin metal strips (about 0.04 mm) between the big end cap and rod, removed as the bearing wears.

> [!question]- ICT8. Centre crankshaft
> Crank between two main bearings; three bearings in the single throw design.

> [!question]- ICT9. Side or overhung crankshaft
> Crank at the end of the shaft; only two bearings needed; used on medium and large horizontal engines.

> [!question]- ICT10. Poppet valve
> Mushroom valve with head, face and stem; the usual I.C. engine valve.

> [!question]- ICT11. Tappet
> Adjustable screw with lock nut at the rocker arm end that pushes the valve stem.


## Theory check

> [!question]- ICQ1. Value of $p_{max}$ in terms of $p_m$?
> 9 to 10 times the mean effective pressure.

> [!question]- ICQ2. Length of the cylinder compared with the stroke?
> 1.15 times the stroke (15% clearance); stroke is 1.25D to 2D.

> [!question]- ICQ3. Which piston head thickness do you adopt?
> The larger of the strength value and the heat value.

> [!question]- ICQ4. When are ribs needed under the piston head?
> When $t_H$ is more than 6 mm; rib thickness $t_H/3$ to $t_H/2$.

> [!question]- ICQ5. Side thrust on the liner as a share of gas load?
> One tenth.

> [!question]- ICQ6. Piston length and skirt length in terms of D?
> Piston D to 1.5D; skirt 0.65D to 0.8D.

> [!question]- ICQ7. Why is the connecting rod designed as a strut, and by what formula?
> Compression is much greater than tension; Rankine's formula.

> [!question]- ICQ8. About which axis does a rod buckle if $I_{xx} < 4I_{yy}$, and what end conditions?
> About the X axis, ends hinged ($L = l$); about Y the ends are taken fixed ($L = l/2$).

> [!question]- ICQ9. Under what force are the big end bolts and cap designed?
> The inertia force of the reciprocating parts at TDC on the exhaust stroke.

> [!question]- ICQ10. At what crank angle is the twisting moment largest?
> 25° to 30° after TDC for petrol engines, 30° to 40° for diesel engines.

> [!question]- ICQ11. Why is the inlet port made 20 to 40% larger than the exhaust port?
> For better cylinder charging.

> [!question]- ICQ12. Which rocker arm is the most heavily loaded, and what lever ratio for high speed?
> The exhaust valve rocker; $a/b$ = 1/1.3 (equal arms for moderate and low speed).

> [!question]- ICQ13. What class of lever is an IC engine rocker arm, and what section is preferred at high speed?
> First-class lever (fulcrum between load and effort); I-section for high speed, rectangular for low speed.

> [!question]- ICQ14. What failure modes govern the design of a rocker-arm pin, and what $l/d$ ratio is used?
> Bearing pressure sizes the pin with $l/d = 1.25$, then the pin is checked in double shear and bending.

> [!question]- ICQ15. What closes an engine poppet valve, and what steel is used for exhaust versus inlet valves?
> The valve spring closes the valve; exhaust valves use silchrome (silicon-chromium) steel and inlet valves use nickel-chromium alloy steel.
