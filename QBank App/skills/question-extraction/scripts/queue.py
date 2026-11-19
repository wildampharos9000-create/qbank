#!/usr/bin/env python3
"""Make the worksheet for one source file the reading program has read.

The reading program (QBank App\\tools\\intake.py) leaves, for every file, the questions
it did not find in the bank in  To extract\\_READ\\new\\<file>.new.json.  This script
puts each of those questions next to the bank card it looks most like, so every item
can be decided (new card / duplicate / skip) from one compact text file instead of
re-reading the source and searching the bank by hand.

usage:
  python queue.py "REFRESHER SET 6"            all files whose path contains this text
  python queue.py "SET 6" --work <folder>      where to write (default: a new folder
                                               under Set aside\\Old work files)
  python queue.py --list                       files with new questions, biggest first

Writes into the work folder:
  worksheet.txt   one block per new question: number, page, the text as read, the
                  options and printed key, warnings ("look at the picture"), and the
                  closest bank card with its answer and status
  items.json      the same items, for to_cards.py
  disagree.txt    bank cards whose answer this source disagrees with (for the
                  answer-verification skill)
Nothing is written to the workbook.
"""
import argparse, datetime, glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.normpath(os.path.join(HERE, '..', '..', '..'))      # QBank App
QBANK = os.path.dirname(APP)
BANK = os.environ.get('QB_BANK') or os.path.join(QBANK, 'MASTER Question Bank.xlsx')
SOURCES = os.path.join(os.path.dirname(QBANK), 'SOURCES')          # moved out of QBANK in W3
READ = os.path.join(SOURCES, 'To extract', '_READ')
WORK_ROOT = os.path.join(os.path.dirname(QBANK), '_Archive', 'Old work files')
IMG = ('.png', '.jpg', '.jpeg', '.webp', '.bmp')


def s(v):
    return '' if v is None else str(v).strip()


def short(t, n):
    t = re.sub(r'\s+', ' ', s(t))
    return t if len(t) <= n else t[:n - 3] + '...'


def fix_o(t):
    """OCR reads 0 as o/O inside numbers: '2o0 mm', '27o°'."""
    return re.sub(r'(?<=\d)[oO]|[oO](?=\d)', '0', s(t))


def nums(t):
    out = set()
    for x in re.findall(r'\d[\d,]*\.?\d*', fix_o(t)):
        try:
            out.add('%.6g' % float(x.replace(',', '').rstrip('.')))
        except ValueError:
            pass
    return out


def warnings(it, src, bank=None):
    w = []
    q = s(it.get('q'))
    opts = [s(it.get(L)) for L in 'ABCD']
    if bank is not None:
        ref = bank.get(it.get('like') or '') or bank.get(it.get('near') or '')
        if ref:
            mine, theirs = nums(q), nums(ref.get('Question'))
            if theirs and (mine == theirs or theirs <= mine):
                w.append('SAME NUMBERS as the %s card: probably a duplicate' % ('like' if it.get('like') else 'near'))
    if re.search(r'\d[oO]|[oO]\d', q + ' '.join(opts)):
        w.append('letter o inside a number')
    if src.lower().endswith(IMG) or it.get('ocr'):
        w.append('read from a picture')
    if re.search(r'[a-z]{16,}', q):
        w.append('words run together')
    if q[:1].islower() or len(q) < 25:
        w.append('stem may be cut at the start')
    filled = [o for o in opts if o]
    if filled and len(filled) < 4:
        w.append('%d options only' % len(filled))
    if len(set(o.lower() for o in filled)) < len(filled):
        w.append('two options the same (lost sign, unit or subscript?)')
    if re.search(r'\b\d{2,}\s*(?:m|cm|mm|ft|in)\b(?!\S)', q) and re.search(r'\b(?:area|volume)\b', q, re.I):
        w.append('check units (m2/m3 marks)')
    if re.search(r'\b\d{1,2}:\d{2}:\d{2}\b', q + ' '.join(opts)):
        w.append('clock time: a ratio read as a time?')
    if filled and not it.get('key'):
        w.append('no key printed')
    return w


def load_bank():
    import openpyxl
    wb = openpyxl.load_workbook(BANK, read_only=True, data_only=True)
    ws = wb['Questions']
    rows = ws.iter_rows(values_only=True)
    hdr = [s(h) for h in next(rows)]
    ix = {h: i for i, h in enumerate(hdr)}
    out = {}
    for r in rows:
        cid = s(r[ix['CardID']])
        if cid:
            out[cid] = {h: r[i] for h, i in ix.items()}
    wb.close()
    return out


