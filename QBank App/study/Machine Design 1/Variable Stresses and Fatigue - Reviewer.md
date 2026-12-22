---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Machine Design 1
topic: "Design stress, factor of safety & fatigue"
drill: md1-fatigue
board-subject: MD
tags:
  - machine-design-1
  - reviewer
  - fatigue
---

# Variable Stresses and Fatigue - Reviewer

> [!abstract] What this lesson asks for
> - Classify variable stress cycles and compute $\sigma_m$, $\sigma_v$, and stress ratio $R$.
> - Define fatigue, the S-N curve, and $\sigma_e$, and apply load, surface finish, and size factors.
> - Compute peak stress from $K_t$ tables and convert $K_t$ to $K_f$ via notch sensitivity $q$.
> - Size members or find $F.S.$ under combined steady and variable stress by Gerber, Goodman, or Soderberg.
> - Size shafts under combined fluctuating bending and torque using $\sigma_{ne}$, $\tau_{es}$, and Tresca or Rankine.

Full treatment, derivations, and every worked step: [[Variable Stresses and Fatigue]].

## 1. Terms

- **Variable (fatigue) stress.** Time-varying stress in axles, shafts, connecting rods, springs, and gear teeth.
- **Stress cycles.** Completely reversed: $-\sigma$ to $+\sigma$ ($R = -1$). Fluctuating: same sign throughout. Repeated: $0$ to $\sigma_{\max}$ ($R = 0$). Alternating: unequal opposite signs.
- **Mean ($\sigma_m$) and variable ($\sigma_v$) stress.** Any cycle splits into a steady mean stress plus a completely reversed variable stress ($\sigma_v \equiv \sigma_a$).
- **Fatigue.** Progressive failure under cyclic stress below $\sigma_y$. A crack starts at a surface or internal defect, grows each cycle (smooth beach marks), and snaps abruptly across the remaining coarse section.
- **Endurance limit ($\sigma_e$).** Maximum completely reversed bending stress ($R = -1$) a mirror-polished $7.657\text{ mm}$ specimen survives for $10^7$ cycles. Steels and titanium show a flat S-N knee; aluminium and copper alloys do not and use finite-life fatigue strength (typically at $5 \times 10^8$ cycles).
- **Stress concentration.** Localized stress spike at a fillet, hole, groove, keyway, or scratch. Under static load, ductile metals yield locally and relieve the spike while brittle metals fracture; under cyclic load, notches govern failure in both.
- **Notch sensitivity ($q$).** Fraction of $(K_t - 1)$ active in fatigue ($0 \le q \le 1$). Quenched-and-tempered steels approach $q = 1$; annealed steels and cast iron have lower $q$.
- **Fatigue remedies.** Gradual tapers, generous fillets, undercut relief grooves at bearing shoulders, ground or polished surfaces, corrosion protection, and residual surface compression (shot peening, cold rolling, nitriding, carburizing) because cracks grow only under tension.

![[14.8-01-rotating-beam-reversed-stress.webp|420]]
*Rotating beam: fibres A and B exchange compression and tension every half turn. Khurmi Fig. 6.1, p. 182.*

![[14.8-02-time-stress-diagrams.webp|420]]
*Rotating-beam specimen, reversed stress, S-N curve with endurance limit, repeated stress, and fluctuating stress. Khurmi Fig. 6.2, p. 182.*

> [!tip] Quick fact
> 

> - Tension is positive, compression is negative. Check: $\sigma_m + \sigma_v = \sigma_{\max}$ and $\sigma_m - \sigma_v = \sigma_{\min}$.
> - Khurmi uses $\sigma_v, \sigma_e$; Shigley and Mallare use $\sigma_a, S_e$.

## 2. Formulas

Working units: forces in $\text{N}$, lengths in $\text{mm}$, stresses in $\text{MPa} = \text{N/mm}^2$, moments and torques in $\text{N}\cdot\text{mm}$.

### Stress cycles and endurance limit

$$\sigma_m = \frac{\sigma_{\max} + \sigma_{\min}}{2} \qquad \sigma_v = \frac{\sigma_{\max} - \sigma_{\min}}{2} \qquad R = \frac{\sigma_{\min}}{\sigma_{\max}} \qquad \sigma'_e = \frac{3\sigma_e}{2 - R}$$

$$\sigma'*e = \sigma_e,K*{\text{load}},K_{\text{sur}},K_{\text{sz}},K_r,K_t,K_i \qquad F.S. = \frac{\sigma'_e}{\sigma_d};\text{(reversed)}$$

