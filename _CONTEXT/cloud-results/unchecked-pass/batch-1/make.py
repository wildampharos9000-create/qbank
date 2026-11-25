"""Job 6 batch 1: builds examined.txt, ids.txt, verdicts.txt, and the counts for summary.md."""
import re, collections
from cand import *
FD = 'MD|Faires Machine Design Solutions|'
V = {
 FD+'125': ('D', 'Moments (kip-in) are 28 to 12 under the 3000-lb load and 26 to -6 under the 2400-lb load; Soderberg with N = 1.5 gives b = 0.961 and 1.062 in. The stem says to check each section, so the larger, 1.062 in, governs.'),
 FD+'126': ('D', 'sn = 0.85 × 0.90 × 0.5(72)(10)^0.085 = 33.5 ksi; Soderberg with N = 1.5 gives b = 0.875 in (2400-lb section) and 0.854 in (3000-lb section). The stem says to check each section, so 0.875 in governs.'),
 FD+'163': ('C', 'A 1/4 turn at 7 tpi advances the nut 1/28 in, shared by bolt (k = 994,020 lb/in) and tube (k = 1,000,000): Fi = (1/28)/(1/kb + 1/kc) = 17,804 lb. The book value treats the bolt alone.'),
 'MD|MD Hard Terms 2|127': ('D', 'S = (r/c)²(μN/p) = 500² × (0.020 × 15)/(2000/0.075²) = 0.211; the stem gives the radial clearance. Option D, as printed.'),
 'MD|MD Exam 1|39': ('C', 'n = G d/(8 k C³) = 11.5e6 × 0.207/(8 × 42.5 × 125) = 56.0 coils; steel wire gauge No. 5 is 0.207 in and G = 11.5e6 psi for spring steel. No other wire gauge value gives an option.'),
 'PIPE|Weekly Exam 8|10': ('A', 'Same fan, so the fan laws apply: power goes as flow cubed, 15(0.25/0.1)³ = 234.4 kW. The earlier note already rewrote option A to this value.'),
 'MD|MD Hard Terms 2|5': ('C', 'At the outer surface the principal stresses are hoop 2σ0, longitudinal σ0 and radial 0, so the maximum shear is (2σ0 − 0)/2 = σ0. The slide key 0.5σ0 is only the in-plane shear.'),
 'MD|Refresher Set 7|6': ('B', 'θ = TL/(GJ) with L = 20d gives d³ = 640T/(πGθ); steel G = 79.3 GPa (11.5 Mpsi) gives d = 41.9 mm. 80 GPa would give 41.8, so only this standard value fits an option.'),
 'MESL|Refresher Set 9|45': ('D', 'σ = EαΔT = 207 GPa × 11.7 µm/m·°C × 100 °C = 242 MPa = 242,000 kPa, with standard steel values (30 Mpsi, 6.5e-6 per °F). With 200 GPa the answer would be 234,000.'),
}
batch = ['PIPE|PIPE Bank 1-2399|1611', 'PIPE|PIPE Bank 1-2399|3194', 'MD|MD Terms Refresher|79', 'MD|Machine Elements Past Board|145']
prob = [c['id'] for c in sorted([c for c in unc if pri(c) < 9 and c['type'] in ('Problem solving', 'Direct answer')], key=lambda c: (pri(c), c['id']))]
extra = ['MD|MD Hard Terms 2|5', 'MD|MD Hard Terms 2|79', 'MD|MD Hard Terms 3|15', 'MD|MD Hard Terms 3|5', 'MD|MD Hard Terms 3|3', 'MD|MD Hard Terms 3|99', 'MD|Pang Malakasang MD Elements 08|41', 'MD|Pang Malakasang MD Elements 08|90']
for i in prob + extra:
    if i not in batch: batch.append(i)
batch = batch[:100]
for i in V:
    assert i in batch, i
    assert i in cards and cards[i]['status'] == 'unchecked', i
    assert V[i][0] == cards[i]['answer'], (i, V[i][0], cards[i]['answer'])
open('examined.txt', 'w').write('\n'.join(batch) + '\n')
out = ['# Job 6 batch 1, cloud session 2026-11-25. Format: apply_verdicts.py header. Numbers from calc.py in this folder.', '']
for i, (k, b) in V.items():
    assert 25 <= len(b) <= 260, (i, len(b))
    out += ['@ ' + i, 'status: CONFIRMED', 'grade: settled', 'basis: ' + b, '']
open('verdicts.txt', 'w', encoding='utf-8').write('\n'.join(out))
open('ids.txt', 'w').write('\n'.join(V) + '\n')
def why(c):
    b = (c.get('basis') or '')
    t = re.match(r'\s*\[([^\]]*)\]', b); t = t.group(1) if t else ''
    for key in ('stem incomplete', 'source conflict', 'reviewer answer', 'source only'):
        if key in t.lower(): return key
    if re.search(r'table|assum|convention|reviewer', b, re.I): return 'rests on a table, assumption or reviewer convention'
    return 'other'
cnt = collections.Counter(why(cards[i]) for i in batch if i not in V)
print(len(batch), 'examined;', len(V), 'settled;', dict(cnt))
print('basis names a table or assumption:', sum(1 for i in batch if i not in V and SKIP.search(cards[i].get('basis') or '')))
