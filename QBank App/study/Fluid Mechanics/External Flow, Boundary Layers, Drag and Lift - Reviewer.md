---
type: reviewer
area: "Power and Industrial Plant Engineering"
subject: Fluid Mechanics
topic: "Fluid flow & energy equations"
drill: fmech-external-flow-boundary-layers-drag
board-subject: PIPE
tags:
  - fluid-mechanics
  - reviewer
  - boundary-layer
  - drag
  - lift
---

# External Flow, Boundary Layers, Drag and Lift - Reviewer

> [!abstract] What this lesson asks for
> - Exact laminar solutions: Couette plate shear and Hagen-Poiseuille pipe flow.
> - Stream function $\psi$, velocity potential $\phi$, cylinder potential flow, and d'Alembert's paradox.
> - Boundary-layer thicknesses ($\delta$, $\delta^*$, $\theta$), transition ($\mathrm{Re}_{x,\text{cr}}=5\times10^5$), and flat-plate drag.
> - Friction vs. pressure drag, separation, drag crisis, and Karman vortex shedding.
> - Stokes law, terminal velocity with buoyancy, and regime verification.
> - Lift, stall speed, induced drag, Magnus effect, and wind load.

Full treatment, derivations, and all 16 worked examples: [[External Flow, Boundary Layers, Drag and Lift]].

## 1. Terms

- **Navier-Stokes equation:** Balances inertia against pressure, gravity, and viscous forces for an incompressible Newtonian fluid. Dropping viscosity leaves the Euler equation, which integrates along a streamline to Bernoulli's equation.
- **Couette and Poiseuille flows:** Exact parallel-flow solutions where convective inertia vanishes. Couette is shear-driven by a moving plate (linear profile); Poiseuille is pressure-driven between fixed walls (parabolic profile).
- **Stream function ($\psi$) and velocity potential ($\phi$):** $\psi$ exists for any 2-D incompressible flow and gives flow rate per unit depth between streamlines. $\phi$ exists only for irrotational flow, where both satisfy Laplace's equation.
- **d'Alembert's paradox:** Steady ideal (frictionless) flow predicts zero drag on any body because front and rear pressures match. Real drag comes from friction and wake separation.
- **Boundary layer ($\delta$):** Thin wall region where velocity rises from zero (no slip) to $0.99U$. Outside it, potential flow holds; inside it, Bernoulli fails.
- **Displacement ($\delta^*$) and momentum ($\theta$) thickness:** $\delta^*$ measures outer streamline shift from mass deficit; $\theta$ measures momentum loss to wall shear. Shape factor $H=\delta^*/\theta$ rises toward separation.
- **Friction vs. pressure drag:** Friction drag integrates wall shear $\tau_w$ (dominant on aligned plates); pressure (form) drag comes from a low-pressure separated wake (dominant on blunt bodies).
- **Separation and adverse pressure gradient:** Where outer flow slows ($dp/dx>0$), near-wall fluid stops ($\partial u/\partial y=0$) and leaves the surface, forming a wake.
- **Drag crisis:** Near $\mathrm{Re}\approx3\times10^5$ on a smooth sphere or cylinder, transition to turbulence delays separation from about $80^\circ$ to $120^\circ$, narrows the wake, and drops $C_D$ sharply.
- **Karman vortex street:** Alternating vortices shed behind a cylinder for $\mathrm{Re}>40$ at frequency $f=\mathrm{St},V/D$ ($\mathrm{St}\approx0.2$).
- **Terminal velocity:** Steady fall speed where upward drag plus buoyancy balance weight ($W=F_B+F_D$).
- **Stall:** Sudden lift drop past the critical angle of attack ($12^\circ$ to $18^\circ$) due to upper-surface separation.
- **Magnus effect:** Sideways lift on a spinning body, acting toward the side moving with the oncoming flow.

>
> [!tip] Quick fact Typical $C_D$ (frontal area, $10^3<\mathrm{Re}<2\times10^5$): sphere 0.47, long cylinder 1.2, flat disc 1.17, square plate 1.18, long strip 2.0, cube 1.05, car 0.25 to 0.4, streamlined airfoil $\le0.04$.

## 2. Formulas

Defaults: $g=9.81\ \text{m/s}^2$, water $\rho=1000\ \text{kg/m}^3$, air $\rho=1.2\ \text{kg/m}^3$ ($\nu=1.5\times10^{-5}\ \text{m}^2/\text{s}$) at $20^\circ\text{C}$ or $1.225\ \text{kg/m}^3$ at sea level.

