---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Machine Design 2
topic: "Levers, crankshafts & engine parts"
drill: md2-ic-engine-parts
board-subject: MD
tags:
  - machine-design-2
  - reviewer
  - engine-parts
  - crankshaft
---

# Internal Combustion Engine Parts - Reviewer

> [!abstract] What this lesson asks for
> - Cylinder bore, stroke, length, wall thickness with reboring allowance, head thickness, and leak-proof studs.
> - Trunk piston crown thickness (strength vs. heat flow), rings, barrel, skirt, and hollow gudgeon pin.
> - Connecting rod I-section (Rankine buckling), end bearings, big-end cap bolts and cap, and whipping stress.
> - Centre and side crankshafts at dead centre (pure bending) and maximum twisting moment (combined loading).
> - Poppet valve port, lift, disc, and stem; exhaust rocker arm, pins, arm section, tappet, and valve spring.

Full treatment, derivations, and every worked step: [[Internal Combustion Engine Parts]].

## 1. Terms

- **Four-stroke vs. two-stroke:** Four-stroke fires once every two revolutions ($n=N/2$, camshaft $N_{\text{cam}}=N/2$); two-stroke fires every revolution ($n=N$).
- **Dry vs. wet liner:** A dry liner presses into a finished barrel with thin walls ($0.03D$ to $0.035D$) and no coolant contact. A wet liner forms the full wall against cooling water and requires elastomer bottom seals.
- **Reboring allowance ($C$):** Extra wall thickness added to the thin-cylinder formula so a worn bore can be rebored oversize safely.
- **Trunk piston:** Hollow cylindrical cup sealing gas with split rings, conducting crown heat to the liner, and carrying side thrust on its lower skirt. Cast iron runs below $6\text{ m/s}$; aluminium alloy is 3x lighter and conducts heat 4x faster, but expands 2.5x more (risking cold piston slap or hot seizure) and loses half its strength above $325\ ^\circ\text{C}$.
- **Gudgeon pin:** Hollow case-hardened steel pin ($d_i=0.6d_0$) linking piston bosses to the rod small end; full-floating (free in both, circlip-retained) or semi-floating (clamped in one).
- **Connecting rod:** Drop-forged steel strut joining the piston pin (phosphor-bronze bush) to the crankpin (split big end, babbit shells, shims, two cap bolts); high-speed engines use an I-section.
- **Whipping stress:** Transverse bending stress from inertia of the rod's own mass; scales with $\omega^2$ and peaks at $65^\circ$ to $70^\circ$ past TDC.
- **Centre vs. side crankshaft:** Centre crankshaft sits between two main bearings (plus outboard flywheel bearing); side (overhung) crankshaft cantilevers the crankpin on a two-bearing shaft.
- **Poppet valve and rocker arm:** Cam-lifted valve closed by a helical spring; exhaust valves use silchrome steel, inlet valves use nickel-chromium steel. The rocker arm is a first-class lever; the exhaust arm governs because it opens against cylinder gas back pressure.

>
> [!tip] Quick fact: board constants and ranges
> 

> - $L=1.15,l$; $p=9p_m$ to $10p_m$; piston side thrust $R=0.1P$; connecting rod $l/r=4$ to $5$.
> - Rankine $a=1/7500$ (mild steel), $FS=5$ to $6$; equal buckling strength needs $I_{xx}=4I_{yy}$ (practical $3$ to $3.5,I_{yy}$).
> - Crankshaft uses endurance limit with $FS=3$ to $4$; max torque at $25^\circ$ to $30^\circ$ (petrol) or $30^\circ$ to $40^\circ$ (diesel).
> - Inlet ports are $20$ to $40\%$ larger than exhaust ports; rocker pins use $l/d=1.25$.

## 2. Formulas

### Cylinder, head, and studs

![[15.14-11-cylinder-head-studs.webp|420]]
*Cylinder cross-section and stud pitch circle ($t$, $t_h$, $t_f$, $L=1.15,l$). Khurmi Ch. 32, pp. 1128-1130.*

$$IP=\frac{p_m,l,A,n}{60}=\frac{BP}{\eta_m}, \qquad t=\frac{pD}{2\sigma_c}+C, \qquad t_h=D\sqrt{\frac{0.1,p}{\sigma_c}}$$

$$\frac{\pi}{4}D^2 p=n_s\frac{\pi}{4}d_c^2\sigma_t, \qquad d_c=0.84d, \qquad D_p=D+3d, \qquad 19\sqrt{d}\le\frac{\pi D_p}{n_s}\le 28.5\sqrt{d}$$

