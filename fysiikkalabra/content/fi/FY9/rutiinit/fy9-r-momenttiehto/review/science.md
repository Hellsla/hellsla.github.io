VERDICT: FAIL
CONTENT-HASH: fbba4c49c597913f

## Blocking
- **A. Feedback `mt-massa-tulo` and `mt-etaisyys-tulo` is physically wrong (fi, en, fi-easy).** The error value is $m_1r_1$ in kg·m, but the feedback says that the product "antaa vasemman puolen momentin" (en "is the moment of one side"). The moment is $m_1gr_1$; mass times arm is not a moment, as the momentti routine itself teaches. The feedback also points to $F_1r_1=F_2r_2$, though the task has masses. Fix: e.g. "Tulo $m_1r_1$ ei ole vielä kysytty suure. Ratkaise yhtälö $m_1r_1=m_2r_2$ kysytyn suureen suhteen."

## Polish
- "Tuettu keskeltä" equals "tuettu painopisteestään" (step 2) only for a uniform board: add "tasapaksu" to the seesaw, rod, beam and plank situations.
- mt-massa/-etaisyys vaarin-pain: "voima" could be "massa" there.
- mt-massa keinu: "kappaleen massa" is asked of a person; the smallest answer is 8.4 kg.

## Checked
All 12 `testit` recomputed with own formulas (Decimal, half up, 3 s.f.): all match. Both error formulas of each variant recomputed for those inputs; answers and error values of the 21 sample rows match too. Units, conversions, seven steps and feedback read in fi, en and fi-easy. Equations, cancelling of g and ranges are right; `mt-voima-tulo` feedback is right.
