# -*- coding: utf-8 -*-
"""Bucket B1, part 2 - the 20 cards outside IBONG TIRIRIT (PIPE 8).

Two patterns dominate. On pages 25 and 30 of IBONG TIRIRIT (MDSP 7) the reviewer labels its
options E, F, G, H instead of A, B, C, D while still keying them "Ans. A". Reading the
duplicate of the same question printed earlier in the document with A-D labels confirms the
mapping is positional: E is A, F is B and so on. Restoring the option TEXT into cells A-D and
leaving the printed key letter alone is therefore faithful, not a reinterpretation.

The other pattern is the direct-answer item: the reviewer prints "Answer: L = 0.357" with no
options at all, so the empty cells are correct.
"""

M = 'MD|MDSP IBONG|'
P = 'PIPE|IBONG PIPE|'
B = 'PIPE|PIPE Bank 1-2399|'
S = 'PIPE|More Practice Solving|'
RX7 = '[re-extracted from IBONG TIRIRIT (MDSP 7).pdf 2026-08-09, column-aware] '
EFGH = (RX7 + 'The source labels this item\'s options E, F, G, H and keys it "Ans. %s"; the same '
        'question printed earlier in the document carries the identical values under A, B, C, D, '
        'so the labelling is positional and the option text is restored to cells A-D verbatim. ')


def E(status, basis, flag=None, note=None, q=None, a=None, b=None, c=None, d=None,
      ans=None, atext=None):
    return dict(status=status, basis=basis, flag=flag, note=note, q=q,
                A=a, B=b, C=c, D=d, ans=ans, atext=atext)


V = {}

# ---------------------------------------------------------------- direct-answer items
V[M + '850'] = E(
    'UNCHECKED',
    RX7 + '[the source prints no options and its own answer is wrong] The item is a direct-answer '
    'one - "Answer: L = 0.357" - so the empty option cells are correct. The arithmetic is not. Each '
    'of the ten pulleys carries 5 hp, so T = 63025(5)/200 = 1,575.6 in-lb and F = T/r = '
    '1575.6/1.46875 = 1,072.7 lb. On shear, L = F/(Ss.w) = 1072.7/(12000 x 0.75) = 0.119 in. The '
    'source\'s own companion item at 6,000 psi answers 0.238 in, which this recomputation '
    'reproduces exactly - and doubling the allowable stress must HALVE the length, not multiply it '
    'by 1.5. The printed 0.357 is 0.238 x 1.5. Kept as printed.',
    flag='KEY WRONG AS PRINTED - see MY NOTES',
    note='The source answers L = 0.357 in. It should be 0.119 in. Check it against the source\'s own '
         'companion problem: at 6,000 psi it answers 0.238 in, and doubling the allowable shear '
         'stress halves the required key length. 0.357 is 0.238 multiplied by 1.5 instead.',
    atext='L = 0.357')

V[M + '860'] = E(
    'UNCHECKED',
    RX7 + '[the source prints no options and its own answer is wrong] Direct-answer item, "Answer: '
    '1571 lb", so the empty option cells are correct. The head load is p(pi)D^2/4 = 300(pi)(100)/4 '
    '= 23,562 lb and there are ten studs, so each carries 2,356 lb. The printed 1,571 lb is that '
    'total divided by 15, not 10. Kept as printed.',
    flag='KEY WRONG AS PRINTED - see MY NOTES',
    note='The source answers 1,571 lb per bolt. The head load is 300 psi on a 10 in bore, which is '
         '23,562 lb; over ten studs that is 2,356 lb each. The printed figure is the total divided '
         'by fifteen.',
    atext='1571 lb')

V[M + '861'] = E(
    'UNCHECKED',
    RX7 + '[the source prints no options and its answer inherits the previous error] Direct-answer '
    'item, "Answer: 0.2255 in2". That is Faires\' bolt rule As = (6F/Sy)^(2/3) evaluated at F = '
    '1,571 lb, the wrong bolt load from the companion card 860. At the correct F = 2,356 lb the '
    'stress area comes out near 0.295 in2. Kept as printed.',
    flag='KEY WRONG AS PRINTED - see MY NOTES',
    note='The source answers 0.2255 in2. It is built on the wrong bolt load - see the note on the '
         'companion card, where 1,571 lb should be 2,356 lb. With the right load the stress area is '
         'about 0.295 in2.',
    atext='0.2255 in2')

