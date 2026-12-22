VERDICT: PASS
CONTENT-HASH: 8133c2d74cbb88d9

## Blocking
None.

## Polish
- inquiry.json:185/250 — no experiment is `"core": true`, so at 390 px only Koe 1 is in view; the mass experiments (slot goal), which pred-2 waits for, and the conclusion are under "Lisää tutkittavaa". — Mark `exp-3` (air, where the result emerges) or `exp-2` as core.
- inquiry.json:357 — "arvoja, en mittauksia" is ungrammatical, and the prompt does not ask about it. — "Sanon, että luvut ovat simulaation mallin arvoja, eivät mittauksia." and add "Kerro myös, mistä luvut ovat peräisin." to the prompt.
- assets/sims/fy1/fy1-6/sim.js — in vacuum the B series covers A completely, so the graph shows one line although the legend names two. — Draw A wider or B dashed so the overlap is visible.
- inquiry.json (hook) and lesson.md (Miksi) — the simultaneous Moon landing largely answers pred-2 before commitment; the student still has to transfer it to 1 kg vs 8 kg, so acceptable.

## Checked
- Slot goals: v = gt as a linear (t,v) model (formula section, graph with slope, Koe 1, optional noisy data) and falling bodies of different mass (Koe 2, Koe 3).
- Prerequisite retrieval on s/t fits the phenomenon; each wrong option's feedback names its error.
- Predictions precede evidence; option feedback repairs the misconception from the table.
- Variable control: air and masses locked in Koe 1; only m_B varies in Koe 2 and 3. Koe 3 values emerge from the drag model and can refute "mass never matters"; vacuum results are labelled model values.
- Figures sit beside their paragraphs at 1280 px and are legible at 390 px.
- Worked example staged in seven steps, symbolic first, conversion explained, plausibility check.
- Simulation at 390 px: controls and readout readable, explanations in closed boxes, locked parameters marked.
- Checks use misconception-based distractors; graph options have text equivalents; exit ticket tests v = gt with another g.
- Finnish and glossary terms otherwise consistent; workload fits one lesson.
