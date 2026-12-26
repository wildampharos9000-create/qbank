---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Chemistry for Engineers
topic: "Thermochemistry, electrochemistry & nuclear chemistry"
drill: chem-electrochemistry-and-corrosion
board-subject: MESL
tags:
  - chemistry-for-engineers
  - electrochemistry
  - corrosion
  - reviewer
---

# Electrochemistry and Corrosion - Reviewer

> [!abstract] What this lesson asks for
> - Assign oxidation numbers and balance redox equations in acidic or basic media.
> - Identify anode, cathode, polarity, electron flow, and salt-bridge ion migration in galvanic and electrolytic cells.
> - Compute $E^\circ_{\text{cell}}$, $\Delta G^\circ$, $K$, Nernst $E_{\text{cell}}$, and concentration-cell voltage.
> - Apply Faraday's laws to plating mass, series cells, current sizing, and water electrolysis gas volumes.
> - Compare batteries, fuel cells, rusting, Pourbaix regions, and cathodic protection, and size sacrificial anodes.

Full treatment, derivations and every worked step: [[Electrochemistry and Corrosion]].

## 1. Terms

- **Oxidation and reduction:** Oxidation loses electrons (oxidation number rises); reduction gains electrons (oxidation number falls). OIL RIG / LEO GER.
- **Reducing and oxidizing agents:** The reducing agent donates electrons and is oxidized. The oxidizing agent accepts electrons and is reduced.
- **Oxidation number:** Priority order: free element $0$; monoatomic ion equals charge; sum rule ($0$ or ion charge); Group 1A $+1$, 2A $+2$; $\text{F} = -1$; $\text{H} = +1$ ($-1$ in hydrides); $\text{O} = -2$ ($-1$ in peroxides); halogens $-1$ without $\text{O}$ or $\text{F}$.
- **Anode and cathode:** Oxidation always occurs at the anode; reduction always occurs at the cathode. Galvanic cells have anode $(-)$ and cathode $(+)$. Electrolytic cells driven by DC have anode $(+)$ and cathode $(-)$.[^1]
- **Salt bridge:** Inert electrolyte U-tube ($\text{KNO}_3$, $\text{KCl}$) keeping half-cells neutral. Anions move to the anode; cations move to the cathode. Electrons flow through the external wire from anode to cathode.
- **Cell notation:** Anode on the left, cathode on the right; $\mid$ is a phase boundary, $\parallel$ is the salt bridge. Inert $\text{Pt}$ sits at the outer end if no solid metal electrode exists.
- **SHE:** $2\text{H}^+(1\text{ M}) + 2e^- \to \text{H}_2(1\text{ bar})$, defined as $E^\circ = 0.00\text{ V}$ at all temperatures.
- **Concentration cell:** Identical electrodes with different ion concentrations ($E^\circ_{\text{cell}} = 0$). Dilute side is the anode; concentrated side is the cathode.
- **Activity and galvanic series:** More negative $E^\circ$ sits higher in the activity series.[^2] In seawater, alloys run from active ($\text{Mg}, \text{Zn}, \text{Al}$, steel) to noble ($\text{Cu}$, passive 316 SS, $\text{Ti}$, graphite, $\text{Pt}$).
- **Differential aeration:** Under a droplet or gasket on steel, the $\text{O}_2$-poor center is the anode (pitting) and the $\text{O}_2$-rich edge is the cathode ($4\text{OH}^-$). Rust is $\text{Fe}_2\text{O}_3\cdot x\text{H}_2\text{O}$.
- **Pourbaix diagram:** $E$ vs. $p\text{H}$ map at $25\ ^\circ\text{C}$ showing **immunity** (metal stable), **corrosion** (ions soluble), and **passivation** (protective oxide film).
- **Cathodic protection (CP):** Forces steel to be a cathode. **SACP** uses active $\text{Mg}$, $\text{Zn}$, or $\text{Al}$ anodes with no external power. **ICCP** uses a DC rectifier with inert anodes (graphite, high-Si cast iron, MMO $\text{Ti}$).

![[chem-5-01-redox-electron-transfer.png|420]]
*Electron transfer on the oxidation-number axis and half-reaction balancing sequence for acidic and basic media.*

