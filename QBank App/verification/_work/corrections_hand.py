# -*- coding: utf-8 -*-
"""Hand-written Corrections for the 39 flagged cards whose auto-draft only diagnosed.

A correction has to say what the answer IS. "All four options are gear processes" describes
the defect; "Cutting speed" answers the question. Everything below was written from the card's
own verification note, not from fresh reasoning.

Where nothing can be corrected - the stem is destroyed, or two sources genuinely disagree and
neither could be settled - the correction says so plainly rather than inventing a value.
"""

V = {
'MD|MD Elements & MCQ|37':
    "Decrease the danger of skidding. Tread grooves channel water out of the contact patch; "
    "cushioning is done by the carcass and the air. Card 3359 keys it that way.",
'MD|MD Elements & MCQ|225':
    "Not correctable - the option text itself is destroyed ('Cutting from the of work piece'). "
    "Undercutting is machining a recess below the adjoining surface, usually to give a tool or a "
    "mating part clearance.",
'MD|MD Elements & MCQ|252':
    "Cutting speed. Taylor's tool-life equation VT^n = C makes speed the dominant term, well "
    "above feed and depth of cut. It is not among the printed options.",
'MD|MD Elements & MCQ|310':
    "Not correctable as printed - two options describe one safe edge and two safe edges, and a "
    "pillar file cannot have both. A pillar file is narrow, parallel and single-cut with one safe "
    "edge.",
'MD|MD Elements & MCQ|693':
    "Option C, 500 A/cm2, is the only printed figure inside the real band. Electrochemical "
    "machining runs at 10-500 A/cm2 and 5-30 V; the keyed 800 sits above the whole published "
    "range, which a 'normal' requirement cannot do.",
'MD|MD Elements & MCQ|900':
    "Nickel. Nickel steel is the SAE 2xxx series and nickel is its defining alloying element. "
    "None of the four printed options names it.",
'MD|MDSL Problems|32':
    "Not settled. T1 = 171.1 kN and T2 = 54.1 kN follow from the printed data, but no lever-arm "
    "combination of the given 28, 152 and 230 mm reproduces the keyed 78.05 kN.",
'MD|MDSP IBONG|564':
    "7/16 in across flats for a standard 1/4-20 hex nut, or 1/2 in in the heavy series - the old "
    "shop rule W = 1.5d + 1/8 also gives 1/2 in. Neither figure is among the printed options.",
'MD|MDSP IBONG|860':
    "2,356 lb per bolt. The head load is 300 psi on a 10 in bore, which is 23,562 lb, shared by "
    "ten studs. The printed 1,571 lb is that total divided by fifteen.",
'MD|MDSP IBONG|959':
    "1,000 psi at the first point, from (4,000 - 2,000)/2. No printed option is near it, so the "
    "stem has lost data or the option set belongs to another question.",
'MD|MDSP IBONG|1022':
    "Not answerable from the printed options, which are all cutting speeds in m/min while the stem "
    "asks for a time. The idea being tested: 4 hours of cutting, 11 sharpenings, 12 minutes lost "
    "per tool change.",
'MD|MDSP IBONG|1098':
    "Not answerable from the printed options, which are all powers in kW while the stem asks for a "
    "flywheel weight.",
'MD|MDSP IBONG|1099':
    "Not answerable from the printed options, which are all powers in kW while the stem asks for a "
    "flywheel weight.",
'MD|MDSP IBONG|1213':
    "71 lb per inch of width, following the fact-verified card 74 - Faires' tabulated initial "
    "tension for leather belting. This card keys 75, and the non-round 71 among round distractors "
    "is the tell that it came from a table.",
'MD|MDSP IBONG|1324':
    "71 lb per inch of width, following the fact-verified card 74. This card and card 1213 both "
    "key 75; the non-round figure is the one that came from Faires' table.",
'MD|MDSP IBONG|1433':
    "0.025 in. A standard inch micrometer has a 40-thread-per-inch spindle, so one turn advances "
    "it exactly 1/40 in. The keyed .0205 is a digit transposition of that, and the true value "
    "appears in none of the four options.",
'PIPE|PIPE Bank 1-2399|106':
    "Not settled. Modern determinations put mercury's critical pressure near 167-172 MPa; older "
    "texts quote about 108 MPa. The printed figure follows the older convention and could not be "
    "corroborated either way.",
'PIPE|PIPE Bank 1-2399|130':
    "Quadruple flow (TC4F), if the two low-pressure casings are double-flow - which is the usual "
    "arrangement. The printed 'triple flow' describes a TC3F, which carries only one double-flow "
    "LP casing. The stem does not say which, so it cannot be read with certainty.",
'PIPE|PIPE Bank 1-2399|770':
    "Not settled. Cards 33 and 783 both put the gas-turbine pressure ratio at 11-16, which is "
    "modern practice; this card prints 5-8, which older and small industrial machines did run at. "
    "Both are true of different vintages.",
'PIPE|PIPE Bank 1-2399|793':
    "Not settled. This card puts turbine inlet at 650-1000 degC and card 787 puts it at 1200-1290 "
    "degC. Both cannot describe the same station; modern machines run at the higher figure.",
'PIPE|PIPE Bank 1-2399|903':
    "30 F is the best of the four. The real geothermal gradient is 25-30 degC per km, which is "
    "45-54 F per km; none of the printed options reaches it, and two of them are identical.",
'PIPE|PIPE Bank 1-2399|995':
    "Cut-in plus differential equals CUT-OUT. The printed third term repeats 'cut-in', which would "
    "require a zero differential.",
'PIPE|PIPE Bank 1-2399|1220':
    "Adsorbent substance - which the source prints twice, as both A and B, so the item has no "
    "single answer. High surface area per unit weight with an intricate pore structure is the "
    "definition of an adsorbent.",
'PIPE|PIPE Bank 1-2399|1611':
    "Not settled. Two sources in this bank split one-one: listahan prints hot-gas defrost, Elements "
    "prints pumping air out. Both are plausible uses of a discharge-to-evaporator crossover and no "
    "independent authority could be found.",
'PIPE|PIPE Bank 1-2399|2190':
    "3,000 rpm for a two-pole 50 Hz set, or 3,600 rpm at 60 Hz - which is what large steam "
    "turbo-alternators use, and what card 831 keys. 1,500 rpm is the four-pole speed.",
'PIPE|PIPE Bank 1-2399|2557':
    "Lower the efficiency. Intercooling and reheat both raise the net work but they also raise the "
    "heat added, and without regeneration the efficiency falls. Cards 2556, 802 and 803 agree.",
'PIPE|PIPE Bank 1-2399|2682':
    "343 m/s at 20 degC, or 340 m/s at 15 degC. The source spreadsheet has option D's text bled "
    "into option C, so the right value cannot be selected cleanly, and the book's key of 336 m/s "
    "corresponds to about 5 degC.",
'PIPE|PIPE Bank 1-2399|2704':
    "Not readable - two options are truncated at the identical point ('Strainers cannot be fitted "
    "to float traps which have a') so the keyed claim cannot even be seen. Needs the source.",
'PIPE|PIPE Bank 1-2399|2755':
    "Not selectable - two options read 200 ppm and two read 300 ppm, differing only in wording. "
    "The full option text has to come from the source.",
'PIPE|PIPE Bank 1-2399|3189':
    "Thermal conductivities of GASES. Sutherland's relation describes the temperature dependence "
    "of gas viscosity and conductivity; card 1594 asks the same question and keys it that way. "
    "That option is not among this card's four.",
'PIPE|PIPE Bank 1-2399|3312':
    "Not settled. This source prints no key; the twin listahan 1037 prints 24 hours. An earlier "
    "pass guessed 8 hours with nothing behind it, and no independent authority could be found.",
'PIPE|PIPE Bank 1-2399|3373':
    "5,000 to 25,000 volts. A spark plug has to ionise its gap. The printed 112, 124, 220 and 440 V "
    "are mains and appliance voltages, two orders of magnitude too small.",
'PIPE|IBONG PIPE|812':
    "48.3 TR. 28,300 kWh over a 720 h month is 39.31 kW; times 0.90 for the motor and 0.80 for the "
    "20 per cent lost to compressor cooling gives 28.30 kW to the refrigerant, and six times that "
    "is 169.8 kW. The printed 49.15 is the nearest option but is not reproduced.",
'PIPE|IBONG PIPE|953':
    "Not answerable - the source prints one statement under a 'which is incorrect' stem. The "
    "statement it does print is the CORRECT description of an ammonia shell-and-tube condenser: "
    "water inside the tubes, refrigerant condensing in the shell.",
'PIPE|IBONG PIPE|1070':
    "Not correctable - the stem is the fragment 'is that rely on natural draft are' and its subject "
    "is gone from the source itself.",
'PIPE|IBONG PIPE|1177':
    "Psychrometer. Two thermometers, one dry-bulb and one wet-bulb, make a psychrometer; the source "
    "answers 'Barometer', which measures pressure. Card 1151 in this sheet gets it right.",
'PIPE|Bluebook|80':
    "Not settled. T2 = 2450(14.7/63)^(0.45/1.45) = 1,560 R and the polytropic steady-flow work "
    "comes to about 29,500 Btu/s. The keyed 52,343.16 follows from no standard form tried.",
'PIPE|ALCO Problem Sets|274':
    "About 822 W over the 4 m of pipe. Per metre the resistances are 8.8e-5 inside film, 1.49e-4 "
    "pipe wall, 0.9014 insulation and 0.0717 outside film, totalling 0.9734 m-K/W across a 200 K "
    "difference.",
'PIPE|Ref Prob|125':
    "0.0135 m3/s. From the printed data m = 40/(352.755 - 202.78) = 0.2667 kg/s and V = "
    "0.2667(0.05047). The printed 0.172 m3/s is more than ten times that, and no printed option is "
    "correct.",
}
