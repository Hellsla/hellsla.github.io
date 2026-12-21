VERDICT: FAIL
CONTENT-HASH: ef373dd34d9993c8

## Blocking
1. **A**, `tasks.json`, fy6-k7 c, text: "sisäenergiaksi eli lämmöksi". The Finnish text has only "sisäenergiaksi"; the added gloss says internal energy and heat are the same thing. `docs/physics-guardrails.md` forbids this exact phrase, and the solution of the same part correctly says the energy "siirtyy lämpönä ympäristöön". Fix: delete "eli lämmöksi", or add the sentence "Sisäenergia siirtyy lämpönä ympäristöön."
2. **B**, `tasks.json`, fy6-k7 d, text: "Suojajänniteraja on jännite, jota pienempi jännite on yleensä vaaraton." This added safety statement is not in the Finnish text. It is true only for the electric shock risk in ordinary dry conditions, and neither condition is stated. As written it calls the $51\,\text{V}$ battery generally harmless, against the part's own solution and rubric (short circuit, arc, burns; bare terminals are not safe to touch). Fix, for example: "Suojajänniteraja on jännite, jota pienempi jännite ei yleensä aiheuta vaarallista sähköiskua kuivissa oloissa."

## Polish
- fy6-k6 e, last criterion: "varaus on jakautunut pallon ympärillä joka suunnassa samalla tavalla". The charge is on the ball, not around it. Better: "varaus on jakautunut pallossa samalla tavalla joka suuntaan keskipisteestä katsottuna".
- fy6-k7 d, solution (same in the Finnish): "voi vapauttaa sen" overstates that one tool releases all $10\,\text{kWh}$; "suuren osan siitä" is accurate.

## Checked
- Compared with `content/fi/FY6/koe` by script: every number, answer, unit, tolerance, point value, correct-option index and option text in `tasks.json` is identical. In `solutions.md` the numbers, units, operators and exponents are identical part by part.
- Read every reworded sentence against the Finnish: no ratio, proportionality, comparison or causal direction is reversed (k1 c, d, g, h; k4 b; k5 c, d; k6 b, d, e; k7 c, e).
- Recomputed the calculated answers of k1–k7 from the task data with my own formulas; all agree with the solutions and answers.py, including the exact solution of $P = (E - RI)\,I$ ($467\,\text{A}$, $874\,\text{W}$, $109\,\text{W}$).
- Osa 1: each item has exactly one correct option, and every explanation is right.
- Other added glosses are acceptable at this level.
- Safety content in the k7 d and e solutions and rubrics is complete.
- `figures.json`: the alternative texts keep all values, directions and positions. Rendered figures were not viewed.
- Rubrics sum to the parts' points; tasks total 20, 4 × 15 and 2 × 20 p. Scope unchanged.
- Hash the same at the start and the end.
