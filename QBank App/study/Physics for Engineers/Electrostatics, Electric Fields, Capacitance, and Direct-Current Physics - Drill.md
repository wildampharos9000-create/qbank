---
type: drill-set
generated: drill_to_md
drill: phys-electrostatics-electric-fields
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: Physics for Engineers
semester: 1st Year - 2nd Semester
topic: "Electrostatics, Electric Fields, Capacitance, and Direct-Current Physics"
companion: "[[Electrostatics, Electric Fields, Capacitance, and Direct-Current Physics - Reviewer]]"
tags:
  - drill
---
# Electrostatics, Electric Fields, Capacitance, and Direct-Current Physics - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Electrostatics, Electric Fields, Capacitance, and Direct-Current Physics - Reviewer]].

## Formulas from memory

> [!question]- EEF1. Coulomb's law for two point charges in a medium of relative permittivity $\varepsilon_r$, plus $k_e$ and $\varepsilon_0$
> $$F = \frac{1}{4\pi\varepsilon_0\varepsilon_r}\frac{|q_1 q_2|}{r^2} = \frac{k_e |q_1 q_2|}{\varepsilon_r r^2}$$ with $\varepsilon_0 = 8.854 \times 10^{-12}\ \text{F/m}$ and $k_e = 8.988 \times 10^9\ \text{N}\cdot\text{m}^2/\text{C}^2 \approx 9.0 \times 10^9$.

> [!question]- EEF2. Electric field intensity $\mathbf{E}$ of a point charge $Q$ and on the axis of a uniformly charged ring of radius $R$ (including $x_{\max}$)
> $$\mathbf{E} = \frac{\mathbf{F}}{q_0} = \frac{k_e Q}{r^2}\hat{\mathbf{r}}, \qquad E_{x,\text{ring}} = \frac{k_e Q x}{(x^2 + R^2)^{3/2}}$$ with peak axial field at $x_{\max} = R/\sqrt{2}$ (units: $\text{N/C} = \text{V/m}$).

> [!question]- EEF3. Electric dipole moment $\mathbf{p}$, torque $\tau$, and orientational potential energy $U$ in a uniform field $\mathbf{E}$
> $$\mathbf{p} = q\mathbf{d}, \qquad \tau = p E \sin\theta, \qquad U = -\mathbf{p}\cdot\mathbf{E} = -p E \cos\theta$$ where $\mathbf{d}$ points from $-q$ to $+q$, $p$ is in $\text{C}\cdot\text{m}$, $\tau$ in $\text{N}\cdot\text{m}$, and $U$ in $\text{J}$.

> [!question]- EEF4. Gauss's law in terms of electric field $\mathbf{E}$ and electric flux density $\mathbf{D}$
> $$\Phi_E = \oint_S \mathbf{E}\cdot d\mathbf{A} = \frac{Q_{\text{enc}}}{\varepsilon_0}, \qquad \mathbf{D} = \varepsilon_0\varepsilon_r\mathbf{E}, \qquad \oint_S \mathbf{D}\cdot d\mathbf{A} = Q_{\text{free,enc}}$$ with $\Phi_E$ in $\text{N}\cdot\text{m}^2/\text{C}$ ($\text{V}\cdot\text{m}$) and $D$ in $\text{C/m}^2$.

> [!question]- EEF5. Canonical Gauss's law electric fields: solid insulating sphere ($r \le R$), infinite line charge ($\lambda$), infinite non-conducting sheet ($\sigma$), and opposite parallel plates
> $$E_{\text{solid,in}} = \frac{k_e Q r}{R^3}, \qquad E_{\text{line}} = \frac{\lambda}{2\pi\varepsilon_0 r}, \qquad E_{\text{sheet}} = \frac{\sigma}{2\varepsilon_0}, \qquad E_{\text{plates}} = \frac{\sigma}{\varepsilon_0}$$

