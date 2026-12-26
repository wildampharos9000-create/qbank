---
type: reviewer
area: Machine Design, Materials and Shop Practice
subject: Manufacturing and Industrial Processes
topic: "Casting & foundry"
drill: mfg-metal-casting-processes
board-subject: MD
tags:
  - manufacturing-and-industrial-processes
  - metal-casting
  - foundry
  - reviewer
---

# Metal Casting Processes - Reviewer

> [!abstract] What this lesson asks for
> - Compute melting energy, superheat, solidification time ($t_s$), mold constant ($C_m$), and modulus ($M=V/A$) via Chvorinov's rule.
> - Size tapered sprues against aspiration, compute filling time ($t_f$) and $Re$, and size risers by modulus and feed volume.
> - Apply the five pattern allowances and compute upward core buoyancy ($F_b$).
> - Identify molding sand ingredients, sand tests, expendable/permanent molds, die casting, and centrifugal speed ($N$).
> - Match melting furnaces, inoculation, inspection methods, and casting defects to causes and fixes.

Full treatment, derivations, and every worked step: [[Metal Casting Processes]].

## 1. Terms

- **Metal casting:** Primary forming process pouring molten metal into a mold cavity to solidify, not machining. Open molds expose the top to air; closed molds use a gating system.
- **Gray cast iron:** Most widely cast alloy (low $T_m$, high fluidity, damping, low cost). Graphite flake expansion during freezing gives it the least pattern shrinkage among common cast metals.
- **Superheat and fluidity:** Superheat is $\Delta T_s=T_p-T_m$. Fluidity is spiral-mold flow length. Pure metals and eutectics freeze at one temperature with a planar front (highest fluidity); wide-range alloys grow dendrites (mushy zone) that choke flow.

![[d4b-2-solidification-chvorinov.png|420]]
*Cooling curves and equal-volume Chvorinov solidification times. Groover, Ch. 10.*

- **Sand-mold anatomy:** A two-part flask splits at the parting line into **cope** (top) and **drag** (bottom), plus an optional **cheek**. The **gating system** comprises pouring basin/cup, tapered **sprue (downgate)**, sprue well, **runner**, and **ingate**; **vents** exhaust gas.
- **Gating ratios and risers:** Pressurized ($1:0.75:0.5$, choke at ingate) resists aspiration but raises entry speed; unpressurized ($1:2:2$, choke at sprue base) slows flow below entrainment ($\sim0.5\text{ m/s}$ Al, $\sim0.4\text{ m/s}$ Fe/steel). **Risers** feed solidification shrinkage ($M_{\text{riser}}>M_{\text{casting}}$): **open** risers exit the cope; **blind** risers use a dome vent for atmospheric pressure.

![[d4b-2-gating-riser-anatomy.png|420]]
*Two-part sand mold with gating, core/chaplet, risers, and vents. Groover, Ch. 10 and 11.*

- **Contraction stages:** (1) Liquid ($T_p\to T_L$, $0.5\text{ to }2\%$ vol., fed by sprue/riser); (2) solidification ($T_L\to T_S$, $2.5\text{ to }7\%$ vol., fed by riser; gray CI expands slightly); (3) solid thermal ($T_S\to T_o$, $1\text{ to }2.5\%$ linear, offset by pattern shrinkage).
- **Patterns and allowances:** Five allowances: **shrinkage** (gray CI $8\text{ to }10\text{ mm/m}$ or $1/10\text{ to }1/8\text{ in/ft}$; Al $13$; brass/bronze $15\text{ to }16$; cast steel $16\text{ to }21\text{ mm/m}$ or $3/16\text{ to }1/4\text{ in/ft}$; white CI $21$), **draft** ($0.5^\circ\text{ to }3^\circ$), **machining** ($1.5\text{ to }12\text{ mm}$), **distortion/camber**, and **shake** (negative). Wood patterns (saws, chisels) suit small runs; **metal** and match-plate patterns suit mass runs; **sweep patterns** form large symmetrical shapes (bells, cylinders).

![[d4b-2-shrinkage-patterns.png|420]]
*Specific volume contraction stages and pattern allowances. Groover, Ch. 10 and 11.*

