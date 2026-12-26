---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)"
subject: Physics for Engineers
topic: "Electrostatics & DC circuits"
drill: phys-electrostatics-electric-fields
board-subject: MESL
tags:
  - physics-for-engineers
  - electrostatics
  - electric-field
  - gauss-law
  - capacitance
  - dc-circuits
  - kirchhoff-rules
  - rc-transients
  - reviewer
---

# Electrostatics, Electric Fields, Capacitance, and Direct-Current Physics - Reviewer

> [!abstract] What this lesson asks for
> - Coulomb's law vector superposition, continuous charge integration, and dipole torque and energy.
> - Electric flux, canonical Gauss's law profiles, and conductors in electrostatic equilibrium.
> - Scalar potential, equipotentials, potential gradient, and air breakdown limits.
> - Capacitance geometries, series composite dielectrics, stored energy, plate force, and constant-$V$ vs. constant-$Q$ changes.
> - Drift velocity, resistivity and temperature scaling, real sources, maximum power transfer, Kirchhoff's rules, and RC transients.

Full treatment, derivations, and every worked step: [[Electrostatics, Electric Fields, Capacitance, and Direct-Current Physics]].

## 1. Terms

- **Charge conservation and quantization:** Isolated net charge stays constant; free charge is an integer multiple of $e=1.602\times10^{-19}\text{ C}$. Identical conducting spheres split charge equally on contact: $(Q_1+Q_2)/2$.
- **Conductors vs. dielectrics:** Conductors hold mobile free electrons; dielectrics keep bound electrons that only polarize under an applied field.
- **Electric field ($\mathbf{E}$):** Force per unit positive test charge ($\text{N/C}=\text{V/m}$), away from $+$ and toward $-$.
- **Electric dipole ($\mathbf{p}$):** Equal opposite charges $+q$, $-q$ separated by $\mathbf{d}$ ($-q\to+q$). Uniform $\mathbf{E}$ gives zero net force and twists $\mathbf{p}$ toward $\mathbf{E}$.
- **Flux ($\Phi_E$) and flux density ($\mathbf{D}$):** $\Phi_E$ counts field lines through an area ($\text{N}\cdot\text{m}^2/\text{C}$); $\mathbf{D}=\varepsilon\mathbf{E}$ ($\text{C/m}^2$) has a continuous normal component across free-charge-free dielectric boundaries.
- **Conductor in equilibrium:** Interior $\mathbf{E}=0$, excess charge sits on the surface, $E_{\text{surf}}=\sigma/\varepsilon_0$ normal to the surface, and the entire volume is equipotential.
- **Potential ($V$) and equipotential:** Potential energy per unit positive charge ($1\text{ V}=1\text{ J/C}$). Equipotentials meet field lines at $90^\circ$.
- **Dielectric strength ($E_{\max}$):** Breakdown field of an insulator; dry air at STP is $\approx3.0\times10^6\text{ V/m}$ ($30\text{ kV/cm}$).
- **Capacitance ($C$):** Stored charge magnitude per volt ($1\text{ F}=1\text{ C/V}$), fixed by geometry and permittivity.
- **Drift speed ($v_d$) vs. field speed:** Electrons drift below $1\text{ mm/s}$ opposite to $\mathbf{E}$ and conventional current $I$; the field propagates near light speed.
- **EMF ($\mathcal{E}$) and internal resistance ($r$):** Open-circuit voltage and series resistance. Discharging: $V_T=\mathcal{E}-Ir$; charging: $V_T=\mathcal{E}+Ir$.
- **Kirchhoff's rules:** KCL ($\sum I_{\text{in}}=\sum I_{\text{out}}$, charge conservation) and KVL ($\sum\Delta V=0$, energy conservation).
- **RC time constant ($\tau=RC$):** Time to reach $63.2\%$ charging or decay to $36.8\%$. Steady state is taken at $5\tau$ ($99.3\%$).

## 2. Formulas

