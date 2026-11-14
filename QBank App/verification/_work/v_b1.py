# -*- coding: utf-8 -*-
"""Bucket B1 - 45 cards whose option cells were empty. Re-extracted 9 August 2026.

The headline finding: for 25 of the 45 the diagnosis was wrong. IBONG TIRIRIT (PIPE 8).pdf
is a DIRECT-ANSWER reviewer - it prints a statement and the term that answers it, with no
lettered options anywhere in the document. Those option cells are empty because there is
nothing to put in them, not because anything was lost. What WAS lost is a degree symbol here
and a page-break continuation there, and those are restored below, verbatim.

Each entry is (Status, Basis, Flag, MY NOTES, Question, A, B, C, D, Answer, Answer text).
A field set to None is left untouched.
"""

P = 'PIPE|IBONG PIPE|'
M = 'MD|MDSP IBONG|'
RX = ('[re-extracted from the source 2026-08-09, column-aware] IBONG TIRIRIT (PIPE 8).pdf is a '
      'direct-answer reviewer with no lettered options in the whole document, so the empty option '
      'cells are correct and not a loss. ')


def E(status, basis, flag=None, note=None, q=None, a=None, b=None, c=None, d=None,
      ans=None, atext=None):
    return dict(status=status, basis=basis, flag=flag, note=note, q=q,
                A=a, B=b, C=c, D=d, ans=ans, atext=atext)


V = {}

# ---------------------------------------------------------------- PIPE 8, answer confirmed
V[P + '975'] = E(
    'CONFIRMED',
    RX + '[settled by definition] The source prints the answer as "-40⁰"; the bank had stored '
    '"-400" with the next item run into it. -40 is the one temperature where the two scales read '
    'alike: -40(1.8) + 32 = -40. Restored verbatim.',
    q='At what temperature do the Fahrenheit and Celsius scales have the same value',
    atext='-40⁰')

V[P + '993'] = E(
    'CONFIRMED',
    RX + '[re-extracted] The source prints "3⁰C to 11⁰C"; the degree symbols were lost in '
    'the first extraction, turning it into the impossible "30C to 110C". A 3-11 C° mean '
    'difference is the ordinary design range for a water cooler or chiller. Restored verbatim.',
    atext='3⁰C to 11⁰C')

V[P + '994'] = E(
    'CONFIRMED',
    RX + '[re-extracted] The source prints "Above -2⁰C"; the degree symbol was lost, leaving '
    '"Above -20C". Chilled-water plants hold the refrigerant above about -2 C to keep the water in '
    'the tubes from freezing. Restored verbatim, and it now agrees with card 2514.',
    atext='Above -2⁰C')

V[P + '1128'] = E(
    'CONFIRMED',
    RX + '[re-extracted across a page break] The item runs over the foot of page 9, so the first '
    'extraction kept only the opening and stored the continuation in the answer cell. The whole '
    'stem and the answer "Rotary Drier" are restored verbatim. A rotary drier is exactly that: a '
    'tilted rotating cylinder with lifting flights, used for copra.',
    q='The most commonly used dryer that consists of a rotating cylinder inside each the material '
      'so while so while getting in contact with hot gasses, the cylinder is tilted at the right '
      'angle and fitted with lifting flights. This drier is used for copra, sand or wood chips',
    atext='Rotary Drier')

V[P + '1238'] = E(
    'CONFIRMED',
    RX + '[re-extracted across a page break] The item runs over the foot of page 14. Whole stem and '
    'the answer "Boiling Water Reactor" restored verbatim. Boiling water directly in the reactor '
    'vessel and piping that steam straight to the turbine is the defining feature of the BWR.',
    q='In this type of reactor the water is heated by the nuclear fuel and boils to steam directly '
      'into the reactor vessel it is then pipe directly to the turbine, the turbine spins driving '
      'the electrical generator producing electricity',
    atext='Boiling Water Reactor')

V[P + '1283'] = E(
    'CONFIRMED',
    RX + '[re-extracted across a page break] The item runs over the foot of page 16. Whole stem and '
    'the answer "Dynamometer" restored verbatim. A dynamometer measures brake power from force and '
    'the distance it moves, independently of the indicator diagram.',
    q='It is an instrument for determining brake power usually by independent measurement of force, '
      'time and distance through which the force is moved.',
    atext='Dynamometer')