| Device | Class | Electrolyte | Nominal Voltage | Key Feature |
| :---- | :---- | :---- | :---- | :---- |
| **Alkaline** | Primary | $\text{KOH}$ | $1.5\text{ V}$ | Single use |
| **Lead-acid** | Secondary | $\text{H}_2\text{SO}_4$ | $\sim 2.0\text{ V}$/cell | $12\text{ V} = 6$ cells; SG drops |
| **NiMH** | Secondary | $\text{KOH}$ | $1.2\text{ V}$/cell | Replaces toxic $\text{Cd}$ |
| **Li-ion** | Secondary | Organic + $\text{LiPF}_6$ | $3.6\text{ to }3.7\text{ V}$ | Non-aqueous; highest energy |
| **PEMFC** | Fuel cell | Nafion | $\sim 0.7\text{ V}$ loaded | $60\text{ to }80\ ^\circ\text{C}$; pure $\text{H}_2$ |
| **SOFC** | Fuel cell | YSZ ceramic | $\sim 0.7\text{ V}$ loaded | $600\text{ to }1000\ ^\circ\text{C}$; fuel-flexible |

![[chem-5-02-galvanic-cell.png|420]]
*Daniell galvanic cell electron flow, salt-bridge ion migration, and standard reduction potential ladder.*

## 2. Formulas

**Standard cell potential** (reduction potentials in $\text{V}$ vs. SHE; never multiply by stoichiometry): $$E^\circ_{\text{cell}} = E^\circ_{\text{cathode}} - E^\circ_{\text{anode}}$$

**Free energy and equilibrium** ($n$ in $\text{mol }e^-$, $F = 96,485\text{ C/mol }e^-$, $R = 8.3145\text{ J/(mol}\cdot\text{K)}$, $T$ in $\text{K}$): $$\Delta G = -n F E_{\text{cell}} \qquad \Delta G^\circ = -n F E^\circ_{\text{cell}}$$ $$E^\circ_{\text{cell}} = \frac{RT}{nF}\ln K \qquad E^\circ_{\text{cell}} = \frac{0.05916\text{ V}}{n}\log_{10} K \quad (25\ ^\circ\text{C})$$

Spontaneous forward: $\Delta G < 0$, $E_{\text{cell}} > 0$, $Q < K$. Equilibrium: $\Delta G = 0$, $E_{\text{cell}} = 0$, $Q = K$.

**Nernst equation and concentration cell** ($Q$ uses solutes in $\text{M}$ and gases in $\text{atm/bar}$; omit pure solids and liquid $\text{H}_2\text{O}$): $$E_{\text{cell}} = E^\circ_{\text{cell}} - \frac{RT}{nF}\ln Q$$ $$E_{\text{cell}} = E^\circ_{\text{cell}} - \frac{0.05916\text{ V}}{n}\log_{10} Q \quad (25\ ^\circ\text{C})$$ $$E_{\text{cell}} = \frac{0.05916\text{ V}}{n}\log_{10}!\left(\frac{[\text{M}^{n+}]_{\text{cathode}}}{[\text{M}^{n+}]_{\text{anode}}}\right) \quad (25\ ^\circ\text{C})$$

![[chem-5-03-nernst-cell-potential.png|420]]
*Nernst potential versus $\log_{10} Q$ and concentration-cell potential versus ion-concentration ratio at $25\ ^\circ\text{C}$.*

**Faraday's laws and gas volume** ($Q$ in $\text{C}$, $I$ in $\text{A}$, $t$ in $\text{s}$, $M$ in $\text{g/mol}$, $m$ in $\text{g}$, $\eta_F$ efficiency, $R = 0.08206\text{ L}\cdot\text{atm/(mol}\cdot\text{K)}$): $$Q = It \qquad m = \eta_F \frac{M I t}{n F} \qquad \frac{m_1}{m_2} = \frac{M_1 / n_1}{M_2 / n_2}$$ $$V = \frac{n_{\text{gas}} R T}{P} \qquad V_{\text{STP}} = 22.414,n_{\text{gas}}\text{ L}$$

Water electrolysis: $n = 2$ for $\text{H}_2$, $n = 4$ for $\text{O}_2$, so $V_{\text{H}_2} = 2V_{\text{O}_2}$.

