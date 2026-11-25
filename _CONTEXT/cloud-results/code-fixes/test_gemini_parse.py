"""Test for gemini_parse.py with made-up data. No Gemini calls, no key, no PDF library needed.
Run:  python3 test_gemini_parse.py"""
import argparse, importlib.util, os, sys, tempfile, types

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', '..', '..', 'QBank App', 'tools', 'gemini_parse.py')
spec = importlib.util.spec_from_file_location('gemini_parse', SRC)
gp = importlib.util.module_from_spec(spec); spec.loader.exec_module(gp)

TOTAL = 40
calls = []
short_first = {'on': True}


class FakeDoc:
    page_count = TOTAL


fake_fitz = types.SimpleNamespace(open=lambda *_a, **_k: FakeDoc())


def fake_ask(key, model, data, prompt, map_only, wait):
    import re
    m = re.search(r'pages (\d+)-(\d+) of', prompt)
    x, y = int(m.group(1)), int(m.group(2))
    calls.append((x, y))
    n = y - x + 1
    if short_first['on'] and (x, y) == (1, 20):
        n = 7                                   # Gemini answers 7 of 20 pages, finish reason STOP
    pages = [{'page': i, 'printed_page': '', 'kind': 'LESSON', 'chapter': 'C', 'topic': 't'} for i in range(1, n + 1)]
    return {'pages': pages, 'questions': [], '_usage': {}, '_finish': 'STOP'}


gp.need_fitz = lambda: fake_fitz
gp.get_key = lambda: 'FAKE'
gp.piece_pdf = lambda *a, **k: b'x'
gp.ask_gemini = fake_ask
gp.time.sleep = lambda *_: None
tmp = tempfile.mkdtemp()
gp.OUT_ROOT = tmp
gp.LEDGER = os.path.join(tmp, '_usage.json')

fails = []
def check(name, cond):
    print(('ok   ' if cond else 'FAIL ') + name)
    if not cond: fails.append(name)

def args(**kw):
    d = dict(pdf='book.pdf', check=False, dry_run=False, map_only=False, split=False, pages=None,
             pages_per_call=20, model='gemini-flash-lite-latest', rpm=0, max_calls=0, redo=False, tag='',
             each=False, daily_cap=0)
    d.update(kw); return argparse.Namespace(**d)

outdir = os.path.join(tmp, 'book')
mapmd = lambda: open(os.path.join(outdir, 'MAP.md'), encoding='utf-8').read()

# run 1: pages 1-20 come back 7 of 20 (--pages 1-20 also tests the range rule)
gp.run(args(pages='1-20'), ['book.pdf'], 'book.pdf')
check('run 1 asked the one piece 1-20', calls == [(1, 20)])
check('MAP.md lists pages 8-40 as not read (8-20 short, 21-40 never asked)', 'Not read yet (run the same command again): 8-40' in mapmd())
check('MAP.md covers the whole book (40 pages), not only 1-20', 'Pages 1-40 of 40' in mapmd())

# run 2: same range. Old code said "0 pieces still to read". Now the 13 missing pages are asked in smaller pieces.
calls.clear(); short_first['on'] = False
todo = gp.build_todo_pieces(outdir, 1, 20, 20)
check('rerun has pieces still to read', len(todo) > 0)
check('missing pages 8-20 are re-asked in pieces of 10 or fewer', todo == [(8, 17), (18, 20)])
gp.run(args(pages='1-20'), ['book.pdf'], 'book.pdf')
check('rerun asked only the missing pages', calls == [(8, 17), (18, 20)])
check('after rerun pages 1-20 are all read', 'Not read yet (run the same command again): 21-40' in mapmd())

# run 3: whole book, nothing in 1-20 is asked again
calls.clear()
gp.run(args(), ['book.pdf'], 'book.pdf')
check('whole-book run asks only 21-40', calls == [(21, 40)])
check('then nothing is missing', 'Not read yet' not in mapmd())
calls.clear()
gp.run(args(), ['book.pdf'], 'book.pdf')
check('next run has 0 pieces to read', calls == [])

# a corrupt chunk file does not count as read
open(os.path.join(outdir, 'chunks', 'p0021-0040.json'), 'w').write('{broken')
t = gp.build_todo_pieces(outdir, 21, 40, 20)
check('unreadable chunk file is not counted as done', t == [(21, 30), (31, 40)])  # unreadable, so asked again in smaller pieces

print('\nFAILED: %s' % fails if fails else '\nall passed')
sys.exit(1 if fails else 0)
