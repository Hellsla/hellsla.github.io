VERDICT: FAIL

Science review, TSC Lesson 9 · Data Lab (packet `lesson-09/packet.md`). Every number was recomputed in one script; all 28 captures (after-1280-01…11, after-390-01…17) and both SVG sources were opened.

## Major

1. **[kappale] systematic** (A, causality): "If the cups stand in different places, the error does not cancel, because the surroundings differ." In context "the error" is the thermometer's $1.5\,\text{K}$ offset, which still cancels in each cup's drop wherever the cup stands. Where the cups stand is a different systematic effect (a confounding condition such as a draught or a sunny window) that acts on one cup only, so it does not cancel in the comparison. Suggested fix: "If the cups stand in different places, another systematic effect, such as a draught, acts on one cup only and does not cancel."

## Minor

1. **[lista] concepts** / **[teksti] compare**: "Two results differ only if the difference is larger than the spread" and "If the intervals overlap, you cannot tell" are stated as general truths. They are this course's conservative rule (Exercise 2's data would pass a standard two-sample test, t ≈ 2.8). Add "with this course's simple rule", as unc-2 already does for the half-range rule.
2. **[lista] concepts**, **[teksti] mean-range**: "The mean is the middle of the readings" can be read as the median. The vocabulary row defines it correctly, so "a typical value" or "the centre" would be safer.
3. **[avattava] sol-ex6** (b): $(47.0-44.5)/2 = 1.25\,\text{K/min}$. The $2.5\,\text{K}$ difference has two significant figures, so the answer is $1.3\,\text{K/min}$; otherwise the solution should say why it keeps three figures.
4. **[avattava] sol-ex4**: "the two teams' results agree". The partner gives no uncertainty, so only "the partner's means lie inside our intervals" is shown. A hedge such as "agree within our uncertainty" would be more honest.
5. **[taulukko] data-table at 390 px** (outside science scope, for the visual reviewer): in after-390-04/05 the stacked cell labels show raw `$\Delta\varthet a\ (\text{K})$`, so a phone reader cannot see the unit of Table 1.

## Checked, correct

- **Table 1:** the sums are 48.5 and 36.0, the means 9.7 and 7.2, the ranges 1.5 and 1.5, the half-ranges 0.75 and 0.8 after rounding.
- **Intervals:** 8.9–10.5 and 6.4–8.0; the means differ by 2.5, which is more than the 1.5 range. The half-resolution check (0.25 < 0.75) is right.
- **Ex1:** 25.0, 5.0 ± 0.2 s.
- **Ex2:** 42.5 / 8.5 ± 0.4 and 40.0 / 8.0 ± 0.4 (0.35 rounded up). The intervals overlap on 8.1–8.4.
- **Ex3:** 61.5 and 51.8 °C; both drops are 9.7 K.
- **Ex4:** 9.72 and 7.22 K. The 5/9 factor for a difference, with no 32, is correct.
- **Ex6:** 2.0 K/min. The 51.5 °C estimate is within the curve's value of about 51.4 °C, and the extrapolation caveat is sound.
- **Exit ticket:** 12.8, 3.2 ± 0.1 s. The intervals are 11.6–12.6 and 11.9–12.9 s, and the difference of 0.3 is less than the uncertainty of 0.5.
- **Fig. 1 SVG:** all six dots plot exactly at 60.0, 56.0, 53.0, 50.0, 47.0 and 44.5 °C. The curve is convex and within 0.3 K of the dots, which matches the alt text.
- **Fig. 2 SVG:** all ten dots, the means 9.7 and 7.2 and the brackets (9.0–10.5, 6.5–8.0) are drawn to scale. The 1.0 K gap bar runs from 8.0 to 9.0, as the alt text and caption say.
- **Hedging:** the wording uses "suggest" and "support", never "prove". Random and systematic errors are defined correctly, and Newton-type cooling is described correctly in Ex6.
