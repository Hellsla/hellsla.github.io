VERDICT: FAIL
CONTENT-HASH: 696385b4534ab426

## Blocking
- content/fi-easy/FY5/fy5-1/inquiry.json (exp-1, `measure` and `question`) — the question asks the student to compute from the $d = 0{,}20\,\text{m}$ row the momentti the nut requires, but the same table has a column $M$ (Nm), and the readout under the simulation shows $M$. At the smallest opening force it already reads $30\,\text{Nm}$, so the answer is copied, not derived, and the constancy of $Fd$ is handed over. — Remove `M` from exp-1's `measure` and keep the live $M$ out of the readout during exp-1 (or until the question is answered). Fix together with fi.

## Polish
- inquiry.json (pred-2, exp-1) — momentti and voiman varsi are asked about before the Teoria stage defines them. — Add before pred-2: "Momentti kertoo, kuinka voimakkaasti voima kiertää kappaletta."
- inquiry.json (johtopaatos) — the core conclusion sits, with experiment 2, inside the closed "Lisää tutkittavaa" box. — Keep it on the core path.

## Checked
- Read the fi-easy packet from line 90 to the screenshot list (lesson, inquiry, exit ticket, sim-spec); captures: fi-easy contact sheets 1–2. Exercises not judged.
- Plain-language text keeps the physics: lever arm as shortest (perpendicular) distance, vaikutuskohta and otekohta are linked.
- Short sentences, concrete examples; glossary terms kept.
- The opening question is answered; predictions precede evidence and both experiments can refute them.
- Figures are legible at phone width, with the same labels as the text.
- Worked example is staged in seven steps.
- Check tasks, siirto and exit ticket test the core idea; solutions are followable.