### Exact laminar solutions and potential flow

![[3.6-01-couette-poiseuille.png|420]]
*Fig. 1. Couette (linear), plane Poiseuille ($\bar u=\frac{2}{3}u_{\text{max}}$), and pipe Hagen-Poiseuille ($\bar u=\frac{1}{2}u_{\text{max}}$) profiles.*

$$\mathrm{Re}=\frac{\rho VL}{\mu}=\frac{VL}{\nu}, \quad \tau=\mu\frac{U}{h}\ \text{(Couette)}, \quad F=\tau A$$ $$\Delta p=\frac{32\mu L\bar u}{D^2}, \quad Q=\frac{\pi D^4\Delta p}{128\mu L}, \quad \tau_w=\frac{8\mu\bar u}{D}, \quad f=\frac{64}{\mathrm{Re}}\ (\mathrm{Re}<2000)$$

- Plane Poiseuille: $u_{\text{max}}=\frac{h^2\Delta p}{8\mu L}$, $\bar u=\frac{2}{3}u_{\text{max}}$, $q=\frac{h^3\Delta p}{12\mu L}$, $\tau_w=\frac{h\Delta p}{2L}$.
- Pipe Poiseuille: $\bar u=\frac{1}{2}u_{\text{max}}$; halving $D$ at fixed $\Delta p$ cuts $Q$ to $1/16$.
- Potential flow: $u=\partial\psi/\partial y=\partial\phi/\partial x$, $v=-\partial\psi/\partial x=\partial\phi/\partial y$; cylinder $v_\theta=2U\sin\theta$, $C_p=1-4\sin^2\theta$.

### Boundary layer and flat-plate drag ($\mathrm{Re}_{x,\text{cr}}\approx5\times10^5$)

![[3.6-03-boundary-layer-thickness.png|420]]
*Fig. 2. Boundary-layer growth (left) and Blasius laminar vs. 1/7-power turbulent profiles (right).*

$$\delta=\frac{4.91x}{\sqrt{\mathrm{Re}_x}}\ (\approx\frac{5.0x}{\sqrt{\mathrm{Re}_x}}), \quad \delta^=\frac{1.721x}{\sqrt{\mathrm{Re}_x}}, \quad \theta=\frac{0.664x}{\sqrt{\mathrm{Re}_x}}, \quad H=\frac{\delta^}{\theta}=2.59$$ $$C_{f,x}=\frac{0.664}{\sqrt{\mathrm{Re}_x}}, \quad C_D=\frac{1.328}{\sqrt{\mathrm{Re}_L}}\ \text{(laminar)}, \quad D=\rho U^2\theta_Lw$$

![[3.6-04-flat-plate-cd.png|420]]
*Fig. 3. Smooth flat-plate $C_D$ vs. $\mathrm{Re}_L$ for laminar, turbulent, and mixed layers.*

- Turbulent ($5\times10^5<\mathrm{Re}_L<10^7$): $\delta=0.37x/\mathrm{Re}_x^{1/5}$, $C_{f,x}=0.0592/\mathrm{Re}_x^{1/5}$, $C_D=0.074/\mathrm{Re}_L^{1/5}$.
- Mixed ($\mathrm{Re}_{\text{cr}}=5\times10^5$): $C_D=0.074/\mathrm{Re}_L^{1/5}-1742/\mathrm{Re}_L$.
- Long smooth plate ($10^7<\mathrm{Re}_L<10^9$): $C_D=0.455/(\log_{10}\mathrm{Re}_L)^{2.58}$.
- Drag formula applies **per side** with plan area $A=wL$; double it for two wetted sides.

### Drag, separation, and vortex shedding

![[3.6-05-separation.png|420]]
*Fig. 4. Separation in an adverse pressure gradient (left) and ideal vs. real cylinder pressure (right).*

![[3.6-06-sphere-cylinder-cd.png|420]]
*Fig. 5. Sphere and cylinder $C_D$ vs. $\mathrm{Re}$ showing the drag crisis near $\mathrm{Re}\approx3\times10^5$.*

$$F_D=C_D\tfrac{1}{2}\rho V^2A, \quad P=F_DV=C_D\tfrac{1}{2}\rho AV^3, \quad f=\mathrm{St}\frac{V}{D}\ (\mathrm{St}\approx0.2)$$

### Stokes law and terminal velocity

