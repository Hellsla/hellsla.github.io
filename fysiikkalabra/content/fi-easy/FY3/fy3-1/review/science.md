VERDICT: PASS
CONTENT-HASH: acfb28b3b06af1d7

## Blocking
None.

## Polish
- inquiry.json:116 — the howto tells the student to follow the weight arrow, but at the 10 kg of exp-2 it is 0,7 px (Kuu), 1,7 px (Mars) and 4,4 px (Maa); the first two are drawn at the 3 px floor (sim.js:112), so Kuu and Mars look equal — add to the model text that the smallest arrows are drawn at a minimum length, or point the student to the bars at 10 kg.
- lesson.md:89 — "Kuun vuorovaikutus on heikompi" gives the interaction one party only — "Kuun ja astronautin välinen vuorovaikutus on heikompi".
- lesson.md:99 — "Juuri paino antaa sille kiihtyvyyden g" is correct and refers to FY4, but it touches the slot's limit (force is not treated as a cause of a change of motion) — do not extend it.
- lesson.md:14 and 33 — the first aria-label says each body's weight G is an arrow, but the right-hand arrow is the pair's total weight 2G; the second calls the points "mittauspistettä", though the text introduces them as an "if" example — "kappaleiden yhteinen paino 2G" and "pistettä".
- inquiry.json:421 — the check-3 criterion asks for G = mg, which the prompt does not name — add the formula to the prompt.

## Checked
- All inquiry, example, pause-box and exit-ticket numbers recomputed: all agree.
- numeric tasks: 72,7 N and 8,8 m/s², their mistake values (19,44; 117,72; 7,41; 0,114; 44,9), hints and solutions right; two significant figures justified.
- Every choice item: exactly one correct option, each distractor wrong, feedback physics and numbers right.
- Simulation run on the built page, 4 bodies × 1, 10, 30, 100 kg: G = mg in every state; stretch, arrow and bars in simState proportional to G; pointer agrees with the ruler.
- exp-1 locks the body and exp-2 the mass; simState supplies m, g and G; pred-1 and pred-2 values match.
- Graphs: force-extension and weight-mass lines and points recomputed from the pixels, to scale; g values and the 1 : 6 ratio right.
- forcemeter: x and 2x, G and 2G drawn 1 : 2; the scene's springs are compatible with 1 : 6 (no unloaded length shown).
- Hooke's condition ("ei venytetä liikaa"), surface g and Jupiter's cloud tops stated; mass and weight kept apart.
- Scope: no vectors or Newton's laws used.
