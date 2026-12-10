VERDICT: PASS
CONTENT-HASH: e0518edd92ad5453

## Blocking

## Polish
- lesson.md:172 (`ydin`, the *uppoaa* column; figures.py:121): the moving aluminium cube has a long v arrow, but only G and F_noste are drawn and the caption gives no condition. Line 299 and the *nousee* caption state the release-moment condition, so this is not an error. Shorten v or add "heti vapautuksen jälkeen".
- lesson.md:150 (hero iceberg): 78 % of the drawn area is below the surface, but the exit ticket says about 90 %. Draw about 90 % below if the proportion is meant.

## Checked
- The round-2 items are fixed:
  - the mean density is defined with the hull's whole volume, air spaces included;
  - the `kertaus` cause is depth;
  - line 299 adds the release-moment condition;
  - the *kelluu* column is drawn 60 % submerged.
- My own script recomputed every number:
  - G 4,41 / 9,00 / 26,5 / 76,5 N, F_noste 9,81 N (133 N in mercury), F_p −5,40 N, 57,6 %, 89,9 %;
  - the worked example 0,640 and 6,40 cm, siirto 288 kg, check-2 0,320 dm³, check-3 2,65 / 0,981 / 1,67 N, the person 0,886 N.
  
  All agree with lesson-answers.py and the text.
- The sim's own rounding gives 4,91 N at a depth of 5 cm and 9,81 N at 10 and 20 cm (run in node).
- The figures are to scale: `ydin` (0,369 and 1,667), `kaava` (60 %) and `esimerkki-tulos` (64 %).
- check-1: in options a–d, each wrong figure has one error, as its `wrong=` says. In `malli-lanka`, T + F_noste = G, with F_noste the shortest arrow. The check-3 criteria match the task.
- Predictions and experiments 1–4: each has exactly one correct option, and the distractor feedback is right. Each setup locks everything but the varied parameter. simState gives every measured key at those values.
- sim.js:
  - the buoyancy comes from the submerged height only;
  - a floating cube is snapped to equilibrium at the end of a run;
  - on the bottom, N = G − F_noste;
  - the drag acts against v;
  - the model box states the model's limits.
- Theory:
  - the mechanism is the pressure difference, stated for a liquid at rest;
  - the helium balloon under the ceiling has the ceiling's N pointing down;
  - the scope is FY4 (B 321).
