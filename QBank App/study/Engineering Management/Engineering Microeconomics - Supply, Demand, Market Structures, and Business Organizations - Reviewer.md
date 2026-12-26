---
type: reviewer
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Engineering Management
topic: "Management & organization"
drill: emgmt-engineering-microeconomics-supply
board-subject: MESL
tags:
  - engineering-management
  - engineering-microeconomics
  - reviewer
  - mesl
  - supply-and-demand
  - elasticity
  - market-structures
  - business-organizations
  - ra-11232
---

# Engineering Microeconomics - Supply, Demand, Market Structures, and Business Organizations - Reviewer

> [!abstract] What this lesson asks for
> - Classify goods, utility, consumer surplus, Engel's law, and asset value terms.
> - Distinguish shifts from movements; compute shortages, surpluses, excise tax incidence, and DWL.
> - Compute midpoint and point elasticity, apply the TR test, and classify $E_I$ and $E_{xy}$ by sign.
> - Identify production stages, build the four-layer cost hierarchy, solve $MR=MC$, and apply the shutdown rule.
> - Recognize `-poly` and `-psony` market structures; compare perfect competition against monopoly markup and DWL.
> - Compare Philippine business forms (RA 11232, RA 9520, Civil Code) and compute double taxation.

Full treatment, derivations and every worked step: [[Engineering Microeconomics - Supply, Demand, Market Structures, and Business Organizations]].

## 1. Terms

- **Economic vs. free good; commodity:** Economic goods are scarce with positive price; free goods (ambient air) are abundant at zero price. Commodities are bulk raw materials with interchangeable units.
- **Consumer vs. producer goods:** Consumer goods satisfy wants directly; producer goods make other goods.
- **Necessity vs. luxury; Engel's law:** Necessities stay steady across income swings; luxuries expand sharply. As income rises, the income share spent on staple necessities falls and on luxuries rises.
- **Normal vs. inferior; substitutes vs. complements:** Normal demand rises with income; inferior falls. A higher price for A raises demand for substitute B and lowers demand for complement B.
- **Utility and forced saving:** Utility is the capacity to satisfy a human want.[^1] Total utility ($TU$) peaks where $MU=0$; beyond that, $MU<0$ (disutility). Forced saving happens when desired goods are unavailable.
- **Value terms:** Market (willing buyer/seller, no compulsion); Fair (disinterested third party); Book (cost minus accumulated depreciation); Salvage (resale for reuse); Scrap (broken-up material); Utility (service value to owner); Goodwill (reputation/brand); Franchise (exclusive legal area right).
- **Movement vs. shift:** Own-price changes move along a fixed curve. Shifters move the whole curve: income, tastes, related-good prices, expectations, buyer count ($D$); input costs, technology, taxes/subsidies, expectations, seller count ($S$).
- **Price controls & incidence:** Price ceiling binds below $P^*$ (shortage). Price floor binds above $P^*$ (surplus). The more inelastic side bears the larger tax share.
- **Stages of production:** Stage I ($AP$ rising, $MP>AP$); Stage II ($AP_{\max}$ to $TP_{\max}$, $MP>0$ declining; rational zone); Stage III ($MP<0$). Long-run minimum $LRATC$ occurs at minimum efficient scale (MES).
- **Market structures (`-poly` sellers, `-psony` buyers):** Perfect competition (many/many, identical, $P=MR=MC$); Monopolistic competition (many/many, differentiated); Oligopoly/duopoly (few/two interdependent sellers; illegal cartels under RA 10667; kinked demand rigidity); Monopoly/natural monopoly (one seller; contestable markets have low sunk barriers); Monopsony/duopsony/oligopsony (1/2/few buyers, many sellers); Bilateral monopoly/oligopoly (1v1 or few vs. few, bargained price).
- **Philippine business forms:**
  - Sole proprietorship: 1 owner, DTI, unlimited liability, ends at death.
  - Partnership (Art. 1767): 2+ partners, SEC if capital $\ge$P3,000, dissolves when a general partner exits.[^2] Limited partners cap liability and do not manage.
  - Corporation (RA 11232): distinct entity, SEC, limited liability, 1 share = 1 vote, double taxation; 1 (OPC) or 2 to 15 incorporators, perpetual life (legacy BP 68: 5 to 15, 50 years).[^3] Chairman of the Board is highest office.
  - Cooperative (RA 9520): 15+ natural persons, CDA, 1 member = 1 vote, patronage refunds, limited liability.
  - Consortium / joint venture: temporary multi-firm project group / contractual profit-and-risk sharing. "Enterprise" is not a legal form.

