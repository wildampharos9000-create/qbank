#!/usr/bin/env python3
"""
QBank deterministic audit engine.
Scans the ME-board question-bank workbooks and flags every mechanically-detectable
data-quality defect. It makes NO factual judgements and consumes NO model time -- it
is the reliable backbone the answer-verification / topic-tagging skills run FIRST,
so that a low-capability model only has to resolve the residue.

Usage:
    python3 qbank_audit.py "<folder with the 3 workbooks>" [--out <dir>]

Outputs (in --out, default = ./audit):
    audit-findings.json   per-row findings, keyed "GROUP|Sheet|No."
    audit-report.md       human-readable summary + examples

Detected defect codes (see FLAG_TAXONOMY in the skill):
    EMPTY_STAMP     Flag is a bare 'FACT-CHECKED:' with no reason -> unearned badge
    NO_FLAG         Flag column empty -> never reviewed
    STEM_VALUE_ERR  stem contains a spreadsheet error (#VALUE!, #REF!, ...)
    STEM_TRUNC_HARD stem almost certainly corrupted (too short / no letters)
    STEM_TRUNC_SOFT stem starts mid-sentence (lowercase) -> beginning lost in extraction
    MCQ_NO_KEY      two or more options but no answer key or answer text
    OPTION_BLEED    an option cell contains 'Answer:' / another question's text
    FEW_OPTIONS     looks like an MCQ (A & B present) but < 4 options
    TOPIC_MISSING   no Topic tag
    TOPIC_LEAK      Topic belongs to a different subject (MATH/MD/PIPE)
    DUP_CONFLICT    same stem elsewhere with a DIFFERENT answer key
    DUP             exact duplicate stem (informational)
"""
import sys, os, re, json, argparse
from collections import defaultdict, Counter
import openpyxl

GROUP_FILES = {
    "MATH": "MATH Question Bank.xlsx",
    "MD":   "MD Question Bank.xlsx",
    "PIPE": "PIPE Question Bank.xlsx",
}
SENTINEL_TOPICS = {"", "unclassified (pending re-tag)", "(untagged)", "unclassified", "none"}

COLS = ["No.","Question","A","B","C","D","Answer","Answer text","Type","Flag",
        "MY NOTES","Source","Orig Q#","Topic","Subtopic"]

def col_index(header):
    idx = {}
    for i, h in enumerate(header):
        key = str(h).strip().lower() if h is not None else ""
        idx[key] = i
    def g(name): return idx.get(name.lower(), None)
    return g

def norm_stem(s):
    s = re.sub(r"\s+", " ", str(s or "").strip().lower())
    return re.sub(r"[\s:;.,?]+$", "", s)

DANGLING = re.compile(r"\b(is|are|of|the|a|an|to|by|with|as|for|in|on|known as|called)\s*:?\s*$", re.I)
ERR_RE   = re.compile(r"#(VALUE|REF|NAME|DIV/0|N/A|NULL|NUM)\b", re.I)

def analyse_stem(q):
    """Detect corrupted / truncated stems. HARD = almost certainly broken;
    SOFT = starts mid-sentence (first non-space char is a lowercase letter), a
    strong signal the extractor lost the beginning (e.g. 'sewage is known as:').
    Deliberately does NOT flag numeral-led ('10 to the...') or fill-in ('___ is')
    stems, which are complete."""
    q = str(q or "").strip()
    if not q:
        return ["STEM_TRUNC_HARD"], "empty stem"
    if ERR_RE.search(q):
        return ["STEM_VALUE_ERR"], "spreadsheet error in stem"
    letters = re.sub(r"[^A-Za-z]", "", q)
    codes = []
    if len(q) < 6 or len(letters) < 4:
        codes.append("STEM_TRUNC_HARD")
    else:
        first = q[0]
        if first.isascii() and first.isalpha() and first.islower():
            codes.append("STEM_TRUNC_SOFT")
    if not codes:
        return [], ""
    return codes, "len %d, starts %r" % (len(q), q[:14])