$$F_D=3\pi\mu VD, \quad C_D=\frac{24}{\mathrm{Re}}\ (\mathrm{Re}<1), \quad C_D=\frac{24}{\mathrm{Re}}(1+0.15\mathrm{Re}^{0.687})\ (\mathrm{Re}<800)$$ $$V_{\text{Stokes}}=\frac{(\rho_s-\rho_f)gD^2}{18\mu}, \quad V_{\text{Newton}}=\sqrt{\frac{4gD(\rho_s-\rho_f)}{3\rho_fC_D}}\ (10^3<\mathrm{Re}<2\times10^5)$$

### Lift, stall, Magnus effect, and wind load

![[3.6-08-airfoil-stall.png|420]]
*Fig. 6. Cambered airfoil lift curve vs. angle of attack showing $C_{L,\text{max}}$ and stall.*

$$F_L=C_L\tfrac{1}{2}\rho V^2S, \quad C_L\approx2\pi(\alpha-\alpha_0)\ (\text{rad}), \quad V_s=\sqrt{\frac{2W}{\rho SC_{L,\text{max}}}}$$ $$AR=\frac{b^2}{S}, \quad C_D=C_{D,0}+\frac{C_L^2}{\pi e,AR}, \quad L'=\rho V\Gamma, \quad \Gamma=2\pi R^2\omega$$

- Wind load: $q=0.613V^2\ \text{Pa}$ ($V$ in m/s) or $0.0473V^2\ \text{Pa}$ ($V$ in km/h); $F=C_DqA$; $M=Fz$.

## 3. Worked answers

**1. Couette block.** $m=15\ \text{kg}$, $\theta=20^\circ$, base $0.25\times0.25\ \text{m}$, $h=0.5\ \text{mm}$, $\mu=0.04\ \text{Pa}\cdot\text{s}$. $$F_\parallel=15(9.81)\sin20^\circ=50.33\ \text{N}, \quad V=\frac{50.33(0.0005)}{0.04(0.0625)}=\boxed{10.1\ \text{m/s}}$$

**2. Hagen-Poiseuille pipe.** $\mu=0.08\ \text{Pa}\cdot\text{s}$, $\rho=880\ \text{kg/m}^3$, $Q=0.4\ \text{L/s}$, $D=25\ \text{mm}$, $L=10\ \text{m}$. $$\bar u=\frac{0.0004}{\pi(0.025)^2/4}=0.8149\ \text{m/s}, \quad \mathrm{Re}=\frac{880(0.8149)(0.025)}{0.08}=224.1\ \text{(laminar)}$$ $$\Delta p=\frac{32(0.08)(10)(0.8149)}{0.025^2}=\boxed{33.4\ \text{kPa}}, \quad u_{\text{max}}=\boxed{1.63\ \text{m/s}}, \quad \tau_w=\boxed{20.9\ \text{Pa}}$$

**3. Laminar flat plate.** Air ($\rho=1.2\ \text{kg/m}^3$, $\nu=1.5\times10^{-5}\ \text{m}^2/\text{s}$), $U=5\ \text{m/s}$, $L=1\ \text{m}$, $w=2\ \text{m}$, both sides. $$\mathrm{Re}_L=\frac{5(1)}{1.5\times10^{-5}}=3.333\times10^5, \quad \delta=\frac{4.91(1)}{577.35}=\boxed{8.50\ \text{mm}}, \quad \theta=\boxed{1.15\ \text{mm}}$$ $$C_D=\frac{1.328}{577.35}=0.002300, \quad D_{\text{both}}=2(0.002300)(0.5)(1.2)(5^2)(2)=\boxed{0.138\ \text{N}}$$

**4. Mixed flat plate.** Air ($\rho=1.2\ \text{kg/m}^3$, $\nu=1.5\times10^{-5}\ \text{m}^2/\text{s}$), $U=30\ \text{m/s}$, $L=2\ \text{m}$, $w=1.5\ \text{m}$, one side. $$\mathrm{Re}_L=\frac{30(2)}{1.5\times10^{-5}}=4.0\times10^6, \quad C_{D,\text{mix}}=\frac{0.074}{(4.0\times10^6)^{0.2}}-\frac{1742}{4.0\times10^6}=0.003103$$ $$D_{\text{mix}}=0.003103(540)(3)=\boxed{5.03\ \text{N}}, \quad \delta_{\text{turb}}=\frac{0.37(2)}{(4.0\times10^6)^{0.2}}=\boxed{35.4\ \text{mm}}$$

