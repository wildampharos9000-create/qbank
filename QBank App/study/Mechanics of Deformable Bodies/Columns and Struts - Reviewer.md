---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Mechanics of Deformable Bodies
topic: "Columns & combined loading"
drill: def-columns-and-struts
board-subject: MD
tags:
  - mechanics-of-deformable-bodies
  - reviewer
  - columns
  - buckling
---

# Columns and Struts - Reviewer

> [!abstract] What this lesson asks for
> - Classify struts and columns by failure mode (crushing vs. buckling) and determine effective length $L$ or fixity coefficient $C$.
> - Compute Euler crippling load, critical stress, slenderness ratio $L/k$, and valid slenderness limits about the weakest axis.
> - Size short and intermediate columns using Rankine-Gordon and J.B. Johnson straight-line or parabolic formulas.
> - Compute maximum stress and short-column kern eccentricity for eccentric loads using the secant formula.
> - Size piston rods, hollow valve push rods, and I-section connecting rods against buckling.

Full treatment, derivations, and worked steps: [[Columns and Struts]].

## 1. Terms

- **Strut and column:** A strut is any member under axial compression in any orientation (piston rods, valve push rods, connecting rods, jack screws). A vertical strut is a column, pillar, or stanchion.
- **Crushing failure:** Short, stocky members ($l/d < 8$, or $L/k < 32$ in board MCQs) fail when direct compressive stress $W/A$ reaches the crushing stress $\sigma_c$.
- **Buckling (elastic instability):** Long, slender members ($l/d > 30$) deflect laterally at a crippling load $W_{cr}$ below the crushing load. Buckling occurs about the axis of least moment of inertia $I_{\min}$ (least radius of gyration $k_{\min}$), unless end restraints differ by plane.
- **Effective length ($L$) and end-fixity coefficient ($C$):** Length of an equivalent hinged-hinged column with the same buckling load as the actual length $l$; related to board/Faires factor $K$ by $L = Kl = l/\sqrt{C}$.
- **Slenderness ratio ($L/k$):** Ratio of effective length $L$ to least radius of gyration $k = \sqrt{I_{\min}/A}$.
- **Rankine-Gordon formula:** Interaction formula combining crushing and Euler buckling; applies to both short and long columns.
- **J.B. Johnson formulas:** Empirical short/intermediate column rules: straight-line for cast-iron columns, parabolic for short ductile steel columns.
- **Eccentricity ratio ($ey_c/k^2$) and kern limit:** Bending-amplification ratio in the secant formula, where $e$ is eccentricity and $y_c$ (or $c$) is distance to the extreme compression fiber. The kern limit $e_{\max}$ is the largest eccentricity with zero tensile stress on the section.

>
> [!tip] Quick fact Board MCQs: $L/k < 32$ is a short column; Rankine-Gordon covers both short and long columns; straight-line applies to cast iron; hollow sections are preferred for eccentric struts because material sits farther from the neutral axis for a larger $k$.

## 2. Formulas

Consistent SI units: $W, W_{cr}$ in $\text{N}$; $l, L, k, d, D, e, y_c$ in $\text{mm}$; $A$ in $\text{mm}^2$; $I$ in $\text{mm}^4$; $E, \sigma_c, \sigma_y, \sigma_{cr}$ in $\text{MPa}$ ($\text{N/mm}^2$); design factor $N$ ($\text{F.S.}$) dimensionless.

### End conditions and effective length

![[13.1-01-end-conditions.png|420]]
*Fig. 16.1. Standard column end conditions: both hinged, both fixed, fixed-hinged, fixed-free. Khurmi Ch. 16, p. 601.*

| End condition | Fixity $C$ | Effective length $L$ | Board / Faires $K$ ($L_e=Kl$) |
| :---- | :---- | :---- | :---- |
| Both ends hinged (pinned) | $1$ | $l$ | $1.0$ |
| Both ends fixed (clamped) | $4$ | $l/2$ | $0.5$ |
| One end fixed, one hinged | $2$ | $l/\sqrt{2}\approx0.707l$ | $0.7$ (code rec. $0.8$) |
| One end fixed, one free | $0.25$ | $2l$ | $2.0$ |

