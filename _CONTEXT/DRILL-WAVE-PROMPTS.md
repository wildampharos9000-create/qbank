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

### Wave 1 Task 1 [L13 | MDSP | Manufacturing and Industrial Processes]: Design for Manufacturability and Assembly (DFMA) and Cost-Driven Process Tolerance (optional)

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

### Wave 1 Task 2 [L13 | MDSP | Manufacturing and Industrial Processes]: Semiconductor Wafer Microfabrication and Precision Cleanroom Manufacturing (optional)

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

### Wave 1 Task 3 [L13 | MDSP | Mechanics of Deformable Bodies]: Contact Mechanics (Hertzian Stress), Plastic Hinge Limit Analysis, and Viscoelastic Creep (optional)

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

### Wave 1 Task 4 [L13 | PIPE | Renewable Energy and Energy Management]: Microgrid Dispatch Optimization, Net Metering, and Philippine WESM Market Operations (optional)

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Power and Industrial Plant Engineering (PIPE)/Renewable Energy and Energy Management/Microgrid Dispatch Optimization, Net Metering, and Philippine WESM Market Operations (optional).md

Build an interactive lesson drill (`re-microgrid-dispatch-optimization-net.drill.json`) for `Renewable Energy and Energy Management` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/renewable-energy-and-energy-management/re-microgrid-dispatch-optimization-net.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "re-microgrid-dispatch-optimization-net"`, `"title": "Microgrid Dispatch Optimization, Net Metering, and Philippine WESM Market Operations (optional)"`, `"lesson": "Microgrid Dispatch Optimization, Net Metering, and Philippine WESM Market Operations (optional)"`, `"subject": "Renewable Energy and Energy Management"`, `"reviewer": "Microgrid Dispatch Optimization, Net Metering, and Philippine WESM Market Operations - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 1 Task 5 [L12 | PIPE | Air Conditioning and Ventilation]: Cleanroom HVAC, Hospital Isolation Pressurization, and HEPA Filtration (optional)

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Power and Industrial Plant Engineering (PIPE)/Air Conditioning and Ventilation/Cleanroom HVAC, Hospital Isolation Pressurization, and HEPA Filtration (optional).md

Build an interactive lesson drill (`acv-cleanroom-hvac-hospital-isolation.drill.json`) for `Air Conditioning and Ventilation` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/air-conditioning-and-ventilation/acv-cleanroom-hvac-hospital-isolation.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "acv-cleanroom-hvac-hospital-isolation"`, `"title": "Cleanroom HVAC, Hospital Isolation Pressurization, and HEPA Filtration (optional)"`, `"lesson": "Cleanroom HVAC, Hospital Isolation Pressurization, and HEPA Filtration (optional)"`, `"subject": "Air Conditioning and Ventilation"`, `"reviewer": "Cleanroom HVAC, Hospital Isolation Pressurization, and HEPA Filtration - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 1 Task 6 [L12 | PIPE | Air Conditioning and Ventilation]: Desiccant Dehumidification, Chilled Beams, and District Cooling Plants (optional)

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Power and Industrial Plant Engineering (PIPE)/Air Conditioning and Ventilation/Desiccant Dehumidification, Chilled Beams, and District Cooling Plants (optional).md

Build an interactive lesson drill (`acv-desiccant-dehumidification-chilled.drill.json`) for `Air Conditioning and Ventilation` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/air-conditioning-and-ventilation/acv-desiccant-dehumidification-chilled.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "acv-desiccant-dehumidification-chilled"`, `"title": "Desiccant Dehumidification, Chilled Beams, and District Cooling Plants (optional)"`, `"lesson": "Desiccant Dehumidification, Chilled Beams, and District Cooling Plants (optional)"`, `"subject": "Air Conditioning and Ventilation"`, `"reviewer": "Desiccant Dehumidification, Chilled Beams, and District Cooling Plants - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 1 Task 7 [L12 | MDSP | Vibration Engineering]: Experimental Modal Testing, Accelerometer Signal Processing, and Acoustic Emissions (optional)

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Machine Design, Materials and Shop Practice (MDSP)/Vibration Engineering/Experimental Modal Testing, Accelerometer Signal Processing, and Acoustic Emissions (optional).md

