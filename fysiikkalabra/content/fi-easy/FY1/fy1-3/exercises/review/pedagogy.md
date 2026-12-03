VERDICT: PASS
CONTENT-HASH: 727ccaa1d6c516da

## Blocking
(none)

## Polish
- exercises.json (L2-08, option 4 feedback) — "$14{,}30\,\text{s}$ ja $14{,}36\,\text{s}$ pidetään vertailussa täsmällisinä" is still muddled (carried over from the earlier round). Shorten it to: "Laskimen antamat $14{,}30\,\text{s}$ ja $14{,}36\,\text{s}$ ovat liian tarkkoja. Tulos ilmoitetaan pyöristettynä."

## Checked
- Delta judged in context: L3-01 tolerance 0,3 on -1,714 accepts -1,2…-2,2, so -2 and -1,7 are both accepted. The solution's claim "-2 % kelpaa" and "-1,7 % kelpaa myös" now matches the check. My earlier polish is resolved.
- The new rationale is sound. The difference -0,06 s has one significant figure, so one figure in the percentage is justified. It also fits the lesson rule that the result is rounded to the precision of the uncertainty.
- The solution keeps its structure (Annettu to Järkevyys). The sanity check (0,06 s : 3,5 s ≈ 0,017) agrees with -1,714 %.
- The tolerance is not so wide that it accepts the typical wrong answers. The sign error (+1,7) and the 3,44 s base (-1,744) are not the target of this tolerance and are not a concern.
- Finnish and case after number+unit are correct in the changed lines.
- Counts, levels and everything else are unchanged from my earlier pass. The hash is the same at the start and at the end.
