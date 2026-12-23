VERDICT: PASS
CONTENT-HASH: 70d244c03a1bdfe5

## Blocking
None.

## Polish
- inquiry.json:116 — the howto tells the student to follow the weight arrow, but at the 10 kg of exp-2 it is 2,4 px on Kuu (drawn at the 3 px floor, sim.js:112) and 5,4 px on Mars; under about 20 N the drawn length is not proportional — point the student to the pointer and the bars for the smallest weights.
- lesson.md:89 — "Kuun vuorovaikutus on heikompi" names only one party of the interaction — "Kuun ja astronautin välinen vuorovaikutus on heikompi".
- lesson.md:99 — "Juuri paino antaa sille kiihtyvyyden g" is correct and refers to FY4, but touches the slot's limit (force is not treated as the cause of a change of motion) — do not extend it.
- lesson.md:14 — the aria-label says each body's weight G is an arrow, but the right-hand arrow is the pair's total weight 2G — "kappaleiden yhteinen paino 2G".
- inquiry.json:417 — a check-3 criterion asks for G = mg, which the prompt does not name — add the formula to the prompt.

## Checked
- All inquiry, example, pause-box and exit-ticket numbers recomputed in one script: all agree.
- Numeric tasks: 72,7 N and 8,8 m/s², mistake values (19,44; 117,72; 7,41; 0,114; 44,9), hints and solutions right; two significant figures justified.
- Choice items: exactly one correct option each; distractors wrong, feedback physics and numbers right.
- Simulation run on the built page (same sim.js) at 10, 20, 30 kg Maa, 10 kg Kuu and Jupiter, 1 kg Kuu, 30 kg Jupiter: G = mg; stretch, arrow and bars proportional to G; pointer agrees with the 750 N ruler; 744 N fits the scale and canvas.
- exp-1 locks the body, exp-2 the mass; simState gives m, g and G; the suggested values lie in the 1–30 kg range and match the feedback of pred-1 and pred-2.
- Graphs force-extension and weight-mass recomputed from the coordinates: to scale.
- Forcemeter: x : 2x and G : 2G drawn 1 : 2; the scene's springs are compatible with 1 : 6 (unloaded length not shown).
- Conditions stated: spring not overstretched, g at the surface, Jupiter's cloud tops, constant g in the model.
- Mass, weight and force definitions agree across theory, summary, checks and exit ticket.
- Scope: no vectors or Newton's laws used.