Build an interactive lesson drill (`vib-experimental-modal-testing.drill.json`) for `Vibration Engineering` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/vibration-engineering/vib-experimental-modal-testing.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "vib-experimental-modal-testing"`, `"title": "Experimental Modal Testing, Accelerometer Signal Processing, and Acoustic Emissions (optional)"`, `"lesson": "Experimental Modal Testing, Accelerometer Signal Processing, and Acoustic Emissions (optional)"`, `"subject": "Vibration Engineering"`, `"reviewer": "Experimental Modal Testing, Accelerometer Signal Processing, and Acoustic Emissions - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 1 Task 8 [L12 | MDSP | Vibration Engineering]: Rotordynamics, Campbell Diagrams, and Oil-Whip Instability (optional)

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Machine Design, Materials and Shop Practice (MDSP)/Vibration Engineering/Rotordynamics, Campbell Diagrams, and Oil-Whip Instability (optional).md

Build an interactive lesson drill (`vib-rotordynamics-campbell-diagrams-and.drill.json`) for `Vibration Engineering` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/vibration-engineering/vib-rotordynamics-campbell-diagrams-and.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "vib-rotordynamics-campbell-diagrams-and"`, `"title": "Rotordynamics, Campbell Diagrams, and Oil-Whip Instability (optional)"`, `"lesson": "Rotordynamics, Campbell Diagrams, and Oil-Whip Instability (optional)"`, `"subject": "Vibration Engineering"`, `"reviewer": "Rotordynamics, Campbell Diagrams, and Oil-Whip Instability - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 1 Task 9 [L11 | PIPE | Instrumentation and Control]: Model Predictive Control (MPC), Cascade Loops, and Feedforward Boiler Control (optional)

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Power and Industrial Plant Engineering (PIPE)/Instrumentation and Control/Model Predictive Control (MPC), Cascade Loops, and Feedforward Boiler Control (optional).md

Build an interactive lesson drill (`ctrl-model-predictive-control-mpc.drill.json`) for `Instrumentation and Control` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/instrumentation-and-control/ctrl-model-predictive-control-mpc.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "ctrl-model-predictive-control-mpc"`, `"title": "Model Predictive Control (MPC), Cascade Loops, and Feedforward Boiler Control (optional)"`, `"lesson": "Model Predictive Control (MPC), Cascade Loops, and Feedforward Boiler Control (optional)"`, `"subject": "Instrumentation and Control"`, `"reviewer": "Model Predictive Control (MPC), Cascade Loops, and Feedforward Boiler Control - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 1 Task 10 [L11 | MDSP | Machine Shop Theory]: Multi-Axis CAM Toolpaths, High-Speed Machining, and Chatter Suppression (optional)

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Machine Design, Materials and Shop Practice (MDSP)/Machine Shop Theory/Multi-Axis CAM Toolpaths, High-Speed Machining, and Chatter Suppression (optional).md

Build an interactive lesson drill (`mshop-multi-axis-cam-toolpaths-high-speed.drill.json`) for `Machine Shop Theory` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/machine-shop-theory/mshop-multi-axis-cam-toolpaths-high-speed.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "mshop-multi-axis-cam-toolpaths-high-speed"`, `"title": "Multi-Axis CAM Toolpaths, High-Speed Machining, and Chatter Suppression (optional)"`, `"lesson": "Multi-Axis CAM Toolpaths, High-Speed Machining, and Chatter Suppression (optional)"`, `"subject": "Machine Shop Theory"`, `"reviewer": "Multi-Axis CAM Toolpaths, High-Speed Machining, and Chatter Suppression - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

## Wave 2 (Tasks 11 to 20)

### Wave 2 Task 1 [L11 | MDSP | Materials Science and Engineering]: Fractography, Metallographic Failure Analysis, and Creep-Rupture Life (optional)

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Machine Design, Materials and Shop Practice (MDSP)/Materials Science and Engineering/Fractography, Metallographic Failure Analysis, and Creep-Rupture Life (optional).md

Build an interactive lesson drill (`mat-fractography-metallographic-failure.drill.json`) for `Materials Science and Engineering` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/materials-science-and-engineering/mat-fractography-metallographic-failure.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "mat-fractography-metallographic-failure"`, `"title": "Fractography, Metallographic Failure Analysis, and Creep-Rupture Life (optional)"`, `"lesson": "Fractography, Metallographic Failure Analysis, and Creep-Rupture Life (optional)"`, `"subject": "Materials Science and Engineering"`, `"reviewer": "Fractography, Metallographic Failure Analysis, and Creep-Rupture Life - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 2 Task 2 [L11 | MDSP | Materials Science and Engineering]: Shape-Memory Alloys, Superalloys, and Nanostructured Coatings (optional)

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Machine Design, Materials and Shop Practice (MDSP)/Materials Science and Engineering/Shape-Memory Alloys, Superalloys, and Nanostructured Coatings (optional).md

