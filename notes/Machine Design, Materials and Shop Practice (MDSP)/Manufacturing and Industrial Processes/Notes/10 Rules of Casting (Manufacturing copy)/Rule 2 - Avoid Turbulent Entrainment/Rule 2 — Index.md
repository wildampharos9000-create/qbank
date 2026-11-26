---
area: "Machine Design, Materials and Shop Practice (MDSP)"
subject: Manufacturing and Industrial Processes
semester: 4th Year - 2nd Semester
type: note
board-subject: MD
---

# Rule 2 — Avoid Turbulent Entrainment (the critical velocity requirement)

> [!summary] The rule, as Campbell states it
> The liquid metal front (the **meniscus**) must not travel too fast. **Maximum meniscus velocity ≈ 0.5 m/s** for most liquid metals. Restated as a height, this means the metal must not **fall** more than its critical height — roughly the height of a sessile drop of that metal.

> [!quote] Why this is *the* chapter
> Campbell calls this the **most important chapter in the book**, and the **hardest rule to fulfil** with gravity pouring. He estimates that **at least 80% of all casting defects are caused directly by turbulence.**

> [!info] Meniscus
> The curved surface of the liquid metal at the leading edge of the advancing stream — the "front" climbing up the mould. Rule 2 is entirely about how fast this front is allowed to move.

---

## 1. What "turbulent entrainment" really means

This is the one idea the whole rule turns on, and it is easy to get wrong.

> [!info] Surface turbulence
> Turbulence of the *surface* — the liquid surface folding over and trapping its own oxide skin, creating a submerged [[OJT/10 RULES OF CASTING/Bifilm — The Central Concept|bifilm]]. This is the damaging kind.

> [!info] Bulk turbulence (Reynolds turbulence)
> Chaotic swirling *inside* the body of the liquid, described by the Reynolds number. On its own this is **harmless** — you can have a churning interior and still make a perfect casting, *as long as the surface is not folded in*.

The whole rule is about **surface** turbulence, not bulk turbulence. The distinction is the key that unlocks everything: keep the surface intact and unfolded, and the metal inside can do what it likes.

---

## 2. The physical trigger — a clean energy threshold

Each metal has a characteristic **sessile-drop height**.

> [!info] Sessile drop
> A drop of liquid "sitting" on a surface, held compact by surface tension. Its natural height is the tallest a free liquid surface can stand before surface tension can no longer support it.

Representative sessile-drop heights: aluminium **12.5 mm**, iron **10 mm**, copper **8 mm**, zinc **7 mm**, lead **4 mm** (water, for comparison, ~5 mm). If a surface bump or wave **exceeds** that height, surface tension can no longer hold it; it **falls back and may enfold its own surface**, trapping oxide. The velocity at which this becomes possible is the **critical velocity ≈ 0.5 m/s** (about 0.4 for irons/steels/bronzes; 0.55–0.6 for magnesium).

> [!important] Damage scales with velocity squared
> Kinetic energy is proportional to velocity². Most real falls are **10–100×** the sessile-drop height, so the entrainment energy is typically **100–10,000×** the threshold. The strength of an aluminium casting can fall **by up to ~90%** once critical velocity is exceeded — and the resulting folded films are so thin that **standard non-destructive testing often misses them.**

> [!info] Non-destructive testing (NDT)
> Inspection methods (X-ray radiography, dye penetrant, ultrasonics) that look for defects without cutting the part open. Bifilms are flat and thin, so despite their large area they give little signal and slip past NDT — making the *prevention* of Rule 2 far more reliable than later detection.

---

## 3. Three directions you can fill a mould

| Direction | How | Quality ceiling |
|---|---|---|
| **Down** (gravity pour) | pour in from above | inherently violates critical velocity → only **damage limitation** is possible |
| **Along** (horizontal transfer) | accurately controlled **tilt** casting | *can* satisfy the rule (jury still out in practice) |
| **Up** (counter-gravity) | pumped uphill fill | can give **near-perfect** results |

Only **along** and **up** can fully meet the no-surface-turbulence condition. But gravity stays with us for its cost and reliability, so much of the chapter is **damage limitation** for gravity systems — making the unavoidable single fall as harmless as possible.

---

## 4. The sections

- [[Mechanical Engineering/4th Year - 2nd Semester/Manufacturing and Industrial Processes/10 RULES OF CASTING/Rule 2 - Avoid Turbulent Entrainment/2.1 Maximum Velocity Requirement]] — the 0.5 m/s threshold, the three velocity regimes, and the Cosworth radiograph that proved it.
- [[Mechanical Engineering/4th Year - 2nd Semester/Manufacturing and Industrial Processes/10 RULES OF CASTING/Rule 2 - Avoid Turbulent Entrainment/2.2 The No-Fall Requirement]] — the same rule as a height: one controlled fall down the sprue, then uphill only; bottom gating; thin-wall exceptions.
- [[Mechanical Engineering/4th Year - 2nd Semester/Manufacturing and Industrial Processes/10 RULES OF CASTING/Rule 2 - Avoid Turbulent Entrainment/2.3 Filling System Design/2.3 Filling System Design — Index|2.3 Filling system design]] → §2.3.1–2.3.7, the longest part of the book, ending in the quantitative calculations.

## See also
- [[OJT/10 RULES OF CASTING/Bifilm — The Central Concept]] — the defect Rule 2 prevents.
- [[OJT/10 RULES OF CASTING/Rule 1 - Achieve a Good Quality Melt/Rule 1 — Index|Rule 1]] — keeps existing bifilms out; Rule 2 stops you folding new ones in.
- [[OJT/10 RULES OF CASTING/Home]]

#rule2 #index
