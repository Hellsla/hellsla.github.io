VERDICT: FAIL
CONTENT-HASH: 4bf9e1a78eb3d0cb

## Blocking
1. **paine-pa / patja: unrealistic contact area (A).** $A = 1{,}00\ldots2{,}00\,\text{m}^{2}$ as the contact area between a lying person and the mattress. A whole adult body has about $1{,}8\,\text{m}^{2}$ of skin, and only the back touches (about $0{,}3$–$0{,}6\,\text{m}^{2}$). Fix: make it the mattress's bottom on the floor ($F$ = person plus mattress), or use a realistic $A$. The constraint `vastaus < 1000` then needs the range rethought.
2. **paine-voima-ei-muunnoksia feedback gives the answer.** "Tulos on kymmenkertainen … tulon kerroin on yhteensä $0{,}1$" (fi, en, fi-easy) tells the student to divide by 10 and they are done. Name the missing conversions only (plan 6, "ei kerro vastausta").

## Polish
- paine-pa / laatikko: a base of $1{,}5\,\text{m}^{2}$ with $F$ down to $100\,\text{N}$ (10 kg) is a very large, light box. Possible, but $0{,}2$–$0{,}8\,\text{m}^{2}$ would read better.
- paine-voima / rengas: whether $p$ is gauge pressure or total pressure is not said. At this level this is a C (no wrong picture).

## Checked
- `rutiini-hash` was the same at the start and the end: 4bf9e1a78eb3d0cb.
- All 15 hand-computed tests recomputed with my own SI formulas ($F/(A\cdot10^{-4})/10^{3}$, $F/A$, $p\cdot10^{3}\cdot A\cdot10^{-4}$), using Fraction and ROUND_HALF_UP to 3 sf: all agree.
- All 900 rows and every error value (2 400) recomputed: 0 mismatches. Error/answer ratios match their feedback: ei-muunnoksia 0,1 (the value is N/cm², and 1 N/cm² = 10 kPa, correct); neliokerroin 0,01; voima-ei-muunnoksia 10; voima-neliokerroin 100; tulo, jako and kaanteinen are far off.
- Ranges: shoe 13–60 kPa, bicycle tyre 120–700 kPa (contact pressure about tyre pressure, realistic), suction cup 30–80 kPa, piston fine.
- Seven steps in every variant, in all three languages. Contexts and errors have texts in all three languages. `physics_phrases.py`: 0 hits.
