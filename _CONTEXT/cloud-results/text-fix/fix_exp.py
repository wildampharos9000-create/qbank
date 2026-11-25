# group 2: lost exponent. Form chosen: 10^n (235 cards in bank/ use "10^n", 98 use superscript digits).
import re
def fixexp(t):
    """x 106 -> x 10^6 ; x 10-7 -> x 10^-7 (only after a multiplication sign and a mantissa)."""
    return re.sub(r'(?<=[xX×] )10(-?\d{1,2})(?!\d)|(?<=[xX×])10(-?\d{1,2})(?!\d)', lambda m: '10^' + (m.group(1) or m.group(2)), t)
def allopts(i, letters='ABCD'):
    ch = CARDS[i]['choices']
    return {k: fixexp(ch[k]) for k in letters if ch.get(k) and fixexp(ch[k]) != ch[k]}
def stem(i): return fixexp(CARDS[i]['q'].replace('\n', ' '))
def mk(i, basis, q=False, opts=True, **kw):
    s = {}
    if q: s['Q'] = stem(i)
    if opts: s.update(allopts(i))
    d = dict(id=i, sets=s, basis=basis); d.update(kw); return d
FIX = [
 mk('MESL|MESL Problem 4|172', 'Largest box with length + girth = 600: square end a = 100, L = 200, V = 2 × 10^6 cm³ (B). The options lost their exponents (2x104 and so on); written as 2x10^n.'),
 mk('PIPE|Bluebook|55', 'V = Re·μ/(ρD) = 1 × 10^6 × 3.8 × 10^-7/(0.00234 × 2) = 81.2 ft/s (D). The stem lost the exponents in 1x106 and 3.8x10-7; written with ^.', q=True, opts=False),
 mk('MESL|MESL Prime Coaching Compiled|149', 'Re = 1.5 × 0.0447/(6.58 × 10^-7) = 1.02 × 10^5 (C). The stem and the options lost their exponents; written with ^.', q=True),
 mk('PIPE|PIPE Problems 3|55', 'Re = ρVD/μ with D = 2 ft gives V = 81.2 ft/s (D), as in twin Bluebook 55. The stem lost the exponent in 1 x 106; written 10^6.', q=True, opts=False),
 mk('MD|Machine Elements Past Board|90', 'E = 44 000/0.00105 = 41.905 × 10^6 psi (A). The options lost their exponents (x 106); written x 10^6.'),
 mk('PIPE|IBONG PIPE|657', 'The speed of light is 2.998 × 10^8 m/s (A). Options B, C and D lost their exponents (x 109, x 1010, x 107); written with ^.'),
 mk('PIPE|Bluebook|52', 'The item tests units: pLAN = kPa·m·m²/s = kW (B); 89.5 × 10^3 J-m/s (C, exponent restored) has the wrong unit. Option C lost its exponent (x 103); written 10^3.'),
 mk('PIPE|ALCO Problem Sets|168', 'Annual energy 106.4 million kW-hr from the existing basis (A), and twin ATM PIPE Bank 23 keys 106 × 10⁶. The options lost their exponents (x 106); written x 10^6.'),
 mk('PIPE|ALCO PIPE Refresher|202', 'Water energy = 13.5 × 10^6/0.75 = 18 × 10^6 kWh; Δh = 18e6 × 3.6e6/(1000 × 9.81 × 25e6 × 100) = 2.64 m (A). The stem lost the exponent in 13.5 x 106; written 10^6.', q=True, opts=False),
 mk('PIPE|ALCO Problem Sets|116', 'U = 4794(417.3) + 2.95(2506) = 2.008 × 10^6 kJ (D), per the existing basis and twin More Practice Solving 126. The options lost their exponents; written 10^n.'),
 mk('MESL|MESL Prime Coaching Compiled|184', 'N = pV/(kT) = 120 × 2e-6/(1.3807e-23 × 250) = 6.95 × 10^16, so 7 × 10^16 (C). The options lost their exponents (5 x 1012 and so on); written 10^n.'),
]
