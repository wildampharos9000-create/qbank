"""Source-parsing & self-evolving Topic Web pipeline for 04-SOURCES.

Incorporates the existing PC workflow (intake.py / classify.py / topic_web.py /
add_cards.py) while routing heavy parsing to Gemini Spark Scheduled Tasks and
tracking Gemini quota usage via a Learning-Mode -> Plan-Mode controller.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
from datetime import datetime, timedelta
from pathlib import Path

try:
    import pymupdf as fitz  # type: ignore
except ImportError:
    import fitz  # type: ignore

BUNDLE_ROOT = Path(r"h:\My Drive\GEMINI-READING-PACKS-BUNDLE")
SOURCES_ROOT = BUNDLE_ROOT / "04-SOURCES"
TO_EXTRACT_DIR = SOURCES_ROOT / "To extract"
INBOX_DIR = SOURCES_ROOT / "INBOX"
SET_ASIDE_DIR = SOURCES_ROOT / "_SET-ASIDE"
PARSED_DIR = BUNDLE_ROOT / "06-PARSED"
STATUS_MD = TO_EXTRACT_DIR / "_READ" / "STATUS.md"
QUEUE_MD = BUNDLE_ROOT / "QUEUE-SOURCES.md"
INVENTORY_JSON = PARSED_DIR / "inventory.json"

QBANK_ROOT = Path(r"c:\Users\mqrkd\Desktop\ME REVIEW\QBANK")
QUOTA_MODEL_JSON = QBANK_ROOT / "_CONTEXT" / "gemini-quota-model.json"

SET_ASIDE_PATTERNS = (
    re.compile(r"looksfam", re.I),
    re.compile(r"caltech", re.I),
    re.compile(r"calculator\s*tech", re.I),
    re.compile(r"\s*\(1\)\.[a-z0-9]+$", re.I),
)
IGNORE_EXTS = {".ini", ".db", ".lnk", ".tmp", ".zip", ".rar", ".7z"}
EXCEL_EXTS = {".xlsx", ".xlsm", ".xls", ".csv"}
DOC_EXTS = {".pdf", ".pptx", ".ppt", ".docx", ".doc", ".txt", ".md", ".jpg", ".jpeg", ".png", ".webp"}


def parse_status_md(path: Path) -> set[str]:
    """Return relative paths under To extract that are already extracted with 0 new."""
    done: set[str] = set()
    if not path.exists():
        return done
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if not line.startswith("|"):
            continue
        parts = [p.strip() for p in line.split("|")]
        if len(parts) < 6:
            continue
        file_col, _, _, _, new_col = parts[1:6]
        if "(extracted before:" in file_col and new_col == "0":
            clean = re.sub(r"\s*\(extracted before:[^)]+\)\s*$", "", file_col).strip()
            done.add(clean.replace("/", "\\").lower())
    return done


def inspect_pdf(path: Path) -> tuple[int, bool]:
    """Return (page_count, is_scanned) for a PDF using PyMuPDF."""
    try:
        doc = fitz.open(str(path))
        pages = len(doc)
        if pages == 0:
            doc.close()
            return 0, True
        sample_idxs = sorted({0, pages // 4, pages // 2, (3 * pages) // 4, pages - 1})
        chars = 0
        sampled = 0
        for idx in sample_idxs:
            if 0 <= idx < pages:
                chars += len(doc[idx].get_text("text").strip())
                sampled += 1
        doc.close()
        avg_chars = chars / max(1, sampled)
        return pages, (avg_chars < 60)
    except Exception:
        return 0, True


def classify_file(path: Path, rel_from_bucket: str, bucket: str, already_done: set[str]) -> dict:
    """Classify one file into SET-ASIDE, ALREADY-DONE, LOCAL-EXCEL, BOOK-ENRICHMENT, or REVIEW-EXTRACTION."""
    size_bytes = path.stat().st_size
    size_mb = round(size_bytes / (1024 * 1024), 2)
    ext = path.suffix.lower()
    norm_rel = rel_from_bucket.replace("/", "\\").lower()

    if bucket == "To extract" and norm_rel in already_done:
        track = "ALREADY-DONE"
    elif size_bytes == 0 or ext in IGNORE_EXTS or any(p.search(path.name) or p.search(rel_from_bucket) for p in SET_ASIDE_PATTERNS):
        track = "SET-ASIDE"
    elif ext in EXCEL_EXTS:
        track = "LOCAL-EXCEL"
    elif ext not in DOC_EXTS:
        track = "SET-ASIDE"
    else:
        lower_rel = norm_rel
        is_book_dir = any(
            marker in lower_rel
            for marker in ("pdf_books\\", "textbooks\\", "reference books\\", "reference books (from md reviewer)\\")
        )
        pages, is_scanned = (inspect_pdf(path) if ext == ".pdf" else (1, ext in {".jpg", ".jpeg", ".png", ".webp"}))
        if is_book_dir or pages >= 150:
            track = "BOOK-ENRICHMENT"
        else:
            track = "REVIEW-EXTRACTION"
        return {
            "bucket": bucket,
            "priority": 1 if bucket == "To extract" else 2,
            "rel_path": rel_from_bucket.replace("\\", "/"),
            "full_path": str(path),
            "name": path.name,
            "ext": ext,
            "size_mb": size_mb,
            "pages": pages,
            "is_scanned": is_scanned,
            "track": track,
        }

    return {
        "bucket": bucket,
        "priority": 1 if bucket == "To extract" else 2,
        "rel_path": rel_from_bucket.replace("\\", "/"),
        "full_path": str(path),
        "name": path.name,
        "ext": ext,
        "size_mb": size_mb,
        "pages": 0,
        "is_scanned": False,
        "track": track,
    }


def build_batches(items: list[dict]) -> list[dict]:
    """Group REVIEW-EXTRACTION and BOOK-ENRICHMENT items into Gemini Spark batches."""
    batches: list[dict] = []
    # Priority 1: To extract review extraction -> group small files by parent folder, 1 batch per >=15 page file
    review_items = sorted(
        [i for i in items if i["track"] == "REVIEW-EXTRACTION"],
        key=lambda x: (x["priority"], x["rel_path"]),
    )
    small_groups: dict[tuple[int, str], list[dict]] = {}
    for item in review_items:
        if item["pages"] >= 15 or item["size_mb"] >= 5.0:
            batches.append({
                "batch_id": f"P{item['priority']}-REV-{len(batches)+1:03d}",
                "priority": item["priority"],
                "track": "REVIEW-EXTRACTION",
                "title": item["name"],
                "files": [item],
                "total_pages": item["pages"],
                "total_mb": round(item["size_mb"], 2),
                "has_scanned": item["is_scanned"],
            })
        else:
            parent = "/".join(item["rel_path"].split("/")[:-1]) or item["bucket"]
            small_groups.setdefault((item["priority"], parent), []).append(item)

    for (prio, parent), grp in sorted(small_groups.items()):
        chunk: list[dict] = []
        chunk_pages = 0
        chunk_mb = 0.0
        for item in grp:
            if chunk and (len(chunk) >= 12 or chunk_pages + item["pages"] > 60 or chunk_mb + item["size_mb"] > 25):
                batches.append({
                    "batch_id": f"P{prio}-GRP-{len(batches)+1:03d}",
                    "priority": prio,
                    "track": "REVIEW-EXTRACTION",
                    "title": f"{parent} ({len(chunk)} files)",
                    "files": chunk,
                    "total_pages": chunk_pages,
                    "total_mb": round(chunk_mb, 2),
                    "has_scanned": any(f["is_scanned"] for f in chunk),
                })
                chunk, chunk_pages, chunk_mb = [], 0, 0.0
            chunk.append(item)
            chunk_pages += item["pages"]
            chunk_mb += item["size_mb"]
        if chunk:
            batches.append({
                "batch_id": f"P{prio}-GRP-{len(batches)+1:03d}",
                "priority": prio,
                "track": "REVIEW-EXTRACTION",
                "title": f"{parent} ({len(chunk)} files)",
                "files": chunk,
                "total_pages": chunk_pages,
                "total_mb": round(chunk_mb, 2),
                "has_scanned": any(f["is_scanned"] for f in chunk),
            })

    book_items = sorted(
        [i for i in items if i["track"] == "BOOK-ENRICHMENT"],
        key=lambda x: (x["priority"], x["size_mb"]),
    )
    for item in book_items:
        batches.append({
            "batch_id": f"P{item['priority']}-BOOK-{len(batches)+1:03d}",
            "priority": item["priority"],
            "track": "BOOK-ENRICHMENT",
            "title": item["name"],
            "files": [item],
            "total_pages": item["pages"],
            "total_mb": round(item["size_mb"], 2),
            "has_scanned": item["is_scanned"],
        })

    return sorted(batches, key=lambda b: (b["priority"], 0 if b["track"] == "REVIEW-EXTRACTION" else 1, b["total_pages"]))


def pick_calibration_tasks(batches: list[dict], limit: int = 8) -> list[dict]:
    """Select up to 8 diverse calibration batches (small text, medium review, scanned, book)."""
    chosen: list[dict] = []
    seen_ids: set[str] = set()

    def add_first(pred):
        for b in batches:
            if b["batch_id"] not in seen_ids and pred(b):
                chosen.append(b)
                seen_ids.add(b["batch_id"])
                return

    add_first(lambda b: b["track"] == "REVIEW-EXTRACTION" and not b["has_scanned"] and b["total_pages"] <= 20)
    add_first(lambda b: b["track"] == "REVIEW-EXTRACTION" and not b["has_scanned"] and 20 < b["total_pages"] <= 60)
    add_first(lambda b: b["track"] == "REVIEW-EXTRACTION" and b["has_scanned"] and b["total_pages"] <= 30)
    add_first(lambda b: b["track"] == "BOOK-ENRICHMENT" and not b["has_scanned"] and b["total_mb"] <= 20)
    add_first(lambda b: b["track"] == "REVIEW-EXTRACTION" and 50 < b["total_pages"] <= 120)
    add_first(lambda b: b["track"] == "REVIEW-EXTRACTION" and b["has_scanned"] and b["total_pages"] > 30)
    add_first(lambda b: b["track"] == "BOOK-ENRICHMENT" and b["total_mb"] > 20)
    for b in batches:
        if len(chosen) >= limit:
            break
        if b["batch_id"] not in seen_ids:
            chosen.append(b)
            seen_ids.add(b["batch_id"])
    return chosen[:limit]


def cmd_scan() -> None:
    PARSED_DIR.mkdir(parents=True, exist_ok=True)
    already_done = parse_status_md(STATUS_MD)
    items: list[dict] = []

    for bucket, root in (("To extract", TO_EXTRACT_DIR), ("INBOX", INBOX_DIR)):
        if not root.exists():
            continue
        for dirpath, dirnames, filenames in os.walk(root):
            dirnames[:] = [d for d in dirnames if d not in {"_READ", "_References", "_SET-ASIDE"}]
            for fname in sorted(filenames):
                fpath = Path(dirpath) / fname
                rel = str(fpath.relative_to(root))
                items.append(classify_file(fpath, rel, bucket, already_done))

    batches = build_batches(items)
    calibration = pick_calibration_tasks(batches, limit=8)

    counts: dict[str, dict[str, int]] = {}
    for it in items:
        counts.setdefault(it["bucket"], {}).setdefault(it["track"], 0)
        counts[it["bucket"]][it["track"]] += 1

    payload = {
        "scanned_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "counts": counts,
        "batches": batches,
        "calibration_ids": [b["batch_id"] for b in calibration],
        "local_excel": [i for i in items if i["track"] == "LOCAL-EXCEL"],
        "set_aside": [i for i in items if i["track"] == "SET-ASIDE"],
    }
    INVENTORY_JSON.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    lines = [
        "# Gemini Spark Source-Parsing Queue (`04-SOURCES`)",
        "",
        f"Generated: {payload['scanned_at']} by `source_pipeline.py scan`",
        "",
        "## Summary Counts",
        "",
        "| Bucket | REVIEW-EXTRACTION | BOOK-ENRICHMENT | LOCAL-EXCEL | SET-ASIDE | ALREADY-DONE |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for bkt in ("To extract", "INBOX"):
        c = counts.get(bkt, {})
        lines.append(
            f"| {bkt} | {c.get('REVIEW-EXTRACTION', 0)} | {c.get('BOOK-ENRICHMENT', 0)} | "
            f"{c.get('LOCAL-EXCEL', 0)} | {c.get('SET-ASIDE', 0)} | {c.get('ALREADY-DONE', 0)} |"
        )
    lines += [
        "",
        f"Total Gemini Spark batches: **{len(batches)}**",
        "",
        "## Learning Mode Calibration Tasks (First 8)",
        "",
        "| Batch ID | Priority | Track | Title | Files | Pages | Size (MB) | Scanned? |",
        "|---|---|---|---:|---:|---:|---:|---|",
    ]
    for b in calibration:
        lines.append(
            f"| {b['batch_id']} | P{b['priority']} | {b['track']} | {b['title']} | "
            f"{len(b['files'])} | {b['total_pages']} | {b['total_mb']} | {'Yes' if b['has_scanned'] else 'No'} |"
        )

    lines += [
        "",
        "## Full Batch Queue",
        "",
        "| Batch ID | Priority | Track | Title | Files | Pages | Size (MB) | Scanned? |",
        "|---|---:|---|---:|---:|---:|---:|---|",
    ]
    for b in batches:
        lines.append(
            f"| {b['batch_id']} | P{b['priority']} | {b['track']} | {b['title']} | "
            f"{len(b['files'])} | {b['total_pages']} | {b['total_mb']} | {'Yes' if b['has_scanned'] else 'No'} |"
        )

    lines += ["", "## Local Excel Question Banks (0 Gemini Quota)", ""]
    for it in payload["local_excel"]:
        lines.append(f"- `{it['bucket']}/{it['rel_path']}` ({it['size_mb']} MB)")

    lines += ["", "## Non-Parsable / Set-Aside Candidates", ""]
    for it in payload["set_aside"]:
        lines.append(f"- `{it['bucket']}/{it['rel_path']}` ({it['size_mb']} MB)")

    QUEUE_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps({"counts": counts, "total_batches": len(batches), "calibration": len(calibration)}, indent=2))


def cmd_set_aside(apply: bool) -> None:
    if not INVENTORY_JSON.exists():
        raise SystemExit("Run `source_pipeline.py scan` first.")
    inv = json.loads(INVENTORY_JSON.read_text(encoding="utf-8"))
    moved = 0
    for it in inv["set_aside"]:
        src = Path(it["full_path"])
        if not src.exists():
            continue
        dst = SET_ASIDE_DIR / it["bucket"] / it["rel_path"].replace("/", "\\")
        if apply:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(src), str(dst))
        moved += 1
        print(f"{'MOVED' if apply else 'WOULD MOVE'}: {src} -> {dst}")
    print(f"Total set-aside {'moved' if apply else 'candidates'}: {moved}")


def fit_quota_model(model: dict) -> dict:
    """Fit simple conservative cost parameters and check if Learning Mode can graduate."""
    obs = model.get("observations", [])
    if len(obs) < 3:
        return model
    # Compute cost per effective page (scanned pages weighted 2.5x text pages)
    ratios = []
    for o in obs:
        eff_pages = max(1.0, o["text_pages"] + 2.5 * o["scanned_pages"] + 0.5 * o["size_mb"])
        delta = max(0.5, o["quota_after_pct"] - o["quota_before_pct"])
        ratios.append(delta / eff_pages)
    avg_per_eff = sum(ratios) / len(ratios)
    # Conservative 1.25x safety buffer
    model["coeffs"]["per_eff_page_pct"] = round(avg_per_eff * 1.25, 4)

    if len(obs) >= 8:
        errs = []
        for o in obs:
            eff_pages = max(1.0, o["text_pages"] + 2.5 * o["scanned_pages"] + 0.5 * o["size_mb"])
            pred = eff_pages * avg_per_eff
            actual = max(0.5, o["quota_after_pct"] - o["quota_before_pct"])
            errs.append(abs(pred - actual) / actual)
        mean_err = sum(errs) / len(errs)
        model["mean_rel_error"] = round(mean_err, 3)
        if mean_err <= 0.15:
            model["mode"] = "plan"
    return model


def cmd_quota_log(batch_id: str, before: float, after: float, duration_min: float) -> None:
    inv = json.loads(INVENTORY_JSON.read_text(encoding="utf-8"))
    batch = next((b for b in inv["batches"] if b["batch_id"] == batch_id), None)
    if not batch:
        raise SystemExit(f"Batch {batch_id} not found in inventory.json")
    model = json.loads(QUOTA_MODEL_JSON.read_text(encoding="utf-8"))
    text_pages = 0 if batch["has_scanned"] else batch["total_pages"]
    scanned_pages = batch["total_pages"] if batch["has_scanned"] else 0
    model["observations"].append({
        "batch_id": batch_id,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "track": batch["track"],
        "text_pages": text_pages,
        "scanned_pages": scanned_pages,
        "size_mb": batch["total_mb"],
        "quota_before_pct": before,
        "quota_after_pct": after,
        "delta_pct": round(after - before, 2),
        "duration_min": duration_min,
    })
    model = fit_quota_model(model)
    QUOTA_MODEL_JSON.write_text(json.dumps(model, indent=2), encoding="utf-8")
    print(json.dumps({"mode": model["mode"], "observations": len(model["observations"]), "coeffs": model["coeffs"]}, indent=2))


def cmd_plan_waves(start_iso: str, current_used: float = 0.0) -> None:
    inv = json.loads(INVENTORY_JSON.read_text(encoding="utf-8"))
    model = json.loads(QUOTA_MODEL_JSON.read_text(encoding="utf-8"))
    per_eff = model["coeffs"].get("per_eff_page_pct", 0.35)
    base_pct = model["coeffs"].get("base_per_task_pct", 2.0)
    cap_pct = model.get("wave_quota_cap_pct", 80.0)
    done_ids = {o["batch_id"] for o in model.get("observations", [])} | set(model.get("completed_batch_ids", []))
    remaining = [b for b in inv["batches"] if b["batch_id"] not in done_ids]

    first_cap = max(0.0, cap_pct - current_used)
    waves: list[list[dict]] = []
    cur: list[dict] = []
    cur_pct = 0.0
    wave_cap = first_cap
    shifted = False
    for b in remaining:
        eff = max(1.0, (b["total_pages"] * (2.5 if b["has_scanned"] else 1.0)) + 0.5 * b["total_mb"])
        est = round(min(cap_pct, eff * per_eff + base_pct), 1)
        b_copy = dict(b, est_quota_pct=est)
        if not waves and not cur and est > wave_cap:
            # Not enough headroom in current window after independent user chat usage: shift to next reset
            shifted = True
            wave_cap = cap_pct
        if cur and (cur_pct + est > wave_cap or len(cur) >= 7):
            waves.append(cur)
            cur, cur_pct = [], 0.0
            wave_cap = cap_pct
        cur.append(b_copy)
        cur_pct += est
    if cur:
        waves.append(cur)

    t0 = datetime.strptime(start_iso, "%Y-%m-%d %H:%M")
    if shifted:
        t0 = t0 + timedelta(minutes=model.get("wave_spacing_minutes", 315))
    for idx, w in enumerate(waves[:10], start=1):
        wt = t0 + timedelta(minutes=model.get("wave_spacing_minutes", 315) * (idx - 1))
        tot = round(sum(x["est_quota_pct"] for x in w), 1)
        print(f"Wave {idx} ({wt.strftime('%Y-%m-%d %H:%M')}, est {tot}%): " + ", ".join(x["batch_id"] for x in w))
    print(f"Total waves planned: {len(waves)} (current_used={current_used}%, first_wave_headroom={first_cap}%)")


def main() -> None:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("scan")
    sa = sub.add_parser("set-aside")
    sa.add_argument("--apply", action="store_true")
    ql = sub.add_parser("quota-log")
    ql.add_argument("batch_id")
    ql.add_argument("before", type=float)
    ql.add_argument("after", type=float)
    ql.add_argument("--duration", type=float, default=0.0)
    pw = sub.add_parser("plan-waves")
    pw.add_argument("--start", default=datetime.now().strftime("%Y-%m-%d %H:%M"))
    pw.add_argument("--current-used", type=float, default=0.0)
    args = ap.parse_args()
    if args.cmd == "scan":
        cmd_scan()
    elif args.cmd == "set-aside":
        cmd_set_aside(args.apply)
    elif args.cmd == "quota-log":
        cmd_quota_log(args.batch_id, args.before, args.after, args.duration)
    elif args.cmd == "plan-waves":
        cmd_plan_waves(args.start, args.current_used)


if __name__ == "__main__":
    main()
