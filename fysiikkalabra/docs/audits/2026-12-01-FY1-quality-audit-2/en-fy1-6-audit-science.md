VERDICT: PASS
CONTENT-HASH: c0491df37fb81267

## Blocking

## Polish
- content/en/FY1/fy1-6/inquiry.json:339 (activity `data`, solution, Answer step) — Minor. The solution says "The measured points deviate from the line by about $0.1\,\text{m/s}$", so the slope is uncertain by "about $0.2\,\text{m/s}^2$". The table's residuals from $v = 9.81t$ are +0.019, +0.038, −0.043, −0.024 and −0.005 m/s (at most 0.04 m/s), and the fit through the origin gives 9.78 m/s². Fix: write "by at most about $0.04\,\text{m/s}$" and give an uncertainty of about $0.1\,\text{m/s}^2$, or remove the uncertainty sentence.
- content/en/FY1/fy1-6/lesson.md:43 — Minor (C). "All objects fall with the same acceleration regardless of their mass" leaves out "at the same place". This is acceptable at FY1 level and is not a finding to fix unless the text is edited anyway.

## Checked
- Recomputed every lesson and inquiry number with my own formulas in one script; all agree with lesson-answers.py: the retrieval item 1.4/1.3 = 1.08 and its distractors 1.82, 0.93 and 2.7; the Moon fall time of 1.31 s fits the 1.4 m drop; exp-1 gives 9.81; the data slope is 9.8; siirto 11.1 and its mistakes 29.4, 22.2 and 3.7; check-2 3.058 and its mistakes 11.0, 30 and 0.327; the worked example 14.715 m/s = 52.97 km/h; exit ticket 4.86 and the ratio 6.06.
- Air model in sim.js: dv/dt = g − (K/m)v² with v = v_T tanh(gt/v_T). At 4.0 s it gives 10.51 m/s for 0.1 kg and 37.52 m/s for 10 kg, matching the conclusion's model answer (10.5 and 37.5). Every speed stays below gt, so exp-3's correct option holds.
- Experiments: the locked parameters isolate t or m_B. simState gives vA and vB. The slider steps (t 0.5 s, m 0.1 kg) reach every suggested value. The 0–80 m scale holds the 78.5 m vacuum fall.
- The free-fall figure is to scale (86 px per 10 m; the fall distances 0, 4.9, 19.6 and 44.1 m are in the ratio 1:4:9). The vt-graph points and the slope triangle are on scale. The same-fall gaps are in the ratio 1:4. The data graph points match the table.
- Every prediction, experiment, find-the-error and check option: exactly one is correct, and each distractor's feedback names the real error.
- The formula section is named after its law. Δv = aΔt is stated with its condition (constant acceleration). v = gt holds from rest without air resistance. Theory, summary, misconception box, sim boxes and model answers agree with each other.
- Scope stays inside FY1 (no forces: the reason is deferred to the forces chapters).

## Scores
- Dimension 1 (scientific correctness): 5. No errors. The models, conditions and numbers are verified.
- Dimension 6, physics consistency: 5. The theory, inquiry, sim and exit ticket say the same thing.
