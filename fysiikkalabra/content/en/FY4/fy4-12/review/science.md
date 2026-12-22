VERDICT: PASS
CONTENT-HASH: 15de5711b08a5820

## Blocking

## Polish
- assets/sims/fy4/fy4-12/sim.js:122–123 — the velocity and acceleration arrows have length `|v|·2.8 + 6` px (and `|a|·16 + 6`), so they grow with the magnitude but are not proportional to it (case 1: 4.0 vs 2.0 m/s gives arrows of about 17 vs 12 px, not 2:1). The howto says "the length of the arrow tells the magnitude", which is still true as an ordering. This was already in the code and the redraw did not change it. Fix (optional): drop the +6 offset and keep a minimum head size, or say "a longer arrow means a larger magnitude".

## Checked
- Full packet read: course, slot, glossary, lesson.md (theory, five figures, worked example, misconception, summary), inquiry.json, lesson-answers.py, exit-ticket.json, sim-spec.md, sim.js, guardrails. I also read the sim.js diff against origin/main.
- The sim.js diff is drawing only: pos, vel, meetings, CASES, the simState keys and the readout formulas are unchanged. Only `tx` changed: it now uses the page language's decimal sign (lang en ".", fi ","), and the English captures show "t = 0.0 s", "16.0 m".
- One script recomputed every lesson-answers.py value with my own formulas (meeting times and places, the 9 m and 25 m greatest leads at 3.0 s, roots 8.0/−2.0 s, case 5 at 4 ± √6 s, transfer 8.0 s/24 m/s/96 m, check-2 6.0 s and its mistake values) and the recall answer of 25 m. All of them match.
- Sim cases 1–5 match the inquiry text. Within 0–12 s the meetings are case 1 at 10 s, case 3 at 8 s with v_A = 16 m/s, case 4 none (−10 s), case 5 two. At the suggested times 0, 2, 6, 7 s the case 5 gap reads −5, +1, +1, −1.5 m, so the sign changes twice. The slider step of 0.5 s reaches 8.0 s and 10 s exactly, and every case's curve stays inside its axis range.
- Each experiment locks the case and varies t. simState gives xA, xB, vA, gap and meetings at the initial states.
- The figures are to scale as stated: tilanne (36 m, arrows in a 3:2 ratio), kohtaus (12 s, 36 m), kaava (x = t², 6.0 s, 36 m), vt (two areas of 9 m, v equal at 3.0 s), esimerkki (8.0 s, 64 m), checked against the pixel coordinates.
- Worked example: symbolic first, the quadratic formula with its coefficients, the negative root rejected, both position functions checked.
- Every prediction, the Find the error item, the interpret item and checks 1–3 have exactly one correct option, and each distractor's feedback is right.
- The higher-line guardrail is followed ("larger position coordinate", "ahead" only for motion in the positive direction). The calc box states the same condition for the lead.
- The model box gives the conditions: constant acceleration, point bodies, no friction or drag, values are model values. The exit ticket agrees with the theory.