![[chem-5-04-electrolytic-vs-galvanic.png|420]]
*Polarity reversal between galvanic and electrolytic cells alongside Faraday theoretical deposited mass versus charge.*

**Sacrificial anode sizing** ($\eta_a$ anode efficiency, $u$ utilization factor): $$m_{\text{req}} = \frac{m_{\text{theor}}}{\eta_a,u} = \frac{M I t}{n F,\eta_a,u}$$

![[chem-5-05-corrosion-cathodic-protection.png|420]]
*Differential aeration on steel, sacrificial-anode cathodic protection, and simplified $\text{Fe}-\text{H}_2\text{O}$ Pourbaix diagram at $25\ ^\circ\text{C}$.*

## 3. Worked answers

**1. Standard $\text{Al}/\text{Cu}$ cell ($25\ ^\circ\text{C}$, $1.0\text{ M}$).** $E^\circ(\text{Cu}^{2+}/\text{Cu}) = +0.34\text{ V}$, $E^\circ(\text{Al}^{3+}/\text{Al}) = -1.66\text{ V}$, $n = 6$. $E^\circ_{\text{cell}} = (+0.34\text{ V}) - (-1.66\text{ V}) = \boxed{+2.00\text{ V}}$ $\Delta G^\circ = -(6)(96,485\text{ C/mol})(2.00\text{ V}) = -1,157,820\text{ J/mol} = \boxed{-1,157.8\text{ kJ/mol}}$

**2. Non-standard Daniell cell and $K$ ($25\ ^\circ\text{C}$).** $[\text{Zn}^{2+}] = 1.50\text{ M}$, $[\text{Cu}^{2+}] = 0.050\text{ M}$, $E^\circ_{\text{cell}} = +1.10\text{ V}$, $n = 2$. $Q = 1.50 / 0.050 = 30.0$ $E_{\text{cell}} = 1.10 - \frac{0.05916}{2}\log_{10}(30.0) = \boxed{1.056\text{ V}}$ $\ln K = \frac{(2)(96,485)(1.10)}{(8.3145)(298.15)} = 85.627 \implies K = e^{85.627} = \boxed{1.54 \times 10^{37}}$

**3. Copper concentration cell ($25\ ^\circ\text{C}$, equal volumes).** $[\text{Cu}^{2+}]_{\text{anode}} = 0.015\text{ M}$, $[\text{Cu}^{2+}]_{\text{cathode}} = 1.20\text{ M}$, $n = 2$. $E_{\text{cell}} = \frac{0.05916}{2}\log_{10}!\left(\frac{1.20}{0.015}\right) = \boxed{+0.0563\text{ V}}$ $C_{\text{eq}} = \frac{0.015 + 1.20}{2} = \boxed{0.608\text{ M}}$

**4. Faraday's laws.** $F = 96,485\text{ C/mol }e^-$. (a) $\text{Cr}^{3+}$ ($M = 52.00\text{ g/mol}$, $n = 3$), $12.5\text{ A}$, $45.0\text{ min}$, $\eta_F = 0.88$: $Q = (12.5\text{ A})(45.0 \times 60\text{ s}) = 33,750\text{ C}$ $m_{\text{Cr}} = (0.88)\frac{(52.00)(33,750)}{(3)(96,485)} = \boxed{5.34\text{ g}}$ (b) $\text{Ag}^+$ ($107.87/1$) and $\text{Cu}^{2+}$ ($63.55/2$) in series, $m_{\text{Ag}} = 5.40\text{ g}$: $m_{\text{Cu}} = (5.40\text{ g})\left(\frac{31.775}{107.87}\right) = \boxed{1.59\text{ g}}$ (c) Deposit $10.0\text{ g}$ $\text{Cu}$ in $30.0\text{ min}$ at $\eta_F = 1$: $I = \frac{(10.0)(2)(96,485)}{(63.55)(1,800\text{ s})} = \boxed{16.9\text{ A}}$

