# -*- coding: utf-8 -*-
"""Apply the mid-sentence-stem rescan.

RESTORE  the source prints more than the card held - the opening is copied in verbatim
MATCH    the source prints the stem exactly as the card has it, so the truncation is the
         reviewer's own. Nothing is written to the text; the card is flagged so a reader
         knows the gap is not ours and no later pass re-does this work.
HOLD     the source could not be read confidently. Recorded, not touched.
"""
import json, os, sys
import openpyxl
from openpyxl.styles import Alignment

HERE = os.path.dirname(os.path.abspath(__file__))
XL = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(HERE))), 'MASTER Question Bank.xlsx')
W = Alignment(wrap_text=True, vertical='top')

P = json.load(open(os.path.join(HERE, 'soft_proposals.json')))
R = {c[0]: (c[1], c[2]) for c in json.load(open(os.path.join(HERE, 'soft_rejected.json')))}

wb = openpyxl.load_workbook(XL); ws = wb['Questions']
i = {n: k + 1 for k, n in enumerate(c.value for c in ws[1])}
n_rest = n_match = n_hold = 0

for r in range(2, ws.max_row + 1):
    cid = ws.cell(r, i['CardID']).value
    if cid not in P and cid not in R:
        continue

    def put(col, val):
        ws.cell(r, i[col]).value = val
        ws.cell(r, i[col]).alignment = W

    def add_basis(txt):
        old = str(ws.cell(r, i['Basis']).value or '').strip()
        put('Basis', (old + ' ' + txt).strip() if old else txt)

    if cid in R:
        why, where = R[cid]
        add_basis('[stem rescan 2026-08-09, column-aware - HELD] The source was read again '
                  'with the columns kept apart and the stem was not settled: %s.%s'
                  % (why, (' Looked at: %s.' % where) if where else ''))
        n_hold += 1
        continue

    v = P[cid]
    if v['same']:
        add_basis('[stem rescan 2026-08-09, column-aware] Read again from %s: the source prints '
                  'this stem EXACTLY as the card holds it. The sentence starts where the reviewer '
                  'starts it - nothing was lost in extraction.' % v['where'])
        if not str(ws.cell(r, i['Flag']).value or '').strip():
            put('Flag', 'STEM AS THE SOURCE PRINTS IT')
        n_match += 1
    else:
        put('Question', v['stem'])
        add_basis('[stem rescan 2026-08-09, column-aware] The opening was lost at extraction and '
                  'is restored verbatim from %s (%d characters recovered).'
                  % (v['where'], len(v['stem']) - len(v['old'])))
        n_rest += 1

wb.save(XL)
print('restored %d | confirmed as the source prints it %d | held %d' % (n_rest, n_match, n_hold))
