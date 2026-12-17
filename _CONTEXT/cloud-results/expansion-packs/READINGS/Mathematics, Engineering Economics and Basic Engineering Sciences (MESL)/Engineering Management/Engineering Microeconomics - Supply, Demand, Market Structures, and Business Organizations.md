---
type: reading-pack
area: Mathematics, Engineering Economics and Basic Engineering Sciences
subject: Engineering Management
topic: "Management & organization"
subtopic:
  - Economics & goods
  - Business organization
concepts:
  - Economic goods, consumer and producer goods, necessities, luxuries, commodities
  - Utility, diminishing marginal utility, Engel's law, consumer surplus, value concepts
  - Law of demand, law of supply, shifts vs. movements, market equilibrium, surplus, shortage
  - Price ceilings, price floors, per-unit excise tax incidence, deadweight loss
  - Price elasticity of demand (midpoint and point), total revenue test, income and cross-price elasticity, elasticity of supply
  - Short-run and long-run production, stages of production, diminishing returns
  - Short-run cost curves (FC, VC, TC, AFC, AVC, ATC, MC), manufacturing cost hierarchy, profit maximization (MR = MC), shutdown rule
  - Market structures (perfect competition, monopoly, oligopoly, monopolistic competition, duopoly, monopsony, duopsony, oligopsony, bilateral monopoly, bilateral oligopoly)
  - Philippine business organizations (sole proprietorship, partnership, corporation under RA 11232, cooperative under RA 9520, joint venture, consortium)
sources:
  - "MESL_ECON ELEMENTS.pdf (Philippine ME board economics elements compilation), pp. 3-8, 11, 18-25, 27, 31-33"
  - "Sta. Maria, Engineering Economy (Philippine usage; introductory chapters on economic concepts, market structures, and business organizations, cited by chapter)"
  - "Sullivan, Wicks & Koelling, Engineering Economy, Ch. 1 and 2 (cost concepts, demand, and market environment, cited by chapter)"
  - "Blank & Tarquin, Engineering Economy, Ch. 1 (engineering economy foundations, cited by chapter)"
  - "Mankiw, Principles of Microeconomics (standard microeconomic theory for elasticity, cost curves, tax incidence, and market structures, cited by chapter)"
  - "Republic Act No. 11232 (Revised Corporation Code of the Philippines, 2019), Sections 2, 10, 11, and 116"
  - "Civil Code of the Philippines (RA 386), Book IV, Title IX (Partnership, Art. 1767)"
  - "Republic Act No. 9520 (Philippine Cooperative Code of 2008), Art. 3"
status: unread
board-subject: MESL
tags:
  - engineering-management
  - engineering-microeconomics
  - supply-and-demand
  - elasticity
  - market-structures
  - business-organizations
  - ra-11232
needs:
  - "[[Foundations of Engineering Management]]"
  - "[[Time Value of Money, Interest and Cash Flow Equivalence]]"
---

# Engineering Microeconomics - Supply, Demand, Market Structures, and Business Organizations

> [!abstract] Overview
> - **Section 1 (Goods, utility, and value):** classification of economic goods, total and marginal utility, diminishing marginal utility, Engel's law, consumer surplus, and the board's value definitions.
> - **Section 2 (Demand, supply, equilibrium, and price controls):** shifts vs. movements along curves, market clearing, shortages and surpluses under binding price ceilings and floors, and per-unit excise tax incidence.
> - **Section 3 (Elasticity):** midpoint and point price elasticity of demand, the total revenue test, income and cross-price elasticity, and supply elasticity.
> - **Section 4 (Production, diminishing returns, and cost functions):** three stages of production, short-run cost curves ($ATC$, $AVC$, $AFC$, $MC$), the manufacturing cost hierarchy, $MR = MC$ profit maximization, and the short-run shutdown rule.
> - **Section 5 (Market structures and pricing):** complete seller-side and buyer-side market taxonomy tested on the Philippine ME board, plus quantitative comparison of perfect competition against monopoly markup and deadweight loss.
> - **Section 6 (Forms of business organizations):** sole proprietorship, partnership, corporation under RA 11232, cooperative under RA 9520, and joint ventures or consortia, with double-taxation arithmetic and statutory updates.
> - **Worked examples and study aids:** nine Python-verified worked examples in pesos, seven folded self-checks, a 3-Minute Board-Exam Solving Guide, and Appendices A to C.

**Sources.** Board-exam terminology and recognition items draw on `MESL_ECON ELEMENTS.pdf` (cited by page, pp. 3 to 33). Microeconomic theory, elasticity, cost curves, and market pricing draw on Mankiw, *Principles of Microeconomics* (cited by chapter), Sullivan, Wicks and Koelling, *Engineering Economy* (Ch. 1 and 2), Blank and Tarquin, *Engineering Economy* (Ch. 1), and Sta. Maria, *Engineering Economy* (introductory chapters). Philippine legal organization rules follow the Civil Code of the Philippines (RA 386), the Revised Corporation Code of the Philippines (RA 11232 of 2019), and the Philippine Cooperative Code of 2008 (RA 9520). Worked examples are board-style problems built on the relations in each section.

**How to read this pack.** Sections 1, 5, and 6 carry heavy board-exam recognition vocabulary: learn the exact definitions, buyer-vs.-seller prefixes, and Philippine statutory numbers. Sections 2, 3, 4, and the monopoly pricing part of Section 5 are quantitative: work through each equation as a direct statement of how buyers and firms react to price and cost changes. Every notation matches [[Time Value of Money, Interest and Cash Flow Equivalence]] so cost, price, and quantity symbols stay consistent across courses.

**Assumed background.** Basic management roles and organizational context from [[Foundations of Engineering Management]], and the introductory cost types and linear equilibrium from Section 1 of [[Time Value of Money, Interest and Cash Flow Equivalence]]. Linear cost-volume-profit breakeven is expanded in [[Replacement, Breakeven and Risk]], and balance-sheet equity, stocks, and bonds are developed in [[Financial Accounting and Capital Financing]].

## 1. Goods, utility, value, and consumer behavior

Every engineering manager operates inside a market that decides what a product is worth and whether a plant can recover its costs. Section 1.1 of [[Time Value of Money, Interest and Cash Flow Equivalence]] introduced consumer goods, producer goods, necessities, and luxuries. Here we establish the full microeconomic taxonomy of goods, utility, and valuation that governs pricing and board-exam terminology *(Sullivan et al. Ch. 2; Sta. Maria, introductory chapter; MESL_ECON ELEMENTS.pdf pp. 3-5, 18, 23-27)*.

### 1.1 Classification of goods and commodities

> [!info] Economic good and commodity
> An **economic good** is any scarce physical item or service that commands a positive price because demand exceeds the free supply available in nature. A **free good** (such as ambient air) is abundant enough that its price is zero. A **commodity** is a raw material or primary product (such as coffee, flour, steel billet, or crude oil) traded in bulk where units from different producers are largely interchangeable.
>
> *(MESL_ECON ELEMENTS.pdf p. 3, p. 19; Sta. Maria, introductory chapter)*

Goods are also classified by how demand responds to changes in buyer income or the prices of related products:

| Classification pair | Defining behavior | Engineering or everyday example |
|---|---|---|
| **Consumer vs. producer goods** | Consumer goods satisfy human wants directly; producer (capital) goods are used to produce other goods | Household air conditioner vs. industrial chiller plant |
| **Necessity vs. luxury** | Necessities remain in steady demand across income or price swings; luxuries expand sharply when income rises | Basic water supply and electricity vs. luxury sports cars |
| **Normal vs. inferior goods** | Demand for a normal good rises when income rises; demand for an inferior good falls as buyers switch to better options | New commercial trucks vs. used retreaded tires |
| **Substitutes vs. complements** | Substitutes replace each other (higher price of A raises demand for B); complements are used together (higher price of A lowers demand for B) | Natural gas vs. fuel oil for boilers; electric motors and variable-frequency drives |

*(Mankiw Ch. 4; Blank & Tarquin Ch. 1; Sta. Maria, introductory chapter)*

> [!tip] Quick fact
> - **Engel's Law:** As household income rises, the share of income spent on staple necessities (such as basic food) falls while the share spent on luxury goods rises *(MESL_ECON ELEMENTS.pdf p. 18)*.
> - **Forced saving:** Saving that occurs because desired goods are unavailable for purchase rather than because the consumer voluntarily chose to save *(MESL_ECON ELEMENTS.pdf p. 4)*.

### 1.2 Utility, diminishing marginal utility, and consumer surplus

Why does a buyer pay P900 for the first unit of a spare filter kit, P750 for the second, and only P500 for the fourth? The reason is **utility**, the satisfaction or usefulness a good provides, and the fact that each successive unit satisfies a less urgent need than the one before it.

> [!info] Utility and marginal utility
> **Utility** is the capacity of a commodity or service to satisfy a human want.[^utility-typo] **Total utility ($TU$)** is the cumulative satisfaction gained from consuming $Q$ units. **Marginal utility ($MU$)** is the extra satisfaction gained from consuming one additional unit.
>
> Formula: $MU = \dfrac{\Delta TU}{\Delta Q}$
>
> Units: utils (ordinal satisfaction units) per unit of good.
>
> *(MESL_ECON ELEMENTS.pdf p. 4, p. 22; Mankiw Ch. 21)*

> [!info] Law of diminishing marginal utility
> As a consumer consumes additional units of the same good within a given period (other factors constant), the marginal utility of each extra unit eventually declines. Total utility rises while $MU > 0$, reaches its maximum where $MU = 0$ (the **saturation point**), and falls once $MU < 0$ (disutility).
>
> *(Mankiw Ch. 21; Sta. Maria, introductory chapter)*

Because each extra unit yields less marginal satisfaction, a buyer will only purchase more units if the price falls. That single behavioral fact explains why market demand curves slope downward. When a single market price $P$ prevails, buyers still earn a net gain on all earlier units they valued above $P$.

