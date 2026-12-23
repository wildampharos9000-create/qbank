#!/usr/bin/env python3
"""Cloud sync for QBank (Linux replacement for SYNC.bat).

Runs the full round trip in QBANK REMOTE without a PC or Excel workbook:
  1. Download sync/phone-edits.json from GitHub (via tools/sync-pull.js)
  2. Apply phone card edits directly to bank/*.json (the live master card bank)
  3. Update TOPIC OUTLINE.md from bank/*.json if any topics/counts changed
  4. Download My Drive/ME REVIEW/READINGS/ via gdrive CLI into a temp folder
     (exported as QB_PACKS and QB_VAULT)
  5. Run node tools/build-data.js and node tools/test-logic.js
  6. Run node tools/publish.js (or --dry-run) using GITHUB_TOKEN

Usage:
  python3 "QBank App/tools/cloud_sync.py" --dry-run
  python3 "QBank App/tools/cloud_sync.py" --notes "sync reading packs and edits"
"""
import argparse
import collections
import concurrent.futures
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path

DEFAULT_ME_REVIEW_ID = "1ixjaKACE4MHtNl3_RRb_RAhYVV1t7YB2"
DEFAULT_READINGS_ID = "12sYSyzwUqa38xm55LJgD1FcVjJAh0xyz"

FOLDER_MIME = "application/vnd.google-apps.folder"
VAULT_EXT_RE = re.compile(r"\.(md|png|jpe?g|gif|webp|svg)$", re.I)
SKIP_DIRS = {"Excalidraw"}

DIRECT_FIELDS = {
    "q", "answer", "answerText", "type",
    "subjectArea", "topic", "subtopic", "subsubtopic",
    "source", "flag", "myNotes", "status", "basis", "correction",
}
CHOICE_FIELDS = {"A", "B", "C", "D"}
FILING_FIELDS = {"subjectArea", "topic", "subtopic", "subsubtopic", "type"}
VALID_STATUS = {"CONFIRMED", "UNCHECKED", "UNKNOWN"}
NEW_MARK = "  <!-- added by outline_sync -->"


def safe_subject_filename(name):
    cleaned = re.sub(r'[\\/:*?"<>|]', "-", (name or "_Unfiled")).strip()
    return (cleaned or "_Unfiled") + ".json"


def resolve_github_token():
    """Return a GitHub token from env or gh CLI without ever printing it."""
    for var in ("GITHUB_TOKEN", "GITHUB_PUBLISH_TOKEN"):
        val = (os.environ.get(var) or "").strip()
        if val:
            return val, var
    try:
        res = subprocess.run(
            ["gh", "auth", "token"],
            capture_output=True,
            text=True,
            check=False,
        )
        tok = (res.stdout or "").strip()
        if res.returncode == 0 and tok:
            return tok, "gh auth token"
    except FileNotFoundError:
        pass
    return "", "none"


def run_step(cmd, cwd, env=None, allow_codes=(0,)):
    res = subprocess.run(cmd, cwd=str(cwd), env=env)
    if res.returncode not in allow_codes:
        raise RuntimeError(f"Command failed (exit {res.returncode}): {' '.join(cmd)}")
    return res.returncode


def pull_phone_edits(app_dir, repo_root, env):
    """Download sync/phone-edits.json using tools/sync-pull.js."""
    print("[1/6] Downloading sync/phone-edits.json from GitHub...")
    rc = run_step(
        ["node", "tools/sync-pull.js"],
        cwd=app_dir,
        env=env,
        allow_codes=(0, 3),
    )
    pulled_path = app_dir / "sync" / "phone-edits.json"
    if pulled_path.exists():
        return pulled_path, rc
    fallback = repo_root / "sync" / "phone-edits.json"
    if fallback.exists():
        return fallback, rc
    return None, rc


def load_bank(bank_dir):
    """Load all bank/*.json files -> (cards_by_file, id_index)."""
    cards_by_file = {}
    id_index = {}
    for p in sorted(bank_dir.glob("*.json")):
        with open(p, encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, list):
            continue
        cards_by_file[p.name] = data
        for card in data:
            cid = card.get("id")
            if cid:
                id_index[cid] = (p.name, card)
    return cards_by_file, id_index


def get_card_field(card, field):
    if field in CHOICE_FIELDS:
        choices = card.get("choices") or {}
        return str(choices.get(field) or "")
    val = card.get(field)
    return "" if val is None else str(val)


