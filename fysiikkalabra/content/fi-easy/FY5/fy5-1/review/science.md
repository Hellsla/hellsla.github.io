VERDICT: PASS
CONTENT-HASH: 7cc14387a7ff3cfe

## Blocking

## Polish
- inquiry.json:simulaatio.model — "Kaikki kulmat $0^\circ$–$180^\circ$ kiertävät mutteria aukeamissuuntaan" does not hold at the end points: at $0^\circ$ and $180^\circ$ the arm and the moment are zero (the sim draws no moment arrow there). — Say "Kulmat $0^\circ$ ja $180^\circ$ välillä kiertävät mutteria aukeamissuuntaan; päätekulmilla momentti on nolla."
- inquiry.json:check-2.solution (Järkevyys) — "Käsien voimat kiertävät pyörää yhdessä vastapäivään" can read as if both hands turn it counterclockwise, but they turn it in opposite directions. — Say "Yhdessä käsien voimien kokonaismomentti kiertää pyörää vastapäivään."
- lesson.md:Kaava "Vinon voiman varsi" — "Kun $\alpha = 90^\circ$ … momentti on suurin" assumes the same $F$ and $d$, which is clear from the context (C). You could add "samalla voimalla ja otekohdalla".

## Checked
- I recomputed every number in one script with my own formulas, and it agrees with lesson-answers.py: the worked example $76{,}1\,\text{Nm} < 80\,\text{Nm}$ (perpendicular pull $84\,\text{Nm}$), pred-1 and exp-1 $F = 30\,\text{Nm}/d$ (300, 200, 150, 100 N), the exp-1 numeric answer $30\,\text{Nm}$ and its mistakes 150 and 750, the pred-2 and exp-2 moments (80, 69, 57, 40, 40 Nm; the rusty $60\,\text{Nm}$ nut opens at $90^\circ$ and $60^\circ$ and not at $45^\circ$, $30^\circ$ or $150^\circ$), kertaus 589 N, virhe 10, 17 and 125, siirto $135{,}3\,\text{Nm}$ and its mistakes 176.6, 113.5 and 270.5, check-2 $1{,}9\,\text{Nm}$ (mistakes 7.6 and −1.9), exit ticket 20 and 25 Nm.
- Definitions (arm, line of action, axis, moment, sign convention) match the glossary. The difference between Nm and J (perpendicular distance versus displacement along the force) is explained correctly.
- The condition on "alkaa kiertyä" (at rest, fixed axis) is stated in the theory and in the summary. There are no rotational dynamics and no ω, so the lesson stays inside the FY5 scope.
- $r = d\sin\alpha$: the triangle in figures 3 and 5 is right. The angle α in the triangle at the grip point is the vertical angle of α between the force and the handle's extension. The $60^\circ$ drawing is plausible.
- Sim: r = d sin α, M = F r, opens when M ≥ M0 (30/60 Nm, hidden, with a 1e-6 margin, so the threshold rows open on the slider grid). Positive α turns the handle counterclockwise, which is the real opening direction of a right-hand thread. simState carries F, d, alpha, r, M, tulos and mutteri. Setting the controls clears tulos.
- Experiment setups: exp-1 locks the nut and α, varies d, and the student searches for F. exp-2 locks the nut, F and d and varies α. Both isolate the varied parameter.
- Exactly one correct option in kertaus, pred-1, pred-2, the exp-2 question, virhe and check-1, and each distractor's feedback says correctly why it is wrong.
- The siirto weight arm is horizontal, $d\cos 40^\circ$, and the $\sin 130^\circ$ cross-check is right. The worked example is solved symbolically before the numbers, with two significant figures because of $0{,}35\,\text{m}$.
- The model answers of johtopaatos and check-3 and the exit-ticket answers agree with the theory.
- Content hash at the start and at the end: 7cc14387a7ff3cfe, unchanged.
