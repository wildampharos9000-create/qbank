---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Machine Design 2
topic: "Bearings & lubrication"
drill: md2-sliding-bearings
board-subject: MD
tags:
  - machine-design-2
  - reviewer
  - bearings
  - lubrication
---

# Sliding Contact Bearings - Reviewer

> [!abstract] What this lesson asks for
> - Classify bearings by load direction, contact nature, shape, and film regime, and state Reynolds' conditions for wedge and squeeze films.
> - Recall bearing material limits, babbit-on-steel construction, viscosity conversions (Pa·s, cP, reyn, Saybolt), and oil thermal points.
> - Compute journal geometry ($c$, $c_1$, $\varepsilon$, $h_0$), Petroff torque/friction (US/SI), $p$, $ZN/p$, McKee $\mu$, critical pressure, and Sommerfeld number.
> - Run the thermal balance ($Q_g$ vs. $Q_d$), size cooling oil flow, and solve safe speed or safe load.
> - Size plummer-block caps, deflection, and bolts, place oil grooves safely, and compute footstep and collar thrust load, torque, and power loss.

Full treatment, derivations, and every worked step: [[Sliding Contact Bearings]].

## 1. Terms

- **Radial vs. thrust bearing**: Radial carries load perpendicular to the shaft axis; thrust carries load along the shaft axis.
- **Sliding vs. rolling bearing**: Sliding (plain) bearings separate the shaft neck (**journal**) from a stationary bush with a fluid film; rolling (antifriction) bearings place hardened balls or rollers between races. Sliding bearings handle heavy shock, run quietly at high speed, and split around crankshafts; rolling bearings give lower starting friction and shorter axial length.
- **Sliding bearings by shape**: Slipper or guide bearings slide along a straight line (crossheads). Journal or sleeve bearings slide along a circle: **full** ($360^\circ$, load in any radial direction), **partial** ($\le 180^\circ$, typically $120^\circ$, lower drag for one-way loads), and **fitted** (partial with zero clearance, $D=d$). Full and partial bearings are **clearance bearings**.

![[15.10-02-journal-types.webp|420]]
*Fig. 26.3. (a) Full, (b) partial, and (c) fitted journal bearings. (Khurmi Ch. 26, p. 964)*

- **Film regimes**: **Thick film (hydrodynamic)** separates surfaces completely by shaft rotation; **thin film (boundary)** permits intermittent asperity contact during starts, stops, or overload; **zero film** runs dry (carbon-graphite, nylon, PTFE); **hydrostatic** uses an external pump to float heavy loads even at zero speed.
- **Wedge vs. squeeze film**: **Wedge film** drags viscous oil into a converging gap by continuous rotation under steady load. **Squeeze film** cushions reversing or dynamic loads (IC engine wrist pins) because trapped oil takes finite time to squeeze out, even without continuous rotation.
- **Reynolds' four thick-film conditions**: (1) continuous oil supply, (2) relative tangential motion, (3) small inclination forming a converging wedge, and (4) resultant oil pressure aligned with external load. Classical theory assumes Newtonian incompressible oil, constant viscosity, uniform cross-film pressure, and zero side leakage.

![[15.10-03-wedge-film.webp|420]]
*Fig. 26.4. Wedge film journal bearing: (a) at rest, (b) slow speed, (c) high speed. (Khurmi Ch. 26, p. 966)*

- **Bearing materials**: Liners are softer than the steel journal so grit or oil starvation scores the sleeve rather than the shaft. Key properties: compressive strength, fatigue strength, **conformability** (yields to shaft deflection), **embeddability** (absorbs grit), bondability, corrosion resistance, high thermal conductivity, and low thermal expansion.
  - **Babbit** (tin- or lead-base): poor fatigue strength alone, excellent embeddability and anti-scoring; bonded $0.05$ to $0.15\text{ mm}$ thick on a steel shell; max $7$ to $14\text{ MPa}$.
  - **Gun metal**: $10\text{ MPa}$ max. **Phosphor bronze**: $14\text{ MPa}$ max. **Cast iron**: $3.5\text{ MPa}$ max, $40\text{ m/min}$ max. **Silver**: highest fatigue strength (aircraft engines). **Rubber**: water-lubricated stern tubes and vertical pumps.
