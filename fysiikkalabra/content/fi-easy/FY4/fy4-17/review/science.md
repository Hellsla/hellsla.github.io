VERDICT: PASS
CONTENT-HASH: 94363f4067335893

## Blocking

## Polish
- inquiry.json:530 (siirto) — 282 kg holds when the load itself displaces no water — add "Kuorma on veden pinnan yläpuolella".
- inquiry.json:37 — "alapinnan päällä on enemmän vettä … korkeampi vesipatsas": the cube, not only water, is above its bottom face; the conclusion is right — keep only "Alapinta on syvemmällä, joten siellä paine on suurempi".
- lesson.md:98 — "Se riippuu siitä, kuinka suuren tilavuuden kappale syrjäyttää" leaves out the liquid's density, which the formula and experiment 4 have — add "ja nesteen tiheydestä".
- lesson.md:101, 340 — "Jos noste on painoa pienempi, kappale uppoaa" is about a fully submerged body; a partly submerged one may sink only until it floats — add "kokonaan veden alla oleva".
- exit-ticket.json:7 — the balloon's weight must include the gas inside — "pallon ja sen sisällä olevan kaasun paino".

## Checked
- The previous blocking item ("SI-yksiköissä eli perusyksiköissä") is corrected.
- Worked example (0,640; 6,40 cm), siirto (282 kg), check-2 (320 cm³), check-3 (T = 1,67 N), the person in air and the iceberg share recomputed with own formulas: they agree.
- sim.js run in a browser at the settings of experiments 1–4: G, F_noste, F_p, N, V_syrj and the share equal the numbers in the feedback and model answers.
- A release from 30 cm in mercury and 2,0 dm³ steel in water settle at the right share and N = G − F_noste.
- Shortened arrows (steel in water and in mercury at rest): F_noste + N equals G as drawn, G = F_noste when floating, break marks shown and explained in the Käyttöohje; no text now claims one common scale.
- Each experiment varies one parameter and locks the others; every measured key exists in simState.
- Model limits (drag, co-moving water, wide tank, no air buoyancy) are stated and match the code.
- Figures noste, ydin, kaava and esimerkki-tulos: arrow ratios and submerged shares are to scale.
- Check-1: one right diagram, one error in each of the others, feedback right; check-3's model diagram has T + F_noste = G to scale.
- Buoyancy's cause, independence of depth and the F_noste = G condition agree in theory, misconceptions, summary and feedback.
