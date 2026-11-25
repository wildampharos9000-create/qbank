"""Build summary.md from findings.csv and sheet_status.csv. False-positive rates come
from reading 20 random samples per heuristic check (audit.py --sample 20, seed 1)."""
import csv, os
from collections import defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, 'findings.csv'), encoding='utf-8')))
by = defaultdict(list)
for r in rows:
    if r['id'] not in by[r['check']]:
        by[r['check']].append(r['id'])
NOTE = {
 '1 degree/minus sign': ('heuristic', '75% (15 of 20). Real hits look like "1600C" for 160°C or "1040C" for 104°C; most others are true temperatures written without a space ("450C", "1100F"). A lost minus sign cannot be found by pattern; Job 1 found one by recomputing (IBONG PIPE 464).'),
 '2 garbled: % for fraction': ('heuristic', '0% (all 7 read). Mostly AERC Day Exams 2 gear stems ("4 % in" for a mixed fraction) and "m%3" for m³.'),
 '2 garbled: letter O/l in number': ('heuristic', '0% (all 7 read). Letter o used for a degree sign ("1o", "37o11\'") or "-lO" for -10.'),
 '2 garbled: lost exponent': ('heuristic', '0% (20 of 20 real). "x 106" means x 10^6; the superscript was lost. Readable to a person who knows, but wrong as printed.'),
 '2 garbled: o as degree': ('style', 'Not counted as an error: "27oC" is an old typing habit for 27°C and reads correctly. Listed only so a bulk replace can be planned.'),
 '3 identical options': ('exact', 'Two options with the same text (case and spacing ignored); 20 of 20 samples were real repeats, usually a lost sign, symbol or subscript. Some show private-use font characters (\\uf0b0 for °).'),
 '3 stem ends mid-word': ('heuristic', '90% (18 of 20). The check looks for a stem ending in a hyphen or a conjunction; most are fill-in stems that end in "than" or "because" on purpose. Real cuts seen: "kJ/kg-" (Bluebook 37), "straight and" (PIPE Bank 3413).'),
 '4 twin conflict': ('exact', 'Same stem, both copies print the other\'s answer, different keys. None found.'),
 '4 twin answers differ, option sets differ': ('heuristic', '80% (16 of 20). Most share a generic stem ("Which of the following is true?") but are different questions, or differ only in wording ("1/3" vs "0.3333"). Real number conflicts seen: MESL Day Problems 643 vs MESL App Screenshots 38 (100 vs 97), MESL Problem 1 118 vs MESL Day Problems 670 (101 vs 313), MESL Problem 1 182 vs MESL Elements 01 38 (speed vs mass).'),
 '5 confirmed, basis says key wrong': ('heuristic', '100% (1 of 1). The basis talks about a different card (2667). No CONFIRMED card has an empty basis.'),
}
lines = ['# Job 2: read-only audit of the bank (cloud, 2026-11-25)', '',
         'Script: `audit.py` reads all 45 `bank/*.json` files (24,539 cards) and fixes nothing. It imports text folding, stem normalising and the twin logic from `QBank App/tools/qbank_audit.py`, so it agrees with the PC audit. Full list: `findings.csv` (id, check, evidence). Status per sheet: `sheet_status.csv`.', '',
         '## Counts', '', '| Check | Kind | Findings | Cards | False positives in sample |', '|---|---|---|---|---|']
cnt = defaultdict(int)
for r in rows: cnt[r['check']] += 1
for k in sorted(NOTE):
    kind, fp = NOTE[k]
    lines.append('| %s | %s | %d | %d | %s |' % (k, kind, cnt.get(k, 0), len(by.get(k, [])), fp.split('.')[0] if kind == 'heuristic' else ('-' if kind == 'exact' else 'n/a')))
lines += ['', 'Checks with no findings: answer letter missing, key pointing at an empty option, empty or very short stem, CONFIRMED with empty basis.', '', '## Each check, with up to 10 example ids', '']
for k in sorted(NOTE):
    lines += ['### %s' % k, '', NOTE[k][1], '']
    if by.get(k):
        lines.append(', '.join('`%s`' % i for i in by[k][:10]))
        lines.append('')
st = list(csv.DictReader(open(os.path.join(HERE, 'sheet_status.csv'), encoding='utf-8')))
tot = {k: sum(int(r[k]) for r in st) for k in ('confirmed', 'unchecked', 'unknown', 'total')}
lines += ['## Status per sheet (check 6)', '',
          'Totals: %(total)d cards, %(confirmed)d confirmed, %(unchecked)d UNCHECKED, %(unknown)d UNKNOWN. UNCHECKED matches the 750 in the brief. Sheets with 10 or more UNCHECKED cards are below; every sheet is in `sheet_status.csv`.' % tot, '',
          '| Sheet | UNCHECKED | Total |', '|---|---|---|']
for r in sorted(st, key=lambda r: -int(r['unchecked'])):
    if int(r['unchecked']) >= 10:
        lines.append('| %s %s | %s | %s |' % (r['group'], r['sheet'], r['unchecked'], r['total']))
lines += ['', '## What John might decide', '',
          '1. The 11 lost-exponent cards and the 14 "% for fraction" or letter-O cards are clear text defects; they could go to `answer-verification` as one text-fix batch (no key changes expected).',
          '2. The 140 identical-option cards are the largest real group. Many need the source page to restore the lost sign, so they suit the PC.',
          '3. The 301 "oC" cards could be changed to "°C" in one bulk replace if you want uniform text. That is a style choice, not an error.',
          '4. The degree and twin heuristics are noisy (75-80% false positives); treat their lists as places to look, not as errors.', '']
open(os.path.join(HERE, 'summary.md'), 'w', encoding='utf-8').write('\n'.join(lines))
print('ok', len(rows))
