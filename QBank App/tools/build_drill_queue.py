#!/usr/bin/env python3
"""Build _CONTEXT/DRILL-QUEUE.md and _CONTEXT/DRILL-WAVE-PROMPTS.md.

Scans all reading packs in notes/ (ordered by Topic Web Roadmap.md levels)
against all active .drill.json files in QBank App/study/.

Priority order:
  1. REQUIRED packs from highest Topic Web level down to Level 0
  2. OPTIONAL packs (`(optional)` in title) from highest level down to Level 0

Assigns every pending pack a unique deterministic Drill ID (<prefix>-<slug>).
"""
import glob
import json
import os
import re
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
APP_DIR = os.path.dirname(HERE)
REPO = os.path.dirname(APP_DIR)
NOTES_DIR = os.path.join(REPO, "notes")
STUDY_DIR = os.path.join(APP_DIR, "study")
ROADMAP_PATH = os.path.join(NOTES_DIR, "Topic Web Roadmap.md")
OUT_QUEUE = os.path.join(REPO, "_CONTEXT", "DRILL-QUEUE.md")
OUT_PROMPTS = os.path.join(REPO, "_CONTEXT", "DRILL-WAVE-PROMPTS.md")

COURSE_PREFIX = {
    "Advanced Mathematics for ME": "amath",
    "Air Conditioning and Ventilation": "acv",
    "Basic Electrical Engineering": "bee",
    "Basic Electronics": "belec",
    "Basic Occupational Safety and Health": "bosh",
    "Calculus 1": "calc1",
    "Calculus 2": "calc2",
    "Chemistry for Engineers": "chem",
    "Combustion Engineering": "comb",
    "Computer-Aided Drafting": "cad",
    "Computer Fundamentals and Programming": "cfp",
    "DC and AC Machinery": "dcm",
    "Differential Equations": "de",
    "Dynamics of Rigid Bodies": "dyn",
    "Engineering Data Analysis": "eda",
    "Engineering Drawing": "edraw",
    "Engineering Economics": "econ",
    "Engineering Management": "emgmt",
    "Fluid Machineries": "fmach",
    "Fluid Mechanics": "fmech",
    "General Mathematics": "gmath",
    "Heat Transfer": "ht",
    "Industrial Plant Engineering": "ipe",
    "Instrumentation and Control": "ctrl",
    "Machine Design 1": "md1",
    "Machine Design 2": "md2",
    "Machine Elements": "melem",
    "Machine Shop Theory": "mshop",
    "Manufacturing and Industrial Processes": "mfg",
    "Materials Science and Engineering": "mat",
    "ME Laws, Ethics, Codes and Standards": "melaw",
    "Mechanics of Deformable Bodies": "def",
    "Mechatronics Engineering": "mech",
    "Physics for Engineers": "phys",
    "Power Plant Engineering": "ppe",
    "Power Plant Design with Renewable Energy": "ppe",
    "Refrigeration Systems": "ref",
    "Renewable Energy and Energy Management": "re",
    "Statics of Rigid Bodies": "stat",
    "Thermodynamics 1": "thermo1",
    "Thermodynamics 2": "thermo2",
    "Vibration Engineering": "vib",
    "Workshop Theory and Practice": "wshop",
}

SUBJECT_CANON = {
    "Power Plant Design with Renewable Energy": "Power Plant Engineering",
    "Materials Science and Engineering for ME": "Materials Science and Engineering",
    "Air-conditioning and Ventilation Systems": "Air Conditioning and Ventilation",
    "Control Engineering": "Instrumentation and Control",
}


def slugify(text, max_len=42):
    s = re.sub(r"\s*\(optional\)\s*$", "", text, flags=re.I)
    s = s.lower().replace("&", "and")
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    if len(s) > max_len:
        parts = s[:max_len].rsplit("-", 1)
        s = parts[0] if len(parts[0]) >= 12 else s[:max_len].rstrip("-")
    return s or "lesson"


def norm_title(t):
    t = re.sub(r"\s*\(optional\)\s*$", "", t or "", flags=re.I)
    t = re.sub(r"\s*-\s*reviewer\s*$", "", t, flags=re.I)
    t = re.sub(r"[^a-z0-9]+", " ", t.lower()).strip()
    return t


def parse_frontmatter(path):
    txt = open(path, encoding="utf-8", errors="replace").read().lstrip("\ufeff")
    fm = {}
    if txt.startswith("---"):
        end = txt.find("\n---", 3)
        if end > 0:
            for ln in txt[3:end].splitlines():
                m = re.match(r"^([A-Za-z][\w-]*):\s*(.*)$", ln)
                if m:
                    fm[m.group(1)] = m.group(2).strip().strip('"').strip("'")
    return fm, txt


