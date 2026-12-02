VERDICT: PASS
CONTENT-HASH: a3c2bd77888ae640

## Blocking

## Polish
- lesson.md:176 — "ero on $0{,}45\,\text{AU}$" is 143,05 minus the rounded model value 142,6. The unrounded model gives 142,559 AU, so the difference is 0,49 AU. Two decimals suggest more precision than the subtraction has. The conclusion still holds (below 1 AU, 0,34 % of the distance). — Write "noin $0{,}5\,\text{AU}$", or compute it in lesson-answers.py and write $0{,}49\,\text{AU}$.
- lesson.md:121 (from the previous round, still open) — "oli ylityksen aikaan $15{,}341\,\text{km/s}$" gives the JPL mission-status speed. — Remove "ylityksen aikaan" or give the JPL value its date.

## Checked
- Diff 1 and 2 (lesson.md:8, :37): units are now in LaTeX (m/s, m, s). The physics and the symbol definitions are unchanged and right.
- Diff 3 (lesson.md:176): I recomputed with one script. The model gives 142,559 AU on 15 Feb 2026 (2659 d) and 144,889 AU on 5 Nov 2026 (2922 d). The difference from JPL's 143,05 AU is 0,49 AU, below the Earth–Sun offset of up to about 1 AU. "alle prosentti" is right (0,34 %).
- The new sentence agrees with lesson.md:172 (142,6 AU and 143,05 AU) and with the inquiry.json explain model answer ("noin 1 AU:n tarkkuudella", "alle prosentti").
- The comparison is still correctly framed: Earth distance compared with Sun distance, so the comparison cannot test the model more finely than about 1 AU.
- The hash was the same at the start and at the end.
