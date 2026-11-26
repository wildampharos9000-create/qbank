---
area: "Machine Design, Materials and Shop Practice (MDSP)"
subject: Manufacturing and Industrial Processes
semester: 4th Year - 2nd Semester
type: note
board-subject: MD
---

# Rule 2 — Avoid Turbulent Entrainment (the critical velocity requirement)

> [!summary] The rule, as stated
> The liquid metal front (the **meniscus**) must not go too fast. **Maximum meniscus velocity ≈ 0.5 m/s** for most liquid metals. This also implies the metal must not **fall** more than the critical height (≈ the height of a sessile drop of that metal).

> [!quote] Why this is *the* chapter
> This is, in Campbell's view, the **most important chapter in the book**, and the **hardest rule to fulfil** with gravity pouring. He estimates **≥ 80% of all casting defects are directly caused by turbulence.**

## The physical core (don't skip)
"Turbulent entrainment" means **surface turbulence** — the liquid surface folding over and trapping its own oxide skin as a [[OJT/10 RULES OF CASTING/Bifilm — The Central Concept|bifilm]]. This is **not** the same as bulk (Reynolds-number) turbulence: you can have chaotic flow *inside* the stream and still be safe, **as long as the surface isn't folded in**.

The trigger is a clean energy threshold:
- Each metal has a **sessile-drop height** (Al 12.5 mm, Fe 10 mm, Cu 8 mm, Zn 7 mm, Pb 4 mm, water ~5 mm).
- If a surface perturbation **exceeds** that height, surface tension can no longer hold the drop; it **falls back and may enfold its own surface**.
- The velocity at which this becomes possible is the **critical velocity ≈ 0.5 m/s** (0.4 for irons/steels/bronzes; 0.55–0.6 for Mg).

> [!important] Damage scales with velocity²
> Energy ∝ velocity². Most real falls are **10–100×** the sessile-drop height, so the damage is typically **100–10,000×** the threshold. And the strength of Al castings can drop **by up to ~90%** once critical velocity is exceeded — defects that **standard NDT often misses**.

## Three directions you can fill a mould
| Direction | How | Quality ceiling |
|---|---|---|
| **Down** (gravity pour) | pour in from above | inherently violates critical velocity → only **damage limitation** |
| **Along** (horizontal transfer) | accurately controlled **tilt** casting | can fulfil the rule (jury still out in practice) |
| **Up** (counter-gravity) | pumped uphill fill | can give **near-perfect** results |

Only **along** and **up** can fully satisfy the no-surface-turbulence condition. Gravity will stay with us anyway (cost), so much of the chapter is **damage limitation** for gravity systems.

## Sections
- [[OJT/10 RULES OF CASTING/Rule 2 - Avoid Turbulent Entrainment/2.1 Maximum Velocity Requirement]] — the 0.5 m/s threshold, sessile drops, the Cosworth story
- [[OJT/10 RULES OF CASTING/Rule 2 - Avoid Turbulent Entrainment/2.2 The No-Fall Requirement]] — bottom-gating, single fall down the sprue, uphill only
- [[OJT/10 RULES OF CASTING/Rule 2 - Avoid Turbulent Entrainment/2.3 Filling System Design/2.3 Filling System Design — Index|2.3 Filling system design]] → §2.3.1–2.3.7

## See also
- [[OJT/10 RULES OF CASTING/Bifilm — The Central Concept]]
- [[OJT/10 RULES OF CASTING/Rule 1 - Achieve a Good Quality Melt/Rule 1 — Index|Rule 1]] (keeps bifilms out; Rule 2 stops you making new ones)
- [[OJT/10 RULES OF CASTING/Home]]

#rule2 #index
