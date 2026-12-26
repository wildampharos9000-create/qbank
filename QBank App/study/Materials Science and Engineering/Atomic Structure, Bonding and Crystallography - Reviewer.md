---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Materials Science and Engineering
topic: "Material properties & testing"
drill: mat-atomic-structure-bonding-and
board-subject: MD
tags:
  - materials-science-and-engineering
  - atomic-bonding
  - crystal-structures
  - miller-indices
  - x-ray-diffraction
  - reviewer
---

# Atomic Structure, Bonding and Crystallography - Reviewer

> [!abstract] What this lesson asks for
> - Compute atomic weight from isotopes, atom counts, and percent ionic character from electronegativity.
> - Link bond energy curves to melting point, modulus, and thermal expansion; classify primary and secondary bonds.
> - Recall and compute atoms per cell, coordination number, APF, and theoretical density for SC, BCC, FCC, HCP, and NaCl.
> - Evaluate interstitial holes, ceramic radius ratios, and iron allotropes with transformation temperatures.
> - Find Miller and Miller-Bravais indices, interplanar spacing, linear density, and planar density.
> - Apply Bragg's law to find diffraction angles and identify BCC or FCC lattices.

Full treatment, derivations, and worked steps: [[Atomic Structure, Bonding and Crystallography]].

## 1. Terms

- **Atomic number ($Z$), mass number, isotopes:** $Z$ counts protons (electrons in a neutral atom) and fixes the element; mass number is protons plus neutrons. Isotopes share $Z$ but differ in neutrons.
- **Atomic mass and mole:** $1\text{ amu}=1\text{ g/mol}$; one mole is $N_A=6.022\times10^{23}\text{ atoms/mol}$. Valence electrons govern bonding, electrical, and thermal behavior; electronegativity ($X$) measures attraction for bonding electrons.
- **Primary bonds:** Ionic transfers electrons between metals and nonmetals with large $\Delta X$ (hard, brittle, insulator, high $T_m$). Covalent shares electrons at similar $X$ (directional, diamond very hard, Si semiconducting). Metallic shares a delocalized electron sea (ductile, conductive; spans Hg to W).
- **Secondary bonds:** van der Waals and hydrogen bonds, about ten times weaker than primary bonds. Hold polymer chains together; give low $T_m$ in molecular solids.

![[4.1-01-bond-energy-force-curves.png|420]]
*Net energy $E(r)$ and force $F=dE/dr$ for Na-Cl; equilibrium $r_0$ lies at minimum $E$ and zero force.*

- **Bond curve vs. properties:** Deeper $|E_0|$ gives higher $T_m$. Steeper curvature $d^2E/dr^2$ at $r_0$ gives higher modulus $E$. Stronger asymmetry gives larger thermal expansion $\alpha$.
- **Solid order:** Crystalline solids have long-range periodicity; amorphous solids (glasses) have only short-range order. A **grain** is one crystal in a polycrystal; **anisotropy** means direction-dependent properties; a **whisker** is a vapor-grown single crystal.
- **Unit cells and packing:** Most metals crystallize as BCC, FCC, or HCP. Coordination number (CN) counts nearest neighbors; APF is occupied volume fraction (max $0.74$ for equal spheres). FCC stacks ABCABC; HCP stacks ABAB.

![[4.1-04-cubic-unit-cells.png|420]]
*SC, BCC, and FCC unit cells showing shared corner ($1/8$) and face ($1/2$) atoms.*

![[4.1-05-hcp-unit-cell.png|420]]
*HCP unit cell (6 atoms) and close-packed basal plane.*

