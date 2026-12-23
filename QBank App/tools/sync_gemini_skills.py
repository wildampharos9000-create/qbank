#!/usr/bin/env python3
"""Package all QBank project skills into Gemini-Chat-ready .md and .zip copies.

Master sources:
  - QBank App/skills/<skill>/SKILL.md (+ references/, excluding scripts/__pycache__)
  - QBank App/skills/gemini-web-skills/*.md

Output (overwritten cleanly each run):
  - _CONTEXT/gemini-setup/skills/<skill>.md        single-file Gemini-ready copy
  - _CONTEXT/gemini-setup/skills/zips/<skill>.zip  installable zip bundle for Gemini Skills
"""
import os
import shutil
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.dirname(HERE)
QBANK = os.path.dirname(APP)
SKILLS_SRC = os.path.join(APP, 'skills')
WEB_SKILLS_SRC = os.path.join(SKILLS_SRC, 'gemini-web-skills')
OUT_DIR = os.path.join(QBANK, '_CONTEXT', 'gemini-setup', 'skills')
ZIP_DIR = os.path.join(OUT_DIR, 'zips')

GEMINI_ADAPTER_NOTE = {
    'reading-pack-builder': (
        'Gemini Chat note: Do not run local PC shell scripts. Read sources from `ME REVIEW/SOURCES/`, '
        'check prerequisites in `ME REVIEW/READINGS/Topic Web Roadmap.md` and `ME REVIEW/QBANK/TOPIC WEB.md`, '
        'apply a targeted declauding pass, and drop outputs in `ME REVIEW/GEMINI-OUT/reading-packs/<course-slug>/` '
        '(plus optional `.drill.json` for the 4 priority courses only). `QBANK REMOTE` will run `pack_lint.py`, '
        '`declaude_lint.py`, `drill_check.js`, and `.webp` conversion.'
    ),
    'reading-pack-retrofit': (
        'Gemini Chat note: Read the existing pack from `ME REVIEW/READINGS/` (read-only), upgrade it to the '
        'Axler + Physical-First + Topic Web standard, and drop the upgraded pack in '
        '`ME REVIEW/GEMINI-OUT/reading-packs/<course-slug>/` for `QBANK REMOTE` to lint and file.'
    ),
    'reading-pack-review': (
        'Gemini Chat note: Audit drafted packs in `ME REVIEW/GEMINI-OUT/reading-packs/` (or `05-DRAFTS/`) '
        'against Topic Web alignment, Axler + Physical-First prose, worked-example math (use Python / Code '
        'Execution when available), and declauding rules; drop the corrected pack and review report into '
        '`ME REVIEW/GEMINI-OUT/reading-packs/<course-slug>/` for `QBANK REMOTE`.'
    ),
    'declauding': (
        'Gemini Chat note: Run this prose pass on every reading pack, guide, or report before saving it to '
        '`ME REVIEW/GEMINI-OUT/`. Apply targeted edits; never drop technical claims or use em dashes.'
    ),
    'card-builder': (
        'Gemini Chat note: Do not run `add_cards.py` or edit `MASTER Question Bank.xlsx`. Output checked cards '
        'as JSON into `ME REVIEW/GEMINI-OUT/cards/<batch-id>/cards.json` (plus `summary.md`) for `QBANK REMOTE`.'
    ),
    'question-extraction': (
        'Gemini Chat note: Do not run `intake.py` or `add_cards.py`. Read sources directly from '
        '`ME REVIEW/SOURCES/` (read-only), solve and verify every key, and output checked cards to '
        '`ME REVIEW/GEMINI-OUT/cards/<batch-id>/cards.json` + `summary.md` for `QBANK REMOTE`.'
    ),
    'verification': (
        'Gemini Chat note: Do not run `apply_verdicts.py` or edit `MASTER Question Bank.xlsx`. Check question '
        'soundness first, then verify the key independently, and output `verdicts.txt` + `summary.md` to '
        '`ME REVIEW/GEMINI-OUT/verdicts/<batch-id>/` for `QBANK REMOTE`.'
    ),
    'topic-tagging': (
        'Gemini Chat note: Do not run `apply_tags.py` or edit `MASTER Question Bank.xlsx`. File cards using '
        'exact 4-level names from `ME REVIEW/QBANK/TOPIC OUTLINE.md` and output decisions to '
        '`ME REVIEW/GEMINI-OUT/verdicts/<batch-id>/` for `QBANK REMOTE`.'
    ),
    'reviewer-builder': (
        'Gemini Chat note: Active (hold lifted 2026-12-18). Distill short exam-focused reviewers (500 to 1,700 words) '
        'from existing reading packs in `ME REVIEW/READINGS/` (read-only), reuse their `.webp` diagrams (width 420), '
        'check every worked number in Python, run a targeted `declauding` pass, and drop `<Title> - Reviewer.md` + '
        '`handoff.md` into `ME REVIEW/GEMINI-OUT/reviewers/<course-slug>/` for `QBANK REMOTE` to lint and file.'
    ),
    'drill-builder': (
        'Gemini Chat note: Active across all 42 board subjects (2026-12-23). Read ONLY the assigned reading pack '
        'from `ME REVIEW/READINGS/` (read-only), build `<id>.drill.json` matching `drill.js` and `DrillSyncNormalizer.kt`, '
        'verify 300 random draws per numeric problem in Python, keep `_` subscripts (never `*`), and save `<id>.drill.json` + '
        '`handoff.md` into `ME REVIEW/GEMINI-OUT/drills/<course-slug>/` for `QBANK REMOTE` to run `drill_check.js` and publish.'
    ),
}


