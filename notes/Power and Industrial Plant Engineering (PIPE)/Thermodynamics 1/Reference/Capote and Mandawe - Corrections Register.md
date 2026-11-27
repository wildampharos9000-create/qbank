---
type: reference
area: Power and Industrial Plant Engineering
subject: Thermodynamics 1
source: "Power Plant Engineering Reviewer by Capote & Mandawe, Chapter 01A, pp. 1–27"
note: Full audit trail for the corrections folded into 1.1 through 1.8. Every physics/notation fix noted inline in those files traces back to a row here.
status: reference
board-subject: PIPE
semester: 2nd Year - 1st Semester
---

> [!info] How to use this
> The body text distributed across [[P1.1 Introduction, Systems, and Basic Concepts]] through [[P1.8 Entropy]] is the **corrected** reading of the Capote & Mandawe Chapter 1A reviewer. Where the printed page differed from it, the fix is recorded inline as a callout at the point of change, and logged here in page order. Property values used to test the book's worked examples were recomputed from the IAPWS-97 formulation for water and steam; defined conversion constants (kgf, litre-atmosphere, standard atmosphere) were taken at their definitional values.

## Corrections register

"Applied" = the body text was altered and the printed version recorded at that point. "Open" = the item could not be settled and the book's version stands. "Noted" = flagged with context but no change made.

