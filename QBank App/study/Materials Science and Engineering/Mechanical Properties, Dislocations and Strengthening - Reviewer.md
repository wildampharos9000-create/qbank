---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Materials Science and Engineering
topic: "Material properties & testing"
drill: mat-mechanical-properties-dislocations
board-subject: MD
tags:
  - materials-science-and-engineering
  - mechanical-properties
  - hardness
  - fatigue
  - creep
  - strengthening
  - reviewer
---
# Mechanical Properties, Dislocations and Strengthening - Reviewer

> [!abstract] What this lesson asks for
> - Distinguish stiffness, strength, ductility, malleability, plasticity, brittleness, resilience, and toughness; convert engineering and true stress-strain.
> - Identify Brinell, Rockwell, Vickers, Knoop, Shore, and Mohs scales; compute hardness numbers and steel UTS from HB.
> - Contrast Charpy and Izod tests, explain BCC vs. FCC DBTT, and solve LEFM critical flaw size and Griffith fracture stress.
> - Compute fatigue cycle parameters, Goodman/Gerber/Soderberg limits, and Paris crack-growth life.
> - Identify the three creep stages; solve Arrhenius creep rate and Larson-Miller rupture life.
> - Apply slip systems, Schmid's law, Hall-Petch strengthening, percent cold work, and annealing stages.

Full treatment, derivations and every worked step: [[Mechanical Properties, Dislocations and Strengthening]].

## 1. Terms

- **Stiffness vs. strength:** Stiffness is modulus $E$, set by bonding (all steels stay near $207\,\text{GPa}$ or $28\text{ to }31\times10^6\,\text{psi}$, $\nu=0.27\text{ to }0.30$; cheapest steel for stiffness is SAE 1020). Strength is stress for plastic flow or fracture, controlled by microstructure, cold work, alloying, and heat treatment.
- **Ductility, malleability, plasticity, brittleness:** Ductility is plastic strain before fracture ($\%EL$ depends on gauge length; $\%RA$ does not; $<5\%$ elongation in $2\,\text{in.}$ is brittle). Malleability is ability to be hammered or rolled into sheet. Plasticity is permanent deformation without fracture. Brittleness is fracture with negligible plastic strain (glass gives a straight line; a brittle prism in compression fails by shear on an oblique plane).
- **Resilience vs. toughness:** Resilience ($U_r$) is elastic strain energy per unit volume returned on unloading. Toughness is total energy per unit volume absorbed up to fracture.

![[4.3-01-engineering-vs-true-curve.png|420]]
*Engineering vs. true stress-strain curves of ductile steel ($K=900\,\text{MPa}$, $n=0.22$).*

- **Hardness tests:** Resistance to localized plastic indentation (steel microstructure order: ferrite < pearlite < bainite < tempered martensite < martensite).
  - **Brinell (HB/BHN):** $10\,\text{mm}$ steel (to $450\,\text{HB}$) or carbide (to $650\,\text{HB}$) ball, $3000\,\text{kgf}$ (steel) or $500\,\text{kgf}$ (soft metals); reads impression diameter $d$ ($0.25D\le d\le0.50D$).
  - **Rockwell (HR):** Reads net permanent depth $t$ ($0.002\,\text{mm}$/point) after major load over $10\,\text{kgf}$ minor load. Scale B ($1/16\,\text{in.}$ ball, $100\,\text{kgf}$) for soft steel/brass; Scale C (diamond cone, $150\,\text{kgf}$) for hardened steel ($20\text{ to }70\,\text{HRC}$; carburized cases $55\text{ to }60\,\text{HRC}$).
  - **Vickers (HV/DPH):** $136^\circ$ square diamond pyramid ($1\text{ to }120\,\text{kgf}$), reads mean diagonal $d$; matches HB below ~350.
  - **Knoop (HK):** Elongated rhombic diamond ($172.5^\circ$, $130^\circ$, $<1\,\text{kgf}$), microhardness for thin layers and brittle phases.
  - **Shore scleroscope:** Rebound height of a dropped diamond-tipped hammer.
  - **Mohs scale:** Scratch hardness 1 to 10 (talc 1, gypsum 2, calcite 3, fluorite 4, **apatite 5**, orthoclase 6, quartz 7, topaz 8, corundum 9, diamond 10).

![[4.3-03-hardness-indenters.png|420]]
*Indenters and measured quantities for Brinell, Vickers, Knoop, and Rockwell (Callister, Mechanical Properties).*

