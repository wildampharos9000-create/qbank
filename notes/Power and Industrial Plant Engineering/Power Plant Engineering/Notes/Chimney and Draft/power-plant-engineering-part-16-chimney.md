---
title: "Problems in Power Plant Engineering, Part 16: Chimney"
source: "Power Plant Engineering Reviewer by Capote & Mandawe"
page: "unnumbered title page (Part 16 opener), then 598-606"
tags: [power-plant-engineering, chimney, draft, past-me-board-problems]
area: Power and Industrial Plant Engineering
subject: Power Plant Engineering
semester: 4th Year - 1st Semester
type: note
---

## Part 16: Chimney

*Running header on title page: PROBLEMS In POWER PLANT ENGINEERING*

### Problem 1

**PAST ME BOARD PROBLEM**

A steam boiler plant consumes $9000\,\mathrm{kg}$ of coal per hour and produces $20\,\mathrm{kg}$ of dry flue gases per $\mathrm{kg}$ of coal fired. Outside air temperature is $32^\circ\mathrm{C}$, average temperature of the flue gas entering the chimney is $343^\circ\mathrm{C}$ and the average temperature of the dry flue gas in the chimney is $260^\circ\mathrm{C}$. The gage fluid density is $994.78\,\mathrm{kg}$ per $\mathrm{m^3}$ and the theoretical draft of $2.286\,\mathrm{cm}$ of $\mathrm{H_2O}$ at the chimney base is needed when the barometric pressure is $760\,\mathrm{mm\ Hg}$ Determine the height of the chimney in meters.

- A. 30
- B. 40
- C. 50
- D. 60

**Solutions**

![[power-plant-engineering-part-16-chimney-fig-01.png]]
*Figure 1 — Furnace and chimney schematic for Problem 1 (no printed caption in the source).*

> [!figure] Figure 1 contents
> Furnace box at left, labeled "FURNACE", with a starburst/flame drawing inside and the label $m_g$ with small arrows pointing right toward a horizontal duct. A hollow arrow labeled $m_a$ points into the furnace from the left. The duct joins the base of a tall segmented chimney at right, standing on a stepped base. Label "$32^\circ\mathrm{C}$" at the top of the chimney beside the smoke clouds. A callout bubble "$260^\circ\mathrm{C}$" points to the chimney partway up. A vertical dimension line labeled $H$ at the right runs from the ground up to a dotted line at the chimney top. Hatched ground under the furnace and chimney base. Small arrows inside the chimney point upward.
>
> The crop also contains fragments of adjacent equation text at the upper left (the end of the $h_w$ expression and the word "gas:").

$$
H = \dfrac{h_w}{\rho_a - \rho_g}
$$

Solving for the draft head, $h_w$:

$$
\begin{aligned}
h_w &= 0.02286\left[994.78(0.00981)\right] \\
&= 0.2231\,\mathrm{kPa}
\end{aligned}
$$

Solving for densities of air and gas:

$$
\begin{aligned}
\rho_a &= \dfrac{P}{R_a T_a} \\
&= \dfrac{101.325}{(0.287)(32 + 273)} \\
&= 1.1575\,\mathrm{kg/m^3}
\end{aligned}
$$

$$
\begin{aligned}
\rho_g &= \dfrac{P}{R_g T_g} \\
&= \dfrac{101.325}{\left(\dfrac{8.314}{30}\right)(260 + 273)} \\
&= 0.686\,\mathrm{kg/m^3}
\end{aligned}
$$

then;

$$
H = \dfrac{0.2231}{(0.1575 - 0.686)(0.00981)}
$$

> [!warning] Possible error in source
> **As printed:** $(0.1575 - 0.686)$ in the denominator
> **Issue:** the line above gives $\rho_a = 1.1575\,\mathrm{kg/m^3}$, so the leading digit was dropped. With $0.1575$ the denominator would be negative, and the printed $48.23\,\mathrm{m}$ only follows from $1.1575$.
> **Corrected:** $H = \dfrac{0.2231}{(1.1575 - 0.686)(0.00981)} = \dfrac{0.2231}{0.004625} = 48.23\,\mathrm{m}$

thus;

> [!note] Answer
> (C) $H = 48.23\,\mathrm{m}$

> [!tip] Corrected solution
> $$
> \begin{aligned}
> h_w &= 0.02286\left[994.78(0.00981)\right] = 0.2231\,\mathrm{kPa} \\
> \rho_a &= \dfrac{101.325}{(0.287)(305)} = 1.1575\,\mathrm{kg/m^3} \\
> \rho_g &= \dfrac{101.325}{(8.314/30)(533)} = 0.686\,\mathrm{kg/m^3} \\
> H &= \dfrac{0.2231}{(1.1575 - 0.686)(0.00981)} = 48.23\,\mathrm{m}
> \end{aligned}
> $$
>
> Final answer unchanged: (C) $H = 48.23\,\mathrm{m}$ (closest choice, 50).

---

*[p. 598, Chapter 16 – Chimney]*

### Problem 2

**PAST ME BOARD PROBLEM**

If the actual draft required for a furnace is $6.239\,\mathrm{cm}$ of water the frictional losses in the stack are 15% of theoretical draft, calculate the required stack height in meters. Assume that the flue gas have an average temperature of $149^\circ\mathrm{C}$ and molecular weight of 30. Assume air temperature of $21^\circ\mathrm{C}$.