Constants: $e=1.602\times10^{-19}\text{ C}$, $\varepsilon_0=8.854\times10^{-12}\text{ F/m}$, $k_e=8.988\times10^9\text{ N}\cdot\text{m}^2/\text{C}^2\approx9.0\times10^9$, $1\text{ eV}=1.602\times10^{-19}\text{ J}$.

### Coulomb's law, fields, and dipoles

![[phys-e8-01-coulomb-continuous-field.webp|420]]
*Vector superposition on an equilateral triangle and axial integration on a charged ring. Theraja Ch. 4, Ex. 4.3.*

$$F=\frac{k_e|q_1 q_2|}{\varepsilon_r r^2},\quad E_{x,\text{ring}}=\frac{k_e Q x}{(x^2+R^2)^{3/2}};(x_{\max}=R/\sqrt{2})$$ $$\mathbf{E}=\frac{\mathbf{F}}{q_0}=k_e\int\frac{dq}{r^2}\hat{\mathbf{r}},\quad \tau=pE\sin\theta,\quad U=-pE\cos\theta$$

Densities: $\lambda=dq/dl$ ($\text{C/m}$), $\sigma=dq/dA$ ($\text{C/m}^2$), $\rho=dq/dV$ ($\text{C/m}^3$), dipole $p=qd$ ($\text{C}\cdot\text{m}$).

### Flux and Gauss's law

![[phys-e8-02-gauss-symmetry-profiles.webp|420]]
*Radial $E(r)$ and $V(r)$ profiles for a conducting shell vs. a uniform solid insulator of radius $R$.*

$$\Phi_E=\oint\mathbf{E}\cdot d\mathbf{A}=\frac{Q_{\text{enc}}}{\varepsilon_0},\quad \mathbf{D}=\varepsilon_0\varepsilon_r\mathbf{E},\quad \oint\mathbf{D}\cdot d\mathbf{A}=Q_{\text{free,enc}}$$

Shell ($R$): $E=0$ ($r<R$), $k_e Q/r^2$ ($r>R$). Solid insulator ($R$): $k_e Q r/R^3$ ($r\le R$), $k_e Q/r^2$ ($r\ge R$). Line: $\lambda/(2\pi\varepsilon_0 r)$. Sheet: $\sigma/(2\varepsilon_0)$. Opposite plates: $\sigma/\varepsilon_0$.

### Potential and breakdown

![[phys-e8-03-equipotentials-breakdown.webp|420]]
*Dipole field lines with orthogonal equipotentials, and sphere surface field at $1\text{ MV}$. Theraja Ch. 4, Ex. 4.12.*

$$\Delta V=-\int_a^b\mathbf{E}\cdot d\mathbf{l},\quad V=\frac{k_e Q}{r},\quad U=\frac{k_e q_1 q_2}{r_{12}},\quad \mathbf{E}=-\nabla V$$

Energy: $\Delta K=-q\Delta V$. Sphere breakdown: $r_{\min}=V/E_{\max}$.

### Capacitance, dielectrics, and energy

![[phys-e8-04-capacitor-geometries.webp|420]]
*Three-layer composite parallel-plate capacitor and coaxial cable radial stress. Theraja Ch. 5, Ex. 5.5 and 5.9.*

$$C=\frac{Q}{V},\quad C_{\text{plate}}=\frac{\varepsilon A}{d},\quad C_{\text{coax}}=\frac{2\pi\varepsilon L}{\ln(b/a)},\quad C_{\text{sphere}}=\frac{4\pi\varepsilon ab}{b-a}$$ $$C_{\text{series}}=\frac{\varepsilon_0 A}{\sum(d_i/\varepsilon_{ri})},\quad U=\frac{Q^2}{2C}=\frac{1}{2}CV^2,\quad u_E=\frac{1}{2}\varepsilon E^2,\quad F=\frac{1}{2}\varepsilon A E^2$$

Parallel: $C_{\text{eq}}=\sum C_i$. Series: $1/C_{\text{eq}}=\sum(1/C_i)$. Coaxial stress: $E(r)=V/[r\ln(b/a)]$ (peaks at $r=a$).