def set_card_field(card, field, value):
    if field in CHOICE_FIELDS:
        choices = card.setdefault("choices", {})
        if value.strip():
            choices[field] = value
        else:
            choices.pop(field, None)
        return
    if field == "status":
        card["status"] = value.strip().lower()
        return
    if field == "answer":
        ans = value.strip().upper()
        card["answer"] = ans
        card["answers"] = [ans] if ans else []
        return
    card[field] = value


def write_bank_files(bank_dir, cards_by_file, touched_files):
    for fname in sorted(touched_files):
        cards = cards_by_file.get(fname, [])
        target = bank_dir / fname
        if not cards:
            if target.exists():
                target.unlink()
            continue
        lines = [json.dumps(c, ensure_ascii=False, separators=(",", ":")) for c in cards]
        body = "[\n" + ",\n".join(lines) + "\n]\n"
        tmp = target.with_suffix(".json.saving")
        with open(tmp, "w", encoding="utf-8") as f:
            f.write(body)
        os.replace(tmp, target)


def _rewrite_multi_token(existing, from_val, to_val):
    """Replace exact token from_val with to_val (or drop if blank) in '; '-joined values."""
    tokens = [t.strip() for t in (existing or "").split(";") if t.strip()]
    changed = False
    out = []
    seen = set()
    for t in tokens:
        if t == from_val:
            changed = True
            if to_val:
                if to_val not in seen:
                    out.append(to_val)
                    seen.add(to_val)
        else:
            if t not in seen:
                out.append(t)
                seen.add(t)
    return "; ".join(out), changed


def apply_tag_changes_to_bank(edits_path, bank_dir, dry_run=False):
    """Replay chronological tagChanges (topic/subtopic/subsubtopic/area renames) onto bank/*.json."""
    print("[2a/6] Checking and applying phone tagChanges to bank/*.json...")
    if not edits_path or not edits_path.exists():
        print("  No phone-edits.json found; skipping tagChanges.")
        return 0

    with open(edits_path, encoding="utf-8") as f:
        data = json.load(f)
    raw_changes = data.get("tagChanges") or []
    if not raw_changes:
        print("  0 pending tagChanges.")
        return 0

    # Preserve list order on equal timestamps so chained renames replay accurately.
    indexed = list(enumerate(raw_changes))
    indexed.sort(key=lambda pair: (str((pair[1] or {}).get("at") or ""), pair[0]))
    changes = [pair[1] for pair in indexed if isinstance(pair[1], dict)]

    cards_by_file, _ = load_bank(bank_dir)
    touched_files = set()
    moved_cards = []
    total_card_hits = 0

    for tc in changes:
        level_raw = str(tc.get("level") or "").strip().lower()
        level_map = {
            "area": "subjectArea",
            "subject": "subjectArea",
            "subjectarea": "subjectArea",
            "topic": "topic",
            "subtopic": "subtopic",
            "subsubtopic": "subsubtopic",
            "sub-subtopic": "subsubtopic",
        }
        field = level_map.get(level_raw)
        from_val = str(tc.get("from") or "").strip()
        to_val = str(tc.get("to") or "").strip()
        scope_area = str(tc.get("area") or "").strip()
        scope_topic = str(tc.get("topic") or "").strip()
        scope_sub = str(tc.get("subtopic") or "").strip()
        if not field or not from_val or from_val == to_val:
            continue

        hits = 0
        for fname, cards in list(cards_by_file.items()):
            for card in cards:
                if field != "subjectArea" and scope_area and str(card.get("subjectArea") or "").strip() != scope_area:
                    continue
                if field in ("subtopic", "subsubtopic") and scope_topic and str(card.get("topic") or "").strip() != scope_topic:
                    continue
                if field == "subsubtopic" and scope_sub:
                    subs = [t.strip() for t in str(card.get("subtopic") or "").split(";") if t.strip()]
                    if scope_sub not in subs:
                        continue

                cur = str(card.get(field) or "").strip()
                if field in ("subtopic", "subsubtopic"):
                    new_val, changed = _rewrite_multi_token(cur, from_val, to_val)
                else:
                    changed = (cur == from_val)
                    new_val = to_val
                if not changed:
                    continue
                hits += 1
                if not dry_run:
                    card[field] = new_val
                    touched_files.add(fname)
                    if field == "subjectArea" and new_val:
                        new_file = safe_subject_filename(new_val)
                        if new_file != fname:
                            moved_cards.append((fname, new_file, card))
        prefix = "[dry-run] " if dry_run else ""
        print(f"  {prefix}tagChange {field} ({scope_area or '*'} / {scope_topic or '*'}): {from_val!r} -> {to_val!r} ({hits} card(s))")
        total_card_hits += hits

    if not dry_run and total_card_hits > 0:
        for old_file, new_file, card in moved_cards:
            if card in cards_by_file.get(old_file, []):
                cards_by_file[old_file].remove(card)
            cards_by_file.setdefault(new_file, []).append(card)
            touched_files.add(old_file)
            touched_files.add(new_file)
        write_bank_files(bank_dir, cards_by_file, touched_files)
        print(f"  Updated {len(touched_files)} file(s) in bank/ from tagChanges.")
    return total_card_hits