- A. 215
- B. 230
- C. 220
- D. 210

**Solutions**

![[power-plant-engineering-part-16-chimney-fig-02.png]]
*Figure 2 — Furnace and chimney schematic for Problem 2 (no printed caption in the source).*

> [!figure] Figure 2 contents
> Furnace box at left, labeled "FURNACE" (brick-pattern fill, starburst/flame at lower left), with the label $m_g$ and small arrows pointing right toward a horizontal duct that joins the base of a tall segmented chimney. No $m_a$ arrow is drawn. Label "$t_{==[?: a or o]==} = 21^\circ\mathrm{C}$" at the upper left of the chimney. A callout bubble "$149^\circ\mathrm{C}$" points to the chimney partway up. Smoke clouds at the chimney top. A vertical dimension line labeled $H$ at the right runs from the ground up to a dotted line at the chimney top. Hatched ground under the furnace and chimney base.

$$
H = \dfrac{h_w}{\rho_a - \rho_g}
$$

Solving for total draft, $h_w$:

$$
\begin{aligned}
h_w &= 6.239 + 0.15h_w \\
h_w &= 7.34\,\mathrm{cm\ of\ water} \\
&= 0.0734(9.81) \\
&= 0.72\,\mathrm{kPa}
\end{aligned}
$$

Solving for densities of air and gas:

$$
\begin{aligned}
\rho_a &= \dfrac{P}{R_a T_a} \\
&= \dfrac{101.325}{(0.287)(21 + 273)} \\
&= 1.20\,\mathrm{kg/m^3}
\end{aligned}
$$

$$
\begin{aligned}
\rho_g &= \dfrac{P}{R_g T_g} \\
&= \dfrac{101.325}{\left(\dfrac{8.314}{30}\right)(149 + 273)} \\
&= 0.866\,\mathrm{kg/m^3}
\end{aligned}
$$

then;

$$
H = \dfrac{0.72}{(1.20 - 0.866)(0.00981)}
$$

thus;

> [!note] Answer
> (C) $H = 219.74\,\mathrm{m}$

> [!success] Checked, no error found
> $h_w = \dfrac{6.239}{0.85} = 7.34\,\mathrm{cm}$, $\rho_a = 1.2008$, $\rho_g = 0.8664$, and $H = \dfrac{0.72}{(1.20 - 0.866)(0.00981)} = 219.74\,\mathrm{m}$. Matches the printed answer (C).

---

*[p. 599, Power Plant Engineering Reviewer by Capote & Mandawe]*

### Problem 3

**PAST ME BOARD PROBLEM**

A steam generator with economizer and air heater has an over-all draft loss of $21.78\,\mathrm{cm}$ of water. If the stack gases are at $177^\circ\mathrm{C}$ and if the atmosphere is at $101.3\,\mathrm{kPa}$ and $26^\circ\mathrm{C}$. What is the theoretical height of the stack in meter is needed when no draft fans are used? Assume that the gas constant for the flue gases is the same as that for air.

- A. 565
- B. 535
- C. 545
- D. 550

**Solutions**

$$
H = \dfrac{h_w}{\rho_a - \rho_g}
$$

Solving for total draft, $h_w$:

$$
\begin{aligned}
h_w &= \text{height} \times \text{density} \\
&= 0.2178\,(1000) \\
&= 217.80\,\mathrm{kg/cm^2}
\end{aligned}
$$

> [!warning] Possible error in source
> **As printed:** $h_w = 217.80\,\mathrm{kg/cm^2}$
> **Issue:** $0.2178\,\mathrm{m} \times 1000\,\mathrm{kg/m^3}$ gives $\mathrm{kg/m^2}$, not $\mathrm{kg/cm^2}$. The later division by a density in $\mathrm{kg/m^3}$ also only yields metres if $h_w$ is in $\mathrm{kg/m^2}$.
> **Corrected:** $h_w = 0.2178(1000) = 217.80\,\mathrm{kg/m^2}$

Solving for densities of air and gas

$$
\begin{aligned}
\rho_a &= \dfrac{P}{R_a T_a} \\
&= \dfrac{101.325}{(0.287)(26 + 273)} \\
&= 1.18\,\mathrm{kg/m^3}
\end{aligned}
$$

$$
\begin{aligned}
\rho_a &= \dfrac{P}{R_g T_g} \\
&= \dfrac{101.325}{0.287(177 + 273)} \\
&= 0.784\,\mathrm{kg/m^3}
\end{aligned}
$$

> [!warning] Possible error in source
> **As printed:** $\rho_a = \dfrac{P}{R_g T_g}$ (second density line)
> **Issue:** this line uses $R_g$ and $T_g = 177^\circ\mathrm{C}$, so it is the flue gas density. The first line already defines $\rho_a$, and the next step subtracts $0.784$ as $\rho_g$.
> **Corrected:** $\rho_g = \dfrac{101.325}{0.287(177 + 273)} = 0.784\,\mathrm{kg/m^3}$

then;

$$
H = \dfrac{217.8}{(1.18 - 0.784)}
$$

thus;

