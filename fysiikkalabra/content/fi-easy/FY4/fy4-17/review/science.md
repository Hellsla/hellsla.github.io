VERDICT: PASS
CONTENT-HASH: 74c64be883195e14

## Blocking

## Polish
- inquiry.json (`siirto`, prompt) — 282 kg holds when the load itself displaces no water — add "Kuorma on veden pinnan yläpuolella".
- inquiry.json (`kertaus`, second option's feedback) — "alapinnan päällä on enemmän vettä … korkeampi vesipatsas": directly above the bottom face is the cube; the conclusion is right — keep only "Alapinta on syvemmällä, joten siellä paine on suurempi".
- inquiry.json (`simulaatio`) — howto "Lue ne siksi, kun kuutio on asettunut" does not say when to read — "Lue ne vasta, kun …"; on a phone the lead's "Vasemmalla … Oikealla" is above and below.
- lesson.md (Arkhimedeen laki, last sentence) — "Se riippuu siitä, kuinka suuren tilavuuden kappale syrjäyttää" leaves out the liquid's density, which the formula and experiment 4 show — add "ja nesteen tiheydestä".
- exit-ticket.json (question 2) — the balloon's weight includes the gas inside — "pallon ja sen sisällä olevan kaasun paino".

## Checked
- Hash the same at the start and the end.
- sim.js diff: only the phone panel height, body position, arrow scale and room; no force, motion or simState line changed; wide layout untouched.
- Browser at 360 and 390 px, 135 held states each (5 materials × 3 liquids × 3 volumes × 3 depths): G, F_noste and F_p equal my own values in all.
- Released runs at 390 px (pine, ice, aluminium, steel in water; steel in sea water and mercury): F_noste + N + F_v − G = ma during the run; settled G, F_noste, N and share right.
- Phone force diagrams viewed: directions, application points and sums right; steel in water and all mercury cases carry break marks where shortened; no arrow is cut and every label is readable (F_noste in mercury sits close to the lower edge).
- Recomputed: worked example (0,640; 6,40 cm), siirto (282 kg), check-2 (320 cm³), check-3 (2,65; 0,981; 1,67 N), person in air (0,89 N; 687 N), iceberg (0,90), steel in mercury (57,6 %; 133 N): agree.
- Experiments: one varied parameter each, measured keys exist in simState, submerged at 15 cm in experiment 1; feedback numbers agree.
- Model limits (drag, co-moving water, wide tank, no air buoyancy, shortened arrows) are stated and match the code.
- Text figures: arrow ratios and submerged shares to scale; check-1 has one right diagram and one error in each other.
- Predictions and questions: exactly one correct option, distractors wrong, feedback physics right.