def apply_phone_edits_to_bank(edits_path, bank_dir, dry_run=False, force=False):
    """Apply card field edits from phone-edits.json directly to bank/*.json."""
    print("[2b/6] Checking and applying phone edits to bank/*.json...")
    if not edits_path or not edits_path.exists():
        print("  No phone-edits.json found; skipping.")
        return 0

    with open(edits_path, encoding="utf-8") as f:
        data = json.load(f)
    edits = data.get("edits") or {}
    if not edits:
        print("  0 pending card field edits in phone-edits.json.")
        return 0

    cards_by_file, id_index = load_bank(bank_dir)
    refusals = []
    notes = []
    plan = []
    already = 0

    for cid, rec in edits.items():
        found = id_index.get(cid)
        if not found:
            refusals.append(f"{cid}: not found in bank/*.json")
            continue
        fname, card = found
        fields = (rec or {}).get("fields") or {}
        original = (rec or {}).get("original") or {}
        for field, raw_new in fields.items():
            if field not in DIRECT_FIELDS and field not in CHOICE_FIELDS:
                refusals.append(f"{cid}: {field!r} is not an editable field")
                continue
            new_val = "" if raw_new is None else str(raw_new)
            if field == "status":
                norm_status = new_val.strip().upper()
                if norm_status not in VALID_STATUS:
                    refusals.append(f"{cid}: status {new_val!r} is not valid")
                    continue
                new_val = norm_status.lower()
            elif field == "answer":
                new_val = new_val.strip().upper()
                if new_val and not re.fullmatch(r"[A-D]", new_val):
                    refusals.append(f"{cid}: answer {new_val!r} is not A-D")
                    continue

            cur = get_card_field(card, field).strip()
            was = str(original.get(field, "")).strip()
            cur_cmp = cur.lower() if field == "status" else cur
            was_cmp = was.lower() if field == "status" else was
            new_cmp = new_val.strip().lower() if field == "status" else new_val.strip()

            if cur_cmp == new_cmp:
                already += 1
                continue
            if field in original and cur_cmp != was_cmp:
                if field in FILING_FIELDS or force:
                    notes.append(
                        f"{cid} / {field}: bank had {cur!r}, phone expected {was!r}; applying {new_val!r}"
                    )
                else:
                    refusals.append(
                        f"{cid} / {field}: bank changed since edit (expected {was!r}, now {cur!r})"
                    )
                    continue
            plan.append((cid, fname, card, field, cur, new_val))

    if refusals:
        print(f"  REFUSED ({len(refusals)}):")
        for r in refusals:
            print(f"    - {r}")
        raise RuntimeError("Phone edits contained refusals; fix or re-run with --force.")

    if notes:
        for n in notes:
            print(f"  note: {n}")

    if not plan:
        print(f"  All {already} edited fields are already in bank/*.json.")
        return 0

    print(f"  {len(plan)} field change(s) across {len({p[0] for p in plan})} card(s) ({already} already applied).")
    if dry_run:
        for cid, _, _, field, cur, new_val in plan[:15]:
            print(f"    [dry-run] {cid} {field}: {cur!r} -> {new_val!r}")
        if len(plan) > 15:
            print(f"    ... and {len(plan) - 15} more")
        return len(plan)

    touched_files = set()
    moved_cards = []
    for cid, fname, card, field, _, new_val in plan:
        old_file = fname
        set_card_field(card, field, new_val)
        touched_files.add(old_file)
        if field == "subjectArea":
            new_file = safe_subject_filename(new_val)
            if new_file != old_file:
                moved_cards.append((cid, old_file, new_file, card))

    for cid, old_file, new_file, card in moved_cards:
        if card in cards_by_file.get(old_file, []):
            cards_by_file[old_file].remove(card)
        cards_by_file.setdefault(new_file, []).append(card)
        touched_files.add(old_file)
        touched_files.add(new_file)

    write_bank_files(bank_dir, cards_by_file, touched_files)
    print(f"  Updated {len(touched_files)} file(s) in bank/.")
    return len(plan)


