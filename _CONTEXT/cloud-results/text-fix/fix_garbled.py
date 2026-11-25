# group 3: "%" for a fraction (AERC Day Exams 2) and letter O or l inside a number.
# The lost fractions are restored from the keyed answer: each value below reproduces the printed key (calc.py).
def q(i, *subs):
    t = CARDS[i]['q'].replace('\n', ' ')
    for a, b in subs:
        assert a in t, (i, a)
        t = t.replace(a, b)
    return t
A2 = 'MD|AERC Day Exams 2|'
FIX = [
 dict(id=A2+'141', sets={'Q': q(A2+'141', ('3 %in anda', '3 3/4 in and a'))}, basis='Mean diameter = 14 − F sin 37.5° = 11.72 in for F = 3 3/4 in (D), the only face width in eighths that fits. The stem printed "3 %in anda"; written "3 3/4 in and a".'),
 dict(id=A2+'163', sets={'Q': q(A2+'163', ('4 % in', '4 1/2 in')), 'C': '149.82 fpm'}, basis='Axial speed = π D tan 10° × 900/12 = 186.96 fpm for D = 4 1/2 in (B); D = 4 in gives option A, 166.18. The stem printed "4 % in", now 4 1/2 in. Option C "fom" corrected to "fpm".'),
 dict(id=A2+'165', sets={'Q': q(A2+'165', ('pitch of % in and pitch diameter of 2 % in', 'pitch of 3/4 in and pitch diameter of 2 1/2 in'))}, basis='Lead 2 × 0.75 = 1.5 in, tan λ = 1.5/(π × 2.5) gives lead angle 10.81°, helix angle 79.19° (C). The stem printed "% in" twice; restored as 3/4 in and 2 1/2 in, the pair that fits.'),
 dict(id=A2+'167', sets={'Q': q(A2+'167', ('diameter of 2 % in', 'diameter of 2 1/4 in'), ('1 % in pitch', '1 3/4 in pitch'))}, basis='Center distance = (2.25 + 52 × 1.75/π)/2 = 15.61 in (B), the only pair in eighths that fits. The stem printed "% in" twice; restored as 2 1/4 in and 1 3/4 in.'),
 dict(id=A2+'168', sets={'Q': q(A2+'168', ('4% in', '4 1/4 in'), ('1 % in pitch', '1 1/2 in pitch'))}, basis='Lead angle from D = 4.25 in and lead 4 × 1.5 in, efficiency (cos φ − f tan λ)/(cos φ + f cot λ) = 92.25% (C), the pair that fits. The stem printed "% in" twice; restored as 4 1/4 in and 1 1/2 in.'),
 dict(id=A2+'192', sets={'A': '3/4 in', 'B': '5/8 in', 'C': '1 in', 'D': '1 1/4 in'}, basis='Chain pitch p = D sin(180°/N) = 25.654 × sin 2.25° = 1.007, so 1 in (C, printed "lin"). A, B and D printed "% in" (lost fractions); restored as 3/4, 5/8 and 1 1/4, typical wrong pitches.'),
 dict(id='PIPE|IBONG PIPE|393', sets={'B': '0.5 ft/sec', 'C': '1.0 ft/sec', 'D': '2.0 ft/sec'}, basis='Continuity: v_B = 1 × (4/2)² = 4 ft/sec (A). B to D printed "O.5 t/sec", "1.o t/sec", "2.0 t/sec" (letter O for zero, lost f); restored as 0.5, 1.0 and 2.0 ft/sec.'),
 dict(id='MESL|MESL Elements|287', sets={'Q': 'Express 45° in mils'}, basis='A circle is 6400 mils, so 45° = 45/360 × 6400 = 800 mils (B). The stem printed "45o" (letter o for the degree sign); written 45°.'),
 dict(id='MESL|MESL Problem 1|51', sets={'B': '39°6’48”; 98°51’54”'}, basis='Cosine rule c = 5.04 cm, A = 39°6′, B = 108°54′, close to option A (its seconds come from rounding). Option B printed "o" for the degree sign; written °.'),
 dict(id='PIPE|ALCO PIPE Refresher|149', sets={'Q': q('PIPE|ALCO PIPE Refresher|149', ('37o11’', '37°11’'), ('25o43’', '25°43’'))}, basis='h = 21/(cot 25°43′ − cot 37°11′) = 27.7 m, about 28 m (C). The stem printed "37o11’" and "25o43’" (letter o for the degree sign); written °.'),
 dict(id='MD|MDSL Problems|7', sets={'Q': q('MD|MDSL Problems|7', ('exceed 1o in', 'exceed 1° in'), ('G = 77 x 106 MPa', 'G = 77 x 10^6 kPa'))}, basis='d = 2τL/(Gθ) = 2 × 83e6 × 1.8/(77e9 × 0.017453) = 222.3 mm (A). The stem printed "1o" and "77 x 106 MPa"; written 1° and 77 x 10^6 kPa (77 GPa), as in twin MDSP IBONG 69.'),
 dict(id='MD|MDSP IBONG|69', sets={'Q': q('MD|MDSP IBONG|69', ('exceed 1o in', 'exceed 1° in'), ('83 MMa', '83 MPa'), ('77 x 106 kPa', '77 x 10^6 kPa'))}, basis='d = 2τL/(Gθ) = 2 × 83e6 × 1.8/(77e9 × 0.017453) = 222.3 mm (A). The stem printed "1o", "83 MMa" and "77 x 106 kPa"; written 1°, 83 MPa and 77 x 10^6 kPa.'),
 dict(id='PIPE|PIPE Problems 4|59', sets={'Q': q('PIPE|PIPE Problems 4|59', ('-lO°Cand', '-10°C and'), ('KJ/kg-OK', 'KJ/kg-°K'), ('specifiC', 'specific'))}, basis='m = 60 × 1100/3600 = 18.33 kg/s; Q = 18.33 × 1.072 × 6 = 117.9 kW = 33.5 TR (C). The stem printed "-lO°Cand", "kg-OK" and "specifiC"; written -10°C and, kg-°K, specific.'),
]
