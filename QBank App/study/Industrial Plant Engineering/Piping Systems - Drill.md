---
type: drill-set
generated: drill_to_md
drill: ipe-piping-systems
area: Power and Industrial Plant Engineering (PIPE)
subject: Industrial Plant Engineering
semester: 4th Year - 2nd Semester
topic: "Piping Systems"
companion: "[[Piping Systems]]"
tags:
  - drill
---
# Piping Systems - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Piping Systems]].

## Formulas from memory

> [!question]- f1. State the ASME power piping minimum wall thickness formula and the 12.5% mill-tolerance nominal wall relation.
> $$t_m = \frac{PD}{2S + 2yP} + C, \qquad t = \frac{t_m}{0.875} = \frac{8}{7}t_m$$
>
> $D$ is outside diameter, $P$ is internal design pressure, $S$ is allowable stress, $y$ is the temperature coefficient ($0.4$ for ferritic/carbon steel $\le 482\ ^\circ\text{C}$), and $C$ is the corrosion/thread allowance.

> [!question]- f2. State the gas/air and refrigeration pipe minimum wall thickness formula.
> $$t_m = \frac{PD}{2S + 0.8P} + C$$
>
> This matches the power piping equation with $y = 0.4$ ($2yP = 0.8P$). Apply $t = \frac{8}{7}t_m$ after adding $C$.

> [!question]- f3. State the maximum allowable service pressure formula for an existing pipe of nominal wall $t$.
> $$t_m = 0.875\,t, \qquad t_{\text{avail}} = t_m - C, \qquad P = \frac{2S\,t_{\text{avail}}}{D - 2y\,t_{\text{avail}}}$$

> [!question]- f4. State the ASME schedule number approximation.
> $$\text{Schedule} \approx \frac{1000\,P}{S}$$
>
> $P$ and $S$ must be in identical pressure units (both kPa, MPa, or psi).

> [!question]- f5. State the continuity equations used to size a steam pipe bore $D_i$ from mass flow $\dot{m}$, specific volume $v$, and design velocity $V$.
> $$\dot{V} = \dot{m}\,v, \qquad A = \frac{\dot{V}}{V}, \qquad D_i = \sqrt{\frac{4A}{\pi}}$$

> [!question]- f6. State the pipe warm-up condensate load formula for a line of length $L$ and linear mass $w$.
> $$m_{\text{pipe}} = w\,L, \qquad Q = m_{\text{pipe}}\,c_p\,(T_f - T_i), \qquad m_{\text{cond}} = \frac{Q}{h_{fg}}$$


## Problems with fresh numbers

### p1. Power piping wall thickness and pressure rating

A seamless carbon steel steam line ($D = 168.3\text{ mm}$ OD, $y = 0.4$) carries steam at $P = 3,500\text{ kPa}$. The allowable stress is $S = 95,000\text{ kPa}$ and the corrosion/thread allowance is $C = 1.5\text{ mm}$.

Assume a standard $-12.5\%$ mill wall-thickness tolerance.

> [!question]- Part 1. Find the minimum required wall thickness $t_m$ (mm).
> **Hint**
>
> Use $t_m = \frac{PD}{2S + 2yP} + C$ with $2yP = 0.8P$.
>
> **Work**
>
> $t_m = \frac{(3,500)(168.3)}{2(95,000) + 0.8(3,500)} + 1.5 = 4.5552\text{ mm}$
>
> **Answer:** $t_m = 4.555$ mm

> [!question]- Part 2. Find the minimum nominal wall thickness $t$ accounting for the $12.5\%$ mill tolerance (mm).
> **Hint**
>
> Divide the entire $t_m$ by $0.875$.
>
> **Work**
>
> $t = \frac{t_m}{0.875} = \frac{4.5552}{0.875} = 5.2060\text{ mm}$
>
> **Answer:** $t = 5.206$ mm

> [!question]- Part 3. If you select a pipe schedule with nominal wall $t_{\text{sched}} = 9.27\text{ mm}$, find the maximum allowable service pressure $P_{\max}$ (kPa).
> **Hint**
>
> Derate $t_{\text{sched}}$ by $0.875$, subtract $C$, then solve for $P$.
>
> **Work**
>
> $t_{\text{avail}} = 0.875(9.27) - 1.5 = 6.6113\text{ mm}$; $P_{\max} = \frac{2(95,000)(6.6113)}{168.3 - 0.8(6.6113)} = 7,705.85\text{ kPa}$
>
> **Answer:** $P_max = 7,705.8$ kPa