def read_outline(path):
    lines = Path(path).read_text(encoding="utf-8").split("\n")
    struct, sem, course, topic, sub = [], None, None, None, None
    for k, ln in enumerate(lines):
        m = re.match(r"^##\s+(?!#)(.+?)\s*$", ln)
        if m:
            sem = m.group(1).strip()
            course = topic = sub = None
            struct.append(("sem", sem, None, None, None, sem, k))
            continue
        m = re.match(r"^###\s+(.+?)\s*(?:\((\d+)\))?\s*$", ln)
        if m:
            course = m.group(1).strip()
            topic = sub = None
            struct.append(("course", sem, course, None, None, course, k))
            continue
        m = re.match(r"^-\s+\*\*(.+?)\*\*", ln)
        if m and course:
            topic = m.group(1).strip()
            sub = None
            struct.append(("topic", sem, course, topic, None, topic, k))
            continue
        m = re.match(r"^ {2,6}-\s+(.+?)\s*(?:\((\d+)\))?\s*(?:<!--.*-->)?\s*$", ln)
        if m and topic:
            sub = m.group(1).strip()
            struct.append(("sub", sem, course, topic, sub, sub, k))
            continue
        m = re.match(r"^ {7,}-\s+(.+?)\s*(?:\((\d+)\))?\s*(?:<!--.*-->)?\s*$", ln)
        if m and sub:
            struct.append(("subsub", sem, course, topic, sub, m.group(1).strip(), k))
    return lines, struct


def bank_counts_from_json(bank_dir):
    c_ss = collections.Counter()
    c_sub = collections.Counter()
    c_top = collections.Counter()
    c_area = collections.Counter()
    total_q = 0
    for p in sorted(bank_dir.glob("*.json")):
        with open(p, encoding="utf-8") as f:
            arr = json.load(f)
        if not isinstance(arr, list):
            continue
        for q in arr:
            if not (q.get("q") or "").strip():
                continue
            total_q += 1
            area = str(q.get("subjectArea") or "").strip()
            topic = str(q.get("topic") or "").strip()
            subs = [x.strip() for x in str(q.get("subtopic") or "").split(";") if x.strip()] or [""]
            subsubs = [x.strip() for x in str(q.get("subsubtopic") or "").split(";") if x.strip()]
            if area:
                c_area[area] += 1
            if area and topic:
                c_top[(area, topic)] += 1
            seen_sub = set()
            for sub in subs:
                if sub and sub not in seen_sub:
                    seen_sub.add(sub)
                    c_sub[(area, topic, sub)] += 1
                elif not sub:
                    c_sub[(area, topic, "")] += 1
                seen_ss = set()
                for ss in subsubs:
                    if ss not in seen_ss:
                        seen_ss.add(ss)
                        c_ss[(area, topic, sub, ss)] += 1
    return c_ss, c_sub, c_top, c_area, total_q


def _flush_sub(course, topic, sub, pending_subsub, c_ss):
    if not course or not topic or not sub:
        return []
    owed = pending_subsub.pop((course, topic, sub), [])
    return [f"        - {ss} ({c_ss[(course, topic, sub, ss)]}){NEW_MARK}" for ss in owed]


def _flush_topic(course, topic, pending_sub, pending_subsub, c_sub, c_ss):
    if not course or not topic:
        return []
    out = []
    for s in pending_sub.pop((course, topic), []):
        out.append(f"    - {s} ({c_sub[(course, topic, s)]}){NEW_MARK}")
        for ss in pending_subsub.pop((course, topic, s), []):
            out.append(f"        - {ss} ({c_ss[(course, topic, s, ss)]}){NEW_MARK}")
    return out


