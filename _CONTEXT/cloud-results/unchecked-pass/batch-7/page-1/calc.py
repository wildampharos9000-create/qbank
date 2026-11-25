# calc.py for batch-7 page-1 (few numeric checks; the page is mostly theory)

# MD|MDSP IBONG|643  cross-feed dial: tool moves x radially, diameter drops 2x
dial = 0.010
print("IBONG|643 dial-in-tool-movement reading: diameter removed =", 2 * dial, "in -> option B (.020);",
      "direct-diameter dial reading:", dial, "in -> option A (.010)")

# MESL|AERC Problem Sets|775  steel pattern shrink allowance, inch per foot
opts = {"A": (1/8, 1/8), "B": (3/16, 3/16), "C": (3/32, 1/8), "D": (5/32, 7/32)}
for k, (lo, hi) in opts.items():
    print("AERC|775 option", k, "%.4f to %.4f in/ft" % (lo, hi), "contains 3/16: ", lo <= 3/16 <= hi,
          "contains 1/4:", lo <= 1/4 <= hi)
print("AERC|775 midpoint of D = %.4f in/ft (3/16 = %.4f)" % ((5/32 + 7/32) / 2, 3/16))

# MD|MD Elements & MCQ|693  ECM current density, Wikipedia 0.1 to 5 A/mm2 -> A/cm2
lo, hi = 0.1 * 100, 5 * 100
print("ECM|693 Wikipedia band %.0f to %.0f A/cm2; options 100/200/500/800 inside band:" % (lo, hi),
      [x for x in (100, 200, 500, 800) if lo <= x <= hi])