- $l$ in m in $IP$ (W); $l=1.25D$ to $2D$; $t=0.045D+1.6\text{ mm}$; $n_s=0.01D+4$ to $0.02D+4$ ($D$ in mm).

### Trunk piston, rings, and gudgeon pin

![[15.14-02-piston.webp|420]]
*Trunk piston dimensions ($t_H$, $b_1$, $b_2$, $t_3$, $t_4$, skirt $l$, pin $d_0$). Khurmi Fig. 32.3, p. 1132.*

$$t_H=\sqrt{\frac{3pD^2}{16\sigma_t}} \quad\text{or}\quad t_H=\frac{H}{12.56,k(T_C-T_E)} \quad\text{(adopt larger)}$$

$$H=0.05\times HCV\times m\times BP, \qquad t_1=D\sqrt{\frac{3p_w}{\sigma_t}}, \qquad t_3=0.03D+t_1+4.9\text{ mm}$$

$$R=0.1\left(\frac{\pi}{4}D^2 p\right)=p_b D l, \qquad \frac{\pi}{4}D^2 p=p_{b1}d_0(0.45D), \qquad M_{\text{pin}}=\frac{PD}{8}$$

- $m$ in $\text{kg/(BP}\cdot\text{s)}$ (divide $\text{kg/(BP}\cdot\text{h)}$ by 3600); $H$ in W gives $t_H$ in m. Cast iron: $k=46.6$, $T_C-T_E=220\ ^\circ\text{C}$; aluminium: $k=174.75$, $T_C-T_E=75\ ^\circ\text{C}$.
- $t_2=0.7t_1$ to $t_1$ ($\ge D/(10n_R)$); $b_1=t_H$ to $1.2t_H$; $l=0.65D$ to $0.8D$; $d_i=0.6d_0$; $p_{b1}=25\text{ N/mm}^2$.

### Connecting rod

![[15.14-04-i-section.webp|420]]
*Standard connecting-rod I-section ($B=4t$, $H=5t$, thickness $t$). Khurmi Fig. 32.13, p. 1152.*

$$W_B=F_L\times FS=\frac{\sigma_c A}{1+a(L/k_{xx})^2}, \qquad A=11t^2, \qquad I_{xx}=\frac{419}{12}t^4, \qquad k_{xx}=1.78t$$

$$F_I=m_R\omega^2 r\left(1+\frac{r}{l}\right)=n_b\frac{\pi}{4}d_{cb}^2\sigma_t, \qquad M_C=\frac{F_I x}{6}, \qquad M_{\max}=\frac{m\omega^2 r l}{9\sqrt{3}}$$

- X-X hinged ($L=l$) governs; Y-Y fixed ($L=l/2$). Taper: $H_1=1.1H$ to $1.25H$, $H_2=0.75H$ to $0.9H$.
- Bearings: $F_L=d,l_b,p_b$. Cap bolts ($n_b=2$): $d_b=d_{cb}/0.84$; $x=d_c+6+d_b+3\text{ mm}$; $t_c=\sqrt{6M_C/(l_c\sigma_b)}$. Whipping: total mass $m=Al\rho$, $Z_{xx}=13.97t^3$.

### Crankshaft (centre and side)

![[15.14-06-crank-max-twisting-moment.webp|420]]
*Centre crankshaft at max torque: rod thrust $F_Q$ resolved into $F_T$ and $F_R$. Khurmi Fig. 32.17, p. 1166.*

$$\sin\phi=\frac{\sin\theta}{l/r}, \qquad F_Q=\frac{F_P}{\cos\phi}, \qquad F_T=F_Q\sin(\theta+\phi), \qquad F_R=F_Q\cos(\theta+\phi)$$

$$M_C=H_1 b_2=\frac{\pi}{32}d_c^3\sigma_b\ \text{(DC)}, \qquad T_e=\sqrt{M^2+T^2}=\frac{\pi}{16}d^3\tau\ \text{(max torque)}$$

- Centre web: $t=0.65d_c+6.35\text{ mm}$, $w=1.125d_c+12.7\text{ mm}$, $\tau=4.5T/(wt^2)$; bearing 2 $p_b=5$ to $8\text{ N/mm}^2$.
- Side crankpin: cantilever arm $0.75l_c$, $M=0.75F_P l_c$; bearing 1 $M=F_P(0.75l_c+t+0.5l_1)$. Keep larger diameter from DC and max torque.

### Valve gear, rocker arm, and valve spring

![[15.14-09-poppet-valve.webp|420]]
*Poppet valve anatomy and conical seat at angle $\alpha$ in port $d_p$. Khurmi Figs. 32.21-32.22, p. 1191.*