![[em-micro-01-utility-curves.webp|420]]
*TU peaks at Q=5 while MU drops and turns negative at Q=6. Pack Fig. 1.*

![[em-micro-06-business-org-comparison.webp|420]]
*RA 11232 governance chain and attributes of the four business forms. Pack Fig. 6.*

## 2. Formulas

**Utility and consumer surplus** ($TU$ in utils; $P,CS$ in PHP) $$MU=\frac{\Delta TU}{\Delta Q},\qquad CS=\frac{1}{2}(P_{\max}-P)Q$$

**Equilibrium, tax wedge, and DWL** ($P,t$ in PHP/unit; $Q$ in units; $R_{\text{tax}},\text{DWL}$ in PHP) $$Q_d(P^*)=Q_s(P^*),\qquad P_b-P_s=t,\qquad R_{\text{tax}}=tQ_t,\qquad \text{DWL}=\frac{1}{2}t(Q^*-Q_t)$$

![[em-micro-02-equilibrium-shifts-controls.webp|420]]
*Left: supply shift and binding P55 ceiling (180-unit shortage). Right: P25/unit tax wedge and P375 DWL. Pack Fig. 2.*

**Elasticity** (dimensionless; $|E_d|<1$ inelastic, $=1$ unit, $>1$ elastic) $$E_d=\frac{dQ}{dP}\cdot\frac{P}{Q},\qquad E_d=\frac{(Q_2-Q_1)/[(Q_1+Q_2)/2]}{(P_2-P_1)/[(P_1+P_2)/2]}$$ $$E_I=\frac{\%\Delta Q_d}{\%\Delta I},\qquad E_{xy}=\frac{\%\Delta Q_x}{\%\Delta P_y},\qquad E_s=\frac{dQ_s}{dP}\cdot\frac{P}{Q_s}$$

- TR test: $P$ and $TR$ move together if $|E_d|<1$, opposite if $|E_d|>1$. Linear $P=a-bQ$: $TR_{\max}=a^2/(4b)$ at $P=a/2$, $Q=a/(2b)$.
- Signs: $E_I>0$ normal ($>1$ luxury), $<0$ inferior; $E_{xy}>0$ substitutes, $<0$ complements.

![[em-micro-03-elasticity-revenue.webp|420]]
*Elastic, unit-elastic, and inelastic zones above TR peaking at Q=400. Pack Fig. 3.*

**Production, costs, and profit max** ($FC,VC,TC$ in PHP; unit costs in PHP/unit) $$AP=\frac{TP}{L},\quad MP=\frac{\Delta TP}{\Delta L},\quad ATC=AFC+AVC=\frac{TC}{Q},\quad MC=\frac{d(TC)}{dQ}$$

- Quadratic $TC=a+bQ+cQ^2$: $Q_{\min ATC}=\sqrt{a/c}$ (at $MC=ATC$).
- Profit max: $MR=MC$ (rising $MC$). Short-run shutdown: $P<AVC_{\min}$; long-run exit: $P<ATC_{\min}$.
- Cost hierarchy: Prime = DM + DL; Factory = Prime + FOH; Manufacturing = Factory + R&D + Admin; Total = Manufacturing + Selling.

