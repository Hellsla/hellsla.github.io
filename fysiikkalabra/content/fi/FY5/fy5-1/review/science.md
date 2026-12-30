VERDICT: PASS
CONTENT-HASH: 8f6304fbae49cbf9

## Blocking

## Polish
- inquiry.json:36 (kertaus, feedback "60 N") — "Massa 60 kg kertoo aineen määrän" can be read as the quantity ainemäärä — e.g. "Massa on kappaleen ominaisuus, jonka yksikkö on kilogramma".
- inquiry.json:180 (exp-1, solution, Järkevyys) — "Muiltakin riveiltä saadaan sama tulo" is exact only for d = 0,10–0,30 m; the 10 N slider steps give 31,5 Nm at 0,35 m (90 N) and 32 Nm at 0,40 m (80 N) — write "likimain sama tulo", as the conclusion's criterion already does ("noin 30 Nm").
- inquiry.json:379 (check-1, feedback "5 cm") — "Nolla se on vain, kun vaikutussuora kulkee saranoiden kautta": a force parallel to the hinge axis also has zero moment about it; harmless here, as every option's force is perpendicular to the axis — drop "vain".

## Checked
- Definitions: moment, arm, line of action, sign rule and ΣM agree in theory, summary, goals, feedback, sim boxes and exit ticket.
- All numbers recomputed with my own formulas; lesson-answers.py agrees on every one compared.
- Worked example: 76,1 Nm < 80 Nm, perpendicular 84 Nm; symbolic first, rounding justified.
- Transfer 135,3 Nm (mistakes 176,6; 113,5; 270,5) and check 2 1,9 Nm (7,6; −1,9) right.
- Simulation run in the browser, tight nut: opens at 300, 200, 150, 120, 100 N for d = 0,10–0,30 m, and stays shut 10 N below each.
- Rusty nut, 200 N at 0,40 m: M = 0, 40, 56,6, 69,3, 80, 40, 0 Nm at 0, 30, 45, 60, 90, 150, 180°; opens only at 60° and 90°.
- Experiments isolate d and α; experiment 1 hides M in the readout; the model box states the limits (axis fixed, wrench's weight ignored, turning is only a picture).
- Sim picture at 150°: arm perpendicular to the line of action, push drawn towards the grip, moment counterclockwise.
- Figures: hero turns the nut counterclockwise (opening), F3 passes through the hinge, arm, angle and sign figures right.
- Choice items: exactly one right option each; the distractors are wrong and their feedback is right, apart from the wording under Polish.
