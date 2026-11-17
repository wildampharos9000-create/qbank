# Helpers (subagents)

These are the helpers the main Claude session hands work to. Master copies live here; the working copies Claude Code reads are in `C:\Users\mqrkd\.claude\agents\`. After changing a file here, copy it there too (same as the skills).

The main session (Opus) plans, decides disputed points, applies changes to the master workbook one at a time, and updates the `_CONTEXT` records. Helpers do the long or repetitive parts in their own fresh context and send back a short report.

| Helper | Model, effort | Pipeline step | Writes |
|---|---|---|---|
| `qbank-sorter` | Haiku, low | 1. sort source files into review / lesson / mixed (runs `intake.py`) | `To extract\_READ\SORT.md` only |
| `qbank-mapper` | Sonnet, medium | 2. map subjects, topics, subtopics; topic-tagging decisions | map file, tag work folder (check only) |
| `qbank-extractor` | Sonnet, high | 3a. cards from one source file, keys solved | `cards.json` in a work folder (check only) |
| `qbank-checker` | Sonnet, high | key checks, one 40-card page | `verdicts.txt` in a work folder (check only) |
| `study-writer` | Sonnet, medium | 3b. reading packs, reviewers, formula sheets, drills | vault notes |
| `qbank-coder` | Sonnet, medium | app and tool changes | app code, tests |
| `qbank-runner` | Haiku, low | lint, build, tests, audits, counts, log reading | nothing |

Why these choices:
- Haiku for listing, running and counting: cheap, and the work needs no judgment.
- Sonnet for anything that solves, judges or writes at length. "High" effort only where a wrong answer reaches the bank (extracting and checking keys).
- No Opus helper. Opus is the main session; it reads every helper's short report, settles what helpers leave UNCHECKED, and does the writes. Giving helpers Opus would cost several times more for work Sonnet does well.
- Helpers never write the master workbook. Several can work at once (one per source file, page or lesson); the main session applies their results one after another, so the workbook is never written twice at the same moment and every change still gets its backup.
- Small, single jobs stay in the main session. A helper starts with an empty memory and has to read its files again, so it only pays off for long work or work that can run side by side.
