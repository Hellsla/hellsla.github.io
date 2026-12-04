VERDICT: PASS
CONTENT-HASH: fb750494b9795e08

## Blocking

## Polish
- lesson.md:249 (Tiivistelmä): "kaasun läpi kulkenut valkoinen valo absorptiospektrin" leaves out the condition the theory now states at line 14. Suggested fix: "lähdettä viileämmän kaasun läpi kulkenut valkoinen valo". This is a fair simplification in a summary (C), so it is not required.

## Checked
- Delta only: two prediction premises (inquiry.json ennuste-1 and ennuste-2), the cooler-gas condition (lesson.md:14) and the split absorption paragraph. The hash was fb750494b9795e08 at both the start and the end.
- I recomputed the numbers in one script with h, c and e as in the lesson and E_n = −13,6 eV/n² (scratchpad rc.py):
  - E₂ − E₁ = 10,20 eV.
  - hc/730 nm = 1,70 eV and hc/380 nm = 3,26 eV, so the visible range 1,7–3,3 eV is right.
  - Balmer lines 656/486/434/410 nm and Lyman lines 122/103/97/95/94 nm, which agree with the feedback of both predictions.
- ennuste-1: the premise E_n gives data that leads to the correct option (shorter λ, gaps that shrink). Exactly one option is still correct, and the feedback of each distractor is unchanged and right.
- ennuste-2: the premises (10,2 eV against 1,7–3,3 eV) agree with the correct option ("vain UV") and with its feedback, which already gave the same numbers. The distractors stay wrong for the reasons their feedback gives. Room-temperature gas with a lamp as the source meets the cooler-gas condition.
- Cooler-gas condition (Kirchhoff): it is right and consistent with the Sun example (the atmosphere is cooler than the photosphere). The spectra figure's "kuuma vetykaasu … tähden kaasukehä" (approved by the teacher) does not contradict it, because a hot gas can still be cooler than its source.
- The split paragraph keeps every claim and the 656 nm number. The causal chain (occupied states, then the cold gas, then the solar n = 2 population) is intact.
- Scope: E_n is still given as data, which fits the FY8 notes.