> [!note] Answer
> (D) $H = 550\,\mathrm{m}$

> [!tip] Corrected solution
> $$
> \begin{aligned}
> h_w &= 0.2178(1000) = 217.80\,\mathrm{kg/m^2} \\
> \rho_a &= \dfrac{101.325}{0.287(26 + 273)} = 1.18\,\mathrm{kg/m^3} \\
> \rho_g &= \dfrac{101.325}{0.287(177 + 273)} = 0.784\,\mathrm{kg/m^3} \\
> H &= \dfrac{217.8}{1.18 - 0.784} = 550\,\mathrm{m}
> \end{aligned}
> $$
>
> Final answer unchanged: (D) $H = 550\,\mathrm{m}$. Only the unit and the symbol were wrong.

---

### Problem 4

**PAST ME BOARD PROBLEM**

A coal fired steam boiler uses $3000\,\mathrm{kg}$ of coal per hour. Air required for combustion is $15.5\,\mathrm{kg}$ per $\mathrm{kg}$ coal at barometric pressure of $98.2\,\mathrm{kPa}$. The flue gas has a temperature of $285^\circ\mathrm{C}$ and an average molecular weight of 30. Assuming an ash loss of 11% and allowable gas velocity of $7.5\,\mathrm{m/s}$, find the diameter of the chimney.

- A. $1.91\,\mathrm{m}$
- B. $1.82\,\mathrm{m}$
- C. $2.62\,\mathrm{m}$
- D. $2.93\,\mathrm{m}$

*[p. 600, Chapter 16 – Chimney]*

**Solutions**

$$
Q = A V_{\text{actual}}
$$

Solving for Q:

The gas constant R:

$$
\begin{aligned}
R &= \dfrac{8.314}{30} \\
&= 0.277
\end{aligned}
$$

Amount of air required:

$$
\begin{aligned}
&= 15.5\,(3000) \\
&= 46{,}500\,\mathrm{kg/hr}
\end{aligned}
$$

By mass balance:

$$
\begin{aligned}
m_a + m_f &= m_{\text{ash}} + m_g \\
46{,}500 + 3000 &= 0.11(3000) + m_g \\
m_g &= 49{,}170\,\mathrm{kg/hr}
\end{aligned}
$$

from.

$$
\begin{aligned}
PV &= mRT \\
98.2V_g &= \left(\dfrac{49{,}170}{3600}\right)(0.277)(285 + 273) \\
V_g = Q &= 21.498\,\mathrm{m^3/s}
\end{aligned}
$$

then; subtituting:

$$
21.498 = \dfrac{\pi D^2}{4}(7.5)
$$

thus;

> [!note] Answer
> (A) $D = 1.91\,\mathrm{m}$

> [!success] Checked, no error found
> $m_g = 46{,}500 + 3000 - 330 = 49{,}170\,\mathrm{kg/hr}$, $Q = \dfrac{(49{,}170/3600)(0.277)(558)}{98.2} = 21.498\,\mathrm{m^3/s}$, $D = \sqrt{\dfrac{4(21.498)}{\pi(7.5)}} = 1.910\,\mathrm{m}$. Matches the printed answer (A).

---

### Problem 5

**PAST ME BOARD PROBLEM**

The over-all draft loss of steam generating unit is $400\,\mathrm{mm}$ water. Air enters at $101.325\,\mathrm{kPa}$, $26^\circ\mathrm{C}$ and the average flue gas temperature is found to be $250^\circ\mathrm{C}$. if no draft fans are to be installed, what is the height of the chimney ? Assume $R_g = 0.277\,\mathrm{kJ/kg}\text{-}\mathrm{K}$.

- A. $831.60\,\mathrm{m}$
- B. $722.58\,\mathrm{m}$
- C. $926.65\,\mathrm{m}$
- D. $599.11\,\mathrm{m}$

**Solutions**

$$
H = \dfrac{h_w}{\rho_a - \rho_g}
$$

Solving for total draft, $h_w$:

$$
\begin{aligned}
h_w &= 0.4\,(1000) \\
&= 400\,\mathrm{kg/cm^2}
\end{aligned}
$$

> [!warning] Possible error in source
> **As printed:** $h_w = 400\,\mathrm{kg/cm^2}$
> **Issue:** $0.4\,\mathrm{m} \times 1000\,\mathrm{kg/m^3} = 400\,\mathrm{kg/m^2}$. Same unit slip as Problem 3.
> **Corrected:** $h_w = 0.4(1000) = 400\,\mathrm{kg/m^2}$

*[p. 601, Power Plant Engineering Reviewer by Capote & Mandawe]*

Solving for densities of air and gas

$$
\begin{aligned}
\rho_a &= \dfrac{P}{R_a T_a} \\
&= \dfrac{101.325}{(0.287)(26 + 273)} \\
&= 1.18\,\mathrm{kg/m^3}
\end{aligned}
$$

$$
\begin{aligned}
\rho_a &= \dfrac{P}{R_a T_g} \\
&= \dfrac{101.325}{0.277(250 + 273)} \\
&= 0.699\,\mathrm{kg/m^3}
\end{aligned}
$$

