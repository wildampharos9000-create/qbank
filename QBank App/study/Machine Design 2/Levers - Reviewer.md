---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Machine Design 2
topic: "Levers, crankshafts & engine parts"
drill: md2-levers
board-subject: MD
tags:
  - machine-design-2
  - reviewer
  - levers
---

# Levers - Reviewer

> [!abstract] What this lesson asks for
> - Classify first, second, and third types of levers, mechanical advantage, and compound leverage.
> - Find effort and fulcrum reaction for parallel, right-angled, and angled-arm levers.
> - Size pivot pins by bearing pressure, then check shear and forked-pin bending.
> - Proportion bosses with bronze bushes and check bending through the hole and at the boss edge.
> - Design hand, foot, and cranked levers, lever safety valves, bell cranks, and exhaust rocker arms.

Full treatment, derivations, and every worked step: [[Levers]].

## 1. Terms

- **Lever:** A rigid bar pivoting on a fixed **fulcrum** ($F$) to lift a load ($W$) with a smaller effort ($P$) or redirect a force.
- **Load arm ($l_1$) and effort arm ($l_2$):** Perpendicular distances from $F$ to the lines of action of $W$ and $P$.
- **Mechanical advantage (M.A.) and leverage:** $\text{M.A.}=W/P$; $\text{leverage}=l_2/l_1$. Without pin friction, $\text{M.A.}=\text{leverage}$. For a **compound lever**, total leverage is the product of the individual leverages.
- **Forging and bushes:** Levers are normally drop-forged from mild or carbon steel and tapered toward the ends since bending moment drops to zero at the load pin. A replaceable gunmetal or phosphor-bronze bush ($2$ to $3\text{ mm}$ wall) lines each eye for wear.

| Type | Arrangement | M.A. | Parallel $R_F$ | Examples |
| :---- | :---- | :---- | :---- | :---- |
| First | Fulcrum between load and effort | Usually $>1$ | $W+P$ | Rocker arms, railway bell cranks[^1], hand-pump handle, beam balance, foot lever |
| Second | Load between fulcrum and effort | Always $>1$ | $W-P$ | Lever safety valve, wheelbarrow, nutcracker |
| Third | Effort between fulcrum and load | Always $<1$ | $P-W$ | Tongs, sewing-machine treadle (rare in heavy machines) |

![[15.4-01-types-of-levers.webp|420]]
*Fig. 15.2. Three types of levers showing fulcrum $F$, load $W$, and effort $P$. (Khurmi Ch. 15, p. 559)*

> [!tip] Quick fact Standard human efforts in Khurmi: $400\text{ N}$ max on a hand lever ($100\text{ N}$ continuous mean) and $800\text{ N}$ max on a foot lever.

## 2. Formulas

Units: forces in $\text{N}$, lengths and diameters in $\text{mm}$, moments and torques in $\text{N}\cdot\text{mm}$, stresses and pressures in $\text{MPa}$ ($\text{N/mm}^2$).

### Equilibrium and fulcrum reaction

$$Wl_1=Pl_2 \qquad \text{M.A.}=\frac{W}{P}=\frac{l_2}{l_1} \qquad R_F=\sqrt{W^2+P^2-2WP\cos\theta}$$

Here $\theta$ is the included angle between arms with perpendicular loads: $\theta=180^\circ$ gives $R_F=W+P$; $\theta=90^\circ$ (bell crank) gives $R_F=\sqrt{W^2+P^2}$.

![[15.4-02-inclined-forces.webp|420]]
*Fig. 15.3. Fulcrum reaction for inclined forces, arms at angle $\theta$, and right-angled arms. (Khurmi Ch. 15, p. 561)*

### Pins, bosses, and arm cross-sections

Design order: equilibrium, pin bearing, pin shear and bending, boss check, then arm bending at the boss edge.

$$R=dlp_b \quad (l=1.25d,; p_b=7\text{ to }12\text{ MPa; up to }25\text{ MPa for intermittent valves})$$

- Pin shear: double shear (forked end) $\tau=\dfrac{R}{2(\frac{\pi}{4}d^2)}$; single shear (overhung pin) $\tau=\dfrac{R}{\frac{\pi}{4}d^2}$.
- Forked-pin bending (eye width $l_1$, cheek $t_1=l_1/2$): $M=\dfrac{5}{24}Rl_1$, $\sigma_b=\dfrac{32M}{\pi d^3}$.
- Boss at fulcrum ($D=2d$, hole $d_h=d+2t_{\text{bush}}$, length $l$): $Z_{\text{boss}}=\dfrac{l(D^3-d_h^3)}{12(D/2)}$.
- Arm section modulus at boss edge ($M=P(L-x)$):
  - Rectangular ($h=2t$ to $5t$, tapering to $h/2$ at tip): $Z=\dfrac{th^2}{6}$
  - Elliptical (major axis $a=2b$ to $2.5b$): $Z=\dfrac{\pi ba^2}{32}$
  - Exhaust rocker arm I-section (width $2.5t$, depth $6t$, thickness $t$): $Z=12.33,t^3$