- **Impact tests and DBTT:** **Charpy** ($10\times10\times55\,\text{mm}$, simple beam, struck opposite the $45^\circ$ V-notch) and **Izod** ($10\times10\times75\,\text{mm}$, cantilever, struck on the notched side) measure notch-impact toughness, not hardness. **DBTT / nil-ductility temperature (NDT)** is where impact energy drops steeply (threshold $15\,\text{ft-lb}\approx20\,\text{J}$, $27\,\text{J}$, or mid-energy). BCC steels show a sharp DBTT (C raises it; Ni and fine grains lower it); FCC metals (Al, Cu, 304 stainless) stay ductile at cryogenic temperatures.

![[4.3-06-dbtt-curves.png|420]]
*Impact energy vs. temperature for BCC steels and FCC metals (Callister, Failure).*

- **Fracture:** Ductile fracture necks, forms microvoids, and separates at $45^\circ$ into a dimpled **cup-and-cone**. Brittle fracture is flat cleavage with **chevron markings** pointing to the origin. Transgranular cracks cross grains; intergranular cracks follow boundaries. **Red shortness** is hot brittleness; **cold shortness** is low-temperature brittleness.
- **Fatigue:** Cyclic failure below $\sigma_y$. Ferrous alloys have an **endurance limit** $S_e$ ($S_e'\approx0.5\,S_{ut}$ for steels with $S_{ut}\le1400\,\text{MPa}$); nonferrous alloys (Al, Cu, Mg) have no plateau and quote fatigue strength at $5\times10^8$ cycles. **Beachmarks** are macroscopic load-change bands; **striations** are single-cycle microscopic ridges. Shot peening, carburizing, and nitriding add compressive surface stress that raises fatigue life.

![[4.3-09-sn-curves.png|420]]
*Ferrous $S$-$N$ curve with endurance limit $S_e=280\,\text{MPa}$ vs. nonferrous curve without a plateau.*

- **Creep and stress relaxation:** Creep is time-dependent plastic strain under constant stress above $0.4\,T_m$ (K); ordinary steel loses strength noticeably at $600\text{ to }700^\circ\text{F}$ ($315\text{ to }370^\circ\text{C}$). **Stress relaxation** is stress drop at fixed strain. Creep stages: I (primary, slowing), II (secondary, constant minimum rate $\dot{\varepsilon}_s$), III (tertiary, accelerating to rupture). Coarse-grained or single-crystal alloys resist creep best.
- **Slip and twinning:** **Slip** glides dislocations on the densest plane in the closest-packed direction: FCC $\{111\}\langle110\rangle$ (12 systems), BCC $\{110\}\langle111\rangle$ plus $\{112\},\{123\}$ (up to 48 systems), HCP basal $(0001)\langle11\bar{2}0\rangle$ (3 systems; polycrystals need 5 independent systems). **Twinning** shears a lattice region into a mirror image to reorient HCP or low-$T$ BCC crystals for slip.

![[4.3-15-schmid-geometry.png|420]]
*Slip angles $\phi$, $\lambda$ and Schmid factor contour peaking at $m=0.5$ ($\phi=\lambda=45^\circ$).*

- **Strengthening and annealing:** Grain refinement (Hall-Petch), solid-solution strain fields, cold work, and **strain aging** (low-$T$ heating after cold work letting C/N pin dislocations) impede dislocations. Annealing proceeds through **recovery** (relieves residual stress, strength unchanged), **recrystallization** (new strain-free equiaxed grains above $T_R$, strength drops, ductility rises), and **grain growth**. Cold working is below $T_R$; hot working is above $T_R$.

![[4.3-20-recovery-recrystallization-grain-growth.png|420]]
*Property and microstructure evolution across recovery, recrystallization, and grain growth (Callister, Strengthening).*

> [!tip] Quick fact
> Lowering temperature ($0$ to $-150^\circ\text{C}$) and raising strain rate both increase yield and ultimate strength of low-carbon steel while reducing ductility.

## 2. Formulas

**Tensile test, ductility, and resilience** ($A_0,L_0$ original; $A,L$ instantaneous; $E$ modulus; $\sigma_y$ yield strength):

$$\sigma_T=\frac{F}{A}=\sigma(1+e) \qquad \varepsilon_T=\ln\frac{L}{L_0}=\ln\frac{A_0}{A}=\ln(1+e)$$

$$\sigma_T=K\varepsilon_T^{\,n} \qquad \varepsilon_T(\text{at UTS})=n \qquad U_r=\frac{\sigma_y^2}{2E}$$

$\%EL=\frac{L_f-L_0}{L_0}\times100$, $\%RA=\frac{A_0-A_f}{A_0}\times100$, elastic recovery $\varepsilon_{\text{el}}=\sigma/E$.

**Hardness** ($P$ in kgf; $D,d,L,t$ in mm; steel UTS empirical fit):

$$HB=\frac{2P}{\pi D\left(D-\sqrt{D^2-d^2}\right)} \qquad HV=\frac{1.854\,P}{d^2} \qquad HK=\frac{14.229\,P}{L^2}$$

$HRC=100-t/0.002$ (scales A, C, D); $HRB=130-t/0.002$ (ball scales); steels: $\text{UTS (MPa)}\approx3.45\,HB$, $\text{UTS (psi)}\approx500\,HB$.

**Impact and fracture** ($m$ in kg, $g=9.81\,\text{m/s}^2$, $L$ in m; $a$ in m, half-length if internal, full length if edge; $Y\approx1.0$ center, $1.12$ edge):

$$E_{\text{abs}}=mgL(\cos\beta-\cos\alpha) \qquad K_t=1+2\sqrt{\frac{a}{\rho_t}} \qquad \sigma_f=\sqrt{\frac{2E\gamma_s}{\pi a}}$$

$$K_I=Y\sigma\sqrt{\pi a} \qquad a_c=\frac{1}{\pi}\left(\frac{K_{Ic}}{Y\sigma}\right)^2 \qquad B\ge2.5\left(\frac{K_{Ic}}{\sigma_y}\right)^2$$

**Fatigue** ($\sigma_m,\sigma_a$ mean and alternating stress; $n$ safety factor; $m\ne2$ in integrated Paris law):

$$\sigma_m=\frac{\sigma_{\max}+\sigma_{\min}}{2} \qquad \sigma_a=\frac{\sigma_{\max}-\sigma_{\min}}{2} \qquad R=\frac{\sigma_{\min}}{\sigma_{\max}} \qquad \sigma_a=\sigma_f'(2N_f)^b$$

$$\text{Goodman: }\frac{\sigma_a}{S_e}+\frac{\sigma_m}{S_{ut}}=\frac{1}{n} \qquad \text{Soderberg: }\frac{\sigma_a}{S_e}+\frac{\sigma_m}{S_y}=\frac{1}{n} \qquad \text{Gerber: }\frac{n\sigma_a}{S_e}+\left(\frac{n\sigma_m}{S_{ut}}\right)^2=1$$

$$\frac{da}{dN}=A(\Delta K)^m \qquad N_f=\frac{a_f^{1-m/2}-a_0^{1-m/2}}{(1-m/2)A(Y\Delta\sigma\sqrt{\pi})^m}$$

**Creep** ($R=8.314\,\text{J/(mol}\cdot\text{K)}$, $T$ in K, $t_r$ in h, $C\approx20$):

$$\dot{\varepsilon}_s=K_2\sigma^n\exp\left(-\frac{Q_c}{RT}\right) \qquad \text{LMP}=T\left(C+\log_{10}t_r\right)$$

**Slip, strengthening, and annealing** ($d$ in m for Hall-Petch when $k_y$ is in $\text{MPa}\cdot\text{m}^{1/2}$; $T_m$ in K):

$$\tau_R=\sigma\cos\phi\cos\lambda=m\sigma \qquad \sigma_y=\frac{\tau_{\text{crss}}}{(\cos\phi\cos\lambda)_{\max}} \qquad \Delta\tau\approx0.5\,Gb\sqrt{\rho_d}$$

$$\sigma_y=\sigma_0+k_yd^{-1/2} \qquad \%CW=\frac{A_0-A_d}{A_0}\times100 \qquad \varepsilon_T=\ln\left(\frac{1}{1-CW}\right)$$

$$T_R\approx0.3\text{ to }0.5\,T_m\,\text{(K)} \qquad d^n-d_0^n=Kt\quad(n\approx2) \qquad K=K_0\exp\left(-\frac{Q_g}{RT}\right)$$

## 3. Worked answers

**1. True stress-strain, necking, and resilience**
Given: $d_0=12.8\,\text{mm}$, $L_0=50.0\,\text{mm}$, $F=76\,\text{kN}$, $L=53.0\,\text{mm}$ (pre-necking), $E=207\,\text{GPa}$, $\sigma_y=350\,\text{MPa}$; separately $K=900\,\text{MPa}$, $n=0.22$.
$A_0=\frac{\pi}{4}(12.8\,\text{mm})^2=128.68\,\text{mm}^2$
$\sigma=\frac{76\,000\,\text{N}}{128.68\,\text{mm}^2}=590.6\,\text{MPa}$, $e=\frac{53.0-50.0}{50.0}=0.060$
$\sigma_T=590.6(1.060)=\boxed{626.1\,\text{MPa}}$, $\varepsilon_T=\ln(1.060)=\boxed{0.0583}$
$U_r=\frac{(350\,\text{MPa})^2}{2(207\,000\,\text{MPa})}=\boxed{0.296\,\text{MJ/m}^3}$
Necking: $\varepsilon_T=n=0.22$, $e=e^{0.22}-1=0.2461$
$\sigma_{T,\text{UTS}}=900(0.22)^{0.22}=645.0\,\text{MPa}$, $\sigma_{\text{UTS}}=\frac{645.0}{1.2461}=\boxed{517.6\,\text{MPa}}$

**2. Hardness numbers and steel UTS**
Given: Brinell $D=10\,\text{mm}$, $P=3000\,\text{kgf}$, $d=4.20\,\text{mm}$; Vickers $P=30\,\text{kgf}$, $d=0.40\,\text{mm}$; Rockwell C depth $t=0.080\,\text{mm}$.
$d/D=4.20/10=0.42$ (valid, $0.25\text{ to }0.50$)
$HB=\frac{2(3000)}{\pi(10)(10-\sqrt{10^2-4.20^2})}=\boxed{206.5}$
$\text{UTS}\approx3.45(206.5)=\boxed{712.5\,\text{MPa}}$ ($\approx103.3\,\text{ksi}$)
$HV=\frac{1.854(30)}{(0.40)^2}=\boxed{347.6}$, $HRC=100-\frac{0.080}{0.002}=\boxed{60}$

**3. Charpy impact energy and LEFM critical flaw size**
Given: Charpy $m=25.0\,\text{kg}$, $L=0.80\,\text{m}$, $\alpha=140^\circ$, $\beta=100^\circ$; 4340 steel $K_{Ic}=50\,\text{MPa}\sqrt{\text{m}}$, $\sigma=820\,\text{MPa}$, $Y=1.0$; glass $E=70\,\text{GPa}$, $\gamma_s=0.30\,\text{J/m}^2$, $a=1\,\mu\text{m}$.
$E_{\text{abs}}=(25.0\,\text{kg})(9.81\,\text{m/s}^2)(0.80\,\text{m})(\cos100^\circ-\cos140^\circ)=\boxed{116.2\,\text{J}}$
$a_c=\frac{1}{\pi}\left(\frac{50\,\text{MPa}\sqrt{\text{m}}}{1.0\times820\,\text{MPa}}\right)^2=1.183\times10^{-3}\,\text{m}=\boxed{1.18\,\text{mm}}$
$\sigma_f=\sqrt{\frac{2(70\times10^9\,\text{Pa})(0.30\,\text{J/m}^2)}{\pi(1\times10^{-6}\,\text{m})}}=\boxed{115.6\,\text{MPa}}$

**4. Fatigue mean stress and Paris crack growth**
Given: Steel $S_{ut}=800\,\text{MPa}$, $S_y=600\,\text{MPa}$, $S_e=300\,\text{MPa}$, $\sigma_m=200\,\text{MPa}$ ($n=1$); Paris plate $K_{Ic}=50\,\text{MPa}\sqrt{\text{m}}$, $a_0=0.50\,\text{mm}$, $\Delta\sigma=\sigma_{\max}=200\,\text{MPa}$, $Y=1.0$, $A=1.0\times10^{-11}\,\text{m/cycle}\cdot(\text{MPa}\sqrt{\text{m}})^{-3}$, $m=3$.
Goodman: $\sigma_a=300(1-200/800)=\boxed{225.0\,\text{MPa}}$
Gerber: $\sigma_a=300[1-(200/800)^2]=\boxed{281.3\,\text{MPa}}$
Soderberg: $\sigma_a=300(1-200/600)=\boxed{200.0\,\text{MPa}}$
$a_f=\frac{1}{\pi}\left(\frac{50}{1.0\times200}\right)^2=0.01989\,\text{m}=\boxed{19.89\,\text{mm}}$
$N_f=\frac{(0.01989)^{-0.5}-(0.00050)^{-0.5}}{(-0.5)(1.0\times10^{-11})(200\sqrt{\pi})^3}=\boxed{1.69\times10^5\,\text{cycles}}$

**5. Creep activation energy and Larson-Miller life**
Given: $\dot{\varepsilon}_s$ rises $25\times$ from $800\,\text{K}$ to $900\,\text{K}$ at fixed stress; rupture in $t_r=100\,\text{h}$ at $900\,\text{K}$ ($C=20$).
$Q_c=\frac{8.314\ln(25)}{1/800-1/900}=192\,684\,\text{J/mol}=\boxed{192.7\,\text{kJ/mol}}$
$\text{LMP}=900\,\text{K}(20+\log_{10}100)=19\,800\,\text{K}$
At $800\,\text{K}$: $t_r=10^{19\,800/800-20}=10^{4.75}=\boxed{56\,234\,\text{h}}$ ($6.42\,\text{yr}$)
For $10\,000\,\text{h}$: $T=\frac{19\,800}{20+\log_{10}10\,000}=\boxed{825\,\text{K}}$ ($552^\circ\text{C}$)

**6. Schmid's law, Hall-Petch, cold work, and grain growth**
Given: Zn $\tau_{\text{crss}}=0.18\,\text{MPa}$, $\phi=60^\circ$, $\lambda=35^\circ$; steel $\sigma_0=70\,\text{MPa}$, $k_y=0.74\,\text{MPa}\cdot\text{m}^{1/2}$, $d=10\,\mu\text{m}$; brass $K=700\,\text{MPa}$, $n=0.50$ at $20\%$ CW; grain growth $d_0=0.010\,\text{mm}$ to $0.050\,\text{mm}$ in $40\,\text{min}$ ($n=2$), find $t$ to $0.100\,\text{mm}$.
$m=\cos60^\circ\cos35^\circ=0.4096$, $\sigma_y=\frac{0.18\,\text{MPa}}{0.4096}=\boxed{0.439\,\text{MPa}}$
$\sigma_y=70+\frac{0.74}{\sqrt{10\times10^{-6}\,\text{m}}}=\boxed{304.0\,\text{MPa}}$
$\varepsilon_T=\ln\left(\frac{1}{0.80}\right)=0.2231$, $\sigma_y=700(0.2231)^{0.50}=\boxed{330.7\,\text{MPa}}$
$K=\frac{0.050^2-0.010^2}{40}=6.0\times10^{-5}\,\text{mm}^2/\text{min}$, $t=\frac{0.100^2-0.010^2}{6.0\times10^{-5}}=\boxed{165\,\text{min}}$

## 4. Traps

- **Stiffness vs. strength:** Heat treatment changes strength and hardness, not $E$; all steels stay near $207\,\text{GPa}$ ($30\times10^6\,\text{psi}$).
- **True stress after necking:** $\sigma(1+e)$ and $\ln(1+e)$ fail once necking starts; use $F/A_f$ and $\ln(A_0/A_f)$ at fracture.
- **Brinell validity:** Enter $P$ in kgf and $D,d$ in mm, and check $0.25\le d/D\le0.50$; steel balls flatten above $450\,\text{HB}$.
- **Impact vs. hardness:** Charpy and Izod measure notch-impact toughness, never hardness.
- **BCC vs. FCC at low $T$:** Ferritic BCC steels show a sharp DBTT; FCC metals (Al, Cu, 304 SS) stay ductile at cryogenic temperatures.
- **LEFM crack length $a$:** Convert $a$ to **metres** when $K_{Ic}$ is in $\text{MPa}\sqrt{\text{m}}$; use half-length for an internal crack and full length for an edge crack.
- **Ferrous vs. nonferrous $S$-$N$:** Steels have an endurance limit $S_e$; Al and Cu have no plateau and quote fatigue strength at $5\times10^8$ cycles.
- **Gerber vs. Goodman:** Gerber squares only $(\sigma_m/S_{ut})$ and keeps $(\sigma_a/S_e)$ linear; Goodman is linear in both; Soderberg uses $S_y$.
- **Grain refinement and creep:** Fine grains raise room-temperature yield strength and lower DBTT, but harm creep resistance.
- **Schmid angles in 3-D:** $\phi+\lambda\ge90^\circ$; $\lambda=90^\circ-\phi$ holds only if the load axis, plane normal, and slip direction are coplanar.
- **Hall-Petch units:** Convert $d$ to **metres** when $k_y$ is in $\text{MPa}\cdot\text{m}^{1/2}$.
- **Absolute temperature:** Convert $^\circ\text{C}$ to **kelvin** in creep, Larson-Miller, and $T_R\approx0.4\,T_m$ (lead has $T_R\approx-33^\circ\text{C}$, so room-temperature rolling is hot working).