def _flush_course(course, pending_topic, pending_sub, pending_subsub, c_top, c_sub, c_ss):
    if not course:
        return []
    out = []
    for t in pending_topic.pop(course, []):
        out.append(f"- **{t}** ({c_top[(course, t)]}){NEW_MARK}")
        for s in pending_sub.pop((course, t), []):
            out.append(f"    - {s} ({c_sub[(course, t, s)]}){NEW_MARK}")
            for ss in pending_subsub.pop((course, t, s), []):
                out.append(f"        - {ss} ({c_ss[(course, t, s, ss)]}){NEW_MARK}")
    return out


def sync_outline_from_bank(repo_root, bank_dir, dry_run=False):
    """Keep TOPIC OUTLINE.md in sync with bank/*.json (adds missing topics, refreshes counts)."""
    print("[3/6] Checking TOPIC OUTLINE.md against bank/*.json...")
    outline_path = repo_root / "TOPIC OUTLINE.md"
    if not outline_path.exists():
        print("  TOPIC OUTLINE.md not found; skipping.")
        return False

    c_ss, c_sub, c_top, c_area, total_q = bank_counts_from_json(bank_dir)
    lines, struct = read_outline(outline_path)

    have_courses = {c for k, s, c, t, sb, n, i in struct if k == "course"}
    have_topics = {(c, n) for k, s, c, t, sb, n, i in struct if k == "topic"}
    have_subs = {(c, t, n) for k, s, c, t, sb, n, i in struct if k == "sub"}
    have_subsubs = {(c, t, sb, n) for k, s, c, t, sb, n, i in struct if k == "subsub"}

    used_topics = {(a, t) for (a, t) in c_top if t}
    used_subs = {(a, t, s) for (a, t, s) in c_sub if s}
    used_subsubs = {(a, t, s, ss) for (a, t, s, ss) in c_ss if s and ss}
    used_areas = set(c_area)

    unknown_areas = sorted(used_areas - have_courses)
    new_topics = sorted(t for t in used_topics if t[0] in have_courses and t not in have_topics)
    new_subs = sorted(
        s for s in used_subs
        if (s[0], s[1]) in (have_topics | set(new_topics)) and s not in have_subs
    )
    new_subsubs = sorted(
        ss for ss in used_subsubs
        if (ss[0], ss[1], ss[2]) in (have_subs | set(new_subs)) and ss not in have_subsubs
    )

    print(
        f"  Bank total: {total_q} questions | "
        f"new topics: {len(new_topics)}, subtopics: {len(new_subs)}, sub-subtopics: {len(new_subsubs)}"
    )
    if unknown_areas:
        print(f"  Warning: {len(unknown_areas)} subject area(s) not in outline: {', '.join(unknown_areas)}")

    idx_by_line = {i: (k, s, c, t, sb, n) for k, s, c, t, sb, n, i in struct}
    pending_subsub = collections.defaultdict(list)
    for c, t, s, ss in new_subsubs:
        pending_subsub[(c, t, s)].append(ss)
    pending_sub = collections.defaultdict(list)
    for c, t, s in new_subs:
        pending_sub[(c, t)].append(s)
    pending_topic = collections.defaultdict(list)
    for c, t in new_topics:
        pending_topic[c].append(t)

    tot_c = len(have_courses)
    tot_t = len(have_topics) + len(new_topics)
    tot_s = len(have_subs) + len(new_subs)
    tot_ss = len(have_subsubs) + len(new_subsubs)

    out = []
    cur_course = cur_topic = cur_sub = None
    for k, ln in enumerate(lines):
        if ln.startswith("**Totals:"):
            out.append(
                f"**Totals: {tot_c} subject areas / {tot_t} topics / "
                f"{tot_s} subtopics / {tot_ss} sub-subtopics / {total_q} questions.**"
            )
            continue
        info = idx_by_line.get(k)
        if info and info[0] == "course":
            if cur_course:
                out.extend(_flush_sub(cur_course, cur_topic, cur_sub, pending_subsub, c_ss))
                out.extend(_flush_topic(cur_course, cur_topic, pending_sub, pending_subsub, c_sub, c_ss))
                out.extend(_flush_course(cur_course, pending_topic, pending_sub, pending_subsub, c_top, c_sub, c_ss))
            cur_course = info[5]
            cur_topic = cur_sub = None
            out.append(f"### {cur_course}  ({c_area[cur_course]})")
            continue
        if info and info[0] == "topic":
            out.extend(_flush_sub(cur_course, cur_topic, cur_sub, pending_subsub, c_ss))
            out.extend(_flush_topic(cur_course, cur_topic, pending_sub, pending_subsub, c_sub, c_ss))
            cur_topic = info[5]
            cur_sub = None
            out.append(f"- **{cur_topic}** ({c_top[(cur_course, cur_topic)]})")
            continue
        if info and info[0] == "sub":
            out.extend(_flush_sub(cur_course, cur_topic, cur_sub, pending_subsub, c_ss))
            cur_sub = info[5]
            out.append(f"    - {cur_sub} ({c_sub[(cur_course, cur_topic, cur_sub)]})")
            continue
        if info and info[0] == "subsub":
            out.append(f"        - {info[5]} ({c_ss[(cur_course, cur_topic, cur_sub, info[5])]})")
            continue
        if info and info[0] == "sem":
            out.extend(_flush_sub(cur_course, cur_topic, cur_sub, pending_subsub, c_ss))
            out.extend(_flush_topic(cur_course, cur_topic, pending_sub, pending_subsub, c_sub, c_ss))
            out.extend(_flush_course(cur_course, pending_topic, pending_sub, pending_subsub, c_top, c_sub, c_ss))
            cur_course = cur_topic = cur_sub = None
            out.append(ln)
            continue
        out.append(ln)

    out.extend(_flush_sub(cur_course, cur_topic, cur_sub, pending_subsub, c_ss))
    out.extend(_flush_topic(cur_course, cur_topic, pending_sub, pending_subsub, c_sub, c_ss))
    out.extend(_flush_course(cur_course, pending_topic, pending_sub, pending_subsub, c_top, c_sub, c_ss))

    new_text = "\n".join(out)
    old_text = outline_path.read_text(encoding="utf-8")
    if new_text == old_text:
        print("  TOPIC OUTLINE.md is already up to date.")
        return False

    if dry_run:
        print("  [dry-run] TOPIC OUTLINE.md would be updated.")
        return True

    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    bak_dir = repo_root / "QBank App" / "backups" / f"outline-{stamp}"
    bak_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(outline_path, bak_dir / "TOPIC OUTLINE.md")
    tmp = outline_path.with_suffix(".md.saving")
    tmp.write_text(new_text, encoding="utf-8")
    os.replace(tmp, outline_path)
    print(f"  Updated TOPIC OUTLINE.md (backup in {bak_dir}).")
    return True


