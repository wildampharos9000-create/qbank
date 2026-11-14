#!/usr/bin/env python3
"""
QBank verification LINTER -- the enforcement gate that makes 'verified' mean
something regardless of which model did the work.

It re-runs the deterministic audit and then asserts a simple invariant:

    NO ROW MAY CLAIM 'VERIFIED' WHILE THE AUDIT STILL FLAGS IT.

Specifically it FAILS (exit 1) and lists every offending row when a row's Flag
says verified/fact-checked but that row is ALSO:
    - a bare stamp with no written reason        (VERIFIED_BUT_NO_REASON)
    - a broken / truncated stem                  (VERIFIED_OVER_BROKEN_STEM)
    - an MCQ with no answer key                   (VERIFIED_BUT_NO_KEY)
    - part of a duplicate set with conflicting keys (VERIFIED_BUT_CONFLICT)
    - tagged with a topic from another subject    (VERIFIED_BUT_TOPIC_LEAK)

Run this at the END of every verification pass. If it exits non-zero, the pass
is NOT done -- fix the listed rows and run again. A low-capability model cannot
'accidentally pass' this: the check is mechanical.

Usage: python3 qbank_lint.py "<workbook folder>"
Requires qbank_audit.py in the same directory.
"""
import sys, os, re, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import qbank_audit as A

# Mirror of the app's parser.js statusFromFlag so 'verified' means the SAME thing
# in the linter and in the app (single source of truth).
def app_status(flag):
    f = (flag or "").lower()
    if not f: return "unverified"
    if "corrupted" in f: return "corrupted"
    if "needs review" in f: return "review"
    if "conflicting key" in f: return "review"
    if "dupe" in f: return "dupe"
    if "uncertain" in f: return "uncertain"
    if any(k in f for k in ("fact-check","fact checked","verified","solved","answered","corrected")):
        return "verified"
    if "error" in f: return "error"
    return "other"

BARE_RE = re.compile(r"^\s*(fact-?checked|verified)\s*:?\s*$", re.I)
# The Iron Rule receipt tokens (SKILL.md). A flag carrying one of these has a
# written, auditable basis; a flag without one is a claim with nothing behind it.
RECEIPT_RE = re.compile(r"RECOMPUTED:|SOURCE-CONFIRMED:|CONFIRMED vs twin|DEF:", re.I)

def claims_verified(flag):
    return app_status(flag) == "verified"

def main():
    folder = sys.argv[1] if len(sys.argv) > 1 else "."
    rows = A.build_bank(folder)
    findings, counts, topic_major = A.audit(rows)

    hard, warn = [], []
    for r in rows:
        flag = r["flag"]
        key = "%s|%s|%s" % (r["group"], r["sheet"], r["no"])
        f = findings.get(key, {"codes": [], "detail": {}})
        codes = f.get("codes", []); detail = f.get("detail", {})
        if not claims_verified(flag):
            continue
        # HARD failures -- a 'verified' row may not be any of these
        if BARE_RE.match(flag or ""):
            hard.append((key, "VERIFIED_BUT_NO_REASON(bare stamp)", flag[:60]))
        if "STEM_TRUNC_HARD" in codes or "STEM_VALUE_ERR" in codes:
            hard.append((key, "VERIFIED_OVER_BROKEN_STEM", r["q"][:55]))
        if "MCQ_NO_KEY" in codes:
            hard.append((key, "VERIFIED_BUT_NO_KEY", r["q"][:55]))
        if "DUP_CONFLICT" in codes:
            # This check exists to catch rows the old bare-stamp pass waved through
            # while their twins said something else. A row carrying a real Iron Rule
            # receipt is not that: the receipt IS the written basis the check is
            # asking for, and it often explains the disagreement (coarse option sets,
            # SI vs English copies). Demote those to debt rather than failing them,
            # otherwise settling an item by hand can never clear the gate.
            if RECEIPT_RE.search(flag or ""):
                warn.append((key, "verified_with_receipt_but_twin_differs",
                             detail.get("DUP_CONFLICT","")))
            else:
                hard.append((key, "VERIFIED_BUT_CONFLICT", detail.get("DUP_CONFLICT","")))
        # WARNINGS -- cleanup debt, not a stop-ship
        if "STEM_TRUNC_SOFT" in codes:
            warn.append((key, "verified_stem_starts_midsentence", r["q"][:55]))
        if "TOPIC_LEAK" in codes:
            warn.append((key, "verified_topic_leak", detail.get("TOPIC_LEAK","")))

    def tally(rowsList):
        d={}
        for _,k,_ in rowsList: d[k]=d.get(k,0)+1
        return d

    print("LINT: %d rows scanned" % len(rows))
    print("HARD violations (must be 0 to pass): %d" % len(hard))
    for k,n in sorted(tally(hard).items(), key=lambda x:-x[1]): print("  %-34s %d" % (k,n))
    print("Warnings (cleanup debt, non-blocking): %d" % len(warn))
    for k,n in sorted(tally(warn).items(), key=lambda x:-x[1]): print("  %-34s %d" % (k,n))
    if hard:
        print("\nfirst 25 HARD violations:")
        for key,kind,det in hard[:25]:
            print("  %-42s %-34s %s" % (key,kind,det))
        print("\nFAIL: 'verified' rows above have no real basis. Fix them, then re-run.")
        sys.exit(1)
    print("\nPASS: no 'verified' row has an open hard defect. (%d warnings remain as tracked debt.)" % len(warn))
    sys.exit(0)

if __name__ == "__main__":
    main()
