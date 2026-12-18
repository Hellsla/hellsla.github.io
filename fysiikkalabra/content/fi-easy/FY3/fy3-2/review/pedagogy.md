VERDICT: PASS
CONTENT-HASH: e6006d1f1e203ca1

## Blocking

(none)

## Polish

- lesson.md:133 (crane caption) — "Kuorman potentiaalienergia kasvaa" uses E_p, which is FY4 per the scope note; the lesson text elsewhere says only "nostetun kappaleen energia kasvaa" — fix: "Kuorman energia kasvaa."
- inquiry.json (exp-1/exp-2) — the sim only computes W = Fs and P = W/t, so the experiments confirm arithmetic, not physics. The lesson says so openly (the `model` box and the `johtopaatos` criterion 4), and Joule's table supplies the real evidence. Acceptable; if a later round adds anything, a variant with a variable force that fills the area would let the area emerge from the motion.
- inquiry.json `pred-1`, `pred-2` — both are `optional`, so only `pred-2` and `pred-3` are on the core path. `pred-1`'s experiment still works without it. Fine; just check that the reflect item (also optional) reads sensibly when `pred-1` is skipped.
- inquiry.json `pred-3` — the prompt says "Vertaa ennustettasi Teoriatiivistelmän malliin"; the stage is now called Teoria (CLAUDE.md "Lesson page" 5). Fix: "Teorian malliin ja kuvaan".
- inquiry.json `siirto` mistake 0.24 — "kilowatteja" is a plausible slip, and the feedback names it. The other mistake (9,6) is also real. No change needed; consider adding the distance-only slip, 48·5 = 240 J read as work.

## Checked

- Path: the Miksi question (carrying a backpack) is committed in `pred-3` and answered in the theory and the `check-c2` item. The goals W = Fs, graph area and Joule are all covered. Nothing from FY4 apart from the caption word above.
- Predictions: pred-1 and pred-2 are refutable by exp-1 and exp-2 (locks and `vary` fit). Each wrong option's feedback repairs its misconception (work depends on time, 4x, work is effort).
- pred-3 states plainly that the sim cannot test it and points to the theory figure. The answer is not disclosed before commitment.
- Joule `interpret`: the data are labelled as invented (`source_note`); the distractors address the heat-as-substance idea; the real measurement is clearly separated from model values.
- Worked example: seven stages, one step each, symbolic before numeric, reasonableness check, and the common-error comparison (8,0 J). It does not repeat the exercises, and `virhe` reuses it as an error-spotting item.
- The checks cover concept (spring area), representation (graph with rectangle and triangle) and explanation (criteria are observable). `check-c2`'s distractors are misconception-based.
- Sim at 390 px: the picture, the graph and the readout (W, P, work so far) are legible; the instructions and assumptions sit behind closed boxes; there is a speed control.
- Finnish is natural and the case after number+unit is correct ("$600\,\text{J}$:n"); the glossary terms are right (työ, teho, joule). The exit ticket tests the core idea (area = work).
- Workload is about one lesson: the optional items are marked, and two experiments, one interpret and three checks are in scope.