- **Estimates from $\sigma_u$:** steel $0.5\sigma_u$; cast steel $0.4\sigma_u$; cast iron $0.35\sigma_u$; non-ferrous $0.3\sigma_u$.
- **Load factors:** bending $K_b = 1$; axial $K_a = 0.8$; torsion $K_s = 0.55$ (ductile), $0.8$ (brittle).
- **Size factor $K_{\text{sz}}$:** $1.0$ ($7.657\text{ mm}$); $0.85$ ($\le 50\text{ mm}$); $0.75$ ($> 50\text{ mm}$).
- **Surface factor $K_{\text{sur}}$:** $1.0$ for mirror-polished steel and non-ferrous metals; lower for ground, machined, hot-rolled, and as-forged steel. Unstated factors equal $1$.

![[14.8-03-endurance-limit-vs-uts.webp|420]]
*Endurance limit of steel against $\sigma_u$ for ground, machined, hot-rolled, and as-forged surfaces. Khurmi Fig. 6.4, p. 186.*

### Stress concentration and notch sensitivity

$$K_t = \frac{\sigma_{\max}}{\sigma_{\text{nom}}} \qquad K_t = 1 + \frac{2a}{b};\text{(ellipse; circle }K_t = 3\text{)} \qquad \sigma_{\max} = \sigma\left(1 + 2\sqrt{\frac{a}{r}}\right)$$

$$K_f = 1 + q(K_t - 1) \qquad K_{fs} = 1 + q(K_{ts} - 1)$$

Symbols: $\sigma_{\text{nom}}$ nominal stress on net area, $a$ half-width across load (or notch depth), $b$ half-height along load, $r$ root radius.

![[14.8-04-elliptical-hole-stress.webp|420]]
*Stress at holes in tension: $a/b = 2$ gives $5\sigma$, $a/b = 1/2$ gives $2\sigma$, circular hole gives $3\sigma$. Khurmi Fig. 6.6, p. 188.*

### Combined steady and variable stress

$$\textbf{Gerber:}\quad \frac{1}{F.S.} = \left(\frac{\sigma_m}{\sigma_u}\right)^2 F.S. + \frac{\sigma_v}{\sigma_e}$$

