---
type: reading-pack
area: Power Plant Engineering
topic: Chimney and Draft
subtopic:
  - Natural draft
  - Chimney height
  - Draft losses
source: Power Plant Engineering, Part 16 (Chimney)
days: 1
status: reviewing
board-subject: PIPE
---

# Chimney and Natural Draft: A One-Night Reading Pack

> [!info] What this pack is
> A single-sitting treatment of **Chapter 16, Chimney**, from the *Industrial Plant Engineering Reviewer* (Capote and Mandawe), pages 595 to 596. Every definition, formula, and symbol on those pages is reproduced with its page citation, arranged in the order a sizing calculation actually runs: densities, then draft, then velocity, then volume flow, then diameter. The chapter pages supplied carry theory only and no solved problems, so the worked examples here are board-format items built on the chapter's own relations, each labeled with the formulas it exercises.

**Source:** *Industrial Plant Engineering Reviewer*, Capote and Mandawe, Chapter 16, pp. 595 to 596 (2 pages).

**Assumed prerequisites.** The ideal-gas equation of state; air-fuel ratio from combustion stoichiometry; manometry and the equivalence of a pressure and a fluid column; Torricelli's result $V = \sqrt{2gh}$.

**How to use the night.** Sections 1 through 6 are one continuous calculation chain, so read them in order and do not skip the units discussion in section 3, which is where this chapter is usually lost. Example 1 runs the whole chain end to end; Examples 2 through 4 perturb it. Appendix A is the last read before sleep, Appendix B the morning re-read.

---

## The night's map

| Section | What it builds | Source pages |
|---|---|---|
| 1 | Chimney and stack; the two functions | 595 |
| 2 | Densities of air and flue gas | 595 |
| 3 | Draft head, and the units that make it mean millimetres of water | 596 |
| 4 | Volume flow rate of flue gas | 596 |
| 5 | Theoretical and actual gas velocity | 596 |
| 6 | Chimney diameter, and the tapering rule | 596 |
| 7 | Where natural draft stops and a fan starts (context beyond the chapter) | none |

---

# Night 1: Buoyancy as a pump

> [!abstract] What this night is for
> A chimney has no moving parts and no power input, yet it moves several kilograms of gas per second. The competence being built here is the ability to trace where that driving pressure comes from, express it in the unit the board expects, and carry it through to a diameter. The physics is one line: a hot column of gas inside weighs less than an equally tall column of cold air outside, and the weight difference is the driving pressure. Everything in the chapter is bookkeeping around that line.

---

## 1. Chimney, stack, and the two functions

> [!quote] Page 595
> **Chimney** a gas passage normally made of bricks and concrete used to expel gases to the atmosphere.
>
> **Stack** is the name given to a steel chimney.
>
> **Functions of chimney:**
> 1. To dispose the exhaust gases at suitable height so that no pollution will occur in the vicinity.
> 2. To produce the necessary draft required for the flow of the gases.

> [!info] The chapter's figure, page 595, in words
> A furnace at ground level receives two streams, fuel $m_f$ and air $m_a$, drawn in as arrows on the left. Products leave the furnace through a horizontal breeching at the top right, turn upward into a vertical chimney of height $H$ measured from the base to the top, and leave as flue at the top, where the exit diameter is marked $D$. The height $H$ is measured over the full vertical run of the gas column, and it is that height, not the furnace height, that appears in every draft equation.

> [!note] Teaching note
> The two functions pull the design in the same direction but for unrelated reasons. Draft requires height because the buoyancy pressure is proportional to $H$. Dispersion requires height because plume rise and dilution improve with stack elevation, and because emission regulations set minimum heights independently of any thermodynamic argument. In a modern plant with induced-draft fans the second function is usually the binding one: the stack is tall because the air-quality rule says so, and whatever draft it happens to produce is a bonus the fan does not have to supply.

> [!info] Jargon decode
> **Draft** is the pressure difference that drives gas through the furnace, the passes, and the chimney. **Natural draft** is draft produced by the chimney alone, which is the subject of this chapter. **Mechanical draft**, forced or induced or balanced, is draft produced by fans. Draft is conventionally reported in **millimetres of water** in SI practice and in **inches of water** in English practice, because the pressures involved are far too small to state in kPa comfortably.

---

## 2. Densities of air and flue gas