![[15.4-03-lever-arm-sections.webp|420]]
*Fig. 15.4. Critical section X-X next to the boss and rectangular, elliptical, and I-section profiles. (Khurmi Ch. 15, p. 561)*

### Hand, foot, and cranked levers

- Hand and foot levers (radius $L$, bearing overhang $l\approx 2l_2$):
  - Shaft at boss: $T=PL=\dfrac{\pi}{16}d^3\tau$; shaft at bearing: $T_e=P\sqrt{l^2+L^2}=\dfrac{\pi}{16}d_1^3\tau$.
  - Boss: $d_2=1.6d$, $t_2=0.3d$, $l_2=1.0d$ to $1.25d$; tearing check $l_2=\dfrac{2PL}{t_2\sigma_t(d+t_2)}$.
- Cranked levers (handle $l$, arm $L$, overhang $x$, effort at $\frac{2}{3}l$):
  - Handle bending: $M_h=\dfrac{2}{3}Pl=\dfrac{\pi}{32}d^3\sigma_b$; trial arm: $M_{\text{des}}=1.25PL=Z\sigma_b$.
  - Non-circular torsion: rectangular $T=\dfrac{2}{9}Bt^2\tau$; square $\dfrac{2}{9}t^3\tau$; elliptical $\dfrac{\pi}{16}Bt^2\tau$.
  - Combined arm stresses: $\sigma_{b(\max)}=\dfrac{1}{2}\left(\sigma_b+\sqrt{\sigma_b^2+4\tau^2}\right)$, $\tau_{\max}=\dfrac{1}{2}\sqrt{\sigma_b^2+4\tau^2}$.
  - Journal at bearing: $T_e=P\sqrt{\left(\frac{2}{3}l+x\right)^2+L^2}=\dfrac{\pi}{16}D^3\tau$.

![[15.4-06-cranked-lever.webp|420]]
*Fig. 15.10. Cranked lever with effort $P$ at $\frac{2}{3}l$ along the handle, arm $L$, and overhang $x$. (Khurmi Ch. 15, p. 569)*

### Safety valve, bell crank, and rocker arm

- Lever safety valve (valve seat $D$, gauge pressure $p$): $W=\dfrac{\pi}{4}D^2p$, $P\cdot FB=W\cdot FA$, $R_F=W-P$.
- Bell crank lever ($\theta=90^\circ$): $R_F=\sqrt{W^2+P^2}$; check forked pin in bearing, double shear, and bending $M=\frac{5}{24}Wl_1$.
- Exhaust rocker arm: $R_F=\sqrt{W^2+P^2-2WP\cos\theta}$; I-section $Z=12.33,t^3$; tappet screw $W=\dfrac{\pi}{4}d_c^2\sigma_c$.

![[15.4-07-lever-safety-valve.webp|420]]
*Fig. 15.11. Second-type lever safety valve: fulcrum $F$, upward steam load $W$ at $A$, dead weight $P$ at $B$. (Khurmi Ch. 15, p. 573)*

![[15.4-08-bell-crank-lever.webp|420]]
*Fig. 15.14. Right-angled bell crank lever pivoting at $F$ with forked load end $B$. (Khurmi Ch. 15, p. 576)*

## 3. Worked answers

### 3.1 Foot lever (Khurmi Ex. 15.3)

Given: $P=800\text{ N}$, $L=1000\text{ mm}$, $\sigma_t=73\text{ MPa}$, $\tau=70\text{ MPa}$, arm $B=3t$ at $x=60\text{ mm}$.

$$T=800(1000)=800,000\text{ N}\cdot\text{mm} \implies d=\left(\frac{16\times 800,000}{\pi\times 70}\right)^{1/3}=38.75\text{ mm}\rightarrow\boxed{d=40\text{ mm}}$$ $$l_2=50\text{ mm},; l=100\text{ mm},; T_e=800\sqrt{100^2+1000^2}=803,990\text{ N}\cdot\text{mm}\implies d_1=38.82\text{ mm (safe)}$$ $$\text{Key }12\times 8\text{ mm}:; l_1=\frac{800,000}{12(70)(20)}=47.6\text{ mm}\rightarrow\boxed{12\times 8\times 50\text{ mm}}$$ $$M=800(1000-60)=752,000\text{ N}\cdot\text{mm},; t=\left(\frac{752,000}{1.5\times 73}\right)^{1/3}=19.01\text{ mm}\rightarrow\boxed{20\times 60\text{ mm arm}}$$

