"""Write re-extraction verdicts into the workbook.

Loads every v_*.py in this directory, merges their V dicts, and writes the named fields.
A field left as None is not touched; to blank a cell, pass the string '' explicitly.
Text wrapping is reapplied to every cell written, because the workbook must stay readable.
"""
import glob
import importlib.util
import os
import sys

import openpyxl
from openpyxl.styles import Alignment

HERE = os.path.dirname(os.path.abspath(__file__))
XLSX = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(HERE))),
                    'MASTER Question Bank.xlsx')
WRAP = Alignment(wrap_text=True, vertical='top')

FIELD = {'status': 'Status', 'basis': 'Basis', 'flag': 'Flag', 'note': 'MY NOTES',
         'q': 'Question', 'A': 'A', 'B': 'B', 'C': 'C', 'D': 'D',
         'ans': 'Answer', 'atext': 'Answer text'}


def load(pattern):
    V = {}
    for f in sorted(glob.glob(os.path.join(HERE, pattern))):
        name = os.path.basename(f)[:-3]
        spec = importlib.util.spec_from_file_location(name, f)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        for k, v in mod.V.items():
            if k in V:
                print('DUPLICATE CARD IN VERDICT FILES:', k)
            V[k] = v
        print('loaded %-12s %d cards' % (name, len(mod.V)))
    return V


def main(pattern='v_*.py'):
    V = load(pattern)
    wb = openpyxl.load_workbook(XLSX)
    ws = wb.active
    i = {n: k + 1 for k, n in enumerate(c.value for c in ws[1])}
    missing = set(V)
    n = cells = 0
    for r in range(2, ws.max_row + 1):
        cid = ws.cell(r, i['CardID']).value
        if cid not in V:
            continue
        v = V[cid]
        for key, col in FIELD.items():
            val = v.get(key)
            if val is None:
                continue
            ws.cell(r, i[col]).value = val if val != '' else None
            ws.cell(r, i[col]).alignment = WRAP
            cells += 1
        n += 1
        missing.discard(cid)
    print('applied %d cards, %d cells' % (n, cells))
    if missing:
        print('NOT FOUND IN THE WORKBOOK:', missing)
    wb.save(XLSX)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'v_*.py')