> [!quote] Page 595, Formulas of Chimney, items 1 and 2
> **Density of Air, $\rho_a$**
> $$\rho_a = \frac{P}{R_a T_a}$$
> where $P$ = barometric pressure, $R_a$ = gas constant of air, $T_a$ = absolute temperature of air.
>
> **Density of Flue Gas, $\rho_g$**
> $$\rho_g = \frac{P}{R_g T_g}$$
> where (page 595 prints $R_a$ here) = gas constant of flue gas.

Both densities use the **same** $P$, the barometric pressure, because the gas inside the chimney is within a few hundred pascals of atmospheric over the whole height; the draft itself is the only difference and it is negligible against 101 kPa. The densities differ almost entirely through temperature.

> [!warning] Source discrepancy
> The where-list under the flue-gas density on page 595 reads "$R_a$ = gas constant of flue gas", while the formula above it correctly uses $R_g$. This is a misprint in the symbol list, not a second definition of $R_a$. Read the formula, not the list: $\rho_g = P/(R_g T_g)$ with $R_g$ the flue-gas constant.

> [!note] Teaching note on $R_g$
> Flue gas from a hydrocarbon burned with normal excess air is mostly nitrogen, with carbon dioxide and water vapour making up the rest, and its gas constant lands close to that of air. Board problems either state $R_g$ or expect the air value. **When $R_g$ is not given, take $R_g = R_a = 0.287 \ \text{kJ/kg}\cdot\text{K}$ and say so.** That is a working convention, not a physical result: a genuine flue-gas analysis gives $R_g$ between roughly $0.27$ and $0.29 \ \text{kJ/kg}\cdot\text{K}$ depending on the carbon dioxide and moisture fractions.

---

## 3. Draft head

> [!quote] Page 596, item 3
> **Draft Head, $h_w$**
> $$h_w = (\rho_a - \rho_g)H$$
> where $H$ = height of the chimney.

### Where the formula comes from

Take two columns of height $H$, one of outside air and one of flue gas inside the chimney, both open to the same atmosphere at the top. The pressure at the base of each column is the atmospheric pressure at the top plus the weight of the column per unit area. The difference in base pressures is

$\Delta p = \rho_a g H - \rho_g g H = (\rho_a - \rho_g) g H$ in pascals

and that difference, acting at the chimney base, is what pushes gas up the stack. The chapter's $h_w$ drops the $g$, which is not a mistake but a choice of unit, and understanding that choice is the whole difficulty of this chapter.

### The unit that makes it work

With $\rho$ in $\text{kg/m}^3$ and $H$ in $\text{m}$, the product $(\rho_a - \rho_g)H$ carries units of $\text{kg/m}^2$. That is a mass per unit area, which is the **weight of a water column expressed in the old metric gravitational system**:

$1 \ \text{mm of water} = 1 \ \text{kg/m}^2 = 9.81 \ \text{Pa}$

> [!success] The conversion that governs this chapter
> $h_w$ computed as $(\rho_a - \rho_g)H$ in $\text{kg/m}^2$ is **numerically equal to the draft in millimetres of water**. To get pascals, multiply by $9.81$. To get metres of water, divide by $1000$.

> [!warning] Trap
> Because $h_w$ already reads as millimetres of water, converting it again "from kg/m² to mm of water" by some factor is a double conversion, and it is the single most common failure on this chapter. The number that comes out of $(\rho_a - \rho_g)H$ is the answer in millimetres of water as it stands.

### Draft expressed as a column of gas

The velocity equation in section 5 needs the draft as a height of the gas that is actually moving, not as a height of water. That conversion is a division by the gas density:

$h_g = \dfrac{h_w}{\rho_g} = \dfrac{(\rho_a - \rho_g)H}{\rho_g} = H\left(\dfrac{\rho_a}{\rho_g} - 1\right)$ in metres of gas

This identity is worth writing out once by hand. It shows that the draft in gas column depends only on the **density ratio** and the height, and the density ratio, for gases at the same pressure, is just the inverse temperature ratio $T_g/T_a$.

---

## 4. Volume flow rate of flue gas

> [!quote] Page 596, item 4
> **Volume Flow Rate of Flue Gas, $Q_g$**
> $$Q_g = \frac{m_g R_g T_g}{P}$$
> where $m_g$ = mass of flue gas.

