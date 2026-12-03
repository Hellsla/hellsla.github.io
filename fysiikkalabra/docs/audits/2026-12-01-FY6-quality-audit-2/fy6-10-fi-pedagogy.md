VERDICT: FAIL
CONTENT-HASH: ae1c92122e8dcf22

## Blocking
- **Critical** — lesson.md `## Yleinen virhekäsitys`, 1st paragraph: "kummankin varauksen kaksinkertaistaminen kaksinkertaistaa saman voiman" is wrong. Both charges doubled makes the product 4x, so the force is 4x (the exit ticket's own Q2 says the product quadruples). The misconception box teaches the exact error that the lesson's prediction 2 refutes. Fix: "toisen varauksen kaksinkertaistaminen kaksinkertaistaa saman voiman, ja kummankin nelinkertaistaa sen".
- **Major** — inquiry.json (`learn` 3, "kuvailemaan pistevarauksen sähkökenttää kenttäviivojen avulla") and slot goal "pistevarauksen kenttä kvalitatiivisesti": no activity has the student act on field lines. Prediction, experiments, checks and exit ticket never ask the student to draw, choose or read a field line, and the sim's *Kenttäviivat* toggle is mentioned only in `howto`. The goal is read, not practised. Fix: add a short optional choice or an experiment step ("kytke kenttäviivat, vaihda $q_2$:n merkki; mihin suuntaan voima osoittaa pisteessä P?"), or drop the goal from `learn`.

## Polish
- **Major** — workload. Charge, conservation, three charging modes, influenssi, polarisation, current, field, Coulomb, superposition, 3 predictions, 2 experiments, example, error item, transfer, 3 checks and exit ticket is clearly more than one hour. Fix: move the superposition and sähkövirta passages out of the core path or mark prediction 2 / koe-2 optional.
- **Minor** — ennuste-3, Daniel's feedback ("pallo irtoaa helposti, kun varaus purkautuu kosteuden vuoksi") does not repair the "tahmea" idea. Fix: say that a neutral wall cannot be sticky by charge-free means because the same balloon does not stick without rubbing, and send the student back to the polarisation picture.
- **Minor** — Miksi line and hook say the wall has "ei sähkövarausta"; the wall holds charges, it is neutral. Fix: "varaukseton (neutraali) seinä".
- **Minor** — worked example stage "Kaava ratkaistuna" only restates the law; nothing is solved. Fix: rename "Kaava" or merge into Periaate.
- **Minor** — "Hankaamalla varatun ilmapallon varaus" is ambiguous. Fix: "Hankaamalla varatun ilmapallon varaus on tyypillisesti…".

## Checked
- Prerequisites fy6-1 and Newton III; the opening question is answered only after commitment (ennuste-3 gated on Teoria).
- Predictions 1 and 2 have misconception-based distractors, and feedback quotes model values as model values.
- Experiments lock the right parameters. Koe-1's numeric item (16x) is solvable from the student's table.
- The sim only computes F = kq₁q₂/r², so the experiments confirm the formula and do not let the result emerge (inherent; exercise L2-05 has measured-style data).
- Tarkista: the graph item (30 nC) checks out; the influenssi explain criteria are observable. The exit ticket tests the core idea.
- Finnish is clean. No captures were provided, so figures and phone use were judged from aria-labels only.

## Scores
- 2 Conceptual clarity: 3 — good model, but the misconception box states a wrong force law.
- 3 Pedagogical effectiveness: 3 — sound prediction→evidence flow, overloaded and field goal unpractised.
- 4 Exercise quality and variety (exit ticket, checks, transfer): 4 — varied, misconception-based feedback, solutions complete.
- 5 YO readiness: 4 — graph reading, unit conversion and error-spotting present.
- 6 Experimental reasoning: 3 — clear controlled variables, but the sim confirms the formula and there is no measurement-uncertainty idea.