### Conduction, resistance, and power

![[phys-e8-05-drift-and-emf.webp|420]]
*Electron drift opposite to $\mathbf{E}$ and normalized load power peaking at $R_L=r$ ($\eta=50\%$). Theraja Ch. 1.*

$$I=neAv_d,\quad \mathbf{J}=\sigma\mathbf{E},\quad V=IR,\quad R=\rho\frac{L}{A},\quad A_{\text{CM}}=(1000,d_{\text{in}})^2$$ $$R_T=R_{\text{ref}}[1+\alpha_{\text{ref}}(T-T_{\text{ref}})],\quad \alpha_T=\frac{\alpha_0}{1+\alpha_0 T},\quad P=VI=I^2R=\frac{V^2}{R}$$

Maximum power transfer at $R_L=r$: $P_{\max}=\mathcal{E}^2/(4r)$, $\eta=50\%$.

### Kirchhoff's rules and RC transients

![[phys-e8-06-kirchhoff-rc-transients.webp|420]]
*Two-battery parallel circuit and normalized RC curves at $1\tau$ and $5\tau$. Theraja Ch. 2, Ex. 2.11.*

- **Charging** ($\tau=RC$): $v_C=\mathcal{E}(1-e^{-t/\tau})$, $i=(\mathcal{E}/R)e^{-t/\tau}$, $W_R=U_C=\frac{1}{2}C\mathcal{E}^2$.
- **Discharging:** $v_C=V_0 e^{-t/\tau}$, $i=-(V_0/R)e^{-t/\tau}$.

>
> [!tip] Quick fact Unit shortcuts: $\text{k}\Omega\times\mu\text{F}=\text{ms}$ and $\text{M}\Omega\times\mu\text{F}=\text{s}$.

## 3. Worked answers

**1. Triangle and square charges (Theraja Ch. 4, Ex. 4.3).** (a) Three $+Q$, $d=0.10\text{ m}$: $$F=(9.0\times10^9)Q^2/0.10^2=9.0\times10^{11}Q^2\text{ N}$$ $$F_{\text{net}}=2F\cos30^\circ=\sqrt{3}F=\boxed{1.56\times10^{12}Q^2\text{ N}}$$ (b) Two $+Q$ at opposite square corners, $q$ at the others: $$\sqrt{2}k_e|q|Q/d^2=k_e Q^2/(2d^2)\implies q=\boxed{-Q/(2\sqrt{2})\approx-0.354Q}$$

**2. Charged ring axis.** $Q=6.0\ \mu\text{C}$, $R=0.12\text{ m}$, $x=0.09\text{ m}$: $$E_x=(8.988\times10^9)(6.0\times10^{-6})(0.09)/(0.09^2+0.12^2)^{3/2}=\boxed{1.44\text{ MN/C}}$$ $$x_{\max}=0.12/\sqrt{2}=\boxed{8.49\text{ cm}},\quad E_{\max}=\boxed{1.44\text{ MN/C}}$$

**3. Three concentric shells (Theraja Ch. 4, Ex. 4.9).** $r=4,6,8\text{ cm}$; $Q=+8,-6,+4\text{ pC}$:

- $r=2\text{ cm}$: $E=\boxed{0\text{ V/m}}$, $V=(9\times10^9)(8/0.04-6/0.06+4/0.08)\times10^{-12}=\boxed{1.35\text{ V}}$
- $r=5\text{ cm}$: $E=(9\times10^9)(8\times10^{-12})/0.05^2=\boxed{28.8\text{ V/m}}$, $V=\boxed{0.99\text{ V}}$
- $r=7\text{ cm}$: $E=(9\times10^9)(2\times10^{-12})/0.07^2=\boxed{3.67\text{ V/m}}$, $V=\boxed{0.707\text{ V}}$
- $r=10\text{ cm}$: $E=(9\times10^9)(6\times10^{-12})/0.10^2=\boxed{5.40\text{ V/m}}$, $V=\boxed{0.54\text{ V}}$