> [!question]- EEF6. Point-charge potential $V$, pair potential energy $U$, potential gradient $\mathbf{E}$, and energy conservation for a free charge
> $$V(r) = \frac{k_e Q}{r}, \qquad U = \frac{k_e q_1 q_2}{r_{12}}, \qquad \mathbf{E} = -\nabla V, \qquad \Delta K = -q\,\Delta V$$ with $1\ \text{V} = 1\ \text{J/C}$ and $1\ \text{eV} = 1.602 \times 10^{-19}\ \text{J}$.

> [!question]- EEF7. Geometric capacitance $C$ for parallel-plate, coaxial cylindrical, and concentric spherical capacitors
> $$C_{\text{plate}} = \frac{\varepsilon_0\varepsilon_r A}{d}, \qquad C_{\text{coax}} = \frac{2\pi\varepsilon_0\varepsilon_r L}{\ln(b/a)}, \qquad C_{\text{sphere}} = 4\pi\varepsilon_0\varepsilon_r\frac{ab}{b - a}$$ with $C$ in farads ($1\ \text{F} = 1\ \text{C/V}$).

> [!question]- EEF8. Equivalent capacitance of series composite dielectric slabs between parallel plates, and series vs. parallel capacitor combinations
> $$C_{\text{comp}} = \frac{\varepsilon_0 A}{\frac{d_1}{\varepsilon_{r1}} + \frac{d_2}{\varepsilon_{r2}} + \cdots + \frac{d_n}{\varepsilon_{rn}}}, \qquad C_{\text{par}} = \sum C_i, \qquad \frac{1}{C_{\text{ser}}} = \sum \frac{1}{C_i}$$

> [!question]- EEF9. Capacitor stored energy $U$, electrostatic energy density $u_E$, and attractive plate force $F$
> $$U = \frac{1}{2}CV^2 = \frac{1}{2}QV = \frac{Q^2}{2C}, \qquad u_E = \frac{1}{2}\varepsilon E^2 = \frac{1}{2}DE, \qquad F = \frac{Q^2}{2\varepsilon A} = \frac{1}{2}\varepsilon A E^2$$ with $U$ in $\text{J}$, $u_E$ in $\text{J/m}^3$, and $F$ in $\text{N}$.

> [!question]- EEF10. Microscopic drift current $I$, macroscopic resistance $R$, circular mils $A_{\text{CM}}$, and temperature resistance scaling $R_T$ and $\alpha_T$
> $$I = n e A v_d, \qquad R = \rho\frac{L}{A}, \qquad A_{\text{CM}} = (1000\,d_{\text{in}})^2, \qquad R_T = R_{\text{ref}}[1 + \alpha_{\text{ref}}(T - T_{\text{ref}})], \qquad \alpha_T = \frac{\alpha_0}{1 + \alpha_0 T}$$

> [!question]- EEF11. Real source terminal voltage $V_T$ (discharging vs. charging), Joule heating power $P$, and maximum power transfer $P_{\max}$
> $$V_T = \mathcal{E} - I r\ \text{(discharging)}, \qquad V_T = \mathcal{E} + I r\ \text{(charging)}, \qquad P = VI = I^2 R = \frac{V^2}{R}$$ Maximum load power occurs at $R_L = r$, giving $P_{\max} = \mathcal{E}^2/(4r)$ and $\eta = 50\%$.

> [!question]- EEF12. First-order RC charging and discharging voltage/current equations ($\tau = RC$) and total resistor heat $W_R$ during charging
> Charging: $$v_C(t) = \mathcal{E}(1 - e^{-t/\tau}), \quad i(t) = \frac{\mathcal{E}}{R}e^{-t/\tau}$$ Discharging: $$v_C(t) = V_0 e^{-t/\tau}, \quad i(t) = -\frac{V_0}{R}e^{-t/\tau}$$ Total resistor heat during full charging: $W_R = U_C = \frac{1}{2}C\mathcal{E}^2$.


## Problems with fresh numbers

### EEP1

A thin insulating ring of radius $R = 10$ cm carries a uniform positive charge $Q = 11.5\ \mu\text{C}$. Use $k_e = 8.988 \times 10^9\ \text{N}\cdot\text{m}^2/\text{C}^2$.