### p2. Compressed-air pipe wall thickness

A compressed-air steel pipe ($D = 141.3\text{ mm}$ OD) operates at $P = 1,800\text{ kPa}$ with allowable stress $S = 85,000\text{ kPa}$ and thread/corrosion allowance $C = 2.02\text{ mm}$.

> [!question]- Part 1. Find the minimum required wall thickness $t_m$ (mm).
> **Hint**
>
> Use $t_m = \frac{PD}{2S + 0.8P} + C$.
>
> **Work**
>
> $t_m = \frac{(1,800)(141.3)}{2(85,000) + 0.8(1,800)} + 2.02 = 3.5036\text{ mm}$
>
> **Answer:** $t_m = 3.504$ mm

> [!question]- Part 2. Find the minimum nominal wall thickness $t$ for a $12.5\%$ mill tolerance (mm).
> **Hint**
>
> Divide $t_m$ by $0.875$.
>
> **Work**
>
> $t = \frac{3.5036}{0.875} = 4.0041\text{ mm}$
>
> **Answer:** $t = 4.004$ mm

### p3. Refrigeration suction/discharge line wall thickness

A steel ammonia refrigerant line ($D = 73.0\text{ mm}$ OD) is designed for $P = 1,200\text{ kPa}$, allowable stress $S = 80,000\text{ kPa}$, and allowance $C = 1.2\text{ mm}$.

> [!question]- Part 1. Find the minimum required wall thickness $t_m$ (mm).
> **Hint**
>
> Apply the refrigeration piping formula $t_m = \frac{PD}{2S + 0.8P} + C$.
>
> **Work**
>
> $t_m = \frac{(1,200)(73.0)}{2(80,000) + 0.8(1,200)} + 1.2 = 1.7442\text{ mm}$
>
> **Answer:** $t_m = 1.744$ mm

> [!question]- Part 2. Find the nominal wall thickness $t$ accounting for $-12.5\%$ mill tolerance (mm).
> **Hint**
>
> Compute $t = t_m / 0.875$.
>
> **Work**
>
> $t = \frac{1.7442}{0.875} = 1.9934\text{ mm}$
>
> **Answer:** $t = 1.993$ mm

### p4. Maximum service pressure of an existing Schedule 80 pipe

An existing steel pipe ($D = 114.3\text{ mm}$ OD, nominal wall $t = 8.56\text{ mm}$) has allowable stress $S = 110,000\text{ kPa}$, $y = 0.4$, and allowance $C = 1.0\text{ mm}$.

> [!question]- Part 1. Find the maximum allowable internal service pressure $P$ (kPa).
> **Hint**
>
> First find $t_m = 0.875\,t$ and $t_{\text{avail}} = t_m - C$, then solve $P = \frac{2S\,t_{\text{avail}}}{D - 0.8\,t_{\text{avail}}}$.
>
> **Work**
>
> $t_m = 0.875(8.56) = 7.4900\text{ mm}$, $t_{\text{avail}} = 6.4900\text{ mm}$, $P = \frac{2(110,000)(6.4900)}{114.3 - 0.8(6.4900)} = 13,086.12\text{ kPa}$
>
> **Answer:** $P = 13,086.1$ kPa

### p5. Steam pipe diameter from flow rate and velocity

A pipe carries $\dot{m} = 4,200\text{ lb/h}$ of steam with specific volume $v_g = 2.500\text{ ft}^3/\text{lb}$ at a design velocity of $V = 4,500\text{ ft/min}$.

> [!question]- Part 1. Find the required inside pipe diameter $D_i$ (inches).
> **Hint**
>
> Convert $\dot{m}$ to lb/min, multiply by $v_g$ to get cfm, divide by $V$ to get area in $\text{ft}^2$, then convert $D_i$ from ft to inches.
>
> **Work**
>
> $\dot{m} = 70.00\text{ lb/min}$; $\dot{V} = 175.000\text{ cfm}$; $A = 0.03889\text{ ft}^2$; $D_i = 12\sqrt{\frac{4(0.03889)}{\pi}} = 2.670\text{ in.}$
>
> **Answer:** $D_i = 2.670$ in

### p6. Pipe warm-up condensate load

