VERDICT: PASS
CONTENT-HASH: d1e09b2a8050e3ec

## Blocking

## Polish
- solutions.md:489-491 (L1-10) — the row divides by the rounded 5.126 · 10⁻¹⁹ J but shows the result of the unrounded 5.1264 · 10⁻¹⁹ J; the printed numbers give 387.53 nm, which rounds to 388 — write W = 5.1264 · 10⁻¹⁹ J in the conversion and the substitution.

## Checked
- Round: 1.
- Delta review: the two result rows of L1-10 judged; unchanged tasks stand on the earlier PASS.
- Recomputed: hc / (3.20 · 1.602 · 10⁻¹⁹ J) = 3.87499 · 10⁻⁷ m = 387.499 nm, so 387 nm is the right rounding; key and answers.py agree.
- The tolerance 5 % accepts 388 nm too, so no correct student is rejected.
- Hash the same at start and end.