# ---------------------------------------------------------------- PIPE 8, source term is wrong
V[P + '1040'] = E(
    'UNCHECKED',
    RX + '[re-extracted - the source term is wrong] The source really does print "Drift". Bleeding '
    'water off a cooling tower to hold the dissolved solids down is BLOWDOWN (bleed-off). Drift is '
    'the droplet carryover in the air stream, which is what the stem calls windage. Kept as printed '
    'with the correction in the note.',
    flag='KEY WRONG AS PRINTED - see MY NOTES',
    note='The source answers "Drift", which is wrong. Bleeding water off to control dissolved solids '
         'is BLOWDOWN, or bleed-off. Drift is the droplet carryover in the air leaving the tower.',
    atext='Drift')

V[P + '1091'] = E(
    'UNCHECKED',
    RX + '[re-extracted - the source line is garbled] The source prints "Thermal Conduction '
    'Radiation", two terms run together. The definition given - electromagnetic, needs no medium, '
    'works in vacuum - is THERMAL RADIATION alone. Kept as printed with the correction in the note.',
    flag='KEY WRONG AS PRINTED - see MY NOTES',
    note='The source line runs two terms together. The mode described - electromagnetic, works in a '
         'vacuum, needs no medium - is THERMAL RADIATION. Conduction needs matter in contact.',
    atext='Thermal Conduction Radiation')

V[P + '1092'] = E(
    'UNCHECKED',
    RX + '[re-extracted - the source term is wrong] The source prints "Air Conditioned room". A '
    'localised envelope area with a markedly higher heat-transfer rate than the enclosure around it '
    'is a THERMAL BRIDGE. Kept as printed with the correction in the note.',
    flag='KEY WRONG AS PRINTED - see MY NOTES',
    note='The source answers "Air Conditioned room", which is not a heat-transfer term at all. A '
         'patch of envelope that conducts far better than the wall around it is a THERMAL BRIDGE.',
    atext='Air Conditioned room')

V[P + '1094'] = E(
    'UNCHECKED',
    RX + '[re-extracted - the source term is wrong] The source prints "Radiation". Turning radiant '
    'energy into thermal energy stored in the molecules is ABSORPTION; radiation is the transport, '
    'not the conversion. The neighbouring item in the same source gives REFLECTION for the '
    'complementary process, which shows the set is about absorb/reflect/transmit. Kept as printed.',
    flag='KEY WRONG AS PRINTED - see MY NOTES',
    note='The source answers "Radiation". The conversion of radiant energy into stored thermal '
         'energy is ABSORPTION. The item just after it in the same source defines REFLECTION, which '
         'is the giveaway that this trio is absorb / reflect / transmit.',
    atext='Radiation')

for _cid in (P + '1111', P + '1174'):
    V[_cid] = E(
        'UNCHECKED',
        RX + '[re-extracted - the source term is wrong] The source prints "Humidity Ratio". The '
        'ratio of the actual vapour partial pressure to the saturation pressure at the mixture '
        'temperature is RELATIVE HUMIDITY. The humidity ratio is a mass ratio, kg of vapour per kg '
        'of dry air, and has nothing to do with a pressure ratio. Kept as printed.',
        flag='KEY WRONG AS PRINTED - see MY NOTES',
        note='The source answers "Humidity Ratio", which is wrong. A ratio of vapour pressure to '
             'saturation pressure at the same temperature is RELATIVE HUMIDITY. The humidity ratio '
             'is kg of vapour per kg of dry air - a mass ratio, not a pressure ratio.',
        atext='Humidity Ratio')

V[P + '1117'] = E(
    'UNCHECKED',
    RX + '[re-extracted - the source term is wrong] The answer sits on its own line on page 8 and '
    'reads "Hydrometer". A hydrometer floats in a LIQUID and reads its specific gravity. The '
    'instrument for studying the properties of air is the PSYCHROMETER. Kept as printed.',
    flag='KEY WRONG AS PRINTED - see MY NOTES',
    note='The source answers "Hydrometer", which measures the specific gravity of a liquid. The air '
         'instrument is the PSYCHROMETER - two thermometers, one wet and one dry. Do not confuse '
         'hydrometer, hygrometer and psychrometer; the bank tests all three.',
    atext='Hydrometer')

V[P + '1153'] = E(
    'UNCHECKED',
    RX + '[re-extracted - the source line is garbled] The source prints "Partial Pressure Actual '
    'Dew Point", which is three fragments run together rather than a term. The quantity described - '
    'the vapour present against the vapour the air could hold saturated at the dry bulb - is '
    'RELATIVE HUMIDITY. Kept as printed.',
    flag='KEY WRONG AS PRINTED - see MY NOTES',
    note='The source line is a run-together fragment. What the stem describes is RELATIVE HUMIDITY: '
         'the vapour actually present divided by the vapour the air would hold saturated at the same '
         'dry-bulb temperature.',
    atext='Partial Pressure Actual Dew Point')