def build_bank(folder):
    """Return list of row dicts across all workbooks (read-only, data values)."""
    rows = []
    for group, fname in GROUP_FILES.items():
        path = os.path.join(folder, fname)
        if not os.path.exists(path):
            print("WARN missing workbook:", path, file=sys.stderr); continue
        wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
        for ws in wb.worksheets:
            it = ws.iter_rows(values_only=True)
            try:
                header = next(it)
            except StopIteration:
                continue
            g = col_index(header)
            for rownum, r in enumerate(it, start=2):
                def cell(name):
                    i = g(name)
                    return "" if (i is None or i >= len(r) or r[i] is None) else str(r[i]).strip()
                q = cell("Question")
                if not q:
                    continue
                rows.append({
                    "group": group, "sheet": ws.title, "row": rownum,
                    "no": cell("No."), "q": q,
                    "opts": {L: cell(L) for L in ["A","B","C","D"]},
                    "answer": re.sub(r"[^A-Da-d]","", cell("Answer"))[:1].upper(),
                    "answer_text": cell("Answer text"),
                    "flag": cell("Flag"), "topic": cell("Topic"),
                    "subtopic": cell("Subtopic"), "source": cell("Source"),
                })
        wb.close()
    return rows

def audit(rows):
    # --- topic -> majority subject
    topic_group = defaultdict(Counter)
    for r in rows:
        t = r["topic"].lower()
        if t and t not in SENTINEL_TOPICS:
            topic_group[t][r["group"]] += 1
    topic_major = {t: c.most_common(1)[0][0] for t, c in topic_group.items()}

    # --- duplicate stems
    by_stem = defaultdict(list)
    for r in rows:
        by_stem[norm_stem(r["q"])].append(r)

    findings = {}
    counts = Counter()

    def add(r, code, detail=""):
        key = "%s|%s|%s" % (r["group"], r["sheet"], r["no"])
        f = findings.setdefault(key, {"group": r["group"], "sheet": r["sheet"],
                                      "no": r["no"], "q": r["q"][:120], "codes": [], "detail": {}})
        if code not in f["codes"]:
            f["codes"].append(code); counts[code] += 1
        if detail: f["detail"][code] = detail

    for r in rows:
        flag = r["flag"]
        # 1. flag integrity
        if not flag:
            add(r, "NO_FLAG")
        elif re.match(r"^fact-?checked:?\s*$", flag, re.I):
            add(r, "EMPTY_STAMP")
        # 2. stem integrity
        for code, detail in [ (c, "") for c in [] ]:  # placeholder
            pass
        scodes, sdet = analyse_stem(r["q"])
        for c in scodes:
            add(r, c, sdet)
        # 3. options / key
        nonempty = [L for L in ["A","B","C","D"] if r["opts"][L]]
        is_mcq = len(nonempty) >= 2
        if is_mcq and not r["answer"] and not r["answer_text"]:
            add(r, "MCQ_NO_KEY")
        if r["opts"]["A"] and r["opts"]["B"] and len(nonempty) < 4:
            add(r, "FEW_OPTIONS", "%d options" % len(nonempty))
        for L in ["A","B","C","D"]:
            v = r["opts"][L]
            if v and (re.search(r"\banswer\s*:", v, re.I) or re.search(r"^\s*\d+[\).]\s+\w", v)):
                add(r, "OPTION_BLEED", "opt %s: %s" % (L, v[:40]))
                break
        # 4. topic
        t = r["topic"].lower()
        if not r["topic"]:
            add(r, "TOPIC_MISSING")
        elif t in SENTINEL_TOPICS:
            add(r, "TOPIC_PENDING")
        else:
            maj = topic_major.get(t)
            if maj and maj != r["group"]:
                add(r, "TOPIC_LEAK", "tagged '%s' (belongs to %s)" % (r["topic"], maj))

    # 5. duplicates / conflicts
    for stem, grp in by_stem.items():
        if len(grp) < 2:
            continue
        keys = set(x["answer"] for x in grp if x["answer"])
        for r in grp:
            if len(keys) > 1:
                add(r, "DUP_CONFLICT", "keys seen: %s" % ",".join(sorted(keys)))
            else:
                add(r, "DUP", "%d copies" % len(grp))

    return findings, counts, topic_major