This is the ideal-gas equation rearranged, equivalently $Q_g = m_g/\rho_g$. Two points decide whether it is used correctly.

**$T_g$ must be the temperature at the section being sized**, which for a diameter calculation is the chimney exit. Gas cools as it rises, and a rigorous treatment uses the exit temperature; board problems normally give a single flue-gas temperature and intend it to be used throughout.

**$m_g$ is the total mass of products, not the fuel mass.** From a mass balance on the furnace,

$m_g = m_a + m_f = m_f\left(\dfrac{m_a}{m_f} + 1\right) = m_f(\text{A/F} + 1)$

with A/F the actual air-fuel ratio by mass, theoretical air multiplied by one plus the excess-air fraction. Ash and unburned residue are neglected at this level.

> [!warning] Trap
> A problem that gives "coal burned, 900 kg/h" and "air-fuel ratio 16" is giving $m_f$ and A/F, and $m_g = 900(17) = 15{,}300 \ \text{kg/h}$. Using 900 in $Q_g$, or using $m_a = 14{,}400$ alone, are the two standard wrong paths.

---

## 5. Theoretical and actual velocity

> [!quote] Page 596, items 5 and 6
> **Theoretical Velocity of flue gas, $V_t$**
> $$V_t = \sqrt{2g\left(\frac{h_w}{\rho_g}\right)}$$
> **Actual Velocity of the Flue Gas, $V_a$**
> $V_a$ = 30 to 50 % of the theoretical velocity
> $$V_a = (0.30 \ \text{to} \ 0.50)\,V_t$$

The theoretical velocity is Torricelli's result applied to the gas column derived in section 3: $V_t = \sqrt{2g\,h_g}$ with $h_g = h_w/\rho_g$ in metres of gas. It is the velocity the gas would reach if the entire buoyancy head went into kinetic energy with no losses anywhere.

> [!note] Teaching note on the 30 to 50 percent
> This is an **empirical allowance, not an efficiency derived from anything**. The real gas path loses head to friction in the furnace, the tube banks, the economizer and air heater if fitted, the breeching, the bends, and the chimney wall itself, and it must still retain exit kinetic energy at the top. What survives as velocity head is a minority of the theoretical value, and long experience puts the fraction between 0.3 and 0.5. Because $V \propto \sqrt{h}$, a velocity fraction of 0.4 corresponds to only $0.4^2 = 16$ percent of the draft head appearing as chimney-exit velocity head, the other 84 percent having gone to overcoming resistance. A board problem will state the fraction; if it does not, say which value was assumed.

> [!warning] Trap
> $h_w/\rho_g$ inside the radical is a **gas column in metres**, not a water column. Feeding a water-column height into $\sqrt{2gh}$ gives a velocity too small by a factor of roughly $\sqrt{\rho_g/\rho_w} \approx 0.025$, and feeding millimetres instead of the $\text{kg/m}^2$ value compounds it.

---

## 6. Chimney diameter

> [!quote] Page 596, item 7
> **Chimney Diameter, $D$**
> from $Q_g = \text{Area} \times V_a$:
> $$Q_g = \left(\frac{\pi D^2}{4}\right)V_a \qquad D = \sqrt{\frac{4Q_g}{\pi V_a}}$$
> *For tapering chimney, use the smallest diameter at the top.*

The sizing uses the **actual** velocity, never the theoretical one, since the actual velocity is what the gas really has and continuity must be satisfied with real values.

> [!note] Teaching note on the tapering rule
> Chimneys are commonly built with a taper for structural reasons, wide at the base for stability and narrow at the top. The narrowest section is the controlling one: it is where the velocity is highest and where the passage will choke first if undersized. Sizing on the top diameter guarantees every lower section has at least that much flow area. A question that gives base and top diameters and asks for velocity or capacity wants the **top** figure.