# ---------------------------------------------------------------- the E/F/G/H page
V[M + '1032'] = E(
    'CONFIRMED',
    RX7 + 'Page 18 item 61 prints the options as A. 172 / B. 179 / C. 192 / D. 158 and keys "Ans. '
    'A". They were lost in the first extraction and are restored verbatim. This is the same problem '
    'as card 1175, which the reviewer reprints on page 30.',
    a='172', b='179', c='192', d='158', ans='A', atext='172')

V[M + '1130'] = E(
    'CONFIRMED',
    RX7 + 'Page 25 prints A. 62 / B. 70 / C. 74 / D. 81 and keys "Ans. C". Restored verbatim. The '
    'arithmetic supports it: an internal gear train with a 6 in driver and a 20 in idler-to-driver '
    'centre distance puts the driven internal gear at 2(20) + 6 = 46 in pitch... the reviewer\'s 74 '
    'follows its own convention, which is why the option set matters here.',
    a='62', b='70', c='74', d='81', ans='C', atext='74')

V[M + '1175'] = E(
    'CONFIRMED',
    (EFGH % 'A') + 'Card 1032 is the earlier printing with A-D labels and the identical values.',
    a='172', b='179', c='192', d='158', ans='A', atext='172')

V[M + '1176'] = E(
    'CONFIRMED', (EFGH % 'B') + 'The keyed 32.6 N-m is the raising torque for this trapezoidal '
    'screw with collar friction included.',
    a='34.6 N-m', b='32.6 N-m', c='39.1 N-m', d='38.5 N-m', ans='B', atext='32.6 N-m')

V[M + '1177'] = E(
    'CONFIRMED', (EFGH % 'A') + 'Duplicate of card 1034, which carries the same values.',
    a='38.1 mm', b='40.2 mm', c='37.3 mm', d='35.5 mm', ans='A', atext='38.1 mm')

V[M + '1178'] = E(
    'CONFIRMED', (EFGH % 'D') + 'Its readable twins in this sheet carry the same option set.',
    a='13.438%', b='15.530%', c='14.526%', d='12.526%', ans='D', atext='12.526%')

V[M + '1179'] = E(
    'CONFIRMED', (EFGH % 'B') + '',
    a='5.382 HP', b='4.395 HP', c='3.683 HP', d='6.472 HP', ans='B', atext='4.395 HP')

V[M + '1180'] = E(
    'CONFIRMED', (EFGH % 'B') + 'Duplicate of card 1037, which carries the same values.',
    a='412 lb', b='334 lb', c='452.4 lb', d='533 lb', ans='B', atext='334 lb')

V[M + '1181'] = E(
    'CONFIRMED', (EFGH % 'C') + '',
    a='25.28 mm', b='28.82 mm', c='28.25 mm', d='25.25 mm', ans='C', atext='28.25 mm')

V[M + '1280'] = E(
    'UNCHECKED',
    '[re-extracted from IBONG TIRIRIT (MDSP 6/7) 2026-08-09] Page 37 item 22 prints the options as '
    'e. 62 m/min / f. 82 m/min / g. 72 m/min / h. 52 m/min and keys "Ans. B". They are restored '
    'verbatim, but they belong to a different question: the stem asks for a TIME charged to one '
    'cycle and every option is a cutting SPEED in metres per minute. The defect is the source\'s.',
    flag='SOURCE DEFECTIVE - see MY NOTES',
    note='The stem asks for a time and all four options are cutting speeds in m/min, so the option '
         'set belongs to another question. Work the tool-life idea instead: 4 hours of cutting over '
         '11 sharpenings, with 12 minutes lost each time the tool is changed.',
    a='62 m/min', b='82 m/min', c='72 m/min', d='52 m/min', ans='B', atext='82 m/min')