- **Molding sand and cores:** Green sand (moist): **silica** ($85\text{ to }90\%$), **bentonite** ($4\text{ to }10\%$), **flour/paste/sea coal** ($1\text{ to }5\%$), **water** ($2\text{ to }5\%$). Dry sand is baked ($150\text{ to }300^\circ\text{C}$). **Permeability** peaks with coarse, rounded, uniform grains; **dilatometer** measures thermal expansion; collapsibility prevents hot tears. **Core prints** and metal **chaplets** resist upward core buoyancy.

![[d4b-2-expendable-molds.png|420]]
*Shell molding, investment tree, and core buoyancy with chaplets. Kalpakjian & Schmid, Ch. 11.*

### Expendable and permanent-mold processes

| Process | Mold / Pattern | Key Feature and Typical Use |
| :---- | :---- | :---- |
| **Shell** | Silica + phenolic resin on heated metal ($200\text{ to }260^\circ\text{C}$) | Smooth ($1.2\text{ to }3.8\ \mu\text{m}$); camshafts, valves |
| **Vacuum (V)** | Unbonded dry sand under vacuum + film | Zero binder/moisture, zero draft |
| **Lost-foam** | Dry sand around vaporized EPS foam | No parting line, draft, or cores |
| **Investment** | Fired ceramic shell over wax tree | Highest accuracy, no parting line; turbine blades |
| **Plaster** | Baked gypsum ($\text{CaSO}_4\cdot 2\text{H}_2\text{O}$) | Low-$T_m$ nonferrous only (Al, Mg, Zn, Cu; fails $>1{,}200^\circ\text{C}$) |
| **Ceramic (Shaw)** | Fired zircon/alumina/mullite slurry | High-precision steels, tool dies |
| **Permanent / slush** | Reusable steel/CI dies (semi adds sand core) | Slush inverts die after shell freezes for hollow Zn/Sn/Pb ornaments[^1] |
| **Die casting** | Steel dies, $7\text{ to }350\text{ MPa}$ ("metal-mold") | **Hot-chamber** ($7\text{ to }35\text{ MPa}$, Zn/Sn/Pb); **cold-chamber** ($14\text{ to }140\text{ MPa}$, Al/Mg/Cu) |
| **Squeeze / SSM** | Punch ($50\text{ to }140\text{ MPa}$) / mushy billet | Low porosity; near-forging Al/Mg parts |
| **Centrifugal** | Rotating mold ($G=60\text{ to }80$ horizontal true) | **True** (no core; pressure pipes); **semi** (wheels); **centrifuging** (small parts) |

![[d4b-2-permanent-centrifugal.png|420]]
*Hot vs. cold-chamber die casting and true centrifugal speed $N$ vs. $D_i$. Groover, Ch. 11.*

- **Furnaces, treatment, inspection:** **Cupola** (coke, limestone, tuyeres) melts gray CI continuously; **EAF** melts steels; **induction** gives clean stirred melts (steels, ductile iron, Cu, Al); **crucible** melts small nonferrous batches. **Inoculation** ($\text{FeSi}$ in gray CI) modifies microstructure and properties, preventing chill. Optical **spectrometer** checks chemistry (not NDT); casting NDT uses VT, PT, MT, UT, RT.
- **Defects:** **Misrun** (incomplete fill) and **cold shut** (unfused seam) from low superheat; **cold shot** (splash pellets); **shrinkage cavity** (unfed hot spot); **hot tear** (core restraint); **blowholes** (low permeability/moisture); **sand wash/scab** (erosion/steam); **mold/core shift** (loose pins/buoyancy).

![[d4b-2-furnaces-defects.png|420]]
*Cupola furnace zones and six common casting defects. Groover, Ch. 10 and 11; Kalpakjian & Schmid, Ch. 12.*

## 2. Formulas

