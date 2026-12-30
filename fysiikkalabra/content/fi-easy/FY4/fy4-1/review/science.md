VERDICT: PASS
CONTENT-HASH: f9ed59543ac4c9fc

## Blocking

## Polish
- inquiry.json:428, `virhe`, option "Ajat on vähennetty väärin päin" — swapping only the times, (30 − 12) m / (2,0 − 8,0) s, also gives −3,0 m/s, so a student who tests the option gets the right number. It is still wrong by Δt = t₂ − t₁, and the feedback says so — add to the feedback that both differences are taken as end minus start.
- inquiry.json:541, `check-3` model answer, "Pyöräilijän kuvaajassa on nouseva osa matkalla kauppaan ja laskeva osa paluumatkalla." — the hook's cyclist also stops to buy milk — add the horizontal part (v = 0) between them.
- inquiry.json:458, `siirto`, feedback for 50: "alkupaikka on noin $-11\,\text{m}$" — the solution gets exactly −11 m from the same data — drop "noin".
- lesson.md:241, Yleinen virhekäsitys, "Kappale voi olla toista edellä ja liikkua silti hitaammin." — "edellä" depends on the direction of motion (guardrails, Motion graphs) — add "kun molemmat liikkuvat positiiviseen suuntaan".

## Checked
- One script, own formulas: 4,0 and −3,0 m/s; 39 m; 13 m; 2,5 m/s and 170 m; 15 km/h; path 16 m; every listed mistake value. All agree with lesson-answers.py and the texts.
- Robot data: least-squares slope 1,494 ± 0,029 m/s, intercept 4,10 m, line at 10 s 19,0 m; the text's 1,49 ± 0,03 m/s, 4,1 m and reading 19 m hold.
- Simulation run in the fi-easy preview through its adapter, cases 1–4 at t = 0, 4, 6, 10 s: positions and paths match all feedback; A and D meet at 6 s, 12 m; case 4 ends at x = 0 with path 16 m.
- Experiments 1–3: tapaus locked, only t varied; simState holds t, xA and x2, and a row takes time and positions from the same state.
- Model limits (constant velocity, full speed at once, no friction, case 4 the exception) are stated in the sim's model box.
- Predictions, choices and checks: exactly one correct option each; the feedback's physics is right.
- Figures viewed: displacement, jogger, robot and cart E graphs match their numbers; the four option graphs show what their texts say.
- Displacement/path and average velocity/average speed are kept apart in theory, retrieval, case 4, summary and exit ticket.
- Worked example and numeric solutions: symbols first, units, rounding reason and a real reasonableness check.
- Scope: uniform motion only; the FY1 change of symbol from s to x is explained.
