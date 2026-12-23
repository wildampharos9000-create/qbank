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

### Wave 1 Task 1 [L20 | PIPE | Renewable Energy and Energy Management]: Micro-hydro, geothermal, biomass & ocean energy

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Power and Industrial Plant Engineering (PIPE)/Renewable Energy and Energy Management/Micro-hydro, geothermal, biomass & ocean energy.md

Build an interactive lesson drill (`re-micro-hydro-geothermal-biomass-and.drill.json`) for `Renewable Energy and Energy Management` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/renewable-energy-and-energy-management/re-micro-hydro-geothermal-biomass-and.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "re-micro-hydro-geothermal-biomass-and"`, `"title": "Micro-hydro, geothermal, biomass & ocean energy"`, `"lesson": "Micro-hydro, geothermal, biomass & ocean energy"`, `"subject": "Renewable Energy and Energy Management"`, `"reviewer": "Micro-hydro, geothermal, biomass & ocean energy - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 1 Task 2 [L17 | PIPE | Power Plant Engineering]: Nuclear energy & advanced reactors

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Power and Industrial Plant Engineering (PIPE)/Power Plant Engineering/Nuclear energy & advanced reactors.md

Build an interactive lesson drill (`ppe-nuclear-energy-and-advanced-reactors.drill.json`) for `Power Plant Engineering` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/power-plant-engineering/ppe-nuclear-energy-and-advanced-reactors.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "ppe-nuclear-energy-and-advanced-reactors"`, `"title": "Nuclear energy & advanced reactors"`, `"lesson": "Nuclear energy & advanced reactors"`, `"subject": "Power Plant Engineering"`, `"reviewer": "Nuclear energy & advanced reactors - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 1 Task 3 [L12 | MDSP | Manufacturing and Industrial Processes]: Non-Traditional Machining and Additive Manufacturing

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Machine Design, Materials and Shop Practice (MDSP)/Manufacturing and Industrial Processes/Non-Traditional Machining and Additive Manufacturing.md

Build an interactive lesson drill (`mfg-non-traditional-machining-and.drill.json`) for `Manufacturing and Industrial Processes` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/manufacturing-and-industrial-processes/mfg-non-traditional-machining-and.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "mfg-non-traditional-machining-and"`, `"title": "Non-Traditional Machining and Additive Manufacturing"`, `"lesson": "Non-Traditional Machining and Additive Manufacturing"`, `"subject": "Manufacturing and Industrial Processes"`, `"reviewer": "Non-Traditional Machining and Additive Manufacturing - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 1 Task 4 [L12 | MDSP | Manufacturing and Industrial Processes]: Surface Engineering, Automation, and Quality Systems

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Machine Design, Materials and Shop Practice (MDSP)/Manufacturing and Industrial Processes/Surface Engineering, Automation, and Quality Systems.md

Build an interactive lesson drill (`mfg-surface-engineering-automation-and.drill.json`) for `Manufacturing and Industrial Processes` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/manufacturing-and-industrial-processes/mfg-surface-engineering-automation-and.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "mfg-surface-engineering-automation-and"`, `"title": "Surface Engineering, Automation, and Quality Systems"`, `"lesson": "Surface Engineering, Automation, and Quality Systems"`, `"subject": "Manufacturing and Industrial Processes"`, `"reviewer": "Surface Engineering, Automation, and Quality Systems - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 1 Task 5 [L12 | MDSP | Mechanics of Deformable Bodies]: Strain Energy, Castigliano's Theorem, Impact Loading, and Static Failure Theories

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Machine Design, Materials and Shop Practice (MDSP)/Mechanics of Deformable Bodies/Strain Energy, Castigliano's Theorem, Impact Loading, and Static Failure Theories.md

Build an interactive lesson drill (`def-strain-energy-castigliano-s-theorem.drill.json`) for `Mechanics of Deformable Bodies` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/mechanics-of-deformable-bodies/def-strain-energy-castigliano-s-theorem.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "def-strain-energy-castigliano-s-theorem"`, `"title": "Strain Energy, Castigliano's Theorem, Impact Loading, and Static Failure Theories"`, `"lesson": "Strain Energy, Castigliano's Theorem, Impact Loading, and Static Failure Theories"`, `"subject": "Mechanics of Deformable Bodies"`, `"reviewer": "Strain Energy, Castigliano's Theorem, Impact Loading, and Static Failure Theories - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 1 Task 6 [L12 | PIPE | Renewable Energy and Energy Management]: Energy management & auditing

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Power and Industrial Plant Engineering (PIPE)/Renewable Energy and Energy Management/Energy management & auditing.md

