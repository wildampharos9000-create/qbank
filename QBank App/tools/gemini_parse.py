#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""QBank textbook reader - sends a big book to Gemini in pieces and maps it.

Made for textbooks and reviewer books (100 to 500+ pages) that mix lessons and review questions.
The book is cut into pieces of about 20 pages. Each piece goes to Google Gemini (free API key),
which says for every page what it is (lesson, review questions, answer key, solutions, ...),
which chapter and topic it belongs to, and copies out the questions it finds.

Output goes to  QBANK\\To extract\\_READ\\gemini\\<book name>\\
  chunks\\p0001-0020.json   Gemini's answer for each piece (kept, so a stopped run carries on)
  map.json                  every page with its kind, chapter and topic
  questions.json            questions Gemini copied out (FIRST PASS ONLY - Claude checks them)
  MAP.md                    short plain-language map: page ranges by kind and chapter
  <book> - REVIEW pages.pdf / - LESSON pages.pdf   (with --split) the pages sorted into two files

Nothing here writes the master workbook or moves the source file.

  py gemini_parse.py --check                       test that the key works and list the models
  py gemini_parse.py "<book.pdf>" --dry-run        show the pieces and number of calls, no Gemini
  py gemini_parse.py "<book.pdf>"                  map the book and copy out questions
  py gemini_parse.py "<book.pdf>" --map-only       map only (faster, fewer words back)
  py gemini_parse.py "<book.pdf>" --split          also write the REVIEW and LESSON page files
  py gemini_parse.py "<book.pdf>" --pages 120-260  only part of the book

The key: put it in the environment variable GEMINI_API_KEY, or in the file
QBank App\\gemini-key.txt (one line). That file is kept off GitHub. This program never prints it.
Free keys have small daily limits; when the day's limit is used up the program stops and says so.
Run the same command the next day and it carries on where it stopped.
"""
import argparse, base64, json, os, re, sys, time, urllib.error, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.dirname(HERE)
QBANK = os.path.dirname(APP)
OUT_ROOT = os.path.join(QBANK, 'To extract', '_READ', 'gemini')
KEY_FILE = os.path.join(APP, 'gemini-key.txt')
API = 'https://generativelanguage.googleapis.com/v1beta'
DEFAULT_MODEL = 'gemini-flash-lite-latest'     # largest free daily allowance; use --model gemini-flash-latest for harder books
KINDS = ['LESSON', 'REVIEW', 'ANSWER_KEY', 'SOLUTIONS', 'MIXED', 'FORMULAS', 'FRONT_MATTER', 'BLANK_OR_OTHER']
REVIEW_KINDS = {'REVIEW', 'ANSWER_KEY', 'SOLUTIONS', 'MIXED'}
LESSON_KINDS = {'LESSON', 'FORMULAS', 'MIXED'}

PROMPT = """You are reading pages {first}-{last} of a {total}-page Mechanical Engineering board-exam book
("{book}"). The attached PDF holds only these pages; its page 1 is book page {first}.

For EVERY page in the attachment, in order, give:
- page: the page number inside the attachment (1, 2, 3 ...), not the printed page number
- printed_page: the page number printed on the page, or "" if none
- kind: one of LESSON (teaching text, derivations, worked examples that teach), REVIEW (numbered
  practice or exam questions), ANSWER_KEY (a list of answers only), SOLUTIONS (worked solutions to
  numbered questions), MIXED (both lesson text and questions on the same page), FORMULAS (formula
  list or table without teaching), FRONT_MATTER (cover, contents, preface, index), BLANK_OR_OTHER
- chapter: the chapter or part title in force on this page (carry it over from earlier pages if the
  page has no heading; use "" if unknown)
