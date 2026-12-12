#!/usr/bin/env python
"""Build a lightweight .zip bundle for offloading reading-pack writing to Google AI Studio.

Includes:
- README-START-HERE.md and a ready-to-paste AISTUDIO-PROMPT.txt for the chosen topics
- 02-SKILLS/ (reading-pack-builder, declauding, agents/study-writer.md)
- 03-CONTEXT-AND-RULES/ (TOPIC WEB.md, TOPIC OUTLINE.md, CONTENT-TYPES.md, DECISIONS.md)
- 01-READING-PACKS/Topic Web Roadmap.md + ONLY the prerequisite .md packs needed by the batch (no Images/)

Usage:
  py "QBANK\\QBank App\\tools\\pack_aistudio_bundle.py" "Topic 1" "Topic 2"
  py "QBANK\\QBank App\\tools\\pack_aistudio_bundle.py" --next 5
  py "QBANK\\QBank App\\tools\\pack_aistudio_bundle.py" --next 5 --optional-only
  py "QBANK\\QBank App\\tools\\pack_aistudio_bundle.py" --next 5 --core-only
"""
import argparse
import datetime
import re
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
APP = HERE.parent
QBANK = APP.parent
ROOT = QBANK.parent
READINGS = ROOT / "READINGS"
SKILLS = APP / "skills"
AGENTS = APP / "agents-antigravity"
CTX = QBANK / "_CONTEXT"


def parse_topic_web():
    """Return dict: lowercase_title -> (title, course, [need_titles], is_optional)."""
    topics = {}
    tw_path = QBANK / "TOPIC WEB.md"
    for line in tw_path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^- \*\*(.+?)\*\*\s*\|\s*(.+?)\s*\|\s*needs:\s*(.*)$", line)
        if m:
            title, course, needs_raw = m.group(1).strip(), m.group(2).strip(), m.group(3).strip()
            needs = re.findall(r"\[\[([^\]|#]+)", needs_raw)
            is_opt = title.lower().endswith("(optional)")
            topics[title.lower()] = (title, course, needs, is_opt)
    return topics


def parse_next_to_write():
    """Read ## Next to write from READINGS/Topic Web Roadmap.md."""
    roadmap = READINGS / "Topic Web Roadmap.md"
    if not roadmap.exists():
        return []
    text = roadmap.read_text(encoding="utf-8")
    m = re.search(r"## Next to write\s+(.*?)(?=\n## |\Z)", text, re.S)
    if not m:
        return []
    out = []
    for line in m.group(1).splitlines():
        lm = re.match(r"^- \*\*(.+?)\*\*\s*\(", line.strip())
        if lm:
            out.append(lm.group(1).strip())
    return out


def index_existing_packs():
    """Map normalized stem -> Path for all .md files in READINGS."""
    by_key = {}
    for p in READINGS.rglob("*.md"):
        rel = p.relative_to(READINGS).parts
        if any(x.startswith((".", "_")) for x in rel):
            continue
        k = p.stem.strip().replace(":", "-").lower()
        by_key[k] = p
    return by_key


def add_dir(zf, src_dir, arc_prefix):
    for p in sorted(src_dir.rglob("*")):
        if p.is_file():
            arc = f"{arc_prefix}/{p.relative_to(src_dir).as_posix()}"
            zf.write(p, arc)