Build an interactive lesson drill (`mat-shape-memory-alloys-superalloys-and.drill.json`) for `Materials Science and Engineering` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/materials-science-and-engineering/mat-shape-memory-alloys-superalloys-and.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "mat-shape-memory-alloys-superalloys-and"`, `"title": "Shape-Memory Alloys, Superalloys, and Nanostructured Coatings (optional)"`, `"lesson": "Shape-Memory Alloys, Superalloys, and Nanostructured Coatings (optional)"`, `"subject": "Materials Science and Engineering"`, `"reviewer": "Shape-Memory Alloys, Superalloys, and Nanostructured Coatings - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 2 Task 3 [L11 | PIPE | Refrigeration Systems]: Cryogenics, Claude-Linde Gas Liquefaction, and Air Separation Plants (optional)

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Power and Industrial Plant Engineering (PIPE)/Refrigeration Systems/Cryogenics, Claude-Linde Gas Liquefaction, and Air Separation Plants (optional).md

Build an interactive lesson drill (`ref-cryogenics-claude-linde-gas.drill.json`) for `Refrigeration Systems` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/refrigeration-systems/ref-cryogenics-claude-linde-gas.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "ref-cryogenics-claude-linde-gas"`, `"title": "Cryogenics, Claude-Linde Gas Liquefaction, and Air Separation Plants (optional)"`, `"lesson": "Cryogenics, Claude-Linde Gas Liquefaction, and Air Separation Plants (optional)"`, `"subject": "Refrigeration Systems"`, `"reviewer": "Cryogenics, Claude-Linde Gas Liquefaction, and Air Separation Plants - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 2 Task 4 [L11 | PIPE | Refrigeration Systems]: Transcritical CO2 (R-744) and Industrial Ammonia Booster Systems (optional)

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Power and Industrial Plant Engineering (PIPE)/Refrigeration Systems/Transcritical CO2 (R-744) and Industrial Ammonia Booster Systems (optional).md

Build an interactive lesson drill (`ref-transcritical-co2-r-744-and.drill.json`) for `Refrigeration Systems` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/refrigeration-systems/ref-transcritical-co2-r-744-and.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "ref-transcritical-co2-r-744-and"`, `"title": "Transcritical CO2 (R-744) and Industrial Ammonia Booster Systems (optional)"`, `"lesson": "Transcritical CO2 (R-744) and Industrial Ammonia Booster Systems (optional)"`, `"subject": "Refrigeration Systems"`, `"reviewer": "Transcritical CO2 (R-744) and Industrial Ammonia Booster Systems - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 2 Task 5 [L10 | PIPE | Fluid Machineries]: Pump and Fan Acceptance Testing (HI and AMCA Standards) and Troubleshooting (optional)

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Power and Industrial Plant Engineering (PIPE)/Fluid Machineries/Pump and Fan Acceptance Testing (HI and AMCA Standards) and Troubleshooting (optional).md

Build an interactive lesson drill (`fmach-pump-and-fan-acceptance-testing-hi.drill.json`) for `Fluid Machineries` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/fluid-machineries/fmach-pump-and-fan-acceptance-testing-hi.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "fmach-pump-and-fan-acceptance-testing-hi"`, `"title": "Pump and Fan Acceptance Testing (HI and AMCA Standards) and Troubleshooting (optional)"`, `"lesson": "Pump and Fan Acceptance Testing (HI and AMCA Standards) and Troubleshooting (optional)"`, `"subject": "Fluid Machineries"`, `"reviewer": "Pump and Fan Acceptance Testing (HI and AMCA Standards) and Troubleshooting - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 2 Task 6 [L10 | PIPE | Heat Transfer]: Heat Pipes, Vapor Chambers, and Electronics Thermal Management (optional)

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Power and Industrial Plant Engineering (PIPE)/Heat Transfer/Heat Pipes, Vapor Chambers, and Electronics Thermal Management (optional).md

Build an interactive lesson drill (`ht-heat-pipes-vapor-chambers-and.drill.json`) for `Heat Transfer` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/heat-transfer/ht-heat-pipes-vapor-chambers-and.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "ht-heat-pipes-vapor-chambers-and"`, `"title": "Heat Pipes, Vapor Chambers, and Electronics Thermal Management (optional)"`, `"lesson": "Heat Pipes, Vapor Chambers, and Electronics Thermal Management (optional)"`, `"subject": "Heat Transfer"`, `"reviewer": "Heat Pipes, Vapor Chambers, and Electronics Thermal Management - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 2 Task 7 [L10 | PIPE | Heat Transfer]: Pinch Analysis and Heat Exchanger Network Synthesis (optional)

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Power and Industrial Plant Engineering (PIPE)/Heat Transfer/Pinch Analysis and Heat Exchanger Network Synthesis (optional).md