- topic: the specific topic or section heading (short)
- figure: true if the page has a diagram, chart or table needed to understand it
- note: anything odd in a few words (scanned badly, handwritten marks, cut off), else ""
{qtext}
Copy text exactly as printed. Do not solve, correct or invent anything. Do not skip pages."""

QTEXT = """
Also copy out EVERY numbered question on these pages into "questions":
- page: page number inside the attachment
- number: the printed question number
- stem: the full question text, exactly as printed (write formulas in plain text, e.g. P = 2*pi*N*T/60)
- choices: the answer options as printed with their letters ("a. 12 kW"), or [] if none
- answer: the letter of the answer IF THE PAGE SHOWS ONE. Look closely: many of these scans mark the
  answer by a coloured highlight over one choice, a circle, a check mark, a tick, bold or underline,
  or a handwritten letter beside the number. Answers can also be printed ("Ans: B") or listed on an
  answer-key page within these pages. If no choice is marked, give "".
- answer_source: PRINTED, MARKED (highlight, circle, tick, handwriting), KEY_PAGE (from an answer-key
  page), or NONE when answer is ""
- figure: true if the question needs a figure
"""

PAGE_SCHEMA = {
    'type': 'OBJECT',
    'properties': {
        'page': {'type': 'INTEGER'}, 'printed_page': {'type': 'STRING'},
        'kind': {'type': 'STRING', 'enum': KINDS},
        'chapter': {'type': 'STRING'}, 'topic': {'type': 'STRING'},
        'figure': {'type': 'BOOLEAN'}, 'note': {'type': 'STRING'},
    },
    'required': ['page', 'kind', 'chapter', 'topic'],
}
Q_SCHEMA = {
    'type': 'OBJECT',
    'properties': {
        'page': {'type': 'INTEGER'}, 'number': {'type': 'STRING'}, 'stem': {'type': 'STRING'},
        'choices': {'type': 'ARRAY', 'items': {'type': 'STRING'}},
        'answer': {'type': 'STRING'},
        'answer_source': {'type': 'STRING', 'enum': ['PRINTED', 'MARKED', 'KEY_PAGE', 'NONE']},
        'figure': {'type': 'BOOLEAN'},
    },
    'required': ['page', 'number', 'stem', 'choices', 'answer', 'answer_source', 'figure'],
}


def schema(map_only):
    props = {'pages': {'type': 'ARRAY', 'items': PAGE_SCHEMA}}
    if not map_only:
        props['questions'] = {'type': 'ARRAY', 'items': Q_SCHEMA}
    return {'type': 'OBJECT', 'properties': props, 'required': list(props)}


def need_fitz():
    try:
        import pymupdf as fitz  # PyMuPDF
        return fitz
    except ImportError:
        sys.exit('PyMuPDF is missing. Run:  py -m pip install --user pymupdf')


def get_key():
    k = os.environ.get('GEMINI_API_KEY', '').strip()
    if not k and os.path.exists(KEY_FILE):
        with open(KEY_FILE, encoding='utf-8-sig') as f:
            k = f.read().strip()
    if not k:
        sys.exit('No Gemini key found. Make a free key at aistudio.google.com (Get API key), then save it\n'
                 'as one line in:  ' + KEY_FILE)
    return k


def call(path, key, body=None, timeout=600):
    req = urllib.request.Request(API + path, data=json.dumps(body).encode() if body is not None else None,
                                 headers={'x-goog-api-key': key, 'Content-Type': 'application/json'},
                                 method='POST' if body is not None else 'GET')
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode('utf-8'))


def http_error_text(e):
    try:
        return e.read().decode('utf-8', 'replace')[:2000]
    except Exception:
        return str(e)


def check(key):
    try:
        data = call('/models?pageSize=200', key)
    except urllib.error.HTTPError as e:
        sys.exit('The key did not work (HTTP %s): %s' % (e.code, http_error_text(e)[:300]))
    names = [m['name'].replace('models/', '') for m in data.get('models', [])
             if 'generateContent' in m.get('supportedGenerationMethods', [])]
    print('Key works. %d models can read files. Gemini text models:' % len(names))
    for n in sorted(n for n in names if n.startswith('gemini')):
        print('  ' + n)


def parse_range(s, total):
    if not s:
        return 1, total
    m = re.fullmatch(r'\s*(\d+)\s*-\s*(\d+)\s*', s)
    if not m:
        sys.exit('--pages must look like 120-260')
    a, b = int(m.group(1)), int(m.group(2))
    return max(1, a), min(total, b)


def piece_pdf(fitz, doc, first, last, dpi=150):
    out = fitz.open()
    out.insert_pdf(doc, from_page=first - 1, to_page=last - 1)
    data = out.tobytes(garbage=3, deflate=True)
    out.close()
    if len(data) <= 15e6:
        return data
    # scanned books: big page pictures. Redraw each page as a smaller JPEG picture (still easy to read).
    while True:
        out = fitz.open()
        for n in range(first - 1, last):
            pg = doc[n]
            pix = pg.get_pixmap(dpi=dpi, colorspace=fitz.csRGB)
            img = pix.tobytes('jpeg', jpg_quality=70)
            new = out.new_page(width=pg.rect.width, height=pg.rect.height)
            new.insert_image(new.rect, stream=img)
        data = out.tobytes(garbage=3, deflate=True)
        out.close()
        if len(data) <= 15e6 or dpi <= 90:
            return data
        dpi -= 30


def ask_gemini(key, model, pdf_bytes, prompt, map_only, rpm_wait):
    body = {
        'contents': [{'role': 'user', 'parts': [
            {'inline_data': {'mime_type': 'application/pdf', 'data': base64.b64encode(pdf_bytes).decode()}},
            {'text': prompt}]}],
        'generationConfig': {'responseMimeType': 'application/json', 'responseSchema': schema(map_only),
                             'temperature': 0, 'maxOutputTokens': 65536},
    }
    tries = 0
    while True:
        tries += 1
        try:
            data = call('/models/%s:generateContent' % model, key, body)
            break
        except urllib.error.HTTPError as e:
            txt = http_error_text(e)
            if e.code == 429:
                if re.search(r'PerDay|per day|daily', txt, re.I) or tries >= 4:
                    raise QuotaUsedUp(txt)
                m = re.search(r'"retryDelay":\s*"(\d+)', txt)
                wait = int(m.group(1)) + 2 if m else max(30, rpm_wait)
                print('    busy limit reached, waiting %d s ...' % wait, flush=True)
                time.sleep(wait)
                continue
            if e.code in (500, 502, 503, 504) and tries < 4:
                print('    Gemini server busy (%s), trying again in 30 s ...' % e.code, flush=True)
                time.sleep(30)
                continue
            raise RuntimeError('HTTP %s: %s' % (e.code, txt[:500]))
        except (urllib.error.URLError, TimeoutError) as e:
            if tries < 3:
                print('    network problem (%s), trying again in 30 s ...' % e, flush=True)
                time.sleep(30)
                continue
            raise
    cands = data.get('candidates') or []
    if not cands:
        raise RuntimeError('Gemini gave no answer: %s' % json.dumps(data.get('promptFeedback', data))[:400])
    finish = cands[0].get('finishReason', '')
    text = ''.join(p.get('text', '') for p in cands[0].get('content', {}).get('parts', []))
    try:
        out = json.loads(text)
    except json.JSONDecodeError:
        raise RuntimeError('answer was cut off or not JSON (finish: %s). Try --pages-per-call 10 or --map-only.'
                           % finish)
    out['_usage'] = data.get('usageMetadata', {})
    out['_finish'] = finish
    return out


class QuotaUsedUp(Exception):
    pass


def slug(s):
    return re.sub(r'[<>:"/\\|?*]+', '_', s).strip()[:80]


def merge(outdir, book, total, first, last, pieces, fitz, doc, split):
    pages, questions, missing = {}, [], []
    for (a, b) in pieces:
        fn = os.path.join(outdir, 'chunks', 'p%04d-%04d.json' % (a, b))
        if not os.path.exists(fn):
            missing.append((a, b))
            continue
        with open(fn, encoding='utf-8') as f:
            res = json.load(f)
        for p in res.get('pages', []):
            n = a + int(p.get('page', 0)) - 1
            if a <= n <= b:
                p = dict(p, page=n)
                pages[n] = p
        for q in res.get('questions', []):
            q = dict(q, page=a + int(q.get('page', 0)) - 1)
            questions.append(q)
    rows = [pages.get(n, {'page': n, 'kind': 'NOT_READ', 'chapter': '', 'topic': ''}) for n in range(first, last + 1)]
    with open(os.path.join(outdir, 'map.json'), 'w', encoding='utf-8') as f:
        json.dump({'book': book, 'total_pages': total, 'pages': rows}, f, ensure_ascii=False, indent=1)
    with open(os.path.join(outdir, 'questions.json'), 'w', encoding='utf-8') as f:
        json.dump({'book': book, 'note': 'Gemini first pass. Not checked. Keys are as printed, not solved.',
                   'questions': questions}, f, ensure_ascii=False, indent=1)

    # page ranges: consecutive pages with the same kind and chapter
    ranges = []
    for r in rows:
        key = (r.get('kind'), (r.get('chapter') or '').strip())
        if ranges and ranges[-1]['key'] == key and ranges[-1]['last'] == r['page'] - 1:
            ranges[-1]['last'] = r['page']
            t = (r.get('topic') or '').strip()
            if t and t not in ranges[-1]['topics']:
                ranges[-1]['topics'].append(t)
        else:
            ranges.append({'key': key, 'first': r['page'], 'last': r['page'],
                           'topics': [t for t in [(r.get('topic') or '').strip()] if t]})
    counts = {}
    for r in rows:
        counts[r.get('kind')] = counts.get(r.get('kind'), 0) + 1
    keyed = sum(1 for q in questions if (q.get('answer') or '').strip())
    figs = sum(1 for q in questions if q.get('figure'))
    L = ['# Gemini map: %s' % book, '',
         'Pages %d-%d of %d. Pieces read: %d of %d.' % (first, last, total, len(pieces) - len(missing), len(pieces)),
         'Page kinds: ' + ', '.join('%s %d' % (k, v) for k, v in sorted(counts.items(), key=lambda x: -x[1])),
         'Questions copied out: %d (with a printed or marked answer: %d, needing a figure: %d).'
         % (len(questions), keyed, figs),
         '', 'This is a first pass by Gemini. Kinds and questions still get checked by Claude helpers.', '',
         '| Pages | Kind | Chapter | Topics |', '|---|---|---|---|']
    for g in ranges:
        tp = '; '.join(g['topics'][:6]) + (' ...' if len(g['topics']) > 6 else '')
        L.append('| %d-%d | %s | %s | %s |' % (g['first'], g['last'], g['key'][0], g['key'][1].replace('|', '/'),
                                               tp.replace('|', '/')))
    if missing:
        L += ['', 'Not read yet (run the same command again): ' + ', '.join('%d-%d' % m for m in missing)]
    with open(os.path.join(outdir, 'MAP.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')

    if split and not missing:
        stem = slug(os.path.splitext(book)[0])
        for name, kinds in (('REVIEW', REVIEW_KINDS), ('LESSON', LESSON_KINDS)):
            sel = [r['page'] for r in rows if r.get('kind') in kinds]
            if not sel:
                continue
            out = fitz.open()
            for n in sel:
                out.insert_pdf(doc, from_page=n - 1, to_page=n - 1)
            out.save(os.path.join(outdir, '%s - %s pages.pdf' % (stem, name)), garbage=3, deflate=True)
            out.close()
    return counts, len(questions), missing


def main():
    ap = argparse.ArgumentParser(description='Map a big book with Gemini (see the top of this file).')
    ap.add_argument('pdf', nargs='?')
    ap.add_argument('--check', action='store_true', help='test the key and list models')
    ap.add_argument('--dry-run', action='store_true', help='show the pieces only, no Gemini calls')
    ap.add_argument('--map-only', action='store_true', help='page map only, do not copy questions')
    ap.add_argument('--split', action='store_true', help='write REVIEW and LESSON page files at the end')
    ap.add_argument('--pages', help='only these pages, e.g. 120-260')
    ap.add_argument('--pages-per-call', type=int, default=20)
    ap.add_argument('--model', default=DEFAULT_MODEL)
    ap.add_argument('--rpm', type=float, default=4, help='calls per minute at most (free keys: keep 4 or less)')
    ap.add_argument('--max-calls', type=int, default=0, help='stop after this many calls (0 = no limit)')
    ap.add_argument('--redo', action='store_true', help='read pieces again even if already done')
    a = ap.parse_args()

    if a.check:
        check(get_key())
        return
    if not a.pdf:
        ap.error('give a PDF file, or --check')
    src = os.path.abspath(a.pdf)
    if not os.path.exists(src):
        sys.exit('File not found: ' + src)
    if not src.lower().endswith('.pdf'):
        sys.exit('This program reads PDF files. For photos or slides use intake.py.')
    fitz = need_fitz()
    doc = fitz.open(src)
    total = doc.page_count
    first, last = parse_range(a.pages, total)
    book = os.path.basename(src)
    outdir = os.path.join(OUT_ROOT, slug(os.path.splitext(book)[0]))
    os.makedirs(os.path.join(outdir, 'chunks'), exist_ok=True)
    step = max(1, a.pages_per_call)
    pieces = [(p, min(p + step - 1, last)) for p in range(first, last + 1, step)]
    todo = [pc for pc in pieces if a.redo or not os.path.exists(
        os.path.join(outdir, 'chunks', 'p%04d-%04d.json' % pc))]

    print('%s: %d pages, reading %d-%d in %d pieces of up to %d pages; %d still to read.'
          % (book, total, first, last, len(pieces), step, len(todo)))
    if a.dry_run:
        sizes = [len(piece_pdf(fitz, doc, x, y)) for (x, y) in todo[:3]]
        if sizes:
            print('First pieces are about %.1f MB each (Gemini takes up to about 20 MB per call).'
                  % (sum(sizes) / len(sizes) / 1e6))
        print('Output folder: ' + outdir)
        print('Calls needed: %d. At %.0f a minute that is about %d minutes.'
              % (len(todo), a.rpm, round(len(todo) * 60 / a.rpm / 60 + 0.5)))
        return

    key = get_key()
    wait = 60.0 / a.rpm if a.rpm > 0 else 0
    used, tok_in, tok_out, stopped = 0, 0, 0, ''
    for (x, y) in todo:
        if a.max_calls and used >= a.max_calls:
            stopped = 'stopped at --max-calls %d' % a.max_calls
            break
        t0 = time.time()
        data = piece_pdf(fitz, doc, x, y)
        if len(data) > 19e6:
            print('  pages %d-%d are %.0f MB, too big for one call; use --pages-per-call 10' % (x, y, len(data) / 1e6))
            stopped = 'piece too big'
            break
        prompt = PROMPT.format(first=x, last=y, total=total, book=book,
                               qtext='' if a.map_only else QTEXT)
        print('  pages %d-%d ...' % (x, y), end=' ', flush=True)
        try:
            res = ask_gemini(key, a.model, data, prompt, a.map_only, wait)
        except QuotaUsedUp:
            print('the free daily limit is used up.')
            stopped = 'daily limit used up - run the same command tomorrow and it carries on'
            break
        except RuntimeError as e:
            print('failed: %s' % e)
            stopped = 'error on pages %d-%d' % (x, y)
            break
        used += 1
        u = res.get('_usage', {})
        tok_in += u.get('promptTokenCount', 0)
        tok_out += u.get('candidatesTokenCount', 0)
        with open(os.path.join(outdir, 'chunks', 'p%04d-%04d.json' % (x, y)), 'w', encoding='utf-8') as f:
            json.dump(res, f, ensure_ascii=False, indent=1)
        print('%d pages, %d questions' % (len(res.get('pages', [])), len(res.get('questions', []))), flush=True)
        rest = wait - (time.time() - t0)
        if rest > 0 and (x, y) != todo[-1]:
            time.sleep(rest)

    counts, nq, missing = merge(outdir, book, total, first, last, pieces, fitz, doc, a.split)
    print('Calls this run: %d (words sent about %dk, received about %dk tokens).' % (used, tok_in // 1000, tok_out // 1000))
    print('Pieces still to read: %d.%s' % (len(missing), (' ' + stopped) if stopped else ''))
    print('Map written: ' + os.path.join(outdir, 'MAP.md'))
    if a.split and missing:
        print('The REVIEW and LESSON page files are written once every piece is read.')


if __name__ == '__main__':
    main()