> [!warning] Possible error in source
> **As printed:** $\rho_a = \dfrac{P}{R_a T_g}$ (second density line)
> **Issue:** the line is the flue gas density, so the left side should be $\rho_g$ and the gas constant should be $R_g$. The numbers used ($0.277$, $250 + 273$) are already those of the gas, and the next step treats $0.699$ as $\rho_g$.
> **Corrected:** $\rho_g = \dfrac{P}{R_g T_g} = \dfrac{101.325}{0.277(250 + 273)} = 0.699\,\mathrm{kg/m^3}$

then;

$$
H = \dfrac{400}{(1.18 - 0.699)}
$$

thus;

> [!note] Answer
> (A) $H = 831.60\,\mathrm{m}$

> [!tip] Corrected solution
> $$
> \begin{aligned}
> h_w &= 0.4(1000) = 400\,\mathrm{kg/m^2} \\
> \rho_a &= \dfrac{101.325}{0.287(26 + 273)} = 1.18\,\mathrm{kg/m^3} \\
> \rho_g &= \dfrac{101.325}{0.277(250 + 273)} = 0.699\,\mathrm{kg/m^3} \\
> H &= \dfrac{400}{1.18 - 0.699} = 831.60\,\mathrm{m}
> \end{aligned}
> $$
>
> Final answer unchanged: (A) $H = 831.60\,\mathrm{m}$.

---

### Problem 6

**PAST ME BOARD PROBLEM**

What is the height of the chimney if the driving pressure is $0.30\,\mathrm{kPa}$ and the gas and air densities are $1\,\mathrm{kg/m^3}$ and $1.5\,\mathrm{kg/m^3}$ respectively?

- A. $50.82\,\mathrm{m}$
- B. $71.16\,\mathrm{m}$
- C. $61.16\,\mathrm{m}$
- D. $80.22\,\mathrm{m}$

**Solutions**

$$
\begin{aligned}
H &= \dfrac{h_w}{\rho_a - \rho_g} \\
&= \dfrac{0.30}{(1.5 - 1)(0.00981)}
\end{aligned}
$$

thus;

> [!note] Answer
> (C) $H = 61.16\,\mathrm{m}$

> [!success] Checked, no error found
> $H = \dfrac{0.30}{(0.5)(0.00981)} = \dfrac{0.30}{0.004905} = 61.16\,\mathrm{m}$. Matches the printed answer (C).

---

### Problem 7

**PAST ME BOARD PROBLEM**

If the air required for combustion is $20\,\mathrm{kg}$ per $\mathrm{kg}$ of coal and the boiler uses $3000\,\mathrm{kg}$ of coal per hr, determine the mass of gas entering the chimney. Assume an ash loss of 15%.

- A. $40{,}644\,\mathrm{kg/hr}$
- B. $70{,}200\,\mathrm{kg/hr}$
- C. $62{,}550\,\mathrm{kg/hr}$
- D. $50{,}500\,\mathrm{kg/hr}$

*[p. 602, Chapter 16 – Chimney]*

**Solutions**

$$
m_g + m_{\text{ash}} = m_a + m_f
$$

where:

$$
\dfrac{m_a}{m_f} = 20
$$

$$
\begin{aligned}
m_a &= 20\,m_f \\
m_g + 0.15\,m_f &= 20m_f + m_f \\
m_g &= 20.85\,m_f \\
m_g &= 20.85(3000)
\end{aligned}
$$

thus;

> [!note] Answer
> (D) $m_g = 62{,}550\,\mathrm{kg/hr}$

> [!warning] Possible error in source
> **As printed:** answer marked (D) $m_g = 62{,}550\,\mathrm{kg/hr}$
> **Issue:** the computed value $20.85(3000) = 62{,}550\,\mathrm{kg/hr}$ is correct, but in the printed choice list $62{,}550\,\mathrm{kg/hr}$ is choice C. Choice D is $50{,}500\,\mathrm{kg/hr}$.
> **Corrected:** (C) $m_g = 20.85(3000) = 62{,}550\,\mathrm{kg/hr}$

> [!tip] Corrected solution
> $$
> \begin{aligned}
> m_g &= m_a + m_f - m_{\text{ash}} = 20m_f + m_f - 0.15m_f = 20.85\,m_f \\
> &= 20.85(3000) = 62{,}550\,\mathrm{kg/hr}
> \end{aligned}
> $$
>
> Correct choice: (C).

---

### Problem 8

**PAST ME BOARD PROBLEM**

A $15\,\mathrm{kg}$ gas enters a chimney at $10\,\mathrm{m/s}$. If the temperature and pressure of a gas are $26^\circ\mathrm{C}$ and $100\,\mathrm{kPa}$ respectively, what is the diameter of the chimney. Use $R = 0.287\,\mathrm{kJ/kg}\text{-}\mathrm{K}$.

- A. $1.57\,\mathrm{m}$
- B. $2.65\,\mathrm{m}$
- C. $2.22\,\mathrm{m}$
- D. $1.28\,\mathrm{m}$

> [!question] Suspected error
> **As printed:** "A $15\,\mathrm{kg}$ gas enters a chimney" (a mass, no time basis)
> **Issue:** a diameter from $Q = AV$ needs a mass flow rate. The solution treats the $15$ as $15\,\mathrm{kg/s}$, which is what gives $Q$ in $\mathrm{m^3/s}$. The problem statement likely omitted "/s". I can't confirm this from the page, so I'm not editing the problem text.