**4. Work moving a charge (Theraja Ch. 4, Ex. 4.10).** $Q_1=12\times10^{-10}\text{ C}$, $Q_2=8\times10^{-10}\text{ C}$, $r:10\to6\text{ cm}$: $$V_a=108\text{ V},\quad V_b=180\text{ V},\quad W_{\text{ext}}=Q_2(V_b-V_a)=\boxed{57.6\text{ nJ}}$$

**5. Air breakdown sphere (Theraja Ch. 4, Ex. 4.12).** $V=1.0\text{ MV}$, $E_{\max}=3.0\text{ MV/m}$: $$r_{\min}=V/E_{\max}=\boxed{33.3\text{ cm}},\quad Q_{\max}=Vr_{\min}/k_e=\boxed{37.0\ \mu\text{C}}$$

**6. Composite parallel-plate capacitor (Theraja Ch. 5, Ex. 5.5).**[^1] $A=0.010\text{ m}^2$, $d_i=1\text{ mm}$, $\varepsilon_r=5.5,2.2,1.5$, $V=5\text{ kV}$: $$\sum(d_i/\varepsilon_{ri})=1.3030\times10^{-3}\text{ m},\quad C=\varepsilon_0 A/1.3030\times10^{-3}=\boxed{67.95\text{ pF}}$$ $$Q=CV=\boxed{0.340\ \mu\text{C}},\quad D=Q/A=\boxed{34.0\ \mu\text{C/m}^2}$$ $$E_1=\boxed{0.698\text{ MV/m}},\quad E_2=\boxed{1.74\text{ MV/m}},\quad E_3=\boxed{2.56\text{ MV/m}}$$

**7. Coaxial cable (Theraja Ch. 5, Ex. 5.9).**[^2] $a=1.5\text{ mm}$, $b=5.0\text{ mm}$, $\varepsilon_r=3$, $V=600\text{ V}$: $$C/L=2\pi\varepsilon_0(3)/\ln(10/3)=\boxed{138.6\text{ pF/m}},\quad Q/L=83.2\text{ nC/m}$$ $$D_a=8.83\ \mu\text{C/m}^2,; E_a=\boxed{332.2\text{ kV/m}};\quad D_b=2.65\ \mu\text{C/m}^2,; E_b=\boxed{99.7\text{ kV/m}}$$

**8. Halving plate spacing (Theraja Ch. 5, Ex. 5.29).** $A=0.012\text{ m}^2$, $d:2\to1\text{ mm}$, $V_0=100\text{ V}$: $$C_1=53.12\text{ pF},\quad C_2=106.25\text{ pF},\quad U_1=0.266\ \mu\text{J}$$

- Constant $V$: $U_2=0.531\ \mu\text{J}\implies\Delta U=\boxed{+0.266\ \mu\text{J}}$
- Constant $Q$: $U_2=0.133\ \mu\text{J}\implies\Delta U=\boxed{-0.133\ \mu\text{J}}$

**9. Copper drift speed (Theraja Ch. 1, Ex. 1.2).** $I=1\text{ A}$, $A=10^{-4}\text{ m}^2$, $L=10\text{ km}$, $n=8.5\times10^{28}\text{ m}^{-3}$: $$v_d=I/(neA)=\boxed{7.35\times10^{-7}\text{ m/s}},\quad t=L/v_d=1.36\times10^{10}\text{ s}=\boxed{431\text{ yr}}$$

**10. Lamp filament (Theraja Ch. 1, Ex. 1.21).** $240\text{ V}$, $60\text{ W}$ at $2420,{}^\circ\text{C}$, $d=0.02\text{ mm}$, $\rho_{20}=4.3\times10^{-8}\ \Omega\cdot\text{m}$, $\alpha_{20}=0.005,{}^\circ\text{C}^{-1}$: $$R_{2420}=240^2/60=960\ \Omega,\quad R_{20}=960/[1+0.005(2400)]=73.85\ \Omega$$ $$A=\pi(2\times10^{-5})^2/4=3.142\times10^{-10}\text{ m}^2,\quad L=R_{20}A/\rho_{20}=\boxed{54.0\text{ cm}}$$

