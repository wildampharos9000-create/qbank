#!/usr/bin/env python3
"""Generate Anki .apkg (or TSV) from ME-board-style question-bank workbooks.

Four note types by question format: MCQ-Theory, MCQ-Computational,
Open-Computational, Open-Theory. Stable GUIDs = md5(workbook|sheet|no).
Tags: Group::Area::Topic::Subtopic (underscored) + trap/quality tags.

Usage:
  gen_anki.py BANK.xlsx [BANK2.xlsx ...] --rules "TOPIC RULES.json" \
      --groups '{"PIPE":["Thermodynamics 1",...],"MD":[...]}' \
      --out MEBoard.apkg [--tsv-dir out_tsv] [--include-unkeyed]
If --groups is omitted, every area maps to group "BANK".
"""
import argparse, hashlib, html, json, os, re, sys
import openpyxl

COMP_HINT = re.compile(r'\b(compute|calculate|determine|find|solve|how (much|many)|what is the (value|mass|power|pressure|temperature|efficiency|volume|force|head|work|heat))\b', re.I)
NUMY = re.compile(r'\d')

def clean(s):
    s = str(s or '').replace('_x000D_', ' ').replace('\r', ' ')
    return re.sub(r'\s+', ' ', s).strip()

def esc(s): return html.escape(clean(s))

def classify(row, hdr):
    g = lambda name: row[hdr[name]].value if name in hdr else None
    opts = [g(c) for c in 'ABCD' if 'A' in hdr] if 'A' in hdr else []
    opts = [clean(x) for x in (g('A'), g('B'), g('C'), g('D')) if x not in (None, '')]
    keyed = bool(clean(g('Answer')) or clean(g('Answer text')))
    ty = clean(g('Type')).lower()
    q = clean(g('Question'))
    comp = ('problem' in ty) if ty else bool(COMP_HINT.search(q) and NUMY.search(q))
    fmt = ('MCQ' if len(opts) >= 2 else 'Open') + '-' + ('Comp' if comp else 'Theory')
    return fmt, opts, keyed