def files_with_new():
    out = []
    for p in glob.glob(os.path.join(READ, 'new', '*.new.json')):
        try:
            d = json.load(open(p, encoding='utf-8'))
        except Exception:
            continue
        out.append((len(d.get('new', [])), len(d.get('bank_disagreements', [])), d.get('file', ''), p))
    return sorted(out, key=lambda x: (-x[0], x[2]))


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    ap = argparse.ArgumentParser()
    ap.add_argument('match', nargs='?', default='')
    ap.add_argument('--work', default='')
    ap.add_argument('--list', action='store_true')
    ap.add_argument('--force', action='store_true')
    a = ap.parse_args()

    allf = files_with_new()
    if a.list or not a.match:
        tot = sum(x[0] for x in allf)
        print('%d new questions in %d files (reading program output)' % (tot, sum(1 for x in allf if x[0])))
        for n, d, f, _ in allf[:60]:
            if n or d:
                print('%5d new  %3d disagree  %s' % (n, d, f))
        return
    pick = [x for x in allf if a.match.lower() in x[2].lower()]
    if not pick:
        sys.exit('No reading-program output matches %r. Has intake.py read it? (python queue.py --list)' % a.match)

    work = a.work or os.path.join(WORK_ROOT, 'scripts-%s-%s' % (
        datetime.date.today().strftime('%Y%m%d'), re.sub(r'[^A-Za-z0-9]+', '-', a.match).strip('-').lower()[:30]))
    os.makedirs(work, exist_ok=True)
    if os.path.exists(os.path.join(work, 'decisions.txt')) and '--force' not in sys.argv:
        sys.exit('%s already has decisions.txt. A new worksheet would renumber the items under them.\n'
                 'Use another --work folder, or add --force if the decisions are to be thrown away.' % work)
    bank = load_bank()

    def natural(x):
        return [int(t) if t.isdigit() else t.lower() for t in re.split(r'(\d+)', x[2])]

    items, dis, k = [], [], 0
    for _, _, f, p in sorted(pick, key=natural):
        d = json.load(open(p, encoding='utf-8'))
        new = d.get('new', [])
        stem = os.path.splitext(os.path.basename(f))[0]
        for it in new:
            k += 1
            it = dict(it)
            it['id'] = k
            it['file'] = f
            # the label for Orig Q#: a photo holding one question is numbered by its file name
            if f.lower().endswith(IMG) and d.get('questions_found', 1) <= 1:
                it['label'] = stem
            elif f.lower().endswith(IMG):
                it['label'] = '%s-%s' % (stem, it.get('n', ''))
            else:
                it['label'] = str(it.get('n', k))
            items.append(it)
        for x in d.get('bank_disagreements', []):
            dis.append(dict(x, src=f))

    with open(os.path.join(work, 'worksheet.txt'), 'w', encoding='utf-8') as w:
        w.write('# %d new questions from %d file(s) matching %r. Decide each one in decisions.txt.\n'
                '# like = same wording, different numbers (a new card, solved the same way)\n'
                '# near = similar wording; check it is not the same question\n\n' % (len(items), len(pick), a.match))
        for it in items:
            warn = warnings(it, it['file'], bank)
            w.write('=== %d  | %s p%s #%s%s\n' % (it['id'], os.path.basename(it['file']), it.get('p', ''), it.get('n', ''),
                                                  ('  | ! ' + '; '.join(warn)) if warn else ''))
            w.write('Q: %s\n' % short(it.get('q'), 900))
            for L in 'ABCD':
                if s(it.get(L)):
                    w.write('%s: %s\n' % (L, short(it.get(L), 160)))
            if it.get('key'):
                w.write('key: %s\n' % it['key'])
            sol = s(it.get('sol'))
            if sol and not re.fullmatch(r'(?i)answer\s*:?\s*[A-D]\.?', sol):
                w.write('printed solution: %s\n' % short(sol, 400))
            for kind in ('like', 'near'):
                cid = it.get(kind)
                c = bank.get(cid) if cid else None
                if c:
                    w.write('%s %s [%s] %s > %s | %s\n   Q: %s\n   ans: %s %s\n' % (
                        kind, cid, s(c.get('Status')), s(c.get('Subject Area')), s(c.get('Topic')), s(c.get('Subtopic')),
                        short(c.get('Question'), 300), s(c.get('Answer')), short(c.get('Answer text'), 80)))
            w.write('\n')
    json.dump(items, open(os.path.join(work, 'items.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    with open(os.path.join(work, 'disagree.txt'), 'w', encoding='utf-8') as w:
        for x in dis:
            c = bank.get(x['card'], {})
            w.write('%s [%s] bank: %s | this file (%s p%s #%s): %s\n' % (
                x['card'], s(c.get('Status')), short(x.get('bank'), 80), os.path.basename(x['src']),
                x.get('p', ''), x.get('n', ''), short(x.get('file'), 80)))
    nsame = sum(1 for it in items if any(x.startswith('SAME NUMBERS') for x in warnings(it, it['file'], bank)))
    print('Work folder: %s' % work)
    print('%d new questions from %d file(s); %d look like same-numbers duplicates; %d bank cards disagreed with.' % (
        len(items), len(pick), nsame, len(dis)))


if __name__ == '__main__':
    main()
