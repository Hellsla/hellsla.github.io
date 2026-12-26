VERDICT: FAIL
CONTENT-HASH: aad9b369e1714d2c

## Blocking
- inquiry.json:548 (siirto, Muunnokset) — A: "SI-yksiköissä eli perusyksiköissä" defines SI units as base units, but the data are in kg, m³ and kg/m³; m³ and kg/m³ are derived units, as FY1 *(fy1-2)* and the glossary say — delete "eli perusyksiköissä".

## Polish
- inquiry.json:37 — "alapinnan päällä on enemmän vettä … korkeampi vesipatsas": the cube, not only water, is above its bottom face; the conclusion is right — keep only "Alapinta on syvemmällä, joten siellä paine on suurempi".
- inquiry.json:529 — 282 kg holds when the load itself displaces no water — add "Kuorma on veden pinnan yläpuolella".
- lesson.md:98 — "Se riippuu siitä, kuinka suuren tilavuuden kappale syrjäyttää" leaves out the liquid's density, which the formula and experiment 4 have — add "ja nesteen tiheydestä".
- lesson.md:101 (and the summary) — "Jos noste on painoa pienempi, kappale uppoaa" is about a fully submerged body; a partly submerged one sinks only until it floats — add "kokonaan veden alla oleva".
- exit-ticket.json:7 — the balloon's weight must include the gas inside — "pallon ja sen sisällä olevan kaasun paino".

## Checked
- Worked example, siirto (282 kg), check-2 (320 cm³), check-3 (T = 1,67 N), the person in air and the iceberg share recomputed with own formulas: they agree.
- sim.js run in a browser at the settings of experiments 1–4: G, F_noste, F_p, N, V_syrj and share equal the numbers in the feedback and model answers.
- Releases from 30 cm depth, other volumes and mercury also settle at the density ratio.
- Changed arrow scaling (fitArrows): for steel at rest the drawn upward arrows still add up to G, shortened arrows have a break mark, and the Käyttöohje says how to read them.
- Each experiment varies one parameter and locks the others; every measured key exists in simState.
- Model limits (drag, co-moving water, wide tank, no air buoyancy) are stated and match the code.
- Figures noste, ydin, kaava and esimerkki-tulos: arrow ratios and submerged shares are to scale.
- Check-1: one right diagram, one error in each of the others, feedback right.
- Force diagrams: directions, names, points of application and equations agree; no third-law pairs; velocity and acceleration are not drawn as forces.
- Buoyancy's cause, independence of depth and the F_noste = G condition agree in theory, misconceptions, summary and feedback.
