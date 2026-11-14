#!/usr/bin/env python3
"""
Authoritative controlled vocabulary: subject (MATH/MD/PIPE) -> allowed topics ->
subtopics, for the ME board bank. This CLOSED LIST is what the tagger picks from; a
topic not in a subject's list may not be assigned to that subject's question -- the
rule that stops 'sewage' -> 'Differential equations'.

Sources (human-authored, NOT derived from the possibly-corrupt tags):
  - TAXONOMY.md      : '## GROUP I/II/III' headers give each course its SUBJECT.
                       GROUP I = MATH, GROUP II = PIPE, GROUP III = MD.
  - TOPIC OUTLINE.md : '### course' / '- **topic**' give the topic NAMES the bank
                       actually uses. Each outline course is mapped to a subject via
                       its matching taxonomy course.

Usage: python3 topic_vocab.py "<folder with TAXONOMY.md + TOPIC OUTLINE.md>" [--out topic_vocab.json]
"""
import sys, os, re, json

GROUP_TO_SUBJECT = {"I": "MATH", "II": "PIPE", "III": "MD"}
# outline courses whose names don't fuzzy-match a taxonomy course:
OVERRIDES = {"dc and ac machinery":"PIPE", "heat transfer":"PIPE",
             "control engineering":"PIPE", "basic occupational safety and health":"PIPE"}

def norm(s):
    s = s.lower()
    s = re.sub(r"\(.*?\)", "", s)          # drop parentheticals
    s = re.sub(r"[^a-z0-9 ]", " ", s)
    return re.sub(r"\s+", " ", s).strip()

def taxonomy_course_subject(md):
    """course(normalized) -> subject, from TAXONOMY.md GROUP headers."""
    out = {}
    subj = None
    for line in md.splitlines():
        m = re.match(r"^##\s+GROUP\s+([IVX]+)\b", line)
        if m:
            subj = GROUP_TO_SUBJECT.get(m.group(1)); continue
        m = re.match(r"^###\s+(.+?)\s*$", line)
        if m and subj:
            out[norm(m.group(1))] = subj
    return out

def outline_courses(md):
    """[(course, [(topic,[sub,...]),...]), ...] from TOPIC OUTLINE.md."""
    courses = []; cur = None; topic = None
    for line in md.splitlines():
        m = re.match(r"^###\s+(.+?)\s*(?:\(\d+\))?\s*$", line)
        if m:
            cur = {"name": m.group(1).strip(), "topics": []}; courses.append(cur); topic=None; continue
        m = re.match(r"^-\s+\*\*(.+?)\*\*\s*(?:\(\d+\))?\s*$", line)
        if m and cur:
            topic = {"name": m.group(1).strip(), "subs": []}; cur["topics"].append(topic); continue
        m = re.match(r"^\s{2,}-\s+(.+?)\s*(?:\(\d+\))?\s*$", line)
        if m and cur and cur["topics"]:
            cur["topics"][-1]["subs"].append(m.group(1).strip())
    return courses

def match_subject(course_name, tax):
    n = norm(course_name)
    if n in OVERRIDES: return OVERRIDES[n]
    if n in tax: return tax[n]
    # startswith / shared-leading-words
    for k, subj in tax.items():
        if k.startswith(n) or n.startswith(k): return subj
    n0 = n.split()[0] if n.split() else ""
    for k, subj in tax.items():
        if k.split() and k.split()[0] == n0 and n0 not in ("basic","engineering","machine"):
            return subj
    return None

def main():
    folder = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else "."
    out = "topic_vocab.json"
    if "--out" in sys.argv: out = sys.argv[sys.argv.index("--out")+1]
    tax = taxonomy_course_subject(open(os.path.join(folder,"TAXONOMY.md"),encoding="utf-8").read())
    courses = outline_courses(open(os.path.join(folder,"TOPIC OUTLINE.md"),encoding="utf-8").read())
    vocab = {"MATH":{"topics":{}}, "MD":{"topics":{}}, "PIPE":{"topics":{}}, "_unmapped":[]}
    for c in courses:
        subj = match_subject(c["name"], tax)
        if not subj:
            vocab["_unmapped"].append(c["name"]); continue
        for t in c["topics"]:
            vocab[subj]["topics"].setdefault(t["name"], [])
            for s in t["subs"]:
                if s not in vocab[subj]["topics"][t["name"]]:
                    vocab[subj]["topics"][t["name"]].append(s)
    json.dump(vocab, open(out,"w",encoding="utf-8"), ensure_ascii=False, indent=1)
    for subj in ["MATH","MD","PIPE"]:
        print("%s: %d topics" % (subj, len(vocab[subj]["topics"])))
    if vocab["_unmapped"]: print("UNMAPPED outline courses:", vocab["_unmapped"])

if __name__ == "__main__":
    main()
