#!/usr/bin/env python3
"""Append extracted question rows to a sheet in an .xlsx question bank, safely.

- Creates the sheet with the standard header if it doesn't exist.
- Numbers rows 1..N in the `No.` column automatically (continuing if rows exist).
- Refuses to write if the workbook looks open in Excel (lock file present), so it
  never corrupts a file the user has open.
- Leaves `Flag` and `MY NOTES` untouched (those belong to the user / verifier).

rows.json is a list of objects keyed by any of the schema columns, e.g.:
    [{"Question": "...", "A": "...", "B": "...", "C": "...", "D": "...",
      "Answer": "C", "Answer text": "...", "Source": "MDSP4.pdf", "Orig Q#": "12"}]

Usage:
    python load_to_xlsx.py "Question Bank (Master).xlsx" "Thermo (PIPE)" rows.json
"""
import argparse, json, os, sys

HEADER = ["No.", "Question", "A", "B", "C", "D", "Answer",
          "Answer text", "Flag", "MY NOTES", "Source", "Orig Q#"]

def lock_present(path):
    d, name = os.path.split(os.path.abspath(path))
    # Excel lock file is ~$<name>; also treat a stale ~$ as a warning
    return os.path.exists(os.path.join(d, "~$" + name))

def main():
    ap = argparse.ArgumentParser(description="Safely append question rows to an xlsx sheet.")
    ap.add_argument("workbook")
    ap.add_argument("sheet")
    ap.add_argument("rows_json")
    ap.add_argument("--force", action="store_true",
                    help="write even if a lock file is detected (not recommended)")
    a = ap.parse_args()
    try:
        import openpyxl
    except ImportError:
        sys.exit("openpyxl not installed: pip install openpyxl --break-system-packages")

    if lock_present(a.workbook) and not a.force:
        sys.exit(f"REFUSING: '{a.workbook}' looks open in Excel (lock file present). "
                 "Close it, or save to a '- by subject' copy instead.")

    rows = json.load(open(a.rows_json, encoding="utf-8"))
    if os.path.exists(a.workbook):
        wb = openpyxl.load_workbook(a.workbook)
    else:
        wb = openpyxl.Workbook(); wb.remove(wb.active)

    if a.sheet in wb.sheetnames:
        ws = wb[a.sheet]
    else:
        ws = wb.create_sheet(a.sheet)
        ws.append(HEADER)

    col = {h: i + 1 for i, h in enumerate(HEADER)}
    start_no = ws.max_row  # header is row 1, so existing data ends here
    next_num = start_no   # first appended row gets this number (== existing count)

    for r in rows:
        ws.append([""] * len(HEADER))
        rr = ws.max_row
        ws.cell(rr, col["No."]).value = next_num
        next_num += 1
        for key, val in r.items():
            if key in col and key not in ("No.",):
                ws.cell(rr, col[key]).value = val

    wb.save(a.workbook)
    print(f"appended {len(rows)} rows to '{a.sheet}' in {a.workbook} "
          f"(now {ws.max_row - 1} data rows)")

if __name__ == "__main__":
    main()