def inject_gemini_note(md_text, note):
    """Insert a compact Gemini Chat handoff note right after YAML frontmatter."""
    banner = '\n> **Gemini Chat Handoff:** ' + note + '\n'
    if md_text.startswith('---'):
        end = md_text.find('\n---', 3)
        if end != -1:
            after = md_text.find('\n', end + 1)
            if after != -1:
                return md_text[:after + 1] + banner + md_text[after + 1:]
    return banner.lstrip('\n') + '\n' + md_text


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    os.makedirs(ZIP_DIR, exist_ok=True)

    # Clear old .md and .zip files individually (avoids Google Drive directory-lock errors on Windows)
    for folder, ext in ((OUT_DIR, '.md'), (ZIP_DIR, '.zip')):
        for name in os.listdir(folder):
            p = os.path.join(folder, name)
            if os.path.isfile(p) and name.endswith(ext):
                os.remove(p)

    packaged = []

    # 1. Master directory skills
    for entry in sorted(os.listdir(SKILLS_SRC)):
        full = os.path.join(SKILLS_SRC, entry)
        skill_md = os.path.join(full, 'SKILL.md')
        if not os.path.isdir(full) or not os.path.isfile(skill_md):
            continue
        with open(skill_md, encoding='utf-8') as f:
            raw = f.read()
        note = GEMINI_ADAPTER_NOTE.get(
            entry,
            'Gemini Chat note: Do not run local PC scripts or edit Excel/Git. Drop outputs in `ME REVIEW/GEMINI-OUT/`.'
        )
        adapted = inject_gemini_note(raw, note)
        out_md = os.path.join(OUT_DIR, entry + '.md')
        with open(out_md, 'w', encoding='utf-8', newline='\n') as f:
            f.write(adapted)

        # Build installable zip (<skill>/SKILL.md + references/)
        zip_path = os.path.join(ZIP_DIR, entry + '.zip')
        with zipfile.ZipFile(zip_path, 'w', compression=zipfile.ZIP_DEFLATED) as zf:
            zf.writestr(entry + '/SKILL.md', adapted.encode('utf-8'))
            refs_dir = os.path.join(full, 'references')
            if os.path.isdir(refs_dir):
                for root, _, files in os.walk(refs_dir):
                    for fn in sorted(files):
                        if '__pycache__' in root or fn.endswith('.pyc'):
                            continue
                        fp = os.path.join(root, fn)
                        rel = os.path.relpath(fp, full).replace('\\', '/')
                        zf.write(fp, entry + '/' + rel)
        packaged.append(entry)

    # 2. Gemini-native web skills
    if os.path.isdir(WEB_SKILLS_SRC):
        for fn in sorted(os.listdir(WEB_SKILLS_SRC)):
            if not fn.endswith('.md'):
                continue
            slug = os.path.splitext(fn)[0]
            src_fp = os.path.join(WEB_SKILLS_SRC, fn)
            with open(src_fp, encoding='utf-8') as f:
                raw = f.read()
            out_md = os.path.join(OUT_DIR, fn)
            with open(out_md, 'w', encoding='utf-8', newline='\n') as f:
                f.write(raw)
            zip_path = os.path.join(ZIP_DIR, slug + '.zip')
            with zipfile.ZipFile(zip_path, 'w', compression=zipfile.ZIP_DEFLATED) as zf:
                zf.writestr(slug + '/SKILL.md', raw.encode('utf-8'))
            packaged.append(slug)

    # 3. Master persona skill (qbank-assistant = GEMINI-PERSONA-PROMPT.md + references/GEMINI-AGENT-GUIDE.md)
    persona_src = os.path.join(QBANK, '_CONTEXT', 'gemini-setup', 'GEMINI-PERSONA-PROMPT.md')
    guide_src = os.path.join(QBANK, '_CONTEXT', 'gemini-setup', 'GEMINI-AGENT-GUIDE.md')
    if os.path.isfile(persona_src):
        with open(persona_src, encoding='utf-8') as f:
            persona_raw = f.read()
        out_md = os.path.join(OUT_DIR, 'qbank-assistant.md')
        with open(out_md, 'w', encoding='utf-8', newline='\n') as f:
            f.write(persona_raw)
        zip_path = os.path.join(ZIP_DIR, 'qbank-assistant.zip')
        with zipfile.ZipFile(zip_path, 'w', compression=zipfile.ZIP_DEFLATED) as zf:
            zf.writestr('qbank-assistant/SKILL.md', persona_raw.encode('utf-8'))
            if os.path.isfile(guide_src):
                zf.write(guide_src, 'qbank-assistant/references/GEMINI-AGENT-GUIDE.md')
        packaged.append('qbank-assistant')

    print('Packaged %d Gemini-ready skills into %s (.md + zips/*.zip):' % (len(packaged), OUT_DIR))
    for s in packaged:
        print('  - ' + s)


if __name__ == '__main__':
    main()
