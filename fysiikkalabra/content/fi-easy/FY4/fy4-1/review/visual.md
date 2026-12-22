VERDICT: PASS
CONTENT-HASH: 2ebb112280ea05d7

## Blocking
(none)

## Polish
- [Minor] inquiry.json check-3 criterion 4 — "Käytän yksiköitä oikein: matka ja siirtymä kilometreinä." is correct for the cyclist task. Since the displacement is zero, "matka kilometreinä ja siirtymä yksikön kanssa (0 km)" would be clearer. Optional.
- [Minor] fig 2-5 (Ennusta options) — Line A is orange and line B blue dashed, as in the simulation. At 390 px the labels A and B are small, but they are readable and set beside the line ends. No change needed.

## Checked
- Opened fy4-1-stage-ennusta-390-1 (the four option figures opt-b-steeper, opt-same, opt-b-gentler and the "A, B" figure), fy4-1-fig-3-390, fy4-1-sim-390, fy4-1-exp-exp-2-390-1 and fy4-1-stage-tarkista-390-2.
- Figures: A is now orange and B blue, the same as the simulation's carts and graph legend. Dashes still separate coincident lines, and the "A, B" label on the identical lines is clear. Axes carry LaTeX labels with units, and nothing is clipped. The colours cannot be confused with the force/velocity/acceleration convention, because they are cart identities.
- Koe 2 intro: "lähtee edempää kuin kärry A, eli suuremmasta paikan $x$ arvosta" reads fluently, and the sim shows C at 20 m, so text and picture agree. The math is LaTeX.
- The check-3 criterion renders fine in the tarkista stage. I did not open the other captures. They are unaffected by this diff.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 4
