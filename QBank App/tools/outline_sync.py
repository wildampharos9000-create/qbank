#!/usr/bin/env python3
"""Keep TOPIC OUTLINE.md in step with the workbook.

The outline is the closed vocabulary: the audit asks whether each card's Topic belongs to
its Subject Area, and it asks the outline. So a topic invented in the app has to be
registered here, or every card filed under it reads as a leak.

    python3 outline_sync.py                 # report what is missing, and refresh the counts
    python3 outline_sync.py --write         # rewrite the file

What it does, and does not do:
  * ADDS a topic or subtopic that the workbook uses and the outline lacks, under the right
    subject area, at the end of that area's list. New entries are marked so they can be
    reviewed and moved into the right order by hand.
  * REFRESHES the (n) counts on every line.
  * NEVER removes a course, topic or subtopic. An entry that has dropped to zero questions
    is kept and shown as (0) - the Differential Equations course sat at zero for months and
    deleting it would have quietly narrowed the vocabulary.
  * NEVER invents a subject area. A card whose Subject Area is not a course in the outline
    is reported and left alone: the course list is the curriculum, not something a tagging
    mistake gets to extend.
"""
import argparse
import collections
import os
import re
import shutil
import sys
from datetime import datetime

import openpyxl

MASTER = "MASTER Question Bank.xlsx"
OUTLINE = "TOPIC OUTLINE.md"
SHEET = "Questions"
NEW_MARK = "  <!-- added by outline_sync -->"


def read_outline(path):
    """-> (lines, structure) where structure is [(kind, semester, course, topic, name, idx)]."""
    lines = open(path, encoding="utf-8").read().split("\n")
    struct, sem, course, topic = [], None, None, None
    for k, ln in enumerate(lines):
        m = re.match(r"^##\s+(?!#)(.+?)\s*$", ln)
        if m:
            sem = m.group(1).strip(); course = topic = None
            struct.append(("sem", sem, None, None, sem, k)); continue
        m = re.match(r"^###\s+(.+?)\s*(?:\((\d+)\))?\s*$", ln)
        if m:
            course = m.group(1).strip(); topic = None
            struct.append(("course", sem, course, None, course, k)); continue
        m = re.match(r"^-\s+\*\*(.+?)\*\*", ln)
        if m and course:
            topic = m.group(1).strip()
            struct.append(("topic", sem, course, topic, topic, k)); continue
        m = re.match(r"^\s{2,}-\s+(.+?)\s*(?:\((\d+)\))?\s*(?:<!--.*-->)?\s*$", ln)
        if m and topic:
            struct.append(("sub", sem, course, topic, m.group(1).strip(), k))
    return lines, struct