> [!question]- Part 1. Find the axial electric field $E_x$ at distance $x = 11$ cm from the ring center (in MN/C).
> **Hint**
>
> $E_x = k_e Q x / (x^2 + R^2)^{3/2}$ with $x$ and $R$ in meters.
>
> **Work**
>
> $E_x = \dfrac{(8.988 \times 10^9)(11.5 \times 10^{-6})(0.11)}{(0.11^2 + 0.10^2)^{3/2}} = 3.46\ \text{MN/C}$
>
> **Answer:** $E_x = 3.461$ MN/C

> [!question]- Part 2. Find the axial distance $x_{\max}$ (in cm) where the field peaks, and the maximum field $E_{\max}$ (in MN/C).
> **Hint**
>
> Set $dE_x/dx = 0$ to get $x_{\max} = R/\sqrt{2}$, then substitute into $E_x$.
>
> **Work**
>
> $x_{\max} = 10/\sqrt{2} = 7.07\ \text{cm}$; $E_{\max} = 3.98\ \text{MN/C}$
>
> **Answer:** $x_max = 7.071$ cm; $E_max = 3.978$ MN/C

### EEP2

Three thin concentric conducting spherical shells $A$, $B$, and $C$ have radii $r_A = 3$ cm, $r_B = 8$ cm, and $r_C = 10$ cm, carrying charges $Q_A = +8$ pC, $Q_B = -4$ pC, and $Q_C = +10$ pC in air. Use $k_e = 9.0 \times 10^9\ \text{N}\cdot\text{m}^2/\text{C}^2$.

> [!question]- Part 1. Find the electric potential $V_{\text{in}}$ at a point inside all three shells (in V).
> **Hint**
>
> Inside a shell of radius $R$, its potential contribution is constant at $k_e Q / R$.
>
> **Work**
>
> $V_{\text{in}} = k_e(Q_A/r_A + Q_B/r_B + Q_C/r_C) = 2.85\ \text{V}$
>
> **Answer:** $V_in = 2.850$ V

> [!question]- Part 2. At radius $r = 4$ cm (between shells $A$ and $B$), find the electric field $E$ (in V/m) and potential $V$ (in V).
> **Hint**
>
> Only $Q_A$ is enclosed at $r = 4$ cm; for potential, shell $A$ acts at distance $r$ while $B$ and $C$ contribute $k_e Q_B/r_B$ and $k_e Q_C/r_C$.
>
> **Work**
>
> $E = k_e Q_A / r^2 = 45.0\ \text{V/m}$; $V = k_e(Q_A/r + Q_B/r_B + Q_C/r_C) = 2.25\ \text{V}$
>
> **Answer:** $E = 45.00$ V/m; $V = 2.250$ V

### EEP3

Two positive point charges $Q_1 = 1.0$ nC and $Q_2 = 1.6$ nC sit $r_a = 12$ cm apart in air. Use $k_e = 9.0 \times 10^9\ \text{N}\cdot\text{m}^2/\text{C}^2$.

> [!question]- Part 1. Find the potential difference $\Delta V = V_b - V_a$ created by $Q_1$ when $Q_2$ is moved to a closer separation $r_b = 8$ cm (in V).
> **Hint**
>
> Compute $V_a = k_e Q_1 / r_a$ and $V_b = k_e Q_1 / r_b$ in meters, then $\Delta V = V_b - V_a$.
>
> **Work**
>
> $V_a = 75.0\ \text{V}$, $V_b = 112.5\ \text{V}$, $\Delta V = 112.5 - 75.0 = 37.5\ \text{V}$
>
> **Answer:** $Delta V = 37.50$ V

