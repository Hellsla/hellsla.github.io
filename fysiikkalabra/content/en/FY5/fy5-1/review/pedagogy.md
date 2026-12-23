VERDICT: FAIL
CONTENT-HASH: 427ed7a0afb16874

## Blocking
- content/en/FY5/fy5-1/inquiry.json (exp-1, `measure` and `question`) — the question asks the student to compute from the $d = 0.20\,\text{m}$ row the moment the nut requires, but the same table has a column $M$ (Nm), and the readout under the simulation shows $M$. At the smallest loosening force it already reads $30\,\text{Nm}$, so the answer is copied, not derived, and the constancy of $Fd$ is handed over. — Remove `M` from exp-1's `measure` and keep the live $M$ out of the readout during exp-1 (or until the question is answered).

## Polish
- inquiry.json (pred-2, exp-1) — "moment" and "lever arm" are asked about before the Theory stage defines them. — Add one plain sentence before pred-2 saying that the moment tells how strongly a force turns a body.
- inquiry.json (johtopaatos) — the core conclusion sits, with experiment 2, inside the closed "More to investigate" box, where it looks optional. — Keep the conclusion on the core path.
- assets/sims/fy5/fy5-1 — at 1280 px the fullscreen button covers the graph title "Attempts". — Move the title.

## Checked
- Read the whole en packet; captures: en contact sheets 1–2 and lab-1280. Exercises not judged.
- The opening question is answered by the experiments, conclusion model and theory; the slot goal is met and nothing extra.
- Predictions come before evidence, and both experiments can refute them; wrong options have their own repairs.
- Variables are locked sensibly.
- Figure labels are translated and legible at phone width.
- Worked example is staged in seven steps with a sanity check.
- Check tasks, siirto and exit ticket test the core idea; solutions are followable.
- English is clear and uses consistent terms (moment, lever arm, line of action).
