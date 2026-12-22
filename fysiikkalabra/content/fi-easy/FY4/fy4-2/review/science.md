VERDICT: PASS
CONTENT-HASH: f4adde8cf3dd2c24

## Blocking

## Polish
- inquiry.json exp-2 intro — "$v_0 = 6\,\text{m/s}$" while pred-2 and the readout say 6,0 m/s — write $6{,}0\,\text{m/s}$ for one form throughout.
- sim.js road() — the new speed streaks show only while the clock runs and scale with |v|/vmax. That fits the lesson, but howto does not mention them. A half-sentence could go there (optional, and not needed for the physics).

## Checked
- I read the whole packet: course goals and scope, slot, glossary, lesson.md (theory, all six figures, formula section, worked example, misconceptions, summary), inquiry.json (every activity), lesson-answers.py, exit-ticket.json, sim-spec.md, full sim.js, screenshot list, guardrails.
- sim.js diff against origin/main: xAt and vAt, P(), restart/toTime, the controls and their ranges, the adapter, simState keys, the readout and the labels are unchanged. Only the drawing changed (sky, hills, road, cart, arrow, graph cards, glow, now-marker), plus the language-aware decimal sign. Checked in lang/fi-easy.json: the decimal is a comma.
- New wheel rotation is rot = x·pxm/(5,5·CS): angle = distance in px / wheel radius in px. That is rolling without slipping, and it turns clockwise for +x. It is right and does not mislead.
- The new arrow tip ends exactly at L. The old one overshot by 3 px, so the arrow lengths are now more faithful. The velocity scale is per run (vmax) and the acceleration scale is fixed, both as howto says. The arrows still point the right way for negative v and a (exp-2 capture).
- The tangent is still x + v(t − τ) over ±1,2 s. At τ = 3 s it runs from (1,8 s; 1,8 m) to (4,2 s; 16,2 m), which matches the exp-3 prompt. The two shaded area tints split exactly at v = 0.
- One Python script recomputed every inquiry and lesson number with my own formulas: hook 1,23/4,91 m; retrieval 2,4 m/s and its distractors; exp-1 1/4/9 m, 5,0 m and the mistakes 9 and 6; exp-2 v = 2/0/−2 m/s, x(3 s) = 9 m, back to 0 at 6 s; exp-3 6,0 m/s, mistake 3,0; least-squares fit A = 4,884, B = 0,126, C = 0,0013, g = 9,77, one-point mistake 10,4 and the check 0,78 + 0,05 m; worked example 76, 8,72, 9,44 s (−25 s rejected), 8,72 m/s ≈ 31 km/h, 60 m check; virhe 24/48 m; siirto 1,875 (1,9 rounded up for an "at least" value), mistakes 3,75 and 0,05, 40 s, 0,19 g; check-2 32 m, mistakes 48/16/0,5; check-3 4,9/14,7 m. All agree with lesson-answers.py and the texts.
- Experiments: the initial values are within the slider ranges and steps (t step 0,5 reaches 2, 3, 4 and 5 s). v0 and a are locked, t is varied, and simState gives x and v.
- Predictions: exactly one option is correct in each. Every distractor's feedback names the real misconception correctly (sign of a versus slowing, a ≠ 0 at v = 0, 1 : 3 : 5).
- Theory: the conditions are stated (constant a, small air resistance, signed area below the axis negative), and it agrees with the summary, the sim boxes, the exit ticket and the model answers.
- Hash f4adde8cf3dd2c24 at the start and at the end.
