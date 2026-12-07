VERDICT: PASS
CONTENT-HASH: 58db77c49dc788d0

## Blocking

## Polish
- lessons/FY1/fy1-7/figures.py:236 (en figure fy1-7/opt-same) — the line label still reads "Al ja Fe" on the English page (review/shots/fy1-7-fig-2-390.png); content/en/FY1/fy1-7/figures.json has no entry for it — add the translation "Al and Fe" (language only, physics unaffected).

## Checked
- Delta only: Prediction 2 gained `layout: figures` and one figure per option (opt-same, opt-steeper, opt-offset, opt-shallower); option texts, the correct flag and feedback are unchanged; en figures.json alt texts translated.
- opt-steeper (correct): both lines through the origin; recomputed slopes Al 81/30 = 2.70 g/cm³, Fe 315/40 = 7.875 g/cm³ against ρ = 2.70 and 7.87 g/cm³ (m = ρV: 81.0 g, 314.8 g); iron steeper, as the option and feedback say.
- opt-shallower: the same lines with labels swapped (Fe 2.70, Al 7.875 g/cm³): exactly the option's error and nothing else; feedback still applies.
- opt-offset: intercepts 40 g and 60 g with the true slopes 2.70 and 7.87 g/cm³, so its only error is the nonzero intercept the option names; feedback fits.
- opt-same: one common line through the origin (slope 5.3 g/cm³, neither metal); depicts the wrong option; the feedback's "almost three times" (7.87/2.70 = 2.9) holds.
- Alt texts match their drawings and options; exactly one option remains correct.
- Figures agree with the lesson's m = ρV graph (figure 7). Hash unchanged at start and end.