Build an interactive lesson drill (`re-energy-management-and-auditing.drill.json`) for `Renewable Energy and Energy Management` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/renewable-energy-and-energy-management/re-energy-management-and-auditing.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "re-energy-management-and-auditing"`, `"title": "Energy management & auditing"`, `"lesson": "Energy management & auditing"`, `"subject": "Renewable Energy and Energy Management"`, `"reviewer": "Energy management & auditing - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 1 Task 7 [L11 | PIPE | Air Conditioning and Ventilation]: Air Distribution, Ductwork Design, and Industrial Exhaust Ventilation

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Power and Industrial Plant Engineering (PIPE)/Air Conditioning and Ventilation/Air Distribution, Ductwork Design, and Industrial Exhaust Ventilation.md

Build an interactive lesson drill (`acv-air-distribution-ductwork-design.drill.json`) for `Air Conditioning and Ventilation` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/air-conditioning-and-ventilation/acv-air-distribution-ductwork-design.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "acv-air-distribution-ductwork-design"`, `"title": "Air Distribution, Ductwork Design, and Industrial Exhaust Ventilation"`, `"lesson": "Air Distribution, Ductwork Design, and Industrial Exhaust Ventilation"`, `"subject": "Air Conditioning and Ventilation"`, `"reviewer": "Air Distribution, Ductwork Design, and Industrial Exhaust Ventilation - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 1 Task 8 [L11 | PIPE | Air Conditioning and Ventilation]: HVAC System Configurations - Unitary, All-Air (CAV and VAV), and Chilled-Water Hydronics

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Power and Industrial Plant Engineering (PIPE)/Air Conditioning and Ventilation/HVAC System Configurations - Unitary, All-Air (CAV and VAV), and Chilled-Water Hydronics.md

Build an interactive lesson drill (`acv-hvac-system-configurations-unitary.drill.json`) for `Air Conditioning and Ventilation` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/air-conditioning-and-ventilation/acv-hvac-system-configurations-unitary.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "acv-hvac-system-configurations-unitary"`, `"title": "HVAC System Configurations - Unitary, All-Air (CAV and VAV), and Chilled-Water Hydronics"`, `"lesson": "HVAC System Configurations - Unitary, All-Air (CAV and VAV), and Chilled-Water Hydronics"`, `"subject": "Air Conditioning and Ventilation"`, `"reviewer": "HVAC System Configurations - Unitary, All-Air (CAV and VAV), and Chilled-Water Hydronics - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 1 Task 9 [L11 | MDSP | Manufacturing and Industrial Processes]: Non-Destructive Testing (NDT), Weld-Casting Inspection, and Metrology Quality Control

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Machine Design, Materials and Shop Practice (MDSP)/Manufacturing and Industrial Processes/Non-Destructive Testing (NDT), Weld-Casting Inspection, and Metrology Quality Control.md

Build an interactive lesson drill (`mfg-non-destructive-testing-ndt-weld.drill.json`) for `Manufacturing and Industrial Processes` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/manufacturing-and-industrial-processes/mfg-non-destructive-testing-ndt-weld.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "mfg-non-destructive-testing-ndt-weld"`, `"title": "Non-Destructive Testing (NDT), Weld-Casting Inspection, and Metrology Quality Control"`, `"lesson": "Non-Destructive Testing (NDT), Weld-Casting Inspection, and Metrology Quality Control"`, `"subject": "Manufacturing and Industrial Processes"`, `"reviewer": "Non-Destructive Testing (NDT), Weld-Casting Inspection, and Metrology Quality Control - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 1 Task 10 [L11 | MDSP | Manufacturing and Industrial Processes]: Powder Metallurgy, Polymer, and Composite Processing

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Machine Design, Materials and Shop Practice (MDSP)/Manufacturing and Industrial Processes/Powder Metallurgy, Polymer, and Composite Processing.md

Build an interactive lesson drill (`mfg-powder-metallurgy-polymer-and.drill.json`) for `Manufacturing and Industrial Processes` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/manufacturing-and-industrial-processes/mfg-powder-metallurgy-polymer-and.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "mfg-powder-metallurgy-polymer-and"`, `"title": "Powder Metallurgy, Polymer, and Composite Processing"`, `"lesson": "Powder Metallurgy, Polymer, and Composite Processing"`, `"subject": "Manufacturing and Industrial Processes"`, `"reviewer": "Powder Metallurgy, Polymer, and Composite Processing - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

