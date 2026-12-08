"""Read-only local deduplication of INBOX Excel question banks against MASTER Question Bank.xlsx.

Reads the LOCAL-EXCEL list from GEMINI-READING-PACKS-BUNDLE/06-PARSED/inventory.json,
uses QBank App/tools/bank_search.py (BankIndex.load()) to match each question row,
and writes excel-dedupe-report.md + excel-new-candidates.json without touching Excel.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import openpyxl

TOOLS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS_DIR))
import bank_search  # type: ignore

PARSED_DIR = Path(r"h:\My Drive\GEMINI-READING-PACKS-BUNDLE\06-PARSED")
INVENTORY_JSON = PARSED_DIR / "inventory.json"
REPORT_MD = PARSED_DIR / "excel-dedupe-report.md"
CANDIDATES_JSON = PARSED_DIR / "excel-new-candidates.json"

STEM_HEADERS = {"question", "stem", "problem", "item", "q", "text"}
OPT_HEADERS = {"a", "b", "c", "d", "opt_a", "opt_b", "opt_c", "opt_d", "option a", "option b", "option c", "option d", "choice a", "choice b", "choice c", "choice d"}
ANS_HEADERS = {"answer", "ans", "key", "correct", "correct answer", "answer text"}


def detect_columns(header_row: tuple) -> dict[str, int]:
    """Map semantic column roles from a header row."""
    cols: dict[str, int] = {}
    for idx, val in enumerate(header_row):
        if val is None:
            continue
        s = str(val).strip().lower()
        if s in STEM_HEADERS and "stem" not in cols:
            cols["stem"] = idx
        elif s in {"a", "opt_a", "option a", "choice a"} and "a" not in cols:
            cols["a"] = idx
        elif s in {"b", "opt_b", "option b", "choice b"} and "b" not in cols:
            cols["b"] = idx
        elif s in {"c", "opt_c", "option c", "choice c"} and "c" not in cols:
            cols["c"] = idx
        elif s in {"d", "opt_d", "option d", "choice d"} and "d" not in cols:
            cols["d"] = idx
        elif s in ANS_HEADERS and "ans" not in cols:
            cols["ans"] = idx
    return cols


def extract_rows_from_workbook(path: Path) -> list[dict]:
    """Extract question-like rows from all sheets of an Excel file."""
    rows_out: list[dict] = []
    wb = openpyxl.load_workbook(str(path), read_only=True, data_only=True)
    try:
        for sheet_name in wb.sheetnames:
            ws = wb[sheet_name]
            it = ws.iter_rows(values_only=True)
            cols: dict[str, int] = {}
            header_idx = -1
            for r_idx, row in enumerate(it, start=1):
                if r_idx <= 10 and not cols:
                    maybe = detect_columns(row)
                    if "stem" in maybe:
                        cols = maybe
                        header_idx = r_idx
                        continue
                if not row or all(v is None or str(v).strip() == "" for v in row):
                    continue
                if cols:
                    stem_val = row[cols["stem"]] if cols["stem"] < len(row) else None
                    stem = str(stem_val).strip() if stem_val is not None else ""
                    if len(stem) < 12:
                        continue
                    rows_out.append({
                        "sheet": sheet_name,
                        "row": r_idx,
                        "stem": stem,
                        "a": str(row[cols["a"]]).strip() if "a" in cols and cols["a"] < len(row) and row[cols["a"]] is not None else "",
                        "b": str(row[cols["b"]]).strip() if "b" in cols and cols["b"] < len(row) and row[cols["b"]] is not None else "",
                        "c": str(row[cols["c"]]).strip() if "c" in cols and cols["c"] < len(row) and row[cols["c"]] is not None else "",
                        "d": str(row[cols["d"]]).strip() if "d" in cols and cols["d"] < len(row) and row[cols["d"]] is not None else "",
                        "ans": str(row[cols["ans"]]).strip() if "ans" in cols and cols["ans"] < len(row) and row[cols["ans"]] is not None else "",
                    })
                else:
                    # Fallback if no header row matched: longest text cell >= 25 chars
                    texts = [str(v).strip() for v in row if v is not None and len(str(v).strip()) >= 25]
                    if texts and r_idx > 1:
                        rows_out.append({
                            "sheet": sheet_name,
                            "row": r_idx,
                            "stem": max(texts, key=len),
                            "a": "", "b": "", "c": "", "d": "", "ans": "",
                        })
    finally:
        wb.close()
    return rows_out


def main() -> None:
    inv = json.loads(INVENTORY_JSON.read_text(encoding="utf-8"))
    excel_items = inv.get("local_excel", [])
    idx = bank_search.BankIndex.load()

    summary_rows = []
    all_new = []

    for item in excel_items:
        fpath = Path(item["full_path"])
        if not fpath.exists():
            summary_rows.append((item["rel_path"], 0, 0, 0, "MISSING"))
            continue
        try:
            qrows = extract_rows_from_workbook(fpath)
        except Exception as exc:
            summary_rows.append((item["rel_path"], 0, 0, 0, f"ERROR: {exc}"))
            continue

        dups = 0
        new_items = []
        for qr in qrows:
            hits = idx.search(qr["stem"], top=1)
            top_sim = hits[0]["sim"] if hits else 0.0
            if top_sim >= 0.88:
                dups += 1
            else:
                new_items.append({
                    "source": item["rel_path"],
                    "sheet": qr["sheet"],
                    "row": qr["row"],
                    "stem": qr["stem"],
                    "a": qr["a"],
                    "b": qr["b"],
                    "c": qr["c"],
                    "d": qr["d"],
                    "ans": qr["ans"],
                    "best_bank_sim": round(top_sim, 3),
                    "best_bank_id": (hits[0].get("card_id") or hits[0].get("id") or "") if hits else "",
                })
        all_new.extend(new_items)
        summary_rows.append((item["rel_path"], len(qrows), dups, len(new_items), "OK"))

    CANDIDATES_JSON.write_text(json.dumps(all_new, indent=2, ensure_ascii=False), encoding="utf-8")

    lines = [
        "# Local Excel Deduplication Report (`INBOX`)",
        "",
        "| File | Extracted Rows | Already in Bank (`sim >= 0.88`) | New Candidates | Status |",
        "|---|---:|---:|---:|---|",
    ]
    tot_r = tot_d = tot_n = 0
    for rel, r_cnt, d_cnt, n_cnt, st in summary_rows:
        tot_r += r_cnt
        tot_d += d_cnt
        tot_n += n_cnt
        lines.append(f"| `{rel}` | {r_cnt} | {d_cnt} | {n_cnt} | {st} |")
    lines.append(f"| **TOTAL** | **{tot_r}** | **{tot_d}** | **{tot_n}** | |")
    REPORT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(json.dumps({"files": len(summary_rows), "total_rows": tot_r, "dups": tot_d, "new_candidates": tot_n}, indent=2))


if __name__ == "__main__":
    main()
