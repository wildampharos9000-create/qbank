---
area: "Machine Design, Materials and Shop Practice (MDSP)"
subject: Manufacturing and Industrial Processes
semester: 4th Year - 2nd Semester
type: note
board-subject: MD
---

# Bifilm — The Central Concept

> [!tip] Why this note exists
> Rules 1 and 2 only make sense once you understand the bifilm. Read this before either rule.

## What a bifilm is
Every liquid metal with a reactive surface (Al, Mg, the oxide-forming alloys) instantly grows a thin, solid **oxide skin** on any exposed surface. That skin is dry on its *outer* face.

A **bifilm** forms when the surface folds over onto itself — the melt surface is turned inwards so that two oxide skins meet **dry-side to dry-side**. Because the two dry faces never bond, the folded film encloses a thin gap of trapped air.

> [!important] The key consequence
> A bifilm is a **doubled-over oxide film with an unbonded interface inside it**. Mechanically it behaves like a **pre-existing crack** frozen into the casting. Campbell coined the name "bifilm" precisely to emphasise this double, folded-over nature.

## Why bifilms are so damaging
- They act as cracks → they **lower strength and fatigue resistance**.
- They create **leak paths** → leakage failures in pressure-tight parts.
- They are the **nuclei for porosity**: dissolved gas precipitates into the trapped air gap and inflates the bifilm from a thin crack into a rounded pore.
- They are **largely invisible** to standard NDT. Despite large area, folded oxide films are thin and give little or no surface indication, so X-ray radiography and dye penetrant often miss them.
- Their entrainment is a **random** process → casting-to-casting, day-to-day, month-to-month **scatter and unreliability**.

## The two ways to attack bifilms
| | Stage | Rule |
|---|---|---|
| Keep existing bifilms **out** of the melt | melting / holding / pouring / treatment | [[Mechanical Engineering/4th Year - 2nd Semester/Manufacturing and Industrial Processes/10 RULES OF CASTING/Rule 1 - Achieve a Good Quality Melt/Rule 1 — Index\|Rule 1]] |
| Avoid folding **new** bifilms in | filling the mould | [[Mechanical Engineering/4th Year - 2nd Semester/Manufacturing and Industrial Processes/10 RULES OF CASTING/Rule 2 - Avoid Turbulent Entrainment/Rule 2 — Index\|Rule 2]] |

## How we detect them: the Reduced Pressure Test (RPT)
- A small melt sample is solidified under ~1/10 atmosphere (76 mm vs 760 mm Hg).
- Any gas-containing defect (air trapped in a bifilm's sandwich) **expands ~10×**, making otherwise invisible defects show up on radiograph.
- The RPT therefore reveals **two things at once**:
	1. the **number** of bifilms (how many sites appear), and
	2. the **gas content** (how far each bifilm has opened — thin crack → rounded pore).
- Modelling insight: a pore is just a bifilm that has been opened by gas precipitation until its diameter exceeds its original length. **No bifilm → no easy pore.**

> [!warning] The famous "no bubbles" trap
> A short 5-minute degas of 200 kg Al gave an RPT with *no bubbles*, so the operator declared the melt clean. After two pours it showed heavy porosity. The truth: the melt was **still high in hydrogen** — the short treatment had only removed enough **bifilm nuclei** to hide the gas. The two transfer pours then folded in fresh oxide bifilms, which acted as nuclei and let the high hydrogen finally reveal itself. → Gas and bifilms are separate variables; the RPT shows their *product*. See [[Mechanical Engineering/4th Year - 2nd Semester/Manufacturing and Industrial Processes/10 RULES OF CASTING/Rule 1 - Achieve a Good Quality Melt/1.5 Melt Treatments/1.5.1 Degassing]].

## Related
- [[Mechanical Engineering/4th Year - 2nd Semester/Manufacturing and Industrial Processes/10 RULES OF CASTING/Rule 2 - Avoid Turbulent Entrainment/2.1 Maximum Velocity Requirement]] — how the fold actually happens above critical velocity
- [[Mechanical Engineering/4th Year - 2nd Semester/Manufacturing and Industrial Processes/10 RULES OF CASTING/Home]]

#concept #bifilm