### 3.2 Cranked lever (Khurmi Ex. 15.4)

Given: $P=400\text{ N}$, $l=300\text{ mm}$, $L=400\text{ mm}$, $x=100\text{ mm}$, $\sigma_b=50\text{ MPa}$, $\tau=40\text{ MPa}$, $B=2t$.

$$M_h=\frac{2}{3}(400)(300)=80,000\text{ N}\cdot\text{mm}\implies d=\left(\frac{32\times 80,000}{\pi\times 50}\right)^{1/3}=\boxed{25.4\text{ mm handle}}$$ $$M_{\text{des}}=1.25(400)(400)=200,000\text{ N}\cdot\text{mm}\implies t=\left(\frac{200,000}{\frac{2}{3}\times 50}\right)^{1/3}=18.17\text{ mm}\rightarrow\boxed{20\times 40\text{ mm arm}}$$ $$\sigma_b=\frac{160,000}{5333.3}=30.0\text{ MPa},; \tau=\frac{9(80,000)}{2(40)(20)^2}=22.5\text{ MPa}\implies \sigma_{b(\max)}=42.0\text{ MPa},; \tau_{\max}=27.0\text{ MPa (safe)}$$ $$T_e=400\sqrt{(200+100)^2+400^2}=200,000\text{ N}\cdot\text{mm}\implies D=\left(\frac{16\times 200,000}{\pi\times 40}\right)^{1/3}=29.42\text{ mm}\rightarrow\boxed{D=30\text{ mm}}$$

### 3.3 Lever safety valve (Khurmi Ex. 15.5)

Given: $D=70\text{ mm}$, $p=1\text{ MPa}$, $FA=80\text{ mm}$, $FB=880\text{ mm}$, $\sigma_t=70\text{ MPa}$, $\tau=50\text{ MPa}$, $p_b=25\text{ MPa}$, $b=4t$.

$$W=\frac{\pi}{4}(70)^2(1)=3848.5\approx 3850\text{ N},; P=\frac{3850(80)}{880}=350\text{ N},; R_F=3850-350=3500\text{ N}$$ $$d=\sqrt{\frac{3850}{1.25(25)}}=11.10\text{ mm}\rightarrow\boxed{12\times 15\text{ mm pins at }A,F}\quad (\tau=17.0\text{ MPa safe})$$ $$M=350(880-80-8)=277,200\text{ N}\cdot\text{mm}\implies t=\left(\frac{277,200}{70\times\frac{16}{6}}\right)^{1/3}=11.41\text{ mm}\rightarrow\boxed{12\times 48\text{ mm arm}}$$[^2] $$\text{At }16\text{ mm hole }A:; Z_A=\frac{12(48^3-16^3)}{12(24)}=4437\text{ mm}^3,; \sigma_b=\frac{350(800)}{4437}=63.1\text{ MPa (safe)}$$

### 3.4 Bell crank lever (Khurmi Ex. 15.6)

Given: $W=4500\text{ N}$ at $500\text{ mm}$ (forked end $B$), $P$ at $150\text{ mm}$ ($A$), $\sigma_t=75\text{ MPa}$, $\tau=60\text{ MPa}$, $p_b=10\text{ MPa}$, $b=3t$ at $50\text{ mm}$.

$$P=\frac{4500(500)}{150}=15,000\text{ N},\quad R_F=\sqrt{4500^2+15,000^2}=15,660\text{ N}$$ $$d=\sqrt{\frac{15,660}{1.25(10)}}=35.40\text{ mm}\rightarrow\boxed{36\times 45\text{ mm pins at }F,A}\quad (\tau=7.69\text{ MPa safe})$$ $$d_1=\sqrt{\frac{4500}{1.25(10)}}=18.97\text{ mm}\rightarrow\boxed{20\times 25\text{ mm pin at }B}\quad \left(\sigma_b=\frac{32(\frac{5}{24}\cdot 4500\cdot 25)}{\pi(20)^3}=29.8\text{ MPa}\right)$$ $$M=4500(500-50)=2,025,000\text{ N}\cdot\text{mm}\implies t=\left(\frac{2,025,000}{1.5\times 75}\right)^{1/3}=26.21\text{ mm}\rightarrow\boxed{26\times 78\text{ mm arm}}$$ $$\text{Boss }(D=72,; d_h=42):; Z_{\text{boss}}=\frac{45(72^3-42^3)}{12(36)}=31,162.5\text{ mm}^3,; \sigma_b=\frac{2,250,000}{31,162.5}=72.2\text{ MPa (safe)}$$[^3]

