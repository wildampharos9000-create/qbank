# group 5: "stem ends mid-word" (38 cards; 30 read correctly) and the twin cards (no defect found; see summary.md).
def q(i, *subs):
    t = CARDS[i]['q'].replace('\n', ' ')
    for a, b in subs:
        assert a in t, (i, a)
        t = t.replace(a, b)
    return t
BB = 'PIPE|Bluebook|37'
FIX = [
 dict(id=BB, sets={'Q': q(BB, ('c = 0.72 kJ/kg-', 'c = 0.72 kJ/kg-K.')), 'A': '7.68 kW', 'D': '12.03 kW'}, basis='Q = 800(0.72)(12)/900 s = 7.68 kW; W = 7.68/2.5 = 3.07 kW (B). The stem was cut at "kg-" (restored "kg-K."); A and D read 7.08 and 12.08, restored as 7.68 and 12.03 from twins IBONG PIPE 207 and ALCO PIPE Refresher 26.'),
 dict(id='PIPE|IBONG PIPE|990', grade='checked; printed answer corrected', sets={'Answer text': '5 °C'}, basis='The source page prints the answer as "5⁰ C" (the card basis says so), and twin PIPE Bank 2430 keys 5 C. The stored "50 C" read the degree sign as a zero; written 5 °C.'),
 dict(id='PIPE|IBONG PIPE|991', grade='checked; printed answer corrected', sets={'Answer text': '17 °C'}, basis='The source page prints the answer as "17⁰ C" (the card basis says so), and twin PIPE Bank 2431 keys 17 C. The stored "170 C" read the degree sign as a zero; written 17 °C.'),
 dict(id='PIPE|IBONG PIPE|1412', grade='checked; printed answer corrected', sets={'Answer text': '-12 °C'}, basis='Water ice cracks when frozen below about −12 °C; the existing basis already names "-120C" as the degree sign read as zero. Written -12 °C.'),
 dict(id='MD|MD Elements & MCQ|937', status='UNCHECKED', sets={'Q': q('MD|MD Elements & MCQ|937', ('healing', 'heating'))}, grade='source conflict; printed text corrected', basis='Twin MD Elements 266 keys "cooling slowly in air"; this card keys "cooling slowly in water". Copper anneals whether it is quenched or air-cooled, so no source settles it. Stem typo "healing" fixed; key B kept.'),
 dict(id='MD|MD Elements & MCQ|365', sets={'Q': q('MD|MD Elements & MCQ|365', ('hoes', 'holes'))}, basis='Twist drills suit holes up to about five times the diameter, as in twin MD Elements 1059 (B). The stem misspelled holes as "hoes"; corrected.'),
 dict(id='MD|MD Elements & MCQ|407', sets={'Q': q('MD|MD Elements & MCQ|407', ('White soldering', 'While soldering'))}, basis='Flux helps melting, protects against oxidation and wets the molten metal, so All of the above (D). The stem printed "White soldering"; corrected to "While soldering".'),
 dict(id='MESL|MESL Elements|1669', status='UNCHECKED', grade='stem incomplete', basis='The stem stops after "externally and" (same source cut as twin MESL Elements 1670), so it is unclear what the interval applies to. Key A (annually) is kept; the OSHS twelve-month rule fits it.'),
]