def per_group_topic_leak(rows, topic_major):
    tot = Counter(); leak = Counter()
    for r in rows:
        tot[r["group"]] += 1
        t = r["topic"].lower()
        if r["topic"] and t not in SENTINEL_TOPICS:
            maj = topic_major.get(t)
            if maj and maj != r["group"]:
                leak[r["group"]] += 1
    return {g: (leak[g], tot[g]) for g in tot}

def write_report(out, rows, findings, counts, leak_by_group):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "audit-findings.json"), "w", encoding="utf-8") as f:
        json.dump({"generated": "deterministic", "total_rows": len(rows),
                   "counts": dict(counts), "rows": findings}, f, ensure_ascii=False, indent=0)
    order = ["STEM_VALUE_ERR","STEM_TRUNC_HARD","STEM_TRUNC_SOFT","OPTION_BLEED",
             "MCQ_NO_KEY","FEW_OPTIONS","EMPTY_STAMP","NO_FLAG",
             "TOPIC_MISSING","TOPIC_LEAK","DUP_CONFLICT","DUP"]
    ex = defaultdict(list)
    for key, f in findings.items():
        for c in f["codes"]:
            if len(ex[c]) < 6:
                ex[c].append("%s #%s  %s" % (f["group"], f["no"], f["q"][:70]))
    lines = ["# QBank deterministic audit", "",
             "Total question rows scanned: **%d**" % len(rows),
             "Rows with >=1 finding: **%d**" % len(findings), "",
             "## Defect counts", "", "| Code | Count | Meaning |", "|---|---:|---|"]
    meaning = {
        "STEM_VALUE_ERR":"spreadsheet error in stem","STEM_TRUNC_HARD":"stem almost certainly corrupted",
        "STEM_TRUNC_SOFT":"stem starts mid-sentence (beginning lost)","OPTION_BLEED":"option cell holds another Q / 'Answer:'",
        "MCQ_NO_KEY":"options present, no answer key","FEW_OPTIONS":"MCQ with < 4 options",
        "EMPTY_STAMP":"bare FACT-CHECKED: (unearned badge)","NO_FLAG":"never reviewed",
        "TOPIC_MISSING":"no topic tag","TOPIC_LEAK":"topic belongs to another subject",
        "DUP_CONFLICT":"duplicate stem with conflicting key","DUP":"exact duplicate stem"}
    for c in order:
        if counts.get(c): lines.append("| %s | %d | %s |" % (c, counts[c], meaning[c]))
    lines += ["", "## Topic-leak rate by subject", "", "| Subject | Leaked | Total | % |", "|---|---:|---:|---:|"]
    for g,(lk,tt) in leak_by_group.items():
        lines.append("| %s | %d | %d | %d%% |" % (g, lk, tt, round(100*lk/tt) if tt else 0))
    lines += ["", "## Examples per defect", ""]
    for c in order:
        if c in ex:
            lines.append("**%s** (%s)" % (c, meaning[c]))
            for e in ex[c]: lines.append("- " + e)
            lines.append("")
    with open(os.path.join(out, "audit-report.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder")
    ap.add_argument("--out", default=os.path.join(os.getcwd(), "audit"))
    a = ap.parse_args()
    rows = build_bank(a.folder)
    findings, counts, topic_major = audit(rows)
    leak = per_group_topic_leak(rows, topic_major)
    write_report(a.out, rows, findings, counts, leak)
    print("scanned %d rows; %d flagged; report -> %s" % (len(rows), len(findings), a.out))
    for c, n in counts.most_common():
        print("  %-16s %d" % (c, n))

if __name__ == "__main__":
    main()