**Melting energy and superheat** $$H=\rho V\left[c_s(T_m-T_o)+H_f+c_l(T_p-T_m)\right],\qquad \Delta T_s=T_p-T_m$$ $H$ heat ($\text{kJ}$), $\rho$ ($\text{kg/m}^3$), $V$ ($\text{m}^3$), $c_s,c_l$ ($\text{kJ/(kg}\cdot\text{K)}$), $H_f$ ($\text{kJ/kg}$), $T$ (${}^\circ\text{C}$ or $\text{K}$).

**Chvorinov's rule and riser modulus** $$t_s=C_m\left(\frac{V}{A}\right)^n=C_m M^n\quad(n=2),\qquad M=\frac{V}{A},\qquad M_{\text{riser}}\ge 1.20,M_{\text{casting}}$$ $M_{\text{sphere}}=r/3=D/6$, $M_{\text{cube}}=s/6$, $M_{\text{cyl (H=D, all faces)}}=D/6$; $C_m$ ($\text{s/cm}^2$ or $\text{min/in}^2$). Open riser usable feed: $V_{\text{usable}}=\eta_r V_r\ge \beta V_c$ ($\eta_r\approx 14\text{ to }20\%$).

**Gating hydraulics (Bernoulli and Continuity)** $$v=\sqrt{2gh},\qquad Q=A_1v_1=A_2v_2,\qquad A_1=A_2\sqrt{\frac{h_2}{h_1}},\qquad t_f=\frac{V_{\text{cavity}}}{Q},\qquad Re=\frac{\rho vd}{\mu}$$ $h$ head from pouring-cup free surface ($\text{m}$ or $\text{cm}$), $g=9.81\text{ m/s}^2=981\text{ cm/s}^2=32.174\text{ ft/s}^2$.

**Pattern allowances and core buoyancy** $$L_{\text{pattern}}=L_{\text{rough}}(1+s),\qquad \Delta\text{OD}_{\text{draft}}=2H\tan\theta,\qquad F_b=(\rho_{\text{metal}}-\rho_{\text{core}}),g,V_{\text{core}}$$

**True centrifugal casting** $$G=\frac{\omega^2 R}{g}=\frac{v^2}{gR},\qquad N=\frac{30}{\pi}\sqrt{\frac{gG}{R}}=\frac{30}{\pi}\sqrt{\frac{2gG}{D}}$$ $G$ ($60\text{ to }80$ horizontal), $\omega$ ($\text{rad/s}$), $N$ ($\text{rpm}$), $D=2R$ inner bore ($\text{m}$ or $\text{ft}$).

## 3. Worked answers

**1. Aluminum melting energy.** $m=12\text{ kg}$, $\rho=2{,}700\text{ kg/m}^3$, $T_o=25^\circ\text{C}$, $T_m=660^\circ\text{C}$, $T_p=760^\circ\text{C}$, $c_s=0.90$, $c_l=1.08\text{ kJ/(kg}\cdot\text{K)}$, $H_f=397\text{ kJ/kg}$. $$\Delta T_s=760-660=\boxed{100^\circ\text{C}}$$ $$q=0.90(660-25)+397+1.08(100)=1{,}076.50\text{ kJ/kg}$$ $$H=(12\text{ kg})(1{,}076.50\text{ kJ/kg})=\boxed{12{,}918\text{ kJ}\ (12.92\text{ MJ})}$$ $$V=\frac{12\text{ kg}}{2{,}700\text{ kg/m}^3}=4{,}444.4\text{ cm}^3,\qquad \frac{H}{V}=\frac{12{,}918\times 10^3\text{ J}}{4{,}444.44\text{ cm}^3}=\boxed{2{,}907\text{ J/cm}^3}$$

