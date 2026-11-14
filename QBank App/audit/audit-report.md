# QBank deterministic audit

Total question rows scanned: **8565**
Rows with >=1 finding: **2391**

## Defect counts

| Code | Count | Meaning |
|---|---:|---|
| STEM_VALUE_ERR | 2 | spreadsheet error in stem |
| STEM_TRUNC_HARD | 8 | stem almost certainly corrupted |
| STEM_TRUNC_SOFT | 409 | stem starts mid-sentence (beginning lost) |
| OPTION_BLEED | 12 | option cell holds another Q / 'Answer:' |
| MCQ_NO_KEY | 28 | options present, no answer key |
| FEW_OPTIONS | 3 | MCQ with < 4 options |
| DUP_CONFLICT | 192 | duplicate stem with conflicting key |
| DUP | 929 | exact duplicate stem |

## Topic-leak rate by subject

| Subject | Leaked | Total | % |
|---|---:|---:|---:|
| MATH | 0 | 300 | 0% |
| MD | 0 | 2642 | 0% |
| PIPE | 0 | 5623 | 0% |

## Examples per defect

**STEM_VALUE_ERR** (spreadsheet error in stem)
- MD #45  #VALUE!
- MD #47  #VALUE!

**STEM_TRUNC_HARD** (stem almost certainly corrupted)
- MD #1057  10 ̊
- MD #1058  soft
- MD #1063  High
- MD #263  m s
- MD #276  x psi
- PIPE #1987  R-22 is

**STEM_TRUNC_SOFT** (stem starts mid-sentence (beginning lost))
- MD #274  when filling a piece of metal in a lathe if short quick strokes are us
- MD #284  when cutting a long thin piece of metal
- MD #674  the point angle of twist drill to machine steel is
- MD #722  in _______ the tool is released in return stroke
- MD #1037  hard water is water, which contains soluble water salts of which of th
- MD #52  fpm Hp F F F lb V m 59. A pulley 600 mm in diameter transmits 40 kW at

**OPTION_BLEED** (option cell holds another Q / 'Answer:')
- MD #1057  10 ̊
- MD #1058  soft
- MD #1059  Two times their diameter
- MD #1062  Type of spindle
- MD #1063  High
- MD #1064  Light cuts

**MCQ_NO_KEY** (options present, no answer key)
- MD #1057  10 ̊
- MD #1058  soft
- MD #1059  Two times their diameter
- MD #1062  Type of spindle
- MD #1063  High
- MD #1064  Light cuts

**FEW_OPTIONS** (MCQ with < 4 options)
- MD #1174  An ammonia compressor is driven by a 20kW motor. The compressor and th
- MD #1285  An ammonia compressor is driven by a 20kW motor. The compressor and th
- PIPE #3285  one of the consequences of Einstein’s theory relatively is that mass m

**DUP_CONFLICT** (duplicate stem with conflicting key)
- MATH #138  A substance is oxidized when which of the following occurs?
- MD #194  A machine tool used to out metal parts a lift, medium and large sectio
- MD #1040  Valves and piping in an ammonia system are made of
- MD #45  #VALUE!
- MD #47  #VALUE!
- MD #590  An approximate safe rule for cutting new piston rings for steam pumps 

**DUP** (exact duplicate stem)
- MATH #1  Which of the following is the standard acceleration due to gravity in 
- MATH #37  Determine the first derivative with respect to x of the function: g(x)
- MATH #42  Determine the first derivative with respect to x of the function: g(x)
- MATH #58  If the roots of an equation are zero, then, how do you classify the so
- MATH #82  What do you think is the negotiation of wage rates, conditions of empl
- MATH #107  How do you call the amount needed at the beginning of operations and p
