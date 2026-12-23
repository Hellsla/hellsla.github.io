VERDICT: FAIL
CONTENT-HASH: 5767fa6a6a7c2b9f

## Blocking
- content/fi/FY5/fy5-1/inquiry.json (exp-1, `measure` and `question`) — the question asks the student to compute from the $d = 0{,}20\,\text{m}$ row the momentti the nut requires, but the same table has a column $M$ (Nm), and the readout under the simulation shows $M$. At the smallest opening force it already reads $30\,\text{Nm}$, so the answer is copied, not derived, and the idea that $Fd$ is constant is handed over. — Remove `M` from exp-1's `measure` and keep the live $M$ out of the readout during exp-1 (or until the question is answered), so that the student computes $Fd$ row by row.

## Polish
- inquiry.json (pred-2, exp-1) — momentti and voiman varsi are asked about before the Teoria stage defines them, and the lesson has no prerequisite for them. — Add one plain sentence before pred-2 ("momentti kertoo, kuinka voimakkaasti voima kiertää; $M = Fr$ tarkennetaan teoriassa").
- inquiry.json (johtopaatos) — in the captures the core conclusion sits inside the closed "Lisää tutkittavaa" box, where it looks optional. — Keep it on the core path.
- assets/sims/fy5/fy5-1 — at 1280 px the fullscreen button covers the graph title "Yritykset" (lab-1280). — Move the title left or down.

## Checked
- Read the whole fi packet; captures: contact sheets 1–3, sim-390, fig-2, fig-3, lab-1280, theory-1280-1. Exercises not judged.
- The opening question is answered by the experiments, conclusion model and theory; the slot goal is met and nothing extra.
- Predictions come before evidence, and exp-1 and exp-2 can refute them; wrong options get their own repairs.
- Variables are locked sensibly in both experiments.
- Figures (ovi, varsi, suunta, kulma) are legible at 360 px and sit by their text.
- Worked example is staged in seven steps with a sanity check.
- Siirto, check tasks and exit ticket test the core idea; solutions are followable.
- Finnish and glossary terms are correct.