> [!example] Example 1: the complete chain, draft to diameter
> A boiler burns $900 \ \text{kg/h}$ of coal with an actual air-fuel ratio of $16 \ \text{kg air per kg fuel}$. Flue gas leaves at $300\ ^\circ\text{C}$; ambient air is at $32\ ^\circ\text{C}$; barometric pressure is $101.325 \ \text{kPa}$. The chimney is $30 \ \text{m}$ high, and the actual gas velocity is $40\%$ of theoretical. Take $R_a = R_g = 0.287 \ \text{kJ/kg}\cdot\text{K}$. Find the theoretical draft in millimetres of water, the theoretical and actual velocities, the volume flow of gas, and the required chimney diameter.
>
> **Given**
> $m_f = 900 \ \text{kg/h}$, $\text{A/F} = 16$
> $T_g = 300 + 273.15 = 573.15 \ \text{K}$
> $T_a = 32 + 273.15 = 305.15 \ \text{K}$
> $P = 101.325 \ \text{kPa}$, $H = 30 \ \text{m}$, $V_a = 0.40\,V_t$
>
> **Density of air**
> $\rho_a = \dfrac{P}{R_a T_a}$
> $\rho_a = \dfrac{101.325 \ \text{kPa}}{(0.287 \ \text{kJ/kg}\cdot\text{K})(305.15 \ \text{K})} = \dfrac{101.325}{87.578} = 1.1570 \ \text{kg/m}^3$
>
> **Density of flue gas**
> $\rho_g = \dfrac{P}{R_g T_g}$
> $\rho_g = \dfrac{101.325 \ \text{kPa}}{(0.287 \ \text{kJ/kg}\cdot\text{K})(573.15 \ \text{K})} = \dfrac{101.325}{164.494} = 0.6160 \ \text{kg/m}^3$
>
> **Draft head**
> $h_w = (\rho_a - \rho_g)H$
> $h_w = (1.1570 - 0.6160 \ \text{kg/m}^3)(30 \ \text{m}) = (0.5410 \ \text{kg/m}^3)(30 \ \text{m}) = 16.23 \ \text{kg/m}^2$
> $h_w = 16.23 \ \text{mm of water}$
>
> **Draft as a gas column**
> $h_g = \dfrac{h_w}{\rho_g} = \dfrac{16.23 \ \text{kg/m}^2}{0.6160 \ \text{kg/m}^3} = 26.35 \ \text{m of gas}$
>
> **Theoretical velocity**
> $V_t = \sqrt{2g\left(\dfrac{h_w}{\rho_g}\right)}$
> $V_t = \sqrt{2(9.81 \ \text{m/s}^2)(26.35 \ \text{m})} = \sqrt{516.9 \ \text{m}^2/\text{s}^2} = 22.74 \ \text{m/s}$
>
> **Actual velocity**
> $V_a = 0.40\,V_t = 0.40(22.74 \ \text{m/s}) = 9.09 \ \text{m/s}$
>
> **Mass of flue gas**
> $m_g = m_f(\text{A/F} + 1)$
> $m_g = (900 \ \text{kg/h})(16 + 1) = 15{,}300 \ \text{kg/h} = 4.25 \ \text{kg/s}$
>
> **Volume flow rate of flue gas**
> $Q_g = \dfrac{m_g R_g T_g}{P}$
> $Q_g = \dfrac{(4.25 \ \text{kg/s})(0.287 \ \text{kJ/kg}\cdot\text{K})(573.15 \ \text{K})}{101.325 \ \text{kPa}} = \dfrac{699.1}{101.325} = 6.90 \ \text{m}^3/\text{s}$
>
> **Chimney diameter**
> $D = \sqrt{\dfrac{4Q_g}{\pi V_a}}$
> $D = \sqrt{\dfrac{4(6.90 \ \text{m}^3/\text{s})}{\pi (9.09 \ \text{m/s})}} = \sqrt{\dfrac{27.60}{28.56} \ \text{m}^2} = \sqrt{0.9663 \ \text{m}^2} = 0.983 \ \text{m}$
>
> > [!success] Results
> > $h_w = 16.23 \ \text{mm of water}$ ($159.2 \ \text{Pa}$), $V_t = 22.74 \ \text{m/s}$, $V_a = 9.09 \ \text{m/s}$, $Q_g = 6.90 \ \text{m}^3/\text{s}$, $D = 0.983 \ \text{m}$
>
> > [!note] Check on the volume flow
> > $Q_g = m_g/\rho_g = 4.25/0.6160 = 6.90 \ \text{m}^3/\text{s}$, identical, since the two forms are the same equation. Use this as the standing check: if $m_g/\rho_g$ and $m_gR_gT_g/P$ disagree, a temperature or a pressure has been entered inconsistently.

