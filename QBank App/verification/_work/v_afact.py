# -*- coding: utf-8 -*-
"""Factuality pass over the re-extracted bucket-A cards, 9 August 2026.

Each entry below is a card I worked individually after its text was confirmed against the
source. Cards not listed here keep the status the re-extraction left them at - UNCHECKED,
meaning the text is faithful to the source and the source is the only authority for the key.
"""

M = 'MD|MDSP IBONG|'
E = 'MD|MD Elements & MCQ|'
T = 'MATH|MATH|'


def C(basis, **kw):
    d = dict(status='CONFIRMED', basis=basis); d.update(kw); return d


def U(basis, flag=None, note=None, **kw):
    d = dict(status='UNCHECKED', basis=basis, flag=flag, note=note); d.update(kw); return d


V = {}

# ---- recomputed and right -------------------------------------------------
V[M + '327'] = C(
    '[recomputed] Machinery\'s Handbook gives the punching force for brass as F = 65.d.t tons '
    'with d and t in inches: 65(2)(0.25) = 32.5 tons. The source prints the same working. The '
    'Answer cell had been left empty and is now set to B, the source\'s own option.',
    ans='B', atext='32.5 tons')

V[M + '757'] = C(
    '[recomputed] A standard dividing head indexes 40 turns of the crank per turn of the work, so '
    'one hole in a 27-hole circle is (1/27)(360/40) = 0.333 deg and three holes are 1.0 deg. Key D '
    'is exact.')

V[M + '590'] = C(
    '[standard practice] The shop rule for cutting new piston rings for steam pumps is 0.001 in of '
    'gap between piston and cylinder for each inch of piston diameter. Key B, and the source marks '
    'the same.')

# ---- the bank's key disagreed with the source's own key -------------------
V[M + '845'] = C(
    '[re-extracted 2026-08-09 - the bank had the wrong letter] IBONG TIRIRIT (MDSP 6).pdf page 26 '
    'item 491 marks option c, "Universal planer", with the asterisk it uses for the key. The bank '
    'had stored A. Corrected to the source\'s own key. A universal planer is the one that cuts on '
    'both strokes of the table, which is what the stem describes.',
    ans='C', atext='Universal planer')

# ---- recomputed, and the printed answer is out by a factor of ten ---------
V[M + '356'] = U(
    '[recomputed - the printed answer is out by a factor of ten] T = 30P/(pi.N) = '
    '30(150,000)/(pi x 400) = 3,581.4 N-m. Shearing the key across its width, F = 2T/D = '
    '2(3581.4)/0.075 = 95,504 N and L = F/(Ss.b) = 95,504/(20e6 x 0.015) = 0.3183 m = 318.3 mm. '
    'The source prints 31.83 mm and its own working shows the same digits, so the decimal point is '
    'lost in the source, not in the extraction. Kept as printed.',
    flag='KEY WRONG AS PRINTED - see MY NOTES',
    note='The answer should be 318.3 mm, not 31.83. Work it through: torque 3,581 N-m, shear force '
         '2T/D = 95.5 kN, then divide by the allowable stress times the key width. The source has '
         'lost a decimal place, and its own printed working shows the same digits.')

V[M + '987'] = U(
    '[recomputed - the printed answer is out by a factor of ten] The strain is 0.00400 mm over a '
    '100 mm gauge length, so 4.0e-5. With E = 69 GPa for aluminium and A = pi(20)^2/4 = 314.2 mm2, '
    'F = E.strain.A = 69,000(4.0e-5)(314.2) = 867 N. The printed 8,670 N is ten times that. Kept '
    'as printed.',
    flag='KEY WRONG AS PRINTED - see MY NOTES',
    note='The right answer is about 867 N. Strain is 0.004 mm in 100 mm, which is 4 x 10^-5; times '
         '69 GPa gives 2.76 MPa; times the 314 mm2 bolt area gives 867 N. The printed 8,670 N is '
         'ten times too large.')

# ---- the option set belongs to a different question ----------------------
_OPTS = ('[re-extracted 2026-08-09 and the option set is the source\'s own] %s The defect is in '
         'the reviewer, not in the extraction. Kept as printed.')

V[E + '252'] = U(
    _OPTS % ('The stem asks what affects TOOL LIFE most, and all four printed options are gear '
             'manufacturing processes. Tool life is governed by cutting speed above every other '
             'variable - Taylor\'s equation VT^n = C makes speed the dominant term - and no option '
             'says so.'),
    flag='SOURCE DEFECTIVE - see MY NOTES',
    note='All four options are gear processes and the question is about tool life. The real answer '
         'is CUTTING SPEED: Taylor\'s tool-life equation VT^n = C makes speed the dominant term.')

V[E + '900'] = U(
    _OPTS % ('The stem asks what is associated with nickel steel and the options are magnesium, '
             'lead, columbium and tin. Nickel steel is the SAE 2xxx family and its defining '
             'alloying element is nickel; none of the four has any standard association with it.'),
    flag='SOURCE DEFECTIVE - see MY NOTES',
    note='None of the four is associated with nickel steel. Nickel steel is the SAE 2xxx series, '
         'alloyed with nickel for toughness. The question appears to have lost its real option set.')