**11. Two parallel batteries (Theraja Ch. 2, Ex. 2.11).** $A$ ($12\text{ V}$, $2\ \Omega$), $B$ ($8\text{ V}$, $1\ \Omega$), $R_L=10\ \Omega$: $$2I_A-I_B=4,\quad 10I_A+11I_B=8\implies I_A=\boxed{1.625\text{ A}}$$ $$I_B=\boxed{-0.750\text{ A (charging)}},\quad I_L=\boxed{0.875\text{ A}},\quad V_L=\boxed{8.75\text{ V}}$$

**12. RC transient (Capote & Mandawe, Ch. 9).** $C=50\ \mu\text{F}$, $R=20\text{ k}\Omega$, $\mathcal{E}=12\text{ V}$: $$\tau=RC=\boxed{1.00\text{ s}},\quad t_{90\%}=-\tau\ln(0.10)=\boxed{2.30\text{ s}}$$ $$v_C(1.5\text{ s})=12(1-e^{-1.5})=\boxed{9.32\text{ V}},\quad i(1.5\text{ s})=(12/20000)e^{-1.5}=\boxed{0.134\text{ mA}}$$ $$U_C=W_R=\tfrac{1}{2}C\mathcal{E}^2=\boxed{3.60\text{ mJ}}$$

## 4. Traps

- **Scalar addition:** Resolve non-collinear forces and fields into components; two equal forces at $60^\circ$ give $\sqrt{3}F$, not $2F$.
- **Double-counting signs:** Use magnitudes in Coulomb's law and assign arrows from like-repel / opposite-attract; keep algebraic signs in scalar potential $V=\sum k_e q_i/r_i$.
- **$E=0$ vs. $V=0$:** Inside a hollow conductor, $E=0$ but $V=k_e Q/R\ne0$. On a dipole bisector, $V=0$ but $E\ne0$.
- **Solid insulator vs. shell:** A uniform solid insulator has $E=k_e Q r/R^3$ inside, not zero.
- **Factor of 2:** Non-conducting sheet gives $\sigma/(2\varepsilon_0)$ per side; conducting surface or parallel plates give $\sigma/\varepsilon_0$.
- **Capacitor combinations:** Parallel adds directly ($C_1+C_2$); series adds reciprocally.
- **Battery state:** Constant $V$ gives $U\propto C$; constant $Q$ gives $U\propto1/C$.
- **Composite dielectric breakdown:** Series layers share $D$, so $E_i=D/(\varepsilon_0\varepsilon_{ri})$ peaks in the **lowest-$\varepsilon_r$** layer (such as an air gap).
- **Coaxial stress:** $E(r)=V/[r\ln(b/a)]$ peaks at the inner core ($r=a$), not the outer sheath.
- **Stretched wire:** Drawing to $nL$ at constant volume cuts area to $A/n$, so $R$ scales by $n^2$.
- **Temperature reference:** Never apply $\alpha_0$ directly at a non-zero $T_1$; use $R_2/R_1=(1+\alpha_0 T_2)/(1+\alpha_0 T_1)$ or compute $\alpha_{T_1}$ first.
- **RC charging heat:** Changing $R$ changes $\tau$ only; total resistor heat is always $\frac{1}{2}C\mathcal{E}^2$.

[^1]: Theraja Ch. 5, Ex. 5.5 (p. 219) prints $C=292\text{ pF}$ and fields $3.0, 7.5, 11.0\text{ MV/m}$ (summing to $21.5\text{ kV}$, not $5\text{ kV}$). Corrected values are shown above.

[^2]: Theraja Ch. 5, Ex. 5.9 (p. 224) prints $Q/L=8.33\times10^{-9}\text{ C/m}$ (off by $10\times$) and labels $E_a, E_b$ as $\text{V/m}$ instead of $\text{kV/m}$. Corrected values are shown above.