def gdrive_ls(folder_id):
    res = subprocess.run(
        ["gdrive", "readonly", "ls", folder_id, "--max", "0", "--json"],
        capture_output=True,
        text=True,
        check=True,
    )
    return json.loads(res.stdout or "[]")


def resolve_readings_folder_id(explicit_id=None):
    if explicit_id:
        return explicit_id
    for item in gdrive_ls(DEFAULT_ME_REVIEW_ID):
        if item.get("mimeType") == FOLDER_MIME and item.get("name") == "READINGS":
            return item["id"]
    return DEFAULT_READINGS_ID


def download_readings_from_drive(readings_id, dest_dir, workers=8):
    """Download markdown notes and images from My Drive/ME REVIEW/READINGS/ into dest_dir."""
    print(f"[4/6] Downloading My Drive/ME REVIEW/READINGS/ ({readings_id}) into {dest_dir}...")
    tasks = []

    def walk_drive(folder_id, local_dir):
        entries = gdrive_ls(folder_id)
        subfolders = []
        for item in entries:
            name = item.get("name") or ""
            mime = item.get("mimeType") or ""
            if not name or name.startswith(".") or name.startswith("_"):
                continue
            if mime == FOLDER_MIME:
                if name in SKIP_DIRS:
                    continue
                subfolders.append((item["id"], local_dir / name))
            elif VAULT_EXT_RE.search(name):
                tasks.append((item["id"], local_dir / name))
        return subfolders

    queue = [(readings_id, Path(dest_dir))]
    while queue:
        batch = queue
        queue = []
        with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
            futs = [ex.submit(walk_drive, fid, ldir) for fid, ldir in batch]
            for fut in concurrent.futures.as_completed(futs):
                queue.extend(fut.result())

    print(f"  Found {len(tasks)} vault file(s) (.md + images); downloading with {workers} workers...")

    def fetch_one(file_id, target_path):
        target_path.parent.mkdir(parents=True, exist_ok=True)
        res = subprocess.run(
            ["gdrive", "readonly", "download", file_id, "-o", str(target_path)],
            capture_output=True,
            text=True,
            check=False,
        )
        if res.returncode != 0:
            raise RuntimeError(f"Failed to download {target_path.name} ({file_id}): {res.stderr.strip()}")

    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
        futs = [ex.submit(fetch_one, fid, path) for fid, path in tasks]
        done = 0
        for fut in concurrent.futures.as_completed(futs):
            fut.result()
            done += 1
            if done % 100 == 0 or done == len(tasks):
                print(f"  Downloaded {done}/{len(tasks)} files")

    return len(tasks)


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(line_buffering=True)
    ap = argparse.ArgumentParser(description="Cloud sync for QBank (Linux replacement for SYNC.bat)")
    ap.add_argument("--dry-run", action="store_true", help="Check everything without modifying bank/outline or publishing")
    ap.add_argument("--notes", default="", help="Short release note passed to publish.js")
    ap.add_argument("--app-only", action="store_true", help="Pass --app-only to publish.js")
    ap.add_argument("--skip-readings", action="store_true", help="Skip downloading READINGS/ from Google Drive")
    ap.add_argument("--readings-id", default=DEFAULT_READINGS_ID, help="Drive folder ID for ME REVIEW/READINGS/")
    ap.add_argument("--workers", type=int, default=8, help="Concurrent gdrive download workers (default: 8)")
    ap.add_argument("--force", action="store_true", help="Apply phone edits even when recorded original differs")
    ap.add_argument("--keep-temp", action="store_true", help="Keep temporary READINGS/ download directory")
    args = ap.parse_args()

    app_dir = Path(__file__).resolve().parent.parent
    repo_root = app_dir.parent
    bank_dir = repo_root / "bank"

    if not bank_dir.exists():
        sys.exit(f"FAIL: live master card bank directory not found at {bank_dir}")

    token, token_src = resolve_github_token()
    if not token:
        sys.exit("FAIL: no GitHub token found (set GITHUB_TOKEN/GITHUB_PUBLISH_TOKEN or sign in with gh).")
    print(f"Cloud sync started ({'DRY RUN' if args.dry_run else 'LIVE'}) | GitHub token: {token_src}")

    env = os.environ.copy()
    env["GITHUB_TOKEN"] = token
    env["QB_BANK"] = str(bank_dir)

    temp_dir = None
    try:
        edits_path, _ = pull_phone_edits(app_dir, repo_root, env)
        apply_tag_changes_to_bank(edits_path, bank_dir, dry_run=args.dry_run)
        apply_phone_edits_to_bank(edits_path, bank_dir, dry_run=args.dry_run, force=args.force)
        sync_outline_from_bank(repo_root, bank_dir, dry_run=args.dry_run)

        if not args.skip_readings:
            temp_dir = Path(tempfile.mkdtemp(prefix="qbank_readings_"))
            readings_id = resolve_readings_folder_id(args.readings_id)
            download_readings_from_drive(readings_id, temp_dir, workers=args.workers)
            env["QB_PACKS"] = str(temp_dir)
            env["QB_VAULT"] = str(temp_dir)
        else:
            print("[4/6] Skipping Google Drive READINGS/ download (--skip-readings).")

        print("[5/6] Running build-data.js and test-logic.js...")
        run_step(["node", "tools/build-data.js"], cwd=app_dir, env=env)
        run_step(["node", "tools/test-logic.js"], cwd=app_dir, env=env)

        print("[6/6] Running publish.js...")
        pub_cmd = ["node", "tools/publish.js"]
        if args.dry_run:
            pub_cmd.append("--dry-run")
        if args.app_only:
            pub_cmd.append("--app-only")
        if args.notes:
            pub_cmd.extend(["--notes", args.notes])
        run_step(pub_cmd, cwd=app_dir, env=env)

        print("Cloud sync finished cleanly.")
    finally:
        if temp_dir and temp_dir.exists():
            if args.keep_temp:
                print(f"Kept temp READINGS directory at: {temp_dir}")
            else:
                shutil.rmtree(temp_dir, ignore_errors=True)


if __name__ == "__main__":
    main()
