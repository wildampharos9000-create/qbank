---
type: drill-set
generated: drill_to_md
drill: mat-atomic-structure-bonding-and
area: Machine Design, Materials and Shop Practice (MDSP)
subject: Materials Science and Engineering
semester: 3rd Year - 2nd Semester
topic: "Atomic Structure, Bonding and Crystallography"
companion: "[[Atomic Structure, Bonding and Crystallography - Reviewer]]"
tags:
  - drill
---
# Atomic Structure, Bonding and Crystallography - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Atomic Structure, Bonding and Crystallography - Reviewer]].

## Formulas from memory

> [!question]- ASBF1. Atomic weight $A$ from isotope abundances and number of atoms $N$ in a sample of mass $m$
> $$A = \sum f_i A_i \qquad N = \frac{m N_A}{A}$$ with $N_A = 6.022 \times 10^{23}\ \text{atoms/mol}$, $m$ in g, and $A$ in g/mol (1 amu/atom = 1 g/mol).

> [!question]- ASBF2. Bohr hydrogen energy level $E_n$ and emitted photon wavelength $\lambda$ from $\Delta E$
> $$E_n = -\frac{13.6}{n^2}\ \text{eV} \qquad \lambda\,(\text{nm}) = \frac{1239.84}{\Delta E\,(\text{eV})}$$ where $\Delta E = 13.6\left(\frac{1}{n_f^2} - \frac{1}{n_i^2}\right)\ \text{eV}$.

> [!question]- ASBF3. Percent ionic character ($\%\text{IC}$) of a bond from Pauling electronegativities $X_A$ and $X_B$
> $$\text{\%IC} = \left\{1 - \exp\left[-0.25(X_A - X_B)^2\right]\right\} \times 100$$

> [!question]- ASBF4. Ion-pair potential energy $E(r)$, equilibrium spacing $r_0$, and bond stiffness $k$
> $$E(r) = -\frac{A}{r} + \frac{B}{r^n} \qquad r_0 = \left(\frac{nB}{A}\right)^{1/(n-1)} \qquad k = \left.\frac{d^2 E}{dr^2}\right|_{r_0}$$

> [!question]- ASBF5. Atomic packing factor (APF) definition and exact values for SC, BCC, FCC, and HCP
> $$\text{APF} = \frac{n \cdot \frac{4}{3}\pi R^3}{V_c}$$ Values: SC $= \frac{\pi}{6} = 0.524$, BCC $= \frac{\sqrt{3}\pi}{8} = 0.680$, FCC $= \text{HCP} = \frac{\pi}{3\sqrt{2}} = 0.740$.

> [!question]- ASBF6. Lattice parameter $a$ in terms of atomic radius $R$ for SC, BCC, FCC, and diamond cubic cells
> SC: $a = 2R$; BCC: $a = \frac{4R}{\sqrt{3}}$; FCC: $a = \frac{4R}{\sqrt{2}} = 2\sqrt{2}\,R$; Diamond cubic: $a = \frac{8R}{\sqrt{3}}$.

> [!question]- ASBF7. Unit cell volume $V_c$ and ideal $c/a$ ratio of an HCP crystal
> $$V_{\text{HCP}} = \frac{3\sqrt{3}}{2} a^2 c \qquad \left(\frac{c}{a}\right)_{\text{ideal}} = \sqrt{\frac{8}{3}} = 1.633$$ with $n = 6$ atoms per unit cell.

