---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Chemistry for Engineers
topic: "Chemistry"
drill: chem-matter-atomic-structure-periodicity
board-subject: MESL
tags:
  - chemistry-for-engineers
  - atomic-structure
  - periodicity
  - chemical-bonding
  - vsepr
  - reviewer
---

# Matter, Atomic Structure, Periodicity, and Chemical Bonding - Reviewer

> [!abstract] What this lesson asks for
> - Classify matter (pure substances vs. mixtures), intensive/extensive and physical/chemical changes, and the four classical laws.
> - Count $p^+$, $n^0$, $e^-$ in nuclides/ions, compute single-atom mass and isotopic $AW$, and contrast Bohr orbits with quantum orbitals.
> - Validate $(n,l,m_l,m_s)$, compute shell capacities ($n^2$, $2n^2$), write ground-state/ion configurations, and apply periodic trends and Capote families.
> - Contrast ionic, covalent, coordinate covalent, and metallic bonds; compute formal charge and lattice scaling; predict VSEPR shape, hybridization, $\sigma$/$\pi$ bonds, and polarity.
> - Rank boiling points via intermolecular forces and distinguish isomers, cohesion, adhesion, and adsorption.

Full treatment, derivations, and self-checks: [[Matter, Atomic Structure, Periodicity, and Chemical Bonding]].

## 1. Terms

- **Five branches:** Organic (carbon compounds), inorganic (metals, minerals, salts, acids, bases), physical (thermodynamics, kinetics, quantum mechanics), analytical (composition analysis), biochemistry (living systems).
- **Matter, mass, and weight:** Matter occupies space and has mass. Mass is invariant; weight ($W=mg$) varies with $g$.
- **Properties and changes:** **Intensive** (Capote: *intrinsic*) properties are size-independent ($T,P,\rho$, boiling point); **extensive** (Capote: *extrinsic*) properties scale with amount ($m,V,W,U$). Physical changes keep composition (melting, boiling, crushing); chemical changes form new substances (combustion, rusting, neutralization). Exothermic releases heat ($\Delta H<0$); endothermic absorbs heat ($\Delta H>0$).
- **Pure substance vs. mixture:** Pure substances have fixed composition and sharp phase-change points: **elements** (one $Z$: metals, nonmetals, metalloids) and **compounds** (fixed mass ratios, chemically separable only). **Mixtures** blend substances physically in variable ratios: **homogeneous** (solutions, alloys, $<1\text{ nm}$) and **heterogeneous** (distinct phases; suspensions $>1\ \mu\text{m}$ settle).

![[chem-1-01-matter-classification.png|420]]
*Classification of matter into pure substances and mixtures. Source pack, Sec. 1.2.*

- **Four classical laws:** Conservation of Mass (Lavoisier: reactant mass equals product mass); Conservation of Energy (converts without loss); Definite Composition (Proust: fixed mass proportions, e.g., $\text{H}_2\text{O}$ is $11.19\%\text{ H}$, $88.81\%\text{ O}$); Multiple Proportions (Dalton: masses of $B$ per fixed mass of $A$ form small integer ratios, e.g., $\text{CO}$ vs. $\text{CO}_2$ is $16:32=1:2$).
- **Atom, molecule, ion, electrodes:** Atom is the smallest chemically indivisible unit of an element; molecule is the smallest neutral free unit of a compound or diatomic element. Cations lose $e^-$ ($+$); anions gain $e^-$ ($-$). Universally, **oxidation occurs at the anode; reduction occurs at the cathode**[^1].
- **Subatomic particles and scale:** Nucleus ($p^+,n^0$; $\sim 10^{-5}\ \text{\AA}=1\text{ fm}$; $\sim 99.95\%$ of mass) inside an atom ($1\text{ to }5\ \text{\AA}$). Masses: $e^-=0.0005486\text{ amu}$ ($9.109\times 10^{-31}\text{ kg}$)[^2]; $p^+=1.0073\text{ amu}$ ($1.673\times 10^{-27}\text{ kg}$, $uud$)[^3]; $n^0=1.0087\text{ amu}$ ($1.675\times 10^{-27}\text{ kg}$, $udd$). Standard Model has **12 elementary fermions**: 6 quarks and 6 leptons.
- **Isotopes, $AW$, and models:** Isotopes share $Z$ but differ in $N$ and $A$. Atomic weight ($AW$) is the natural-abundance average on $^{12}\text{C}$ ($1\text{ amu}=\frac{1}{12}m(^{12}\text{C})$). Bohr proposed quantized orbits ($L=n\hbar$), radiation-free states, and transitions $\Delta E=h\nu$. Schrödinger replaces orbits with 3D probability orbitals ($|\psi|^2$) under Heisenberg uncertainty ($\Delta x,\Delta p\ge\hbar/2$).