> [!question]- Part 2. Calculate the external work $W_{\text{ext}}$ required to bring the two charges to separation $r_b = 8$ cm (in nJ).
> **Hint**
>
> $W_{\text{ext}} = Q_2\,\Delta V$ (note $1\ \text{nC} \times 1\ \text{V} = 1\ \text{nJ}$).
>
> **Work**
>
> $W_{\text{ext}} = (1.6\ \text{nC})(37.5\ \text{V}) = 60.0\ \text{nJ}$
>
> **Answer:** $W_ext = 60.00$ nJ

### EEP4

A parallel-plate capacitor has plate area $A = 150\ \text{cm}^2$ and three series dielectric slabs, each $1.5$ mm thick, with relative permittivities $\varepsilon_{r1} = 4.5$, $\varepsilon_{r2} = 3.0$, and $\varepsilon_{r3} = 1.2$. A voltage $V = 8.0$ kV is applied across the plates ($\varepsilon_0 = 8.854 \times 10^{-12}\ \text{F/m}$).

> [!question]- Part 1. Calculate the equivalent capacitance $C$ (in pF).
> **Hint**
>
> $C = \varepsilon_0 A / (d_1/\varepsilon_{r1} + d_2/\varepsilon_{r2} + d_3/\varepsilon_{r3})$.
>
> **Work**
>
> $d_{\text{eff}} = 1.5(1/4.5 + 1/3.0 + 1/1.2)\ \text{mm}$; $C = \varepsilon_0 A / d_{\text{eff}} = 63.75\ \text{pF}$
>
> **Answer:** $C = 63.75$ pF

> [!question]- Part 2. Find the uniform electric flux density $D$ (in $\mu\text{C/m}^2$) and the peak electric field $E_3$ in the lowest-$\varepsilon_r$ layer (in MV/m).
> **Hint**
>
> $D = Q/A = CV/A$ is identical in all series layers; $E_3 = D / (\varepsilon_0 \varepsilon_{r3})$.
>
> **Work**
>
> $D = C V / A = 34.0\ \mu\text{C/m}^2$; $E_3 = D / (\varepsilon_0 \varepsilon_{r3}) = 3.20\ \text{MV/m}$
>
> **Answer:** $D = 34.00$ uC/m^2; $E_3 = 3.200$ MV/m

### EEP5

A parallel-plate air capacitor with plate area $A = 160\ \text{cm}^2$ and initial spacing $d_1 = 4.0$ mm is charged to $V_0 = 200$ V. The plate spacing is then reduced to $d_2 = 1.0$ mm ($\varepsilon_0 = 8.854 \times 10^{-12}\ \text{F/m}$).

> [!question]- Part 1. Find the initial stored energy $U_1$ (in $\mu\text{J}$).
> **Hint**
>
> Compute $C_1 = \varepsilon_0 A / d_1$, then $U_1 = \frac{1}{2} C_1 V_0^2$.
>
> **Work**
>
> $U_1 = \frac{1}{2}(\varepsilon_0 A / d_1)V_0^2 = 0.708\ \mu\text{J}$
>
> **Answer:** $U_1 = 0.7083$ uJ

> [!question]- Part 2. Find the signed energy change $\Delta U_V = U_2 - U_1$ if the $200$ V supply stays connected, and $\Delta U_Q = U_2 - U_1$ if the supply is disconnected first (both in $\mu\text{J}$).
> **Hint**
>
> Constant $V$: $U_2 = \frac{1}{2}C_2 V_0^2$. Constant $Q$: $U_2 = Q^2/(2C_2) = U_1 (C_1/C_2)$.
>
> **Work**
>
> Constant $V$: $\Delta U_V = 2.125\ \mu\text{J}$; Constant $Q$: $\Delta U_Q = 0.177 - 0.708 = -0.531\ \mu\text{J}$
>
> **Answer:** $Delta U_V = 2.125$ uJ; $Delta U_Q = -0.5312$ uJ

### EEP6

A $230$ V, $100$ W metal-filament lamp operates at $2020\ ^\circ\text{C}$. The wire diameter is $d = 0.025$ mm, its resistivity at $20\ ^\circ\text{C}$ is $\rho_{20} = 4.3\ \mu\Omega\cdot\text{cm}$, and its temperature coefficient at $20\ ^\circ\text{C}$ is $\alpha_{20} = 0.005\ ^\circ\text{C}^{-1}$.

