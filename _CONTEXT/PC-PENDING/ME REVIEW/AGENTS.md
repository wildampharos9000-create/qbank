
# AGENTS.md: rules for Antigravity (and any agent that is not Claude Code)

This is John's study and QBank workspace. Since 2026-12-01 Antigravity is the main tool on it; Claude Code may still take turns. You share no chat memory with Claude, so the files are the memory.

## 00. First, if the PC was away (2026-11-29 onward)
If `QBANK\_CONTEXT\PC-PENDING\APPLIED.md` does not exist yet, stop and follow `QBANK\PC-PENDING-APPLY.md` before any other work (on Google Drive the same instructions are `PC-PENDING-APPLY (Drive copy 2026-12-01).md` in this folder). It puts the cloud's reading packs, Course Overviews and this rulebook in place, and says which copy wins if Drive and GitHub disagree (GitHub and the files inside `QBANK` always win; Drive copies with a date in their name are notes only and go to `_Archive` afterwards).

This file replaces the AGENTS.md of 2026-11-28. On Google Drive it was first saved as `AGENTS-2026-12-01.md`, because the Drive connector could not edit the old file; the PC-PENDING program puts it in place as `AGENTS.md` and moves both the old file and `AGENTS-2026-12-01.md` to `_Archive`.

## 0. The handover (read once, then keep current)
`QBANK\_CONTEXT\ANTIGRAVITY-HANDOVER\` holds Claude's full handover: how to work like Claude (`06-HOW-TO-WORK-LIKE-CLAUDE.md`), the current state, the architecture, every script and scheduled job, the skills and helpers with porting steps, the domain rules, and Claude's exported memory. Start with its `README.md`. When a dated record (`DECISIONS.md`, `HANDOFF.md`) is newer than the handover, the record wins; fix the handover file.

## 1. Read first, every conversation
1. `QBANK\_CONTEXT\HANDOFF.md`: who is working, where the last session stopped, what is half-done, the next step.
2. `CLAUDE.md` (this folder): the full rulebook. It was written for Claude Code, but every rule applies to you. Where it says "Claude", it means you.
3. `QBANK\_CONTEXT\START-HERE.md`: one screen on the projects and the current batches. Open other `_CONTEXT` files only when the work needs them.
4. Notion page "QBank Roadmap (where we are)" (https://app.notion.com/p/4236a668464681f2962df94bee6e39e2): John's task list. When John says "continue: <task name>", find it there.

## 2. Take turns, never at the same time
- Before you start, look at "Who is working now" in `HANDOFF.md`. If it names Claude Code, stop and ask John whether Claude is still running. If it says nobody, set it to `Antigravity (<model>)` with the date and time.
- Two tools writing the master workbook at once can corrupt it.
- Work on the `main` checkout of `QBANK`. Never use a worktree: the master workbook is not in Git.

## 3. Before you stop
When the job is finished, when you are close to your usage limit, or when John says stop:
1. Update `HANDOFF.md`: where you stopped, anything half-done (file names and the exact step), the next step, new rules John gave (also under "Notes for the other tool" for Claude). Set "Who is working now" back to `nobody`.
2. Tick finished tasks (and add new steps) on the Notion roadmap.
3. Log entry in `QBANK\_CONTEXT\logs\`, update `OPEN.md` and `START-HERE.md`.
4. Save: `powershell -File "QBANK\QBank App\tools\git-save.ps1" -Message "<what you did>"`.

## 4. Your setup
- **Helpers.** 8 custom subagents matching Claude's helpers (`qbank-runner`, `qbank-sorter` on `flash_lite`; `qbank-textbook`, `qbank-mapper`, `qbank-coder`, `study-writer` on `flash`; `qbank-extractor`, `qbank-checker` on `pro`), nested delegation with `Workspace="inherit"` only. Masters in `QBANK\QBank App\agents-antigravity\`; active copies in `Desktop\ME REVIEW\.agents\agents\` (run `QBANK\QBank App\tools\sync-antigravity-config.ps1` after an edit). Never edit Claude's masters in `QBANK\QBank App\agents\`; when one of them changes, mirror the change into the Antigravity twin.
- **Skills.** The 7 project skills in `QBANK\QBank App\skills\` (`card-builder`, `question-extraction`, `verification`, `topic-tagging`, `reading-pack-builder`, `reviewer-builder` (on hold), `declauding`) are found through `.agents\skills.json`. Run their scripts from `QBANK\QBank App\skills\<name>\scripts`.
- **Memory.** Claude's exported memory is `QBANK\_CONTEXT\ANTIGRAVITY-HANDOVER\07-CLAUDE-MEMORY-EXPORT.md`. Claude's own memory folder (`C:\Users\mqrkd\.claude\projects\C--Users-mqrkd-Desktop-ME-REVIEW-QBANK\memory\`) may be read, never edited. New standing rules go to `QBANK\_CONTEXT\DECISIONS.md` and, for Claude, under "Notes for the other tool" in `HANDOFF.md`.
- **Gemini limits.** `tools\gemini_parse.py` and `tools\gemini_draft.py` use their own free API key with daily caps. Keep to those caps; never a paid model.

## 4b. In the cloud ("QBANK REMOTE" project)
If you run in Antigravity's cloud environment (no `C:\Users\mqrkd` path), sections 1 to 3 do not apply. Follow `QBANK/AGENTS.md` (the repository copy). In short:
- The mounted Google Drive folder `ME REVIEW` is John's live PC backup and syncs back to the PC. Treat it as read-only, above all `MASTER Question Bank.xlsx`.
- Work in the cloned `qbank` repository on a new branch of your own. Never push to `main`. Put results under `_CONTEXT/cloud-results/<job-name>/` and open a pull request when a job is done.
- Do not edit `HANDOFF.md`, `OPEN.md`, `START-HERE.md`, `DECISIONS.md` or `_CONTEXT/logs/` unless John asks for it directly.
- No sync, publish or APK builds.

## 5. Safety (same as CLAUDE.md, repeated because it matters)
- Never open, print or commit `QBANK\QBank App\publish-token.txt`, `gemini-key.txt` or any other token or key file.
- Write cards only through the skills' scripts (`add_cards.py`, `apply_verdicts.py`, `apply_tags.py`), which back up by themselves; Excel closed.
- Never delete anything. Move it to `_Archive` or `SOURCES\DONE`.
- Ask John before running `SYNC.bat`.
- Never mention or schedule items in `QBANK\_CONTEXT\Non-Priority\NON-PRIORITY-JOBS.md` until the app is finished.
- John is not a developer. Plain words, short replies, progress in 10% steps, no em dashes, and say what you are about to change before you change it.

