"""
gemini_draft.py - first draft of teaching notes from a lesson source, written by Google Gemini (free key).

The study-writer helper starts from this draft instead of writing from a blank page. Gemini reads the pages
and writes plain teaching notes in Markdown (formulas as $...$ LaTeX, every section tagged with its page,
a list of the diagrams it saw). The draft is a FIRST PASS: the helper checks every number and formula
against the page pictures, writes the final pack in the vault, and runs the lints.

Usage (from QBank App\\tools):
  py gemini_draft.py "<lesson.pdf>" --title "Lesson 4 - Pumps" --dry-run          how many calls, no Gemini
  py gemini_draft.py "<lesson.pdf>" --title "Lesson 4 - Pumps"                    write the draft
  py gemini_draft.py "<lesson.pdf>" --title "..." --pages 10-60                  only some pages
  py gemini_draft.py "<folder of photos or PDFs>" --title "..."                  photos / several small files as one lesson
  --subject "Machine Design"  gives Gemini the subject (default: Mechanical Engineering)
  --model, --rpm, --pages-per-call, --daily-cap, --redo  work as in gemini_parse.py

The draft is written to  To extract\\_READ\\gemini\\_drafts\\<title>.md  (finished parts are kept in a .parts folder,
so a run that stopped on a free limit carries on from the same place the next day).
The key is read the same way as in gemini_parse.py. It is never printed.
"""
import argparse, os, sys, time

import gemini_parse as gp

DRAFT_ROOT = os.path.join(gp.OUT_ROOT, '_drafts')

PROMPT = """You are helping a Mechanical Engineering student who is preparing for the board exam.
Read the attached pages ({what} "{source}", pages {first}-{last} of {total}; the attachment's page 1 is page {first}).
Subject: {subject}. Lesson: "{title}". This is part {part} of {parts} of the lesson.

Write first-draft TEACHING NOTES for these pages, so a reader can skip the lecture and still solve the problems:
- Markdown. Use "###" headings for the sections you find. Do not add an introduction or a conclusion for the whole lesson.
- Explain in plain full sentences. Define every term the first time it appears. Keep the lesson's own order.
- Formulas in LaTeX: inline $...$, display $$...$$. Define every symbol and give its unit right after the formula.
- Keep every worked example, with the numbers exactly as printed and the steps in order. Do not solve new problems.
- End each section's first line with its page tag, written like [p.{first}] (use the attachment page numbering above).
- Where a page has a diagram, chart, table or figure that the lesson needs, put a line "FIGURE p.NN: <what it shows, labels and values>" at the right place in the text.
- Where something is unreadable, cut off or you are not sure of a number, write "[UNCLEAR p.NN: <what>]". Never guess a number.
- Use only what is on these pages. Do not add facts from memory. Do not praise, apologise or comment on the task."""


