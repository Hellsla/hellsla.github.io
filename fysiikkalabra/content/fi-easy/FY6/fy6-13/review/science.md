VERDICT: PASS
CONTENT-HASH: e8c14b940702e360

## Blocking

## Polish
- lesson.md:239 — the text now says that about $2\,\text{W}$ goes into the capacitor, so $6{,}75\,\text{J} : 2\,\text{W} = 3{,}375\,\text{s}$ is an estimate, not a lower bound. "Vähintään" was justified when the $2\,\text{W}$ came from the batteries, because some of that power is lost. It still does no harm: the reading is correct and the ratio to the flash is still over 3000. — Write "noin $3{,}4\,\text{s}$", or keep "vähintään" and add that the power is at most about $2\,\text{W}$.

## Checked
- Delta only: the hash was e8c14b940702e360 (`--lang fi-easy`) at the start and at the end.
- inquiry.json kertaus: all three feedbacks now use $W = Pt$, which matches the chapter's rule that $W$ is energy because $E$ is the field strength. This fixes my earlier Polish item. $4000\,\text{W} \cdot 0{,}0010\,\text{s} = 4{,}0\,\text{J}$ (recomputed). The diagnoses in the distractors' feedback (forgotten ms→s conversion, forgotten kW→W conversion) are unchanged and correct.
- lesson.md:29 charging: "käytännössä valmis, kun … lähes yhtä suuri … virtaa ei enää juuri kulje" is physically correct. The approach to $U_0$ is asymptotic, so the new wording removes the overstatement that charging "ends". It stays qualitative, with no exponential, as the scope requires, and it agrees with the charging-curve figure. No other place in the lesson, inquiry or exit ticket says that charging ends.
- lesson.md:239 numbers recomputed: $Q = 0{,}045\,\text{C}$; $\tfrac12 QU = 6{,}75\,\text{J}$; $6{,}75 : 2 = 3{,}375\,\text{s} \approx 3{,}4\,\text{s}$; $3{,}375\,\text{s} : 1{,}0\,\text{ms} \approx 3400 > 3000$. All are consistent.
- "kondensaattoriin siirtyy noin $2\,\text{W}$" fits the lesson's half-energy remark at line 174. The power into the capacitor and the batteries' output are no longer mixed up.
- Nothing else changed since the version I passed (23b2d28a5d34c32b). The figure note says only that the teacher approved the figures.
