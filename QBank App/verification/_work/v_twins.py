# -*- coding: utf-8 -*-
"""The twin disagreements, settled card by card - 9 August 2026.

The audit reported 25 CONFIRMED cards in DUP_CONFLICT. Reading them by hand, those 25 are
14 distinct questions, and most are not disagreements at all - the two copies carry
different option SETS, so the same answer wears a different letter. Only the cards below
are real, and each one is settled here.

The audit's own check is fixed separately, so it stops reporting the false ones.
"""

M = 'MD|MDSP IBONG|'
B = 'PIPE|PIPE Bank 1-2399|'
P = 'PIPE|IBONG PIPE|'


def E(status, flag, corr, note, basis):
    return dict(status=status, flag=flag, corr=corr, note=note, basis=basis)


V = {}

# ---- real: the key does not follow from the stem's own data -------------------
_BRASS = (
    "[recomputed - the twin is right and this key is not] N = 1000(36)/(pi x 50) = 229.2 rpm "
    "and the feed is 0.4 mm/rev, so t = L/(f.N) = 100/(0.4 x 229.2) = 1.091 min = 65.4 s. "
    "Card 917 prints the identical stem with the identical data and keys 65 s, which this "
    "reproduces exactly. The 1.2 min keyed here would need a feed of 0.364 mm/rev or 208 rpm, "
    "and the stem gives neither. Kept as printed. NOTE this card had been CONFIRMED on a "
    "'shop-practice consensus' basis, which is not evidence when the arithmetic is available "
    "and its own twin disagrees - demoted to UNCHECKED.")
_BRASS_NOTE = (
    "The answer is 1.09 minutes, about 65 seconds. Speed gives 229 rpm, and at 0.4 mm/rev over "
    "100 mm that is 100/(0.4 x 229.2). Card 917 asks this same question with the same numbers "
    "and keys 65 s. The 1.2 min printed here needs a feed the stem never gives.")
for _c in (M + '1021', M + '1279'):
    V[_c] = E('UNCHECKED', 'KEY WRONG AS PRINTED - see MY NOTES',
              "1.09 min (about 65 s), from t = L/(f.N) with N = 229.2 rpm and f = 0.4 mm/rev. "
              "Card 917 keys the same problem at 65 s.",
              _BRASS_NOTE, _BRASS)

# ---- real: the option set cannot express the right answer ---------------------
V[M + '684'] = E(
    'UNCHECKED', 'SOURCE DEFECTIVE - see MY NOTES',
    "A torque wrench. It measures the torque applied to a bolt, which is what sets the tension "
    "in it - there is no such tool as a 'torque range'.",
    "The tool is the TORQUE WRENCH. This copy's options are hammer, plier, screwdriver and "
    "'torque range', none of which is a tool for the job; card 762 asks the same question with "
    "a clean option set and keys the torque wrench.",
    "[settled by definition - the option set is degraded] Bolt tension is set by the torque "
    "applied, and the tool is the torque wrench. This card's options are hammer / plier / "
    "screwdriver / 'torque range'; the last is not a tool and is plainly a mangling of 'torque "
    "wrench'. Card 762 in MD Elements prints the same stem with Tensile range / Torque wrench / "
    "Hooke's gauge / Spring balance and keys the wrench. Kept as printed.")

V[B + '2360'] = E(
    'UNCHECKED', 'SOURCE DEFECTIVE - see MY NOTES',
    "Energy equations. Both laws are statements about energy - the first about its conservation, "
    "the second about the direction in which it can move. That option is not printed here.",
    "The first and second laws are ENERGY equations. The keyed 'boiling temperature' is not even "
    "a category of equation. Card 550 asks the identical question with a clean option set - "
    "energy / momentum / state / continuity - and keys energy.",
    "[settled by definition - the option set is corrupted] The first law is conservation of "
    "energy and the second constrains the direction of energy transfer; both are energy "
    "equations. Elements.xlsx row 413 prints 'Boiling temperature' as its option C and keys it, "
    "which is not a class of equation at all. Card 550 in this sheet carries the clean option "
    "set and keys 'Energy equations'. Kept as printed.")

V[P + '365'] = E(
    'UNCHECKED', 'SOURCE DEFECTIVE - see MY NOTES',
    "36.2 kg/hr. At 30 degAPI the density is 141.5/161.5 = 0.876, so 1 m3 is about 876 kg, and "
    "over 24 hours that is 36.5 kg/hr. The four printed options are densities, not rates.",
    "The stem asks for a fuel RATE in kg/hr and all four options are densities in kg/m3, so the "
    "option set belongs to the sub-question about density. Density at 30 degAPI is 876 kg/m3; "
    "the rate is 876/24 = 36.5 kg/hr. Card 366 asks for the rate with the right options and "
    "keys 36.21.",
    "[recomputed - the option set answers a different question] SG = 141.5/(131.5 + 30) = 0.8762, "
    "so 1 m3 weighs 876.2 kg and the 24-hour rate is 36.5 kg/hr - card 366 keys 36.21, which is "
    "the same figure with the 27 degC correction applied. This card's options are all densities "
    "in kg/m3, so the printed key of 970 answers neither question: it is not the density either. "
    "Kept as printed.")

# ---- not wrong, but the reader should know what the twin says ----------------
V[B + '2789'] = E(
    'CONFIRMED', 'DUPLICATE OPTION IN SOURCE - see MY NOTES',
    "Acidity is right for this option set. The fuller answer, which the twin card 767 can print "
    "and this one cannot, is CORROSION: CO2 dissolves in condensate to form carbonic acid, and "
    "the acid attacks the metal.",
    "Options B and C are both 'the formation of sludge' in the source, so the set is short by "
    "one. Card 767 in the IBONG sheet prints CORROSION in that slot and keys it. The chain is "
    "CO2 -> carbonic acid -> acidic condensate -> corrosion, so both keys are right about "
    "different links; this card can only reach the acid.",
    "[settled by theory - and reconciled with its twin] CO2 carried over with steam dissolves in "
    "the condensate as carbonic acid, which lowers the pH and corrodes the return lines. This "
    "card's options duplicate 'the formation of sludge' at B and C, leaving acidity as the only "
    "correct choice available; card 767 has CORROSION in the C slot and keys that. The two are "
    "not in conflict - they name consecutive links in the same chain, and each is the best "
    "answer its own option set allows.")

V[B + '3178'] = E(
    'CONFIRMED', 'CHECK THE OPTION SET - see MY NOTES',
    "Kirchhoff's law is the only radiation law on offer here, so it is the right pick. The law "
    "that actually DESCRIBES radiation heat transfer is Stefan-Boltzmann, q = sigma.A.T^4, which "
    "this copy does not print.",
    "Watch this one. Card 1510 asks the same question with Stefan-Boltzmann among its options "
    "and keys it - that is the law that gives the radiated flux. Kirchhoff's law (emissivity "
    "equals absorptivity at equilibrium) is a radiation law too, and it is the only one this "
    "copy offers, so the key stands for this option set.",
    "[settled by theory - reconciled with its twin] Radiation heat transfer is described by the "
    "Stefan-Boltzmann law, q = sigma.A.T^4, which card 1510 prints and keys. This copy's options "
    "are Newton's law / LMTD / Fourier's law / Kirchhoff's law - Stefan-Boltzmann is absent, and "
    "Kirchhoff's law is the only radiation statement among the four, so the printed key is the "
    "best available answer rather than an error. Not a conflict with 1510.")