> [!example] Example 2: what an economizer costs in draft
> The plant of Example 1 fits an economizer that drops the flue-gas temperature at the chimney base from $300\ ^\circ\text{C}$ to $200\ ^\circ\text{C}$. Everything else is unchanged. Find the new draft and the percentage lost.
>
> **Given**
> $T_g = 200 + 273.15 = 473.15 \ \text{K}$, $\rho_a = 1.1570 \ \text{kg/m}^3$, $H = 30 \ \text{m}$
>
> **New flue-gas density**
> $\rho_g = \dfrac{101.325 \ \text{kPa}}{(0.287 \ \text{kJ/kg}\cdot\text{K})(473.15 \ \text{K})} = \dfrac{101.325}{135.794} = 0.7462 \ \text{kg/m}^3$
>
> **New draft head**
> $h_w = (\rho_a - \rho_g)H$
> $h_w = (1.1570 - 0.7462 \ \text{kg/m}^3)(30 \ \text{m}) = (0.4108 \ \text{kg/m}^3)(30 \ \text{m}) = 12.32 \ \text{mm of water}$
>
> **Draft lost**
> $\dfrac{16.23 - 12.32}{16.23} = 0.241$
>
> > [!success] Result
> > $h_w = 12.32 \ \text{mm of water}$, a loss of $24.1\%$ of the natural draft
>
> > [!note] Teaching note
> > This is the standing tension in boiler design. Heat recovered by the economizer and the air preheater raises boiler efficiency, and every degree recovered is a degree not available to buoy the stack gas. Past a certain point the recovery equipment also adds its own gas-side resistance. Both effects push in the same direction, and the result is that any plant with serious heat recovery needs an induced-draft fan; natural draft alone cannot carry it.

> [!example] Example 3: height required for a specified draft
> A system requires a natural draft of $25 \ \text{mm}$ of water at the conditions of Example 1 ($\rho_a = 1.1570 \ \text{kg/m}^3$, $\rho_g = 0.6160 \ \text{kg/m}^3$). Find the chimney height.
>
> **Governing relation**
> $h_w = (\rho_a - \rho_g)H \ \Rightarrow \ H = \dfrac{h_w}{\rho_a - \rho_g}$
>
> **Substitution**
> $H = \dfrac{25 \ \text{kg/m}^2}{1.1570 - 0.6160 \ \text{kg/m}^3} = \dfrac{25}{0.5410} = 46.2 \ \text{m}$
>
> > [!success] Result
> > $H = 46.2 \ \text{m}$
>
> > [!note] Teaching note
> > Draft is strictly proportional to height at fixed temperatures, so the height needed for a given draft scales linearly and grows without limit as the required draft rises. Doubling the draft doubles the chimney. That linearity, set against the cost of masonry, is the economic reason mechanical draft displaced tall chimneys in large plants.

> [!example] Example 4: the induced-draft fan that makes up the shortfall
> The plant of Example 2 (gas at $200\ ^\circ\text{C}$, chimney supplying $12.32 \ \text{mm}$ of water) needs a total draft of $25 \ \text{mm}$ of water to move its gas. An induced-draft fan supplies the difference. Gas flow is $m_g = 4.25 \ \text{kg/s}$ at $200\ ^\circ\text{C}$ and the fan's mechanical efficiency is $60\%$. Find the fan's air power and brake power.
>
> **Deficit the fan must supply**
> $\Delta h_w = 25 \ \text{mm} - 12.32 \ \text{mm} = 12.68 \ \text{mm of water}$
> $\Delta p = (12.68 \ \text{mm})(9.81 \ \text{Pa/mm}) = 124.4 \ \text{Pa} = 0.1244 \ \text{kPa}$
>
> **Volume flow the fan handles**
> $Q_g = \dfrac{m_g R_g T_g}{P} = \dfrac{(4.25 \ \text{kg/s})(0.287 \ \text{kJ/kg}\cdot\text{K})(473.15 \ \text{K})}{101.325 \ \text{kPa}} = \dfrac{577.1}{101.325} = 5.696 \ \text{m}^3/\text{s}$
>
> **Air power**
> $P_{\text{air}} = Q_g\,\Delta p$
> $P_{\text{air}} = (5.696 \ \text{m}^3/\text{s})(0.1244 \ \text{kPa}) = 0.709 \ \text{kW}$
>
> **Brake power**
> $P_{\text{brake}} = \dfrac{P_{\text{air}}}{e_m} = \dfrac{0.709 \ \text{kW}}{0.60} = 1.18 \ \text{kW}$
>
> > [!success] Results
> > Fan must supply $12.68 \ \text{mm}$ of water; $P_{\text{air}} = 0.709 \ \text{kW}$, $P_{\text{brake}} = 1.18 \ \text{kW}$
>
> > [!note] Teaching note
> > This is the bridge between the two chapters. The fan is an **exhauster** by the Chapter 4 definition, since its resistance sits on the inlet side, and it handles hot gas, so its rating follows the third fan law: at $0.746 \ \text{kg/m}^3$ it moves the same cubic metres per second it would on cold air but develops proportionally less pressure and draws proportionally less power. A motor chosen on this hot-running figure will be overloaded on a cold start, which is why ID-fan motors are checked at ambient density.