- **Lubricant properties**: **Oiliness** is the joint oil-metal property forming an adsorbed boundary film. **Viscosity index (VI)** measures resistance to thinning with temperature (high VI thins slowly). Order for any oil: **pour point** (lowest flow temperature) $<$ **flash point** (momentary flash) $<$ **fire point** (continuous burning).
- **Housings and oil grooves**: **Solid** bearings require endwise assembly with no wear adjustment; **bushed** bearings use a replaceable brass or gun-metal sleeve; **split bearings (plummer blocks)** split horizontally with removable **shims** for wear take-up and **snugs** or octagonal seats to stop brass rotation. Cut axial oil grooves only in the **unloaded zone** with chamfered edges, never across the high-pressure load zone.
- **Thrust bearings**: **Footstep (pivot)** supports a vertical shaft end (counter-bored or stacked alternating steel/bronze discs); **collar** uses integral collars on a through-shaft; **pivoted-segment (Michell / Kingsbury)** uses tilting pads to build a converging oil wedge.

>
> [!tip] Quick fact Dry **Teflon (PTFE)**: $\mu\approx 0.04$ up to $315\ ^\circ\text{C}$. Dry **nylon**: $\mu\approx 0.15$ up to $120\ ^\circ\text{C}$. Mineral oil density at $15.5\ ^\circ\text{C}$: $860$ to $950\text{ kg/m}^3$ ($SG\approx 0.90$).

## 2. Formulas

Units unless noted: Khurmi SI uses $Z$ in $\text{kg/(m}\cdot\text{s)}$ ($\text{Pa}\cdot\text{s}$), $N$ in $\text{r.p.m.}$, $p$ in $\text{N/mm}^2$ ($\text{MPa}$), $W$ in $\text{N}$, and diametral $c$ in $\text{mm}$; convert $d,l$ to $\text{m}$ in $V$ and $Q_d$. Petroff uses consistent SI ($\text{Pa}\cdot\text{s}$, $\text{rps}$, $\text{Pa}$, $\text{m}$) or US ($\text{reyn}$, $\text{rps}$, $\text{psi}$, $\text{in.}$) with radial $c_r$.

### Viscosity and journal geometry

$$\tau=Z\frac{V}{h}, \qquad Z=\rho\nu, \qquad Z=SG\left(0.000,22,S-\frac{0.18}{S}\right)\ \text{kg/(m}\cdot\text{s)}$$

- Conversions: $1\text{ Pa}\cdot\text{s}=10\text{ P}=1000\text{ cP}$; $1\text{ reyn}=1\text{ lbf}\cdot\text{s/in}^2\approx 6.9\times 10^6\text{ cP}\approx 6895\text{ Pa}\cdot\text{s}$; $Z_{\text{cP}}=SG\times\nu_{\text{cSt}}$.
- Specific gravity: $SG_t=SG_{60}-0.000,35(t_{^\circ\text{F}}-60)=SG_{15.5}-0.000,657(t_{^\circ\text{C}}-15.5)$.

![[15.10-06-journal-terms.webp|420]]
*Fig. 26.7. Hydrodynamic journal bearing geometry: journal center $O$, bearing center $O'$, eccentricity $e$, and minimum film thickness $h_0$. (Khurmi Ch. 26, p. 973)*

$$c=D-d, \qquad c_1=\frac{c}{2}, \qquad \varepsilon=\frac{e}{c_1}=1-\frac{h_0}{c_1}=1-\frac{2h_0}{c}, \qquad p=\frac{W}{ld}$$

- Default minimum film thickness: $h_0\approx c/4$ ($\varepsilon=0.50$). Classes: **short** ($l/d<1$), **square** ($l=d$), **long** ($l/d>1$).

### Petroff, McKee, critical pressure, and Sommerfeld

![[15.10-07-friction-vs-zn-p.webp|420]]
*Fig. 26.8. Variation of the coefficient of friction with $ZN/p$ (Stribeck / McKee curve). (Khurmi Ch. 26, p. 975)*

$$T_f=\frac{4\pi^2\mu r^3Ln_s}{c_r}, \qquad f=2\pi^2\left(\frac{\mu n_s}{p}\right)\left(\frac{r}{c_r}\right), \qquad S=\frac{\mu n_s}{p}\left(\frac{r}{c_r}\right)^2$$