> [!question]- ASBF8. Theoretical density $\rho$ of a pure metal and of an ionic ceramic
> $$\rho_{\text{metal}} = \frac{n A}{V_c N_A} \qquad \rho_{\text{ionic}} = \frac{n'\left(\sum A_C + \sum A_A\right)}{V_c N_A}$$ with $V_c$ in $\text{cm}^3$ ($1\ \text{nm}^3 = 10^{-21}\ \text{cm}^3$), $A$ in g/mol, and $\rho$ in $\text{g/cm}^3$.

> [!question]- ASBF9. Interplanar spacing $d_{hkl}$ in a cubic crystal
> $$d_{hkl} = \frac{a}{\sqrt{h^2 + k^2 + l^2}}$$

> [!question]- ASBF10. Miller-Bravais third index relation for hexagonal planes $(hkil)$ and direction conversion $[uvw] \to [UVTW]$
> $$i = -(h+k) \qquad U = \frac{2u-v}{3},\ V = \frac{2v-u}{3},\ T = -(U+V),\ W = w$$ (then clear fractions).

> [!question]- ASBF11. Linear density (LD) along a crystallographic direction and planar density (PD) on a crystallographic plane
> $$\text{LD} = \frac{\text{atoms centered on the vector}}{\text{length of the vector}} \qquad \text{PD} = \frac{\text{atoms centered in the plane}}{\text{area of the plane in the cell}}$$

> [!question]- ASBF12. Bragg's law and its combined cubic crystal form for $\sin^2\theta$
> $$n\lambda = 2 d_{hkl} \sin\theta \qquad \sin^2\theta = \frac{\lambda^2}{4a^2}(h^2 + k^2 + l^2)$$ where $\theta$ is the Bragg angle (half the detector angle $2\theta$).


## Problems with fresh numbers

### ASBP1

A naturally occurring metal has two isotopes: 64% of mass 82.0 amu and the remainder of mass 83.0 amu. Consider a 10 g sample of this metal ($N_A = 6.022 \times 10^{23}\ \text{atoms/mol}$).

> [!question]- Part 1. Find the atomic weight $A$ in g/mol.
> **Hint**
>
> $A = f_1 A_1 + (1 - f_1) A_2$
>
> **Work**
>
> $A = (0.64)(82.0) + (0.36)(83.0) = 82.36\ \text{g/mol}$
>
> **Answer:** $A = 82.36$ g/mol

> [!question]- Part 2. Find the number of atoms in the 10 g sample, expressed in $\times 10^{22}$ atoms.
> **Hint**
>
> $N = m N_A / A$; divide by $10^{22}$ so $N_{22} = 60.22\,m / A$.
>
> **Work**
>
> $N = \frac{(10)(6.022 \times 10^{23})}{ 82.36 } = 7.31 \times 10^{22}\ \text{atoms}$
>
> **Answer:** $N = 7.312$ x10^22 atoms

### ASBP2

A binary compound forms between element A (Pauling electronegativity $X_A = 0.8$) and element B ($X_B = 3.4$).

> [!question]- Part 1. Calculate the percent ionic character of the A-B bond.
> **Hint**
>
> $\%\text{IC} = \left[1 - \exp(-0.25(X_A - X_B)^2)\right] \times 100$
>
> **Work**
>
> $\Delta X = |3.4 - 0.8| = 2.6$; $\%\text{IC} = \left[1 - \exp(-0.25(2.6)^2)\right] \times 100 = 81.5\%$
>
> **Answer:** $%IC = 81.55$ %

> [!question]- Part 2. Calculate the corresponding percent covalent character.
> **Hint**
>
> $\%\text{covalent} = 100 - \%\text{IC}$
>
> **Work**
>
> $\%\text{covalent} = 100 - 81.5 = 18.5\%$
>
> **Answer:** $%Cov = 18.45$ %

### ASBP3

An isolated ion pair has net potential energy $E(r) = -\frac{A}{r} + \frac{B}{r^n}$ (in eV, with $r$ in nm), where $A = 2.20\ \text{eV}\cdot\text{nm}$, $B = 7.0 \times 10^{-6}\ \text{eV}\cdot\text{nm}^{ 10 }$, and $n = 10$. Use $1\ \text{eV} = 1.602 \times 10^{-19}\ \text{J}$.

> [!question]- Part 1. Find the equilibrium interionic spacing $r_0$ in nm.
> **Hint**
>
> Set $dE/dr = 0$ to get $r_0 = (nB/A)^{1/(n-1)}$.
>
> **Work**
>
> $r_0 = \left(\frac{(10)(7.0 \times 10^{-6})}{ 2.20 }\right)^{1/(10-1)} = 0.3164\ \text{nm}$
>
> **Answer:** $r_0 = 0.3164$ nm

> [!question]- Part 2. Find the equilibrium bond energy $E_0$ in eV (include the negative sign).
> **Hint**
>
> $E_0 = -A/r_0 + B/r_0^n$
>
> **Work**
>
> $E_0 = -\frac{ 2.20 }{ 0.3164 } + \frac{ 7.0 \times 10^{-6}}{(0.3164)^{ 10 }} = -6.26\ \text{eV}$
>
> **Answer:** $E_0 = -6.257$ eV

> [!question]- Part 3. Find the bond stiffness $k = d^2E/dr^2$ at $r_0$ in N/m.
> **Hint**
>
> $k = -2A/r_0^3 + n(n+1)B/r_0^{n+2}$ in $\text{eV/nm}^2$, then multiply by $0.1602$ to convert to N/m.
>
> **Work**
>
> $k = 624.8\ \text{eV/nm}^2 \times 0.1602 = 100.1\ \text{N/m}$
>
> **Answer:** $k = 100.1$ N/m

### ASBP4

A pure metal has an FCC crystal structure ($n = 4$), atomic radius $R = 0.154\ \text{nm}$, and atomic weight $A = 38\ \text{g/mol}$ ($N_A = 6.022 \times 10^{23}\ \text{atoms/mol}$).

> [!question]- Part 1. Find the cubic lattice parameter $a$ in nm.
> **Hint**
>
> In FCC, atoms touch along the face diagonal: $a\sqrt{2} = 4R$.
>
> **Work**
>
> $a = \frac{4(0.154)}{\sqrt{2}} = 0.4356\ \text{nm}$
>
> **Answer:** $a = 0.4356$ nm

> [!question]- Part 2. Find the theoretical density $\rho$ in $\text{g/cm}^3$.
> **Hint**
>
> $\rho = nA / (a^3 \times 10^{-21} \times N_A) = 4A / (602.2\,a^3)$ with $a$ in nm.
>
> **Work**
>
> $V_c = (0.4356)^3 = 0.08264\ \text{nm}^3$; $\rho = \frac{4(38)}{(0.08264)(602.2)} = 3.05\ \text{g/cm}^3$
>
> **Answer:** $rho = 3.054$ g/cm^3

### ASBP5

An HCP metal ($n = 6$) has basal lattice parameter $a = 0.270\ \text{nm}$, cell height $c = 0.495\ \text{nm}$, and atomic weight $A = 90\ \text{g/mol}$.

> [!question]- Part 1. Find the $c/a$ ratio.
> **Hint**
>
> Divide $c$ by $a$ and compare with the ideal value 1.633.
>
> **Work**
>
> $c/a = 0.495 / 0.270 = 1.833$
>
> **Answer:** $c/a = 1.833$

> [!question]- Part 2. Find the unit cell volume $V_c$ in $\text{nm}^3$.
> **Hint**
>
> $V_c = \frac{3\sqrt{3}}{2} a^2 c$
>
> **Work**
>
> $V_c = \frac{3\sqrt{3}}{2}(0.270)^2(0.495) = 0.0938\ \text{nm}^3$
>
> **Answer:** $V_c = 0.09375$ nm^3

> [!question]- Part 3. Find the theoretical density $\rho$ in $\text{g/cm}^3$.
> **Hint**
>
> $\rho = 6A / (602.2\,V_c)$ with $V_c$ in $\text{nm}^3$.
>
> **Work**
>
> $\rho = \frac{6(90)}{(0.0938)(602.2)} = 9.56\ \text{g/cm}^3$
>
> **Answer:** $rho = 9.565$ g/cm^3

### ASBP6

An AX ionic ceramic crystallizes in the rock salt (NaCl) structure ($n' = 4$ formula units per cell) with cation radius $r_C = 0.110\ \text{nm}$, anion radius $r_A = 0.159\ \text{nm}$, cation atomic weight $A_C = 40\ \text{g/mol}$, and anion atomic weight $A_A = 40\ \text{g/mol}$.

> [!question]- Part 1. Find the radius ratio $r_C / r_A$ (confirming octahedral CN 6).
> **Hint**
>
> Divide $r_C$ by $r_A$; rock salt lies in $0.414 \le r_C/r_A < 0.732$.
>
> **Work**
>
> $r_C/r_A = 0.110 / 0.159 = 0.692$
>
> **Answer:** $r_C/r_A = 0.6918$

> [!question]- Part 2. Find the cubic edge length $a$ in nm.
> **Hint**
>
> Cations and anions touch along the cell edge: $a = 2(r_C + r_A)$.
>
> **Work**
>
> $a = 2(0.110 + 0.159) = 0.538\ \text{nm}$
>
> **Answer:** $a = 0.5380$ nm

> [!question]- Part 3. Find the theoretical density $\rho$ in $\text{g/cm}^3$.
> **Hint**
>
> $\rho = n'(A_C + A_A) / (602.2\,a^3)$ with $n' = 4$ and $a$ in nm.
>
> **Work**
>
> $\rho = \frac{4(40 + 40)}{(0.538)^3(602.2)} = 3.41\ \text{g/cm}^3$
>
> **Answer:** $rho = 3.412$ g/cm^3

### ASBP7

An FCC metal has atomic radius $R = 0.146\ \text{nm}$ (so $a = 4R/\sqrt{2} = 0.4130\ \text{nm}$).

> [!question]- Part 1. Find the linear density $\text{LD}_{[110]}$ along the close-packed $[110]$ direction in $\text{nm}^{-1}$.
> **Hint**
>
> The face diagonal has length $a\sqrt{2} = 4R$ and contains 2 equivalent atom centers.
>
> **Work**
>
> $\text{LD}_{[110]} = \frac{2}{a\sqrt{2}} = \frac{2}{(0.4130)\sqrt{2}} = 3.42\ \text{nm}^{-1}$
>
> **Answer:** $LD_[110] = 3.425$ nm^-1

> [!question]- Part 2. Find the planar density $\text{PD}_{(100)}$ on the $(100)$ face in $\text{nm}^{-2}$.
> **Hint**
>
> An FCC $(100)$ face has $4(\frac{1}{4}) + 1 = 2$ atoms in area $a^2$.
>
> **Work**
>
> $\text{PD}_{(100)} = \frac{2}{(0.4130)^2} = 11.7\ \text{nm}^{-2}$
>
> **Answer:** $PD_(100) = 11.73$ nm^-2

> [!question]- Part 3. Find the planar density $\text{PD}_{(111)}$ on the close-packed $(111)$ plane in $\text{nm}^{-2}$.
> **Hint**
>
> The $(111)$ triangle has area $\frac{\sqrt{3}}{2}a^2$ and holds $3(\frac{1}{6}) + 3(\frac{1}{2}) = 2$ atoms.
>
> **Work**
>
> $\text{PD}_{(111)} = \frac{4}{\sqrt{3}(0.4130)^2} = 13.5\ \text{nm}^{-2}$
>
> **Answer:** $PD_(111) = 13.54$ nm^-2

### ASBP8

A BCC metal with lattice parameter $a = 0.284\ \text{nm}$ is analyzed by X-ray diffraction using monochromatic radiation of wavelength $\lambda = 0.17902\ \text{nm}$ (first-order reflection, $n = 1$).

> [!question]- Part 1. Find the interplanar spacing $d_{110}$ in nm.
> **Hint**
>
> $d_{hkl} = a / \sqrt{h^2 + k^2 + l^2}$
>
> **Work**
>
> $d_{110} = \frac{ 0.284 }{\sqrt{1^2 + 1^2 + 0^2}} = 0.2008\ \text{nm}$
>
> **Answer:** $d_110 = 0.2008$ nm

> [!question]- Part 2. Find the diffractometer angle $2\theta$ for the $(110)$ peak in degrees.
> **Hint**
>
> $\sin\theta = \lambda / (2 d_{110})$, then double $\theta$.
>
> **Work**
>
> $\sin\theta = \frac{ 0.17902 }{2(0.2008)} = 0.4457$; $2\theta_{110} = 52.94^\circ$
>
> **Answer:** $2theta_110 = 52.94$ deg

> [!question]- Part 3. Find the diffractometer angle $2\theta$ for the second allowed BCC peak $(200)$ in degrees.
> **Hint**
>
> $d_{200} = a / 2$, then $\sin\theta = \lambda / (2 d_{200})$.
>
> **Work**
>
> $d_{200} = 0.1420\ \text{nm}$; $\sin\theta = 0.6304$; $2\theta_{200} = 78.15^\circ$
>
> **Answer:** $2theta_200 = 78.15$ deg


## Terms

> [!question]- ASBT1. Valence electrons
> The electrons in the outermost shell of an atom; they participate in chemical bonding and control most electrical, thermal, and chemical properties of a material.

> [!question]- ASBT2. Electronegativity
> The tendency of an atom to attract electrons to itself in a bond (Pauling scale from about 0.7 for Cs to 4.0 for F; rises across a period and falls down a group).

> [!question]- ASBT3. Hydrogen bond
> The strongest secondary bond, a permanent-dipole attraction in which a hydrogen atom covalently bonded to F, O, or N is attracted to a neighboring electronegative atom (such as in $\text{H}_2\text{O}$).

> [!question]- ASBT4. Space lattice and unit cell
> A space lattice is an infinite 3D array of points with identical surroundings; a unit cell is the smallest repeating block that generates the entire crystal by translation.

> [!question]- ASBT5. Coordination number (CN)
> The number of nearest-neighbor atoms or ions directly touching a given atom or ion (SC 6, BCC 8, FCC and HCP 12).

> [!question]- ASBT6. Atomic packing factor (APF)
> The fraction of unit cell volume occupied by hard-sphere atoms (SC 0.52, BCC 0.68, FCC and HCP 0.74).

> [!question]- ASBT7. Interstitial site
> A void between host atoms in a crystal lattice where smaller foreign atoms (such as C, N, H, or B) can sit; octahedral and tetrahedral holes are the two main types.

> [!question]- ASBT8. Polymorphism and allotropy
> Polymorphism is the ability of a solid to exist in more than one crystal structure; when the solid is a pure element (such as iron or carbon), it is called allotropy.

> [!question]- ASBT9. Curie point of iron ($A_2$ point)
> The temperature (768 deg C) above which $\alpha$-iron loses ferromagnetism and becomes paramagnetic with no change in its BCC crystal structure.

> [!question]- ASBT10. Miller indices $(hkl)$
> Three integers specifying the orientation of a family of parallel crystallographic planes, obtained by taking reciprocals of the axis intercepts and clearing fractions.

> [!question]- ASBT11. Whisker
> A tiny, nearly defect-free single crystal grown from vapor deposition, possessing very high strength and used to reinforce composites.

> [!question]- ASBT12. Anisotropy
> The directional dependence of physical or mechanical properties in a single crystal; a polycrystal with randomly oriented grains is nearly isotropic overall.


## Theory check

> [!question]- ASBC1. How do ionic, covalent, and metallic bonds differ in directionality, ductility, and electrical conductivity?
> Ionic: nondirectional electron transfer, hard, brittle, insulator. Covalent: directional electron sharing, very hard or semiconducting, poor conductor. Metallic: nondirectional delocalized electron sea, ductile, high electrical and thermal conductivity.

> [!question]- ASBC2. Why does a deep bond-energy well produce high melting point, high elastic modulus, and low thermal expansion together?
> A deep well requires more thermal energy to separate atoms (high $T_m$), has steeper curvature $d^2E/dr^2$ at $r_0$ (high $E$), and is narrower and more symmetric so thermal vibration shifts the mean spacing less (low $\alpha$).

> [!question]- ASBC3. Why do thermoplastics soften when heated while thermosets and vulcanized rubber do not melt?
> Thermoplastic chains are held together only by weak secondary (van der Waals or hydrogen) bonds that break on heating, whereas thermosets and vulcanized rubber have strong covalent cross-links tying the chains together.

> [!question]- ASBC4. State the crystal structure and stability temperature ranges of the three allotropes of pure iron (textbook and reviewer conventions).
> $\alpha$-Fe (ferrite) is BCC below 912 deg C (reviewer: 910 deg C); $\gamma$-Fe (austenite) is FCC from 912 to 1394 deg C (reviewer: 910 to 1390 deg C); $\delta$-Fe is BCC from 1394 to 1538 deg C. 'Beta iron' is only nonmagnetic BCC $\alpha$-iron above 768 deg C, not a separate lattice.

> [!question]- ASBC5. Why is FCC metal generally more ductile than HCP metal at room temperature even though both have APF = 0.74 and CN = 12?
> FCC has four non-parallel close-packed $\{111\}$ planes each with three $\langle 110\rangle$ directions (12 slip systems), while HCP has only one basal $(0001)$ slip plane with three $\langle 11\bar{2}0\rangle$ directions (3 slip systems at room temperature).

> [!question]- ASBC6. How does the stacking sequence of close-packed planes distinguish HCP from FCC?
> HCP repeats every two layers as ABAB... on $(0001)$ basal planes; FCC repeats every three layers as ABCABC... on $\{111\}$ planes.

> [!question]- ASBC7. FCC is more densely packed than BCC (APF 0.74 vs 0.68), yet FCC $\gamma$-iron dissolves much more carbon than BCC $\alpha$-iron. Why?
> Carbon solubility depends on the size of the largest single interstitial hole, not total free volume. FCC has larger octahedral holes ($0.414R$) than BCC's largest tetrahedral holes ($0.291R$), so carbon strains the FCC lattice less.

> [!question]- ASBC8. What are the critical radius ratio ($r_C/r_A$) thresholds for CN 3, 4, 6, and 8 in ionic ceramics, and which crystal structures correspond to CN 4, 6, and 8?
> CN 3: 0.155 to 0.225 (triangular); CN 4: 0.225 to 0.414 (tetrahedral, zinc blende); CN 6: 0.414 to 0.732 (octahedral, rock salt / NaCl); CN 8: 0.732 to 1.0 (cubic, CsCl).

> [!question]- ASBC9. How do you identify BCC vs FCC from the first two X-ray diffraction peaks, and why are (100) and (111) absent in BCC?
> Take $\sin^2\theta_1 / \sin^2\theta_2$: 0.50 (2:4) indicates BCC ($h+k+l$ must be even, starting at 110, 200, 211), whereas 0.75 (3:4) indicates FCC ($h,k,l$ all odd or all even, starting at 111, 200, 220). In BCC, the body-centered atom scatters out of phase with corner atoms whenever $h+k+l$ is odd.

> [!question]- ASBC10. Why does a reviewer question asking for 'a unit cell that contains nine atoms' key to BCC, and how many atoms does a BCC cell actually own?
> A drawn BCC unit cell displays nine whole spheres (8 corners plus 1 body center), which is the picture-counting reading behind that reviewer item; by lattice sharing, the cell actually owns $8(\frac{1}{8}) + 1 = 2$ atoms.
