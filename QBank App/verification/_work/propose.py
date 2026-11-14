"""Emit a verbatim re-extraction proposal for every card in a bucket.

Reads the card's own source in the right way for its file type and prints, side by side,
what the workbook holds and what the source actually prints. Writes nothing. Every proposed
character comes from the source; where the source cannot be read the card is reported as
unreadable rather than filled in.

    python3 propose.py A          # bucket A
    python3 propose.py B1 0 40    # bucket B1, cards 0..39
"""
import json
import os
import re
import sys
import difflib
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from srcmap import resolve            # noqa: E402
from reextract import best_item, norm  # noqa: E402

BUCKETS = json.load(open(os.path.join(HERE, 'unknown_buckets.json')))
_DOC = {}
_XL = {}
_PPT = {}


def doc_text(path):
    """Old .doc via libreoffice, converted once per session."""
    if path not in _DOC:
        out = os.path.join(HERE, '_conv')
        os.makedirs(out, exist_ok=True)
        txt = os.path.join(out, os.path.basename(path).rsplit('.', 1)[0] + '.txt')
        if not os.path.exists(txt):
            subprocess.run(['soffice', '--headless', '--convert-to', 'txt:Text',
                            '--outdir', out, path],
                           capture_output=True, timeout=180)
        _DOC[path] = open(txt, encoding='utf-8', errors='ignore').read() if os.path.exists(txt) else ''
    return _DOC[path]


def xl_row(path, n):
    """The whole spreadsheet row, cell by cell, exactly as stored."""
    if path not in _XL:
        import openpyxl
        wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
        _XL[path] = {ws.title: list(ws.iter_rows(values_only=True)) for ws in wb.worksheets}
    out = []
    for sheet, rows in _XL[path].items():
        if n <= len(rows):
            out.append((sheet, rows[n - 1]))
    return out


def ppt_slide(path, n):
    if path not in _PPT:
        from pptx import Presentation
        _PPT[path] = Presentation(path)
    slides = _PPT[path].slides
    if n > len(slides):
        return None
    out = []
    for sh in slides[n - 1].shapes:
        if sh.has_text_frame:
            out.append(sh.text_frame.text)
        if sh.has_table:
            for row in sh.table.rows:
                out.append(' | '.join(c.text for c in row.cells))
    return '\n'.join(out)


def show(card):
    cid, source, q, basis = card
    path, page = resolve(source)
    print('=' * 94)
    print(cid, '  <-', source)
    print('  STORED Q : ' + q[:150])
    print('  BASIS    : ' + basis[:150])
    if not path or not os.path.exists(path):
        print('  !! source not on disk')
        return
    ext = path.rsplit('.', 1)[-1].lower()
    m = re.search(r'(?:row|slide)(\d+)', str(source))
    idx = int(m.group(1)) if m else None
    if ext == 'pdf' and page:
        score, item, p = best_item(path, page, q)
        print('  MATCH    : %.2f on page %s' % (score, p))
        print('  SOURCE   |' + (item or '').replace('\n', '\n           |'))
    elif ext == 'xlsx' and idx:
        for sheet, row in xl_row(path, idx):
            cells = [str(c) for c in row if c is not None and str(c).strip()]
            if cells:
                print('  SOURCE [%s row %d]' % (sheet, idx))
                for k, c in enumerate(row):
                    if c is not None and str(c).strip():
                        print('           col%-2d | %s' % (k + 1, str(c)[:160]))
    elif ext == 'pptx' and idx:
        t = ppt_slide(path, idx)
        print('  SOURCE [slide %d]' % idx)
        print('           |' + (t or '(empty)').replace('\n', '\n           |'))
    elif ext == 'doc':
        t = doc_text(path)
        blocks = [b.strip() for b in re.split(r'\n\s*\n', t) if b.strip()]
        best = max(blocks, key=lambda b: difflib.SequenceMatcher(
            None, norm(q)[:90], norm(b)[:90]).ratio(), default='')
        sc = difflib.SequenceMatcher(None, norm(q)[:90], norm(best)[:90]).ratio()
        print('  MATCH    : %.2f' % sc)
        print('  SOURCE   |' + best[:900].replace('\n', '\n           |'))
    else:
        print('  !! no page/row reference to follow')


if __name__ == '__main__':
    b = sys.argv[1]
    lo = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    hi = int(sys.argv[3]) if len(sys.argv) > 3 else 10 ** 6
    for c in BUCKETS[b][lo:hi]:
        show(c)