![[chem-1-02-atom-nucleus-scale.png|420]]
*Atomic vs. nuclear scale, subatomic particles, 12 fermions, and Bohr vs. quantum models. Source pack, Sec. 2.2.*

- **Configuration rules:** **Pauli Exclusion** forbids identical $(n,l,m_l,m_s)$ in one atom (max **2 electrons** per orbital, opposite spins). **Aufbau** fills lowest $(n+l)$ first ($1s<2s<2p<3s<3p<4s<3d<4p$); $3d$ exceptions: $\text{Cr}$ ($[\text{Ar}],4s^1,3d^5$), $\text{Cu}$ ($[\text{Ar}],4s^1,3d^{10}$). **Hund's Rule** fills degenerate orbitals singly with parallel spins before pairing.
- **Periodic families and trends (118 elements)[^4]:** IA Alkali Metals ($ns^1$, excl. $\text{H}$[^5]), IIA Alkaline Earth ($ns^2$), VA Nitrogen Family ($ns^2 np^3$), VIA Chalcogens ($ns^2 np^4$), VIIA Halogens ($ns^2 np^5$), VIIIA Noble Gases ($1s^2$ or $ns^2 np^6$), $d$-block Transition Metals, $4f$-block **Lanthanides** ($\text{La}$ to $\text{Lu}$, smallest step-by-step property change from inner $4f$ filling and lanthanide contraction)[^6]. **Up and right** increases $IE_1$, $EA$ (peaks at $\text{Cl}$), and $\chi$ (peaks at $\text{F}=3.98$; noble gases omitted). **Down and left** increases atomic radius and metallic character.

![[chem-1-03-periodic-trends.png|420]]
*Periodic table blocks, Capote families, hydrogen placement, and directional trends. Source pack, Sec. 3.3.*

- **Primary bonds:** **Ionic** (electron transfer, $\Delta\chi\gtrsim 1.7\text{ to }2.0$, non-directional lattice); **covalent** (shared pairs, $\Delta\chi<1.7$; nonpolar $<0.4$, polar $0.4\text{ to }1.7$; **coordinate/dative** when one donor supplies both shared $e^-$, e.g., $\text{NH}_4^+$); **metallic** (delocalized electron sea giving conductivity and ductility).
- **VSEPR, hybridization, and overlap:** Each single, double, or triple bond is one bonding domain; lone pairs compress angles ($\text{LP-LP}>\text{LP-BP}>\text{BP-BP}$). Domains: $2\to\text{linear}/sp$ ($180^\circ$), $3\to\text{trigonal planar}/sp^2$ ($120^\circ$), $4\to\text{tetrahedral}/sp^3$ ($109.5^\circ$; $\text{NH}_3$ trigonal pyramidal $\sim 107^\circ$; $\text{H}_2\text{O}$ bent $\sim 104.5^\circ$), $5\to\text{TBP}$ ($90^\circ,120^\circ$), $6\to\text{octahedral}$ ($90^\circ$). Single = $1\sigma$ (free rotation); double = $1\sigma+1\pi$ (locked); triple = $1\sigma+2\pi$.

![[chem-1-04-vsepr-geometries.png|420]]
*VSEPR electron-domain and molecular geometries with ideal and lone-pair-compressed angles. Source pack, Sec. 4.3.*