---

## 7. Beyond the chapter pages

> [!info] Context, flagged as outside pages 595 to 596
> Two results appear in board problems on this topic but are not on the pages supplied, so treat them as standard textbook material rather than as this chapter's content.
>
> **Condition for maximum discharge.** Raising the flue-gas temperature increases the draft but lowers the gas density, and the mass flow through a given chimney passes through a maximum. The standard result is
> $$\frac{T_g}{T_a} = \frac{2(m+1)}{m}$$
> with $m$ the mass of air supplied per kilogram of fuel. For $m = 16$ this gives $T_g/T_a = 2.125$, a flue-gas temperature well above what any efficient boiler would permit, which is why the condition is of academic rather than operating interest.
>
> **Chimney efficiency.** The ratio of the velocity head actually developed at the chimney exit to the theoretical draft head. With an actual velocity of 30 to 50 percent of theoretical, that ratio is $0.09$ to $0.25$, and the figure is sometimes quoted to make the point that a chimney is a very poor pump compared with a fan drawing a fraction of a kilowatt.

---

## Self-checks

> [!question]- 1. Why does the draft fall on a hot day, and by how much roughly?
> > [!success]- Answer
> > Draft is $(\rho_a - \rho_g)H$, and a higher ambient temperature lowers $\rho_a$ while leaving $\rho_g$ essentially unchanged, so the difference shrinks. Taking Example 1 and raising ambient from $32\ ^\circ\text{C}$ to $40\ ^\circ\text{C}$: $\rho_a = 101.325/(0.287 \times 313.15) = 1.1274 \ \text{kg/m}^3$, so $h_w = (1.1274 - 0.6160)(30) = 15.34 \ \text{mm}$ against $16.23 \ \text{mm}$, a loss of about 5 percent. A natural-draft plant genuinely loses capacity in hot weather.

> [!question]- 2. A student computes $h_w = 16.23 \ \text{kg/m}^2$ and then "converts to millimetres of water" by multiplying by $9.81$, reporting $159.2 \ \text{mm}$. What is wrong?
> > [!success]- Answer
> > Multiplying by $9.81$ converts $\text{kg/m}^2$ to **pascals**, not to millimetres of water. Since $1 \ \text{mm of water} = 1 \ \text{kg/m}^2$, the draft is $16.23 \ \text{mm of water}$, equivalently $159.2 \ \text{Pa}$. The student has the right number with the wrong label attached.

> [!question]- 3. Why is the actual velocity taken as only 30 to 50 percent of theoretical, and what does that imply about the fraction of draft head that survives as velocity head?
> > [!success]- Answer
> > The theoretical velocity assumes the whole buoyancy head becomes kinetic energy with no losses, whereas the real gas path has friction through the furnace, tube banks, breeching, bends, and the chimney wall. Since $V \propto \sqrt{h}$, a velocity fraction of $0.4$ means only $0.4^2 = 16$ percent of the draft head appears as exit velocity head; the remaining 84 percent is spent on resistance. The 30 to 50 percent band is empirical, not derived.

> [!question]- 4. For a tapering chimney, why is the diameter equation applied at the top rather than at the base?
> > [!success]- Answer
> > Continuity makes the smallest flow area the controlling section, where velocity is highest and where the passage restricts flow first. Sizing on the top diameter guarantees every lower section has at least the required area. Sizing on the base would leave the top undersized and the calculated capacity unattainable.