- **Ceramic AX structures:** Governed by radius ratio $r_C/r_A$: CN 3 ($0.155$ to $0.225$), CN 4 zinc blende ($0.225$ to $0.414$), CN 6 NaCl rock salt ($0.414$ to $0.732$), CN 8 CsCl ($0.732$ to $1.0$).
- **Allotropy of iron:** Multiple crystal forms of one element (polymorphism in compounds). Pure Fe is BCC $\alpha$-Fe (ferrite) below $912^\circ\text{C}$, FCC $\gamma$-Fe (austenite, nonmagnetic) from $912$ to $1394^\circ\text{C}$, and BCC $\delta$-Fe above $1394^\circ\text{C}$. The $768^\circ\text{C}$ Curie point is magnetic only; "beta iron" is nonmagnetic $\alpha$-Fe.

![[4.1-13-iron-allotropes.png|420]]
*Allotropes of pure iron at atmospheric pressure, showing the $768^\circ\text{C}$ Curie point.*

- **Directions, planes, slip:** Points use $x,y,z$; directions $[uvw]$ (family $\langle uvw\rangle$); planes $(hkl)$ (family ${hkl}$). Slip systems: ${111}\langle110\rangle$ in FCC (most ductile) and ${110}\langle111\rangle$ in BCC.

![[4.1-07-miller-planes-cubic.png|420]]
*Cubic planes (100), (110), (111), and (210) with their axis intercepts.*

| Prompt cue | Answer |
| :---- | :---- |
| $\alpha$-iron / mild steel at room temp | BCC |
| $\gamma$-iron (austenite) / $\delta$-iron | FCC / BCC |
| Most ductile lattice | FCC |
| Slip plane: FCC / BCC | $(111)$ / $(110)$ |

## 2. Formulas

Constants: $N_A=6.022\times10^{23}\text{ mol}^{-1}$, $1\text{ nm}=10^{-7}\text{ cm}$, $1\text{ nm}^3=10^{-21}\text{ cm}^3$, $1\text{ eV}=1.602\times10^{-19}\text{ J}$, $1\text{ \AA}=0.1\text{ nm}$.

**Atoms and bonding**

$$A=\sum f_i A_i \qquad N=\frac{mN_A}{A} \qquad E_n=-\frac{13.6}{n^2}\text{ eV} \qquad \lambda\text{ (nm)}=\frac{1239.84}{\Delta E\text{ (eV)}}$$

$$\%\text{IC}=\left[1-e^{-0.25(X_A-X_B)^2}\right]\times100 \qquad E(r)=-\frac{A}{r}+\frac{B}{r^n} \qquad r_0=\left(\frac{nB}{A}\right)^{1/(n-1)} \qquad k=\left.\frac{d^2E}{dr^2}\right|_{r_0}$$

**Unit cells, density, and interstitial holes**

| Lattice | $n$ | Edge $a$ | CN | APF |
| :---- | :---- | :---- | :---- | :---- |
| SC | 1 | $2R$ | 6 | $\pi/6=0.524$ |
| BCC | 2 | $4R/\sqrt{3}$ | 8 | $\sqrt{3}\pi/8=0.680$ |
| FCC | 4 | $4R/\sqrt{2}$ | 12 | $\pi/(3\sqrt{2})=0.740$ |
| HCP | 6 | $2R$, $c/a=1.633$ | 12 | $0.740$ |
| Diamond cubic | 8 | $8R/\sqrt{3}$ | 4 | $\sqrt{3}\pi/16=0.340$ |

