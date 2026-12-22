---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Machine Design 2
topic: "Bearings & lubrication"
drill: md2-rolling-bearings
board-subject: MD
tags:
  - machine-design-2
  - reviewer
  - bearings
  - rolling-bearings
---

# Rolling Contact Bearings - Reviewer

> [!abstract] What this lesson asks for
> - Compare rolling and sliding bearings and classify radial ball, thrust ball, and roller bearings.
> - Decode international bearing numbers (bore code and 100 to 400 load series).
> - Compute basic static load rating $C_0$ and static equivalent load $W_{0R}$ against brinelling.
> - Apply $L=(C/W)^k\times 10^6$, equivalent load $W=XVW_R+YW_A$, service factor $K_S$, and Faires board notation.
> - Run two-pass deep-groove selection, cubic mean loading for variable cycles, Weibull reliability scaling, and system reliability.
> - Recall bearing steel, fixed-versus-floating shaft mounting, lubrication rules, and temperature ceilings.

Full treatment, derivations, and every worked step: [[Rolling Contact Bearings]].

## 1. Terms

- **Rolling contact (antifriction) bearing:** Hardened steel balls or rollers between an inner race (shaft) and outer race (housing), spaced by a retainer (cage). Wins on low starting friction, compact axial width, and easy replacement; sliding bearings win on quiet high-speed running, heavy shock damping, and lower initial cost on large shafts.
- **Point vs. line contact:** Ball bearings make Hertzian point contact (lower friction, light to moderate loads, high speed); roller bearings make line contact (heavier radial loads for the same size).

![[15.11-01-ball-and-roller-bearing.webp|420]]
*Fig. 27.1. Ball and roller bearings: inner race, outer race, rolling elements, and retainer. (Khurmi Ch. 27, p. 997)*

