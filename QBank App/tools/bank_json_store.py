#!/usr/bin/env python3
"""Shared JSON card-bank store for QBank's post-PC cloud workflow.

Reads and writes `bank/*.json` (one card object per line inside a JSON array,
matching `cloud_sync.py` and `build-data.js`) and adapts between the JSON card
schema and the legacy 22-column dict shape used by Python audit/lint/search/
classification/verification scripts.
"""
import glob
import json
import os
import re
from pathlib import Path

STATUS_UPPER = {"confirmed": "CONFIRMED", "unchecked": "UNCHECKED", "unknown": "UNKNOWN"}


def find_bank_dir(hint=None):
    """Locate the repo's `bank/` directory from a hint path, env var, or script location."""
    if os.environ.get("QB_BANK"):
        p = Path(os.environ["QB_BANK"])
        if p.is_dir():
            return p
    if hint:
        p = Path(hint).resolve()
        if p.is_dir() and any(p.glob("*.json")) and p.name == "bank":
            return p
        for cand in (p / "bank", p.parent / "bank", p.parent.parent / "bank"):
            if cand.is_dir() and any(cand.glob("*.json")):
                return cand
    here = Path(__file__).resolve()
    for anc in here.parents:
        cand = anc / "bank"
        if cand.is_dir() and any(cand.glob("*.json")):
            return cand
    return None


def safe_subject_filename(name):
    cleaned = re.sub(r'[\\/:*?"<>|]', "-", (name or "_Unfiled")).strip()
    return (cleaned or "_Unfiled") + ".json"


def load_bank_files(bank_dir):
    """Load all `bank/*.json` -> (cards_by_file, id_index)."""
    bank_dir = Path(bank_dir)
    cards_by_file = {}
    id_index = {}
    for p in sorted(bank_dir.glob("*.json")):
        with open(p, encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, list):
            continue
        cards_by_file[p.name] = data
        for idx, card in enumerate(data):
            cid = card.get("id")
            if cid:
                id_index[cid] = (p.name, idx, card)
    return cards_by_file, id_index


def load_all_cards(bank_dir):
    """Load all cards as a flat list of raw JSON dicts."""
    cards_by_file, _ = load_bank_files(bank_dir)
    out = []
    for fname in sorted(cards_by_file):
        out.extend(cards_by_file[fname])
    return out


def write_bank_files(bank_dir, cards_by_file, touched_files=None):
    """Atomically write touched `bank/*.json` files (one card per line)."""
    bank_dir = Path(bank_dir)
    targets = sorted(touched_files) if touched_files is not None else sorted(cards_by_file)
    for fname in targets:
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


def card_to_legacy_row(card, row_num=0):
    """Convert a `bank/*.json` card dict to the dict keys expected by qbank_audit / qbank_lint."""
    choices = card.get("choices") or {}
    ans = str(card.get("answer") or "").strip().upper()
    opts = {k: str(choices.get(k) or "").strip() for k in ("A", "B", "C", "D")}
    st = str(card.get("status") or "").strip().upper()
    if st in ("CONFIRMED", "UNCHECKED", "UNKNOWN"):
        status = st
    else:
        status = st
    return {
        "cardid": str(card.get("id") or "").strip(),
        "no": card.get("num", ""),
        "row": row_num,
        "q": str(card.get("q") or "").strip(),
        "opts": opts,
        "a": opts["A"],
        "b": opts["B"],
        "c": opts["C"],
        "d": opts["D"],
        "ans": ans,
        "ans_text": str(card.get("answerText") or "").strip(),
        "type": str(card.get("type") or "").strip(),
        "area": str(card.get("subjectArea") or "").strip(),
        "topic": str(card.get("topic") or "").strip(),
        "subtopic": str(card.get("subtopic") or "").strip(),
        "subsubtopic": str(card.get("subsubtopic") or "").strip(),
        "group": str(card.get("group") or "").strip(),
        "sheet": str(card.get("sheet") or "").strip(),
        "src": str(card.get("source") or "").strip(),
        "orig_q": str(card.get("origQ") or "").strip(),
        "flag": str(card.get("flag") or "").strip(),
        "notes": str(card.get("myNotes") or "").strip(),
        "status": status,
        "basis": str(card.get("basis") or "").strip(),
        "correction": str(card.get("correction") or "").strip(),
        "book": "bank",
    }


def make_card_json(
    card_id,
    num,
    q,
    choices,
    answer,
    answer_text,
    card_type,
    subject_area,
    topic,
    subtopic,
    subsubtopic,
    group,
    sheet,
    source="",
    orig_q="",
    flag="",
    my_notes="",
    status="confirmed",
    basis="",
    correction="",
):
    """Build a canonical `bank/*.json` card dict."""
    ans_u = str(answer or "").strip().upper()
    clean_choices = {k: str(v).strip() for k, v in (choices or {}).items() if k in ("A", "B", "C", "D") and str(v).strip()}
    st_l = str(status or "unchecked").strip().lower()
    if st_l not in ("confirmed", "unchecked", "unknown"):
        st_l = "unchecked"
    obj = {
        "id": str(card_id).strip(),
        "num": num,
        "q": str(q or "").strip(),
        "choices": clean_choices,
        "answer": ans_u,
        "answers": [ans_u] if ans_u else [],
        "answerText": str(answer_text or "").strip(),
        "type": str(card_type or "").strip(),
        "subjectArea": str(subject_area or "").strip(),
        "topic": str(topic or "").strip(),
        "subtopic": str(subtopic or "").strip(),
        "subsubtopic": str(subsubtopic or "").strip(),
        "group": str(group or "").strip(),
        "sheet": str(sheet or "").strip(),
        "source": str(source or "").strip(),
        "origQ": str(orig_q or "").strip(),
        "flag": str(flag or "").strip(),
        "myNotes": str(my_notes or "").strip(),
        "status": st_l,
        "basis": str(basis or "").strip(),
        "correction": str(correction or "").strip(),
    }
    return obj
