#!/usr/bin/env python3
"""
Deterministic topic checker. Validates every row's Topic against the authoritative
controlled vocabulary (topic_vocab.json from topic_vocab.py). Stronger than the
audit's majority-vote leak test because the vocabulary is human-authored, not derived
from the (possibly corrupt) tags -- this is what catches 'sewage' -> 'Differential
equations' even when the wrong topic isn't common in another subject's rows.

Emits per row (to topic-check.json) one of:
  OK             topic is in this subject's allowed list
  WRONG_SUBJECT  topic belongs to a DIFFERENT subject (hard error)
  PENDING        sentinel 'Unclassified (pending re-tag)' / blank
  UNKNOWN_TOPIC  not in any subject's list (name variant or genuinely off-list)

Usage: python3 topic_check.py "<workbook folder>" --vocab topic_vocab.json
Requires qbank_audit.py (same dir) for the workbook reader.
"""
import sys, os, re, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import qbank_audit as A

def norm(s): return re.sub(r"\s+"," ", re.sub(r"[^a-z0-9 ]"," ", (s or "").lower())).strip()
SENTINEL = {"", "unclassified pending re tag", "unclassified", "untagged", "none"}

def main():
    folder = sys.argv[1]
    vpath = sys.argv[sys.argv.index("--vocab")+1] if "--vocab" in sys.argv else "topic_vocab.json"
    vocab = json.load(open(vpath, encoding="utf-8"))
    # topic(normalized) -> set(subjects that allow it)
    topic_subjects = {}
    for subj in ["MATH","MD","PIPE"]:
        for t in vocab[subj]["topics"]:
            topic_subjects.setdefault(norm(t), set()).add(subj)

    rows = A.build_bank(folder)
    results = {}; counts = {"OK":0,"WRONG_SUBJECT":0,"PENDING":0,"UNKNOWN_TOPIC":0}
    examples = {"WRONG_SUBJECT":[], "UNKNOWN_TOPIC":[]}
    for r in rows:
        t = norm(r["topic"]); key="%s|%s|%s"%(r["group"],r["sheet"],r["no"])
        if t in SENTINEL: verdict="PENDING"
        elif t not in topic_subjects: verdict="UNKNOWN_TOPIC"
        elif r["group"] in topic_subjects[t]: verdict="OK"
        else: verdict="WRONG_SUBJECT"
        counts[verdict]+=1
        if verdict in ("WRONG_SUBJECT","UNKNOWN_TOPIC") and len(examples[verdict])<10:
            examples[verdict].append("%s #%s [%s] %s"%(r["group"],r["no"],r["topic"],r["q"][:45]))
        if verdict!="OK": results[key]={"verdict":verdict,"topic":r["topic"],"group":r["group"]}
    json.dump({"counts":counts,"rows":results}, open("topic-check.json","w",encoding="utf-8"), ensure_ascii=False, indent=0)
    print("topic check:", json.dumps(counts))
    for k in ("WRONG_SUBJECT","UNKNOWN_TOPIC"):
        if examples[k]:
            print("--",k)
            for e in examples[k]: print("   ",e)
    sys.exit(1 if counts["WRONG_SUBJECT"] else 0)

if __name__ == "__main__":
    main()
