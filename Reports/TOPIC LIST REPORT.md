# TOPIC LIST REPORT

Built 2026-07-11, revised same day (subtopic layer + reclassification pass). Every one of the **8,566 rows** across MATH / MD / PIPE Question Bank.xlsx now carries a `Topic` tag (column 14) AND a finer `Subtopic` tag (column 15, 280 subtopics), classified from stem+option content by the rules in `TOPIC RULES.json` (803 primary patterns + sweeper tier + 166 hand-classified rows).

**104 topics across 39 subject areas** (curriculum courses). In Obsidian: one note per topic (`<course>/Topics/<topic>.md`) listing its question refs as compact ranges, a `<course> - Topic List.md` master note per course (topics ordered basic -> applied), and `ME BOARDS - Master Topic Index.md` at the Mechanical Engineering root.

Questions per subject area:

| Subject area | Topics | Questions |
|---|---|---|
| Calculus 1 | 6 | 289 |
| Calculus 2 | 1 | 6 |
| Differential Equations | 1 | 3 |
| Advanced Mathematics for ME | 1 | 13 |
| Engineering Data Analysis | 1 | 31 |
| Chemistry for Engineers | 1 | 126 |
| Physics for Engineers 1 | 1 | 46 |
| Physics for Engineers 2 | 1 | 19 |
| Engineering Drawing | 1 | 4 |
| Statics of Rigid Bodies | 3 | 74 |
| Dynamics of Rigid Bodies | 3 | 40 |
| Vibration Engineering | 1 | 7 |
| Mechanics of Deformable Bodies | 4 | 126 |
| Materials Science and Engineering for ME | 4 | 429 |
| Basic Electrical Engineering | 1 | 88 |
| DC and AC Machinery | 2 | 114 |
| Basic Electronics | 1 | 13 |
| Control Engineering | 1 | 3 |
| Computer Fundamentals and Programming | 1 | 4 |
| Engineering Economics | 3 | 48 |
| Engineering Management | 1 | 14 |
| Thermodynamics 1 | 5 | 881 |
| Thermodynamics 2 | 2 | 180 |
| Combustion Engineering | 2 | 517 |
| Fluid Mechanics | 5 | 529 |
| Fluid Machineries | 3 | 396 |
| Heat Transfer | 3 | 278 |
| Refrigeration Systems | 6 | 896 |
| Air-conditioning and Ventilation Systems | 3 | 335 |
| Machine Elements | 2 | 62 |
| Machine Design 1 | 5 | 533 |
| Machine Design 2 | 7 | 491 |
| Workshop Theory and Practice | 1 | 66 |
| Machine Shop Theory | 3 | 454 |
| Manufacturing and Industrial Processes | 3 | 171 |
| Power Plant Design with Renewable Energy | 9 | 972 |
| Industrial Plant Engineering | 4 | 260 |
| Basic Occupational Safety and Health | 1 | 40 |
| ME Laws, Ethics, Codes and Standards | 1 | 8 |

## Notes & caveats
- Pre-calculus math (Algebra, Trig, Geometry, Sequences, Analytic geometry) has no course of its own in the curriculum, so it sits under **Calculus 1** as foundations; **Units & conversions** sits under Physics for Engineers 1. Easy to move if preferred.
- Each row carries exactly ONE topic + one subtopic (most specific match; stem is matched first, then answer text, then options - distractor options no longer steer the tag). Twins in different sheets land in the same topic.
- Within a topic, rows a rule can't split further carry subtopic `General` (~13% of rows); small topics (<40 questions) use the topic name as their subtopic.
- ~7% of rows were tagged by the broader sweeper tier - their placement is right at the course level but can be coarse at the topic level. Re-tagging after rule edits: `python tag_rows.py <workbook> 'TOPIC RULES.json'` (script bundled in the topic-list-builder skill), then regenerate notes with `build_notes.py`.
- To re-run after adding new questions: rerun the tagger (it only fills the Topic column), then regenerate the notes.