> [!question]- 5. A boiler burns $1{,}200 \ \text{kg/h}$ of fuel oil with $18 \ \text{kg}$ of air per kilogram of fuel, flue gas at $250\ ^\circ\text{C}$, $R_g = 0.287 \ \text{kJ/kg}\cdot\text{K}$, $P = 101.325 \ \text{kPa}$. What volume flow must the chimney pass?
> > [!success]- Answer
> > $m_g = 1200(18 + 1) = 22{,}800 \ \text{kg/h} = 6.333 \ \text{kg/s}$. $T_g = 523.15 \ \text{K}$.
> > $Q_g = (6.333)(0.287)(523.15)/101.325 = 950.9/101.325 = 9.38 \ \text{m}^3/\text{s}$.
> > Using $m_f$ alone would give $0.494 \ \text{m}^3/\text{s}$, and using $m_a$ alone $8.89 \ \text{m}^3/\text{s}$; both are standard distractors.

> [!question]- 6. Two chimneys are identical except that one handles gas at $400\ ^\circ\text{C}$ and the other at $200\ ^\circ\text{C}$, with ambient air at $30\ ^\circ\text{C}$. Which produces more draft, and does the hotter one necessarily pass more mass?
> > [!success]- Answer
> > The hotter chimney produces more draft, since $\rho_g$ is lower and the density difference larger. It does not necessarily pass more **mass**, because the gas it moves is also less dense; velocity rises as $\sqrt{h_g}$ while density falls, and mass flow $\rho_g A V$ passes through a maximum at the condition noted in section 7. This is the point of that result.

---

# Appendix A: Consolidated formula sheet

### The sizing chain in order

| Step | Relation | Units expected |
|---|---|---|
| 1. Air density | $\rho_a = \dfrac{P}{R_a T_a}$ | $P$ kPa, $R$ kJ/kg·K, $T$ K, result kg/m³ |
| 2. Gas density | $\rho_g = \dfrac{P}{R_g T_g}$ | same $P$ as air; $R_g = 0.287$ if not given |
| 3. Draft head | $h_w = (\rho_a - \rho_g)H$ | kg/m², numerically mm of water |
| 4. Gas column | $h_g = \dfrac{h_w}{\rho_g} = H\left(\dfrac{\rho_a}{\rho_g} - 1\right)$ | m of gas |
| 5. Theoretical velocity | $V_t = \sqrt{2g\left(\dfrac{h_w}{\rho_g}\right)}$ | m/s |
| 6. Actual velocity | $V_a = (0.30 \ \text{to} \ 0.50)V_t$ | empirical allowance |
| 7. Mass of gas | $m_g = m_a + m_f = m_f(\text{A/F} + 1)$ | kg/s for SI power work |
| 8. Volume flow | $Q_g = \dfrac{m_g R_g T_g}{P} = \dfrac{m_g}{\rho_g}$ | m³/s at flue-gas temperature |
| 9. Diameter | $D = \sqrt{\dfrac{4Q_g}{\pi V_a}}$ | top diameter for a tapering chimney |

### Rearrangements worth having ready

| Wanted | Relation |
|---|---|
| Height for a given draft | $H = \dfrac{h_w}{\rho_a - \rho_g}$ |
| Draft in pascals | $\Delta p = 9.81\,h_w$ with $h_w$ in mm of water |
| Fan power to make up a draft deficit | $P_{\text{air}} = Q_g\,\Delta p$, $P_{\text{brake}} = P_{\text{air}}/e_m$ |

### Unit anchors

| Equivalence | Value |
|---|---|
| $1 \ \text{mm of water}$ | $1 \ \text{kg/m}^2 = 9.81 \ \text{Pa}$ |
| $1 \ \text{m of water}$ | $9.81 \ \text{kPa}$ |
| $1 \ \text{in of water}$ | $249.1 \ \text{Pa} = 25.4 \ \text{mm of water}$ |
| Standard atmosphere | $101.325 \ \text{kPa}$ |
| $R_{\text{air}}$ | $0.287 \ \text{kJ/kg}\cdot\text{K}$ |
| $g$ | $9.81 \ \text{m/s}^2$ |

---

# Appendix B: Error register