- **Polarity, isomers, IMFs, surface forces:** Polar molecules need polar bonds and non-canceling geometry ($\mu_{\text{net}}\ne 0$). **Constitutional isomers** share a formula with different connectivity ($\text{C}_2\text{H}_6\text{O}$: ethanol vs. dimethyl ether). IMFs: **ion-dipole** ($40\text{ to }600\text{ kJ/mol}$) $>$ **H-bonding** ($\text{H}$ on $\text{F, O, N}$, $10\text{ to }40\text{ kJ/mol}$) $>$ **dipole-dipole** ($5\text{ to }25\text{ kJ/mol}$) $>$ **London dispersion** (all molecules, scales with molar mass, $0.05\text{ to }40\text{ kJ/mol}$). **Cohesion** binds like molecules; **adhesion** binds unlike layers; **adsorption** sticks molecules physically onto a solid surface.

![[chem-1-05-intermolecular-forces.png|420]]
*Bond polarity vs. net dipole, hybridization summary, IMF hierarchy, and surface attractions. Source pack, Sec. 5.2.*

> [!tip] Quick fact Diatomic gases ($\text{H}_2,\text{N}_2,\text{O}_2,\text{F}_2,\text{Cl}_2$) are nonpolar covalent. Octet exceptions: incomplete ($\text{BeCl}_2,\text{BF}_3$), odd-electron ($\text{NO}$), expanded on Period 3+ central atoms ($\text{PCl}_5,\text{SF}_6$).

## 2. Formulas

Nuclide counts and isotopic mass ($\sum f_i=1$, $N_A=6.02214\times 10^{23}\text{ mol}^{-1}$, $1\text{ amu}=1.66054\times 10^{-27}\text{ kg}$): $$A=Z+N, \qquad q=Z-n_{e^-}, \qquad AW=\sum_{i=1}^{k} f_i m_i, \qquad m_{\text{atom}}=\frac{AW}{N_A}$$

Bohr photon energy and shell capacity ($h=6.626\times 10^{-34}\text{ J}\cdot\text{s}$, $n\ge 1$, $0\le l\le n-1$, $-l\le m_l\le +l$, $m_s=\pm\frac{1}{2}$): $$\Delta E=h\nu=|E_i-E_f|, \qquad N_{\text{orb,sub}}=2l+1, \qquad N_{\text{orb}}=n^2, \qquad N_{e^-,\max}=2n^2$$

Formal charge, MO bond order, and ionic attraction ($k_e=8.988\times 10^9\text{ N}\cdot\text{m}^2/\text{C}^2$, $e=1.602\times 10^{-19}\text{ C}$, $r_0$ in $\text{m}$): $$FC=V-N_{\text{nb}}-\frac{1}{2}N_{\text{b}}, \qquad \text{BO}=\frac{n_{\text{bonding}}-n_{\text{antibonding}}}{2}, \qquad F=\frac{k_e|Z_+ Z_-|e^2}{r_0^2}, \qquad U\propto\frac{|Z_+ Z_-|}{r_0}$$

## 3. Worked answers

**1. Subatomic particles:** (a) ${}^{56}_{26}\text{Fe}^{3+}$; (b) ${}^{35}_{17}\text{Cl}^-$. (a) $p^+=Z=\boxed{26}$; $n^0=56-26=\boxed{30}$; $e^-=26-(+3)=\boxed{23}$ (b) $p^+=Z=\boxed{17}$; $n^0=35-17=\boxed{18}$; $e^-=17-(-1)=\boxed{18}$

**2. Single $\text{H}$ atom mass and $m_p/m_e$:** $M_{\text{H}}=1.0\text{ g/mol}$ (exact $1.00794\text{ g/mol}$), $N_A=6.022\times 10^{23}\text{ atoms/mol}$. $m_{\text{H}}=\frac{1.0\text{ g/mol}}{6.022\times 10^{23}\text{ atoms/mol}}=\boxed{1.66\times 10^{-24}\text{ g/atom}}$; exact: $\frac{1.00794}{6.02214\times 10^{23}}=\boxed{1.67\times 10^{-24}\text{ g/atom}}$ $\frac{m_p}{m_e}=\frac{1.0073\text{ amu}}{0.0005486\text{ amu}}=\boxed{1836}$