![[em-micro-04-cost-curves-mr-mc.webp|420]]
*Short-run unit costs: MC cuts $ATC_{\min}$ at (300, 400); profit max at (400, 500). Pack Fig. 4.*

**Linear monopoly and double taxation** ($t_c,t_d$ decimal) $$P=a-bQ\implies MR=a-2bQ,\qquad \text{DWL}_{\text{mono}}=\frac{1}{2}(P_m-MC)(Q_c-Q_m)$$ $$t_{\text{eff}}=1-(1-t_c)(1-t_d)$$ With constant $MC$ and linear demand, $Q_m=Q_c/2$.

![[em-micro-05-pc-vs-monopoly.webp|420]]
*PC (320, 40) vs. monopoly (160, 120): P12,800 profit and P6,400 DWL. Pack Fig. 5.*

## 3. Worked answers

**1. Utility & CS.** $TU=[0,40,72,96,112,120,118]$; bearing WTP $[900,750,620,500,400]$ at P500; $P=1000-20Q$ at P400.

- $MU=[40,32,24,16,8,-2]$ utils (peak $TU=120$ at $Q=5$, disutility at $Q=6$).
- 4 bearings bought: $CS=400+250+120+0=\boxed{770\text{ PHP}}$.
- Linear: $Q=30$; $CS=\frac{1}{2}(1000-400)(30)=\boxed{9,000\text{ PHP}}$.

**2. Equilibrium & ceiling.** $Q_d=600-4P$, $Q_{s1}=-120+8P$, $Q_{s2}=-240+8P$, $P_c=55$.

- Initial: $P_1^*=60\text{ PHP/unit}$, $Q_1^*=360\text{ units/mo}$.
- Shifted: $P_2^*=70\text{ PHP/unit}$, $Q_2^*=320\text{ units/mo}$.
- Binding ceiling ($55<70$): $Q_d(55)-Q_{s2}(55)=380-200=\boxed{180\text{ units/mo shortage}}$.

**3. Excise tax.** $Q_d=500-2P_b$, $Q_s=-100+3P_s$, $t=25\text{ PHP/L}$.

- Pre-tax: $P_0=120\text{ PHP/L}$, $Q_0=260\text{ L/day}$.
- Post-tax ($P_b=P_s+25$): $P_s=110\text{ PHP/L}$, $P_b=135\text{ PHP/L}$, $Q_t=230\text{ L/day}$.
- $R_{\text{tax}}=5,750\text{ PHP/day}$; buyer P15/L (60%), seller P10/L (40%).
- $\text{DWL}=\frac{1}{2}(25)(260-230)=\boxed{375\text{ PHP/day}}$.

**4. Midpoint elasticity.** $P$: P2,000 to P1,800; $Q$: 400 to 460.

- $\%\Delta Q=60/430=+0.13953$; $\%\Delta P=-200/1900=-0.10526$.
- $E_d=0.13953/(-0.10526)=\boxed{-1.33}$ (elastic); $TR$ rises P800,000 to P828,000.

**5. Point elasticity & $TR_{\max}$.** $Q=800-4P$ at P60; $\Delta I=+10\%,\Delta Q=+18\%$; $\Delta P_y=+12\%,\Delta Q_x=-6\%$.

- $Q=560$; $E_d=-4(60/560)=\boxed{-0.429}$ (inelastic).
- $TR_{\max}$ at $Q=400$, $P=100$: $\boxed{40,000\text{ PHP}}$.
- $E_I=\boxed{+1.80}$ (luxury normal); $E_{xy}=\boxed{-0.50}$ (complements).

**6. Short-run costs.** $TC=45,000+100Q+0.5Q^2$, competitive $P=500\text{ PHP/unit}$.

- $MC=100+Q$, $AVC=100+0.5Q$, $ATC=45,000/Q+100+0.5Q$.
- $Q_{\min ATC}=\sqrt{45,000/0.5}=300\text{ units/mo}$; $ATC_{\min}=400\text{ PHP/unit}$.
- $MR=MC\implies Q^*=400$; $\pi=200,000-165,000=\boxed{35,000\text{ PHP/mo}}$; shutdown P100/unit.

