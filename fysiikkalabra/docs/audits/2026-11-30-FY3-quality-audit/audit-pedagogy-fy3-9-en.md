VERDICT: PASS
CONTENT-HASH: fa6b1da7736915ff
Mode: audit (full)

## Blocking
None. No Critical issue found.

## Findings
- **Major** — `inquiry.json` exp-1 / `sim-spec.md`: the isothermal "experiment" computes pressure from pV/T = constant, so the result cannot refute prediction 1 or 3; the sim only returns the law. The text admits this (`calc`, pred-3 feedback), and the syringe `ruisku` data carries the real-measurement reasoning, but the emergent route (pressure from counted hits) that the packet prefers is not used. Fix: show a hit counter in the sim readout, or let the student compare predicted and observed pV in the syringe table before exp-1 is declared a "test".
- **Minor** — `lesson.md` line 123 (verification paragraph): about 170 words, over the CLAUDE.md limit of about 120. Fix: split into procedure (syringe, slow compression) and analysis (the 1/V column).
- **Minor** — pV appears in three units: J (exp-1 table), kPa·ml (sim table and `ruisku`), kPa·l (check-2). Evidence: fy3-9-sim-390.png shows "kPa·ml" while exp-1 labels "pV (J)". Fix: one unit through the experiment, with J only in the unit remark.
- **Minor** — `check-2` ("Graph and calculation") describes a graph slope in words only; a catalogued `(1/V, p)` figure would make it a real representation task.
- **Minor** — `lesson.md` line 148: "like the equation of a straight line in FY1" names a course code; use the chapter name.
- **Minor** — workload: two experiments, three predictions, `ruisku`, explain, example, error-spotting, transfer and a large exercise bank (about 34 tasks in the captures) is more than one hour unless the optional items are skipped. Fix: keep pred-3, virhe and siirto optional (they are) and say nothing more.

## Checked
- Prerequisites fy3-4 and fy3-8 are used (F = pA recap; γ = 1/293 link in exp-2).
- The hook does not give the answer; Boyle's law arrives after the predictions.
- Wrong-option feedback repairs the misconception and uses model values (pred-1, pred-2, pred-3).
- `ruisku` data checked: pV about 5040 except 30 ml row (5430); feedback consistent.
- Numeric tasks (siirto 1.07 l, check-2 120 kPa) checked; mistake values correct.
- Worked example is in seven stages with a reasonableness check.
- fig-4 and sim captures at 390 px legible; figure data matches the caption.
- Exit ticket (160 kPa) tests the core idea.

## Scores
- 2 Conceptual clarity: 5. Misconceptions (Celsius ratios, falling line, gauge pressure) addressed.
- 3 Pedagogical effectiveness: 4. Good prediction-evidence chain; exp-1 is circular.
- 4 Exercise quality (lesson-side tasks only): 4. Distractors are based on real errors.
- 5 YO readiness: 4. Absolute pressure and unit care are covered; no exam-style data task in the lesson itself.
- 6 Experimental reasoning: 4. The speed of compression and the 1/V linearisation are well treated; the model-versus-measurement point is explicit.