**5. Chimney drag and shedding.** $D=1.2\ \text{m}$, $H=30\ \text{m}$, $V=90\ \text{km/h}=25\ \text{m/s}$, $\rho=1.2\ \text{kg/m}^3$, $C_D=1.2$. $$q=0.5(1.2)(25^2)=375\ \text{Pa}, \quad F=1.2(375)(36)=\boxed{16.2\ \text{kN}}$$ $$M=16.2(15)=\boxed{243\ \text{kN}\cdot\text{m}}, \quad f=\frac{0.2(25)}{1.2}=\boxed{4.17\ \text{Hz}}$$

**6. Stokes settling.** Steel ($\rho_s=7800\ \text{kg/m}^3$, $D=2\ \text{mm}$) in glycerin ($\rho_f=1260\ \text{kg/m}^3$, $\mu=1.5\ \text{Pa}\cdot\text{s}$). $$V=\frac{(7800-1260)(9.81)(0.002)^2}{18(1.5)}=\boxed{9.51\ \text{mm/s}}, \quad \mathrm{Re}=0.016<1\ \text{(valid)}$$

**7. Newton settling.** Steel ($\rho_s=7800\ \text{kg/m}^3$, $D=10\ \text{mm}$) in water ($\rho_f=1000\ \text{kg/m}^3$, $\mu=10^{-3}\ \text{Pa}\cdot\text{s}$), $C_D=0.47$. $$V=\sqrt{\frac{4(9.81)(0.01)(6800)}{3(1000)(0.47)}}=\boxed{1.38\ \text{m/s}}, \quad \mathrm{Re}=1.38\times10^4\ \text{(valid)}$$

**8. Aircraft stall and cruise.** $m=1200\ \text{kg}$, $S=16\ \text{m}^2$, $AR=8$, $C_{L,\text{max}}=1.6$, $C_{D,0}=0.027$, $e=0.85$, $\rho=1.225\ \text{kg/m}^3$, $V=55\ \text{m/s}$. $$V_s=\sqrt{\frac{2(11772)}{1.225(16)(1.6)}}=\boxed{27.4\ \text{m/s}}, \quad C_L=\frac{2(11772)}{1.225(55^2)(16)}=0.3971$$ $$C_D=0.027+\frac{0.3971^2}{\pi(0.85)(8)}=0.03438, \quad D=\boxed{1.02\ \text{kN}}, \quad P=\boxed{56.1\ \text{kW}}$$

**9. Billboard wind load.** $3\times2\ \text{m}$ panel, center $6\ \text{m}$ high, $V=120\ \text{km/h}=33.33\ \text{m/s}$, $C_D=1.2$. $$q=0.613(33.33)^2=\boxed{681\ \text{Pa}}, \quad F=1.2(681.1)(6)=\boxed{4.90\ \text{kN}}, \quad M=4904(6)=\boxed{29.4\ \text{kN}\cdot\text{m}}$$

## 4. Traps

- **Relative velocity and power:** Drag uses speed relative to fluid (headwind adds, tailwind subtracts). Drag scales as $V^2$; power scales as $V^3$.
- **Reference area:** Blunt bodies use frontal area (cylinder: $DL$, never $\pi DL$); plates and wings use plan area.
- **Units and air density:** Convert km/h to m/s ($\div3.6$) before squaring. Use the given $\rho$ ($1.2$ vs. $1.225\ \text{kg/m}^3$ shifts answers by $2\%$).
- **Critical $\mathrm{Re}$:** $5\times10^5$ for flat plates, not $2000$ (pipes).
- **Both sides:** Flat-plate $C_D$ is per side; double it for two wetted faces.
- **Blasius constant:** $4.91$ exact vs. $5.0$ rounded.
- **Stokes and buoyancy:** Verify $\mathrm{Re}<1$ after Stokes. Keep $\rho_s-\rho_f$ in liquids; drop $\rho_f$ only in gases.
- **Mean vs. max velocity:** $\frac{1}{2}u_{\text{max}}$ in a pipe; $\frac{2}{3}u_{\text{max}}$ between plates.
- **Drag crisis:** Turbulence on a sphere or cylinder lowers $C_D$ by delaying separation.
- **Stall and Magnus:** Stall depends on angle of attack, not speed alone. Magnus lift points toward the side moving with the flow.
- **Wind load:** $q=0.613V^2$ ($V$ in m/s) or $0.0473V^2$ ($V$ in km/h).