**5. Water electrolysis.** $I = 25.0\text{ A}$, $t = 2.00\text{ h} = 7,200\text{ s}$, $\eta_F = 1$. $Q = (25.0\text{ A})(7,200\text{ s}) = 180,000\text{ C} \implies n_e = \frac{180,000}{96,485} = 1.8656\text{ mol }e^-$ $n_{\text{H}_2} = \frac{1.8656}{2} = 0.9328\text{ mol}$, $n_{\text{O}_2} = \frac{1.8656}{4} = 0.4664\text{ mol}$ STP: $V_{\text{H}_2} = (0.9328)(22.414) = \boxed{20.91\text{ L}}$, $V_{\text{O}_2} = \boxed{10.45\text{ L}}$ $25\ ^\circ\text{C}, 1\text{ atm}$: $V_{\text{H}_2} = \frac{(0.9328)(0.08206)(298.15)}{1.00} = \boxed{22.82\text{ L}}$, $V_{\text{O}_2} = \boxed{11.41\text{ L}}$

**6. Sacrificial anode ($10\text{ yr}$, $I = 0.45\text{ A}$, $u = 0.85$).** $t = (10)(365.25)(86,400) = 3.15576 \times 10^8\text{ s}$. $Q = (0.45)(3.15576 \times 10^8) = 1.42009 \times 10^8\text{ C}$ $\text{Mg}$ ($M = 24.305$, $n = 2$, $\eta_a = 0.55$): $m_{\text{req}} = \frac{(24.305)(1.42009 \times 10^8)}{(2)(96,485)(1000)(0.55)(0.85)} = \boxed{38.3\text{ kg}}$ $\text{Zn}$ ($M = 65.38$, $n = 2$, $\eta_a = 0.90$): $m_{\text{req}} = \frac{(65.38)(1.42009 \times 10^8)}{(2)(96,485)(1000)(0.90)(0.85)} = \boxed{62.9\text{ kg}}$

## 4. Traps

1. **Polarity flip:** Capote p. 480 (anode $+$, cathode $-$) holds only for electrolytic cells. Galvanic cells have anode $(-)$ and cathode $(+)$.[^3]
2. **Scaling $E^\circ$:** Voltage is intensive; never multiply $E^\circ$ by stoichiometric coefficients.
3. **Double sign flip:** $E^\circ_{\text{cathode}} - E^\circ_{\text{anode}}$ requires reduction potentials. If you negate $E^\circ_{\text{anode}}$, add instead.
4. **Oxidizing agent:** It gains electrons and is reduced, never oxidized.
5. **Missing $\text{Fe}$ (Capote p. 496):** Place $\text{Fe}$ ($-0.44\text{ V}$) between $\text{Zn}$ ($-0.76\text{ V}$) and $\text{Ni}$ ($-0.25\text{ V}$).[^4]
6. **$\ln$ vs. $\log_{10}$:** Pair $0.05916\text{ V}$ with $\log_{10} Q$ at $25\ ^\circ\text{C}$ only; use $RT/(nF)\ln Q$ at other temperatures.
7. **Solids and water in $Q$:** Pure solids and liquid $\text{H}_2\text{O}$ drop out; electrode area never changes voltage.
8. **Time units:** Convert minutes ($\times 60$) and hours ($\times 3,600$) to seconds in $Q = It$.
9. **$\text{O}_2$ electron count:** Water electrolysis uses $n = 4$ for $\text{O}_2$, not $n = 2$.
10. **Anode efficiency:** Divide $m_{\text{theor}}$ by $\eta_a u$; never multiply.
11. **Area ratio:** Avoid large noble cathodes (copper, passive stainless) joined with small carbon-steel rivets.
12. **Boiler water $\text{CO}_2$:** $\text{CO}_2$ lowers $p\text{H}$ while $\text{O}_2$ depolarizes the cathode, accelerating corrosion.

[^1]: Capote and Mandawe (p. 480) label anode $(+)$ and cathode $(-)$, matching electrolytic cells only.

[^2]: Capote and Mandawe (p. 496) omit $\text{Fe}$ between $\text{Zn}$ and $\text{Ni}$ despite testing $\text{Fe} + \text{CuSO}_4$ on p. 497.

[^3]: Capote and Mandawe (p. 480) label anode $(+)$ and cathode $(-)$, matching electrolytic cells only.

[^4]: Capote and Mandawe (p. 496) omit $\text{Fe}$ between $\text{Zn}$ and $\text{Ni}$ despite testing $\text{Fe} + \text{CuSO}_4$ on p. 497.