$$\mu=\frac{33}{10^8}\frac{ZN}{p}\frac{d}{c}+k, \qquad p_{\text{crit}}=\frac{ZN}{4.75\times 10^6}\left(\frac{d}{c}\right)\left(\frac{l}{d+l}\right), \qquad \frac{ZN}{p}\left(\frac{d}{c}\right)^2=14.3\times 10^6$$

- End-leakage $k=0.002$ for $0.75\le l/d\le 2.8$. Bearing modulus $K=(ZN/p)_{\text{min}}$ (point A); design $ZN/p\ge 3K$ (steady) and $\ge 15K$ (impact).

### Heat balance, bearing cap, and thrust bearings

![[15.10-13-heat-balance.webp|420]]
*Thermal path from oil film ($t_0$) through bearing housing ($t_b$) to ambient air ($t_a$), with excess heat removed by cooling oil. (Khurmi Ch. 26, p. 978)*

$$Q_g=\mu WV\ \left(V=\frac{\pi dN}{60}\right), \qquad Q_d=Cld(t_b-t_a), \qquad t_b-t_a=\frac{1}{2}(t_0-t_a), \qquad Q_t=mS\Delta t$$

- Lasche $C$: $140$ to $420\text{ W/(m}^2\cdot{}^\circ\text{C)}$ (unventilated); $490$ to $1400$ (well-ventilated). Oil $S=1840$ to $2100\text{ J/(kg}\cdot{}^\circ\text{C)}$. Keep $t_0\le 60\ ^\circ\text{C}$ ($82\ ^\circ\text{C}$ max in steam turbines).
- Plummer-block cap (bolt span $a$, $n$ bolts; limit $\delta\le 0.025\text{ mm}$; replace $l$ with $l-d_o$ for central oil hole):

$$t=\sqrt{\frac{3Wa}{2l\sigma_b}}, \qquad \delta=\frac{Wa^3}{4Elt^3}, \qquad \frac{\pi}{4}d_c^2\sigma_t=\frac{4W}{3n}$$

![[15.10-10-footstep-bearing.webp|420]]
*Fig. 26.14. Footstep bearings: (a) counter-bored shaft end, (b) pile of alternating steel and bronze discs. (Khurmi Ch. 26, p. 989)*

- Footstep and collar thrust bearings (uniform pressure; solid footstep sets $r=0$, $n=1$):

$$p=\frac{W}{n\pi(R^2-r^2)}, \qquad T=\frac{2}{3}\mu W\frac{R^3-r^3}{R^2-r^2}, \qquad P=\frac{2\pi NT}{60}$$

- Typical $\mu$: footstep $\approx 0.015$; collar $\approx 0.03$ to $0.05$. Collar proportions: $D=1.4d$ to $1.8d$, thickness $d/6$, spacing $d/3$.

## 3. Worked answers

### 1. Safe load from Sommerfeld number (Khurmi Ex. 26.6)

Given: $d=60\text{ mm}$, $l=90\text{ mm}$, $N=450\text{ r.p.m.}$, $Z=0.06\text{ kg/(m}\cdot\text{s)}$, $c=0.1\text{ mm}$. $$\frac{ZN}{p}\left(\frac{d}{c}\right)^2=14.3\times 10^6 \implies \frac{(0.06)(450)}{p}\left(\frac{60}{0.1}\right)^2=14.3\times 10^6$$ $$p=\frac{9.72\times 10^6}{14.3\times 10^6}=0.6797\text{ N/mm}^2$$ $$W=pld=(0.6797\text{ N/mm}^2)(90\text{ mm})(60\text{ mm})=\boxed{3670.5\text{ N}}$$ [^1]

### 2. Petroff's equation in US units (AERC / Llovido)

