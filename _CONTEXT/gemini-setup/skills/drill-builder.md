---
name: drill-builder
description: Build an interactive lesson drill (.drill.json) for John's QBank app distilled from an existing reading pack in My Drive/ME REVIEW/READINGS/. Produces formulas from memory, realistic randomized numeric problems checked in Python, terms, and theory checks matching the exact schema used by QBank App/web/js/drill.js and the native Android app (qbank-aistudio).
---

> **Gemini Chat Handoff:** Gemini Chat note: Active across all 42 board subjects (2026-12-23). Read ONLY the assigned reading pack from `ME REVIEW/READINGS/` (read-only), build `<id>.drill.json` matching `drill.js` and `DrillSyncNormalizer.kt`, verify 300 random draws per numeric problem in Python, keep `_` subscripts (never `*`), and save `<id>.drill.json` + `handoff.md` into `ME REVIEW/GEMINI-OUT/drills/<course-slug>/` for `QBANK REMOTE` to run `drill_check.js` and publish.

# Drill Builder

A lesson drill (`<id>.drill.json`) powers the interactive **Drill** tab in John's QBank phone app. Every drill pairs directly with one finished reading pack in `My Drive/ME REVIEW/READINGS/` (and its matching Exam Reviewer in `QBank App/study/`).

When run in Gemini Chat connected to Google Drive, read only the assigned reading pack in `My Drive/ME REVIEW/READINGS/` (read-only), verify every numeric problem in Python with 300 random draws, and drop outputs into `My Drive/ME REVIEW/GEMINI-OUT/drills/<course-slug>/`. Never edit `READINGS/` or `QBANK/` directly.

## 1. Deliverables per Reading Pack

Save both files inside `My Drive/ME REVIEW/GEMINI-OUT/drills/<course-slug>/`:
1. `<id>.drill.json`: exact filename using the assigned `Drill ID` from `_CONTEXT/DRILL-QUEUE.md`.
2. `handoff.md`: short log naming the source reading pack path, drill id, item counts per section, Python worked-example check result, and 300-draw simulation summary.

If generating multiple drills in one session, use one uniquely named `<id>.drill.json` per pack and append to `handoff.md`.

## 2. Exact JSON Schema (Required by `drill.js` and `DrillSyncNormalizer.kt`)

```json
{
  "id": "thermo1-ideal-gases",
  "title": "Ideal Gases and Specific Heats",
  "lesson": "Ideal Gases and Specific Heats",
  "subject": "Thermodynamics 1",
  "reviewer": "Ideal Gases and Specific Heats - Reviewer",
  "solvingGuide": "## Spot it\n...\n\n## 3-Minute Steps\n1. ...\n\n## Traps\n- ...\n\n## Sanity check\n- ...",
  "sections": [
    { "title": "Formulas from memory", "items": [ ... ] },
    { "title": "Problems with fresh numbers", "items": [ ... ] },
    { "title": "Terms", "items": [ ... ] },
    { "title": "Theory check", "items": [ ... ] }
  ]
}
```

### Top-Level Field Rules
- `id`: exact lowercase slug assigned in `_CONTEXT/DRILL-QUEUE.md` (matches filename `<id>.drill.json`). Never change an existing id.
- `title`: exact reading pack title (without `.md`).
- `lesson`: exact reading pack title (without `.md`).
- `subject`: exact course folder name (matching `READINGS/` and `TOPIC OUTLINE.md`).
- `reviewer`: `<Pack Title without " (optional)"> - Reviewer` (matching the existing Exam Reviewer note).
- `solvingGuide`: concise Under-3-Minute markdown summary distilled from the pack's `## Board-Exam Solving Guide (Under 3 Minutes)` (or concise Spot it, 3-Minute Steps, Traps, Sanity check). Keep it short and practical.
- `sections`: exact 4 sections in this order:
  1. `"Formulas from memory"` (6 to 14 `recall` items)
  2. `"Problems with fresh numbers"` (5 to 8 `numeric` items; for purely qualitative law/ethics/management lessons with almost no calculations, write 2 to 5 realistic numeric items if formulas exist, or explain in `handoff.md` why fewer apply)
  3. `"Terms"` (8 to 12 `recall` items)
  4. `"Theory check"` (6 to 10 `recall` items)

## 3. Item Formats

### Recall Item (`Formulas from memory`, `Terms`, `Theory check`)
```json
{
  "id": "IG1F1",
  "type": "recall",
  "ask": "Ideal gas equation of state on a mass basis (with gas constant $R$)",
  "reveal": "$$PV = mRT$$ with $P$ in kPa, $V$ in $\\text{m}^3$, $m$ in kg, $R$ in $\\text{kJ/(kg}\\cdot\\text{K)}$, and $T$ in K."
}
```
- Every item `id` must be unique within the file. Use a short topic prefix plus section letter: `F1..Fn` (formulas), `P1..Pn` (numeric problems), `T1..Tn` (terms), `C1..Cn` (theory checks).
- `ask`: short, crisp prompt asking one specific formula, term, or concept check.
- `reveal`: exact equation or one-to-two-sentence direct answer with units where relevant.