Build an interactive lesson drill (`ht-pinch-analysis-and-heat-exchanger.drill.json`) for `Heat Transfer` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/heat-transfer/ht-pinch-analysis-and-heat-exchanger.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "ht-pinch-analysis-and-heat-exchanger"`, `"title": "Pinch Analysis and Heat Exchanger Network Synthesis (optional)"`, `"lesson": "Pinch Analysis and Heat Exchanger Network Synthesis (optional)"`, `"subject": "Heat Transfer"`, `"reviewer": "Pinch Analysis and Heat Exchanger Network Synthesis - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 2 Task 8 [L10 | PIPE | Instrumentation and Control]: Distributed Control Systems (DCS), Industrial SCADA, and Safety Instrumented Systems (optional)

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Power and Industrial Plant Engineering (PIPE)/Instrumentation and Control/Distributed Control Systems (DCS), Industrial SCADA, and Safety Instrumented Systems (optional).md

Build an interactive lesson drill (`ctrl-distributed-control-systems-dcs.drill.json`) for `Instrumentation and Control` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/instrumentation-and-control/ctrl-distributed-control-systems-dcs.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "ctrl-distributed-control-systems-dcs"`, `"title": "Distributed Control Systems (DCS), Industrial SCADA, and Safety Instrumented Systems (optional)"`, `"lesson": "Distributed Control Systems (DCS), Industrial SCADA, and Safety Instrumented Systems (optional)"`, `"subject": "Instrumentation and Control"`, `"reviewer": "Distributed Control Systems (DCS), Industrial SCADA, and Safety Instrumented Systems - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 2 Task 9 [L10 | MDSP | Mechanics of Deformable Bodies]: Curved Beams, Unsymmetric Bending, and Shear Center of Thin-Walled Sections (optional)

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Machine Design, Materials and Shop Practice (MDSP)/Mechanics of Deformable Bodies/Curved Beams, Unsymmetric Bending, and Shear Center of Thin-Walled Sections (optional).md

Build an interactive lesson drill (`def-curved-beams-unsymmetric-bending.drill.json`) for `Mechanics of Deformable Bodies` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/mechanics-of-deformable-bodies/def-curved-beams-unsymmetric-bending.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "def-curved-beams-unsymmetric-bending"`, `"title": "Curved Beams, Unsymmetric Bending, and Shear Center of Thin-Walled Sections (optional)"`, `"lesson": "Curved Beams, Unsymmetric Bending, and Shear Center of Thin-Walled Sections (optional)"`, `"subject": "Mechanics of Deformable Bodies"`, `"reviewer": "Curved Beams, Unsymmetric Bending, and Shear Center of Thin-Walled Sections - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

### Wave 2 Task 10 [L10 | MDSP | Mechatronics Engineering]: Machine Vision, Edge AI Inspection, and Collaborative Robotics (Cobots) (optional)

```text
Invoke /qbank-assistant and /drill-builder.

Read ONLY this reading pack from Google Drive (read-only):
My Drive/ME REVIEW/READINGS/Machine Design, Materials and Shop Practice (MDSP)/Mechatronics Engineering/Machine Vision, Edge AI Inspection, and Collaborative Robotics (Cobots) (optional).md

Build an interactive lesson drill (`mech-machine-vision-edge-ai-inspection.drill.json`) for `Mechatronics Engineering` and save it to:
My Drive/ME REVIEW/GEMINI-OUT/drills/mechatronics-engineering/mech-machine-vision-edge-ai-inspection.drill.json
(plus a short `handoff.md` in the same folder).

Requirements:
- Exact JSON top-level fields: `"id": "mech-machine-vision-edge-ai-inspection"`, `"title": "Machine Vision, Edge AI Inspection, and Collaborative Robotics (Cobots) (optional)"`, `"lesson": "Machine Vision, Edge AI Inspection, and Collaborative Robotics (Cobots) (optional)"`, `"subject": "Mechatronics Engineering"`, `"reviewer": "Machine Vision, Edge AI Inspection, and Collaborative Robotics (Cobots) - Reviewer"`, `"solvingGuide": "..."`, `"sections": [...]`.
- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).
- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).
- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\(` or `\[`), and use zero em dashes.
- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).
- Never edit READINGS/ or QBANK/ directly.
```

