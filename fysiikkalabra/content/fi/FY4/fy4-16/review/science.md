VERDICT: PASS
CONTENT-HASH: d02f844e398e4009

## Blocking

## Polish

## Checked
- Mode: delta. The packet does not print the inquiry.json change, so it was read with git diff: the hook text and the `siirto` task. The rest of the lesson was not reviewed again.
- `siirto` recomputed from the task text (78.0 kg, 20.0 to 5.0 m/s, 40 m): mgh = 30.607 kJ, kinetic part 14.625 kJ, sum 45.232 kJ; answer 45 kJ, two significant figures as in 5.0 m/s and 40 m.
- Mistake values: 30.607, 14.625, 15.982 kJ and 45 232 J; each feedback names the right error, and none falls within the tolerance of the answer.
- Mean drag 1130.8 N = 1.48 G, so "about 1.5 times the weight" and the upward acceleration (4.69 m/s²) are right.
- Diagram rendered: G 765.2 N from the centre, drag 1130.8 N from the top surface, acceleration up and velocity down beside the body.
- The energy principle is the right tool: the drag is not constant and not given.
- Hook: the removed sentence gave part of the answer away; what is left is true (equal horizontal distance from the top, h/μ) and agrees with the theory and the table.
- lesson-answers.py computes the same values; no old 60 m value is left in `siirto`.
- Hash the same at the start and the end.
