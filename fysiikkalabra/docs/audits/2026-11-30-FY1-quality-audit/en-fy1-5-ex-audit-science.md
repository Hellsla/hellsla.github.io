VERDICT: PASS
CONTENT-HASH: 2ccd524b645fe8c9

Quality audit (science, full) of the English exercise set, not a gate. Focus: does the translation keep the physics of the Finnish source? Hash checked at start and end, unchanged.

## Findings
1. **Minor (presentation, en only): figure `fy1-5/pick-vt` (option "Graph B" of L2-08) shows Finnish decimal commas on its v-axis.** Evidence: `lessons/FY1/fy1-5/figures.py` `pick_vt`: `yfmt=lambda v: {0.5: "0{,}5", 1.0: "1{,}0", 1.5: "1{,}5"}`. The English feedback for the same option says "$-1.0\,\text{m/s}$". Fix: take the decimal separator from the build language, or give the en variant its own formatter.
2. **Minor (source-level, same in fi/en/fi-easy): the significant-figure reason in L3-04 doesn't match the data.** Evidence: the solution says "$1.3\,\text{m/s}$, two significant figures as in the data", but the table gives positions to three figures ("15.0", "30.0"). The exact model value is 1.333 m/s, and the key 1.3 accepts 1.33 only because the tolerance is 0.03 (a 2.5 % gap). Fix: answer 1.33 m/s and give the reason as three figures, or state why two figures (the end time 35 s read from the model).
3. **Minor (source-level, same in all languages): the L2-05 and L3-04 data are called "measured by video analysis" but carry no `source`.** Fix: add "(example data)" or a `source` field (docs/inquiry.md, guardrail "Say whether each number is measured, simulated or calculated").
4. **Minor (source-level, figure): `fy1-5/two-friends` shows the second friend on foot ("in a hurry").** The L3-03 text says he "leaves the door … on a bicycle". Fix: draw a bicycle, or change the alt text and picture to match.

No Critical or Major findings.

## Translation fidelity (evidence)
- A script counted every number in exercises.json and solutions.md in fi and en. The counts match exactly.
- answer, unit, tolerance, the correct option of L1-06 and L2-08, the option figures and the data rows are the same. The only differences are the captions and the unit "vrk" written as "days".
- Each solution has the same step headings as fi. The lengths are 0.97–1.10 × the Finnish ones, so nothing is truncated.
- The conditions are carried over: "regardless of the length of the time measured" (L2-07), "travel time of light … ignored" (L2-04), "the motion of the probe and its processing time … ignored" (L3-02), "Assume the speed is constant" (L3-01).

## Recomputed (one script, own formulas)
L1: 110 m, 8.0 m/s, 60 s, 45 m, 3.5 m/s, 9.6 m, 2.5 m/s, 2.96 km. L2: 210 m, 450 s, 2.4 km, 1.715→1.7 km, least-squares 18.04 m, 17 m, 8.0 m. L3: 3498.8 days (June 2028), 41.58 h, 90 m, 1.333 m/s, 300 m/s. The side checks hold: probe moves 0.015 AU (0.01 %), Earth 0.03 AU (0.02 %), and 1 AU ≈ 113 days. All match the keys within tolerance.

## Scores
- **1 Physics and mathematical correctness: 4.** Every answer recomputes and the translation is exact. The one flaw is the minor rounding reason in L3-04.
- **6 Experimental reasoning and data analysis (physics): 4.** The set covers line fitting with extrapolation labelled a model value (L2-05), designing for timing uncertainty (L2-07) and piecewise modelling (L3-04). The data are not marked as example data.