**2. Chvorinov's rule ($n=2$).** Cylinder ($D=7.5\text{ cm}$, $H=12.5\text{ cm}$, $t_s=155\text{ s}$); find $C_m$, plate $t_s$ ($20\times 15\times 2.5\text{ cm}$), and equal-volume sphere $t_s$. $$V_{\text{cyl}}=\frac{\pi(7.5)^2(12.5)}{4}=552.23\text{ cm}^3,\qquad A_{\text{cyl}}=\pi(7.5)(12.5)+\frac{\pi(7.5)^2}{2}=382.88\text{ cm}^2$$ $$M_{\text{cyl}}=\frac{552.23}{382.88}=1.4423\text{ cm},\qquad C_m=\frac{155\text{ s}}{(1.4423\text{ cm})^2}=\boxed{74.51\text{ s/cm}^2}$$ $$V_{\text{plate}}=750.0\text{ cm}^3,\qquad A_{\text{plate}}=775.0\text{ cm}^2,\qquad M_{\text{plate}}=0.96774\text{ cm}$$ $$t_{s,\text{plate}}=(74.510\text{ s/cm}^2)(0.96774\text{ cm})^2=\boxed{69.8\text{ s}}$$ $$r=\left(\frac{3(750.0)}{4\pi}\right)^{1/3}=5.6363\text{ cm},\qquad M_{\text{sphere}}=\frac{5.6363}{3}=1.8788\text{ cm}$$ $$t_{s,\text{sphere}}=(74.510\text{ s/cm}^2)(1.8788\text{ cm})^2=\boxed{263.0\text{ s}}$$

**3. Sprue taper, fill time, and $Re$.** $V_c=3{,}200\text{ cm}^3$, $h_1=4.0\text{ cm}$, $h_2=24.0\text{ cm}$, $A_2=3.0\text{ cm}^2$, Al ($\rho=2{,}400\text{ kg/m}^3$, $\mu=0.0013\text{ Pa}\cdot\text{s}$). $$v_1=\sqrt{2(981)(4.0)}=\boxed{0.886\text{ m/s}},\qquad v_2=\sqrt{2(981)(24.0)}=\boxed{2.17\text{ m/s}}$$ $$A_1=(3.0\text{ cm}^2)\sqrt{\frac{24.0}{4.0}}=\boxed{7.35\text{ cm}^2}$$ $$Q=(3.0\text{ cm}^2)(217.00\text{ cm/s})=\boxed{651\text{ cm}^3\text{/s}},\qquad t_f=\frac{3{,}200\text{ cm}^3}{650.99\text{ cm}^3\text{/s}}=\boxed{4.92\text{ s}}$$ $$d_2=\sqrt{\frac{4(3.0\times 10^{-4}\text{ m}^2)}{\pi}}=0.01954\text{ m},\qquad Re=\frac{(2{,}400)(2.170)(0.01954)}{0.0013}=\boxed{78{,}296}$$

**4. Cylindrical riser ($H=D$, all faces).** Steel bar $10\times 10\times 30\text{ cm}$, $\beta=4.5\%$, $t_{s,r}=1.30,t_{s,c}$, $\eta_r=14\%$. $$V_c=3{,}000\text{ cm}^3,\qquad A_c=1{,}400\text{ cm}^2,\qquad M_c=\frac{3{,}000}{1{,}400}=2.1429\text{ cm}$$ $$M_r=\sqrt{1.30}(2.1429\text{ cm})=2.4432\text{ cm},\qquad D=H=6(2.4432\text{ cm})=\boxed{14.66\text{ cm}}$$ $$V_r=\frac{\pi(14.659\text{ cm})^3}{4}=2{,}474.2\text{ cm}^3,\qquad \Delta V_{\text{shrink}}=0.045(3{,}000)=135.0\text{ cm}^3$$ $$V_{\text{usable}}=0.14(2{,}474.2\text{ cm}^3)=\boxed{346.4\text{ cm}^3>135.0\text{ cm}^3}$$

**5. Pattern allowances.** Gray CI bushing ($\text{OD}=200$, $\text{ID}=80$, $H=120\text{ mm}$), $3.0\text{ mm}$/face machining, $s=0.010$, $1.5^\circ$ draft; $24\text{ in}$ ($2.0\text{ ft}$) steel bar. $$\text{OD}_{\text{rough}}=206.0\text{ mm},\quad \text{ID}_{\text{rough}}=74.0\text{ mm},\quad H_{\text{rough}}=126.0\text{ mm}$$ $$\text{OD}_{\text{pat,base}}=206.0(1.010)=\boxed{208.06\text{ mm}},\quad \text{ID}_{\text{core}}=74.0(1.010)=\boxed{74.74\text{ mm}},\quad H_{\text{pat}}=126.0(1.010)=\boxed{127.26\text{ mm}}$$ $$\text{OD}_{\text{pat,parting}}=208.06+2(127.26)\tan(1.5^\circ)=\boxed{214.72\text{ mm}}$$ $$L_{\text{Starrett}}=24+2.0(1/4)=\boxed{24.500\text{ in}},\qquad L_{\text{handbook}}=24+2.0(3/16)=\boxed{24.375\text{ in}}$$