V[P + '1177'] = E(
    'UNCHECKED',
    RX + '[re-extracted - the source term is wrong] The source prints "Barometer". A two-thermometer '
    'wet-and-dry-bulb instrument is a PSYCHROMETER; a barometer measures atmospheric pressure. Card '
    '1151 in this same sheet gives the sling version correctly. Kept as printed.',
    flag='KEY WRONG AS PRINTED - see MY NOTES',
    note='The source answers "Barometer", which measures pressure. Two thermometers, one dry-bulb '
         'and one wet-bulb, make a PSYCHROMETER. Card 1151 in this sheet gets it right.',
    atext='Barometer')

V[P + '1305'] = E(
    'UNCHECKED',
    RX + '[re-extracted - the source term is wrong] The source prints "Capacity Factor". Peak (or '
    'maximum) demand divided by connected load is the DEMAND FACTOR. The capacity factor is average '
    'load divided by rated capacity, which is a different pair of quantities entirely. Kept as '
    'printed.',
    flag='KEY WRONG AS PRINTED - see MY NOTES',
    note='The source answers "Capacity Factor", which is wrong. Peak demand over connected load is '
         'the DEMAND FACTOR. Capacity factor is average load over rated capacity.',
    atext='Capacity Factor')

V[P + '1372'] = E(
    'UNCHECKED',
    RX + '[re-extracted - the printed figure is wrong] The source really does print "77/7 kg CO2". '
    'From CO + 1/2 O2 -> CO2, one kg of CO needs 16/28 = 4/7 kg of oxygen, which the stem prints '
    'correctly, and yields 44/28 = 11/7 kg of CO2. 77/7 = 11 kg of product from 1 kg of fuel plus '
    '4/7 kg of oxygen, which breaks conservation of mass. Kept as printed.',
    flag='KEY WRONG AS PRINTED - see MY NOTES',
    note='The source prints 77/7 kg. The right answer is 11/7 kg of CO2, from 44/28. Check it '
         'against mass: 1 kg of CO plus 4/7 kg of oxygen is 11/7 kg in total, and all of it leaves '
         'as CO2. 77/7 would be 11 kg out of 1.57 kg in.',
    atext='77/7 kg CO2')

V[P + '1374'] = E(
    'UNCHECKED',
    RX + '[re-extracted - the first coefficient is inverted] The source prints "11/3 CO2 + 3/7 CO". '
    'Carbon is 12/44 = 3/11 of carbon dioxide and 12/28 = 3/7 of carbon monoxide, so the relation is '
    'C = (3/11)CO2 + (3/7)CO. The second coefficient is right and the first is upside down, which is '
    'how you can tell it is a transcription slip rather than a different convention. Kept as '
    'printed.',
    flag='KEY WRONG AS PRINTED - see MY NOTES',
    note='The first coefficient is upside down. Carbon is 3/11 of CO2 by mass and 3/7 of CO, so the '
         'relation reads C = (3/11)CO2 + (3/7)CO. Note the source got the second one right, which is '
         'the tell.',
    atext='11/3 CO2 + 3/7 CO')

# ---------------------------------------------------------------- PIPE 8, source item defective
V[P + '953'] = E(
    'UNCHECKED',
    RX + '[re-extracted - the source item is incomplete] The source prints the stem "Which statement '
    'is incorrect..." followed by a single statement and no others, so there is no set to pick the '
    'odd one out of. The statement it does print - water through the tubes, ammonia condensing in '
    'the shell - is the standard and correct arrangement, so it cannot be the incorrect one. Kept as '
    'printed.',
    flag='SOURCE DEFECTIVE - see MY NOTES',
    note='The source prints only one statement under a "which is incorrect" stem, so the question '
         'cannot be answered as set. What it prints is in fact the correct description of an ammonia '
         'shell-and-tube condenser: water inside the tubes, refrigerant condensing in the shell.',
    atext='Water flowing through passes inside tubes and the refrigerant condensing in the shell')

V[P + '1012'] = E(
    'UNCHECKED',
    RX + '[re-extracted - the source item is garbled] The source prints the stem and the single word '
    '"Sensor". Turbine blades at a control stand are adjusted by a SERVOMOTOR working through the '
    'governor; a sensor measures, it does not move anything. The stem is also missing whatever it '
    'was that the blades belong to. Kept as printed.',
    flag='SOURCE DEFECTIVE - see MY NOTES',
    note='The source answers "Sensor". A sensor measures; it cannot adjust a blade. Blade pitch at a '
         'control stand is moved by a SERVOMOTOR under the governor. The stem is damaged too.',
    atext='Sensor')