- **Radial ball bearings:** *Single-row deep groove* (general-purpose high speed, radial plus moderate two-way thrust); *filling notch* (more balls for higher radial capacity, lower thrust); *angular contact* (one outer shoulder cut away for heavy one-way thrust, mount in pairs for reversing thrust); *double row* (narrower than two single-row units, slightly under twice one unit's capacity); *self-aligning* (tolerates $2^\circ$ to $3^\circ$ shaft deflection).

![[15.11-03-radial-ball-types.webp|420]]
*Fig. 27.3. Radial ball bearings: (a) deep groove, (b) filling notch, (c) angular contact, (d) double row, (e) self-aligning. (Khurmi Ch. 27, p. 998)*

- **Thrust ball bearing:** Pure axial load only; restricted to speeds below $2000\text{ r.p.m.}$ because centrifugal force flings balls outward and causes skidding (use angular contact above $2000\text{ r.p.m.}$).
- **Roller bearings:** *Cylindrical* (lowest friction among heavy-duty types, high-speed heavy radial); *spherical* (self-aligning to $\pm 1.5^\circ$, double-row carries heavy radial and two-way thrust); *needle* (no cage, tight radial spaces and oscillating motion, e.g., diesel piston pins); *tapered* (cone apexes meet on shaft axis for true rolling, heavy combined radial and thrust loads).

![[15.11-06-roller-bearing-types.webp|420]]
*Fig. 27.6. Roller bearings: (a) cylindrical, (b) spherical, (c) needle, (d) tapered. (Khurmi Ch. 27, p. 1002)*

- **Brinelling and $C_0$:** Permanent raceway indentation under stationary or slow load. Basic static load rating $C_0$ is the static load producing total permanent deformation of $0.0001D$ (ball or roller diameter) at the heaviest contact.
- **Spalling and rating life ($L_{10}$ or $B_{10}$):** Subsurface shear fatigue that pops raceway flakes. Rating (minimum) life is survived by 90% of identical bearings (10% fail). Median (average) life is $L_{50}\approx 5L_{10}$; maximum life is 30 to 50 times $L_{10}$.
- **Basic dynamic load rating ($C$):** Constant stationary load survived for $10^6\text{ rev}$ ($500\text{ h}$ at $33.3\text{ r.p.m.}$) at 90% reliability with a stationary outer ring.
- **Materials, mounting, and lubrication:** High-carbon chromium steel (AISI 52100), forged, hardened, ground, and polished. Press-fit the rotating ring to prevent creep; fix one bearing axially (locating) and let the other float (non-locating) for thermal growth. Use pure mineral oil or calcium-base grease (dry service), or potassium-/sodium-base grease where moisture enters.

>
> [!tip] Quick fact Keep lubricated rolling bearings below $90\ ^\circ\text{C}$ and never above $150\ ^\circ\text{C}$ (steel tempers, oil oxidizes). Over-greasing causes churning heat.

## 2. Formulas

Units: forces and ratings ($W_R,W_A,W,C,C_0$) in identical units ($\text{N}$, $\text{kN}$, or $\text{lb}$); $N$ in $\text{r.p.m.}$; $L_H$ in $\text{h}$; $L$ in revolutions.

### Designation and static ratings

![[15.11-04-bearing-designation-dims.webp|420]]
*Fig. 27.4. Standard boundary dimensions: bore $d$, outside diameter $D$, and width $B$. (Khurmi Ch. 27, p. 999)*

- **Bore code (last two digits):** Multiply by $5\text{ mm}$ from `04` onward (`05` $=25\text{ mm}$). Special codes: `00` $=10$, `01` $=12$, `02` $=15$, `03` $=17\text{ mm}$.
- **Load series (third digit from right):** `1` extra light (100), `2` light (200), `3` medium (300, 30 to 40% above light), `4` heavy (400, 20 to 30% above medium).
- **Static equivalent load:** $W_{0R}=\max(X_0W_R+Y_0W_A,\ W_R)$ (radial groove ball: $X_0=0.60, Y_0=0.50$; all cylindrical rollers: $W_{0R}=W_R$). Thrust: $W_{0A}=2.3W_R\tan\alpha+W_A$ ($\alpha\ne 90^\circ$); $W_{0A}=W_A$ ($\alpha=90^\circ$).
- **IS 3823 static rating $C_0$ ($\text{N}$, $D,l_e$ in $\text{mm}$):** Radial ball $f_0iZD^2\cos\alpha$ ($f_0=12.3$ groove, $3.33$ self-aligning); radial roller $21.6iZl_eD\cos\alpha$; thrust ball $49ZD^2\sin\alpha$; thrust roller $98.1Zl_eD\sin\alpha$.

### Load-life law and dynamic equivalent load

$$L=\left(\frac{C}{W}\right)^{k}\times 10^{6}\ \text{rev} \qquad C=W_{\text{des}}\left(\frac{L}{10^{6}}\right)^{1/k} \qquad L=60NL_H$$

$$\frac{L_2}{L_1}=\left(\frac{W_1}{W_2}\right)^{k} \qquad W=XVW_R+YW_A \qquad W_{\text{des}}=K_SW$$

- **Exponent $k$:** $k=3$ (ball bearings); $k=10/3$ (roller bearings). Halving load multiplies ball life by $8$ and roller life by $10.1$.
- **Rotation factor $V$:** $V=1.0$ (inner ring rotating, or self-aligning with outer ring rotating); $V=1.2$ (outer ring rotating, all other types).
- **Dynamic factors $X,Y$ (Table 27.4):** Compare $W_A/(VW_R)$ against threshold $e$. Deep-groove ball: $X=1, Y=0$ if $\le e$; if $>e$, $X=0.56$ and $Y$ drops from $2.0$ to $1.0$ as $W_A/C_0$ rises from $0.025$ to $0.50$.
- **Service factor $K_S$ (Table 27.5):** $1.0$ steady, $1.5$ light shock, $2.0$ moderate shock, $2.5$ heavy shock, $3.0$ extreme shock.
- **Faires / PRC board symbols:** $B_{10}=L_{10}$ (million rev), $F_r=C$, $F_s=C_0$, $F_e=W$, $F_x=W_R$, $F_z=W_A$, $C_r=V$, $C_t=Y$, $Q=e$; $F_e=0.56C_rF_x+C_tF_z$ and $F_r=F_e(B_{10})^{1/3}$.

![[15.11-07-load-life-curve.webp|420]]
*Load-life curve from $L=(C/W)^k\times 10^6$: at $W=C$ rating life equals $10^6$ rev.*

### Variable loads and Weibull reliability

$$W=\left[\frac{\sum n_iW_i^{k}}{\sum n_i}\right]^{1/k} \qquad N_m=\sum N_it_i$$

$$\frac{L}{L_{90}}=\left[\frac{\ln(1/R)}{\ln(1/0.90)}\right]^{1/b} \qquad R=0.90^{(L/L_{90})^{b}} \qquad R_S=R^{p}$$

- Weight cyclic loads by revolutions $n_i=N_it_i$ whenever speeds differ; time fractions $t_i$ apply only at constant speed.
- Weibull slope: $b=1.17$ in Khurmi ($L_{95}/L_{90}=0.5405$, $L_{99}/L_{90}=0.1342$); Faires board problems often specify $b=1.125$. Follow the stated slope.

![[15.11-08-reliability-life.webp|420]]
*Weibull life ratio $L/L_{90}$ vs. reliability ($b=1.17$): 99% reliability cuts allowable life to 13.4% of $L_{90}$.*

## 3. Worked answers

### 1. Angular contact bearing life (Khurmi Ex. 27.4)

Given: Single-row angular contact No. 310 ($C=53\text{ kN}$), $W_R=2500\text{ N}$, $W_A=1500\text{ N}$, light shock ($K_S=1.5$), $V=1$, $e=1.14$.

- $W_A/(VW_R)=1500/2500=0.60\le 1.14 \implies X=1,\ Y=0$
- $W=1(1)(2500)+0=2500\text{ N}$
- $W_{\text{des}}=1.5(2500)=3750\text{ N}$
- $L=(53,000/3750)^3\times 10^6=\boxed{2823\times 10^6\text{ rev}}$

### 2. Deep-groove two-pass selection (Khurmi Ex. 27.3)

Given: $W_R=4000\text{ N}$, $W_A=5000\text{ N}$, $N=1600\text{ r.p.m.}$, $5\text{ yr}$ at $10\text{ h/day}$ ($300\text{ days/yr}$), steady load ($K_S=1, V=1$).

- $L_H=5(300)(10)=15,000\text{ h}$; $L=60(1600)(15,000)=1440\times 10^6\text{ rev}$
- Pass 1 (assume $W_A/C_0=0.5, e=0.44$): $W_A/W_R=1.25>0.44 \implies X=0.56, Y=1.0$
- $W_1=0.56(4000)+1.0(5000)=7240\text{ N}$; $C_1=7240(1440)^{1/3}=81.76\text{ kN} \implies$ trial No. 315 ($C_0=72\text{ kN}, C=90\text{ kN}$)
- Pass 2: $W_A/C_0=5000/72,000=0.0694\approx 0.07 \implies Y=1.6$
- $W_2=0.56(4000)+1.6(5000)=10,240\text{ N}$
- $C_2=10,240(1440)^{1/3}=115.63\text{ kN} \implies \boxed{\text{No. 319}\ (C=120\text{ kN})}$[^1]

### 3. Variable work cycle with service factors (Khurmi Ex. 27.6)

Given: Deep-groove ball bearing, $L_H=15,000\text{ h}$, $X=1, Y=1.5, V=1$. Steps: (1) $1/10$ time, $2000\text{ N}$ radial, $1200\text{ N}$ axial, $400\text{ r.p.m.}$, $K_S=3.0$; (2) $1/10$, $1500\text{ N}$, $1000\text{ N}$, $500\text{ r.p.m.}$, $K_S=1.5$; (3) $1/5$, $1000\text{ N}$, $1500\text{ N}$, $600\text{ r.p.m.}$, $K_S=2.0$; (4) $3/5$, $1200\text{ N}$, $2000\text{ N}$, $800\text{ r.p.m.}$, $K_S=1.0$.

- $W_1=(2000+1.5\times 1200)(3.0)=11,400\text{ N}$; $W_2=4500\text{ N}$; $W_3=6500\text{ N}$; $W_4=4200\text{ N}$
- $L_1=36, L_2=45, L_3=108, L_4=432$ (million rev); $L=621\times 10^6\text{ rev}$[^2]
- $W=\left[\dfrac{36(11,400)^3+45(4500)^3+108(6500)^3+432(4200)^3}{621}\right]^{1/3}=5766.9\text{ N}$
- $C=5766.9(621)^{1/3}=49.20\text{ kN} \implies \boxed{\text{No. 215}\ (C=52\text{ kN})}$

### 4. 99% reliability with life factors (Khurmi Ex. 27.2)

Given: $W=1\text{ kN}$, $N=720\text{ r.p.m.}$, $L_H=24,000\text{ h}$, $R=99\%$, operating factor $0.9$, material factor $0.85$, $b=1.17$.

- $L_{99}=60(720)(24,000)=1036.8\times 10^6\text{ rev}$
- $L_{99}/L_{90}=[\ln(1/0.99)/\ln(1/0.90)]^{1/1.17}(0.9)(0.85)=0.1342(0.765)=0.1027$
- $L_{90}=1036.8\times 10^6/0.1027=10,098\times 10^6\text{ rev}$
- $C=1.0(10,098)^{1/3}=\boxed{21.61\text{ kN}}$

### 5. 95% reliability and 4-bearing system (Khurmi Exercise 3)

Given: Ball bearing, $W=4000\text{ N}$, $N=720\text{ r.p.m.}$, $L_H=12,000\text{ h}$, $R=95\%$, $p=4$ bearings, $b=1.17$.

- $L_{95}=60(720)(12,000)=518.4\times 10^6\text{ rev}$
- $L_{90}=518.4\times 10^6/0.5405=959.1\times 10^6\text{ rev}$
- $C=4000(959.1)^{1/3}=\boxed{39.45\text{ kN}}$
- $R_S=0.95^4=\boxed{81.45\%}$

## 4. Traps

1. **Bore code exceptions:** Multiply last two digits by 5 starting at `04`; `00`, `01`, `02`, `03` are 10, 12, 15, $17\text{ mm}$.
2. **Series digit:** Read the third digit from the right (`2` light, `3` medium, `4` heavy), not the first digit on a four-digit code.
3. **Ball vs. roller exponent:** Use $k=3$ for balls and $k=10/3$ for rollers ($15(56/90)^{10/3}=3.08\text{ days}$, not $3.61\text{ days}$).
4. **Rating vs. median life:** Catalogue $C$ is always 90% reliability ($L_{10}$ / $B_{10}$); median life is $L_{50}\approx 5L_{10}$.
5. **Rotation factor $V=1.2$:** Apply $1.2$ only when the outer ring rotates on a non-self-aligning bearing; rotating inner rings use $V=1.0$.
6. **Two-pass deep-groove check:** Recompute $W_A/C_0$ and $Y$ after the trial pick, and apply $K_S$ only once.
7. **Revolution weighting:** Weight variable-speed cubic means by revolutions ($N_it_i$), never by raw time fractions.
8. **Weibull slope split:** Khurmi uses $b=1.17$; Faires board problems often specify $b=1.125$. Follow the problem statement.
9. **System survival vs. failure:** $R_S=R^p$ is the survival probability of all $p$ bearings; failure probability is $1-R^p$.
10. **Service limits:** Thrust ball bearings stay below $2000\text{ r.p.m.}$ (pure axial only); lubricated bearings stay below $90\ ^\circ\text{C}$ and never exceed $150\ ^\circ\text{C}$; static $W_{0R}\ge W_R$.

[^1]: Khurmi Ex. 27.3 picks No. 319 using $Y=1.6$ from trial bearing No. 315 ($W_A/C_0=0.07$). Rechecking No. 319 ($C_0=112\text{ kN}$) gives $W_A/C_0=0.0446$, interpolated $Y=1.77$, $W=11,085\text{ N}$, and $C=125.2\text{ kN}$, which strictly steps up to No. 320 ($C=137\text{ kN}$). No. 319 is the printed textbook answer.

[^2]: Khurmi Ex. 27.6 prints `423` instead of `432` in the cubic mean denominator sum, but uses the correct total $L=621\times 10^6\text{ rev}$ on the next line.
