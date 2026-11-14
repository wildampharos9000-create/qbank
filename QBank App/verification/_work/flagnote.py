"""Put a warning flag and a plain-language note on the cards whose printed key is wrong.

Buckets B3, D and E: the card text is sound, the source's key is not. John's decision is to
keep the card and the printed key exactly as the source has them, and to carry the warning
alongside so it is seen at the moment the answer is revealed.

  Flag     -> a short machine-readable warning, so the column can be filtered
  MY NOTES -> the plain-language explanation, which the app prints under the answer
  Status   -> UNCHECKED, so the app deals the card again; the source is the authority and
              the note says where the source is wrong. Leaving these at UNKNOWN would have
              hidden the card and the warning with it.

The note is built from the Basis, which was written card by card. Nothing is invented here.
"""
import re
import openpyxl
from openpyxl.styles import Alignment

WRAP = Alignment(wrap_text=True, vertical='top')

GRADE = re.compile(r'^\s*\[[^\]]*\]\s*')
PREFIX = re.compile(r'^\s*(RECLASSIFIED[^\]]*\]|WRONG KEY AS PRINTED \d{4}-\d\d-\d\d[:\s]*|'
                    r'DEFECTIVE(?: DATA)? AS PRINTED \d{4}-\d\d-\d\d[:\s]*|'
                    r'KEY NOT REPRODUCIBLE \d{4}-\d\d-\d\d[:\s]*|'
                    r'DEFECTIVE SOURCE ITEM:\s*|DEFECTIVE ROW:\s*)', re.I)
RECLASS = re.compile(
    r'\[RECLASSIFIED[^\]]*\]\s*this card was sitting at UNCHECKED.*?Original finding follows\.\s*',
    re.S | re.I)


def clean(basis):
    """Strip the bookkeeping wrapper off a Basis and leave the finding itself."""
    s = ' '.join(str(basis or '').split())
    # the reclassification wrapper always ends with this sentence; the finding follows it
    if 'Original finding follows.' in s:
        s = s.split('Original finding follows.', 1)[1]
    for _ in range(3):
        s2 = PREFIX.sub('', s)
        s2 = GRADE.sub('', s2)
        if s2 == s:
            break
        s = s2
    s = re.sub(r'\s*Solutions:\s*verification/solutions/\S+\s*$', '', s)
    s = s.strip().lstrip(':;,-').strip()
    if s and s[0].islower():
        s = s[0].upper() + s[1:]
    return s.rstrip('.') + '.'


def kind(basis):
    """Which warning this card needs. Order matters: the more specific tests run first."""
    b = str(basis or '').lower()
    if 'stem is the fragment' in b or 'the subject is gone' in b or 'stem is truncated' in b \
            or 'stem was truncated' in b or 'stem cut' in b or 'stem lost' in b:
        return 'STEM DAMAGED'
    if 'sources split' in b or 'open factual conflict' in b or 'sources disagree' in b:
        return 'SOURCES DISAGREE'
    if 'not among' in b or 'none of the printed' in b or 'not one of the' in b \
            or 'belongs to a different question' in b or 'option set' in b:
        return 'SOURCE DEFECTIVE'
    if 'not reproducible' in b or 'cannot be reproduced' in b or 'does not fit' in b \
            or 'contradict' in b or 'conflicts' in b:
        return 'KEY DISPUTED'
    return 'KEY WRONG AS PRINTED'


LEAD = {
    'STEM DAMAGED': 'The question text is damaged, so read it with care. ',
    'SOURCES DISAGREE': 'Two sources in this bank give different answers. ',
    'SOURCE DEFECTIVE': 'The source itself is defective here, so no printed option is right. ',
    'KEY DISPUTED': 'The printed key is disputed. ',
    'KEY WRONG AS PRINTED': 'The printed key is wrong. ',
}


def apply(xlsx, cards, dry=False):
    wb = openpyxl.load_workbook(xlsx)
    ws = wb.active
    i = {n: k + 1 for k, n in enumerate(c.value for c in ws[1])}
    want = set(cards)
    n = 0
    for r in range(2, ws.max_row + 1):
        cid = ws.cell(r, i['CardID']).value
        if cid not in want:
            continue
        basis = ws.cell(r, i['Basis']).value
        k = kind(basis)
        note = LEAD[k] + clean(basis)
        old = str(ws.cell(r, i['MY NOTES']).value or '').strip()
        if old and 'The printed key' not in old and 'The source itself' not in old:
            note = old.rstrip('.') + '. ' + note
        if not dry:
            ws.cell(r, i['Flag']).value = k + ' - see MY NOTES'
            ws.cell(r, i['Flag']).alignment = WRAP
            ws.cell(r, i['MY NOTES']).value = note
            ws.cell(r, i['MY NOTES']).alignment = WRAP
            ws.cell(r, i['Status']).value = 'UNCHECKED'
            ws.cell(r, i['Status']).alignment = WRAP
            ws.cell(r, i['Basis']).alignment = WRAP
        n += 1
    if not dry:
        wb.save(xlsx)
    return n
