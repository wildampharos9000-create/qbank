# Brief for qbank-checker helpers, Job 6 batches 4 to 7 (cloud, 2026-11-25)

You are in a cloud clone of the qbank repo (`/home/user/qbank`). The workbook, pick.py's work folders and apply_verdicts.py's check mode are NOT available here. Instead:

- Your page is `_CONTEXT/cloud-results/unchecked-pass/batch-N/page-P/cards.json` (all cards are UNCHECKED; `basis` holds what an earlier pass found). Work only on those cards and write only inside that page folder.
- Follow the verification skill (`.claude/skills/verification/SKILL.md`, `references/check-kinds.md`): question check first, then key check. All arithmetic in one `calc.py` in the page folder, one printed line per card you compute (value and option it matches). Python is `python3`.
- Look facts up on the web (WebSearch / WebFetch) and cite the source in basis. Prioritise cards you can settle by computation or a quick web lookup; do not spend long on cards that need a book table that is not online.
- Write `verdicts.txt` in the page folder in apply_verdicts.py's format (header of `.claude/skills/verification/scripts/apply_verdicts.py`): `@ <id exactly as in cards.json>`, `status:`, optional `key:`, `grade:`, `basis:` (one or two plain sentences, about 250 chars, no em dashes), optional `set Question:` / `set A:` ... / `set Answer text:` (Direct answer cards only), or `quarantine:`. A card with no block stays unchanged, so write blocks only for cards whose status, key or text you are changing. Never CONFIRMED on a guess. UNCHECKED with a basis that says the key is wrong is refused: that is UNKNOWN or a key change.
- Any change to stem or options needs corrected / rewritten / restored / completed / reworded / clarified in the grade. A key change: `key: X` and grade `checked` (the script adds "key changed").
- Write `notes.md` in the page folder: one short line per card with no block (why it stays UNCHECKED, what you searched).
- Never edit anything outside your page folder. Never read or print token or key files.

Reply in at most 12 lines: cards checked, CONFIRMED / key changed / text repaired / UNKNOWN / still UNCHECKED, each changed key or reworded stem (card id + what changed + one phrase why), any new check kind. No card text.