> [!info] Consumer surplus
> **Consumer surplus ($CS$)** is the difference between the maximum amount a buyer is willing to pay for a good and the actual market price paid. Geometrically, it is the area below the demand curve and above the market price line up to the quantity bought.
>
> Formula: $CS = \sum_{k=1}^{Q} (WTP_k - P)$ (discrete) or $CS = \dfrac{1}{2}(P_{\max} - P)Q$ (linear demand)
>
> Units: pesos (PHP).
>
> *(Mankiw Ch. 7)*

![[em-micro-01-utility-curves.webp|480]]
*Figure 1. Total utility (TU) climbs at a decreasing rate and peaks at Q = 5 while marginal utility (MU) drops steadily and turns negative at Q = 6. Computed from the discrete schedule in Worked Example 1.*

> [!example] Worked Example 1. Marginal utility and consumer surplus
> A technician's total utility schedule for backup sensor packs is $TU = [0, 40, 72, 96, 112, 120, 118]$ utils for $Q = 0$ to $6$ units. Separately, a workshop's willingness to pay (WTP) for replacement bearings is P900, P750, P620, P500, and P400 for units 1 through 5, while the market price is P500 per bearing. (a) Compute $MU$ for each unit of the sensor pack and identify where disutility begins. (b) Find how many bearings the workshop buys and its total consumer surplus. (c) For a market with linear demand $P = 1000 - 20Q$ at price $P = 400$ PHP/unit, find the continuous consumer surplus.
>
> **Basis.** Discrete first differences for $MU$; rational buyer purchases whenever $WTP \ge P$. Own board-style example built on Section 1.2.
>
> **(a) Marginal utility schedule**
>
> $MU_1 = 40 - 0 = 40\ \text{utils}$
>
> $MU_2 = 72 - 40 = 32\ \text{utils}$
>
> $MU_3 = 96 - 72 = 24\ \text{utils}$
>
> $MU_4 = 112 - 96 = 16\ \text{utils}$
>
> $MU_5 = 120 - 112 = 8\ \text{utils}$
>
> $MU_6 = 118 - 120 = -2\ \text{utils}$ (disutility starts at unit 6)
>
> **(b) Discrete consumer surplus at $P = 500$ PHP**
>
> Units bought: 4 bearings (units 1 to 4 have $WTP \ge 500$; unit 5 has $WTP = 400 < 500$, so it is not bought).
>
> $CS = (900 - 500) + (750 - 500) + (620 - 500) + (500 - 500)$
>
> $CS = 400 + 250 + 120 + 0 = 770\ \text{PHP}$
>
> **(c) Continuous consumer surplus on $P = 1000 - 20Q$**
>
> $400 = 1000 - 20Q \Rightarrow Q = \dfrac{600}{20} = 30\ \text{units}$
>
> $CS = \dfrac{1}{2}(1000 - 400)(30) = \dfrac{1}{2}(600)(30) = 9000\ \text{PHP}$
>
> > [!success] Answer
> > (a) **$MU = [40, 32, 24, 16, 8, -2]$ utils; peak $TU = 120$ at $Q = 5$, disutility begins at $Q = 6$.** (b) **4 bearings bought; consumer surplus = P770.** (c) **Continuous consumer surplus = P9,000.**

### 1.3 Board-exam value definitions

Engineering economics and management exams frequently test distinctions among accounting, market, and intangible values. Table 1 collects the exact terms that appear on the Philippine ME board *(MESL_ECON ELEMENTS.pdf pp. 21, 23-25, 27; Sullivan et al. Ch. 2; Sta. Maria, introductory chapter)*.