### Numeric Item (`Problems with fresh numbers`)
```json
{
  "id": "IG1P1",
  "type": "numeric",
  "vars": {
    "m": { "min": 1.5, "max": 8.0, "step": 0.5 },
    "T1": { "min": 290, "max": 360, "step": 10 },
    "P1": { "pick": [100, 120, 150, 200, 250] }
  },
  "calc": {
    "R": "0.287",
    "V1": "m*R*T1/P1"
  },
  "ensure": [
    "V1 > 0.2",
    "V1 < 50"
  ],
  "stem": "A rigid tank holds {{m:1}} kg of air ($R = 0.287$ kJ/(kg·K)) at {{P1}} kPa and {{T1}} K.",
  "parts": [
    {
      "ask": "Find the volume of the tank in $\\text{m}^3$.",
      "hint": "$V = mRT/P$",
      "work": "$V = ({{m:1}})(0.287)({{T1}})/({{P1}}) = {{V1:3}}\\text{ m}^3$",
      "answers": [
        { "label": "V", "value": "V1", "unit": "m^3", "dp": 3 }
      ]
    }
  ]
}
```
- `vars`: each entry uses either `{"pick": [...]}` OR `{"min": a, "max": b, "step": s}`.
- `calc`: expressions evaluated in order. Variables can reference earlier `vars` and earlier `calc` keys.
- `ensure`: array of boolean conditions that must ALL be true. The engine redraws up to 200 times until they pass. Use `ensure` to enforce physical validity (positive lengths/pressures, efficiency between 0 and 100%, real square roots, no division by zero).
- `stem`, `hint`, `work`: use `{{varName}}` or `{{varName:dp}}` to insert drawn or calculated values. After drawing numbers, zero raw `{{` placeholders may remain.
- `parts`: 1 to 3 parts per problem. Each part has `ask`, `hint`, `work` (showing substitution with units), and `answers` (1 to 3 items).
- `answers` entry: `{"label": "V", "value": "V1", "unit": "m^3", "dp": 3}`.
  - `value` must be a string naming a `calc` key (preferred) or a valid expression string.
  - Set `"neg": true` on any answer that can be negative (for example, net work out/in sign conventions, temperature drop, heat rejected, phase angle, gage vacuum, deflection, or negative roots).
  - Never include raw units inside `value`; put units in `"unit"`.

## 4. Allowed Expression Language (for `calc` and `ensure`)

Use **only** the expressions supported by `QBank App/web/js/drill.js` and all installed Android APKs:
- Operators: `+ - * / ^ ( )` (and comparisons `< <= > >=` in `ensure`).
- In `ensure`, write each condition as its own separate string in the `ensure` array (avoid `&&`). Write inequality `a != b` as `abs(a - b) > 1e-9`, equality `a == b` as `abs(a - b) < 1e-9`, and `A || B` as `max(A, B) > 0` so drills run on older installed Android APKs without needing an engine update.
- Constants: `pi`.
- Functions: `sqrt`, `ln`, `log`, `exp`, `abs`, `min`, `max`, `round(x, dp)`, `sin`, `cos`, `tan` (radians), `sind`, `cosd`, `tand` (degrees), `asin`, `acos`, `atan`.
- **Forbidden:** Python-only syntax like `**`, `math.sqrt`, `math.pi`, `and`/`or`, ternary expressions, lists, or string methods.

## 5. Math, JSON, and Quality Rules

1. **Valid JSON escaping:** Escape every LaTeX backslash inside JSON strings as `\\` (for example, `"\\frac{a}{b}"`, `"\\text{kPa}"`, `"\\Delta T"`). Validate with `json.loads()` in Python before finishing.
2. **LaTeX subscripts:** Always use `_` (never `*`) for subscripts inside `$...$` and `$$...$$` (write `M_{\\text{air}}`, `\\log_{10}`, `T_1`, never `M*{\\text{air}}` or `\\log*{10}`).
3. **Math delimiters:** Use `$...$` and `$$...$$` only. Never use `\\(...\\)` or `\\[...\\]`.
4. **Plain prose, no em dashes:** Use commas, colons, or parentheses instead of em dashes. Avoid production self-talk (never mention Gemini, OCR, tokens, or the question bank).
5. **Realistic engineering numbers:** Match real equipment/plant/material ranges from the reading pack (standard shaft sizes, allowable stresses, realistic efficiencies, standard steam/gas states).
6. **Worked-example parity:** Every numeric problem formula must reproduce the reading pack's worked example when plugged in with the pack's own numbers.

## 6. Mandatory Python Verification Before Saving

When Python / Code Execution is available, always run a quick checker script before writing the final files:
1. Confirm valid JSON, exact required keys, exact filename `<id>.drill.json`, and unique item IDs.
2. Check zero corrupted `*` subscripts in `$...$`/`$$...$$` (no `M*{` or `\log*{` or `x*1`) and zero `\(` or `\[` delimiters.
3. Verify each numeric item reproduces the reading pack's worked example.
4. Simulate **300 random draws** per numeric item:
   - At least 10 distinct answers (`distinct300 >= 10`) when using ranges/lists.
   - All calculated values and final answers are finite numbers (no `NaN`, `inf`, or division by zero).
   - `ensure` conditions succeed comfortably (never exhausting 200 tries).
   - Zero unresolved `{{placeholder}}` markers remain after substitution.

If `QBANK REMOTE` receives a batch from Gemini Chat, it will re-run `node "QBank App/skills/reviewer-builder/scripts/drill_check.js" --draws 300`, generate the `* - Drill.md` companion, link `drill: <id>` in the matching Reviewer, and publish to John's phone.