**Solutions**

$$
Q = A V_{\text{actual}}
$$

Solving for Q:

$$
\begin{aligned}
Q = V_g &= \dfrac{m_g R_g T_g}{P_g} \\
&= \dfrac{15(0.287)(26 + 270)}{100} \\
&= 12.87\,\mathrm{m^3/s}
\end{aligned}
$$

> [!warning] Possible error in source
> **As printed:** $(26 + 270)$
> **Issue:** the Kelvin conversion elsewhere in this chapter is $+273$. With $296$ the result is $12.74\,\mathrm{m^3/s}$, so the printed $12.87\,\mathrm{m^3/s}$ only follows from $26 + 273 = 299$. The printed result and answer are consistent with $273$.
> **Corrected:** $Q = \dfrac{15(0.287)(26 + 273)}{100} = 12.87\,\mathrm{m^3/s}$

then; Substituting:

$$
12.87 = \dfrac{\pi D^2}{4}(10)
$$

thus;

> [!note] Answer
> (D) $D = 1.28\,\mathrm{m}$

> [!tip] Corrected solution
> $$
> \begin{aligned}
> Q &= \dfrac{m_g R_g T_g}{P_g} = \dfrac{15(0.287)(26 + 273)}{100} = 12.87\,\mathrm{m^3/s} \\
> D &= \sqrt{\dfrac{4Q}{\pi V}} = \sqrt{\dfrac{4(12.87)}{\pi(10)}} = 1.28\,\mathrm{m}
> \end{aligned}
> $$
>
> Final answer unchanged: (D) $D = 1.28\,\mathrm{m}$ (taking $m_g = 15\,\mathrm{kg/s}$).

---

### Problem 9

**PAST ME BOARD PROBLEM**

A $39.5\,\mathrm{m}$ high chimney of radial brick masonry is described by the following top and bottom dimensions. $D_2 = 1.9\,\mathrm{m}$, $d_2 = 1.5\,\mathrm{m}$, $D_1 = 3.2\,\mathrm{m}$, $d_1 = 2.3\,\mathrm{m}$. Determine the moment due to wind load.

- A. $172{,}051\,\mathrm{kg}\text{-}\mathrm{m}$
- B. $160{,}388\,\mathrm{kg}\text{-}\mathrm{m}$
- C. $150{,}160\,\mathrm{kg}\text{-}\mathrm{m}$
- D. $182{,}030\,\mathrm{kg}\text{-}\mathrm{m}$

*[p. 603, Power Plant Engineering Reviewer by Capote & Mandawe]*

**Solutions**

$$
\begin{aligned}
M = P_w h &= \dfrac{100H^2}{3}\left(2R_2 + R_1\right) \\
&= \dfrac{100(39.5)^2}{3}\left[2(0.95) + 1.6\right]
\end{aligned}
$$

> [!question] Suspected error
> **As printed:** $M = \dfrac{100H^2}{3}\left(2R_2 + R_1\right)$
> **Issue:** the formula, the constant $100$ (presumably a wind pressure in $\mathrm{kg/m^2}$), and the $1/3$ geometry factor are not given in the problem or on this page, so I can't verify them. The inner diameters $d_2$ and $d_1$ are given but not used. The arithmetic itself checks: $\dfrac{100(39.5)^2}{3}(3.5) = 182{,}029\,\mathrm{kg}\text{-}\mathrm{m}$, which the source rounds to $182{,}030$.
> **To check:** the chapter's chimney wind-load formula and stated wind pressure. I am not supplying a corrected formula.

thus;

> [!note] Answer
> (D) $M = 182{,}030\,\mathrm{kg}\text{-}\mathrm{m}$

---

### Problem 10

**PAST ME BOARD PROBLEM**

In a steam power plant, $5\,\mathrm{kg}$ of coal is consumed per second and it was later found that $25\,\mathrm{kg}$ of dry flue gas is produced per $\mathrm{kg}$ of coal fired. Air enters at $25^\circ\mathrm{C}$. The average temperature of the flue gas entering the chimney is $350^\circ\mathrm{C}$ and the average temperature of the flue gas inside the chimney is $250^\circ\mathrm{C}$. A theoretical draft of $5\,\mathrm{cm}$ of water at the base of the chimney is needed. The gage fluid specific volume is $0.0025\,\mathrm{m^3/kg}$. If the molecular weight of the gas is 30, calculate the height of the chimney.

- A. $41.15\,\mathrm{m}$
- B. $36.27\,\mathrm{m}$
- C. $52.86\,\mathrm{m}$
- D. $55.42\,\mathrm{m}$

**Solutions**

$$
H = \dfrac{h_w}{\rho_a - \rho_g}
$$

Solving for $h_w$:

$$
\begin{aligned}
h_w &= 0.05\left(\dfrac{1}{0.0025}\right) \\
&= 20\,\mathrm{kg/m^2}
\end{aligned}
$$

Solving for $d_a$ and $d_g$:

$$
\begin{aligned}
\rho_a &= \dfrac{101.325}{0.287(25 + 273)} \\
&= 1.185\,\mathrm{kg/m^3}
\end{aligned}
$$