## Wave 2 (Tasks 11 to 20)

### Wave 2 Task 1 [L11 | MDSP | Manufacturing and Industrial Processes]: Production Systems and Process Selection

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Machine Design, Materials and Shop Practice (MDSP)/Manufacturing and Industrial Processes/Production Systems and Process Selection.md

Build an interactive lesson drill (`mfg-production-systems-and-process.drill.json`) for `Manufacturing and Industrial Processes` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/manufacturing-and-industrial-processes/mfg-production-systems-and-process.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "mfg-production-systems-and-process"`, `"title": "Production Systems and Process Selection"`, `"lesson": "Production Systems and Process Selection"`, `"subject": "Manufacturing and Industrial Processes"`, `"reviewer": "Production Systems and Process Selection - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 2 Task 2 [L11 | MDSP | Mechanics of Deformable Bodies]: Stress and Strain Transformation

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Machine Design, Materials and Shop Practice (MDSP)/Mechanics of Deformable Bodies/Stress and Strain Transformation.md

Build an interactive lesson drill (`def-stress-and-strain-transformation.drill.json`) for `Mechanics of Deformable Bodies` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/mechanics-of-deformable-bodies/def-stress-and-strain-transformation.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "def-stress-and-strain-transformation"`, `"title": "Stress and Strain Transformation"`, `"lesson": "Stress and Strain Transformation"`, `"subject": "Mechanics of Deformable Bodies"`, `"reviewer": "Stress and Strain Transformation - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 2 Task 3 [L11 | PIPE | Refrigeration Systems]: Expansion Devices, Refrigerant Controls, Valves, and System Servicing

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Power and Industrial Plant Engineering (PIPE)/Refrigeration Systems/Expansion Devices, Refrigerant Controls, Valves, and System Servicing.md

Build an interactive lesson drill (`ref-expansion-devices-refrigerant.drill.json`) for `Refrigeration Systems` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/refrigeration-systems/ref-expansion-devices-refrigerant.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "ref-expansion-devices-refrigerant"`, `"title": "Expansion Devices, Refrigerant Controls, Valves, and System Servicing"`, `"lesson": "Expansion Devices, Refrigerant Controls, Valves, and System Servicing"`, `"subject": "Refrigeration Systems"`, `"reviewer": "Expansion Devices, Refrigerant Controls, Valves, and System Servicing - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 2 Task 4 [L11 | PIPE | Renewable Energy and Energy Management]: Solar energy engineering

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Power and Industrial Plant Engineering (PIPE)/Renewable Energy and Energy Management/Solar energy engineering.md

Build an interactive lesson drill (`re-solar-energy-engineering.drill.json`) for `Renewable Energy and Energy Management` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/renewable-energy-and-energy-management/re-solar-energy-engineering.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "re-solar-energy-engineering"`, `"title": "Solar energy engineering"`, `"lesson": "Solar energy engineering"`, `"subject": "Renewable Energy and Energy Management"`, `"reviewer": "Solar energy engineering - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 2 Task 5 [L11 | PIPE | Renewable Energy and Energy Management]: Wind energy engineering

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Power and Industrial Plant Engineering (PIPE)/Renewable Energy and Energy Management/Wind energy engineering.md

Build an interactive lesson drill (`re-wind-energy-engineering.drill.json`) for `Renewable Energy and Energy Management` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/renewable-energy-and-energy-management/re-wind-energy-engineering.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "re-wind-energy-engineering"`, `"title": "Wind energy engineering"`, `"lesson": "Wind energy engineering"`, `"subject": "Renewable Energy and Energy Management"`, `"reviewer": "Wind energy engineering - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 2 Task 6 [L11 | MDSP | Vibration Engineering]: Multi-DOF Modal Analysis, Tuned Vibration Absorbers, and Machinery Fault Diagnostics

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Machine Design, Materials and Shop Practice (MDSP)/Vibration Engineering/Multi-DOF Modal Analysis, Tuned Vibration Absorbers, and Machinery Fault Diagnostics.md