def parse_roadmap():
    """Return dict norm_title -> (level_int, course, group, is_written, raw_title)."""
    out = {}
    level = 0
    if not os.path.isfile(ROADMAP_PATH):
        return out
    for ln in open(ROADMAP_PATH, encoding="utf-8"):
        m = re.match(r"^## Level (\d+)", ln.strip())
        if m:
            level = int(m.group(1))
            continue
        if ln.startswith("|"):
            cells = [c.strip() for c in ln.strip().strip("|").split("|")]
            if len(cells) >= 5 and cells[0] not in ("Topic", "---") and not cells[0].startswith("-"):
                raw = re.sub(r"^\[\[|\]\]$", "", cells[0]).split("|")[0].strip()
                course = cells[1].strip()
                group = cells[2].strip()
                pack_col = cells[4].strip().lower()
                out[norm_title(raw)] = (level, course, group, pack_col == "yes", raw)
    return out


def collect_packs(roadmap):
    packs = []
    for p in sorted(glob.glob(os.path.join(NOTES_DIR, "**", "*.md"), recursive=True)):
        rel = os.path.relpath(p, NOTES_DIR).replace(os.sep, "/")
        parts = rel.split("/")
        if any(seg.startswith("_") or seg in ("Excalidraw", "Reference") for seg in parts):
            continue
        base = os.path.basename(p)
        if base.endswith("Overview.md") or "Topic Web" in base or base in ("Home.md", "How To Use This Vault.md", "ME BOARDS - Master Topic Index.md"):
            continue
        fm, txt = parse_frontmatter(p)
        t = fm.get("type", "").lower()
        if t not in ("reading-pack", "pack", "lesson"):
            continue
        title = os.path.splitext(base)[0]
        raw_course = parts[1] if len(parts) >= 3 else fm.get("subject", "General")
        course = SUBJECT_CANON.get(raw_course, raw_course)
        group_folder = parts[0] if len(parts) >= 2 else ""
        board = fm.get("board-subject", "").upper()
        if board == "MD":
            board = "MDSP"
        if not board:
            if "(MESL)" in group_folder:
                board = "MESL"
            elif "(PIPE)" in group_folder:
                board = "PIPE"
            elif "(MDSP)" in group_folder:
                board = "MDSP"
        nt = norm_title(title)
        rm = roadmap.get(nt)
        level = rm[0] if rm else 0
        if rm and rm[2] in ("MESL", "PIPE", "MDSP"):
            board = rm[2]
        is_opt = "(optional)" in title.lower()
        words = len(re.findall(r"\w+", txt))
        packs.append({
            "title": title,
            "norm": nt,
            "course": course,
            "course_slug": slugify(course, max_len=60),
            "board": board,
            "level": level,
            "optional": is_opt,
            "words": words,
            "rel_path": rel,
        })
    return packs


def collect_existing_drills():
    """Return (drills_by_id, matched_norm_titles_to_id)."""
    drills_by_id = {}
    by_norm = {}
    for p in sorted(glob.glob(os.path.join(STUDY_DIR, "**", "*.drill.json"), recursive=True)):
        if "/_Archive/" in p.replace(os.sep, "/"):
            continue
        try:
            d = json.load(open(p, encoding="utf-8"))
        except Exception:
            continue
        did = d.get("id") or os.path.basename(p).replace(".drill.json", "")
        drills_by_id[did] = (d, p)
        for key in ("title", "lesson", "reviewer"):
            val = d.get(key) or ""
            if val:
                by_norm[norm_title(val)] = did
    # Also check Reviewer frontmatter `drill:` links
    for p in sorted(glob.glob(os.path.join(STUDY_DIR, "**", "* - Reviewer.md"), recursive=True)):
        if "/_Archive/" in p.replace(os.sep, "/"):
            continue
        fm, _ = parse_frontmatter(p)
        did = fm.get("drill", "").strip()
        if did and did in drills_by_id:
            rtitle = os.path.basename(p).replace(" - Reviewer.md", "")
            by_norm[norm_title(rtitle)] = did
    return drills_by_id, by_norm


