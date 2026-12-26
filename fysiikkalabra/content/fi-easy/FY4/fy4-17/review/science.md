VERDICT: PASS
CONTENT-HASH: d61aa01846a18e69

## Blocking

## Polish
- inquiry.json (`siirto`, prompt) — 282 kg holds when the load itself displaces no water — add "Kuorma on veden pinnan yläpuolella".
- inquiry.json (`kertaus`, second option's feedback) — "alapinnan päällä on enemmän vettä … korkeampi vesipatsas": directly above the bottom face is the cube; the conclusion is right — keep only "Alapinta on syvemmällä, joten siellä paine on suurempi".
- inquiry.json (`simulaatio`, howto) — "Lue ne siksi, kun kuutio on asettunut" does not say when to read — "Lue ne vasta, kun kuutio on asettunut".
- lesson.md (Arkhimedeen laki, last sentence) — "Se riippuu siitä, kuinka suuren tilavuuden kappale syrjäyttää" leaves out the liquid's density, which the formula and experiment 4 show — add "ja nesteen tiheydestä".
- exit-ticket.json (question 2) — the balloon's weight includes the gas inside — "pallon ja sen sisällä olevan kaasun paino".

## Checked
- Hash the same at the start and the end.
- Previous Blocking item: `prior` item 3 now says "kumoavat toisensa eli kokonaisvoima on nolla", true for any number of forces; the only "yhtä suuret ja vastakkaiset" left in the lesson text is about the side forces on the cube, where it is right.
- Recomputed with own formulas: worked example (0,640; 6,40 cm), siirto (282 kg), check-2 (320 cm³), check-3 (2,65; 0,981; 1,67 N), person in air (0,89 N; 687 N), iceberg (0,90): agree.
- G, F_noste, F_p, N and share for all 5 materials × 3 liquids: every number in the feedback and model answers of experiments 1–4 agrees.
- The simulation's equation of motion re-implemented and run for all materials, liquids, volumes and three release depths: every run settles before 8 s at the density ratio or on the bottom (this round no browser run; code read).
- Experiments: one varied parameter each, measured keys exist in simState, submerged at 15 cm in experiment 1.
- Model limits (drag, co-moving water, wide tank, no air buoyancy) are stated and match the code.
- Figures noste, ydin, kaava, esimerkki, esimerkki-tulos: arrow ratios and submerged shares to scale.
- Check-1 captures: one right diagram, one error in each other, feedback right; check-3's equation follows from its model forces.
- Predictions and experiment questions: exactly one correct option, distractors wrong, feedback physics right.