def tagify(*parts):
    return '::'.join(re.sub(r'\s+', '_', re.sub(r'[^\w\s&()-]', '', p)) for p in parts if p)

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('books', nargs='+')
    ap.add_argument('--rules', required=True)
    ap.add_argument('--groups', default=None, help='JSON: group -> [area names]')
    ap.add_argument('--out', default='deck.apkg')
    ap.add_argument('--tsv-dir', default=None)
    ap.add_argument('--include-unkeyed', action='store_true')
    a = ap.parse_args()

    cfg = json.load(open(a.rules, encoding='utf-8'))
    topic2area = {t: c for c, ts in cfg['areas'].items() for t in ts}
    area2group = {}
    if a.groups:
        gm = json.loads(a.groups) if a.groups.strip().startswith('{') else json.load(open(a.groups))
        area2group = {ar: g for g, ars in gm.items() for ar in ars}

    rows, skipped = [], []
    for path in a.books:
        book = os.path.splitext(os.path.basename(path))[0]
        wb = openpyxl.load_workbook(path, read_only=True)
        for sh in wb.sheetnames:
            ws = wb[sh]
            head = [c.value for c in next(ws.iter_rows(max_row=1))]
            hdr = {str(h): i for i, h in enumerate(head) if h is not None}
            for r in ws.iter_rows(min_row=2):
                if r[0].value is None: continue
                n = r[0].value
                flag = clean(r[hdr.get('Flag', 9)].value)
                if 'CORRUPTED' in flag.upper():
                    skipped.append((sh, n, 'corrupted')); continue
                fmt, opts, keyed = classify(r, hdr)
                anst = clean(r[hdr['Answer text']].value) if 'Answer text' in hdr else ''
                ansl = clean(r[hdr['Answer']].value)
                if not keyed and not a.include_unkeyed:
                    skipped.append((sh, n, 'unkeyed')); continue
                topic = clean(r[hdr.get('Topic', 13)].value)
                subt = clean(r[hdr.get('Subtopic', 14)].value)
                area = topic2area.get(topic, '')
                group = area2group.get(area, 'BANK')
                warn = ''
                if 'uncertain' in flag.lower(): warn = 'Flagged uncertain/defective at source - see workbook Flag.'
                sol = ''
                m = re.search(r'(FACT-CHECK: (key changed|SOLVED)[^|]{0,220})', flag)
                if m: sol = m.group(1)
                tags = [tagify(group, area, topic, subt)]
                if 'key changed' in flag: tags.append('trap::key_changed')
                if 'SOLVED' in flag: tags.append('trap::keyless_solved')
                if 'uncertain' in flag.lower(): tags.append('quality::uncertain')
                if 'twin' in flag.lower(): tags.append('quality::twin')
                rows.append(dict(book=book, sheet=sh, n=n, fmt=fmt, group=group,
                    q=clean(r[hdr['Question']].value), opts=opts, ansl=ansl, anst=anst,
                    sol=sol, warn=warn, tags=tags, src=f'{sh} #{n}'))
        wb.close()

    from collections import Counter
    print('classified:', Counter(x['fmt'] for x in rows))
    print('skipped:', Counter(k for _, _, k in skipped), '| total kept:', len(rows))

    if a.tsv_dir:
        os.makedirs(a.tsv_dir, exist_ok=True)
        for fmt in set(x['fmt'] for x in rows):
            with open(os.path.join(a.tsv_dir, f'{fmt}.tsv'), 'w', encoding='utf-8') as f:
                f.write('# fields: Question | Options | Answer | AnswerText | Solution | Source | Warning | tags\n')
                for x in (r for r in rows if r['fmt'] == fmt):
                    ol = '<br>'.join(f'{L}. {esc(o)}' for L, o in zip('ABCD', x['opts']))
                    f.write('\t'.join([esc(x['q']), ol, esc(x['ansl']), esc(x['anst']),
                                       esc(x['sol']), esc(x['src']), esc(x['warn']), ' '.join(x['tags'])]) + '\n')
        print('TSVs ->', a.tsv_dir); return

    import genanki
    ACCENT = {'MCQ-Theory': '#2d7dd2', 'MCQ-Comp': '#d2622d', 'Open-Comp': '#8e2dd2', 'Open-Theory': '#2da06a'}
    CUE = {'MCQ-Comp': '<div class="cue">Solve it before peeking.</div>',
           'Open-Comp': '<div class="cue">Work the value, with units.</div>'}
    models = {}
    for i, fmt in enumerate(['MCQ-Theory', 'MCQ-Comp', 'Open-Comp', 'Open-Theory']):
        front = '{{Question}}' + ('<div class="opts">{{Options}}</div>' if fmt.startswith('MCQ') else '') + CUE.get(fmt, '')
        back = ('{{FrontSide}}<hr id=answer>'
                + ('<div class="key">Answer: <b>{{Answer}}</b> - {{AnswerText}}</div>' if fmt.startswith('MCQ')
                   else '<div class="key"><b>{{AnswerText}}</b></div>')
                + '{{#Solution}}<div class="sol">{{Solution}}</div>{{/Solution}}'
                + '{{#Warning}}<div class="warn">{{Warning}}</div>{{/Warning}}'
                + '<div class="src">{{Source}}</div>')
        css = ('.card{font-family:Segoe UI,Arial;font-size:19px;text-align:left;padding:14px;'
               f'border-top:6px solid {ACCENT[fmt]};}}'
               '.opts{margin-top:10px;line-height:1.5}.key{margin-top:8px;font-size:20px}'
               '.cue{margin-top:10px;font-style:italic;opacity:.65}'
               '.sol{margin-top:8px;padding:6px;background:#f5f0e6;font-size:15px}'
               '.warn{margin-top:6px;color:#b00;font-size:14px}'
               '.src{margin-top:10px;font-size:12px;opacity:.55}')
        models[fmt] = genanki.Model(1720260700 + i, f'ME Bank :: {fmt}',
            fields=[{'name': k} for k in ['Question', 'Options', 'Answer', 'AnswerText', 'Solution', 'Source', 'Warning']],
            templates=[{'name': 'Card 1', 'qfmt': front, 'afmt': back}], css=css)
    decks = {}
    for x in rows:
        dname = f"ME Board::{x['group']}"
        if dname not in decks:
            decks[dname] = genanki.Deck(int(hashlib.md5(dname.encode()).hexdigest()[:8], 16) + 1 << 4, dname)
        ol = '<br>'.join(f'{L}. {esc(o)}' for L, o in zip('ABCD', x['opts']))
        guid = hashlib.md5(f"{x['book']}|{x['sheet']}|{x['n']}".encode()).hexdigest()
        note = genanki.Note(model=models[x['fmt']],
            fields=[esc(x['q']), ol, esc(x['ansl']), esc(x['anst']), esc(x['sol']), esc(x['src']), esc(x['warn'])],
            tags=x['tags'], guid=guid)
        decks[dname].add_note(note)
    genanki.Package(list(decks.values())).write_to_file(a.out)
    print('wrote', a.out, '| decks:', {d.name: len(d.notes) for d in decks.values()})

if __name__ == '__main__':
    main()