![[15.14-10-rocker-arm.webp|420]]
*Exhaust rocker arm (first-class lever) with I-section arm and pins. Khurmi Fig. 32.24, p. 1193.*

$$a_p v_p=a,v, \qquad t=k,d_p\sqrt{\frac{p}{\sigma_b}}, \qquad h=\frac{d_p}{4\cos\alpha}, \qquad d_s=\frac{d_p}{8}+6.35\text{ mm}$$

$$F_e=P+F_s+F_a, \qquad R_F=\sqrt{F_e^2+F_c^2-2F_e F_c\cos\theta}, \qquad M_{\text{roller}}=\frac{5}{24}F_c l_2$$

$$W=F_s+h,s, \qquad K=\frac{4C-1}{4C-4}+\frac{0.615}{C}, \qquad \tau=K\frac{8WC}{\pi d^2}$$

- $v=2LN/60$; $k=0.42$ (steel), $0.54$ (cast iron). With downward valve weight $w=m_v g$: $P=\frac{\pi}{4}d_v^2 p_c+w$, $F_s=\frac{\pi}{4}d_v^2 p_s-w$, $F_a=m_v a+w$.
- Pins: $R=d,l,p_b$ ($l=1.25d$), checked in double shear and bending. Rocker I-section: $Z=12.33t^3$ at $M=F_e(L_{\text{arm}}-D_1/2)$.

## 3. Worked answers

### 1. Cylinder, head, and studs (Khurmi Ex. 32.1)

Given: 4-stroke diesel, $BP=5\text{ kW}$, $N=1200\text{ rpm}$, $p_m=0.35\text{ N/mm}^2$, $\eta_m=80\%$, $l=1.5D$, $p=9p_m$, $\sigma_c=42\text{ MPa}$, $\sigma_t=65\text{ MPa}$.

$IP=5000/0.80=6250\text{ W}$, $\quad n=1200/2=600\text{ min}^{-1}$ $6250=0.35(1.5D/1000)(\tfrac{\pi}{4}D^2)(600/60)\implies D=114.9\to\boxed{115\text{ mm}}$ $l=1.5(115)=172.5\text{ mm}$, $\quad L=1.15(172.5)=198.4\to\boxed{200\text{ mm}}$ $p=9(0.35)=3.15\text{ N/mm}^2$, $\quad t_h=115\sqrt{0.1(3.15)/42}=9.96\to\boxed{10\text{ mm}}$ $F_{\text{gas}}=\tfrac{\pi}{4}(115)^2(3.15)=32,719\text{ N}$[^1]; take $n_s=6$ ($5.15$ to $6.30$) $d_c=\sqrt{32,719/[6(\tfrac{\pi}{4})(65)]}=10.33\text{ mm}$, $\quad d=10.33/0.84=12.30\to\boxed{14\text{ mm}}$ $D_p=115+3(14)=157\text{ mm}$, $\quad p_s=\pi(157)/6=82.2\text{ mm}$ (in $71.1$ to $106.6\text{ mm}$, safe)

### 2. Cast-iron trunk piston (Khurmi Ex. 32.2)

Given: 4-stroke, $D=100\text{ mm}$, $l=125\text{ mm}$, $p=5\text{ N/mm}^2$, $p_m=0.75\text{ N/mm}^2$, $\eta_m=80\%$, $m=0.15\text{ kg/(BP}\cdot\text{h)}$, $HCV=42,000\text{ kJ/kg}$, $N=2000\text{ rpm}$, $\sigma_t=38\text{ MPa}$, $p_w=0.035\text{ N/mm}^2$, $\sigma_{t,\text{ring}}=90\text{ MPa}$, $p_b=0.45\text{ N/mm}^2$, $p_{b1}=25\text{ N/mm}^2$.

$t_{H,\text{str}}=\sqrt{3(5)(100)^2/[16(38)]}=15.71\to\boxed{16\text{ mm}}$ $IP=0.75(0.125)(\tfrac{\pi}{4}100^2)(1000)/60=12.27\text{ kW}$, $\quad BP=0.80(12.27)=9.82\text{ kW}$ $H=0.05(42,000)(0.15/3600)(9.82)(1000)=859\text{ W}$, $\quad t_{H,\text{heat}}=859/[12.56(46.6)(220)]=6.67\text{ mm}<16\text{ mm}$ $t_1=100\sqrt{3(0.035)/90}=3.42\to\boxed{3.4\text{ mm}}$, $\quad t_3=0.03(100)+3.4+4.9=\boxed{11.3\text{ mm}}$ $P=\tfrac{\pi}{4}(100)^2(5)=39,270\text{ N}$, $\quad R=3927\text{ N}$, $\quad l_{\text{skirt}}=3927/(0.45\times 100)=87.3\to\boxed{90\text{ mm}}$ $d_0=39,270/[25(45)]=34.91\to\boxed{35\text{ mm}}$, $\quad d_i=0.6(35)=\boxed{21\text{ mm}}$ ($\sigma_b=134.0\text{ MPa}<140\text{ MPa}$)