**6. Core buoyancy.** Core $d=0.100\text{ m}$, $L=0.400\text{ m}$, $\rho_{\text{core}}=1{,}600\text{ kg/m}^3$ in gray CI ($\rho_{\text{iron}}=7{,}000\text{ kg/m}^3$). $$V_{\text{core}}=\frac{\pi(0.100\text{ m})^2(0.400\text{ m})}{4}=3.1416\times 10^{-3}\text{ m}^3,\qquad W_{\text{core}}=(1{,}600)(9.81)(3.1416\times 10^{-3})=\boxed{49.3\text{ N}}$$ $$F_b=(7{,}000-1{,}600)(9.81)(3.1416\times 10^{-3})=\boxed{166.4\text{ N}\ (17.0\text{ kgf})}$$

**7. True centrifugal speed.** Pipe $D_o=0.220\text{ m}$, $D_i=0.180\text{ m}$, $G=65$ at inner bore. $$N=\frac{30}{\pi}\sqrt{\frac{2(9.81\text{ m/s}^2)(65)}{0.180\text{ m}}}=\boxed{804\text{ rpm}}$$ $$\omega=\frac{2\pi(803.79)}{60}=84.17\text{ rad/s},\qquad v_i=(84.17)(0.090\text{ m})=\boxed{7.58\text{ m/s}}$$ $$G_o=\frac{(84.17\text{ rad/s})^2(0.110\text{ m})}{9.81\text{ m/s}^2}=\boxed{79.4}$$

## 4. Traps

- **Cast steel shrinkage split:** Starrett lists $1/4\text{ in/ft}$ ($20.8\text{ mm/m}$), older handbooks list $3/16\text{ in/ft}$ ($15.6\text{ mm/m}$), and restrained steel uses $0.155\text{ to }0.19\text{ in/ft}$. Check choices before locking in $1/4$ vs. $3/16\text{ in/ft}$.[^2]
- **Gray CI shrinks least:** Graphite expansion cuts gray CI shrinkage to $\sim10\text{ mm/m}$, while white CI and cast steel shrink near $20\text{ mm/m}$.
- **Reverse bore machining allowance:** Subtract machining stock from finished bore ID before scaling by $(1+s)$.
- **Sprue taper and head $h_t$:** Sprue tapers inward downward ($A_1>A_2$); a cylindrical sprue aspirates air. Measure $h_t$ from the pouring-cup free surface, not the sprue mouth.
- **Chvorinov and riser faces:** Default $n=2$; do not confuse $M$ with $M^2$. All-faces $H=D$ cylinder has $M=D/6$; insulated-top rises to $M=D/5$ (or $D/4$ with adiabatic base).
- **Al die casting and plaster molds:** Never run Al in hot-chamber die casting (dissolves steel gooseneck; use cold-chamber and high-fluidity Al-Si). Never pour ferrous alloys in gypsum plaster (decomposes $>1{,}200^\circ\text{C}$).
- **Sand tests and classification:** Dilatometer measures thermal expansion, not permeability. Coarse rounded grains raise permeability; excess clay/fines cause blowholes. Casting is primary forming, not machining; spectrometer analysis is compositional, not NDT.

[^1]: Standard texts (*Kalpakjian & Schmid*, Ch. 11; *DeGarmo*) describe slush casting for hollow ornaments; older Philippine board reviewers also use pressed (Corthias) casting.

[^2]: Starrett's *Book for Student Machinists* lists $1/4\text{ in/ft}$, older handbooks list $3/16\text{ in/ft}$, and restrained steel castings use $0.25$, $0.19$, and $0.155\text{ in/ft}$.