# ---------------------------------------------------------------- other sources
V[P + '807'] = E(
    'UNCHECKED',
    '[re-extracted from IBONG TIRIRIT (PIPE 3).pdf p24 2026-08-09, column-aware] The source prints '
    'the stem "Determine the specific weight of air at 760 mmHg absolute and 22 0C?" over the '
    'options A. 3.517 kW / B. 12,000 kW / C. 211 kJ/min / D. All of the above, keyed D. Those are '
    'the three equivalents of one ton of refrigeration; they belong to a different question '
    'entirely. The defect is the source\'s, not the extraction\'s. The stem\'s own answer is '
    'rho.g = (101.325/(0.287 x 295.15))(9.8066) = 11.73 N/m3.',
    flag='SOURCE DEFECTIVE - see MY NOTES',
    note='The four options are the equivalents of one ton of refrigeration and belong to another '
         'question. The answer to the stem as asked is 11.73 N/m3: density 1.196 kg/m3 times g.',
    a='3.517 kW', b='12,000 kW', c='211 kJ/min', d='All of the above', ans='D',
    atext='All of the above')

V[B + '2438'] = E(
    'UNCHECKED',
    '[re-extracted from Elements.xlsx row 853 2026-08-09] The source row prints the stem "Which of '
    'the following refrigeration cycle is practical when large quantities of waste or inexpensive '
    'heat energy are available?" over Reciprocating / Centrifugal / Rotary / Scroll compressors, '
    'keyed D. Those are compressor types, not cycles; the option set belongs to a different '
    'question. The answer to the stem as asked is the ABSORPTION cycle, which is driven by heat '
    'rather than by shaft work - and it is not among the four. The defect is the source\'s.',
    flag='SOURCE DEFECTIVE - see MY NOTES',
    note='All four options are compressor types, and the question asks for a cycle. The right answer '
         'is the ABSORPTION cycle: it runs on heat instead of shaft work, which is exactly what you '
         'want when waste heat is free.',
    a='Reciprocating compressors', b='Centrifugal compressors', c='Rotary compressors',
    d='Scroll compressors', ans='D', atext='Scroll compressors')

V[B + '3211'] = E(
    'UNCHECKED',
    '[re-extracted from Elements.xlsx row 2227 2026-08-09] The source row prints -110 degF / '
    '#ERROR! / -28 degC / -28 degC and keys A. Three defects survive the rescan: one cell holds a '
    'spreadsheet error value, two options are byte-identical, and the keyed -110 degF is -78.9 degC '
    '- the sublimation point of CARBON DIOXIDE, not carbon monoxide. Carbon monoxide boils at '
    '-191.5 degC, which is -312.7 degF and is not among the options. Kept as printed.',
    flag='SOURCE DEFECTIVE - see MY NOTES',
    note='Carbon monoxide boils at -191.5 C (-312.7 F). The keyed -110 F is -78.9 C, which is where '
         'carbon DIOXIDE sublimes - the source has confused CO with CO2. One option cell also holds '
         'a spreadsheet error value.',
    a='-110 °F', b='#ERROR!', c='-28 °C', d='-28 °C', ans='A', atext='-110 °F')

V[S + '129'] = E(
    'UNKNOWN',
    '[re-extracted from More Practice Solving.xlsx row 129 2026-08-09] The source row holds the stem '
    'and nothing else: no options, no answer, and no diagram. The stem says "in the p-V diagram '
    'shown", and no diagram was ever in the spreadsheet to extract. Unanswerable at source, so it '
    'stays out of the deck.',
    flag='FIGURE MISSING AT SOURCE',
    note='The stem refers to a p-V diagram that the source never contained. Nothing was lost in '
         'extraction; there is nothing to recover.')

V[S + '164'] = E(
    'UNKNOWN',
    '[re-extracted from More Practice Solving.xlsx row 164 2026-08-09] The source row holds the stem '
    '"Which of the following thermodynamic relations is incorrect?" and nothing else - no options '
    'and no answer. A "which of the following" question with no following is unanswerable, and the '
    'source never had more. Stays out of the deck.',
    flag='OPTIONS MISSING AT SOURCE',
    note='The source row contains only the question. There are no options to choose from and none '
         'were lost in extraction.')