### Euler crippling load and slenderness limit

$$W_{cr}=\frac{C\pi^2EI}{l^2}=\frac{\pi^2EI}{L^2}=\frac{\pi^2EA}{(L/k)^2}, \qquad \sigma_{cr}=\frac{\pi^2E}{(L/k)^2}, \qquad W_{\text{safe}}=\frac{W_{cr}}{N}$$

- Radius of gyration: $k=\sqrt{I_{\min}/A}$; solid circle $k=d/4$; hollow circle $k=\frac{1}{4}\sqrt{D^2+d^2}$.
- Khurmi mild-steel limit ($\sigma_c=330\text{ MPa}$, $E=210\text{ GPa}$): Euler valid for $L/k \ge 80$.
- Board/Faires transition: $(L/k)_{\text{trans}}=\sqrt{2\pi^2E/\sigma_y}$. Use Euler when $L/k > (L/k)_{\text{trans}}$.

### Rankine-Gordon and J.B. Johnson formulas

$$W_{cr}=\frac{\sigma_c A}{1+a(L/k)^2}, \qquad a=\frac{\sigma_c}{\pi^2E}$$

| Material | $\sigma_c$ (MPa) | Rankine constant $a$ |
| :---- | :---- | :---- |
| Wrought iron | 250 | $1/9000$ |
| Cast iron | 550 | $1/1600$ |
| Mild steel | 320 | $1/7500$ |
| Timber | 50 | $1/750$ |

- Johnson straight-line (cast iron): $W_{cr}=A\sigma_y\left[1-\frac{2}{3\pi}\sqrt{\frac{\sigma_y}{3CE}}\left(\frac{L}{k}\right)\right]$
- Johnson parabolic (ductile steel, $L/k < \sqrt{2\pi^2E/\sigma_y}$):

$$W_{cr}=A\sigma_y\left[1-\frac{\sigma_y(L/k)^2}{4\pi^2E}\right]$$

![[13.1-02-johnson-euler-curves.png|420]]
*Fig. 16.4. Safe stress $W_{cr}/A$ vs. $L/k$ for mild steel ($\sigma_y=210\text{ MPa}$, hinged): Johnson parabolic tangent at $L/k=140$, straight line at $L/k=180$. Khurmi Ch. 16, p. 608.*

### Eccentric loading and secant formula

![[13.1-03-eccentric-column.png|420]]
*Fig. 16.5. Hinged long column under eccentric load $W$ at eccentricity $e$. Khurmi Ch. 16, p. 608.*

$$M_{\max}=We\sec\left(\frac{L}{2}\sqrt{\frac{W}{EI}}\right), \qquad \sigma_{\max}=\frac{W}{A}\left[1+\frac{ey_c}{k^2}\sec\left(\frac{L}{2k}\sqrt{\frac{W}{EA}}\right)\right]$$

- The angle inside $\sec(\cdot)$ is in **radians**.
- Short-column limit ($L\to0$): $\sigma_{\max}=\frac{W}{A}+\frac{Wey_c}{I}$.
- Hollow circular short-column kern limit: $e_{\max}=\frac{D^2+d^2}{8D}$.

### Machine-member columns

- **Piston rod:** Short ($l/k<40$): $d=D\sqrt{p/\sigma_t}$. Long: fixed ends ($L=l/2$), $W=\frac{\pi}{4}D^2p$, $W_{cr}=W\times\text{F.S.}$
- **Valve push rod:** Spherical seats give hinged ends ($L=l$), Euler applies; hollow tube $I=\frac{\pi}{64}(D^4-d^4)$.
- **Connecting rod:** Hinged in plane of motion about X-X ($L=l$); fixed perpendicular about Y-Y ($L=l/2$). Equal strength needs $I_{xx}=4I_{yy}$ (rectangle $h/b=2$).
- **Forged I-section ($B=4t$, $H=5t$, thickness $t$):** $A=11t^2$, $I_{xx}=\frac{419}{12}t^4$, $I_{yy}=\frac{131}{12}t^4$, $k_{xx}^2=3.174t^2$, $I_{xx}/I_{yy}=3.20$ (buckling governs about X-X).