def main():
    ap = argparse.ArgumentParser(description='Gemini first draft of teaching notes (see the top of this file).')
    ap.add_argument('source', nargs='?')
    ap.add_argument('--title', help='lesson title (also the draft file name)')
    ap.add_argument('--subject', default='Mechanical Engineering')
    ap.add_argument('--pages')
    ap.add_argument('--pages-per-call', type=int, default=20)
    ap.add_argument('--model', default=gp.DEFAULT_MODEL)
    ap.add_argument('--rpm', type=float, default=4)
    ap.add_argument('--daily-cap', type=int, default=0)
    ap.add_argument('--redo', action='store_true')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()
    if not a.source or not a.title:
        ap.error('give the lesson source and --title')
    src = os.path.abspath(a.source)
    if not os.path.exists(src):
        sys.exit('File not found: ' + src)
    files = gp.list_sources(src)
    if not files:
        sys.exit('No PDF or picture files found.')
    fitz = gp.need_fitz()
    if len(files) == 1 and files[0].lower().endswith('.pdf'):
        doc, names = fitz.open(files[0]), None
    else:
        doc, names = gp.build_doc(fitz, files)
    total = doc.page_count
    first, last = gp.parse_range(a.pages, total)
    step = max(1, a.pages_per_call)
    pieces = [(p, min(p + step - 1, last)) for p in range(first, last + 1, step)]
    stem = gp.slug(a.title)
    parts_dir = os.path.join(DRAFT_ROOT, stem + '.parts')
    os.makedirs(parts_dir, exist_ok=True)

    def part_file(pc):
        return os.path.join(parts_dir, 'p%04d-%04d.md' % pc)
    todo = [pc for pc in pieces if a.redo or not os.path.exists(part_file(pc))]
    print('%s: %d pages, drafting %d-%d in %d parts; %d still to draft.'
          % (os.path.basename(src), total, first, last, len(pieces), len(todo)))
    cap = a.daily_cap or gp.default_cap(a.model)
    if a.dry_run:
        print('Calls needed: %d. Used today on %s: %d (own safety limit %d). Draft file: %s'
              % (len(todo), a.model, gp.calls_today(a.model), cap, os.path.join(DRAFT_ROOT, stem + '.md')))
        return

    key = gp.get_key()
    wait = 60.0 / a.rpm if a.rpm > 0 else 0
    used, stopped = 0, ''
    for i, pc in enumerate(todo):
        x, y = pc
        if gp.calls_today(a.model) >= cap:
            stopped = 'own daily safety limit reached (%d calls today on %s) - run the same command tomorrow' % (cap, a.model)
            break
        t0 = time.time()
        data = gp.piece_pdf(fitz, doc, x, y)
        if len(data) > 19e6:
            stopped = 'pages %d-%d are too big for one call; use --pages-per-call 10' % (x, y)
            break
        prompt = PROMPT.format(what='set of files' if names else 'file', source=os.path.basename(src), first=x, last=y,
                               total=total, subject=a.subject, title=a.title,
                               part=pieces.index(pc) + 1, parts=len(pieces))
        print('  pages %d-%d ...' % (x, y), end=' ', flush=True)
        try:
            res = gp.ask_text(key, a.model, data, prompt, wait)
        except gp.QuotaUsedUp:
            print('the free daily limit is used up.')
            stopped = 'daily limit used up - run the same command tomorrow and it carries on'
            break
        except RuntimeError as e:
            print('failed: %s' % e)
            stopped = 'error on pages %d-%d' % (x, y)
            break
        used += 1
        if res['_finish'] not in ('STOP', ''):
            print('(finish: %s - part may be cut short; try --pages-per-call 10)' % res['_finish'], end=' ')
        with open(part_file(pc), 'w', encoding='utf-8') as f:
            f.write(res['text'].strip() + '\n')
        print('%d words' % len(res['text'].split()), flush=True)
        rest = wait - (time.time() - t0)
        if rest > 0 and i < len(todo) - 1:
            time.sleep(rest)

    missing = [pc for pc in pieces if not os.path.exists(part_file(pc))]
    out = os.path.join(DRAFT_ROOT, stem + '.md')
    body = ['# %s - Gemini first draft' % a.title, '',
            '> FIRST PASS by Gemini from "%s", pages %d-%d. Not checked: verify every number and formula against the '
            'page pictures, then write the real note. FIGURE lines are the diagrams to carry over; UNCLEAR lines need a '
            'look at the page.' % (os.path.basename(src), first, last), '']
    if names:
        body += ['Pages are numbered across the files in name order: ' + ', '.join(
            '%d = %s' % (n + 1, names[n]) for n in range(first - 1, min(last, first + 29))) +
            (' ...' if last - first >= 30 else ''), '']
    for pc in pieces:
        if os.path.exists(part_file(pc)):
            with open(part_file(pc), encoding='utf-8') as f:
                body += [f.read().strip(), '']
        else:
            body += ['<!-- pages %d-%d not drafted yet -->' % pc, '']
    with open(out, 'w', encoding='utf-8') as f:
        f.write('\n'.join(body))
    print('Calls this run: %d. Parts still to draft: %d.%s' % (used, len(missing), (' ' + stopped) if stopped else ''))
    print('Draft written: ' + out)


if __name__ == '__main__':
    main()
