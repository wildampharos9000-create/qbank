"""Read-only audit of bank/*.json (Job 2). Fixes nothing.

Writes findings.csv (id, check, evidence) and sheet_status.csv next to this file, and
prints counts. Text folding, stem normalising and the twin-conflict logic are imported
from QBank App/tools/qbank_audit.py so the two tools agree.
Run: python3 audit.py [--sample N]   (--sample prints N random candidates per check)
"""
import csv, glob, importlib.util, json, os, random, re, sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
spec = importlib.util.spec_from_file_location('qa', os.path.join(ROOT, 'QBank App', 'tools', 'qbank_audit.py'))
qa = importlib.util.module_from_spec(spec); spec.loader.exec_module(qa)

cards = []
for f in sorted(glob.glob(os.path.join(ROOT, 'bank', '*.json'))):
    cards += json.load(open(f, encoding='utf-8'))

def ctx(s, m, w=30):
    a, b = max(0, m.start() - w), min(len(s), m.end() + w)
    return ('...' if a else '') + s[a:b].replace('\n', ' ') + ('...' if b < len(s) else '')

# ---- check 1: lost degree signs and lost minus signs (heuristic) ----
TEMP_WORDS = re.compile(r'temperat|°|\bdeg|\bdegree|\bheat|\bboil|\bsteam|\bair\b|\brefrig|\bevaporat|\bcondens|\bcool|\bfreez|\bbrine|\bice\b', re.I)
ANGLE_WORDS = re.compile(r'\bangle|\binclin|\bslope|\bbearing\b|\blatitude|\blongitude|\bazimuth|\bsin\b|\bcos\b|\btan\b|\bdegree', re.I)
# "590C" / "2000F": a degree sign read as 0 and glued to the unit letter
DEG_GLUED = re.compile(r'(?<![\d.])(\d{1,4}0)([CF])(?![a-zA-Z])')
# angle-like value over 360 that ends in 0, next to an angle word
DEG_ANGLE = re.compile(r'(?:angle|inclined|slope|bearing|latitude|longitude)\b[^.\d]{0,25}?(?<![\d.])(\d{3,4}0)(?![\d.])(?!\s?[A-Za-z%/])', re.I)
# bearing written N 300 E
DEG_BEARING = re.compile(r'\b[NS]\s?(\d{2,3}0)\s?[EW]\b')
# minus sign lost: "at 20.5C" with freezing context words, or space-digit after "at -" missing
COLD_WORDS = re.compile(r'\bbelow zero|\bfreez|\bfrozen|\bbrine|\bice\b|\bevaporat|\bcold storage|\bsub-?zero', re.I)

def check_degree(c, q):
    out = []
    if TEMP_WORDS.search(q):
        for m in DEG_GLUED.finditer(q):
            v = int(m.group(1))
            unit = m.group(2)
            # 100C, 200F etc. are often real; flag when the value without its last 0
            # is a plausible temperature AND the value itself is unusually high
            # glued "1040C" with the trailing 0 dropped is still a plausible temperature
            if v >= 100:
                out.append('glued: ' + ctx(q, m))
    if ANGLE_WORDS.search(q):
        for m in DEG_ANGLE.finditer(q):
            if int(m.group(1)) > 360:
                out.append('angle>360: ' + ctx(q, m))
    for m in DEG_BEARING.finditer(q):
        if int(m.group(1)) > 90:
            out.append('bearing>90: ' + ctx(q, m))
    return out

# ---- check 2: garbled characters ----
LETTER_O_IN_NUM = re.compile(r'(?<![A-Za-z\d])\d+[Oo]\d|(?<![A-Za-z])\d+\.[Oo]\b|-[lI][Oo0]\b|(?<![A-Za-z])[lI][Oo0]\d|\b\d+[Oo](?=\s?(?:mm|cm|m|kg|kPa|psi|ft|in)\b)')
PCT_FRAC = re.compile(r'\d\s%\s?(?:in\b|inch|")|^\s*\d+\s?%\s?in\.?\s*$|\b[a-zA-Z]%\d|\d%\d|%-in|%\s?x\s?\d')
REPL = re.compile(r'�|Ã.|â€|Â[^\w]|ï»¿')
EXP_LOST = re.compile(r'[x×]\s?10([1-9]\d?)\b(?!\s?(?:mm|cm|m|kg|in|ft|psi|kPa|MPa|kN|N|lb|rpm|%))')
O_DEGREE = re.compile(r'\d\s?o\s?[CF]\b')

def check_garble(c, texts):
    out = []
    for lab, s in texts:
        for rx, tag in ((LETTER_O_IN_NUM, 'letter O/l in number'), (PCT_FRAC, '% for fraction'),
                        (REPL, 'broken encoding'), (EXP_LOST, 'lost exponent'), (O_DEGREE, 'o as degree')):
            m = rx.search(s)
            if m:
                out.append('%s (%s): %s' % (tag, lab, ctx(s, m, 25)))
    return out