> [!question]- Part 1. Find the hot operating resistance $R_{\text{hot}}$ and the cold resistance $R_{20}$ at $20\ ^\circ\text{C}$ (in $\Omega$).
> **Hint**
>
> $R_{\text{hot}} = V^2/P$, and $R_{20} = R_{\text{hot}} / [1 + \alpha_{20}(T_{\text{hot}} - 20)]$.
>
> **Work**
>
> $R_{\text{hot}} = 230^2 / 100 = 529.0\ \Omega$; $R_{20} = 529.0 / [1 + 0.005(2020 - 20)] = 48.09\ \Omega$
>
> **Answer:** $R_hot = 529.0$ ohm; $R_20 = 48.09$ ohm

> [!question]- Part 2. Find the required filament length $L$ (in cm).
> **Hint**
>
> Convert $\rho_{20} = 4.3 \times 10^{-8}\ \Omega\cdot\text{m}$ and $A = \pi d^2 / 4$, then $L = R_{20} A / \rho_{20}$.
>
> **Work**
>
> $L = R_{20}(\pi d^2 / 4)/\rho_{20} = 54.9\ \text{cm}$
>
> **Answer:** $L = 54.90$ cm

### EEP7

Two batteries $A$ ($\mathcal{E}_A = 22$ V, $r_A = 2.0\ \Omega$) and $B$ ($\mathcal{E}_B = 10$ V, $r_B = 1.0\ \Omega$) are connected in parallel across a load resistor $R_L = 15\ \Omega$. Define upward currents $I_A$ and $I_B$ leaving each positive terminal into the top load node (so a negative current means the battery is being charged).

> [!question]- Part 1. Using Kirchhoff's rules, find the signed branch currents $I_A$ and $I_B$ (in A).
> **Hint**
>
> Write KVL around the left loop ($\mathcal{E}_A - r_A I_A + r_B I_B - \mathcal{E}_B = 0$) and right loop ($\mathcal{E}_B - r_B I_B - R_L(I_A + I_B) = 0$).
>
> **Work**
>
> Solving the two loop equations gives $I_A = 4.298\ \text{A}$ (discharging) and $I_B = -3.404\ \text{A}$ (charging).
>
> **Answer:** $I_A = 4.298$ A; $I_B = -3.404$ A

> [!question]- Part 2. Find the load current $I_L$ (in A) and terminal voltage $V_L$ across the load (in V).
> **Hint**
>
> $I_L = I_A + I_B$ and $V_L = I_L R_L = \mathcal{E}_A - I_A r_A$.
>
> **Work**
>
> $I_L = 4.298 + (-3.404) = 0.894\ \text{A}$; $V_L = (0.894)(15) = 13.40\ \text{V}$
>
> **Answer:** $I_L = 0.8936$ A; $V_L = 13.40$ V

### EEP8

An uncharged $50\ \mu\text{F}$ capacitor is connected in series with a $25\ \text{k}\Omega$ resistor and an ideal $24$ V DC supply at $t = 0$.

> [!question]- Part 1. Find the RC time constant $\tau$ (in s) and the capacitor voltage $v_C$ at $t = 1.5$ s (in V).
> **Hint**
>
> $\tau = RC$ (with $\text{k}\Omega \times \mu\text{F} = \text{ms}$), and $v_C(t) = \mathcal{E}(1 - e^{-t/\tau})$.
>
> **Work**
>
> $\tau = (25\times 10^3)(50\times 10^{-6}) = 1.25\ \text{s}$; $v_C(1.5\ \text{s}) = 24(1 - e^{-1.5/1.25}) = 16.77\ \text{V}$
>
> **Answer:** $tau = 1.250$ s; $v_C = 16.77$ V

