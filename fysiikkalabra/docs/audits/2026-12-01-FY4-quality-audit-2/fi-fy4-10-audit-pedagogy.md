VERDICT: PASS
CONTENT-HASH: b8482498f955dae5

## Blocking
(none)

## Polish
1. inquiry.json `exp-3` / `pred-3` (both optional) — the explosion is used in the core path (`siirto`, exit ticket, Esimerkki-free tasks) but only the optional experiment investigates it, and `exp-3` has no `question`. A student who skips it meets the explosion first in the theory text. Fix: give `exp-3` a one-choice question (equal and opposite momenta, lighter part faster), or move `pred-3` into the core path.
2. lesson.md "Vastaus alun kysymykseen" — the step "korottamalla ensimmäinen ehto toiseen potenssiin ja vähentämällä toinen ehto" jumps for a 17-year-old. Fix: show the two lines, $(v_1'+v_2')^2 = v^2$ minus $v_1'^2+v_2'^2 = v^2$, in a short display so the $2v_1'v_2'=0$ step can be followed.
3. inquiry.json `pred-2` — distractors 2 and 3 can be dismissed from the prompt alone (the energy statement rules out half-energy; a rebound contradicts the momentum direction), so the prediction is reached by elimination rather than argued. Fix: add a distractor such as "vaunu 1 jatkaa hitaammin ja vaunu 2 liikkuu hitaammin kuin vaunu 1 ennen", which needs the two conservation laws together.
4. inquiry.json `check-1` — the answer repeats the "Yleinen virhekäsitys" paragraph almost word for word, so it tests recall. Fix: change the situation (for example, a ball bouncing back from a wall) so the student applies the idea.
5. lesson.md Esimerkki stage "Periaate" — one paragraph holds system choice, the sign convention, the external forces and the collision type. Fix: split it into two short paragraphs (system and direction; why momentum is conserved and what kind of collision it is).

## Checked
- Path: the prerequisites (impulse, kinetic energy) are retrieved in `prior` and `kertaus`; the hook question is answered at the end of Ydinajatus; the slot's goals are covered and 2-D collisions are absent.
- Prediction 1 and prediction 2 can be refuted: I recomputed the model values (v' = 0,40/0,30/0,24; v1' = 0,20/0/−0,12 and v2' = 0,80/0,60/0,48; p = 0,240 on every row); the option feedback agrees with them.
- Variable control: tilanne, m1, v1 and v2 are locked, and only m2 varies. In the 390 px and 1280 px captures the sim, its readout (Ennen/Jälkeen/Nyt) and the momentum and energy bars are legible.
- No premature disclosure: the answers stay in feedback and the theory comes after Tutki. The reveal is gated on `min` 2 rows.
- The worked example has seven stages with one step each. Its numbers (38,3 kJ to 32,5 kJ, 15 %) are correct and it does not repeat any task.
- `siirto`: the three mistake values (2,4, 0,706, 5,76) are real misconceptions. The solutions have all seven parts and the principle is explained.
- The exit ticket tests the condition for conservation and the explosion. The `check-3` criteria are observable and match the question.
- Finnish and units: no wrong term; vectors and number+unit are in LaTeX.
- Phone: the 390 px captures show no clipping. The type-comparison figure is small but legible.
- Workload: the core path is one lesson; the extras are optional.

## Scores
2. Conceptual clarity: 4 — the Newton's-third-law derivation is clear, and the energy and momentum roles are kept apart; the elimination step in the billiard answer jumps (Polish 2, Minor).
3. Pedagogical effectiveness: 4 — predict, measure, explain, apply; the explosion rests on an optional experiment (Polish 1, Minor).
4. Exercise quality and variety: 4 — error-finding, a transfer task and conceptual checks with real mistakes; check-1 mostly recalls (Polish 4, Minor).
5. YO readiness: 4 — signed velocities, the system and the condition are explicit in every solution.
6. Experimental reasoning: 4 — only m2 varies and the model values are labelled as such; prediction 2 is guessable by elimination (Polish 3, Minor).
All findings Minor; none Critical or Major.
