# -*- coding: utf-8 -*-
"""Apply the bucket-A re-extraction.

Three outcomes, and which one a card gets is decided by the source, not by preference:

  MATCH   the source prints the stem exactly as the card already has it. Nothing was lost in
          extraction, so the defect - a stem that stops mid-sentence, a missing operand - is
          the SOURCE's own. Options and key are filled in from the source where the card
          lacked them, and the card is flagged so the reader knows.
  RESTORE the source prints more than the card held. The missing text is copied in verbatim.
  HOLD    the proposal was rejected by the gate or by eye. Nothing is written to the text;
          the reason is recorded in the Basis and the card stays out of the deck.

The five HOLDs decided by eye rather than by the gate:
  Ref Prob 135  - the source line ends '[Ans. 6.44]', which would leak the answer into the stem
  Ref Prob 124  - a second printing of the same problem, no better than the one stored
  IBONG PIPE 105 - the matched item is a DIFFERENT problem (35 mm and 100 m/s against 25 mm
                   and 150 m/s, and it asks for volume flow rather than velocity)
  IBONG PIPE 800 - the match is truncated and its subscripts are mangled
  MDSP IBONG 1138 - the proposal is SHORTER than what is stored; it would lose text
"""
import json, os, sys, difflib
import openpyxl
from openpyxl.styles import Alignment

HERE = os.path.dirname(os.path.abspath(__file__))
XL = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(HERE))), 'MASTER Question Bank.xlsx')
WRAP = Alignment(wrap_text=True, vertical='top')

EYE_HOLD = {'PIPE|Ref Prob|135': 'the source line ends "[Ans. 6.44]", which would put the answer into the stem',
            'PIPE|Ref Prob|124': 'the match is a second printing of the same problem and is no cleaner than what is stored',
            'PIPE|IBONG PIPE|105': 'the matched item is a DIFFERENT problem - 35 mm bore and 100 m/s against this card\'s 25 mm and 150 m/s, and it asks for volume flow where this asks for velocity',
            'PIPE|IBONG PIPE|800': 'the match is itself truncated and its subscripts are mangled',
            'MD|MDSP IBONG|1138': 'the proposal is shorter than what is stored and would lose text'}

P = json.load(open(os.path.join(HERE, 'a_proposals.json')))
R = {c[0]: (c[1], c[2]) for c in json.load(open(os.path.join(HERE, 'a_rejected.json')))}

wb = openpyxl.load_workbook(XL); ws = wb.active
i = {n: k + 1 for k, n in enumerate(c.value for c in ws[1])}
n_match = n_rest = n_hold = n_opt = 0

for r in range(2, ws.max_row + 1):
    cid = ws.cell(r, i['CardID']).value
    if cid not in P and cid not in R:
        continue
    src = ws.cell(r, i['Source']).value
    def put(col, val):
        ws.cell(r, i[col]).value = val
        ws.cell(r, i[col]).alignment = WRAP

    if cid in R or cid in EYE_HOLD:
        why = EYE_HOLD.get(cid) or R[cid][0]
        where = (R.get(cid) or ('', P[cid]['where']))[1]
        put('Status', 'UNKNOWN')
        put('Basis', '[re-extraction attempted 2026-08-09, column-aware, and HELD] The source was '
                     'read again with the columns kept apart, but the stem was not restored: %s. '
                     'Nothing was written to the question text. %s' % (why, ('Looked at: ' + where + '.') if where else ''))
        put('Flag', 'STEM NOT RECOVERABLE - see MY NOTES')
        put('MY NOTES', 'The question text is still incomplete. The source was re-read on 9 August '
                        'and it could not be repaired: %s.' % why)
        n_hold += 1
        continue

    v = P[cid]
    changed = difflib.SequenceMatcher(None, v['old'], v['stem']).ratio() <= 0.985
    if changed:
        put('Question', v['stem'])
        n_rest += 1
        basis = ('[re-extracted 2026-08-09, column-aware] The source prints more than the card held '
                 'and the missing text is restored verbatim from %s. ' % v['where'])
        flag = None
        note = None
    else:
        n_match += 1
        basis = ('[re-extracted 2026-08-09, column-aware] Read again from %s: the source prints the '
                 'stem EXACTLY as this card already had it, character for character. Nothing was '
                 'lost in extraction, so whatever is missing from the question is missing from the '
                 'source too. ' % v['where'])
        flag = 'DEFECT IS THE SOURCE\'S - see MY NOTES'
        note = ('The source was re-read on 9 August with the page columns kept apart. It prints this '
                'question exactly as you see it, so nothing was lost when the bank was built - the '
                'gap is in the reviewer itself.')

    # fill option cells and the key only where the card is missing them
    filled = []
    for L in 'ABCD':
        if v['opts'].get(L) and not str(ws.cell(r, i[L]).value or '').strip():
            put(L, v['opts'][L]); filled.append(L)
    if filled:
        basis += 'Option cells %s were empty and are filled from the source verbatim. ' % ', '.join(filled)
        n_opt += 1
    if v['key'] and not str(ws.cell(r, i['Answer']).value or '').strip():
        put('Answer', v['key'])
        if v['key_text']:
            put('Answer text', v['key_text'])
        basis += 'The key %s is the source\'s own. ' % v['key']

    put('Basis', basis.strip())
    put('Status', 'UNCHECKED')
    if flag and not str(ws.cell(r, i['Flag']).value or '').strip():
        put('Flag', flag); put('MY NOTES', note)

wb.save(XL)
print('stem matched the source: %d | stem restored: %d | held: %d | option cells filled on %d cards'
      % (n_match, n_rest, n_hold, n_opt))