| # | Page | Item | As printed | Status and basis |
|---|---|---|---|---|
| 1 | 1 | Réaumur relation | $1^\circ\mathrm{Re} = \frac{4}{5}\,^\circ\mathrm{C}$ | **Applied.** Split into the reading form $t_{Re}=\frac45 t_C$ and the interval form $1\,\mathrm{Re}^\circ=\frac54\,\mathrm{C}^\circ$. The $4/5$ figure is standard for readings; only the notation was wrong. |
| 2 | 1 | "Ligem" scale | $1^\circ\mathrm{Re}=20^\circ\mathrm{L}$ | **Open.** No definition of a Ligem scale found in metrological references or any independent source. Left as printed. |
| 3 | 2 | Atmosphere in $\mathrm{kg_f/cm^2}$ | $1.032$ | **Applied.** $101.325/98.0665=1.0332\Rightarrow1.033$. |
| 4 | 2 | Duplicate entry | $760\ \mathrm{torr}$ listed twice | **Applied.** Duplicate removed. |
| 5 | 2 | Compressor as a nonflow example | "Example: Compressor" | **Resolved, no change.** Legitimate for the trapped-mass compression stroke of a reciprocating machine; steady-flow reading applies to the whole machine. $W_s=nW_n$. |
| 6 | 3 | General work definitions | $W_n=\int P\,dV=P(V_2-V_1)$; $W_s=-\int V\,dP=V(P_1-P_2)$ | **Applied.** Require $P=C$ and $V=C$ respectively; marked as special cases, not general definitions. |
| 7 | 5 | Third-law note | "The third body is usually a thermometer" | **Applied.** Moved to sit under the Zeroth Law (1.2), where the third body belongs. |
| 8 | 5 | Third-law statement | "pure substances" | **Noted.** Accepted statement specifies a perfect crystalline substance; residual entropy survives in glasses/disordered solids. |
| 9 | 6 | Heading typo | "Ideal Gas **of** Perfect Gas Law" | **Applied.** "or". |
| 10 | 6 | Universal gas constant | $0.821\ \mathrm{L\text{-}atm/(mol\,K)}$ | **Applied.** $8.314/101.325=0.0821$. Factor of ten. |
| 11 | 6 | Universal gas constant, English | $1545\ \mathrm{ft\text{-}lb_f/(mol\,^\circ R)}$ | **Applied.** Value is per **lbmol**; worked example already divides by mass in $\mathrm{lb_m/lbmol}$. Answers unchanged. |
| 12 | 7 | Specific heat ratio | "$K$ = specific ratio" | **Applied.** Lower-case $k$; capital $K$ is Kelvin in this chapter. |
| 13 | 7, 9 | Law naming | $P_1/T_1=P_2/T_2$ printed under Charles' Law | **Applied (heading only).** Constant-volume $P$–$T$ relation is Gay-Lussac's (Amontons') law. |
| 14 | 8 | Avogadro corollary | $R_1/R_2=M_1/M_2$ | **Applied.** $R=\bar R/M$ inverts the ratio: $R_1/R_2=M_2/M_1$. Verified against oxygen/air. |
| 15 | 8 | Ideal-gas entropy | $\Delta S=mC\ln(T_2/T_1)$ given as general | **Noted.** Valid only at constant $V$ or constant $P$ with matching $C$. General forms supplied. |
| 16 | 10 | Isometric nonflow work | $W_n=Q$ | **Applied.** $dV=0$ makes the integral zero; book's own item g. on the same page gives $W_n=0$. |
| 17 | 11 | Entropy definition | $dS=dQ/dT$ | **Applied.** $dS=dQ/T$, as printed elsewhere in the same chapter. |
| 18 | 13 | Adiabatic definition | "a reversible process in which there is no flow of heat" | **Applied.** Adiabatic requires only $Q=0$; reversibility clause moved out. |
| 19 | 13 | Illegible exponent | $(V_2/V_1)^{k\,?\,1}$ | **Resolved.** $k-1$, from $TV^{k-1}=C$. |
| 20 | 14 | Isentropic $V(P)$ | $V=C/P^k$ | **Applied.** $V=(C/P)^{1/k}$. |
| 21 | 15 | Typo | "internally revesible" | **Applied.** "reversible". |
| 22 | 16 | Polytropic $V(P)$ | $V=C/P^n$ | **Applied.** $V=(C/P)^{1/n}$. |
| 23 | 16 | Process-family list | Polytropic listed parallel to the four special cases | **Applied.** Polytropic is the containing family; isometric is the $n\to\pm\infty$ limit. |
| 24 | 17 | Illegible subscript | "$V_{cn}$" in the $C_v$ mixture sum | **Resolved.** $m_nC_{vn}$. |
| 25 | 18 | Unit case | Mpa, Kpa throughout | **Applied.** MPa, kPa. All six saturation pairs recomputed and hold against IAPWS-97. |
| 26 | 19 | Degrees subcooled, problem statement | $19.94\ \mathrm{MPa}$ | **Applied.** $19.94\ \mathrm{kPa}$ — matches the book's own solution and answer. |
| 27 | 19 | Wet vapor example | "Steam @ 15 MPa and 310 °C is a wet vapor" | **Applied.** Compressed (subcooled) liquid, since $310 < t_{sat}=342.16\,^\circ\mathrm{C}$. |
| 28 | 20 | Critical point definition | "where liquid and vapor coexist in equilibrium" | **Noted, text unchanged.** True everywhere on the saturation lines; unique at the critical point is that the two phases become identical. |
| 29 | 20 | Phase guide table | Reference state for $P_{sat}$/$T_{sat}$ not named | **Applied.** Reference state added to each row; fifth (saturation-line) case added. |
| 30 | 21 | Truncated condition | "$dV=0\ @\ V$" | **Applied.** "$dV=0\ @\ V=C$". |
| 31 | 21 | Two $W_s$ expressions | Given without distinction | **Noted.** One assumes internal reversibility; the other (SFEE-based) always holds. |
| 32 | 22 | Isobaric heat transferred | $Q=u_2-u_1+W_n$; $Q=h_2-h_1$ | **Applied.** Dimensionally inconsistent (specific + total). Now $Q=m(u_2-u_1)+W_n=m(h_2-h_1)$. |
| 33 | 23 | Isentropic definition | "constant entropy … no heat is transferred" | **Applied.** Adiabatic and isentropic separated; refuted by the book's own throttling process two pages later. |
| 34 | 24 | Item lettering | b, c, **h**, d, e, f | **Applied.** Relettered b–g. Typesetting only. |
| 35 | 24 | Throttling definition | "no work is being done" | **Applied.** No *shaft* work — flow work does change. |
| 36 | 24 | $C_{p,\text{steam}}=1.996$ | given as a constant | **Noted.** Checked against IAPWS-97: 1.987–2.042 near 1 atm (sound), but 2.145 at 0.5 MPa/200 °C — a calorimeter convention, not a property constant. |
| 37 | 25, 26 | Entropy notation | $\Delta S=m(S_2-S_1)$ | **Applied.** Lower-case $s$ where multiplied by mass; capital $S$ retained in the Carnot analysis (total entropies). |
| 38 | 25 | Polytropic relations for a vapor | printed without qualification | **Noted.** $W_n$, $W_s=nW_n$ carry over; $mR\Delta T$ forms and $Q=mC_n\Delta T$ do not. $n$ is empirical for a vapor. |
| 39 | 26 | Carnot claim | "the most efficient thermodynamic cycle" | **Applied.** Most efficient *between two given temperature limits* (Carnot's theorem). |
| 40 | 26 | Carnot state numbering | 1–2 isentropic expansion, heat added on 4–1 | **Checked, no change.** Self-consistent, non-standard numbering. |
| 41 | 26, 27 | Carnot temperatures | $T_1$, $T_2$ with no absolute-scale statement | **Applied.** Stated explicitly — using °C in $e=1-T_2/T_1$ is a standard board distractor. |

*Two further scan artifacts resolved without a numbered entry: the running head of p.14 was reconstructed from identical heads on pp. 10, 12, 16, 22, 24; and two illegible fragments were settled as entries `#19` and `#24` above.*

## Verification basis

- Water/steam saturation properties, specific heats, and latent heats recomputed from the **IAPWS-97** industrial formulation rather than read from a table of unstated vintage. Small differences from the book's figures (e.g. 70.18 vs. 70.14 kPa at 90 °C; 342.16 vs. 342.24 °C at 15 MPa) reflect table vintage, not error.
- Defined conversion constants used at exact values: $1\ \mathrm{kg_f/cm^2}=98.0665\ \mathrm{kPa}$ ($g_n=9.80665\ \mathrm{m/s^2}$); $1\ \mathrm{L\cdot atm}=101.325\ \mathrm{J}$; $1\ \mathrm{atm}=101.325\ \mathrm{kPa}$.
- $\bar R = 8.314462\ \mathrm{J/(mol\cdot K)} = 1545.35\ \mathrm{ft\cdot lb_f/(lbmol\cdot{}^\circ R)} = 0.0820573\ \mathrm{L\cdot atm/(mol\cdot K)}$.
- Réaumur fixed points: ice $0^\circ\mathrm{Ré}$, steam $80^\circ\mathrm{Ré}$.
- Algebraic items (`#6`, `#14`, `#16`, `#19`, `#20`, `#22`, `#23`, `#32`) settled by derivation and by internal consistency with results the book itself prints elsewhere.

## Source index (original page order)

| Section | Source page |
|---|---|
| Thermodynamics, temperature, the six scales | 1 |
| Pressure, absolute and gage; systems and surroundings | 2 |
| Steady flow, work definitions, conservation of mass, heat and entropy | 3 |
| Sensible and latent heat, enthalpy and internal energy | 4 |
| First law, second law, third law | 5 |
| Zeroth law, ideal gas law, universal gas constant | 6 |
| $C_p$, $C_v$, $k$, $R$; Boyle, Charles, Gay-Lussac, general gas law | 7 |
| Dalton, Avogadro, internal energy and entropy of an ideal gas | 8 |
| Processes; isometric process of an ideal gas | 9 |
| Isometric relations; isobaric process | 10 |
| Isobaric relations | 11 |
| Isothermal process | 12 |
| Isothermal relations; isentropic process | 13 |
| Isentropic relations | 14 |
| Polytropic process | 15 |
| Polytropic relations; general equation for thermodynamic curves | 16 |
| Mixtures of ideal gases; two-phase systems; P–V and T–S of a pure substance | 17 |
| Properties of a pure substance with illustrations | 18 |
| Degrees superheat and subcooled; wet vapor; quality | 19 |
| Percentage moisture; critical point; properties of a mixture; phase guide | 20 |
| Processes involving pure substance; isometric | 21 |
| Isobaric | 22 |
| Isothermal; isentropic | 23 |
| Isentropic relations; isenthalpic (throttling) | 24 |
| Throttling relations; polytropic | 25 |
| Polytropic relations; Carnot cycle, diagrams and heat quantities | 26 |
| Carnot net work, efficiency, heat-temperature relations | 27 |

## Figure index

| Figure | Source page | Subject | Now in |
|---|---|---|---|
| 1 | 5 | Energy balance on a system (first law) | [[P1.6 First Law for Open Systems (Control Volumes)]] |
| 2, 3 | 9 | Isometric process, ideal gas, P–V and T–S | [[P1.5 Energy, Work, Heat, and the First Law for Closed Systems]] |
| 4, 5 | 11 | Isobaric process, ideal gas, P–V and T–S | 1.5 |
| 6, 7 | 12 | Isothermal process, ideal gas, P–V and T–S | 1.5 |
| 8, 9 | 14 | Isentropic process, ideal gas, P–V and T–S | 1.5 |
| 10, 11 | 15 | Polytropic process, ideal gas, P–V and T–S | 1.5 |
| 12, 13 | 17 | P–V and T–S diagrams of a pure substance | [[P1.3 Properties of Pure Compressible Substances]] |
| 14 | 21 | Isometric process, pure substance | 1.5 |
| 15 | 22 | Isobaric process, pure substance | 1.5 |
| 16 | 23 | Isothermal process, pure substance | 1.5 |
| 17 | 23 | Isentropic process, pure substance | 1.5 |
| 18 | 24 | Throttling process, P–V, T–S and h–S, with quality relations | 1.5 |
| 19 | 25 | Polytropic process, pure substance | 1.5 |
| 20 | 26 | Carnot cycle, schematic with P–V and T–S | [[P1.7 The Second Law of Thermodynamics]] |

*Image files now live in the shared `Images/` folder at the Thermodynamics 1 root.*
