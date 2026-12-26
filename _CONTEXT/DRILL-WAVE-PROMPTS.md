# DRILL-WAVE-PROMPTS.md: Lesson Drill Waves for Gemini Chat

Ready-to-paste prompts for `https://gemini.google.com/scheduled` or Gemini Chat connected to `My Drive/ME REVIEW`.

## Quota & Scheduling Rules
- Check `https://gemini.google.com/usage` **before** and **after** every wave.
- Stay under **80%** of the 5-hour quota window (`10 tasks` max on a fresh 0% window, or `floor((80 - used_pct) / 7.5)` tasks when partially used).
- Space consecutive waves by **5h 15m (`315 minutes`)**, or use the exact reset timer shown on `gemini.google.com/usage` plus a 15-minute buffer.

## Universal Prompt Template (for any row in `DRILL-QUEUE.md`)

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/<rel_path>

Build an interactive lesson drill (`<drill_id>.drill.json`) for `<course>` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/<course_slug>/<drill_id>.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: "id", "title", "lesson", "subject", "reviewer", "solvingGuide", "sections".
- Exact 4 sections in order: "Formulas from memory" (6 to 14 recall), "Problems with fresh numbers" (5 to 8 numeric), "Terms" (8 to 12 recall), "Theory check" (6 to 10 recall).
- Allowed expressions in calc/ensure: + - * / ^ ( ), sqrt ln log exp abs min max round(x, dp), sin cos tan sind cosd tand asin acos atan pi.
- Set "neg": true on answers that can be negative. Always use _ for LaTeX subscripts (never *), $...$ delimiters only, zero em dashes.
- Run Python Code Execution: validate JSON, check worked-example parity, and simulate 300 random draws per numeric item.
- Never edit READINGS/ or QBANK/ directly.
```

## Wave 1 (Tasks 1 to 10)

### Wave 1 Task 1 [L5 | MESL | DC and AC Machinery]: Single-Phase and Three-Phase Transformers - Equivalent Circuits, Regulation, and Efficiency

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)/DC and AC Machinery/Single-Phase and Three-Phase Transformers - Equivalent Circuits, Regulation, and Efficiency.md

Build an interactive lesson drill (`dcm-single-phase-and-three-phase.drill.json`) for `DC and AC Machinery` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/dc-and-ac-machinery/dcm-single-phase-and-three-phase.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "dcm-single-phase-and-three-phase"`, `"title": "Single-Phase and Three-Phase Transformers - Equivalent Circuits, Regulation, and Efficiency"`, `"lesson": "Single-Phase and Three-Phase Transformers - Equivalent Circuits, Regulation, and Efficiency"`, `"subject": "DC and AC Machinery"`, `"reviewer": "Single-Phase and Three-Phase Transformers - Equivalent Circuits, Regulation, and Efficiency - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 1 Task 2 [L5 | MESL | Differential Equations]: Numerical Methods for ODEs

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)/Differential Equations/Numerical Methods for ODEs.md

Build an interactive lesson drill (`de-numerical-methods-for-odes.drill.json`) for `Differential Equations` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/differential-equations/de-numerical-methods-for-odes.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "de-numerical-methods-for-odes"`, `"title": "Numerical Methods for ODEs"`, `"lesson": "Numerical Methods for ODEs"`, `"subject": "Differential Equations"`, `"reviewer": "Numerical Methods for ODEs - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 1 Task 3 [L5 | MESL | Dynamics of Rigid Bodies]: Kinetics, work-energy & momentum

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)/Dynamics of Rigid Bodies/Kinetics, work-energy & momentum.md

Build an interactive lesson drill (`dyn-kinetics-work-energy-and-momentum.drill.json`) for `Dynamics of Rigid Bodies` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/dynamics-of-rigid-bodies/dyn-kinetics-work-energy-and-momentum.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "dyn-kinetics-work-energy-and-momentum"`, `"title": "Kinetics, work-energy & momentum"`, `"lesson": "Kinetics, work-energy & momentum"`, `"subject": "Dynamics of Rigid Bodies"`, `"reviewer": "Kinetics, work-energy & momentum - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 1 Task 4 [L3 | MESL | Basic Electronics]: Semiconductor Diodes, Rectifiers, Power Supplies, and Transistors (BJT and FET)

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)/Basic Electronics/Semiconductor Diodes, Rectifiers, Power Supplies, and Transistors (BJT and FET).md

Build an interactive lesson drill (`belec-semiconductor-diodes-rectifiers.drill.json`) for `Basic Electronics` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/basic-electronics/belec-semiconductor-diodes-rectifiers.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "belec-semiconductor-diodes-rectifiers"`, `"title": "Semiconductor Diodes, Rectifiers, Power Supplies, and Transistors (BJT and FET)"`, `"lesson": "Semiconductor Diodes, Rectifiers, Power Supplies, and Transistors (BJT and FET)"`, `"subject": "Basic Electronics"`, `"reviewer": "Semiconductor Diodes, Rectifiers, Power Supplies, and Transistors (BJT and FET) - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 1 Task 5 [L3 | MESL | Chemistry for Engineers]: Chemical Kinetics, Equilibrium, and Acid-Base Chemistry

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)/Chemistry for Engineers/Chemical Kinetics, Equilibrium, and Acid-Base Chemistry.md

Build an interactive lesson drill (`chem-chemical-kinetics-equilibrium-and.drill.json`) for `Chemistry for Engineers` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/chemistry-for-engineers/chem-chemical-kinetics-equilibrium-and.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "chem-chemical-kinetics-equilibrium-and"`, `"title": "Chemical Kinetics, Equilibrium, and Acid-Base Chemistry"`, `"lesson": "Chemical Kinetics, Equilibrium, and Acid-Base Chemistry"`, `"subject": "Chemistry for Engineers"`, `"reviewer": "Chemical Kinetics, Equilibrium, and Acid-Base Chemistry - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 1 Task 6 [L3 | MDSP | Engineering Drawing]: Engineering drawing & standards

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Machine Design, Materials and Shop Practice (MDSP)/Engineering Drawing/Engineering drawing & standards.md

Build an interactive lesson drill (`edraw-engineering-drawing-and-standards.drill.json`) for `Engineering Drawing` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/engineering-drawing/edraw-engineering-drawing-and-standards.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "edraw-engineering-drawing-and-standards"`, `"title": "Engineering drawing & standards"`, `"lesson": "Engineering drawing & standards"`, `"subject": "Engineering Drawing"`, `"reviewer": "Engineering drawing & standards - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 1 Task 7 [L3 | PIPE | Thermodynamics 1]: Equations of State; Ideal and Real Gases

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Power and Industrial Plant Engineering (PIPE)/Thermodynamics 1/Equations of State; Ideal and Real Gases.md

Build an interactive lesson drill (`thermo1-equations-of-state-ideal-and-real.drill.json`) for `Thermodynamics 1` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/thermodynamics-1/thermo1-equations-of-state-ideal-and-real.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "thermo1-equations-of-state-ideal-and-real"`, `"title": "Equations of State; Ideal and Real Gases"`, `"lesson": "Equations of State; Ideal and Real Gases"`, `"subject": "Thermodynamics 1"`, `"reviewer": "Equations of State; Ideal and Real Gases - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 1 Task 8 [L2 | MESL | Basic Electrical Engineering]: Electrical fundamentals & circuits

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)/Basic Electrical Engineering/Electrical fundamentals & circuits.md

Build an interactive lesson drill (`bee-electrical-fundamentals-and-circuits.drill.json`) for `Basic Electrical Engineering` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/basic-electrical-engineering/bee-electrical-fundamentals-and-circuits.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "bee-electrical-fundamentals-and-circuits"`, `"title": "Electrical fundamentals & circuits"`, `"lesson": "Electrical fundamentals & circuits"`, `"subject": "Basic Electrical Engineering"`, `"reviewer": "Electrical fundamentals & circuits - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 1 Task 9 [L2 | MESL | Basic Occupational Safety and Health]: OSH legislation, HIRAC & industrial hygiene

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)/Basic Occupational Safety and Health/OSH legislation, HIRAC & industrial hygiene.md

Build an interactive lesson drill (`bosh-osh-legislation-hirac-and.drill.json`) for `Basic Occupational Safety and Health` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/basic-occupational-safety-and-health/bosh-osh-legislation-hirac-and.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "bosh-osh-legislation-hirac-and"`, `"title": "OSH legislation, HIRAC & industrial hygiene"`, `"lesson": "OSH legislation, HIRAC & industrial hygiene"`, `"subject": "Basic Occupational Safety and Health"`, `"reviewer": "OSH legislation, HIRAC & industrial hygiene - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 1 Task 10 [L2 | MESL | Calculus 1]: Curve Sketching, Rates and Optimization

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)/Calculus 1/Curve Sketching, Rates and Optimization.md

Build an interactive lesson drill (`calc1-curve-sketching-rates-and.drill.json`) for `Calculus 1` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/calculus-1/calc1-curve-sketching-rates-and.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "calc1-curve-sketching-rates-and"`, `"title": "Curve Sketching, Rates and Optimization"`, `"lesson": "Curve Sketching, Rates and Optimization"`, `"subject": "Calculus 1"`, `"reviewer": "Curve Sketching, Rates and Optimization - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

## Wave 2 (Tasks 11 to 20)

### Wave 2 Task 1 [L2 | MESL | Calculus 1]: Differential Geometry of Plane Curves and Foundational Theorems

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)/Calculus 1/Differential Geometry of Plane Curves and Foundational Theorems.md

Build an interactive lesson drill (`calc1-differential-geometry-of-plane.drill.json`) for `Calculus 1` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/calculus-1/calc1-differential-geometry-of-plane.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "calc1-differential-geometry-of-plane"`, `"title": "Differential Geometry of Plane Curves and Foundational Theorems"`, `"lesson": "Differential Geometry of Plane Curves and Foundational Theorems"`, `"subject": "Calculus 1"`, `"reviewer": "Differential Geometry of Plane Curves and Foundational Theorems - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 2 Task 2 [L2 | MESL | Chemistry for Engineers]: Energy, Thermochemistry, and Chemical Thermodynamics

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)/Chemistry for Engineers/Energy, Thermochemistry, and Chemical Thermodynamics.md

Build an interactive lesson drill (`chem-energy-thermochemistry-and-chemical.drill.json`) for `Chemistry for Engineers` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/chemistry-for-engineers/chem-energy-thermochemistry-and-chemical.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "chem-energy-thermochemistry-and-chemical"`, `"title": "Energy, Thermochemistry, and Chemical Thermodynamics"`, `"lesson": "Energy, Thermochemistry, and Chemical Thermodynamics"`, `"subject": "Chemistry for Engineers"`, `"reviewer": "Energy, Thermochemistry, and Chemical Thermodynamics - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 2 Task 3 [L1 | MESL | Calculus 1]: Differentiation Fundamentals and Techniques

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)/Calculus 1/Differentiation Fundamentals and Techniques.md

Build an interactive lesson drill (`calc1-differentiation-fundamentals-and.drill.json`) for `Calculus 1` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/calculus-1/calc1-differentiation-fundamentals-and.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "calc1-differentiation-fundamentals-and"`, `"title": "Differentiation Fundamentals and Techniques"`, `"lesson": "Differentiation Fundamentals and Techniques"`, `"subject": "Calculus 1"`, `"reviewer": "Differentiation Fundamentals and Techniques - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 2 Task 4 [L1 | MESL | Computer Fundamentals and Programming]: Programming, data structures & engineering computing

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)/Computer Fundamentals and Programming/Programming, data structures & engineering computing.md

Build an interactive lesson drill (`cfp-programming-data-structures-and.drill.json`) for `Computer Fundamentals and Programming` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/computer-fundamentals-and-programming/cfp-programming-data-structures-and.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "cfp-programming-data-structures-and"`, `"title": "Programming, data structures & engineering computing"`, `"lesson": "Programming, data structures & engineering computing"`, `"subject": "Computer Fundamentals and Programming"`, `"reviewer": "Programming, data structures & engineering computing - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 2 Task 5 [L1 | MESL | General Mathematics]: Sequences, Series, and Progressions

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)/General Mathematics/Sequences, Series, and Progressions.md

Build an interactive lesson drill (`gmath-sequences-series-and-progressions.drill.json`) for `General Mathematics` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/general-mathematics/gmath-sequences-series-and-progressions.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "gmath-sequences-series-and-progressions"`, `"title": "Sequences, Series, and Progressions"`, `"lesson": "Sequences, Series, and Progressions"`, `"subject": "General Mathematics"`, `"reviewer": "Sequences, Series, and Progressions - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 2 Task 6 [L1 | MESL | Physics for Engineers]: Units, Dimensions, Conversions, and Measurement

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)/Physics for Engineers/Units, Dimensions, Conversions, and Measurement.md

Build an interactive lesson drill (`phys-units-dimensions-conversions-and.drill.json`) for `Physics for Engineers` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/physics-for-engineers/phys-units-dimensions-conversions-and.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "phys-units-dimensions-conversions-and"`, `"title": "Units, Dimensions, Conversions, and Measurement"`, `"lesson": "Units, Dimensions, Conversions, and Measurement"`, `"subject": "Physics for Engineers"`, `"reviewer": "Units, Dimensions, Conversions, and Measurement - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 2 Task 7 [L0 | MESL | Calculus 1]: Limits and Continuity

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)/Calculus 1/Limits and Continuity.md

Build an interactive lesson drill (`calc1-limits-and-continuity.drill.json`) for `Calculus 1` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/calculus-1/calc1-limits-and-continuity.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "calc1-limits-and-continuity"`, `"title": "Limits and Continuity"`, `"lesson": "Limits and Continuity"`, `"subject": "Calculus 1"`, `"reviewer": "Limits and Continuity - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 2 Task 8 [L13 | MDSP | Manufacturing and Industrial Processes]: Design for Manufacturability and Assembly (DFMA) and Cost-Driven Process Tolerance (optional)

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Machine Design, Materials and Shop Practice (MDSP)/Manufacturing and Industrial Processes/Design for Manufacturability and Assembly (DFMA) and Cost-Driven Process Tolerance (optional).md

Build an interactive lesson drill (`mfg-design-for-manufacturability-and.drill.json`) for `Manufacturing and Industrial Processes` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/manufacturing-and-industrial-processes/mfg-design-for-manufacturability-and.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "mfg-design-for-manufacturability-and"`, `"title": "Design for Manufacturability and Assembly (DFMA) and Cost-Driven Process Tolerance (optional)"`, `"lesson": "Design for Manufacturability and Assembly (DFMA) and Cost-Driven Process Tolerance (optional)"`, `"subject": "Manufacturing and Industrial Processes"`, `"reviewer": "Design for Manufacturability and Assembly (DFMA) and Cost-Driven Process Tolerance - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 2 Task 9 [L13 | MDSP | Manufacturing and Industrial Processes]: Semiconductor Wafer Microfabrication and Precision Cleanroom Manufacturing (optional)

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Machine Design, Materials and Shop Practice (MDSP)/Manufacturing and Industrial Processes/Semiconductor Wafer Microfabrication and Precision Cleanroom Manufacturing (optional).md

Build an interactive lesson drill (`mfg-semiconductor-wafer.drill.json`) for `Manufacturing and Industrial Processes` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/manufacturing-and-industrial-processes/mfg-semiconductor-wafer.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "mfg-semiconductor-wafer"`, `"title": "Semiconductor Wafer Microfabrication and Precision Cleanroom Manufacturing (optional)"`, `"lesson": "Semiconductor Wafer Microfabrication and Precision Cleanroom Manufacturing (optional)"`, `"subject": "Manufacturing and Industrial Processes"`, `"reviewer": "Semiconductor Wafer Microfabrication and Precision Cleanroom Manufacturing - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 2 Task 10 [L13 | MDSP | Mechanics of Deformable Bodies]: Contact Mechanics (Hertzian Stress), Plastic Hinge Limit Analysis, and Viscoelastic Creep (optional)

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Machine Design, Materials and Shop Practice (MDSP)/Mechanics of Deformable Bodies/Contact Mechanics (Hertzian Stress), Plastic Hinge Limit Analysis, and Viscoelastic Creep (optional).md

Build an interactive lesson drill (`def-contact-mechanics-hertzian-stress.drill.json`) for `Mechanics of Deformable Bodies` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/mechanics-of-deformable-bodies/def-contact-mechanics-hertzian-stress.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "def-contact-mechanics-hertzian-stress"`, `"title": "Contact Mechanics (Hertzian Stress), Plastic Hinge Limit Analysis, and Viscoelastic Creep (optional)"`, `"lesson": "Contact Mechanics (Hertzian Stress), Plastic Hinge Limit Analysis, and Viscoelastic Creep (optional)"`, `"subject": "Mechanics of Deformable Bodies"`, `"reviewer": "Contact Mechanics (Hertzian Stress), Plastic Hinge Limit Analysis, and Viscoelastic Creep - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