$$\textbf{Goodman:}\quad \frac{1}{F.S.} = \frac{\sigma_m}{\sigma_u} + \frac{\sigma_v K_f}{\sigma'_e} \qquad \text{Two }F.S.\text{:};\frac{\sigma_m}{\sigma_u/(F.S.)_u} + \frac{\sigma_v K_f}{\sigma_e/(F.S.)_e} = 1$$

$$\textbf{Soderberg:}\quad \frac{1}{F.S.} = \frac{\sigma_m}{\sigma_y} + \frac{\sigma_v K_f}{\sigma'_e}$$

- **Brittle parts:** apply $K_t$ to the mean term too ($K_t\sigma_m/\sigma_u$).
- **Torsion:** use $\tau_m, \tau_v, K_{fs}, \tau_e$; Soderberg uses $\tau_y = 0.5\sigma_y$, $\tau_e = 0.55\sigma_e$ (Sec. 6.4); Goodman uses $\tau_u = 0.8\sigma_u$, $\tau_e = 0.8\sigma_e$ (Sec. 6.20).[^1]

![[14.8-07-gerber-goodman-soderberg.webp|420]]
*Failure lines on the $\sigma_m$-$\sigma_v$ plane ($\sigma_e = 250$, $\sigma_y = 350$, $\sigma_u = 500\text{ MPa}$) with Soderberg safe line at $F.S. = 2$. Redrawn after Khurmi Figs. 6.15 to 6.17.*

### Combined variable normal and shear stress

$$\sigma_{ne} = \sigma_m + \sigma_v,\frac{\sigma_y K_f}{\sigma'*e} \qquad \tau*{es} = \tau_m + \tau_v,\frac{\tau_y K_{fs}}{\tau'_e}$$

$$\textbf{Ductile (Tresca):}\quad \frac{1}{2}\sqrt{\sigma_{ne}^2 + 4\tau_{es}^2} = \frac{\tau_y}{F.S.} \qquad \textbf{Brittle (Rankine):}\quad \frac{\sigma_{ne}}{2} + \frac{1}{2}\sqrt{\sigma_{ne}^2 + 4\tau_{es}^2} = \frac{\sigma_y}{F.S.}$$

For combined axial and bending loads at a fillet, sum equivalent normal stresses first: $\sigma_{ne} = \sigma_{neb} + \sigma_{nea}$.

## 3. Worked answers

### 1. Plate with hole and stepped shaft (Khurmi Ex. 6.2)

Given: $W = 12\text{ kN}$; (1) plate $60 \times 10\text{ mm}$, $12\text{ mm}$ hole; (2) shaft $D = 50\text{ mm}$, $d = 25\text{ mm}$, $r = 5\text{ mm}$. Case 1: $A = (60-12)(10) = 480\text{ mm}^2$; $\sigma_{\text{nom}} = 12,000/480 = 25.0\text{ MPa}$ $d/b = 0.20 \implies K_t = 2.50$ (Table 6.1) $\implies \sigma_{\max} = 2.50(25.0\text{ MPa}) = \boxed{62.5\text{ MPa}}$ Case 2: $A = (\pi/4)(25)^2 = 490.9\text{ mm}^2$; $\sigma_{\text{nom}} = 12,000/490.9 = 24.45\text{ MPa}$ $D/d = 2.00$, $r/d = 0.20 \implies K_t = 1.64$ (Table 6.3) $\implies \sigma_{\max} = 1.64(24.45\text{ MPa}) = \boxed{40.1\text{ MPa}}$

### 2. Minimum $\sigma_u$ by three criteria (Khurmi Ex. 6.3)

Given: $+300$ to $-150\text{ MPa}$, $\sigma_y = 0.55\sigma_u$, $\sigma_e = 0.5\sigma_u$, $F.S. = 2$. $\sigma_m = (300 - 150)/2 = 75\text{ MPa}$; $\sigma_v = (300 + 150)/2 = 225\text{ MPa}$ Gerber: $\dfrac{1}{2} = \left(\dfrac{75}{\sigma_u}\right)^2(2) + \dfrac{225}{0.5\sigma_u} \implies \sigma_u^2 - 900\sigma_u - 22,500 = 0 \implies \sigma_u = \boxed{924.3\text{ MPa}}$ Goodman: $\dfrac{1}{2} = \dfrac{75}{\sigma_u} + \dfrac{225}{0.5\sigma_u} = \dfrac{525}{\sigma_u} \implies \sigma_u = \boxed{1050\text{ MPa}}$ Soderberg: $\dfrac{1}{2} = \dfrac{75}{0.55\sigma_u} + \dfrac{225}{0.5\sigma_u} = \dfrac{586.36}{\sigma_u} \implies \sigma_u = \boxed{1172.7\text{ MPa}}$

### 3. Axial bar, Goodman with two $F.S.$ (Khurmi Ex. 6.4)

Given: $W = 200$ to $500\text{ kN}$, $\sigma_u = 900\text{ MPa}$, $\sigma_e = 700\text{ MPa}$, $(F.S.)_u = 3.5$, $(F.S.)_e = 4$, $K_f = 1.65$. $W_m = 350\text{ kN} \implies \sigma_m = 445,634/d^2\text{ MPa}$; $W_v = 150\text{ kN} \implies \sigma_v = 190,986/d^2\text{ MPa}$ $\dfrac{190,986(1.65)}{(700/4)d^2} + \dfrac{445,634}{(900/3.5)d^2} = 1 \implies d^2 = 1800.7 + 1733.0 = 3533.7\text{ mm}^2 \implies d = \boxed{59.4\text{ mm}}$ (use $60\text{ mm}$).[^2]

### 4. Shaft under fluctuating torque, Soderberg (Khurmi Ex. 6.9)

Given: $d = 50\text{ mm}$, $T = -800$ to $+2000\text{ N}\cdot\text{m}$, $\tau_e = 173.25\text{ MPa}$, $\tau_y = 255\text{ MPa}$, $K_{\text{sur}} = 0.87$, $K_{\text{sz}} = 0.85$, $K_{fs} = 1$. $T_m = 600\text{ N}\cdot\text{m} \implies \tau_m = \dfrac{16(600 \times 10^3\text{ N}\cdot\text{mm})}{\pi(50\text{ mm})^3} = 24.45\text{ MPa}$ $T_v = 1400\text{ N}\cdot\text{m} \implies \tau_v = \dfrac{16(1400 \times 10^3\text{ N}\cdot\text{mm})}{\pi(50\text{ mm})^3} = 57.04\text{ MPa}$ $\dfrac{1}{F.S.} = \dfrac{24.45}{255} + \dfrac{57.04}{173.25(0.87)(0.85)} = 0.5411 \implies F.S. = \boxed{1.85}$

### 5. Keyed shaft under fluctuating bending and torque (Khurmi Ex. 6.14)

Given: $\sigma_y = 400$, $\sigma_e = 275$, $\tau_e = 165$, $\tau_y = 200\text{ MPa}$; $M = -150$ to $+400$, $T = -50$ to $+150\text{ N}\cdot\text{m}$; $K_f = 1.6$, $K_{fs} = 1.3$, $K_{\text{sur}} = 0.88$, $K_{\text{sz}} = 0.85$, $F.S. = 1.5$. $M_m = 125$, $M_v = 275\text{ N}\cdot\text{m} \implies \sigma_m = 1.273 \times 10^6/d^3$, $\sigma_v = 2.801 \times 10^6/d^3\text{ MPa}$ $\sigma_{ne} = \left[1.273 + 2.801\cdot\dfrac{400(1.6)}{275(0.88)(0.85)}\right]\dfrac{10^6}{d^3} = \dfrac{9.988 \times 10^6}{d^3}\text{ MPa}$ $T_m = 50$, $T_v = 100\text{ N}\cdot\text{m} \implies \tau_m = 0.2546 \times 10^6/d^3$, $\tau_v = 0.5093 \times 10^6/d^3\text{ MPa}$ $\tau_{es} = \left[0.2546 + 0.5093\cdot\dfrac{200(1.3)}{165(0.88)(0.85)}\right]\dfrac{10^6}{d^3} = \dfrac{1.328 \times 10^6}{d^3}\text{ MPa}$ $\dfrac{200\text{ MPa}}{1.5} = \dfrac{1}{2}\sqrt{(9.988)^2 + 4(1.328)^2}\cdot\dfrac{10^6}{d^3} = \dfrac{5.168 \times 10^6}{d^3}\text{ MPa}$ $d^3 = 38,758\text{ mm}^3 \implies d = \boxed{33.8\text{ mm}}$ (use $35\text{ mm}$).

## 4. Traps

1. **Sign of $\sigma_{\min}$.** $-150$ to $+300\text{ MPa}$ gives $\sigma_m = 75$, $\sigma_v = 225\text{ MPa}$; dropping the minus sign swaps them.
2. **Reversed load.** A reversed load of $180\text{ kN}$ is $\pm 180\text{ kN}$ ($\sigma_m = 0$).
3. **Goodman vs. Soderberg.** Goodman uses $\sigma_u$; Soderberg uses $\sigma_y$. Required size follows Soderberg > Goodman > Gerber.
4. **$K_f$ placement.** Ductile parts apply $K_f$ to $\sigma_v$ only; brittle parts apply $K_t$ to $\sigma_m$ too.
5. **$K_t$ vs. $K_f$.** When $q$ is given, compute $K_f = 1 + q(K_t - 1)$ first ($1 \le K_f \le K_t$).
6. **Net area.** For a plate with a hole, $\sigma_{\text{nom}}$ uses $(b - d)t$, never $bt$.
7. **Shear strength splits.** Khurmi uses $\tau_e = 0.55\sigma_e$ (Sec. 6.4; $0.8\sigma_e$ in Sec. 6.20) and $\tau_y = 0.5\sigma_y$; Faires-based board problems use $0.6\sigma_e$ and $0.6\sigma_y$ (distortion energy uses $0.577\sigma_y$). Follow the problem statement.[^3]
8. **Load and size factor splits.** Khurmi text gives $K_a = 0.8$, Ex. 6.7 uses $0.7$ (Faires/Shigley span $0.7$ to $0.9$). Khurmi's stepped $K_{\text{sz}}$ ($0.85$ up to $50\text{ mm}$, $0.75$ above) differs slightly from Shigley's continuous curve.
9. **Units and moment arm.** Keep $M, T$ in $\text{N}\cdot\text{mm}$ with $d$ in $\text{mm}$; on a stepped cantilever, measure the moment arm to the shoulder fillet, not the wall.
10. **As-forged steel and compressive mean stress.** Above $700\text{ MPa}$, as-forged endurance strength flattens (grind or polish high-strength steels). Drop a negative $\sigma_m/\sigma_y$ term in Soderberg rather than taking credit for compression.

[^1]: Faires (*Design of Machine Elements*) takes $\tau_e \approx 0.6\sigma_e$ and $\tau_y \approx 0.6\sigma_y$, while Khurmi uses $0.55$ and $0.5$ in Sec. 6.4 and Examples 6.9 and 6.13. Answers computed with different conventions differ in the second or third digit.

[^2]: Khurmi prints $1100/d^2 = 1 - 2860/d^2$ and $d = 62.9\text{ mm}$. Recomputing his stated mean and variable stresses with his factors gives $1733.0/d^2 + 1800.7/d^2 = 1$, so $d^2 = 3533.7\text{ mm}^2$ and $d = 59.4\text{ mm}$. *(Khurmi Ch. 6, pp. 202-203)*

[^3]: Faires (*Design of Machine Elements*) takes $\tau_e \approx 0.6\sigma_e$ and $\tau_y \approx 0.6\sigma_y$, while Khurmi uses $0.55$ and $0.5$ in Sec. 6.4 and Examples 6.9 and 6.13. Answers computed with different conventions differ in the second or third digit.