def bank_counts(xl):
    """(area, topic, sub) -> count, plus the sets actually used."""
    ws = openpyxl.load_workbook(xl, read_only=True, data_only=True)[SHEET]
    rows = ws.iter_rows(values_only=True)
    head = next(rows)
    i = {n: k for k, n in enumerate(head)}
    c = collections.Counter()
    for r in rows:
        if not r[i["Question"]]:
            continue
        area = str(r[i["Subject Area"]] or "").strip()
        topic = str(r[i["Topic"]] or "").strip()
        # a card may carry several subtopics ("A; B"), as the app allows; count it under each
        subs = [x.strip() for x in str(r[i["Subtopic"]] or "").split(";") if x.strip()] or [""]
        for sub in subs:
            c[(area, topic, sub)] += 1
    return c


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--folder", default=".")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()

    xl = os.path.join(a.folder, MASTER)
    ol = os.path.join(a.folder, OUTLINE)
    for p in (xl, ol):
        if not os.path.exists(p):
            sys.exit("FAIL: %r not found." % p)

    counts = bank_counts(xl)
    lines, struct = read_outline(ol)

    have_courses = {c for k, s, c, t, n, i in struct if k == "course"}
    have_topics = {(c, n) for k, s, c, t, n, i in struct if k == "topic"}
    have_subs = {(c, t, n) for k, s, c, t, n, i in struct if k == "sub"}

    used_topics = {(a_, t) for (a_, t, s_) in counts if t}
    used_subs = {(a_, t, s_) for (a_, t, s_) in counts if s_}
    used_areas = {a_ for (a_, t, s_) in counts if a_}

    unknown_areas = sorted(used_areas - have_courses)
    new_topics = sorted(t for t in used_topics if t[0] in have_courses and t not in have_topics)
    new_subs = sorted(s for s in used_subs if (s[0], s[1]) in have_topics | set(new_topics)
                      and s not in have_subs)

    print("subject areas in the workbook that the outline does not define: %d" % len(unknown_areas))
    for x in unknown_areas:
        print("   !! %s  (cards filed here are invisible to the topic check)" % x)
    print("topics to add   : %d" % len(new_topics))
    for c, t in new_topics:
        print("   + %s > %s" % (c, t))
    print("subtopics to add: %d" % len(new_subs))
    for c, t, s in new_subs:
        print("   + %s > %s > %s" % (c, t, s))

    # ---- rebuild the file ----
    out = []
    idx_by_line = {i: (k, s, c, t, n) for k, s, c, t, n, i in struct}
    pending_sub = collections.defaultdict(list)   # (course, topic) -> [names]
    for c, t, s in new_subs:
        pending_sub[(c, t)].append(s)
    pending_topic = collections.defaultdict(list)  # course -> [names]
    for c, t in new_topics:
        pending_topic[c].append(t)

    def n_sub(c, t, s):
        return counts[(c, t, s)]

    def n_topic(c, t):
        return sum(v for (a_, t_, s_), v in counts.items() if a_ == c and t_ == t)

    def n_course(c):
        return sum(v for (a_, t_, s_), v in counts.items() if a_ == c)

    cur_course = cur_topic = None
    for k, ln in enumerate(lines):
        info = idx_by_line.get(k)
        if info and info[0] == "course":
            # flush anything owed to the previous course
            if cur_course:
                out.extend(flush_topic(cur_course, cur_topic, pending_sub, n_sub))
                out.extend(flush_course(cur_course, pending_topic, pending_sub, n_topic, n_sub))
            cur_course = info[4]; cur_topic = None
            out.append("### %s  (%d)" % (cur_course, n_course(cur_course)))
            continue
        if info and info[0] == "topic":
            out.extend(flush_topic(cur_course, cur_topic, pending_sub, n_sub))
            cur_topic = info[4]
            out.append("- **%s** (%d)" % (cur_topic, n_topic(cur_course, cur_topic)))
            continue
        if info and info[0] == "sub":
            out.append("    - %s (%d)" % (info[4], n_sub(cur_course, cur_topic, info[4])))
            continue
        if info and info[0] == "sem":
            out.extend(flush_topic(cur_course, cur_topic, pending_sub, n_sub))
            out.extend(flush_course(cur_course, pending_topic, pending_sub, n_topic, n_sub))
            cur_course = cur_topic = None
            out.append(ln)
            continue
        out.append(ln)
    out.extend(flush_topic(cur_course, cur_topic, pending_sub, n_sub))
    out.extend(flush_course(cur_course, pending_topic, pending_sub, n_topic, n_sub))

    text = "\n".join(out)
    if not a.write:
        print("\nDry run. Re-run with --write to rewrite %s." % OUTLINE)
        return
    with open(ol, encoding="utf-8") as f:
        if f.read() == text:                     # nothing new: no rewrite, no backup folder
            print("\n%s already holds every topic in the workbook; not rewritten." % OUTLINE)
            return
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    bak = os.path.join(a.folder, "QBank App", "backups", "outline-%s" % stamp)
    os.makedirs(bak, exist_ok=True)
    shutil.copy(ol, os.path.join(bak, OUTLINE))
    with open(ol + ".saving", "w", encoding="utf-8") as f:   # swap in whole, so a stopped sync never leaves half an outline
        f.write(text)
    os.replace(ol + ".saving", ol)
    print("\nRewrote %s. Backup: %s" % (OUTLINE, bak))


def flush_topic(course, topic, pending_sub, n_sub):
    """Subtopics owed to the topic we are leaving."""
    if not course or not topic:
        return []
    owed = pending_sub.pop((course, topic), [])
    return ["    - %s (%d)%s" % (s, n_sub(course, topic, s), NEW_MARK) for s in owed]


def flush_course(course, pending_topic, pending_sub, n_topic, n_sub):
    """Topics owed to the course we are leaving, with their subtopics."""
    if not course:
        return []
    out = []
    for t in pending_topic.pop(course, []):
        out.append("- **%s** (%d)%s" % (t, n_topic(course, t), NEW_MARK))
        for s in pending_sub.pop((course, t), []):
            out.append("    - %s (%d)%s" % (s, n_sub(course, t, s), NEW_MARK))
    return out


if __name__ == "__main__":
    main()