> [!question]- Part 2. Find the time $t_{90\%}$ to reach $90\%$ of the final voltage (in s), and the total heat $W_R$ dissipated in the resistor once fully charged (in mJ).
> **Hint**
>
> Solve $1 - e^{-t/\tau} = 0.90 \implies t = -\tau\ln(0.10)$; total resistor heat equals final stored energy $W_R = \frac{1}{2}C\mathcal{E}^2$.
>
> **Work**
>
> $t_{90\%} = -(1.25)\ln(0.10) = 2.88\ \text{s}$; $W_R = \frac{1}{2}(50\times 10^{-6})(24)^2 = 14.40\ \text{mJ}$
>
> **Answer:** $t_90% = 2.878$ s; $W_R = 14.40$ mJ


## Terms

> [!question]- EET1. Charge conservation and charge quantization
> An isolated system keeps constant net charge (electrons only transfer between bodies), and every free charge is an integer multiple of $e = 1.602 \times 10^{-19}\ \text{C}$. Identical conducting spheres split charge equally on contact: $(Q_1 + Q_2)/2$.

> [!question]- EET2. Conductors vs. dielectrics (insulators)
> Conductors contain mobile free electrons that move through the lattice under a field; dielectrics hold bound electrons that cannot roam freely and instead polarize slightly to oppose an applied field.

> [!question]- EET3. Electric field intensity ($\mathbf{E}$) and electric dipole ($\mathbf{p}$)
> $\mathbf{E} = \mathbf{F}/q_0$ ($\text{N/C} = \text{V/m}$) is the force per unit positive test charge, pointing away from $+$ and toward $-$. A dipole consists of $+q$ and $-q$ separated by $\mathbf{d}$ (from $-q$ to $+q$) with moment $\mathbf{p} = q\mathbf{d}$.

> [!question]- EET4. Electric flux ($\Phi_E$) and electric flux density ($\mathbf{D}$)
> $\Phi_E = \int \mathbf{E}\cdot d\mathbf{A}$ ($\text{N}\cdot\text{m}^2/\text{C}$) measures field lines piercing an area. $\mathbf{D} = \varepsilon\mathbf{E}$ ($\text{C/m}^2$) is electric displacement, whose normal component stays continuous across a free-charge-free dielectric boundary.

> [!question]- EET5. Conductor in electrostatic equilibrium (and Faraday cage shielding)
> When no current flows, $\mathbf{E} = 0$ inside the metal, all excess charge sits on the outer surface with $E_{\text{surf}} = \sigma/\varepsilon_0$ normal to the surface, and the entire conductor is an equipotential volume that shields its interior.

> [!question]- EET6. Electric potential ($V$) and equipotential surface
> Electric potential is potential energy per unit positive charge ($1\ \text{V} = 1\ \text{J/C}$). An equipotential surface has constant $V$ everywhere, requires zero work to move a charge along it, and always meets electric field lines at $90^\circ$.

> [!question]- EET7. Dielectric strength ($E_{\max}$) and corona discharge
> Dielectric strength is the maximum electric field an insulator withstands before sparking into conduction (dry air at STP is $3.0 \times 10^6\ \text{V/m} = 30\ \text{kV/cm}$). Sharp tips have small radius $r$, raising $E = V/r$ and initiating corona discharge.

> [!question]- EET8. Capacitance ($C$) and relative permittivity ($\varepsilon_r$)
> Capacitance $C = Q/V$ ($1\ \text{F} = 1\ \text{C/V}$) is the charge stored per volt, set purely by geometry and permittivity. Relative permittivity $\varepsilon_r$ (dielectric constant $\kappa$) is the factor by which a dielectric raises capacitance over vacuum.

> [!question]- EET9. Electron drift velocity ($v_d$) vs. electric field propagation speed
> Free electrons drift slowly (typically $< 1\ \text{mm/s}$) opposite to $\mathbf{E}$ and conventional current $I$, while the electric field signal propagates along the wire near light speed ($\sim 2 \times 10^8\ \text{m/s}$).

