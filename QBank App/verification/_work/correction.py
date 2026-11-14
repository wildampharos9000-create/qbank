# -*- coding: utf-8 -*-
"""Give every flagged card an explicit Correction, alongside its warning.

The warning already lives in `Flag` and the reasoning in `MY NOTES`. What was missing was
the correction stated on its own, short enough to read at a glance and separable from the
prose - so it can be rendered as its own line in the app and filtered in the spreadsheet.

This builds a first draft by pulling the corrective sentence out of the note. It is a draft:
every one is read afterwards and the ones that do not stand on their own are rewritten by
hand. Nothing here invents a fact; the sentence it lifts was written when the card was
verified.
"""
import re

LEADS = [
    'The printed key is wrong.',
    'The printed key is disputed.',
    'The source itself is defective here, so no printed option is right.',
    'The question text is damaged, so read it with care.',
    'Two sources in this bank give different answers.',
]

# a sentence that states what the answer actually is
CUE = re.compile(
    r'(?i)\b(the (right|correct|real|true) (answer|value|term|figure|reading)|'
    r'the answer (is|should be|to the stem)|should (read|be)|'
    r'is in fact|only option [A-D]|none of the (four|printed)|'
    r'is the [A-Z]{2,}|is [A-Z]{3,}\b)')

STOP = re.compile(r'(?i)\bsource is the only authority\b\.?')


def sentences(text):
    t = ' '.join((text or '').split())
    for lead in LEADS:
        if t.startswith(lead):
            t = t[len(lead):].strip()
            break
    t = STOP.sub('', t).strip()
    # split on sentence ends, but not on decimals or abbreviations like "in."
    parts = re.split(r'(?<=[.?!])\s+(?=[A-Z0-9])', t)
    return [p.strip() for p in parts if p.strip()]


def draft(note):
    ss = sentences(note)
    if not ss:
        return ''
    for s in ss:
        if CUE.search(s):
            return s if len(s) <= 240 else s[:237].rstrip() + '...'
    return ss[0] if len(ss[0]) <= 240 else ss[0][:237].rstrip() + '...'