def main():
    ap = argparse.ArgumentParser(description="Build a slim .zip bundle for Google AI Studio.")
    ap.add_argument("topics", nargs="*", help="Exact topic titles from TOPIC WEB.md")
    ap.add_argument("--next", type=int, default=0, help="Pick N unlocked topics from Topic Web Roadmap.md")
    ap.add_argument("--optional-only", action="store_true", help="Filter --next to (optional) topics")
    ap.add_argument("--core-only", action="store_true", help="Filter --next to core/bridge topics (no optional)")
    ap.add_argument("--out", help="Output .zip path")
    ap.add_argument("--dry-run", action="store_true", help="Print what would be bundled without writing zip")
    args = ap.parse_args()

    tw = parse_topic_web()
    selected = list(args.topics)

    if args.next > 0:
        for t in parse_next_to_write():
            info = tw.get(t.lower())
            is_opt = info[3] if info else t.lower().endswith("(optional)")
            if args.optional_only and not is_opt:
                continue
            if args.core_only and is_opt:
                continue
            if t not in selected:
                selected.append(t)
            if len(selected) >= args.next:
                break

    if not selected:
        print("No topics selected. Pass topic titles or --next N.", file=sys.stderr)
        sys.exit(1)

    existing = index_existing_packs()
    prereq_paths = {}
    topic_lines = []
    for i, t in enumerate(selected, 1):
        info = tw.get(t.lower())
        if info:
            title, course, needs, is_opt = info
        else:
            title, course, needs, is_opt = t, "(check Topic Web)", [], t.lower().endswith("(optional)")
        kind = "Optional (research-based)" if is_opt else "Core/Bridge (existing packs + sources)"
        needs_str = ", ".join(f"[[{n}]]" for n in needs) if needs else "none"
        topic_lines.append(f"{i}. {title} ({course}) | {kind} | needs: {needs_str}")
        for n in needs:
            nk = n.strip().replace(":", "-").lower()
            if nk in existing:
                prereq_paths[nk] = existing[nk]

    # Always include one exemplar pack so style/format is unambiguous
    ex_key = "introduction to machine design"
    if ex_key in existing and ex_key not in prereq_paths:
        prereq_paths[ex_key] = existing[ex_key]

    prompt_txt = (
        "=== SYSTEM INSTRUCTIONS (paste into AI Studio System Instructions) ===\n"
        "ROLE: Technical study-note writer for Mechanical Engineering.\n"
        "CRITICAL BOUNDARY:\n"
        "- This workspace is a Markdown document repository, NOT a web app.\n"
        "- NEVER create, edit, or scaffold React, HTML, CSS, TypeScript, Vite, or package.json files.\n"
        "- NEVER build a UI, preview app, or website.\n"
        "- Your ONLY deliverable files are raw Obsidian Markdown (.md) reading packs saved in output/<Topic>/<Topic>.md "
        "(and .webp diagram images in output/<Topic>/Images/ if you generate them with Python/matplotlib).\n\n"
        "=== TASK PROMPT ===\n"
        "Read README-START-HERE.md, 02-SKILLS/agents/study-writer.md, 02-SKILLS/reading-pack-builder/SKILL.md, "
        "and 02-SKILLS/declauding/SKILL.md.\n\n"
        "Do NOT write any web app or UI code. Only write Markdown files into output/.\n\n"
        "Write complete reading packs for these topics:\n"
        + "\n".join(topic_lines) + "\n\n"
        "Follow every rule in README-START-HERE.md (Axler + Physical-First prose, > [!tip] Quick fact boxes, "
        "worked examples, Board-Exam Solving Guide (Under 3 Minutes), Appendices A-C, .webp figure specs, "
        "and a declauding pass with no em dashes or 3-item triads).\n"
        "Save each pack as output/<Topic>/<Topic>.md.\n"
    )

    ts = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    out_zip = Path(args.out) if args.out else (ROOT / f"aistudio-pack-bundle-{ts}.zip")

    if args.dry_run:
        print(f"Would write: {out_zip}")
        print(f"Topics ({len(selected)}):")
        for l in topic_lines:
            print("  " + l)
        print(f"Prerequisite + exemplar .md files ({len(prereq_paths)}):")
        for p in sorted(prereq_paths.values()):
            print("  " + p.relative_to(READINGS).as_posix())
        return

    readme_drive = Path(r"H:\My Drive\GEMINI-READING-PACKS-BUNDLE\README-START-HERE.md")
    with zipfile.ZipFile(out_zip, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("AISTUDIO-PROMPT.txt", prompt_txt)
        if readme_drive.exists():
            zf.write(readme_drive, "README-START-HERE.md")

        for s in ("reading-pack-builder", "declauding"):
            if (SKILLS / s).exists():
                add_dir(zf, SKILLS / s, f"02-SKILLS/{s}")
        if (AGENTS / "study-writer.md").exists():
            zf.write(AGENTS / "study-writer.md", "02-SKILLS/agents/study-writer.md")

        for f in (QBANK / "TOPIC WEB.md", QBANK / "TOPIC OUTLINE.md", CTX / "CONTENT-TYPES.md", CTX / "DECISIONS.md"):
            if f.exists():
                zf.write(f, f"03-CONTEXT-AND-RULES/{f.name}")

        roadmap = READINGS / "Topic Web Roadmap.md"
        if roadmap.exists():
            zf.write(roadmap, "01-READING-PACKS/Topic Web Roadmap.md")
        for p in sorted(prereq_paths.values()):
            zf.write(p, f"01-READING-PACKS/{p.relative_to(READINGS).as_posix()}")

    size_kb = out_zip.stat().st_size / 1024
    print(f"Created {out_zip} ({size_kb:.1f} KB)")
    print(f"Topics ({len(selected)}), prerequisite/exemplar packs ({len(prereq_paths)})")


if __name__ == "__main__":
    main()