Given: $D=3.0\text{ in.}$ ($r=1.5\text{ in.}$), $L=4.5\text{ in.}$, $c_r=0.0015\text{ in.}$, $W=1200\text{ lbf}$, $N=1200\text{ r.p.m.}$ ($n_s=20\text{ rps}$), $\mu=2.5\times 10^{-6}\text{ reyn}$. $$p=\frac{1200\text{ lbf}}{(4.5\text{ in.})(3.0\text{ in.})}=\boxed{88.89\text{ psi}}, \qquad S=\frac{(2.5\times 10^{-6})(20)}{88.89}\left(\frac{1.5}{0.0015}\right)^2=\boxed{0.5625}$$ $$T_f=\frac{4\pi^2(2.5\times 10^{-6})(1.5)^3(4.5)(20)}{0.0015}=\boxed{19.99\text{ lbf}\cdot\text{in.}}$$ $$f=2\pi^2\left(\frac{2.5\times 10^{-6}\times 20}{88.89}\right)(1000)=\boxed{0.0111}, \qquad \text{hp}=\frac{2\pi(19.99)(1200)}{12\times 33,000}=\boxed{0.3805\text{ hp}}$$

### 3. Thermal balance and cooling oil (Khurmi Ex. 26.1)

Given: $W=20,000\text{ N}$, $N=900\text{ r.p.m.}$, $d=100\text{ mm}$, $l/d=1.6$, $c/d=0.0013$, $Z=0.017\text{ kg/(m}\cdot\text{s)}$ at $t_0=55\ ^\circ\text{C}$, $t_a=15.5\ ^\circ\text{C}$, $C=1232\text{ W/(m}^2\cdot{}^\circ\text{C)}$, $S=1900\text{ J/(kg}\cdot{}^\circ\text{C)}$, $\Delta t=10\ ^\circ\text{C}$. $$l=160\text{ mm}, \qquad p=\frac{20,000\text{ N}}{(160\text{ mm})(100\text{ mm})}=1.25\text{ N/mm}^2, \qquad \frac{ZN}{p}=\frac{(0.017)(900)}{1.25}=12.24>K=9.33$$ $$\mu=\frac{33}{10^8}(12.24)\left(\frac{1}{0.0013}\right)+0.002=0.005107$$ $$V=\frac{\pi(0.10\text{ m})(900)}{60}=4.712\text{ m/s}, \qquad Q_g=(0.005107)(20,000\text{ N})(4.712\text{ m/s})=\boxed{481.3\text{ W}}$$ $$t_b-t_a=\frac{1}{2}(55-15.5)=19.75\ ^\circ\text{C}, \qquad Q_d=(1232)(0.16\text{ m})(0.10\text{ m})(19.75\ ^\circ\text{C})=\boxed{389.3\text{ W}}$$ $$m=\frac{481.3-389.3}{(1900)(10)}=0.004843\text{ kg/s}=\boxed{0.291\text{ kg/min}}$$ [^2]

### 4. Maximum safe speed (Khurmi Ex. 26.5)

Given: $d=50\text{ mm}$, $l=80\text{ mm}$, $W=2800\text{ N}$, radial $c_1=0.05\text{ mm}$, $Z=0.021\text{ kg/(m}\cdot\text{s)}$, $Q_d=80\text{ W}$. $$c=2c_1=0.10\text{ mm}, \qquad \frac{d}{c}=500, \qquad p=\frac{2800\text{ N}}{(80\text{ mm})(50\text{ mm})}=0.70\text{ N/mm}^2$$ $$\mu=\frac{33}{10^8}\left(\frac{0.021,N}{0.70}\right)(500)+0.002=4.95\times 10^{-6},N+0.002$$ $$WV=(2800\text{ N})\frac{\pi(0.05\text{ m})N}{60}=7.3304,N\text{ W}$$ $$Q_g=(4.95\times 10^{-6},N+0.002)(7.3304,N)=80 \implies 3.629\times 10^{-5},N^2+0.01466,N-80=0$$ $$N=\frac{-0.01466+\sqrt{0.01466^2+4(3.629\times 10^{-5})(80)}}{2(3.629\times 10^{-5})}=\boxed{1296.5\text{ r.p.m.}}$$ [^3]

### 5. Plummer-block cap and bolts (Khurmi Ex. 26.7)