**3. Isotopic $AW$ and abundance:** (a) $\text{Cl}$: $75.77\%\ {}^{35}\text{Cl}$ ($34.9689\text{ amu}$), $24.23\%\ {}^{37}\text{Cl}$ ($36.9659\text{ amu}$); (b) $\text{Cu}$: $AW=63.546\text{ amu}$, $^{63}\text{Cu}=62.9296$, $^{65}\text{Cu}=64.9278\text{ amu}$. (a) $AW_{\text{Cl}}=(0.7577)(34.9689)+(0.2423)(36.9659)=\boxed{35.45\text{ amu}}$ (b) $f_{63}=\frac{63.546-64.9278}{62.9296-64.9278}=0.69152\implies\boxed{69.15\%\ {}^{63}\text{Cu}}$; $f_{65}=1-0.69152=\boxed{30.85\%\ {}^{65}\text{Cu}}$

**4. Quantum numbers, shell $n=3$, and $\text{Fe}$ / $\text{Fe}^{3+}$:** (a) $(3,2,-2,+\frac{1}{2})$: $0\le 2\le 2$, $|m_l|\le 2\implies\boxed{\text{Valid (}3d\text{)}}$; $(2,2,0,-\frac{1}{2})$: $l_{\max}=1<2\implies\boxed{\text{Invalid}}$ (b) $N_{\text{orb}}=3^2=\boxed{9\text{ orbitals}}$; $N_{e^-,\max}=2(3^2)=\boxed{18\text{ electrons}}$ (c) $\text{Fe}$ ($Z=26$): $\boxed{[\text{Ar}],4s^2,3d^6}$ ($\boxed{4\text{ unpaired}}$); $\text{Fe}^{3+}$ (remove $4s^2$, one $3d$): $\boxed{[\text{Ar}],3d^5}$ ($\boxed{5\text{ unpaired}}$)

**5. Ionic attraction ($\text{NaCl}$ vs. $\text{MgO}$):** $\text{NaCl}$ ($|Z_+ Z_-|=1$, $r_0=0.282\text{ nm}$); $\text{MgO}$ ($|Z_+ Z_-|=4$, $r_0=0.210\text{ nm}$); same $M=1.748$. $F_{\text{NaCl}}=\frac{(8.988\times 10^9\text{ N}\cdot\text{m}^2/\text{C}^2)(1)(1.602\times 10^{-19}\text{ C})^2}{(0.282\times 10^{-9}\text{ m})^2}=\boxed{2.90\times 10^{-9}\text{ N}}$ $F_{\text{MgO}}=\frac{(8.988\times 10^9\text{ N}\cdot\text{m}^2/\text{C}^2)(4)(1.602\times 10^{-19}\text{ C})^2}{(0.210\times 10^{-9}\text{ m})^2}=\boxed{2.09\times 10^{-8}\text{ N}}$ $\frac{F_{\text{MgO}}}{F_{\text{NaCl}}}=\boxed{7.21}$, $\qquad \frac{U_{\text{MgO}}}{U_{\text{NaCl}}}=\frac{4/0.210\text{ nm}}{1/0.282\text{ nm}}=\boxed{5.37}$

**6. Formal charge, VSEPR, polarity:** $\chi_{\text{H}}=2.20$, $\chi_{\text{C}}=2.55$, $\chi_{\text{N}}=3.04$, $\chi_{\text{O}}=3.44$. $\text{CO}_2$: $FC_{\text{C}}=4-0-\frac{1}{2}(8)=0$, $FC_{\text{O}}=6-4-\frac{1}{2}(4)=0$; $\Delta\chi=0.89$; 2 BP, 0 LP $\implies\boxed{\text{Linear (}180^\circ\text{), nonpolar}}$ $\text{NH}_3$: $FC_{\text{N}}=5-2-\frac{1}{2}(6)=0$, $FC_{\text{H}}=0$; $\Delta\chi=0.84$; 3 BP, 1 LP $\implies\boxed{\text{Trigonal pyramidal (}\sim 107^\circ\text{), polar}}$ $\text{H}_2\text{O}$: $FC_{\text{O}}=6-4-\frac{1}{2}(4)=0$, $FC_{\text{H}}=0$; $\Delta\chi=1.24$; 2 BP, 2 LP $\implies\boxed{\text{Bent (}\sim 104.5^\circ\text{), polar}}$