![[13.1-04-connecting-rod-buckling.png|420]]
*Fig. 16.6. Connecting rod buckling planes: hinged about X-X, fixed about Y-Y. Khurmi Ch. 16, p. 613.*

![[13.1-05-connecting-rod-isection.png|420]]
*Fig. 16.7. Standard forged connecting-rod I-section ($B=4t$, $H=5t$, $A=11t^2$). Khurmi Ch. 16, p. 613.*

## 3. Worked answers

**1. Hinged T-section strut (Khurmi Ex. 16.1)** Given: T-section $150\times120\times20\text{ mm}$, $l=4000\text{ mm}$, hinged ends, $E=200\text{ kN/mm}^2$. Find $W_{cr}$. $$a_1=150(20)=3000\text{ mm}^2\ (y_1=10\text{ mm}), \quad a_2=100(20)=2000\text{ mm}^2\ (y_2=70\text{ mm})$$ $$\bar{y}=\frac{3000(10)+2000(70)}{5000}=34\text{ mm}$$ $$I_{XX}=\frac{150(20)^3}{12}+3000(24)^2+\frac{20(100)^3}{12}+2000(36)^2=6.087\times10^6\text{ mm}^4$$ $$I_{YY}=\frac{20(150)^3}{12}+\frac{100(20)^3}{12}=5.692\times10^6\text{ mm}^4 < I_{XX}$$ $$L=l=4000\text{ mm}, \quad W_{cr}=\frac{\pi^2(200\times10^3\text{ N/mm}^2)(5.692\times10^6\text{ mm}^4)}{(4000\text{ mm})^2}=\boxed{702.2\text{ kN}}$$[^1]

**2. Fixed-end I-section strut (Khurmi Ex. 16.2)** Given: I-section $400\times200\times10\text{ mm}$, $l=6000\text{ mm}$, fixed ends, $E=200\text{ kN/mm}^2$. Find $W_{cr}$. $$I_{XX}=\frac{200(400)^3-190(380)^3}{12}=197.9\times10^6\text{ mm}^4$$ $$I_{YY}=2\left(\frac{10(200)^3}{12}\right)+\frac{380(10)^3}{12}=13.365\times10^6\text{ mm}^4 < I_{XX}$$ $$L=\frac{l}{2}=3000\text{ mm}, \quad W_{cr}=\frac{\pi^2(200\times10^3\text{ N/mm}^2)(13.365\times10^6\text{ mm}^4)}{(3000\text{ mm})^2}=\boxed{2931\text{ kN}}$$[^2]

**3. Steam-engine piston rod (Khurmi Ex. 16.3)** Given: $D=1500\text{ mm}$, $p=0.2\text{ N/mm}^2$, $l=3000\text{ mm}$, fixed ends, $E=200\text{ kN/mm}^2$, $\text{F.S.}=8$, $\sigma_c=320\text{ MPa}$, $a=1/7500$. Find $d$. $$W=\frac{\pi}{4}(1500\text{ mm})^2(0.2\text{ N/mm}^2)=353,429\text{ N}, \quad W_{cr}=8W=2.827\times10^6\text{ N}, \quad L=1500\text{ mm}$$ $$\text{Euler: }2.827\times10^6=\frac{\pi^2(200\times10^3)(\frac{\pi}{64}d^4)}{1500^2}\implies d^4=65.66\times10^6\text{ mm}^4\implies d=90.0\text{ mm}$$ $$\text{Rankine }(k=d/4): 2.827\times10^6=\frac{320(\frac{\pi}{4}d^2)}{1+\frac{1}{7500}\left(\frac{1500}{d/4}\right)^2}\implies d^4-11,250d^2-54.00\times10^6=0\implies d=122.0\text{ mm}$$ $$\text{Governing diameter: }\boxed{d=122\text{ mm}}$$