$$
\begin{aligned}
\rho_g &= \dfrac{101.325}{\left(\dfrac{8.3143}{30}\right)(250 + 273)} \\
&= 0.699\,\mathrm{kg/m^3}
\end{aligned}
$$

then;

$$
H = \dfrac{20}{(1.185 - 0.699)}
$$

thus;

> [!note] Answer
> (A) $H = 41.15\,\mathrm{m}$

> [!success] Checked, no error found
> $h_w = 0.05/0.0025 = 20\,\mathrm{kg/m^2}$, $\rho_a = 1.1847$, $\rho_g = 0.6991$, $H = \dfrac{20}{1.185 - 0.699} = 41.15\,\mathrm{m}$. Matches the printed answer (A). The heading "$d_a$ and $d_g$" is a notation difference from $\rho_a$ and $\rho_g$, not a content error.

---

*[p. 604, Chapter 16 – Chimney]*

### Problem 11

**PAST ME BOARD PROBLEM**

A power plant is situated at an altitude having an ambient air at $96.53\,\mathrm{kPa}$ and $23.88^\circ\mathrm{C}$. Flue gases at a rate of $5\,\mathrm{kg/s}$ enter the stack at $200^\circ\mathrm{C}$ and leaves at $160^\circ\mathrm{C}$. The flow gases gravimetric analysis are 18% $\mathrm{CO_2}$, 7% $\mathrm{O_2}$, and 75% $\mathrm{N_2}$. Calculate the diameter of the stack in meters for a driving pressure of $0.20\,\mathrm{kPa}$. Note: The actual velocity is 40% of the theoretical velocity.

- A. $0.75\,\mathrm{m}$
- B. $0.85\,\mathrm{m}$
- C. 0.95
- D. 1.15

**Solutions**

The molecular weight and gas constant of flue gas:

| Gas | % | Fraction | Value |
| --- | --- | --- | --- |
| $\mathrm{CO_2}$ | 18% | $\dfrac{0.18}{44}$ | $= 0.00409$ |
| $\mathrm{O_2}$ | 7% | $\dfrac{0.07}{32}$ | $= 0.00219$ |
| $\mathrm{N_2}$ | 75% | $\dfrac{0.75}{28}$ | $= 0.02678$ |
| Total | | | 0.03306 |

$$
\begin{aligned}
M_g &= \dfrac{1}{0.03306} = 30.25 \\
R_g &= 0.275
\end{aligned}
$$

Average temp of flue gas: $T_g$

$$
T_g = \dfrac{200 + 160}{2} = 180^\circ\mathrm{C}
$$

$$
\begin{aligned}
\rho_g &= \dfrac{P}{R_g T_g} \\
&= \dfrac{96.53}{(0.275)(180 + 273)} = 0.775\,\mathrm{kg/m^3}
\end{aligned}
$$

$$
\begin{aligned}
V_{\text{theoretical}} &= \sqrt{2gh} \\
&= \sqrt{2\left(9.81\,\mathrm{m/s^2}\right)\left[\dfrac{0.20\,\mathrm{kPa}}{0.775\,\mathrm{kg/m^3}\,(0.00981\,\mathrm{kN/kg})}\right]} \\
&= 22.72\,\mathrm{m/s}
\end{aligned}
$$

$$
\begin{aligned}
V_{\text{actual}} &= 0.40\left(22.72\,\mathrm{m/s}\right) \\
&= 9.09\,\mathrm{m/s}
\end{aligned}
$$

*[p. 605, Power Plant Engineering Reviewer by Capote & Mandawe]*

Solving for the volume flow rate:(Q)

$$
\begin{aligned}
Q &= AV \\
\dfrac{5}{0.775} &= \left(\dfrac{\pi}{4}D^2\right)(9.09)
\end{aligned}
$$

==[?: the sign between the two sides may be ≈ (approx.) rather than =]==

thus;

> [!note] Answer
> (C) $D = 0.95\,\mathrm{m}$

> [!success] Checked, no error found
> $\dfrac{0.18}{44} + \dfrac{0.07}{32} + \dfrac{0.75}{28} = 0.033065$, $M_g = 30.24$, $R_g = 0.2749$, $\rho_g = 0.775\,\mathrm{kg/m^3}$, $h = \dfrac{0.20}{0.775(0.00981)} = 26.3\,\mathrm{m}$, $V_{\text{theoretical}} = 22.72\,\mathrm{m/s}$, $V_{\text{actual}} = 9.09\,\mathrm{m/s}$, $Q = \dfrac{5}{0.775} = 6.452\,\mathrm{m^3/s}$, $D = \sqrt{\dfrac{4(6.452)}{\pi(9.09)}} = 0.95\,\mathrm{m}$. Matches the printed answer (C). Small rounding differences in the table ($0.02678$ vs $0.026786$) have no effect on the result.

---

### Problem 12

**PAST ME BOARD PROBLEM**

A steam generator with economizer and air heater has an overall draft loss of $25.78\,\mathrm{cm}$ of water. If the stack gases are at $177^\circ\mathrm{C}$ and if the atmosphere is at $101.3\,\mathrm{Kpa}$ and $26^\circ\mathrm{C}$, compute the theoretical height of stack in meters that is needed when no draft fans are used. Note: assume that the gas constant for the flue gases is the same as that for air.

