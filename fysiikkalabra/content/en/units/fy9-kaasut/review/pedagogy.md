VERDICT: FAIL
CONTENT-HASH: d91e0876aece0fc7

## Blocking
- sovella/tasks.json, s7 part d, first criterion: the text has `$W_\text{k}$` with a single backslash in JSON. `\t` is parsed as a tab, so the marking scheme the student reads shows "W_" followed by "ext{k}". Write `\\text{k}` (the same typo was probably copied from the symbol change; the other 11 occurrences are right). practice.py check does not catch it.

## Polish
- s9 a repeats the inquiry task "Read the graph: work done by a gas" (the same figure, the same 750 J). Change s9's numbers or figure so the Sovella task is not a copy of an earlier check.
- s8 a/b reuse the Tutki figure fy3-10/pt-suorat and its data (n_A from the line). Part a differs (ratio of B to A), but the student has already seen this graph; a new gas pair would give more independent transfer.
- s9 d (3 points) is a short follow-up with a very guided hint ("decide whether dU is positive"); a bit more open wording would demand more.
- s2 a-b are close to a plain chain of formulas (pV=nRT, then H m / t). The biogas context is authentic, but the models are named in the hints; acceptable at this level.
- The inquiry has only one prediction and reveals after the Core idea; add nothing, but check that option 2 feedback (185 kPa given away) stays hidden until commitment, as the test requires.

## Checked
- Read the diff, unit.md, inquiry.json, teacher.md, all nine tasks with parts, rubrics and hints, and the solutions of s1-s9 (sampled for diagram first and symbolic first).
- The new prediction (ennuste-mittari) gives the student a real choice before the calculation. Its distractors are real misconceptions (no leak means no change, proportional to kelvin on the gauge). Feedback names the repair, and the answer is revealed only after the Core idea.
- The W_k notation (work done by the gas) is now consistent in unit.md, the figure label, the inquiry and the solutions (hash d91e0876aece0fc7 includes the fix made during the review; the earlier hash c4f90d93510a1354 had W_g left in the figure, two inquiry tasks and two solutions).
- Numbers recomputed and correct: s1 (562 kPa, 21.2 kJ, 650 kPa), s2 (34.9 kg, 175 kW, 84 %), s3, s5 (25 g/mol), s6 (11.2 and 18.7 kPa), s7 (37 %, 2700 MW, 65 GWh, 11 K), s9 (1850 J, 0.103 mol, 1173 K). Points per task match teacher.md (15, 15, 20, 15, 15, 15, 15, 11, 14).
- Variety is good (graph and uncertainty, report critique, claim assessment, FBD with friction, real source from TVO, figure tasks). Workload fits a 75 min lesson plus homework.
- Not checked: the captures, the figures' visual quality and docs/coverage (not in the packet).

## Scores
Learning path 4/5, activities 4/5, Sovella task demand 4/5, rubrics 4/5, solutions 4/5, language 4/5