**4. Hollow valve push rod (Khurmi Ex. 16.4)** Given: $l=300\text{ mm}$, hinged ends, $D=1.25d$, $E=210\text{ kN/mm}^2$, $W=1400\text{ N}$, $\text{F.S.}=2.5$. Find $d, D$. $$W_{cr}=2.5(1400\text{ N})=3500\text{ N}, \quad L=l=300\text{ mm}$$ $$I=\frac{\pi}{64}\left[(1.25d)^4-d^4\right]=0.07076d^4\text{ mm}^4$$ $$3500=\frac{\pi^2(210\times10^3)(0.07076d^4)}{300^2}=1.630d^4\implies \boxed{d=6.81\text{ mm}}, \quad \boxed{D=8.51\text{ mm}}$$[^3]

**5. I-section connecting rod (Khurmi Ex. 16.6)** Given: $l=325\text{ mm}$, piston $D_p=110\text{ mm}$, $p=2.5\text{ N/mm}^2$, $\sigma_c=320\text{ MPa}$, $a=1/7500$, $\text{F.S.}=6$, $4t\times5t$ I-section. Find $t, H, B$. $$F_L=\frac{\pi}{4}(110\text{ mm})^2(2.5\text{ N/mm}^2)=23,758\text{ N}, \quad W_{cr}=6F_L=142,550\text{ N}, \quad L=l=325\text{ mm}$$ $$A=11t^2, \quad k_{xx}^2=\frac{419/12}{11}t^2=3.174t^2$$ $$142,550=\frac{320(11t^2)}{1+\frac{325^2}{7500(3.174t^2)}}\implies t^4-40.50t^2-179.7=0\implies t=6.67\text{ mm}\to\boxed{t=6.8\text{ mm}}$$ $$\boxed{H=5t=34.0\text{ mm}}, \quad \boxed{B=4t=27.2\text{ mm}}$$

## 4. Traps

1. **Degrees instead of radians in the secant formula:** Evaluate $\frac{L}{2k}\sqrt{\frac{W}{EA}}$ in radians, never degrees.
2. **Using $I_{\max}$ instead of $I_{\min}$:** Compare $I_{XX}$ and $I_{YY}$ and pick the smaller value unless end restraints differ by plane.
3. **Double-counting $C$:** Once $l$ is replaced by $L=Kl$, set $C=1$ in Euler and Johnson.
4. **Linearizing $N$ in the secant formula:** Because $\sigma_{\max}$ is nonlinear in $W$, set $W=NF$ inside $\sec(\cdot)$ at yield $\sigma_y$ instead of solving at $\sigma_y/N$.
5. **Fixed-pinned $K$ convention:** Khurmi uses $C=2$ ($L=l/\sqrt{2}\approx0.707l$); Faires and many PRC board keys use $K=0.7$ (theoretical) or $0.8$ (recommended).
6. **Unit mismatch:** Keep $l$ and $k$ in $\text{mm}$ when $E$ and $\sigma$ are in $\text{MPa}$ ($\text{N/mm}^2$) so forces come out in $\text{N}$.
7. **Euler on a short column:** Check $\sigma_{cr}=W_{cr}/A < \sigma_y$ (or $L/k > \sqrt{2\pi^2E/\sigma_y}$); if exceeded, switch to Rankine or Johnson parabolic.

[^1]: Khurmi rounds $I_{YY}$ to $5.7\times10^6\text{ mm}^4$ and prints $703\text{ kN}$ (p. 605).

[^2]: Khurmi rounds the final answer to $2930\text{ kN}$ (p. 606).

[^3]: Khurmi rounds $I$ to $0.07d^4$ and prints $d=6.84\text{ mm}$, $D=8.55\text{ mm}$ (p. 612).