- A. 641.10
- B. 631.10
- C. 651.10
- D. 671.10

**Solutions**

$\text{Draft} = H(\rho_a - \rho_g) \rightarrow$ from eqn. ❶

where:

$$
\begin{aligned}
\rho_a &= \dfrac{P}{RT} = \dfrac{101.325}{0.287(26 + 273)} \\
&= 1.180\,\mathrm{kg/m^3}
\end{aligned}
$$

$$
\begin{aligned}
\rho_g &= \dfrac{101.3}{0.287(177 + 273)} \\
&= 0.784\,\mathrm{kg/m^3}
\end{aligned}
$$

$$
\begin{aligned}
\text{Draft} &= 0.2578(1000) \\
&= 257.80\,\mathrm{kg/m^2}
\end{aligned}
$$

Subs't. to eqn. ❶:

$$
257.80 = H(1.18 - 0.784)
$$

thus;

> [!note] Answer
> (C) $H = 651.10\,\mathrm{m}$

> [!warning] Possible error in source
> **As printed:** $H = 651.10\,\mathrm{m}$
> **Issue:** dividing the printed values gives $\dfrac{257.80}{1.18 - 0.784} = \dfrac{257.80}{0.396} = 651.01\,\mathrm{m}$, so the printed digits look transposed. (Using unrounded densities gives about $650.3\,\mathrm{m}$. The $\rho_a$ line also uses $101.325$ while the $\rho_g$ line uses $101.3$, with negligible effect.) Choice C ($651.10$) is still the closest choice, so the lettering does not change.
> **Corrected:** $H = \dfrac{257.80}{1.18 - 0.784} = 651.01\,\mathrm{m}$

> [!tip] Corrected solution
> $$
> \begin{aligned}
> \rho_a &= \dfrac{101.325}{0.287(26 + 273)} = 1.180\,\mathrm{kg/m^3} \\
> \rho_g &= \dfrac{101.3}{0.287(177 + 273)} = 0.784\,\mathrm{kg/m^3} \\
> H &= \dfrac{257.80}{1.18 - 0.784} = 651.01\,\mathrm{m}
> \end{aligned}
> $$
>
> Correct choice: (C), the nearest listed value.

---

*[p. 606, Chapter 16 – Chimney]*

### Problem 13

**PAST ME BOARD PROBLEM**

The gas density of chimney is $0.75\,\mathrm{kg/m^3}$ and air density of $1.15\,\mathrm{kg/m^3}$. Calculate the driving pressure if the height of chimney is $63.71\,\mathrm{m}$.

- A. $0.15\,\mathrm{kPa}$
- B. $0.25\,\mathrm{kPa}$
- C. $0.45\,\mathrm{kPa}$
- D. $0.75\,\mathrm{kPa}$

**Solutions**

$$
\begin{aligned}
h_w &= H(\rho_a - \rho_g) \\
&= 63.71\,\mathrm{m}\left[(1.15 - 0.75)\dfrac{\mathrm{kg}}{\mathrm{m^3}}\right](0.00981)\dfrac{\mathrm{kN}}{\mathrm{kg}}
\end{aligned}
$$

thus;

> [!note] Answer
> (B) $h_w = 0.25\,\mathrm{kPa}$

> [!success] Checked, no error found
> $h_w = 63.71(0.40)(0.00981) = 0.25\,\mathrm{kPa}$. Matches the printed answer (B).

---

### Problem 14

**PAST ME BOARD PROBLEM**

The actual velocity of gas entering in a chimney is $8\,\mathrm{m/sec}$. The gas temperature is $25^\circ\mathrm{C}$ with a gas constant of $0.287\,\mathrm{KJ/kg}\text{-}\mathrm{K}$. Determine the gas pressure for a mass of gas that is $50{,}000\,\mathrm{kg/hr}$ and a chimney diameter of $1.39\,\mathrm{m}$.

- A. $90\,\mathrm{kPa}$
- B. $98\,\mathrm{kPa}$
- C. $101\,\mathrm{kPa}$
- D. $95\,\mathrm{kPa}$

**Solutions**

$$
\begin{aligned}
V_g = AV &= \dfrac{\pi}{4}(1.39)^2(8) \\
&= 12.139\,\mathrm{m^3/s}
\end{aligned}
$$

$$
\begin{aligned}
P_g V_g &= m_g R_g T_g \\
P_g(12.139) &= \dfrac{50{,}000}{3600}(0.278)(25 + 273) \\
P_g &= 97.85\,\mathrm{kPa}
\end{aligned}
$$

> [!warning] Possible error in source
> **As printed:** $(0.278)$ as the gas constant
> **Issue:** the problem states $R = 0.287\,\mathrm{kJ/kg}\text{-}\mathrm{K}$, so the digits are transposed. With $0.278$ the result is $94.78\,\mathrm{kPa}$, not the printed $97.85\,\mathrm{kPa}$. The printed result only follows from $0.287$.
> **Corrected:** $P_g = \dfrac{\left(\dfrac{50{,}000}{3600}\right)(0.287)(25 + 273)}{12.139} = 97.85\,\mathrm{kPa}$