def make_prompt(row):
    opt_line = " (optional)" if row["optional"] else ""
    reviewer_name = re.sub(r"\s*\(optional\)\s*$", "", row["title"], flags=re.I) + " - Reviewer"
    return "\n".join([
        "Invoke /qbank-assistant and /drill-builder.",
        "",
        "Read ONLY this reading pack from Google Drive (read-only):",
        f"My Drive/ME REVIEW/READINGS/{row['rel_path']}",
        "",
        f"Build an interactive lesson drill (`{row['drill_id']}.drill.json`) for `{row['course']}` and save it to:",
        f"My Drive/ME REVIEW/GEMINI-OUT/drills/{row['course_slug']}/{row['drill_id']}.drill.json",
        "(plus a short `handoff.md` in the same folder).",
        "",
        "Requirements:",
        f'- Exact JSON top-level fields: `"id": "{row["drill_id"]}"`, `"title": "{row["title"]}"`, `"lesson": "{row["title"]}"`, `"subject": "{row["course"]}"`, `"reviewer": "{reviewer_name}"`, `"solvingGuide": "..."`, `"sections": [...]`.',
        '- Exact 4 sections in order: `"Formulas from memory"` (6 to 14 recall), `"Problems with fresh numbers"` (5 to 8 numeric, or 2 to 5 for mostly qualitative topics), `"Terms"` (8 to 12 recall), `"Theory check"` (6 to 10 recall).',
        '- Expression syntax in `calc`/`ensure`: ONLY `+ - * / ^ ( )`, `sqrt ln log exp abs min max round(x, dp)`, `sin cos tan sind cosd tand asin acos atan pi` (NO Python `**` or `math.`).',
        '- Set `"neg": true` on any numeric answer that can be negative. Keep `_` subscripts in LaTeX (never `*`), use `$...$` only (never `\\(` or `\\[`), and use zero em dashes.',
        "- Run Python Code Execution before saving: validate `json.loads()`, verify worked-example parity against the pack, and run 300 random draws per numeric item (`distinct300 >= 10`, all finite, `ensure` passes, zero leftover `{{` placeholders).",
        "- Never edit READINGS/ or QBANK/ directly.",
    ])