Given: $l=120\text{ mm}$, $a=150\text{ mm}$, $W=16.5\text{ kN}$, $n=4$ bolts, $\sigma_b=15\text{ MPa}$, $\sigma_t=35\text{ MPa}$, $E=110\text{ kN/mm}^2$. $$t=\sqrt{\frac{3(16,500\text{ N})(150\text{ mm})}{2(120\text{ mm})(15\text{ N/mm}^2)}}=45.41\text{ mm}\implies\boxed{46\text{ mm}}$$ $$\frac{\pi}{4}d_c^2(35\text{ N/mm}^2)=\frac{4}{3}\left(\frac{16,500\text{ N}}{4}\right)=5500\text{ N}\implies d_c=\boxed{14.14\text{ mm}}$$ $$\delta=\frac{(16,500\text{ N})(150\text{ mm})^3}{4(110\times 10^3\text{ N/mm}^2)(120\text{ mm})(46\text{ mm})^3}=\boxed{0.0108\text{ mm}}<0.025\text{ mm}\ \text{(safe)}$$ [^4]

### 6. Multi-collar thrust bearing (Khurmi Ex. 26.10)

Given: $d=300\text{ mm}$ ($r=150\text{ mm}$), $D=1.4d=420\text{ mm}$ ($R=210\text{ mm}$), $W=200\text{ kN}$, $N=75\text{ r.p.m.}$, $\mu=0.05$, $p=0.3\text{ N/mm}^2$. $$n=\frac{200,000\text{ N}}{(0.3\text{ N/mm}^2)\pi(210^2-150^2)\text{ mm}^2}=9.82\implies\boxed{10\text{ collars}}$$ $$T=\frac{2}{3}(0.05)(200,000\text{ N})\frac{210^3-150^3}{210^2-150^2}=1816.7\text{ N}\cdot\text{m}$$ $$P=\frac{2\pi(75)(1816.7\text{ N}\cdot\text{m})}{60}=\boxed{14.27\text{ kW}}, \qquad H=14.27(60)=\boxed{856.1\text{ kJ/min}}$$

## 4. Traps

- **Radial vs. diametral clearance**: McKee and Khurmi's Sommerfeld number require diametral clearance $c=2c_1$; plugging radial $c_1$ doubles the hydrodynamic friction term. Petroff uses radial $c_r$ and rps ($n_s=N/60$).
- **Heat-balance units**: Convert $l$ and $d$ to **metres** in $Q_d=Cld(t_b-t_a)$ and $V=\pi dN/60$, and include the $\tfrac{1}{2}$ in $t_b-t_a=\tfrac{1}{2}(t_0-t_a)$, while keeping $p$ in $\text{N/mm}^2$ inside McKee.
- **Cooling oil basis**: Check whether the question sizes oil for excess heat $Q_g-Q_d$ (Khurmi Ex. 26.1) or total heat $Q_g$ (Khurmi Ex. 26.3).
- **Viscosity conversions**: Divide $\text{cP}$ by $1000$ for $\text{kg/(m}\cdot\text{s)}$; $1\text{ reyn}\approx 6.9\times 10^6\text{ cP}$. Viscosity drops as temperature rises.
- **Bearing modulus $K$**: Operating at point A risks seizure on any load surge or speed dip; keep $ZN/p\ge 3K$ ($15K$ under shock).
- **Oil grooves**: Never cut a groove across the high-pressure load zone; place chamfered axial grooves only in the unloaded zone.
- **Thrust torque and collar count**: Use the uniform-pressure $\tfrac{2}{3}$ formula, not the uniform-wear mean-radius approximation $\mu W(R+r)/2$. Adding collars lowers $p$ without changing $T$; round $n$ **up** to an integer.
- **Specific gravity slope**: Khurmi's $0.000,657/^\circ\text{C}$ applies to dimensionless specific gravity relative to $15.5\ ^\circ\text{C}$, not density in $\text{kg/m}^3$ (where the slope is $0.657\text{ kg/(m}^3\cdot{}^\circ\text{C)}$).

[^1]: Khurmi rounds $p$ to $0.68\text{ N/mm}^2$ and prints $W=3672\text{ N}$ (Ch. 26, p. 984).

[^2]: Khurmi rounds $\mu$ to $0.0051$ and prints $Q_g=480.7\text{ W}$ and $m=0.288\text{ kg/min}$ (Ch. 26, p. 980).

[^3]: Khurmi prints $N=1295\text{ r.p.m.}$ from intermediate rounding (Ch. 26, p. 984).

[^4]: Khurmi rounds bolt core diameter up to $14.2\text{ mm}$ (Ch. 26, p. 988).