thus;

> [!note] Answer
> (B) $P_g \approx 98\,\mathrm{kPa}$

> [!tip] Corrected solution
> $$
> \begin{aligned}
> V_g &= \dfrac{\pi}{4}(1.39)^2(8) = 12.139\,\mathrm{m^3/s} \\
> P_g &= \dfrac{m_g R_g T_g}{V_g} = \dfrac{(50{,}000/3600)(0.287)(25 + 273)}{12.139} = 97.85\,\mathrm{kPa}
> \end{aligned}
> $$
>
> Final answer unchanged: (B) $P_g \approx 98\,\mathrm{kPa}$.

---

## Transcription notes

**`==[?]==` flags raised:** two.
- Figure 2 contents (Problem 2): the subscript in the label $t_a = 21^\circ\mathrm{C}$ may be a or o. Transcribed as $a$.
- Problem 11 (p. 605): the sign between $5/0.775$ and $\left(\frac{\pi}{4}D^2\right)(9.09)$ may be ≈ rather than =. Transcribed as `=`. It has no effect on the result.

**Cut off or partial:**
- The title page (image 1) shows no page number. Labeled "unnumbered", probably p. 597.
- Pages 598 and 602 have slivers of the neighboring page along the right edge (start of Problem 3 and start of Problem 10). Not transcribed, since the full text is on the following pages.
- Grey smudges at the right edge of the p. 599 and p. 601 scans are not content.

**Correction callouts raised (by problem):**

| Problem | Severity | Item |
| --- | --- | --- |
| 1 | Warning | Denominator prints $(0.1575 - 0.686)$, should be $(1.1575 - 0.686)$. Answer $48.23\,\mathrm{m}$ unchanged. |
| 2 | None | Checked, no error. |
| 3 | Warning | $h_w$ unit printed $\mathrm{kg/cm^2}$, should be $\mathrm{kg/m^2}$. |
| 3 | Warning | Second density line labeled $\rho_a$, should be $\rho_g$. |
| 4 | None | Checked, no error. |
| 5 | Warning | $h_w$ unit printed $\mathrm{kg/cm^2}$, should be $\mathrm{kg/m^2}$. |
| 5 | Warning | Second density line labeled $\rho_a = P/(R_a T_g)$, should be $\rho_g = P/(R_g T_g)$. |
| 6 | None | Checked, no error. |
| 7 | Warning | Answer marked (D), but $62{,}550\,\mathrm{kg/hr}$ is choice (C). |
| 8 | Question | "$15\,\mathrm{kg}$ gas" is treated as $15\,\mathrm{kg/s}$ in the solution. |
| 8 | Warning | $26 + 270$ should be $26 + 273$. |
| 9 | Question | Wind-load formula and constant $100$ not stated on the page. Arithmetic checks ($182{,}029$ vs printed $182{,}030$). |
| 10 | None | Checked, no error. |
| 11 | None | Checked, no error. |
| 12 | Warning | $257.80/0.396 = 651.01$, printed $651.10$. Choice (C) still nearest. |
| 13 | None | Checked, no error. |
| 14 | Warning | $R$ printed $0.278$, problem states $0.287$. Printed $97.85\,\mathrm{kPa}$ only follows from $0.287$. |

**Figures:**
- Two figures in the source, both delivered as cropped PNGs: `power-plant-engineering-part-16-chimney-fig-01.png` (Problem 1, p. 597) and `power-plant-engineering-part-16-chimney-fig-02.png` (Problem 2, p. 598). No other page contains a figure.
- Neither figure has a printed caption. The italic caption lines under each embed are descriptive additions, not source text.
- Figure 1: the crop includes fragments of equation text at the upper left ("$0.00981)]$" and "gas:"), because the $m_a$ arrow sits right below the solution text and can't be included without them.
- Figure 2: the $t_a$ label is read as "$t_a = 21^\circ\mathrm{C}$". The subscript is small and could also be read as "$t_o$".
- The chimney-top smoke clouds are part of the drawing in both figures and are included in the crops.

**Other transcription choices:**
- In every flagged problem the printed final answer stays as printed, and the corrected values are additions in callouts. The only cases where the answer itself changes are Problem 7 (letter D to C) and Problem 12 (651.10 to 651.01, same choice).
- The "❋" ornaments between problems are rendered as `---`.
- Stray tick marks near $(260 + 273)$ and $(32 + 273)$ in Problem 1, and a stray dot after "400" in Problem 5, are not transcribed.
- The handwritten-style label above each solution is read as "Solutions".
- Page 605 uses a black circled numeral "❶" for equation 1. Kept as ❶ in prose because it isn't reliable in MathJax.
- The underline above the "Total" row in Problem 11 is not reproduced.
- Source spellings kept: "subtituting" (Problem 4), "Kpa" (Problem 12), "KJ/kg-K" (Problem 14), and "49, 170" typeset as $49{,}170$.
- Problem 11 choices C and D have no unit "m" in the source.
- The A/B/C/D choices, printed in two columns, are listed in order A to D.
- Problems 4 and 5 give $R$ or $R_g$ as $0.277$ without units in the solution (the problem 5 statement gives $\mathrm{kJ/kg}\text{-}\mathrm{K}$). Not flagged.