$$\text{APF}=\frac{n\frac{4}{3}\pi R^3}{V_c} \qquad V_{\text{HCP}}=\frac{3\sqrt{3}}{2}a^2c \qquad \rho=\frac{nA}{V_cN_A} \qquad \rho_{\text{ionic}}=\frac{n'(\sum A_C+\sum A_A)}{V_cN_A}$$

Units: $A$ in g/mol, $V_c$ in cm$^3$, $\rho$ in g/cm$^3$. Rock salt (NaCl): $a=2(r_C+r_A)$, $n'=4$. Hole ratios (of host $R$): FCC oct $0.414$, tet $0.225$; BCC oct $0.155$, tet $0.291$.

**Indices and X-ray diffraction**

$$d_{hkl}=\frac{a}{\sqrt{h^2+k^2+l^2}} \qquad i=-(h+k) \qquad U=\frac{2u-v}{3},\ V=\frac{2v-u}{3},\ T=-(U+V),\ W=w$$

$$\text{LD}=\frac{\text{atoms}}{\text{length}} \qquad \text{PD}=\frac{\text{atoms}}{\text{area}} \qquad n\lambda=2d\sin\theta \qquad \sin^2\theta=\frac{\lambda^2}{4a^2}(h^2+k^2+l^2)$$

![[4.1-11-bragg-geometry.png|420]]
*Bragg diffraction from atomic planes spaced by $d$; path difference is $2d\sin\theta$.*

Reflection rules: BCC allows $h+k+l$ even: $(110),(200),(211)$, $\sin^2\theta$ ratio $1:2:3$. FCC allows $h,k,l$ all odd or all even: $(111),(200)$, ratio $3:4$ ($0.75$).

## 3. Worked answers

**1. Atomic weight and % ionic character** Cu: $69.15\%$ Cu-63 ($62.9296$), $30.85\%$ Cu-65 ($64.9278$); $m=10\text{ g}$. Na ($0.9$), Cl ($3.0$).

- $A=0.6915(62.9296)+0.3085(64.9278)=63.546\text{ g/mol}$
- $N=(10\text{ g})(6.022\times10^{23})/63.546=9.48\times10^{22}\text{ atoms}$
- $\%\text{IC}=[1-e^{-0.25(3.0-0.9)^2}]\times100=66.8\%$
- $\boxed{A=63.55\text{ g/mol},\ N=9.48\times10^{22},\ \%\text{IC}=66.8\%}$

**2. Equilibrium spacing and bond energy ($\text{Na}^+\text{-Cl}^-$)** $E(r)=-1.436/r+7.32\times10^{-6}/r^8$ (eV, nm).

- $r_0=[8(7.32\times10^{-6})/1.436]^{1/7}=0.2360\text{ nm}$
- $E_0=-1.436/0.2360+7.32\times10^{-6}/0.2360^8=-5.324\text{ eV}$
- $k=[-2(1.436)/0.2360^3+72(7.32\times10^{-6})/0.2360^{10}]\times0.1602=122.5\text{ N/m}$
- $\boxed{r_0=0.236\text{ nm},\ E_0=-5.32\text{ eV},\ k=122.5\text{ N/m}}$

**3. Theoretical density (FCC Cu, BCC Fe)** Cu: $R=0.128\text{ nm}$, $A=63.55$. Fe: $R=0.124\text{ nm}$, $A=55.85$.

- $a_{\text{Cu}}=4(0.128)/\sqrt{2}=0.3620\text{ nm}$; $V_c=4.745\times10^{-23}\text{ cm}^3$
- $\rho_{\text{Cu}}=4(63.55)/[(4.745\times10^{-23})(6.022\times10^{23})]=8.90\text{ g/cm}^3$
- $a_{\text{Fe}}=4(0.124)/\sqrt{3}=0.2864\text{ nm}$; $V_c=2.348\times10^{-23}\text{ cm}^3$
- $\rho_{\text{Fe}}=2(55.85)/[(2.348\times10^{-23})(6.022\times10^{23})]=7.90\text{ g/cm}^3$
- $\boxed{\rho_{\text{Cu}}=8.90\text{ g/cm}^3,\ \rho_{\text{Fe}}=7.90\text{ g/cm}^3}$

**4. Structure ID (Cr) and HCP density (Mg)** Cr: $R=0.125\text{ nm}$, $A=52.00$, $\rho=7.19\text{ g/cm}^3$. Mg: $a=0.3209$, $c=0.5211\text{ nm}$, $A=24.31$.

- BCC test: $a=4(0.125)/\sqrt{3}=0.2887\text{ nm}$; $V_c=2.406\times10^{-23}\text{ cm}^3$
- $n=(7.19)(2.406\times10^{-23})(6.022\times10^{23})/52.00=2.003\approx2$ (BCC)
- $V_{c,\text{Mg}}=2.598(0.3209)^2(0.5211)\times10^{-21}=1.394\times10^{-22}\text{ cm}^3$
- $\rho_{\text{Mg}}=6(24.31)/[(1.394\times10^{-22})(6.022\times10^{23})]=1.74\text{ g/cm}^3$
- $\boxed{n=2\text{ (BCC)},\ \rho_{\text{Mg}}=1.74\text{ g/cm}^3}$

**5. Ionic density (NaCl)** $r_{\text{Na}^+}=0.102$, $r_{\text{Cl}^-}=0.181\text{ nm}$; $A_{\text{Na}}=22.99$, $A_{\text{Cl}}=35.45$.

- $r_C/r_A=0.564$ (CN 6, $n'=4$); $a=2(0.102+0.181)=0.566\text{ nm}$
- $V_c=(0.566)^3\times10^{-21}=1.813\times10^{-22}\text{ cm}^3$
- $\rho=4(22.99+35.45)/[(1.813\times10^{-22})(6.022\times10^{23})]=2.14\text{ g/cm}^3$
- $\boxed{\text{CN}=6,\ \rho_{\text{NaCl}}=2.14\text{ g/cm}^3}$

**6. Miller indices, planar density, and XRD** Plane cuts $\frac{1}{3}a,\frac{2}{3}b,c$. Al: $a=0.4050\text{ nm}$. Cu: $a=0.3620\text{ nm}$. BCC Fe: $a=0.2866\text{ nm}$, $\lambda=0.15406\text{ nm}$.

- Intercepts $\frac{1}{3},\frac{2}{3},1\to$ reciprocals $3,\frac{3}{2},1\to(632)$
- $d_{111,\text{Al}}=0.4050/\sqrt{3}=0.2338\text{ nm}$; $\text{PD}_{(111),\text{Cu}}=2/[(\sqrt{3}/2)(0.3620)^2]=17.6\text{ nm}^{-2}$
- Fe $(110)$: $d=0.2866/\sqrt{2}=0.2027\text{ nm}$; $\sin\theta=0.15406/[2(0.2027)]=0.3801$
- $\theta=22.34^\circ\to 2\theta=44.68^\circ$
- $\boxed{(632),\ d_{111}=0.2338\text{ nm},\ \text{PD}=17.6\text{ nm}^{-2},\ 2\theta_{110}=44.68^\circ}$

## 4. Traps

- **BCC is not close-packed:** CN 8, APF $0.68$; only FCC and HCP reach CN 12 and APF $0.74$.
- **"Nine atoms" wording:** A BCC drawing shows 9 spheres (8 corners + 1 center), but the cell owns $8(1/8)+1=2$ atoms.
- **Volume units:** $1\text{ nm}^3=10^{-21}\text{ cm}^3$ (not $10^{-7}$). Use $A$ in g/mol, never kg/mol.
- **Miller index order:** Take reciprocals *before* clearing fractions; parallel axis = $\infty\to 0$.
- **Orthogonality:** $[hkl]\perp(hkl)$ holds only in cubic crystals.
- **Iron temperatures:** Textbooks give $912$ and $1394^\circ\text{C}$; reviewers round to $910$ and $1390^\circ\text{C}$. Match the prompt.
- **Beta iron:** Nonmagnetic BCC $\alpha$-Fe above $768^\circ\text{C}$, not a separate lattice.
- **Secondary and ionic bonds:** Hydrogen bonds are secondary. No ionic bond is $100\%$ ionic (MgO $73.4\%$, NaCl $66.8\%$, SiC $11.5\%$).
- **Diffractometer angle:** Instruments report $2\theta$; Bragg's law uses $\theta$ (degree mode).
- **Close-packed planes:** FCC $(111)$ and BCC $(110)$, not FCC $(110)$ or BCC $(111)$.
- **APF vs. density:** Equal APF ($0.74$) does not mean equal density; density depends on $A$ and $R$.