### 3.5 Exhaust valve rocker arm (Khurmi Ex. 15.8)

Given: equal arms $250\text{ mm}$ at $\theta=160^\circ$, $W=P=5000\text{ N}$, $\sigma_t=70\text{ MPa}$, $\sigma_c=50\text{ MPa}$, $\tau=50\text{ MPa}$, $p_b=7\text{ MPa}$.

$$R_F=\sqrt{5000^2+5000^2-2(5000)^2\cos 160^\circ}=9848\approx 9850\text{ N}$$ $$d=\sqrt{\frac{9850}{1.25(7)}}=33.55\text{ mm}\rightarrow\boxed{35\times 45\text{ mm fulcrum pin}}\quad (D=70\text{ mm},; \sigma_{b,\text{boss}}=42.6\text{ MPa})$$ $$d_1=\sqrt{\frac{5000}{1.25(7)}}=23.90\text{ mm}\rightarrow\boxed{24\times 30\text{ mm roller pin}}\quad (\text{roller OD }54\text{ mm})$$ $$M=5000(250-35)=1,075,000\text{ N}\cdot\text{mm}\implies t=\left(\frac{1,075,000}{70\times 12.33}\right)^{1/3}=10.76\text{ mm}\rightarrow\boxed{12\text{ mm I-section }(30\times 72\text{ mm})}$$ $$d_c=\sqrt{\frac{4(5000)}{\pi(50)}}=11.28\text{ mm}\rightarrow\boxed{\text{M14 tappet screw}}$$

## 4. Traps

1. **Wrong sign in angled fulcrum reaction:** Use $-2WP\cos\theta$, not $+2WP\cos\theta$. Check $\theta=180^\circ$: $\cos 180^\circ=-1$, giving $R_F=W+P$.
2. **Sizing a safety valve pin for $R_F$ instead of $W$:** A lever safety valve is second-type, so $W=R_F+P$ exceeds $R_F$. Size pin $A$ for $W$.
3. **Sizing pins by shear first:** Bearing pressure ($7$ to $12\text{ MPa}$) governs over double shear ($40$ to $60\text{ MPa}$). Start with $R=1.25d^2p_b$.
4. **Circular torsion on a rectangular cranked arm:** Use Khurmi's $T=\frac{2}{9}Bt^2\tau$, not $J=\frac{\pi}{32}d^4$.
5. **Dropping the $2/3$ factor on a cranked handle:** Distributed hand load acts at $\frac{2}{3}l$ for both handle bending ($M_h=\frac{2}{3}Pl$) and journal bending ($M_j=P(\frac{2}{3}l+x)$).
6. **Using $PL$ at the boss edge:** Subtract boss radius or distance $x$ from the fulcrum or shaft center.
7. **Omitting bush wall thickness in $d_h$:** Use $d_h=d+2t_{\text{bush}}$, not $d$.
8. **Mixing single and double shear:** Overhung pins take single shear; forked or clevis pins take double shear.
9. **Using $\frac{1}{4}Rl_1$ on forked pins:** Under Khurmi's $t_1=l_1/2$ proportion, pin bending moment is $\frac{5}{24}Rl_1$.
10. **Railway bell crank class:** Khurmi's text (p. 559) lists railway signalling bell cranks as **first-type levers**; Objective Question 3 (p. 599) misprints `(c)` (third type)[^4].

[^1]: Khurmi Ch. 15, p. 559 classifies railway signalling bell cranks as first-type levers (fulcrum between load and effort); Objective Question 3 (p. 599) misprints `(c)`.

[^2]: Khurmi Ex. 15.5 (p. 575) subtracts hole radius ($8\text{ mm}$) rather than boss outer radius ($16\text{ mm}$); using $16\text{ mm}$ gives $M=274,400\text{ N}\cdot\text{mm}$ and still rounds to $t=12\text{ mm}$.

[^3]: Khurmi Ex. 15.6 (p. 579) misprints $Z_{\text{boss}}=311,625\text{ mm}^3$ and $\sigma_b=7.22\text{ MPa}$; true values are $31,162.5\text{ mm}^3$ and $72.2\text{ MPa}$.

[^4]: Khurmi Ch. 15, p. 559 classifies railway signalling bell cranks as first-type levers (fulcrum between load and effort); Objective Question 3 (p. 599) misprints `(c)`.