| Value term | Exact definition | Where it is used |
|---|---|---|
| **Market value** | Price a willing buyer will pay to a willing seller when neither is under compulsion to buy or sell and both have equal advantage | Replacement studies (defender's true opportunity cost in [[Replacement, Breakeven and Risk]]) |
| **Fair value** | Worth of a property determined by a disinterested third party to establish an equitable price between buyer and seller | Disputes, appraisals, and regulatory rate bases |
| **Book value** | Worth of an asset as shown in the company's accounting records (original cost minus accumulated depreciation) | Balance sheets and tax depreciation ([[Depreciation, Depletion and Taxes]]) |
| **Salvage (resale) value** | Estimated price obtainable when an asset is retired at the end of its useful life and can still be used elsewhere | Capital budgeting cash flows at $t = n$ |
| **Scrap (junk) value** | Amount recoverable if the asset is disposed of strictly as broken-up material (such as scrap steel or copper) | End-of-life disposal when no functional resale exists |
| **Utility (use) value** | Value an owner places on a property based on the functional service it provides in current operations | Internal engineering keep-or-retire judgments |
| **Goodwill value** | Intangible value of an established firm arising from reputation, customer loyalty, brand, and favorable location | Business acquisitions (purchase price above net identifiable assets) |
| **Franchise value** | Intangible value arising from an exclusive legal right to supply a specific product or service in a stated geographic area | Franchised utilities, distribution concessions |

## 2. Demand, supply, market equilibrium, and price controls

Section 1.2 of [[Time Value of Money, Interest and Cash Flow Equivalence]] solved a basic linear equilibrium problem. Engineering managers also need to separate price changes from non-price market shocks and predict what happens when regulators cap prices or levy per-unit taxes *(Mankiw Ch. 4 and 6; Sullivan et al. Ch. 2; MESL_ECON ELEMENTS.pdf pp. 4-5, 18, 21)*.

### 2.1 Movement along a curve vs. shift of a curve

> [!info] Demand and supply
> **Demand** is the quantity of a commodity that buyers are willing and able to purchase at a given price, time, and place. **Supply** is the quantity of a commodity that sellers are willing and able to offer for sale at a given price, time, and place.
>
> *(MESL_ECON ELEMENTS.pdf p. 4, p. 5, p. 21)*

Confusing a **movement along** a curve with a **shift of** the entire curve is the most frequent conceptual error in introductory microeconomics:

- **Change in quantity demanded (or supplied):** a movement *along* a fixed curve caused strictly by a change in the good's **own price** $P$.
- **Change in demand (or supply):** a *shift* of the entire curve left or right caused by a **non-price determinant**.

| Curve shifted | Non-price determinants (shifters) | Effect of a rightward shift (increase) |
|---|---|---|
| **Demand ($D$)** | Buyer income, consumer tastes, prices of substitutes or complements, expectations of future prices, number of buyers | Equilibrium price $P^*$ rises; equilibrium quantity $Q^*$ rises |
| **Supply ($S$)** | Input and raw-material prices, manufacturing technology, excise taxes or subsidies, seller price expectations, number of sellers | Equilibrium price $P^*$ falls; equilibrium quantity $Q^*$ rises |

*(Mankiw Ch. 4)*

> [!tip] Quick fact
> - **Law of Supply and Demand:** Under free competition, the market price of a product settles at the value where quantity supplied equals quantity demanded ($Q_s = Q_d$) *(MESL_ECON ELEMENTS.pdf p. 5, p. 18)*.
> - If market price sits **above** equilibrium ($P > P^*$), $Q_s > Q_d$ and a **surplus** (excess supply) pushes price down.
> - If market price sits **below** equilibrium ($P < P^*$), $Q_d > Q_s$ and a **shortage** (excess demand) pushes price up.

### 2.2 Price ceilings, price floors, and excise tax incidence

When a government fixes a legal price limit, the market cannot clear if the limit is **binding**:

- A **price ceiling** is a legal maximum price. It is **binding** only when set *below* equilibrium ($P_{\text{ceil}} < P^*$), creating a persistent **shortage** equal to $Q_d(P_{\text{ceil}}) - Q_s(P_{\text{ceil}})$. A ceiling set above $P^*$ is non-binding and has no effect.
- A **price floor** is a legal minimum price (such as a statutory minimum wage or agricultural support price). It is **binding** only when set *above* equilibrium ($P_{\text{floor}} > P^*$), creating a persistent **surplus** equal to $Q_s(P_{\text{floor}}) - Q_d(P_{\text{floor}})$.

When a government levies a **specific (per-unit) excise tax** $t$ on a product, it drives a wedge of height $t$ between the price buyers pay ($P_b$) and the net price sellers receive ($P_s$):

$$P_b - P_s = t \qquad \text{with} \qquad Q_d(P_b) = Q_s(P_s) = Q_t$$

It makes no difference whether the law collects the tax from buyers or from sellers: the equilibrium $P_b$, $P_s$, and $Q_t$ are identical. The **tax incidence** (who bears the heavier share of the burden) depends solely on relative elasticity: **the more inelastic side of the market bears the larger share of the tax.** The tax shrinks traded quantity from $Q^*$ to $Q_t$, generating government revenue $R_{\text{tax}} = t Q_t$ and a **deadweight loss (DWL)** equal to the lost surplus from mutually beneficial trades that no longer occur:

$$\text{DWL} = \frac{1}{2}\,t\,(Q^* - Q_t)$$

*(Mankiw Ch. 6 and 8)*

![[em-micro-02-equilibrium-shifts-controls.webp|540]]
*Figure 2. (a) Leftward supply shift raises equilibrium price from P60 to P70, and a binding price ceiling at P55 opens a 180-unit shortage (Worked Example 2). (b) A P25/unit excise tax splits into P15 buyer burden, P10 seller burden, and a P375 deadweight loss triangle (Worked Example 3).*

> [!example] Worked Example 2. Market equilibrium, supply shock, and a binding price ceiling
> Monthly demand for flanged steel elbows is $Q_d = 600 - 4P$ and initial supply is $Q_{s1} = -120 + 8P$, where $P$ is in pesos per unit. (a) Find the initial equilibrium price and quantity. (b) Higher steel import costs shift supply to $Q_{s2} = -240 + 8P$. Find the new equilibrium. (c) If a regulator imposes a price ceiling of P55 per unit on the shifted market, determine whether a shortage or surplus occurs and compute its size.
>
> **Basis.** Linear demand and supply curves; $Q_d = Q_s$ at equilibrium. Own board-style example built on Section 2.1 and 2.2.
>
> **(a) Initial equilibrium**
>
> $600 - 4P = -120 + 8P$
>
> $720 = 12P \Rightarrow P_1^* = 60\ \text{PHP/unit}$
>
> $Q_1^* = 600 - 4(60) = 360\ \text{units/month}$
>
> **(b) Equilibrium after leftward supply shift**
>
> $600 - 4P = -240 + 8P$
>
> $840 = 12P \Rightarrow P_2^* = 70\ \text{PHP/unit}$
>
> $Q_2^* = 600 - 4(70) = 320\ \text{units/month}$
>
> **(c) Price ceiling at $P_c = 55$ PHP/unit**
>
> Because $P_c = 55 < P_2^* = 70$, the ceiling is binding.
>
> $Q_d(55) = 600 - 4(55) = 380\ \text{units}$
>
> $Q_{s2}(55) = -240 + 8(55) = 200\ \text{units}$
>
> $\text{Shortage} = Q_d - Q_{s2} = 380 - 200 = 180\ \text{units/month}$
>
> > [!success] Answer
> > (a) **P60/unit, 360 units/month.** (b) **P70/unit, 320 units/month.** (c) **Binding ceiling causing a shortage of 180 units/month.**

> [!example] Worked Example 3. Excise tax incidence and deadweight loss
> Industrial solvent demand is $Q_d = 500 - 2P_b$ and supply is $Q_s = -100 + 3P_s$, with $P$ in pesos per liter and $Q$ in liters per day. A specific excise tax of $t = 25$ PHP/L is imposed. Find (a) the pre-tax equilibrium, (b) the post-tax buyer price $P_b$, seller price $P_s$, and quantity $Q_t$, (c) the tax revenue, buyer and seller tax shares, and deadweight loss.
>
> **Basis.** Tax wedge $P_b = P_s + t$ with market clearing $Q_d(P_b) = Q_s(P_s)$. Own board-style example built on Section 2.2.
>
> **(a) Pre-tax equilibrium ($P_b = P_s = P_0$)**
>
> $500 - 2P_0 = -100 + 3P_0$
>
> $600 = 5P_0 \Rightarrow P_0 = 120\ \text{PHP/L}$
>
> $Q_0 = 500 - 2(120) = 260\ \text{L/day}$
>
> **(b) Post-tax equilibrium ($P_b = P_s + 25$)**
>
> $500 - 2(P_s + 25) = -100 + 3P_s$
>
> $450 - 2P_s = -100 + 3P_s \Rightarrow 550 = 5P_s \Rightarrow P_s = 110\ \text{PHP/L}$
>
> $P_b = 110 + 25 = 135\ \text{PHP/L}$
>
> $Q_t = 500 - 2(135) = 230\ \text{L/day}$
>
> **(c) Revenue, incidence, and deadweight loss**
>
> $R_{\text{tax}} = t Q_t = (25\ \text{PHP/L})(230\ \text{L/day}) = 5750\ \text{PHP/day}$
>
> $\text{Buyer burden} = P_b - P_0 = 135 - 120 = 15\ \text{PHP/L}\ (60\%)$
>
> $\text{Seller burden} = P_0 - P_s = 120 - 110 = 10\ \text{PHP/L}\ (40\%)$
>
> $\text{DWL} = \dfrac{1}{2}(25\ \text{PHP/L})(260 - 230\ \text{L/day}) = 375\ \text{PHP/day}$
>
> > [!success] Answer
> > (a) **P120/L, 260 L/day.** (b) **$P_b =$ P135/L, $P_s =$ P110/L, $Q_t = 230$ L/day.** (c) **Tax revenue P5,750/day; buyers bear P15/L (60 %) and sellers bear P10/L (40 %); deadweight loss P375/day.**

## 3. Elasticity of demand and supply

Suppose a plant manager cuts the price of a pump by P100 and sales rise by 20 units. Is demand sensitive or insensitive? The raw slope $\Delta Q / \Delta P = -0.20$ units/peso cannot answer that question because changing units from pesos to dollars or from units to dozens changes the slope by an arbitrary factor. **Elasticity** solves this unit problem by taking the ratio of two **percentage changes**, which yields a dimensionless number *(Mankiw Ch. 5; Sullivan et al. Ch. 2)*.

### 3.1 Price elasticity of demand: midpoint and point formulas

> [!info] Price elasticity of demand ($E_d$)
> **Price elasticity of demand** measures how strongly quantity demanded responds to a percentage change in the good's own price:
>
> Point formula: $E_d = \dfrac{\%\Delta Q}{\%\Delta P} = \dfrac{dQ}{dP}\cdot\dfrac{P}{Q}$
>
> Midpoint (arc) formula between $(P_1, Q_1)$ and $(P_2, Q_2)$: $E_d = \dfrac{(Q_2 - Q_1)/[(Q_1 + Q_2)/2]}{(P_2 - P_1)/[(P_1 + P_2)/2]}$
>
> Units: dimensionless. Because demand slopes downward, $E_d < 0$; classification uses the absolute value $|E_d|$.
>
> *(Mankiw Ch. 5)*

Use the **midpoint (arc) formula** whenever a problem gives two discrete price-quantity points $(P_1, Q_1)$ and $(P_2, Q_2)$ so the result does not depend on which point is treated as the starting base. Use the **point formula** when a demand equation $Q(P)$ and a single operating point are given.

| Category | Condition on $\|E_d\|$ | Demand curve shape | Effect of a price increase on Total Revenue ($TR = PQ$) |
|---|---|---|---|
| **Perfectly inelastic** | $\|E_d\| = 0$ | Vertical line | $TR$ rises in exact proportion to $P$ |
| **Inelastic** | $0 < \|E_d\| < 1$ | Steep downward slope | $TR$ **rises** ($\%\Delta Q$ is smaller than $\%\Delta P$) |
| **Unit elastic** | $\|E_d\| = 1$ | Rectangular hyperbola (or midpoint of linear curve) | $TR$ is **unchanged** (reaches its maximum on a linear curve) |
| **Elastic** | $\|E_d\| > 1$ | Flat downward slope | $TR$ **falls** ($\%\Delta Q$ is larger than $\%\Delta P$) |
| **Perfectly elastic** | $\|E_d\| = \infty$ | Horizontal line | Any price rise drops $Q$ and $TR$ to zero |

*(Mankiw Ch. 5; Sta. Maria, introductory chapter)*

> [!tip] Quick fact
> - **Total Revenue Test:** Price and total revenue move in the **same direction** when demand is inelastic ($|E_d| < 1$) and in **opposite directions** when demand is elastic ($|E_d| > 1$).
> - On any **linear demand curve** $P = a - bQ$, the slope is constant, yet elasticity changes at every point: elastic in the upper half ($Q < a/(2b)$), unit elastic at the exact midpoint ($P = a/2$, $Q = a/(2b)$), and inelastic in the lower half ($Q > a/(2b)$).
> - Four main factors make demand more elastic: **more close substitutes**, **luxury rather than necessity**, **larger share of the buyer's budget**, and a **longer time horizon** to adjust.

![[em-micro-03-elasticity-revenue.webp|480]]
*Figure 3. Along a linear demand curve P = 200 - 0.25Q, the upper half is elastic, the lower half is inelastic, and Total Revenue peaks directly below the unit-elastic midpoint at Q = 400 and P = P100 (Worked Example 5).*

### 3.2 Income, cross-price, and supply elasticity

The same percentage-ratio idea extends to buyer income, related goods, and producer supply *(Mankiw Ch. 5)*:

> [!info] Income, cross-price, and supply elasticity
> - **Income elasticity of demand:** $E_I = \dfrac{\%\Delta Q_d}{\%\Delta I}$. If $E_I > 0$, the good is **normal** ($0 < E_I < 1$ necessity; $E_I > 1$ luxury). If $E_I < 0$, the good is **inferior**.
> - **Cross-price elasticity of demand:** $E_{xy} = \dfrac{\%\Delta Q_x}{\%\Delta P_y}$. If $E_{xy} > 0$, goods $x$ and $y$ are **substitutes**. If $E_{xy} < 0$, they are **complements**. If $E_{xy} = 0$, they are unrelated.
> - **Price elasticity of supply:** $E_s = \dfrac{\%\Delta Q_s}{\%\Delta P} = \dfrac{dQ_s}{dP}\cdot\dfrac{P}{Q_s} \ge 0$. Supply is more inelastic in the short run (fixed plant capacity) and more elastic in the long run (firms can build new plants or exit).
>
> *(Mankiw Ch. 5)*

> [!example] Worked Example 4. Midpoint price elasticity and the total revenue test
> A valve distributor cuts the price of a 2-inch gate valve from P2,000 to P1,800 per unit. Monthly sales increase from 400 units to 460 units. (a) Compute the midpoint price elasticity of demand and classify it. (b) Verify the result using the total revenue test.
>
> **Basis.** Two discrete price-quantity points require the midpoint (arc) formula. Own board-style example built on Section 3.1.
>
> **(a) Midpoint elasticity**
>
> $\%\Delta Q = \dfrac{460 - 400}{(400 + 460)/2} = \dfrac{60}{430} = +0.13953$
>
> $\%\Delta P = \dfrac{1800 - 2000}{(2000 + 1800)/2} = \dfrac{-200}{1900} = -0.10526$
>
> $E_d = \dfrac{+0.13953}{-0.10526} = -1.3256 \Rightarrow |E_d| = 1.33 > 1\ \text{(elastic)}$
>
> **(b) Total revenue test**
>
> $TR_1 = (2000\ \text{PHP/unit})(400\ \text{units}) = 800\,000\ \text{PHP}$
>
> $TR_2 = (1800\ \text{PHP/unit})(460\ \text{units}) = 828\,000\ \text{PHP}$
>
> $\Delta TR = 828\,000 - 800\,000 = +28\,000\ \text{PHP}$
>
> > [!success] Answer
> > (a) **$E_d = -1.33$ ($|E_d| = 1.33$, elastic demand).** (b) **Cutting price raised total revenue by P28,000 (from P800,000 to P828,000), which confirms elastic demand.**

> [!example] Worked Example 5. Point elasticity, revenue maximization, and cross-price classification
> Demand for a standard steel coupling is $Q = 800 - 4P$ (equivalently $P = 200 - 0.25Q$), with $P$ in pesos per unit. (a) Find the point price elasticity at $P = 60$ PHP/unit. (b) Find the price and quantity that maximize total revenue, and compute that maximum revenue. (c) Separately, if buyer income rises 10 % and demand for an industrial grade rises 18 %, while a 12 % rise in the price of good Y cuts demand for good X by 6 %, classify both relationships.
>
> **Basis.** Point elasticity $E_d = (dQ/dP)(P/Q)$; total revenue peaks at $|E_d| = 1$. Own board-style example built on Section 3.1 and 3.2.
>
> **(a) Point elasticity at $P = 60$ PHP**
>
> $Q = 800 - 4(60) = 560\ \text{units}$
>
> $E_d = (-4)\left(\dfrac{60}{560}\right) = -\dfrac{3}{7} \approx -0.429 \Rightarrow |E_d| = 0.429 < 1\ \text{(inelastic)}$
>
> **(b) Revenue-maximizing price and quantity**
>
> $TR = P Q = (200 - 0.25Q)Q = 200Q - 0.25Q^2$
>
> $\dfrac{d(TR)}{dQ} = 200 - 0.50Q = 0 \Rightarrow Q = 400\ \text{units}$
>
> $P = 200 - 0.25(400) = 100\ \text{PHP/unit}$
>
> $TR_{\max} = (100\ \text{PHP/unit})(400\ \text{units}) = 40\,000\ \text{PHP}$
>
> **(c) Income and cross-price elasticities**
>
> $E_I = \dfrac{+18\%}{+10\%} = +1.80 > 1\ \text{(normal luxury good)}$
>
> $E_{xy} = \dfrac{-6\%}{+12\%} = -0.50 < 0\ \text{(complements)}$
>
> > [!success] Answer
> > (a) **$E_d = -0.429$ (inelastic).** (b) **$P =$ P100/unit, $Q = 400$ units, $TR_{\max} =$ P40,000.** (c) **$E_I = +1.80$ (normal luxury); $E_{xy} = -0.50$ (complements).**

## 4. Production, diminishing returns, and cost functions

Section 1.3 and 1.4 of [[Time Value of Money, Interest and Cash Flow Equivalence]] defined the law of diminishing returns and the five basic cost types (fixed, variable, incremental, sunk, and opportunity cost). Here we connect those physical production laws directly to a firm's short-run cost curves, the board's manufacturing cost build-up, and the profit-maximizing rule $MR = MC$ *(Mankiw Ch. 13 and 14; Sullivan et al. Ch. 2; MESL_ECON ELEMENTS.pdf pp. 5-8)*.

### 4.1 Short run vs. long run and the three stages of production

In economics, the **short run** means any time horizon over which at least one factor of production (such as factory floor area or installed machines) is **fixed**, regardless of calendar length. The **long run** is a horizon long enough for the firm to vary *all* inputs, including building a larger plant or exiting the industry.

In the short run, adding variable labor $L$ to fixed plant capacity yields three production measures: **total product** ($TP$), **average product** ($AP = TP/L$), and **marginal product** ($MP = \Delta TP / \Delta L$). As established in [[Time Value of Money, Interest and Cash Flow Equivalence]], the **law of diminishing returns** states that once fixed equipment becomes crowded, $MP$ eventually falls *(MESL_ECON ELEMENTS.pdf p. 5)*. This divides short-run production into three distinct stages:

- **Stage I (from $L = 0$ to $AP_{\max}$):** $MP > AP$, so average product is still rising. Fixed plant equipment is underutilized; no rational firm stops in Stage I if it is profitable to produce at all.
- **Stage II (from $AP_{\max}$ to $TP_{\max}$, where $MP = 0$):** Both $AP$ and $MP$ decline, yet $MP > 0$ so total output still rises. **Every rational engineering manager operates inside Stage II.**
- **Stage III (beyond $TP_{\max}$, where $MP < 0$):** Adding another worker actually reduces total output due to severe congestion. Operating in Stage III is always irrational.

In the **long run**, scaling all inputs up together produces **economies of scale** when long-run average total cost ($LRATC$) falls as output rises (due to specialization and larger process equipment), **constant returns to scale** when $LRATC$ is flat, and **diseconomies of scale** when $LRATC$ rises (due to coordination overhead in giant organizations). The smallest output at which $LRATC$ reaches its minimum is the **minimum efficient scale (MES)** *(Mankiw Ch. 13)*.

### 4.2 Short-run cost curves and the manufacturing cost hierarchy

> [!info] Short-run unit cost curves
> From total cost $TC(Q) = FC + VC(Q)$, dividing by output $Q$ gives the three average curves, while differentiating gives marginal cost:
>
> - **Average fixed cost:** $AFC = \dfrac{FC}{Q}$ (always falls monotonically as $Q$ increases)
> - **Average variable cost:** $AVC = \dfrac{VC}{Q}$
> - **Average total cost:** $ATC = \dfrac{TC}{Q} = AFC + AVC$
> - **Marginal cost:** $MC = \dfrac{d(TC)}{dQ} = \dfrac{d(VC)}{dQ}$ (independent of fixed cost $FC$)
>
> Units: pesos per unit (PHP/unit).
>
> *(Mankiw Ch. 13; Sullivan et al. Ch. 2)*

One mathematical identity sets the shape of every textbook cost graph: **the $MC$ curve always intersects both $AVC$ and $ATC$ at their exact minimum points.** The reason is identical to an exam average: if the next unit's marginal cost is below the current average ($MC < ATC$), producing it pulls $ATC$ down; if $MC > ATC$, producing it pulls $ATC$ up. Therefore $ATC$ can only flatten at its minimum where $MC = ATC$.

> [!note] Manufacturing cost hierarchy on the ME board
> Philippine ME board exams test a four-step cost build-up that classifies plant expenses into accounting layers *(MESL_ECON ELEMENTS.pdf pp. 7-8)*:
>
> 1. **Prime cost** = Direct materials + Direct labor
> 2. **Factory cost** = Prime cost + Factory overhead (indirect manufacturing cost such as supervision, indirect labor, plant utilities, and equipment depreciation)
> 3. **Manufacturing cost** = Factory cost + Research & development (R&D) + Administrative expenses
> 4. **Total cost** = Manufacturing cost + Selling (marketing) expenses
>
> **Semi-variable (mixed or step-wise) cost** is a cost that stays flat over an output band and jumps step-wise when a new shift, supervisor, or machine is added *(MESL_ECON ELEMENTS.pdf p. 7)*.

### 4.3 Profit maximization ($MR = MC$) and the shutdown rule

Economic profit is $\pi(Q) = TR(Q) - TC(Q)$. Setting the first derivative to zero gives the universal profit-maximizing rule valid in **every** market structure:

$$\frac{d\pi}{dQ} = MR - MC = 0 \implies MR = MC \qquad \left(\text{with } \frac{d(MR)}{dQ} < \frac{d(MC)}{dQ}\right)$$

As long as an extra unit adds more to revenue than to cost ($MR > MC$), producing it increases profit. Once $MR < MC$, the last unit loses money. Profit is therefore maximized where $MR = MC$ on the rising portion of $MC$.

What if the best possible output still yields a loss ($P < ATC$)? In the **short run**, fixed cost $FC$ is already committed (sunk for the period). Shutting the plant down yields a loss equal to $-FC$. Operating yields $TR - VC - FC = (P - AVC)Q - FC$. Operating beats shutting down whenever $P \ge AVC$:

- **Short-run shutdown condition:** Shut down if $P < AVC_{\min}$ (revenue cannot even cover out-of-pocket variable costs). Continue operating at a loss if $AVC_{\min} \le P < ATC_{\min}$ because every unit sold pays back part of $FC$.
- **Long-run exit condition:** Exit the industry if $P < ATC_{\min}$ (since all costs are variable in the long run).
- **Zero-profit (break-even) point:** $P = ATC_{\min}$ (where $MR = MC = ATC$). For constant unit variable cost $v$ and constant price $p$, this reduces to the linear break-even formula $Q_{\text{BE}} = FC / (p - v)$ covered in [[Replacement, Breakeven and Risk]].

![[em-micro-04-cost-curves-mr-mc.webp|520]]
*Figure 4. Short-run unit cost curves for Worked Example 6: MC cuts ATC at its minimum (Q = 300, P400/unit), profit is maximized at MR = MC (Q = 400, P500/unit), and the shaded rectangle shows P35,000/month economic profit.*

> [!example] Worked Example 6. Short-run cost curves and profit maximization
> A machine shop producing precision bushings has a monthly total cost function $TC(Q) = 45\,000 + 100Q + 0.5Q^2$ (in pesos). It sells into a competitive market at a fixed price of $P = 500$ PHP/unit. Find (a) $FC$, $VC$, $ATC$, $AVC$, and $MC$, (b) the output that minimizes $ATC$ and the minimum $ATC$, (c) the profit-maximizing output $Q^*$ and maximum monthly profit, and (d) the short-run shutdown price.
>
> **Basis.** Competitive price taker has $MR = P = 500$ PHP/unit. Own board-style example built on Section 4.2 and 4.3.
>
> **(a) Cost functions**
>
> $FC = 45\,000\ \text{PHP/month}$, $\quad VC(Q) = 100Q + 0.5Q^2$
>
> $ATC(Q) = \dfrac{45\,000}{Q} + 100 + 0.5Q$
>
> $AVC(Q) = 100 + 0.5Q$
>
> $MC(Q) = \dfrac{d(TC)}{dQ} = 100 + Q$
>
> **(b) Minimum average total cost ($MC = ATC$ or $d(ATC)/dQ = 0$)**
>
> $\dfrac{d(ATC)}{dQ} = -\dfrac{45\,000}{Q^2} + 0.5 = 0 \Rightarrow Q^2 = 90\,000 \Rightarrow Q_{\min ATC} = 300\ \text{units/month}$
>
> $ATC_{\min} = \dfrac{45\,000}{300} + 100 + 0.5(300) = 150 + 100 + 150 = 400\ \text{PHP/unit}$
>
> (Check: $MC(300) = 100 + 300 = 400\ \text{PHP/unit} = ATC_{\min}$.)
>
> **(c) Profit-maximizing output ($MR = MC$)**
>
> $500 = 100 + Q^* \Rightarrow Q^* = 400\ \text{units/month}$
>
> $TR = (500\ \text{PHP/unit})(400\ \text{units}) = 200\,000\ \text{PHP/month}$
>
> $TC = 45\,000 + 100(400) + 0.5(400)^2 = 45\,000 + 40\,000 + 80\,000 = 165\,000\ \text{PHP/month}$
>
> $\pi_{\max} = 200\,000 - 165\,000 = 35\,000\ \text{PHP/month}$
>
> **(d) Short-run shutdown price**
>
> $AVC(Q) = 100 + 0.5Q$ is strictly increasing for $Q > 0$, so its infimum (shutdown floor) is $P_{\text{shut}} = 100$ PHP/unit.
>
> > [!success] Answer
> > (a) **$MC = 100 + Q$, $AVC = 100 + 0.5Q$, $ATC = 45\,000/Q + 100 + 0.5Q$.** (b) **$Q = 300$ units/month at $ATC_{\min} =$ P400/unit.** (c) **$Q^* = 400$ units/month; maximum profit = P35,000/month.** (d) **Shutdown floor = P100/unit.**

> [!example] Worked Example 7. Manufacturing cost hierarchy and unit pricing
> A fabrication plant produces 2,000 pump housings in a quarter with these costs: direct materials P420,000, direct labor P280,000, factory overhead (supervision, utilities, depreciation) P180,000, R&D and administrative expenses P120,000, and selling and marketing expenses P80,000. Compute (a) prime cost, (b) factory cost, (c) manufacturing cost, (d) total cost and unit cost, and (e) the unit selling price for a 25 % markup on total cost.
>
> **Basis.** Four-layer Philippine ME board manufacturing cost hierarchy *(MESL_ECON ELEMENTS.pdf p. 8)*. Own board-style example.
>
> **(a) Prime cost**
>
> $\text{Prime cost} = 420\,000 + 280\,000 = 700\,000\ \text{PHP}$
>
> **(b) Factory cost**
>
> $\text{Factory cost} = 700\,000 + 180\,000 = 880\,000\ \text{PHP}$
>
> **(c) Manufacturing cost**
>
> $\text{Manufacturing cost} = 880\,000 + 120\,000 = 1\,000\,000\ \text{PHP}$
>
> **(d) Total cost and unit cost**
>
> $\text{Total cost} = 1\,000\,000 + 80\,000 = 1\,080\,000\ \text{PHP}$
>
> $\text{Unit cost} = \dfrac{1\,080\,000\ \text{PHP}}{2000\ \text{units}} = 540\ \text{PHP/unit}$
>
> **(e) Unit selling price (25 % markup on total cost)**
>
> $P = 540\,(1 + 0.25) = 675\ \text{PHP/unit}$
>
> > [!success] Answer
> > (a) **Prime cost P700,000.** (b) **Factory cost P880,000.** (c) **Manufacturing cost P1,000,000.** (d) **Total cost P1,080,000 (P540/unit).** (e) **Unit selling price P675/unit.**

## 5. Market structures and pricing behavior

Section 1.3 of [[Time Value of Money, Interest and Cash Flow Equivalence]] gave the four main seller-side structures. The Philippine ME board tests both **seller-side** (`-poly`) and **buyer-side** (`-psony`) structures, plus bilateral markets and quantitative monopoly pricing *(MESL_ECON ELEMENTS.pdf pp. 19-20, 23, 25; Mankiw Ch. 14-17; Sta. Maria, introductory chapter)*.

### 5.1 Complete seller-side and buyer-side market matrix

Decode every board market-structure question from its Greek roots: **`-poly` = sellers**, **`-psony` = buyers**; **`mono-` = one**, **`duo-` = two**, **`oligo-` = few**, **`bilateral` = restricted on both sides**.

| Market structure | Sellers | Buyers | Defining feature | Example |
|---|---|---|---|---|
| **Perfect competition** | Many | Many | Identical product, free entry and exit, price taker ($P = MR = MC$) | Rice, agricultural produce, bulk commodities |
| **Monopolistic competition** | Many | Many | Differentiated products, non-price competition (branding), easy entry | Restaurants, machine-tool distributors |
| **Oligopoly** | Few | Many | Mutual interdependence (one firm's price cut triggers rival reactions); high barriers | Cement, telecommunications, petroleum refining |
| **Duopoly** | Two | Many | Special case of oligopoly with exactly two dominant sellers | Commercial wide-body airframes (Airbus, Boeing) |
| **Monopoly** | One | Many | Single seller of a unique product with no close substitute; high barriers | Franchised electric distribution utility |
| **Monopsony** | Many | One | Single buyer with no close alternative outlet | Government defense procurement, sole sugar mill in a valley |
| **Duopsony** | Many | Two | Exactly two buyers facing many competing sellers | Two major regional buyers of a specialized crop or part |
| **Oligopsony** | Many | Few | Few large buyers exerting downward pressure on supplier prices | Large supermarket chains buying from small growers |
| **Bilateral monopoly** | One | One | Single seller negotiating against a single buyer; price settled by bargaining | Sole labor union negotiating with a single company-town employer |
| **Bilateral oligopoly** | Few | Few | Few sellers facing few buyers | Major aircraft engine makers selling to a few airframe manufacturers |

*(MESL_ECON ELEMENTS.pdf pp. 20, 23, 25; Mankiw Ch. 14-17; Sta. Maria, introductory chapter)*

> [!tip] Quick fact
> - **Contestable market:** A market with low or zero sunk entry and exit barriers, so the mere threat of potential entrants disciplines incumbent firms to keep prices near competitive levels even if few firms currently operate *(MESL_ECON ELEMENTS.pdf p. 19)*.
> - **Natural monopoly:** An industry where a single firm can supply the entire market at lower average cost than two or more firms because fixed infrastructure costs are huge (such as municipal water mains or power transmission grids).
> - **Cartel:** A formal agreement among competing oligopolists to coordinate prices or restrict output and act like a joint monopoly (illegal under most competition laws, such as the Philippine Competition Act, RA 10667).
> - **Kinked demand curve (oligopoly):** Rivals match a firm's price cut (making lower demand inelastic) yet ignore a price hike (making upper demand elastic), which keeps oligopoly prices rigid.

### 5.2 Competitive vs. monopoly pricing and deadweight loss

A **competitive firm** faces a horizontal demand curve at the market price, so selling one more unit brings in exactly $P$: $MR = P$. Setting $MR = MC$ gives $P = MC$ (allocative efficiency). Free entry drives long-run economic profit to zero ($P = ATC_{\min}$).

A **monopolist** faces the entire downward-sloping market demand curve $P(Q)$. To sell one extra unit, the monopolist must lower the price on *all* previous units as well, so **marginal revenue lies strictly below price ($MR < P$)**. For any linear inverse demand curve:

$$P = a - bQ \implies TR = aQ - bQ^2 \implies MR = a - 2bQ$$

Notice the shortcut: **for linear demand, $MR$ shares the same vertical intercept $a$ and has exactly twice the slope ($-2b$).** To maximize profit, the monopolist:
1. Finds output $Q_m$ where $MR = MC$.
2. Moves **up to the demand curve** to read the monopoly price $P_m = P(Q_m)$ (never read price off the $MR$ curve).

Because the monopolist restricts output below the competitive level ($Q_m < Q_c$) and charges a markup above marginal cost ($P_m > MC$), society suffers a **deadweight loss** equal to the lost surplus on unproduced units:

$$\text{DWL}_{\text{monopoly}} = \frac{1}{2}(P_m - MC)(Q_c - Q_m) \quad \text{(for constant } MC \text{)}$$

*(Mankiw Ch. 15)*

![[em-micro-05-pc-vs-monopoly.webp|520]]
*Figure 5. For P = 200 - 0.5Q and constant MC = P40, perfect competition produces 320 units at P40, whereas a monopoly cuts output in half to 160 units at P120; the monopoly earns P12,800 in profit and creates P6,400 in deadweight loss (Worked Example 8).*

> [!example] Worked Example 8. Competitive equilibrium vs. monopoly pricing
> Market demand for a patented hydraulic seal is $P = 200 - 0.5Q$ (PHP/unit), and production has constant marginal and average total cost $MC = ATC = 40$ PHP/unit (zero fixed cost). Compare (a) competitive price, quantity, and profit, (b) monopoly quantity, price, and profit, and (c) monopoly deadweight loss.
>
> **Basis.** Competitive equilibrium satisfies $P = MC$; monopoly maximizes profit at $MR = MC$ and prices off demand. Own board-style example built on Section 5.2.
>
> **(a) Perfect competition ($P = MC$)**
>
> $200 - 0.5Q_c = 40 \Rightarrow 0.5Q_c = 160 \Rightarrow Q_c = 320\ \text{units}$
>
> $P_c = 40\ \text{PHP/unit}$, $\quad \pi_c = (40 - 40)(320) = 0\ \text{PHP}$
>
> **(b) Monopoly ($MR = MC$)**
>
> $MR = 200 - 2(0.5)Q = 200 - Q$
>
> $200 - Q_m = 40 \Rightarrow Q_m = 160\ \text{units}$
>
> $P_m = 200 - 0.5(160) = 120\ \text{PHP/unit}$
>
> $\pi_m = (P_m - ATC)\,Q_m = (120 - 40)(160) = 12\,800\ \text{PHP}$
>
> **(c) Deadweight loss**
>
> $\text{DWL} = \dfrac{1}{2}(P_m - MC)(Q_c - Q_m) = \dfrac{1}{2}(120 - 40)(320 - 160) = 6400\ \text{PHP}$
>
> > [!success] Answer
> > (a) **Perfect competition: $Q_c = 320$ units, $P_c =$ P40/unit, $\pi_c =$ P0.** (b) **Monopoly: $Q_m = 160$ units, $P_m =$ P120/unit, $\pi_m =$ P12,800.** (c) **Deadweight loss = P6,400.**

## 6. Forms of business organizations (Philippine statutory context)

Before an engineering firm signs contracts, hires staff, or borrows capital, its founders must choose a legal business structure. That choice sets **who bears personal liability for debts**, **how much capital can be raised**, **whether the firm survives an owner's exit**, and **how profits are taxed**. In the Philippines, these rules are governed by the Civil Code (RA 386), the Revised Corporation Code of 2019 (RA 11232), and the Philippine Cooperative Code (RA 9520) *(MESL_ECON ELEMENTS.pdf pp. 11, 19, 22-23, 31-32; Sta. Maria, introductory chapter)*.

### 6.1 The four primary legal forms

> [!info] Sole proprietorship
> A **sole proprietorship** is a business owned and operated by a single individual. It has no separate legal personality from its owner: the owner keeps all profits, makes all decisions, registers the business name with the Department of Trade and Industry (DTI), pays personal income tax on business earnings, and carries **unlimited personal liability** for all business debts. The business terminates upon the owner's death or withdrawal.
>
> *(Sta. Maria, introductory chapter; MESL_ECON ELEMENTS.pdf p. 31)*

> [!info] Partnership
> Under Article 1767 of the Civil Code of the Philippines (RA 386), a **partnership** is an association of two or more persons who bind themselves to contribute money, property, or industry to a common fund with the intention of dividing profits among themselves. Partnerships with capital of P3,000 or more register with the Securities and Exchange Commission (SEC).
>
> - **General partnership:** every partner participates in management, is an agent of the firm (mutual agency), and has **unlimited personal liability** (personal assets can be attached to pay partnership debts).
> - **Limited partnership:** has at least one general partner (unlimited liability) and one or more **limited partners** whose liability is capped at their capital contribution and who do not take part in management.
> - **Limited life:** a partnership is dissolved when a general partner dies, withdraws, or becomes insolvent.[^partnership-dissolve]
>
> *(Civil Code Art. 1767; MESL_ECON ELEMENTS.pdf pp. 22, 31-32)*

> [!info] Corporation
> Under Section 2 of the Revised Corporation Code of the Philippines (RA 11232, 2019), a **corporation** is an artificial being created by operation of law, having the right of succession and the powers, attributes, and properties expressly authorized by law or incidental to its existence. It is a **distinct legal entity** separate from its stockholders, registers with the SEC, and provides **limited liability** (stockholders are liable only up to the extent of their subscribed investment).
>
> *(RA 11232 Sec. 2; MESL_ECON ELEMENTS.pdf pp. 31-32)*

> [!warning] Philippine Statutory Update: RA 11232 (2019) vs. Old BP 68 (1980)
> Older Philippine engineering-economy textbooks and reviewers quote the repealed Corporation Code (BP 68 of 1980). Know both the **current law (RA 11232)** and the **legacy board-question wording** so you never get caught off guard:
>
> - **Number of incorporators:** Under **RA 11232 Sec. 10 and Sec. 116**, any person, partnership, association, or corporation, **singly (One Person Corporation, OPC) or jointly with others up to 15**, may organize a corporation (no 5-person minimum; regular multi-incorporator corporations start at 2). Legacy reviewers built on BP 68 state a minimum of **5 incorporators** (5 to 15).[^ra11232-incorp]
> - **Corporate lifespan:** Under **RA 11232 Sec. 11**, corporations have **perpetual existence** by default unless the articles of incorporation specify a fixed term. Legacy BP 68 capped corporate life at **50 years** (renewable).
> - **Minimum paid-up capital:** RA 11232 removed the general 25 % subscribed / 25 % paid-up minimum capital stock requirement for ordinary stock corporations (except where special laws apply).

> [!info] Cooperative, joint venture, and consortium
> - **Cooperative (RA 9520):** An autonomous and duly registered association of persons (minimum 15 natural persons for a primary cooperative) with a common bond of interest who voluntarily join together for their **mutual benefit**, registered with the Cooperative Development Authority (CDA). Control is democratic (**one member, one vote** regardless of share count), and net surplus is returned as **patronage refunds** and limited interest on share capital *(RA 9520 Art. 3; MESL_ECON ELEMENTS.pdf p. 11)*.
> - **Consortium:** A temporary grouping of independent firms, organizations, or governments brought together to pool resources and technical skills to execute a specific large project (such as an EPC power plant or railway bid) *(MESL_ECON ELEMENTS.pdf p. 19)*.
> - **Joint venture:** A contractual business arrangement in which two or more parties share ownership, costs, risks, and profits on a defined project or commercial venture.

### 6.2 Comparison matrix and corporate governance

| Attribute | Sole proprietorship | Partnership | Corporation (RA 11232) | Cooperative (RA 9520) |
|---|---|---|---|---|
| **Owners / founders** | 1 individual | 2 or more partners | 1 (OPC) or 2 to 15 incorporators | 15+ natural-person members |
| **Registration agency** | DTI | SEC (if capital $\ge$ P3,000) | SEC | CDA |
| **Legal personality** | Same as owner | Separate from partners | Distinct artificial being | Distinct juridical entity |
| **Owner liability** | Unlimited | Unlimited (general); limited (limited partner) | **Limited** to investment | **Limited** to share capital |
| **Lifespan** | Ends on owner's death | Dissolves on general partner exit | **Perpetual** by default | Perpetual (up to 50 yrs renewable; perpetual under RA 9520 amendments) |
| **Capital raising** | Low (owner savings, personal loans) | Moderate (partners' contributions) | **Highest** (common/preferred stock, corporate bonds) | Moderate (member shares, statutory reserves) |
| **Voting control** | Sole owner | Per partnership agreement | **1 share = 1 vote** (common stock) | **1 member = 1 vote** |
| **Taxation** | Personal income tax | Corporate tax (general business) or pass-through (GPP) | **Double taxation** (corporate income tax + tax on dividends) | Tax-exempt on member transactions (subject to CDA caps) |

*(RA 11232; RA 9520; Civil Code; Sta. Maria, introductory chapter; MESL_ECON ELEMENTS.pdf pp. 11, 22, 31-32)*

Inside a Philippine stock corporation, governance follows a three-tier chain (Figure 6): **Stockholders** elect the **Board of Directors** (led by the **Chairman of the Board**, the highest position in the corporate hierarchy tested on the ME board), and the Board sets policy, declares **dividends**, and appoints corporate officers (President, Treasurer, Corporate Secretary) to run daily operations *(MESL_ECON ELEMENTS.pdf p. 22, p. 32)*. Stock classes (**common stock** with residual claim and voting rights vs. **preferred stock** with dividend preference) and corporate debt (**bonds**) are covered quantitatively in [[Financial Accounting and Capital Financing]].

> [!tip] Quick fact
> - **Double taxation** is the classic disadvantage of a **corporation**: earnings are taxed first at the corporate level (25 % standard Philippine corporate income tax under CREATE, or 20 % for qualified MSMEs) and taxed again when distributed to individual stockholders as cash dividends (10 % final withholding tax for resident individuals) *(MESL_ECON ELEMENTS.pdf p. 31)*.
> - **"Enterprise"** is a general word for any business undertaking, **not** one of the specific legal forms of business organization *(MESL_ECON ELEMENTS.pdf p. 31)*.
> - **Authorized capital stock** is the maximum capital value a corporation is legally permitted to issue under its articles of incorporation *(MESL_ECON ELEMENTS.pdf p. 23)*.

![[em-micro-06-business-org-comparison.webp|540]]
*Figure 6. Left: three-tier corporate governance hierarchy under RA 11232. Right: legal registration, ownership, liability, and lifespan across the four main Philippine business forms.*

> [!example] Worked Example 9. Double taxation in a corporation vs. partnership profit split
> Two mechanical engineers run a fabrication firm that earns P2,000,000 in pre-tax operating profit. (a) If organized as a regular Philippine stock corporation paying 25 % corporate income tax and distributing 100 % of after-tax income as cash dividends subject to 10 % final withholding tax, find the corporate tax, dividend tax, total net cash received by the owners, and the combined effective tax rate. (b) If instead organized as a General Professional Partnership (exempt from corporate income tax, with partners taxed individually) sharing profits 60 % / 40 %, find each partner's pre-personal-tax share.
>
> **Basis.** Philippine CREATE standard corporate rate (25 %) and NIRC resident individual dividend final withholding tax (10 %). Own board-style example built on Section 6.1 and 6.2.
>
> **(a) Corporate double taxation**
>
> $\text{Corporate income tax} = 0.25\,(2\,000\,000\ \text{PHP}) = 500\,000\ \text{PHP}$
>
> $\text{Net income after corporate tax} = 2\,000\,000 - 500\,000 = 1\,500\,000\ \text{PHP}$
>
> $\text{Dividend withholding tax} = 0.10\,(1\,500\,000\ \text{PHP}) = 150\,000\ \text{PHP}$
>
> $\text{Net cash to owners} = 1\,500\,000 - 150\,000 = 1\,350\,000\ \text{PHP}$
>
> $\text{Effective combined tax rate} = \dfrac{500\,000 + 150\,000}{2\,000\,000} = \dfrac{650\,000}{2\,000\,000} = 32.5\%$
>
> (Note: the effective rate is $1 - (1 - 0.25)(1 - 0.10) = 1 - 0.675 = 32.5\%$, not $25\% + 10\% = 35\%$, because the 10 % applies only to the remaining 75 %.)
>
> **(b) General Professional Partnership 60 / 40 split**
>
> $\text{Partner A share} = 0.60\,(2\,000\,000\ \text{PHP}) = 1\,200\,000\ \text{PHP}$
>
> $\text{Partner B share} = 0.40\,(2\,000\,000\ \text{PHP}) = 800\,000\ \text{PHP}$
>
> > [!success] Answer
> > (a) **Corporate tax P500,000, dividend tax P150,000, net cash to owners P1,350,000, combined effective tax rate 32.5 %.** (b) **Pre-personal-tax shares: Partner A P1,200,000, Partner B P800,000.**

## 7. Self-checks

> [!question]- 1. Why does a rise in the price of a good cause a movement along the demand curve rather than a shift of the demand curve?
> > [!success]- Answer
> > The demand curve already plots the relationship between the good's own price and quantity demanded holding all other factors constant. Changing the good's own price moves to a different point on that same curve (change in quantity demanded). A shift of the curve occurs only when a non-price determinant (income, tastes, related-good prices, expectations, or number of buyers) changes.

> [!question]- 2. A regulator sets a price ceiling of P85/unit in a market whose equilibrium price is P70/unit. How large is the resulting shortage?
> > [!success]- Answer
> > Zero. A price ceiling is a legal maximum, so setting it above the market equilibrium ($85 > 70$) is non-binding. The market clears at P70/unit with no shortage.

> [!question]- 3. A shop raises its calibration service fee by 8 % and sees total monthly revenue rise by 3 %. Is demand elastic or inelastic in this price range?
> > [!success]- Answer
> > Inelastic ($|E_d| < 1$). By the total revenue test, price and total revenue move in the same direction only when the percentage drop in quantity demanded is smaller than the percentage rise in price.

> [!question]- 4. A competitive fabrication plant operates at $MR = MC$ and sells parts at P140/unit. At that output, $ATC = 175$ PHP/unit and $AVC = 125$ PHP/unit. Should the manager shut down immediately in the short run?
> > [!success]- Answer
> > No. Because $P = 140 > AVC = 125$, every unit sold covers its variable cost and contributes P15 toward fixed cost, so the operating loss is smaller than the shutdown loss ($-FC$). The plant should continue operating in the short run and exit only in the long run if $P$ remains below $ATC_{\min}$.

> [!question]- 5. Name the market structure for each case: (a) one buyer and many sellers, (b) two buyers and many sellers, (c) few sellers and few buyers, (d) one seller and one buyer.
> > [!success]- Answer
> > (a) **Monopsony**, (b) **Duopsony**, (c) **Bilateral oligopoly**, (d) **Bilateral monopoly**. Remember `-poly` = sellers, `-psony` = buyers.

> [!question]- 6. A linear demand curve is $P = 160 - 2Q$ and a monopolist has constant $MC = 40$. Why is the monopoly price not P40, and what is the profit-maximizing price?
> > [!success]- Answer
> > A monopolist sets $MR = MC$, not $P = MC$. Here $MR = 160 - 4Q = 40 \Rightarrow Q_m = 30$. Reading off the demand curve gives $P_m = 160 - 2(30) =$ **P100/unit**, well above $MC =$ P40.

> [!question]- 7. How did Republic Act No. 11232 (2019) change the minimum number of incorporators and corporate lifespan in the Philippines compared with the old Corporation Code (BP 68)?
> > [!success]- Answer
> > RA 11232 removed the old 5-incorporator minimum (allowing 1 incorporator for a One Person Corporation or 2 to 15 for a regular corporation) and replaced the old 50-year maximum term with **perpetual existence** by default.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Equilibrium, shifts, ceilings/floors, and excise tax wedge
- **Spot it:** Linear $Q_d$ and $Q_s$ equations, a price limit ($P_c$ or $P_f$), or a per-unit tax $t$.
- **3-Minute Steps:**
  1. Set $Q_d(P) = Q_s(P)$ to solve for $(P^*, Q^*)$.
  2. For a ceiling $P_c < P^*$, compute $\text{shortage} = Q_d(P_c) - Q_s(P_c)$. For a floor $P_f > P^*$, compute $\text{surplus} = Q_s(P_f) - Q_d(P_f)$.
  3. For a per-unit tax $t$, substitute $P_b = P_s + t$ into $Q_d(P_b) = Q_s(P_s)$, solve for $P_s$, then $P_b = P_s + t$, $Q_t$, $R_{\text{tax}} = t Q_t$, and $\text{DWL} = \frac{1}{2} t (Q^* - Q_t)$.
- **Traps & conventions:** Never report a shortage if $P_c \ge P^*$ (non-binding). Buyer burden is $P_b - P^*$; seller burden is $P^* - P_s$; their sum must equal $t$.
- **Sanity check:** A leftward supply shift always raises $P^*$ and lowers $Q^*$. A tax always makes $P_b > P^* > P_s$ and $Q_t < Q^*$.

### Pattern 2: Elasticity and the Total Revenue test
- **Spot it:** Two $(P, Q)$ pairs, a demand curve at one price, or percentage changes in income or a second good's price.
- **3-Minute Steps:**
  1. Two discrete points: use midpoint $E_d = \frac{(Q_2 - Q_1)/[(Q_1 + Q_2)/2]}{(P_2 - P_1)/[(P_1 + P_2)/2]}$.
  2. Single point on $Q(P)$: compute $E_d = (dQ/dP)(P/Q)$.
  3. Max revenue on linear $P = a - bQ$: jump straight to the midpoint $P = a/2$, $Q = a/(2b)$, $TR_{\max} = a^2/(4b)$.
- **Traps & conventions:** Keep the sign for $E_I$ (positive normal, negative inferior) and $E_{xy}$ (positive substitute, negative complement), whereas $|E_d|$ classifies own-price elasticity.
- **Sanity check:** If cutting price raises $TR$, $|E_d|$ must exceed 1.

### Pattern 3: Short-run costs, manufacturing build-up, and $MR = MC$
- **Spot it:** Polynomial $TC(Q) = a + bQ + cQ^2$, or a list of factory/admin/selling expenses.
- **3-Minute Steps:**
  1. Differentiate $TC$ to get $MC = b + 2cQ$ (fixed cost $a$ drops out).
  2. Minimum $ATC$: set $MC = ATC$ (or $Q_{\min ATC} = \sqrt{a/c}$ for $TC = a + bQ + cQ^2$).
  3. Profit max: set $MR = MC$ ($P = MC$ for competitive firm; $a_d - 2b_d Q = MC$ for linear monopoly).
  4. Manufacturing build-up: Prime = DM + DL; Factory = Prime + FOH; Manufacturing = Factory + R&D + Admin; Total = Manufacturing + Selling.
- **Traps & conventions:** Supervision and plant insurance are factory overhead (not direct labor or variable material). Never include selling expenses inside manufacturing cost.
- **Sanity check:** At $Q_{\min ATC}$, verify $MC = ATC$.

### Pattern 4: Market structure recognition and monopoly DWL
- **Spot it:** Definitions naming seller/buyer counts, or linear demand $P = a - bQ$ with constant $MC$.
- **3-Minute Steps:**
  1. Decode prefix (`mono` 1, `duo` 2, `oligo` few, `bilateral` both sides) and suffix (`poly` sellers, `psony` buyers).
  2. For linear monopoly with constant $MC$, write $MR = a - 2bQ$, solve $a - 2bQ_m = MC$, plug $Q_m$ into $P = a - bQ_m$, and compute $\pi_m = (P_m - MC)Q_m$ and $\text{DWL} = \frac{1}{2}(P_m - MC)(Q_c - Q_m)$.
- **Traps & conventions:** Never read monopoly price off the $MR$ curve; always substitute $Q_m$ back into the demand curve.
- **Sanity check:** With linear demand and constant $MC$, monopoly output is always **exactly half** of competitive output ($Q_m = Q_c / 2$).

### Pattern 5: Business organization recognition and Philippine statutes
- **Spot it:** Questions on liability, dissolution, double taxation, highest corporate officer, or minimum incorporators.
- **3-Minute Steps:**
  1. Map keywords: unlimited personal liability + 1 owner = sole proprietorship; 2+ co-owners + dissolves on exit = partnership; distinct legal entity + limited liability + double taxation = corporation; mutual benefit + 1-member-1-vote = cooperative; temporary multi-firm project group = consortium.
  2. For double taxation arithmetic: $\text{Effective rate} = 1 - (1 - t_c)(1 - t_d)$.
- **Traps & conventions:** Flag RA 11232 (1 OPC / 2 to 15 incorporators, perpetual life) vs. legacy BP 68 (5 incorporators, 50 years). On multiple-choice questions whose options are `{3, 5, 7, 10}`, the question was drafted under BP 68 (key: 5); when updated options appear, RA 11232 governs.
- **Sanity check:** Combined corporate + dividend tax rate is always strictly less than $t_c + t_d$.

## Appendix A. Formula sheet

### Consumer utility and surplus
| Quantity | Formula | Symbols and units |
|---|---|---|
| Marginal utility | $MU = \dfrac{\Delta TU}{\Delta Q}$ | $TU$: total utility (utils), $Q$: quantity (units) |
| Consumer surplus (linear) | $CS = \dfrac{1}{2}(P_{\max} - P)Q$ | $P_{\max}$: demand vertical intercept (PHP/unit), $P$: price (PHP/unit) |

### Market equilibrium, taxes, and elasticity
| Quantity | Formula | Symbols and units |
|---|---|---|
| Market equilibrium | $Q_d(P^*) = Q_s(P^*)$ | $P^*$: equilibrium price (PHP/unit), $Q^*$: quantity (units) |
| Excise tax wedge | $P_b - P_s = t$ | $P_b$: buyer price, $P_s$: seller price, $t$: unit tax (PHP/unit) |
| Tax revenue and DWL | $R_{\text{tax}} = t Q_t$, $\quad \text{DWL} = \dfrac{1}{2} t (Q^* - Q_t)$ | $Q_t$: post-tax quantity (units); $R_{\text{tax}}$, DWL in PHP |
| Point price elasticity | $E_d = \dfrac{dQ}{dP}\cdot\dfrac{P}{Q}$ | Dimensionless ($E_d < 0$ for normal demand) |
| Midpoint (arc) elasticity | $E_d = \dfrac{(Q_2 - Q_1)/[(Q_1 + Q_2)/2]}{(P_2 - P_1)/[(P_1 + P_2)/2]}$ | Dimensionless |
| Income elasticity | $E_I = \dfrac{\%\Delta Q_d}{\%\Delta I}$ | $I$: buyer income (PHP) |
| Cross-price elasticity | $E_{xy} = \dfrac{\%\Delta Q_x}{\%\Delta P_y}$ | $>0$ substitutes, $<0$ complements |
| Supply elasticity | $E_s = \dfrac{dQ_s}{dP}\cdot\dfrac{P}{Q_s}$ | Dimensionless ($E_s \ge 0$) |

### Production, costs, and profit maximization
| Quantity | Formula | Symbols and units |
|---|---|---|
| Average and marginal product | $AP = \dfrac{TP}{L}$, $\quad MP = \dfrac{\Delta TP}{\Delta L}$ | $TP$: total output (units), $L$: labor input (workers) |
| Short-run cost identities | $TC = FC + VC$, $\quad ATC = AFC + AVC = \dfrac{TC}{Q}$ | $FC, VC, TC$ in PHP; $AFC, AVC, ATC$ in PHP/unit |
| Marginal cost | $MC = \dfrac{d(TC)}{dQ} = \dfrac{d(VC)}{dQ}$ | PHP/unit (cuts $AVC$ and $ATC$ at their minima) |
| Quadratic cost min $ATC$ | $Q_{\min ATC} = \sqrt{\dfrac{a}{c}}$ for $TC = a + bQ + cQ^2$ | $a = FC$ (PHP), $c$ (PHP/unit$^2$) |
| Profit maximization | $MR = MC$ (with $d(MR)/dQ < d(MC)/dQ$) | $MR = d(TR)/dQ$ (PHP/unit) |
| Linear monopoly $MR$ | $P = a - bQ \implies MR = a - 2bQ$ | $a$ (PHP/unit), $b$ (PHP/unit$^2$) |
| Monopoly DWL (constant $MC$) | $\text{DWL} = \dfrac{1}{2}(P_m - MC)(Q_c - Q_m)$ | PHP |
| Manufacturing cost build-up | $\text{Total} = (\text{DM} + \text{DL}) + \text{FOH} + (\text{R\&D} + \text{Admin}) + \text{Selling}$ | PHP |
| Combined corporate + dividend tax | $t_{\text{eff}} = 1 - (1 - t_c)(1 - t_d)$ | $t_c$: corporate rate, $t_d$: dividend tax rate (decimal) |

## Appendix B. Board traps

1. **Utility vs. necessity typo in circulated reviewers:** Utility is the capacity of a commodity to satisfy a human want. Some circulated MESL compilations misprint the answer key as "Necessity"; always select **Utility**[^utility-typo].
2. **Shift vs. movement along demand:** A change in the good's *own price* never shifts the demand curve; it only changes quantity demanded along the existing curve.
3. **Non-binding price controls:** A price ceiling above $P^*$ or a price floor below $P^*$ does nothing. Always compare the controlled price against $P^*$ before computing a shortage or surplus.
4. **Slope vs. elasticity:** A straight-line demand curve has a constant slope yet varying elasticity (elastic at high prices, unit elastic at the midpoint, inelastic at low prices).
5. **Revenue test direction:** Raising price increases total revenue only when demand is **inelastic** ($|E_d| < 1$). Raising price on an elastic good lowers total revenue.
6. **Sign of cross-price and income elasticity:** Never take the absolute value of $E_I$ or $E_{xy}$ before classifying; the sign itself separates normal from inferior goods and substitutes from complements.
7. **Marginal cost ignores fixed cost:** Doubling rent or fixed depreciation shifts $AFC$ and $ATC$ upward, yet leaves $MC$ and the short-run profit-maximizing output $Q^*$ completely unchanged.
8. **Shutdown vs. exit:** A firm with $AVC < P < ATC$ is losing money, yet shutting down loses *more* money ($-FC$) in the short run. Shutdown requires $P < AVC_{\min}$.
9. **Supervision and insurance in cost classification:** Plant supervision is indirect labor (factory overhead), not direct labor; property insurance is a fixed cost, not a variable or marketing expense *(MESL_ECON ELEMENTS.pdf pp. 7-8)*.
10. **`-poly` vs. `-psony` reversal:** Monopsony (one buyer) and duopsony (two buyers) are buyer-side structures; monopoly and duopoly are seller-side structures.
11. **Reading monopoly price off the $MR$ curve:** Setting $MR = MC$ finds $Q_m$, not $P_m$. Always plug $Q_m$ back into the market demand curve $P(Q_m)$.
12. **RA 11232 (2019) vs. BP 68 (1980) corporate rules:** Under current Philippine law (RA 11232), a corporation has perpetual existence by default and can be formed by 1 person (OPC) or 2 to 15 incorporators, whereas legacy BP 68 board questions state 50 years and a minimum of 5 incorporators[^ra11232-incorp].
13. **Double taxation effective rate:** A 25 % corporate tax plus a 10 % dividend tax produces a **32.5 %** combined effective tax rate, not 35 %, because the dividend tax applies only to after-tax profit.

## Appendix C. Source index

### Text and statutory sources

| Source | Pages / sections used | Mapped to pack section |
|---|---|---|
| `MESL_ECON ELEMENTS.pdf` | pp. 3-5, 18, 21, 23-25, 27 (commodity, utility, forced saving, Engel's law, demand/supply, diminishing returns, value definitions) | Sections 1, 2, 4, Appendix B |
| `MESL_ECON ELEMENTS.pdf` | pp. 6-8 (sunk, opportunity, incremental, semi-variable, prime, factory, manufacturing, total cost) | Section 4, Worked Example 7, Appendix B |
| `MESL_ECON ELEMENTS.pdf` | pp. 19-20, 23, 25 (perfect competition, monopoly, oligopoly, monopsony, duopsony, bilateral monopoly/oligopoly, contestable market, consortium) | Section 5, Appendix B |
| `MESL_ECON ELEMENTS.pdf` | pp. 11, 22-23, 31-32 (sole proprietorship, partnership, corporation, cooperative, double taxation, Chairman of the Board, authorized capital) | Section 6, Appendix B |
| `MESL_ECON ELEMENTS.pdf` | pp. 1-2, 9-10, 12-17, 26, 28-30, 33 (bonds, financial ratios, annuities, time value of money) | Not used here (covered in [[Time Value of Money, Interest and Cash Flow Equivalence]] and [[Financial Accounting and Capital Financing]]) |
| Mankiw, *Principles of Microeconomics* | Ch. 4-8, 13-17, 21 (supply/demand, elasticity, price controls, tax incidence, utility, cost curves, competition, monopoly, oligopoly) | Sections 1 to 5 (chapter-level reference) |
| Sullivan, Wicks & Koelling, *Engineering Economy*; Blank & Tarquin, *Engineering Economy*; Sta. Maria, *Engineering Economy* | Introductory chapters (goods, costs, market environment, business organizations) | Sections 1, 2, 4, 5, 6 (chapter-level reference) |
| Republic Act No. 11232 (Revised Corporation Code of the Philippines, 2019) | Sections 2, 10, 11, 116 | Section 6, Self-check 7, Appendix B |
| Civil Code of the Philippines (RA 386) | Art. 1767 (Partnership) | Section 6 |
| Republic Act No. 9520 (Philippine Cooperative Code of 2008) | Art. 3 (Cooperative definition and principles) | Section 6 |

### Figure list

| File | Section | Data basis / specification |
|---|---|---|
| `em-micro-01-utility-curves.webp` | Section 1.2 | Two-panel plot of discrete Total Utility ($TU$) and Marginal Utility ($MU$) from Worked Example 1, showing peak $TU = 120$ at $Q = 5$ and negative $MU = -2$ at $Q = 6$ |
| `em-micro-02-equilibrium-shifts-controls.webp` | Section 2.2 | Two-panel plot: (a) supply shift from $Q_{s1}$ to $Q_{s2}$ with binding price ceiling $P_c = 55$ and 180-unit shortage (Worked Example 2); (b) $t = 25$ excise tax wedge with buyer/seller burden and P375 deadweight loss (Worked Example 3) |
| `em-micro-03-elasticity-revenue.webp` | Section 3.1 | Stacked linear demand curve ($P = 200 - 0.25Q$) showing elastic, unit-elastic, and inelastic zones above parabolic Total Revenue peaking at $Q = 400$, $TR_{\max} =$ P40,000 (Worked Example 5) |
| `em-micro-04-cost-curves-mr-mc.webp` | Section 4.3 | Short-run unit cost curves ($ATC$, $AVC$, $AFC$, $MC$) for $TC = 45\,000 + 100Q + 0.5Q^2$ showing $MC$ cutting $ATC_{\min}$ at $(300, 400)$, profit max at $(400, 500)$, and P35,000 profit rectangle (Worked Example 6) |
| `em-micro-05-pc-vs-monopoly.webp` | Section 5.2 | Competitive equilibrium $(320, 40)$ vs. monopoly outcome $(160, 120)$ for $P = 200 - 0.5Q$ and $MC = 40$, shading P12,800 monopoly profit and P6,400 deadweight loss (Worked Example 8) |
| `em-micro-06-business-org-comparison.webp` | Section 6.2 | Side-by-side schematic of the three-tier corporate governance chain (Stockholders, Board of Directors, Officers) and key attributes of the four Philippine business forms |

[^utility-typo]: `MESL_ECON ELEMENTS.pdf` (pp. 4 and 22) prints the question "Defined as the capacity of a commodity to satisfy human want" with answer key "B. Necessity." That printed key is a clerical error; the correct economic definition is **Utility**.
[^ra11232-incorp]: `MESL_ECON ELEMENTS.pdf` (p. 31) keys the minimum number of incorporators as "5" based on the repealed Corporation Code of the Philippines (Batas Pambansa Blg. 68, 1980). Republic Act No. 11232 (Revised Corporation Code of 2019, Sec. 10 and Sec. 116) removed the 5-person minimum, permitting a One Person Corporation (1 incorporator) or a regular corporation with 2 to 15 incorporators.
[^partnership-dissolve]: `MESL_ECON ELEMENTS.pdf` (p. 32) prints the question "Which is TRUE about partnership?" with option B ("It will be dissolved if one of the partners ceases to be connected with the partnership") and misprints the answer key as "D. Its capitalization must be equal for each partner." Partners may contribute unequal capital; option B is the legally correct statement under the Civil Code.
