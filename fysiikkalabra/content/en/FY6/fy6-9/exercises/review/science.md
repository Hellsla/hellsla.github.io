VERDICT: PASS
CONTENT-HASH: aa2578d9d399c5e0
SCOPE: delta added-exercise from c3ce1bb7fedea9e0 base 9c37f44451b9

## Blocking
None.

## Polish
- exercises/solutions.md:274 — the task asks "how … and why", but the model answer gives only the change; the reason is found only in the Principle line — add "because the source voltage of the battery increases, so the difference U_ch − E decreases from 0.70 V to 0.20 V while the resistance stays the same".

## Checked
- fy6-9-L2-10 recomputed: (4.20 − 3.50) V : 0.50 Ω = 1.4 A and (4.20 − 4.00) V : 0.50 Ω = 0.40 A. Both agree with the answer, the feedback and the solution.
- Model: constant charger voltage and constant total resistance are stated in the task, and "in this simple model" limits the claim; the solution names the electronics of a real lithium-ion battery, as the lesson does.
- Options: exactly one correct; the distractor currents 8.4 A, 7.0 A and 8.0 A come from leaving out E or U_ch; the fourth has the right currents with a wrong reason, and its feedback says so.
- Two significant figures, set by the voltage differences 0.70 V and 0.20 V; no number needed in answers.py (multiple choice).
- The other exercises are unchanged since the previous PASS and were not read again.
