# QBank skills — install bundle & status (2026-07-17)

These are UPDATED copies of the skills that maintain the ME-board question bank.
**Installing them is a manual step you do — I can't register skills into your app from
a session.** In the desktop app: Settings -> Capabilities (Skills), and for each folder
below add/replace the skill from its `SKILL.md` (copy the whole folder, scripts
included). Until you install them, your live skills are the OLD versions.

## What changed, per skill
- **answer-verification** — REWRITTEN. Iron Rule (no "verified" without a written
  receipt), audit-first workflow, stem-integrity gate, `qbank_lint.py` enforcement
  gate. + MANIFEST.md (literal checklist) + PROJECT-PROFILE.md. Scripts: qbank_audit,
  qbank_reflag, qbank_lint.
- **topic-tagging** — NEW skill. Closed list at the SUBJECT level, but EXTENSIBLE at
  topic/subtopic level: coin a new specific subtopic (or topic) under an existing
  parent instead of dumping in "General". Scripts: topic_vocab, topic_check (+ shared
  qbank_audit).
- **question-extraction** — UPDATED. Schema corrected 13 -> 15 columns (Topic +
  Subtopic, filled later by topic-tagging); added a Stem-integrity section + the
  stem-integrity addendum so truncated stems are caught at the source.
- **anki-deck-builder** — UPDATED (small). Now aware of the new `NEEDS REVIEW` / `dupe`
  statuses from the honest re-flag; includes needs-review cards tagged, excludes
  corrupted/dupe, status mapping matches the app.
- **primer-builder** — UNCHANGED. Already topic-aware and decoupled from the
  flag/verification mechanics; nothing this session affects it. Included here only so
  the bundle is complete.

## Shared scripts
`qbank_audit.py` (defect scan), `qbank_reflag.py` (honest bulk re-flag), `qbank_lint.py`
(verification gate), `topic_vocab.py` + `topic_check.py` (topic vocabulary + gate).
Need `openpyxl` (`pip install openpyxl`). Run directly from this folder anytime, e.g.
`python3 QBank App/skills/answer-verification/scripts/qbank_lint.py "<workbook folder>"`.