V[M + '653'] = U(
    _OPTS % ('The stock tapers from 1-1/8 in to 1/2 in over 2 in, so the diameter change is 0.625 '
             'in in 2 in, which is 3.75 in per foot. The four printed options run from 2 in to '
             '2-1/16 in per foot and none of them is 3.75.'),
    flag='SOURCE DEFECTIVE - see MY NOTES',
    note='Taper per foot is 3.75 in: the diameter falls 0.625 in over a 2 in length, and 0.625/2 x '
         '12 = 3.75. No printed option says that.')

V[M + '774'] = U(
    _OPTS % ('The stem asks what is used to CLEAN gauge blocks and every option is about a grinding '
             'wheel - grain size, hardness, wheel speed. The option set belongs to a different '
             'question.'),
    flag='SOURCE DEFECTIVE - see MY NOTES',
    note='The options are all about grinding wheels and the question is about cleaning gauge '
         'blocks. Gauge blocks are cleaned with a solvent and a lint-free wipe before wringing.')

V[M + '787'] = U(
    _OPTS % ('The stem describes belt movement across the face of a pulley within the arc of '
             'contact, and all four options are measuring gauges. The phenomenon described is belt '
             'CREEP.'),
    flag='SOURCE DEFECTIVE - see MY NOTES',
    note='The options are all gauges and the stem describes belt behaviour. Movement of the belt '
         'across the pulley face inside the arc of contact is CREEP, caused by the belt stretching '
         'more on the tight side than the slack.')

for _c, _why, _n in [
    (M + '1022', 'The stem asks for a TIME charged to one cycle and all four options are cutting '
                 'speeds in metres per minute.',
     'The stem asks for a time and the options are all speeds in m/min, so the option set belongs '
     'to another question. Work the tool-life idea instead: 4 hours of cutting, 11 sharpenings, 12 '
     'minutes lost per tool change.'),
    (M + '1098', 'The stem asks for a flywheel WEIGHT and all four options are powers in kilowatts.',
     'The stem asks for a weight and every option is a power in kW, so the option set belongs to '
     'another question.'),
    (M + '1099', 'The stem asks for a flywheel WEIGHT and all four options are powers in kilowatts.',
     'The stem asks for a weight and every option is a power in kW, so the option set belongs to '
     'another question.'),
    (M + '959', 'For the first point, a tension of 4,000 psi with a tension of 2,000 psi gives a '
                'maximum shear of (4000 - 2000)/2 = 1,000 psi. Every printed option is thousands of '
                'psi above that, so no option can be right for the stem as printed.',
     'For two tensions of 4,000 and 2,000 psi the maximum shear stress is (4000 - 2000)/2 = 1,000 '
     'psi. None of the printed options is near it, so the stem has lost something or the options '
     'belong elsewhere.'),
]:
    V[_c] = U(_OPTS % _why, flag='SOURCE DEFECTIVE - see MY NOTES', note=_n)

V[T + '235'] = U(
    '[recomputed - re-extracted 2026-08-09] Roots of 1/3 and 3/2 give (3x - 1)(2x - 3) = '
    '6x^2 - 11x + 3 = 0. The keyed option C, 6x^2 + 7x - 3 = 0, has roots 1/3 and -3/2 - the '
    'second root\'s sign is wrong. The correct equation is not among the four. The source page '
    'prints its option signs so faintly that they are lost in the text layer, so the defect may '
    'be a printing one, but the keyed option as the bank holds it is wrong either way.',
    flag='SOURCE DEFECTIVE - see MY NOTES',
    note='Roots 1/3 and 3/2 give 6x^2 - 11x + 3 = 0. The keyed 6x^2 + 7x - 3 = 0 has roots 1/3 and '
         'MINUS 3/2. Check a quadratic by its sum and product of roots: here they are 11/6 and 1/2.')

V[M + '154'] = U(
    '[settled by definition] The stem describes alternate plates of steel, leather, fabric or '
    'plastic bolted between two flanges. That is the flexible DISC coupling, option A. The keyed C '
    'is the Oldham coupling, which is a sliding cross-slider for parallel misalignment and has no '
    'bolted plate stack. Kept as printed.',
    flag='KEY WRONG AS PRINTED - see MY NOTES',
    note='The right answer is A, the flexible disc coupling - a bolted stack of alternate plates. '
         'An Oldham coupling is a sliding cross-slider and takes parallel offset, not axial float.')

V[M + '991'] = U(
    '[settled by definition] Final cross-sectional area divided by original area is the basis of '
    'REDUCTION OF AREA, not percentage elongation - elongation is measured on gauge LENGTH. The '
    'keyed C is wrong on the definition, and reduction of area is not among the four options. '
    'Kept as printed.',
    flag='KEY WRONG AS PRINTED - see MY NOTES',
    note='Area ratios give REDUCTION OF AREA. Percentage elongation is measured on the gauge '
         'length, not the cross-section. The right term is not among the printed options.')
