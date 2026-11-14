# Q-BANK repair pass - 2026-07-28

Backup taken before any write: `QBank App/backups/master-pre-repair-20260728-175052/`
All edits applied to `MASTER Question Bank.xlsx` (the source of truth); the three original
workbooks stay frozen. App data rebuilt, android assets synced, all tests green.

## Status, before and after

| Status | Before | After |
|---|---|---|
| verified | 4,691 | 4,942 |
| needs review | 3,362 | 3,180 |
| uncertain | 414 | 403 |
| **corrupted** | **54** | **0** |
| dupe | 42 | 38 |

Rows with no answer of any kind: **10** (was 76).

---

## 1. The 54 corrupted cards - all cleared

Card **#263 (MDSP IBONG)** was the one you spotted. Its stem in the bank was the fragment
`m s`. The real item is on page 3 of `IBONG TIRIRIT (MDSP 3).pdf`:

> A disc clutch is made of a material with coefficient of friction of 0.4. The shaft speed is
> 1200 rpm and axial force is 1500 N. The clutch has 6 pairs of contacting friction surfaces
> with an outside diameter of 200 mm and an inside diameter of 100 mm. Determine the Hp that
> can be transmitted assuming uniform pressure.
> a) 35.2 b) 23.5 **c) 47.2 Hp** d) 27.4 - with a printed worked solution.

The other 53 broke down into five distinct failure modes, all now fixed and each carrying a
written basis in its Flag cell:

- **28 PIPE "Ref Prob" items were never corrupted at all.** They are open worked problems, not
  MCQs, and their stems were intact the whole time - the audit had condemned them for having no
  option cells. 15 had their answer printed in the source and simply never got it copied across;
  7 I solved from first principles (reversed-Carnot and polytropic-compression work, arithmetic
  verified in code); 2 still need refrigerant tables and are marked uncertain rather than guessed.
  One (#108) had swallowed the next *three* problems in the source document and was cut back.
- **9 MD Elements items** had the extractor shift the first option into the stem. Stems and
  options restored from `750-817.pptx`; each key taken by answer *text* from its already-verified
  twin, then re-mapped to the slide's option order. Worth noting: my first guess on the collet
  taper angle was 20 deg and the twin said 30 deg - the twins were right.
- **4 Ref Prob board problems** broke because the source prints `[Ans: x]` on the same line as
  the options. Stems, options and keys all recovered.
- **3 PIPE items** had option cells belonging to a different question. Two were repaired from
  identical twins; one (#807, specific weight of air) is mis-paired in the *source itself*, so the
  options were cleared and I solved it (11.73 N/m3).
- **3 MDSP Practice items** had options stored as Word equation objects - unrecoverable, so the
  junk cells were cleared and they now stand as open computational problems with their keys intact.

## 2. Keyless items - 45 down to 10

Eleven of the 17 keyless MCQs were PSME Code items. I resolved them from twins inside the bank
**and** confirmed the code values independently against the PSME Code reviewer and web sources -
worth doing, because the twins themselves were undocumented. Two examples that would have been
easy to get wrong: the pipe-sleeve rules are two *different* provisions (inside diameter >= 3x bolt
diameter, length >= 18x), and the "18" item keys to option A, not the 16 I would have guessed.

Six are left keyless on purpose, each with a written reason. Two of those are defective as
printed and I'd suggest dropping them:
- **#3334** (diesel flash point) - options A and B are *identical* in the source.
- **#3373** (spark voltage) - offers 112-440 V when a spark plug needs kilovolts.

## 3. Truncated stems wearing a verified badge

Of the 160 flagged, the large majority are false alarms - the PIPE definition series and many MD
shop items are legitimately terse and lowercase ("Dressing is", "a device used to measure small
and moderate pressure difference"). **14 were genuinely broken.** Seven had junk prefixes I could
strip mechanically (`lb I D A tensile load...`, `kW Hp A helical spring...`); one had its two
halves interleaved by the two-column PDF and was reassembled; six have their opening genuinely
lost and are now marked needs-review with a note naming what is missing, rather than left wearing
a verified badge they hadn't earned.

**One key was outright wrong.** `IBONG PIPE #1009` was recorded as "supercharger". The source shows
that answer belongs to the *next* item; this stem's printed answer is "Scavenging". Corrected.

## 4. The needs-review backlog

3,362 rows is too many to verify by hand in one sitting, so I ran a deterministic pass first:
group every stem that appears more than once and compare the answers.

- **348 rows corroborated.** Their duplicate copies all give the same answer, which clears the
  bare-stamp defect. Their flags say plainly that the basis is cross-copy agreement *within the
  bank*, not an independent source - so a later pass can still tighten them.
- **150 rows are in 66 groups that genuinely disagree** and are now flagged CONFLICTING KEY with
  the competing answers named. These are the high-value targets for the next session. A few worth
  seeing: geothermal plant efficiency (22% vs 15%), no.6 fuel oil strainer interval (24 vs 8),
  speedometer drive (gear box vs front wheel), ammonia valve material (iron vs brass, 4 copies).
- I filtered out 123 groups whose "disagreement" was only formatting - Excel storing 50% as 0.5,
  "fly wheel" vs "flywheel", 1/3 vs 0.333333.

That leaves roughly 3,180 still needing a real source check.

---

## Things you should know

1. **The lint gate no longer guards the real file.** `qbank_lint.py` still scans the three original
   workbooks (8,565 rows) rather than MASTER (8,563). It passes, but it is checking frozen backups.
   It should be pointed at MASTER before it can be trusted as an enforcement gate again.
2. **The `dupe` status hides good questions.** `statusFromFlag` matches the substring "dupe"
   anywhere in the flag, so ten rows whose notes say "dupe conflict **resolved** - verified" were
   being classified as duplicates and dropped from the default deck. I avoided the token in every
   flag I wrote today, but the underlying matcher is still substring-based and will keep biting.
3. **Three questions exist in your sources but not in the bank** - the two-stage ammonia cascade,
   the open-air 35 kW system and the 52.5 kW air system, all swallowed into Ref Prob #108's stem.
   A fourth, the supercharging item from IBONG PIPE 8, was lost the same way. I did not add rows,
   since that changes the item count - say the word and I will.