Build an interactive lesson drill (`vib-multi-dof-modal-analysis-tuned.drill.json`) for `Vibration Engineering` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/vibration-engineering/vib-multi-dof-modal-analysis-tuned.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "vib-multi-dof-modal-analysis-tuned"`, `"title": "Multi-DOF Modal Analysis, Tuned Vibration Absorbers, and Machinery Fault Diagnostics"`, `"lesson": "Multi-DOF Modal Analysis, Tuned Vibration Absorbers, and Machinery Fault Diagnostics"`, `"subject": "Vibration Engineering"`, `"reviewer": "Multi-DOF Modal Analysis, Tuned Vibration Absorbers, and Machinery Fault Diagnostics - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 2 Task 7 [L10 | PIPE | Air Conditioning and Ventilation]: Thermal Comfort, Indoor Air Quality, and Cooling-Heating Load Estimation

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Power and Industrial Plant Engineering (PIPE)/Air Conditioning and Ventilation/Thermal Comfort, Indoor Air Quality, and Cooling-Heating Load Estimation.md

Build an interactive lesson drill (`acv-thermal-comfort-indoor-air-quality.drill.json`) for `Air Conditioning and Ventilation` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/air-conditioning-and-ventilation/acv-thermal-comfort-indoor-air-quality.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "acv-thermal-comfort-indoor-air-quality"`, `"title": "Thermal Comfort, Indoor Air Quality, and Cooling-Heating Load Estimation"`, `"lesson": "Thermal Comfort, Indoor Air Quality, and Cooling-Heating Load Estimation"`, `"subject": "Air Conditioning and Ventilation"`, `"reviewer": "Thermal Comfort, Indoor Air Quality, and Cooling-Heating Load Estimation - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 2 Task 8 [L10 | PIPE | Instrumentation and Control]: Frequency-Domain Analysis - Bode Plots, Nyquist Stability, and State-Space Control

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Power and Industrial Plant Engineering (PIPE)/Instrumentation and Control/Frequency-Domain Analysis - Bode Plots, Nyquist Stability, and State-Space Control.md

Build an interactive lesson drill (`ctrl-frequency-domain-analysis-bode.drill.json`) for `Instrumentation and Control` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/instrumentation-and-control/ctrl-frequency-domain-analysis-bode.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "ctrl-frequency-domain-analysis-bode"`, `"title": "Frequency-Domain Analysis - Bode Plots, Nyquist Stability, and State-Space Control"`, `"lesson": "Frequency-Domain Analysis - Bode Plots, Nyquist Stability, and State-Space Control"`, `"subject": "Instrumentation and Control"`, `"reviewer": "Frequency-Domain Analysis - Bode Plots, Nyquist Stability, and State-Space Control - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 2 Task 9 [L10 | MDSP | Machine Shop Theory]: Drilling, Boring, Reaming, Shaping, Planing, and Broaching

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Machine Design, Materials and Shop Practice (MDSP)/Machine Shop Theory/Drilling, Boring, Reaming, Shaping, Planing, and Broaching.md

Build an interactive lesson drill (`mshop-drilling-boring-reaming-shaping.drill.json`) for `Machine Shop Theory` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/machine-shop-theory/mshop-drilling-boring-reaming-shaping.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "mshop-drilling-boring-reaming-shaping"`, `"title": "Drilling, Boring, Reaming, Shaping, Planing, and Broaching"`, `"lesson": "Drilling, Boring, Reaming, Shaping, Planing, and Broaching"`, `"subject": "Machine Shop Theory"`, `"reviewer": "Drilling, Boring, Reaming, Shaping, Planing, and Broaching - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 2 Task 10 [L10 | MDSP | Machine Shop Theory]: Lathe Construction, Turning Operations, Taper Turning, and Screw Thread Cutting

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Machine Design, Materials and Shop Practice (MDSP)/Machine Shop Theory/Lathe Construction, Turning Operations, Taper Turning, and Screw Thread Cutting.md

Build an interactive lesson drill (`mshop-lathe-construction-turning.drill.json`) for `Machine Shop Theory` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/machine-shop-theory/mshop-lathe-construction-turning.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "mshop-lathe-construction-turning"`, `"title": "Lathe Construction, Turning Operations, Taper Turning, and Screw Thread Cutting"`, `"lesson": "Lathe Construction, Turning Operations, Taper Turning, and Screw Thread Cutting"`, `"subject": "Machine Shop Theory"`, `"reviewer": "Lathe Construction, Turning Operations, Taper Turning, and Screw Thread Cutting - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