**7. Cost hierarchy.** 2,000 units: DM P420k, DL P280k, FOH P180k, R&D/Admin P120k, Selling P80k; 25% markup.

- Prime P700k; Factory P880k; Mfg P1,000k; Total P1,080k (P540/unit).
- Selling price $=540(1.25)=\boxed{675\text{ PHP/unit}}$.

**8. PC vs. monopoly.** $P=200-0.5Q$, $MC=ATC=40\text{ PHP/unit}$.

- PC ($P=MC$): $Q_c=320$, $P_c=40\text{ PHP/unit}$, $\pi_c=0$.
- Monopoly ($200-Q=40$): $Q_m=160$, $P_m=120\text{ PHP/unit}$, $\pi_m=12,800\text{ PHP}$.
- $\text{DWL}=\frac{1}{2}(120-40)(320-160)=\boxed{6,400\text{ PHP}}$.

**9. Double taxation.** Profit P2,000,000; 25% CIT, 10% dividend tax.

- CIT P500k; net after CIT P1,500k; dividend tax P150k; net cash P1,350k.
- $t_{\text{eff}}=650,000/2,000,000=\boxed{32.5\%}$ (GPP 60/40: P1.2M / P800k pre-personal-tax).

## 4. Traps

1. **Utility vs. necessity:** Circulated reviewers misprint "capacity to satisfy a human want" as Necessity; answer **Utility**.[^4]
2. **Shift vs. movement:** Own-price changes move along a curve; they never shift it.
3. **Non-binding controls:** Ceiling above $P^*$ or floor below $P^*$ produces zero shortage/surplus.
4. **Slope vs. elasticity:** Linear demand has constant slope, but elasticity falls from top to bottom.
5. **TR test:** Higher price raises $TR$ only when demand is inelastic ($|E_d|<1$).
6. **Signs on $E_I$, $E_{xy}$:** Keep the sign; do not take absolute values.
7. **Fixed cost and $MC$:** Higher rent shifts $AFC$ and $ATC$, not $MC$ or short-run $Q^*$.
8. **Shutdown vs. exit:** At $AVC<P<ATC$, keep producing in the short run to offset fixed cost.
9. **Overhead & selling:** Supervision is factory overhead (indirect labor); insurance is fixed; selling stays outside manufacturing cost.
10. **`-poly` vs. `-psony`:** Monopsony/duopsony are buyer-side; monopoly/duopoly are seller-side.
11. **Monopoly price:** Plug $Q_m$ back into the demand curve $P(Q_m)$, never into $MR$.
12. **RA 11232 vs. BP 68:** Current law: 1 (OPC) or 2 to 15 incorporators, perpetual life. Legacy options `{3,5,7,10}` expect **5** and **50 years**.[^5]
13. **Double tax rate:** 25% CIT + 10% dividend tax equals **32.5%**, not 35%.

[^1]: `MESL_ECON ELEMENTS.pdf` (pp. 4, 22) misprints "B. Necessity." Correct term: **Utility**.

[^2]: `MESL_ECON ELEMENTS.pdf` (p. 32) misprints "D. Its capitalization must be equal for each partner." Dissolution on partner exit (B) is correct under the Civil Code.

[^3]: `MESL_ECON ELEMENTS.pdf` (p. 31) keys "5" under repealed BP 68 (1980). RA 11232 (2019, Sec. 10, 116) allows 1 (OPC) or 2 to 15 incorporators and perpetual life.

[^4]: `MESL_ECON ELEMENTS.pdf` (pp. 4, 22) misprints "B. Necessity." Correct term: **Utility**.

[^5]: `MESL_ECON ELEMENTS.pdf` (p. 31) keys "5" under repealed BP 68 (1980). RA 11232 (2019, Sec. 10, 116) allows 1 (OPC) or 2 to 15 incorporators and perpetual life.