1. **Double-converting the draft.** $(\rho_a - \rho_g)H$ in $\text{kg/m}^2$ already reads as millimetres of water. Multiplying by $9.81$ gives pascals, not millimetres.
2. **Water column fed into the velocity equation.** $h_w/\rho_g$ inside the radical is a **gas** column in metres. Using a water height there understates the velocity by well over an order of magnitude.
3. **Celsius left in the density equations.** $T_a$ and $T_g$ are absolute. This chapter's whole result is a small difference of two densities, so a temperature slip destroys it.
4. **Different pressures for air and gas.** Both densities use the same barometric $P$. The draft itself, of order 160 Pa, is negligible against 101,325 Pa.
5. **Fuel mass used as gas mass.** $m_g = m_f(\text{A/F} + 1)$. Neither $m_f$ alone nor $m_a$ alone is correct.
6. **Per hour left in a per second calculation.** Convert $m_g$ to kg/s before computing $Q_g$ for a velocity or power result.
7. **Theoretical velocity used for sizing.** The diameter equation takes $V_a$. Using $V_t$ undersizes the chimney by the square root of the velocity ratio, roughly 37 percent smaller at $V_a = 0.4V_t$.
8. **The 30 to 50 percent treated as an efficiency.** It is an empirical velocity allowance. If it were an efficiency of head, the corresponding head fraction would be its square, 9 to 25 percent.
9. **Base diameter used for a tapering chimney.** The chapter states the rule explicitly: use the smallest diameter, at the top.
10. **Source misprint on page 595.** The flue-gas density where-list prints "$R_a$ = gas constant of flue gas". The formula's $R_g$ is correct; the list has the wrong symbol.
11. **$R_g$ assumed without saying so.** When the flue-gas constant is not given, $R_g = 0.287 \ \text{kJ/kg}\cdot\text{K}$ is a working convention borrowed from air, not a measured property of the products. State the assumption.
12. **$T_g$ taken at the wrong section.** Volume flow for a diameter calculation belongs at the section being sized. Single-temperature problems intend one value throughout; a problem that gives base and exit temperatures does not.
13. **Draft confused with furnace pressure.** Draft is a pressure **difference** driving flow, not an absolute pressure. A furnace at $-10 \ \text{mm}$ of water gauge and a draft of $25 \ \text{mm}$ of water across the system are different quantities.
14. **Natural draft assumed sufficient.** Economizers and air preheaters both cool the gas and add resistance, which is why modern plants use induced or balanced draft. A problem mentioning heat-recovery equipment is usually setting up a fan calculation.
15. **Chimney height read from the furnace rather than the gas column.** $H$ in the draft formula is the full vertical height of the gas column, as the page 595 figure marks it.

---

# Appendix C: Source index

| Page | Content | Where it landed |
|---|---|---|
| 595 (top) | Chapter heading; definitions of chimney and stack | Section 1 |
| 595 (figure) | Furnace with $m_f$ and $m_a$ inlets, chimney of height $H$, exit diameter $D$, flue at top | Section 1, described in words |
| 595 (middle) | Functions of chimney, items 1 and 2 | Section 1 |
| 595 (item 1) | Density of air, $\rho_a = P/R_aT_a$, with $P$, $R_a$, $T_a$ defined | Section 2 |
| 595 (item 2) | Density of flue gas, $\rho_g = P/R_gT_g$, with the misprinted symbol in the where-list | Section 2, Appendix B item 10 |
| 596 (item 3) | Draft head, $h_w = (\rho_a - \rho_g)H$, with $H$ defined | Section 3, Examples 1 to 3 |
| 596 (item 4) | Volume flow rate of flue gas, $Q_g = m_gR_gT_g/P$, with $m_g$ defined | Section 4, Examples 1 and 4 |
| 596 (item 5) | Theoretical velocity, $V_t = \sqrt{2g(h_w/\rho_g)}$ | Section 5, Example 1 |
| 596 (item 6) | Actual velocity, 30 to 50 percent of theoretical | Section 5, Example 1 |
| 596 (item 7) | Chimney diameter from $Q_g = (\pi D^2/4)V_a$ | Section 6, Example 1 |
| 596 (boxed note) | "For tapering chimney, use the smallest diameter at the top." | Section 6 |

No page content is unused. The chapter pages supplied carry no solved problems; Examples 1 through 4 are board-format items constructed on the chapter's own relations, with Example 4 drawing additionally on the fan relations of Chapter 4. Section 7 is standard material from outside these pages and is marked as such.