# ---- check 3: key, options, stem shape ----
SHORT_OK = {'a', 'i', 'x', 'y', 'z', 'n', 'p', 'q', 'v', 'k', 'r', 't', 'h', 'd', 'f', 'g', 'm', 's', 'c'}
def check_shape(c, q, ch):
    out = []
    present = [L for L in 'ABCD' if (ch.get(L) or '').strip()]
    ans = (c.get('answer') or '').strip()
    letters = [x for x in re.split(r'[,\s]+', ans.upper()) if x]
    if len(present) >= 2 and not letters and not (c.get('answerText') or '').strip():
        out.append(('key missing', '%d options, no key' % len(present)))
    for L in letters:
        if L in 'ABCD' and present and L not in present:
            out.append(('key on empty option', 'key %s, options %s' % (L, ''.join(present))))
    folded = [(L, re.sub(r'\s+', ' ', ch[L]).strip().lower().rstrip('.')) for L in present]
    seen = defaultdict(list)
    for L, v in folded:
        seen[v].append(L)
    for v, Ls in seen.items():
        if len(Ls) > 1 and v:
            out.append(('identical options', '%s = %r' % ('/'.join(Ls), v[:40])))
    codes, detail = qa.analyse_stem(q)
    if 'STEM_TRUNC_HARD' in codes or 'STEM_VALUE_ERR' in codes:
        out.append(('stem empty or very short', detail))
    t = q.strip()
    if t and not re.search(r'[.?!:;)\]"\'”’_%°0-9]$', t):
        last = re.findall(r'[A-Za-z]+$', t)
        if re.search(r'[A-Za-z]-$', t) or (last and last[0].lower() in {'and', 'but', 'nor', 'whereas', 'because', 'while', 'than'}):
            out.append(('stem ends mid-word', '...' + t[-40:]))
    return out

# ---- check 5: confirmed with empty or self-contradicting basis ----
WRONG = re.compile(r'(?<!source.s own printed )(?<!source.s own printed answer )\b(?:key|answer|keyed \w+)\s+(?:is|was|looks|seems|appears)?\s*(?:wrong|incorrect|in error)\b|\bwrong key\b|\bincorrect key\b|\bkey (?:\w+ )?(?:does not|doesn\'t) (?:match|reproduce)', re.I)
FIXED = re.compile(r'key changed|rewritten|corrected|more than one option accepted', re.I)

rows = []
def add(cid, check, ev):
    rows.append((cid, check, ev[:300]))

status_by_sheet = defaultdict(Counter)
for c in cards:
    cid, q, ch = c['id'], c.get('q') or '', c.get('choices') or {}
    status_by_sheet[(c['group'], c['sheet'])][c.get('status') or '(blank)'] += 1
    for ev in check_degree(c, q):
        add(cid, '1 degree/minus sign', ev)
    texts = [('stem', q)] + [(L, ch[L]) for L in 'ABCD' if ch.get(L)]
    for ev in check_garble(c, texts):
        add(cid, '2 garbled: ' + ev.split(' (')[0], ev)
    for chk, ev in check_shape(c, q, ch):
        add(cid, '3 ' + chk, ev)
    if (c.get('status') or '').lower() == 'confirmed':
        b = (c.get('basis') or '').strip()
        if not b:
            add(cid, '5 confirmed, empty basis', '')
        elif WRONG.search(b) and not FIXED.search(b):
            add(cid, '5 confirmed, basis says key wrong', ctx(b, WRONG.search(b), 40))

# ---- check 4: twin conflicts (same normalised stem, comparable options, different answers) ----
def as_row(c):
    ch = c.get('choices') or {}
    return {'answer': (c.get('answer') or '').strip().upper(), 'answer_text': c.get('answerText') or '',
            'opts': {L: ch.get(L) or '' for L in 'ABCD'}, 'status': (c.get('status') or '').upper(),
            'flag': c.get('flag') or '', 'id': c['id']}
by_stem = defaultdict(list)
for c in cards:
    if len(qa.norm_stem(c.get('q'))) >= 15:
        by_stem[qa.norm_stem(c.get('q'))].append(as_row(c))
for stem, grp in by_stem.items():
    if len(grp) < 2:
        continue
    live = [(qa._ans_text(x), x) for x in grp if x['status'] != 'UNKNOWN' and 'see MY NOTES' not in x['flag']]
    live = [(t, x) for t, x in live if t]
    if len(live) < 2:
        continue
    if any(not qa._same(live[i][0], live[j][0]) for i in range(len(live)) for j in range(i + 1, len(live))):
        ev = ' | '.join('%s=%s' % (x['id'], t[:30]) for t, x in live)
        # comparable = every copy prints the others' answer (qbank_audit's DUP_CONFLICT);
        # otherwise the copies print different option sets (its DUP_OPTIONSET_DIFFERS)
        tag = '4 twin conflict' if qa._sets_comparable(live) else '4 twin answers differ, option sets differ'
        for _, x in live:
            add(x['id'], tag, ev)

with open(os.path.join(HERE, 'findings.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['id', 'check', 'evidence']); w.writerows(rows)
with open(os.path.join(HERE, 'sheet_status.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['group', 'sheet', 'confirmed', 'unchecked', 'unknown', 'other', 'total'])
    for (g, s), cnt in sorted(status_by_sheet.items()):
        other = sum(v for k, v in cnt.items() if k not in ('confirmed', 'unchecked', 'unknown'))
        w.writerow([g, s, cnt['confirmed'], cnt['unchecked'], cnt['unknown'], other, sum(cnt.values())])

counts = Counter(r[1] for r in rows)
tot = Counter()
for cnt in status_by_sheet.values():
    tot.update(cnt)
print('%d cards; status: %s' % (len(cards), dict(tot)))
for k in sorted(counts):
    print('%5d  %s' % (counts[k], k))
if '--sample' in sys.argv:
    n = int(sys.argv[sys.argv.index('--sample') + 1])
    random.seed(1)
    by = defaultdict(list)
    for r in rows:
        by[r[1]].append(r)
    for k in sorted(by):
        print('\n##', k)
        for r in random.sample(by[k], min(n, len(by[k]))):
            print(' ', r[0], '|', r[2][:150])