def main():
    roadmap = parse_roadmap()
    packs = collect_packs(roadmap)
    drills_by_id, matched_norm = collect_existing_drills()

    used_ids = set(drills_by_id.keys())
    rows = []
    for pk in packs:
        existing = matched_norm.get(pk["norm"])
        if existing:
            did = existing
            status = "DONE"
        else:
            prefix = COURSE_PREFIX.get(pk["course"], slugify(pk["course"], 8))
            base_slug = slugify(pk["title"], max_len=36)
            cand = f"{prefix}-{base_slug}"
            n = 2
            while cand in used_ids:
                cand = f"{prefix}-{base_slug}-{n}"
                n += 1
            did = cand
            used_ids.add(did)
            status = "PENDING"
        r = dict(pk)
        r["drill_id"] = did
        r["status"] = status
        rows.append(r)

    # Sort: REQUIRED first (highest level -> lowest), then OPTIONAL (highest level -> lowest)
    rows.sort(key=lambda r: (1 if r["optional"] else 0, -r["level"], r["course"].lower(), r["title"].lower()))

    by_course = defaultdict(lambda: [0, 0, 0, 0, "", ""])  # total, done, pending_req, pending_opt, max_lvl, group
    for r in rows:
        c = by_course[r["course"]]
        c[0] += 1
        if r["status"] == "DONE":
            c[1] += 1
        elif r["optional"]:
            c[3] += 1
        else:
            c[2] += 1
        c[4] = max(c[4] or 0, r["level"])
        c[5] = r["board"] or c[5]

    total = len(rows)
    done_cnt = sum(1 for r in rows if r["status"] == "DONE")
    pend_req = sum(1 for r in rows if r["status"] == "PENDING" and not r["optional"])
    pend_opt = sum(1 for r in rows if r["status"] == "PENDING" and r["optional"])

    q_lines = [
        "# DRILL-QUEUE.md: Interactive Lesson Drill Build Queue",
        "",
        f"Inventory of all **{total} reading packs** in `My Drive/ME REVIEW/READINGS/` against **{len(drills_by_id)} active `.drill.json` files** in `QBank App/study/` (**{done_cnt} pack-matched DONE**, **{pend_req} REQUIRED pending**, **{pend_opt} OPTIONAL pending**).",
        "",
        "Note: some courses (like Power Plant Engineering) also hold extra ALCO/formula-set drill files beyond 1:1 pack matches, so active `.drill.json` count exceeds matched packs.",
        "",
        "Ordered with **REQUIRED packs first (highest Topic Web level down to Level 0)**, followed by **OPTIONAL packs (highest level down to Level 0)**.",
        "",
        "## Scheduling & Quota Rules (`_CONTEXT/gemini-quota-model.json`)",
        "- **Reset window:** 5 hours (`wave_spacing_minutes: 315`, i.e., 5h 15m between waves).",
        "- **Wave size:** up to **10 tasks per fresh 5-hour session reset** (stay under **80%** of 5h quota; check `https://gemini.google.com/usage` before and after every wave).",
        "- **Output pool:** `My Drive/ME REVIEW/GEMINI-OUT/drills/<course-slug>/<drill-id>.drill.json` (+ `handoff.md`).",
        "- **Skill:** `drill-builder` (`_CONTEXT/gemini-setup/skills/zips/drill-builder.zip`).",
        "",
        "## Summary by Course",
        "",
        "| Max Level | Group | Course | Total Packs | Matched Done | Pending Required | Pending Optional |",
        "|---:|---|---|---:|---:|---:|---:|",
    ]
    for cname, stats in sorted(by_course.items(), key=lambda kv: (-(kv[1][4] or 0), kv[0].lower())):
        q_lines.append(f"| L{stats[4]} | {stats[5]} | {cname} | {stats[0]} | {stats[1]} | {stats[2]} | {stats[3]} |")

    q_lines.extend([
        "",
        "## Full Queue (Required First, Then Optional)",
        "",
        "| # | Priority | Level | Group | Course | Reading Pack | Drill ID | Course Slug | Status |",
        "|---:|---|---:|---|---|---|---|---|---|",
    ])
    for idx, r in enumerate(rows, 1):
        prio = "OPTIONAL" if r["optional"] else "REQUIRED"
        q_lines.append(
            f"| {idx} | {prio} | L{r['level']} | {r['board']} | {r['course']} | {r['title']} | `{r['drill_id']}` | `{r['course_slug']}` | {r['status']} |"
        )

    with open(OUT_QUEUE, "w", encoding="utf-8") as f:
        f.write("\n".join(q_lines) + "\n")

    pending_rows = [r for r in rows if r["status"] == "PENDING"]
    p_lines = [
        "# DRILL-WAVE-PROMPTS.md: Lesson Drill Waves for Gemini Chat",
        "",
        "Ready-to-paste prompts for `https://gemini.google.com/scheduled` or Gemini Chat connected to `My Drive/ME REVIEW`.",
        "",
        "## Quota & Scheduling Rules",
        "- Check `https://gemini.google.com/usage` **before** and **after** every wave.",
        "- Stay under **80%** of the 5-hour quota window (`10 tasks` max on a fresh 0% window, or `floor((80 - used_pct) / 7.5)` tasks when partially used).",
        "- Space consecutive waves by **5h 15m (`315 minutes`)**, or use the exact reset timer shown on `gemini.google.com/usage` plus a 15-minute buffer.",
        "",
        "## Universal Prompt Template (for any row in `DRILL-QUEUE.md`)",
        "",
        "```text",
        "Invoke /qbank-assistant and /drill-builder.",
        "",
        "Read ONLY this reading pack from Google Drive (read-only):",
        "My Drive/ME REVIEW/READINGS/<rel_path>",
        "",
        "Build an interactive lesson drill (`<drill_id>.drill.json`) for `<course>` and save it to:",
        "My Drive/ME REVIEW/GEMINI-OUT/drills/<course_slug>/<drill_id>.drill.json",
        "(plus a short `handoff.md` in the same folder).",
        "",
        "Requirements:",
        '- Exact JSON top-level fields: "id", "title", "lesson", "subject", "reviewer", "solvingGuide", "sections".',
        '- Exact 4 sections in order: "Formulas from memory" (6 to 14 recall), "Problems with fresh numbers" (5 to 8 numeric), "Terms" (8 to 12 recall), "Theory check" (6 to 10 recall).',
        '- Allowed expressions in calc/ensure: + - * / ^ ( ), sqrt ln log exp abs min max round(x, dp), sin cos tan sind cosd tand asin acos atan pi.',
        '- Set "neg": true on answers that can be negative. Always use _ for LaTeX subscripts (never *), $...$ delimiters only, zero em dashes.',
        "- Run Python Code Execution: validate JSON, check worked-example parity, and simulate 300 random draws per numeric item.",
        "- Never edit READINGS/ or QBANK/ directly.",
        "```",
        "",
    ]

    for wave_idx in range(2):
        chunk = pending_rows[wave_idx * 10:(wave_idx + 1) * 10]
        if not chunk:
            break
        p_lines.append(f"## Wave {wave_idx + 1} (Tasks {wave_idx * 10 + 1} to {wave_idx * 10 + len(chunk)})")
        p_lines.append("")
        for j, r in enumerate(chunk, 1):
            p_lines.append(f"### Wave {wave_idx + 1} Task {j} [L{r['level']} | {r['board']} | {r['course']}]: {r['title']}")
            p_lines.append("")
            p_lines.append("```text")
            p_lines.append(make_prompt(r))
            p_lines.append("```")
            p_lines.append("")

    with open(OUT_PROMPTS, "w", encoding="utf-8") as f:
        f.write("\n".join(p_lines) + "\n")

    print(f"Wrote {OUT_QUEUE}: {total} packs ({done_cnt} matched DONE, {pend_req} REQUIRED pending, {pend_opt} OPTIONAL pending)")
    print(f"Active .drill.json files indexed: {len(drills_by_id)}")
    print(f"Wrote {OUT_PROMPTS}: {min(20, len(pending_rows))} ready-to-paste task prompts")


if __name__ == "__main__":
    main()