A steam main of length $L = 220\text{ m}$ and linear mass $w = 26\text{ kg/m}$ ($c_p = 0.6\text{ kJ/(kg}\cdot\text{K)}$) warms from $T_i = 26\ ^\circ\text{C}$ to $T_f = 170\ ^\circ\text{C}$ using saturated steam with $h_{fg} = 2,030.0\text{ kJ/kg}$.

> [!question]- Part 1. Find the mass of steam condensed during warm-up $m_{\text{cond}}$ (kg).
> **Hint**
>
> Compute $m_{\text{pipe}} = wL$, then $Q = m_{\text{pipe}}c_p(T_f - T_i)$, and divide by $h_{fg}$.
>
> **Work**
>
> $m_{\text{pipe}} = (26)(220) = 5,720\text{ kg}$; $Q = (5,720)(0.6)(170 - 26) = 494,208.0\text{ kJ}$; $m_{\text{cond}} = \frac{494,208.0}{2,030.0} = 243.45\text{ kg}$
>
> **Answer:** $m_cond = 243.45$ kg


## Terms

> [!question]- t1. What stays fixed as you increase the schedule number of a pipe at a given Nominal Pipe Size (NPS)?
> The **outside diameter (OD)** stays fixed so standard flanges, fittings, and threading dies fit. Increasing the schedule thickens the wall inward and reduces the inside diameter.

> [!question]- t2. What is black pipe, and why is galvanized steel pipe avoided on high-temperature steam lines?
> **Black pipe** is ungalvanized carbon steel pipe (not cast iron or wrought iron). Galvanized pipe has a zinc coating that can peel at high steam temperatures and foul traps and valve seats.

> [!question]- t3. Compare the service role of a gate valve, a globe valve, and a check valve.
> - **Gate valve:** full-open or full-closed isolation with low pressure drop (not for throttling).
> - **Globe valve:** throttling and flow regulation (higher pressure drop due to S-shaped path).
> - **Check valve:** automatic prevention of reverse flow.

> [!question]- t4. Distinguish a nonreturn steam trap from a return steam trap.
> A **nonreturn trap** discharges condensate to a receiver or atmosphere at a lower pressure than the steam line. A **return trap** uses live steam pressure to return condensate back into a pressurized boiler.

> [!question]- t5. What is the role of a boiler stop-check (non-return) valve versus a blow-off valve?
> A **stop-check (non-return) valve** isolates a boiler automatically if its pressure drops below header pressure in a multi-boiler plant. A **blow-off valve** at the lowest water-space point drains sediment and mud under full boiler pressure.

> [!question]- t6. What pressure separates standard-class from medium-pressure cast-iron flanges, fittings, and valves?
> $862\text{ kPa}$ ($125\text{ psi}$). Standard-class cast iron is rated up to $862\text{ kPa}$, while medium-pressure cast iron covers $862$ to $1207\text{ kPa}$ ($125$ to $175\text{ psi}$).


## Theory check

> [!question]- c1. Why do you divide $t_m$ by $0.875$ (multiply by $8/7$) instead of multiplying $t_m$ by $1.125$ for a $-12.5\%$ mill tolerance?
> The mill guarantees that the actual wall is at least $87.5\%$ of the nominal wall ($t_{\text{actual}} \ge 0.875\,t$). Requiring $0.875\,t \ge t_m$ gives $t \ge t_m / 0.875 = \frac{8}{7}t_m \approx 1.1429\,t_m$. Multiplying by $1.125$ under-sizes the nominal wall.

> [!question]- c2. Why does $D$ in the ASME wall-thickness equation represent the outside diameter rather than the inside diameter?
> For a given NPS, the outside diameter $D$ is fixed before the schedule is chosen, whereas the inside diameter depends on the unknown wall thickness. Using $D$ keeps the design equation explicit and slightly conservative.

> [!question]- c3. Why does a low-pressure threaded steel pipe end up near Schedule 40 even though hoop stress alone requires less than $1\text{ mm}$ of steel?
> Cutting standard pipe threads removes metal from the wall, requiring a large thread allowance $C$ (roughly $1.5$ to $2.5\text{ mm}$) that dominates $t_m$ at low pressures.

> [!question]- c4. Why must warm-up condensate be drained continuously through traps before opening a main steam header?
> Cold pipe metal condenses steam rapidly during start-up; if condensate pools in the line, high-velocity steam ($25$ to $50\text{ m/s}$) picks up slugs of water and slams them into elbows and valves (water hammer).