V[P + '1154'] = E(
    'UNCHECKED',
    RX + '[re-extracted - the source item is incomplete] The stem says "all of the following are '
    'true except" and the source then prints exactly one statement. That statement - that the wet '
    'bulb lies numerically between the dew point and the dry bulb for unsaturated air - is TRUE, so '
    'it cannot be the exception. The rest of the set was never printed. Kept as printed.',
    flag='SOURCE DEFECTIVE - see MY NOTES',
    note='The source gives one statement under an "all except" stem, and that statement is true: for '
         'unsaturated air the wet bulb does sit between the dew point and the dry bulb. The other '
         'statements, one of which was the real answer, are missing from the source.',
    atext='WB temperature lies numerically between dew point and dry bulb temperature for '
          'unsaturated system')

V[P + '1198'] = E(
    'UNCHECKED',
    RX + '[re-extracted - the source item is incomplete] "Which term does not belong to the group" '
    'is printed with no group. The source gives only the answer, "Diaphragm pump". Nothing can be '
    'checked without the list. Kept as printed.',
    flag='SOURCE DEFECTIVE - see MY NOTES',
    note='The source prints no group of terms, only the stem and the answer. A diaphragm pump is a '
         'positive-displacement reciprocating machine, so it would be the odd one out of a list of '
         'rotodynamic pumps - but the list is not there to check.',
    atext='Diaphragm pump')

V[P + '1361'] = E(
    'UNCHECKED',
    RX + '[re-extracted - the source item is incomplete] The source prints the stem and the bare '
    'string "None of these" with no options above it, so there is nothing for "none of these" to '
    'exclude. Kept as printed.',
    flag='SOURCE DEFECTIVE - see MY NOTES',
    note='The answer is the bare phrase "None of these" with no options printed above it, so there '
         'is nothing to exclude. Unanswerable as the source has it.',
    atext='None of these')

V[P + '1386'] = E(
    'UNCHECKED',
    RX + '[re-extracted - the source term is wrong and the option set is missing] The source prints '
    'the stem and the single word "Ammonia" with no options. Ammonia\'s critical temperature is 132 '
    'degC. R-11 reaches 198 degC and R-113 214 degC, so ammonia is not the highest of the common '
    'refrigerants. Kept as printed.',
    flag='KEY WRONG AS PRINTED - see MY NOTES',
    note='The source answers "Ammonia", whose critical temperature is 132 C. R-11 reaches 198 C and '
         'R-113 214 C, so ammonia is not the highest. No options were printed to choose from.',
    atext='Ammonia')

V[P + '1337'] = E(
    'CONFIRMED',
    RX + '[re-extracted - this one IS a multiple choice] Page 18 prints four options under this '
    'stem: Isentropic process / Adiabatic process / Throttling process / All of the above. They were '
    'all pulled into the answer cell in the first extraction and are now restored to the option '
    'cells verbatim. All three named processes are adiabatic - isentropic is reversible adiabatic '
    'and throttling is adiabatic and irreversible - so the answer is D, all of the above. ADIABATIC '
    'is the general name and the other two are special cases of it.',
    q='A thermodynamic process with no heat transfer',
    a='Isentropic process', b='Adiabatic process', c='Throttling process', d='All of the above',
    ans='D', atext='All of the above')

# ---------------------------------------------------------------- the other sources
V[M + '657'] = E(
    'UNCHECKED',
    '[re-extracted from the source 2026-08-09, column-aware] IBONG TIRIRIT (MDSP 5).pdf page 6 '
    'prints this item with options "A." "B." "C. Grit" "D." - three of the four option lines are '
    'blank IN THE SOURCE ITSELF and the key is C. Nothing was lost in extraction. The answer is '
    'right: the size of abrasive grain from crushing is the GRIT size. Kept as printed.',
    flag='SOURCE DEFECTIVE - see MY NOTES',
    note='Three of the four options are blank in the source itself, not through an extraction error. '
         'The answer is sound: the size of an abrasive grain produced by crushing is its GRIT size.',
    ans='C', atext='Grit')

V[M + '769'] = E(
    'UNCHECKED',
    '[re-extracted from the source 2026-08-09] IBONG TIRIRIT (MDSP 6).pdf page 10 item 187 prints '
    'option b as a bare "b." with no text, and marks d, "all of the above", as the answer. The blank '
    'is the source\'s. With one option missing, "all of the above" cannot be read. The two options '
    'that did print are both true of grinding fluid. Kept as printed.',
    flag='SOURCE DEFECTIVE - see MY NOTES',
    note='Option b is blank in the source itself, so the keyed "all of the above" cannot be checked. '
         'Grinding fluid does reduce friction at the wheel face and does prevent wheel loading; both '
         'printed options are true.',
    a='reduce the friction between the wheel face and the job', b=None,
    c='prevent loading of wheel', d='all of the above', ans='D', atext='all of the above')