### 3. Connecting rod (Khurmi Ex. 32.3)

Given: $N=1800\text{ rpm}$, $p=3.15\text{ N/mm}^2$, $D=100\text{ mm}$, $m_R=2.25\text{ kg}$, $l=380\text{ mm}$, $r=95\text{ mm}$, $FS=6$, $\sigma_c=320\text{ MPa}$, $a=1/7500$, $l_c/d_c=1.3$ ($10\text{ N/mm}^2$), $l_p/d_p=2$ ($15\text{ N/mm}^2$), $\sigma_{t,\text{bolt}}=60\text{ MPa}$, $\sigma_{b,\text{cap}}=80\text{ MPa}$, $\rho=8000\text{ kg/m}^3$.

$F_L=\tfrac{\pi}{4}(100)^2(3.15)=24,740\text{ N}$, $\quad W_B=6(24,740)=148,440\text{ N}$ $148,440=3520t^2/[1+(380/1.78t)^2/7500]\implies t=6.90\to\boxed{7\text{ mm}}$ ($B=28\text{ mm}$, $H=35\text{ mm}$) $d_c=\sqrt{24,740/13}=43.62\to\boxed{44\text{ mm}}$ ($l_c=58\text{ mm}$); $\quad d_p=\sqrt{24,740/30}=28.72\to\boxed{29\text{ mm}}$ $\omega=2\pi(1800)/60=188.50\text{ rad/s}$, $\quad F_I=2.25(188.50)^2(0.095)(1+95/380)=9493\text{ N}$ $d_{cb}=\sqrt{9493/[2(\tfrac{\pi}{4})(60)]}=10.04\text{ mm}$, $\quad d_b=10.04/0.84=11.95\to\boxed{12\text{ mm}}$ $x=44+6+12+3=65\text{ mm}$, $\quad M_C=9493(65)/6=102,844\text{ N}\cdot\text{mm}$, $\quad t_c=\sqrt{6(102,844)/(58\times 80)}=\boxed{11.5\text{ mm}}$ $m=11(0.007)^2(0.38)(8000)=1.639\text{ kg}$, $\quad M_{\max}=1.639(188.50)^2(0.095)(0.38)/(9\sqrt{3})=134.8\text{ N}\cdot\text{m}$[^2] $\sigma_{\text{whip}}=134,800/[13.97(7)^3]=\boxed{28.1\text{ MPa}}<80\text{ MPa}$ (safe)

### 4. Centre crankshaft (Khurmi Ex. 32.4)

Given: $D=400\text{ mm}$, $r=300\text{ mm}$, $p=2.5\text{ N/mm}^2$, $p'=1\text{ N/mm}^2$ at $\theta=35^\circ$, $l/r=5$, $W=50\text{ kN}$, $T_1+T_2=6.5\text{ kN}$, $b_1=b_2=c_1=c_2=400\text{ mm}$, pin $\sigma_b=75\text{ MPa}$, $p_b=10\text{ N/mm}^2$, shaft $\sigma_b=42\text{ MPa}$, $\tau=35\text{ MPa}$.

DC: $F_P=314.16\text{ kN}$, $H_1=157.08\text{ kN}$, $M_C=62.83\text{ kN}\cdot\text{m}\implies d_c=\boxed{205\text{ mm}}$, $l_c=\boxed{155\text{ mm}}$ Web: $t=0.65(205)+6.35\to\boxed{140\text{ mm}}$, $\quad w=1.125(205)+12.7\to\boxed{245\text{ mm}}$ Flywheel DC: $M_S=\sqrt{10^2+1.3^2}=10.08\text{ kN}\cdot\text{m}\implies d_s=135\text{ mm}$ Max torque: $F_P'=125.66\text{ kN}$, $\phi=6.59^\circ$, $F_Q=126.50\text{ kN}$, $F_T=83.96\text{ kN}$, $T_S=25.19\text{ kN}\cdot\text{m}$ $T_e=\sqrt{10.08^2+25.19^2}=27.13\text{ kN}\cdot\text{m}\implies d_s=[16(27.13\times 10^6)/(\pi\times 35)]^{1/3}=158.1\to\boxed{160\text{ mm}}$