**7. Boiling-point ranking:** $\text{CH}_4$ ($16.0\text{ g/mol}$), $\text{CH}_3\text{OCH}_3$ ($46.07$), $\text{C}_2\text{H}_5\text{OH}$ ($46.07$), $\text{H}_2\text{O}$ ($18.0$), $\text{NaCl}$ ($58.44\text{ g/mol}$). Forces: dispersion ($-161.5\ ^\circ\text{C}$) $<$ dipole-dipole ($-24.0\ ^\circ\text{C}$) $<$ 1 $\text{O-H}$ H-bond ($78.4\ ^\circ\text{C}$) $<$ 3D H-bond network ($100.0\ ^\circ\text{C}$) $<$ ionic lattice ($1465\ ^\circ\text{C}$). Order: $\boxed{\text{CH}_4 < \text{CH}_3\text{OCH}_3 < \text{C}_2\text{H}_5\text{OH} < \text{H}_2\text{O} < \text{NaCl}}$

## 4. Traps

- **Intrinsic/extrinsic vs. intensive/extensive:** Capote uses *intrinsic*/*extrinsic*; modern texts use *intensive*/*extensive*. Treat them as synonyms.
- **Mass number vs. atomic weight:** $A$ is an integer nucleon count for one nuclide; periodic-table $AW$ is an isotopic average, so it is non-integer[^7].
- **Anode/cathode sign flip:** Positive anode / negative cathode holds only in electrolytic cells; universally, **anode = oxidation**, **cathode = reduction**.
- **Orbital capacity:** Reject "each orbital holds 1 electron." By Pauli Exclusion, each orbital holds up to **2 electrons** (opposite spins).
- **Transition-metal ionization:** Remove outer **$4s$** electrons before $3d$ when forming $d$-block cations ($\text{Fe}\to\text{Fe}^{3+}$).
- **Hydrogen in Group IA:** Sits above Group IA ($1s^1$) yet is a nonmetal gas, never an alkali metal.
- **Ionic spacing $r_0$:** Depends on ionic charges, ionic radii, and crystal geometry, never on atomic weight or neutron count.
- **Electron-domain vs. molecular shape:** $\text{CH}_4$ is tetrahedral ($109.5^\circ$), never square planar. $\text{NH}_3$ and $\text{H}_2\text{O}$ have tetrahedral electron geometry, while molecular shapes are trigonal pyramidal ($\sim 107^\circ$) and bent ($\sim 104.5^\circ$).
- **Polar bonds in a nonpolar molecule:** $\text{CO}_2$, $\text{BF}_3$, $\text{CCl}_4$ have polar bonds ($\Delta\chi>0.4$) whose symmetry cancels dipoles to $\mu_{\text{net}}=0$.
- **H-bonding requirement:** Pure-liquid H-bonding needs $\text{H}$ bonded directly to $\text{F, O, or N}$; $\text{CH}_3\text{OCH}_3$ lacks an $\text{O-H}$ bond (dipole-dipole only).
- **Adsorption vs. absorption vs. adhesion:** Adsorption sticks molecules onto a solid surface physically; absorption penetrates bulk; adhesion attracts unlike layers; cohesion attracts like molecules.

[^1]: Capote & Mandawe (p. 480) define anode positive and cathode negative, true only in electrolytic cells.

[^2]: Capote & Mandawe (p. 481) print `0.00055 arnu` for electron mass; correct unit is `amu` ($0.0005486\text{ amu}$).

[^3]: Capote & Mandawe (p. 481) write `$e^+$ or $p^+$` for proton; modern notation reserves $e^+$ for the positron.

[^4]: Capote & Mandawe (p. 477) print 106 elements; IUPAC recognizes 118 confirmed elements (94 natural, 24 synthetic).

[^5]: Capote & Mandawe (p. 505) list Hydrogen under Group IA (Alkali Metals).

[^6]: Capote & Mandawe (pp. 505-509) print `Phosphorous`, `Flourine`, `Rodium`, and `Indium, Tn` for Phosphorus ($\text{P}$), Fluorine ($\text{F}$), Rhodium ($\text{Rh}$), and Indium ($\text{In}$).

[^7]: Capote & Mandawe (p. 481) head the mass-number paragraph `"MASS NUMBER OR ATOMIC WEIGHT"`.