> [!question]- EET10. Electromotive force ($\mathcal{E}$), internal resistance ($r$), and RC time constant ($\tau = RC$)
> EMF $\mathcal{E}$ is a source's open-circuit voltage and $r$ is its series internal resistance. The RC time constant $\tau = RC$ (s) is the time for charging to reach $63.2\%$ or decay to $36.8\%$ ($5\tau = 99.3\%$ is steady state).


## Theory check

> [!question]- EEC1. Does $E = 0$ imply $V = 0$, or does $V = 0$ imply $E = 0$?
> Neither. Inside a charged hollow conducting sphere, $E = 0$ while $V = k_e Q / R \ne 0$. On the perpendicular bisector of an electric dipole, $V = 0$ everywhere while $\mathbf{E}$ points strongly from $+$ to $-$.

> [!question]- EEC2. How does the interior electric field ($r < R$) of a conducting spherical shell differ from a uniformly charged solid insulating sphere?
> Inside a conducting shell, $Q_{\text{enc}} = 0$ so $E = 0$ and $V$ is flat. Inside a uniform solid insulator, enclosed charge scales as $(r/R)^3$, so $E = k_e Q r / R^3$ rises linearly from $0$ at the center to the surface value.

> [!question]- EEC3. Why is the electric field just outside a charged conductor ($\sigma/\varepsilon_0$) twice that of an infinite non-conducting sheet ($\sigma/(2\varepsilon_0)$)?
> A non-conducting sheet sends flux symmetrically out both faces of a Gaussian pillbox ($2EA = \sigma A/\varepsilon_0$), whereas a conductor has $E = 0$ inside, so all flux exits through one exterior face ($EA = \sigma A/\varepsilon_0$).

> [!question]- EEC4. Where does insulation breakdown start first in (a) a series composite parallel-plate capacitor and (b) a coaxial cable?
> (a) In the layer with the lowest $\varepsilon_r$ (such as a trapped air gap), because uniform $D$ makes $E_i = D/(\varepsilon_0\varepsilon_{ri})$ largest there. (b) At the inner conductor surface ($r = a$), where $E(r) = V/[r\ln(b/a)]$ peaks.

> [!question]- EEC5. A dielectric slab with $\varepsilon_r = 4$ is inserted into a charged air capacitor. What happens to $C$, $V$, $Q$, and $U$ if the battery (a) stays connected or (b) is disconnected first?
> (a) Connected (constant $V$): $C \to 4C_0$, $V$ unchanged, $Q \to 4Q_0$, and $U = \frac{1}{2}CV^2 \to 4U_0$. (b) Disconnected (constant $Q$): $C \to 4C_0$, $Q$ unchanged, $V \to V_0/4$, and $U = Q^2/(2C) \to U_0/4$.

> [!question]- EEC6. If a copper wire of resistance $R$ is drawn uniformly to $n$ times its original length at constant volume, how does its resistance change?
> Constant volume ($AL = A'L'$) forces $A' = A/n$ when $L' = nL$, so $R' = \rho(nL)/(A/n) = n^2 R$. Doubling length quadruples resistance.

> [!question]- EEC7. At what load resistance $R_L$ does a real DC source $(\mathcal{E}, r)$ deliver maximum power, and what is the electrical efficiency at that operating point?
> Maximum power transfer occurs at $R_L = r$, giving $P_{\max} = \mathcal{E}^2/(4r)$. Because equal power is dissipated in $R_L$ and $r$, the electrical efficiency is $\eta = R_L/(R_L + r) = 50\%$.

> [!question]- EEC8. How does an initially uncharged capacitor behave at $t = 0^+$ and $t \to \infty$ in an RC charging circuit, and does lowering $R$ reduce total heat wasted during charging?
> At $t = 0^+$ it acts like a short circuit ($v_C = 0$, $i = \mathcal{E}/R$); as $t \to \infty$ it acts like an open circuit ($v_C = \mathcal{E}$, $i = 0$). Lowering $R$ speeds up charging ($\tau = RC$) but never changes total heat wasted, which is always $W_R = \frac{1}{2}C\mathcal{E}^2$ (50% of battery work).