### 5. Poppet valve and exhaust rocker arm (Khurmi Ex. 32.6 & 32.7)

*Valve:* $d_p=60\text{ mm}$, $p=4\text{ N/mm}^2$, $\sigma_b=46\text{ MPa}$, $\alpha=30^\circ$, $k=0.42$. $t=0.42(60)\sqrt{4/46}=\boxed{7.5\text{ mm}}$, $\quad d_s=60/8+6.35=\boxed{14\text{ mm}}$, $\quad h=60/(4\cos 30^\circ)=\boxed{17.4\text{ mm}}$

*Rocker arm and spring:* 4-stroke, $N=1500\text{ rpm}$, $d_v=80\text{ mm}$, $h=25\text{ mm}$, $m_v=0.4\text{ kg}$, cam $110^\circ$, $p_c=0.4\text{ N/mm}^2$, $p_s=0.02\text{ N/mm}^2$, arms $180\text{ mm}$ at $135^\circ$, SHM, fulcrum $p_b=5\text{ N/mm}^2$, arm $\sigma_b=70\text{ MPa}$, spring $s=10\text{ N/mm}$, $C=8$, $\tau=420\text{ MPa}$. $w=3.92\text{ N}$, $P=2014.5\text{ N}$, $F_s=96.6\text{ N}$, $N_{\text{cam}}=750\text{ rpm}$, $t=0.024\text{ s}$, $a=856.7\text{ m/s}^2$, $F_a=346.6\text{ N}$ $F_e=2014.5+96.6+346.6=2457.8\to\boxed{2460\text{ N}}$[^3], $\quad R_F=\sqrt{2(2460)^2(1-\cos 135^\circ)}=\boxed{4545\text{ N}}$ $d_1=\sqrt{4545/(1.25\times 5)}=26.97\to\boxed{30\text{ mm}}$ ($l_1=37.5\text{ mm}$); $\quad M_{\text{arm}}=2460(150)\implies t=\boxed{8\text{ mm}}$ $W=96.6+25(10)=346.6\text{ N}$, $K=1.184\implies d_{\text{wire}}=\sqrt{1.184(8)(346.6)(8)/(\pi\times 420)}=4.46\to\boxed{4.47\text{ mm}}$

## 4. Traps

- **Four-stroke factor of 2:** Divide crank speed by 2 for both $n=N/2$ and $N_{\text{cam}}=N/2$; skipping it doubles $IP$ and quadruples valve acceleration.
- **Cylinder length vs. stroke:** Add 15% clearance ($L=1.15,l$), and enter stroke $l$ in metres in $IP=p_m l A n/60$.
- **Piston crown checks:** Compute $t_H$ by strength and heat flow and adopt the larger; divide fuel rate in $\text{kg/(BP}\cdot\text{h)}$ by 3600 and enter $H$ in watts.
- **Connecting-rod buckling planes:** Hinged about X-X ($L=l$) and fixed about Y-Y ($L=l/2$); standard I-section ($I_{xx}/I_{yy}=3.20$) fails about X-X.
- **Big-end cap bolts:** Sized for tensile reciprocating inertia at TDC on the exhaust stroke, never combustion compression.
- **Whipping timing and mass:** Check whipping separately ($65^\circ$ to $70^\circ$, not TDC) using total rod mass $m=Al\rho$, not mass per metre.
- **Crankshaft pressure swap:** Use peak pressure $p$ at dead centre, reduced pressure $p'$ at max torque, and keep the larger diameter at every section.
- **Valve weight signs:** Subtract $w$ from suction force $F_s$, but add $w$ to back pressure $P$ and acceleration force $F_a$.
- **Valve materials and closure:** Silchrome steel for exhaust valves, nickel-chromium steel for inlet valves; the valve spring closes the valve.

[^1]: Khurmi prints $32,702\text{ N}$ from intermediate rounding; both yield $d=12.30\text{ mm}$ ($14\text{ mm}$ adopted).

[^2]: Khurmi prints $51.3\text{ N}\cdot\text{m}$ and $10.7\text{ MPa}$ by putting total mass $1.64\text{ kg}$ into a mass-per-metre form ($l^2$); total mass $m$ in $m\omega^2 r l/(9\sqrt{3})$ gives $134.8\text{ N}\cdot\text{m}$ and $28.1\text{ MPa}$.

[^3]: Unrounded $t=0.02444\text{ s}$ gives $a=825.9\text{ m/s}^2$ and $F_e=2445\text{ N}$; all adopted sizes stay unchanged.
