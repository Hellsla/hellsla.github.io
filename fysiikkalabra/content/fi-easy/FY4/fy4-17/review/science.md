VERDICT: PASS
CONTENT-HASH: 019aa76aff672f98

## Blocking

## Polish
- inquiry.json (`siirto`, prompt) — 282 kg holds when the load itself displaces no water — add "Kuorma on veden pinnan yläpuolella".
- inquiry.json (`kertaus`, second option's feedback) — "alapinnan päällä on enemmän vettä … korkeampi vesipatsas": directly above the bottom face is the cube; the conclusion is right — keep only "Alapinta on syvemmällä, joten siellä paine on suurempi".
- inquiry.json (`simulaatio`, howto) — "Lue ne siksi, kun kuutio on asettunut" does not say when to read — "Lue ne vasta, kun …".
- lesson.md (Arkhimedeen laki, last sentence) — "Se riippuu siitä, kuinka suuren tilavuuden kappale syrjäyttää" leaves out the liquid's density, which the formula and experiment 4 show — add "ja nesteen tiheydestä".
- exit-ticket.json (question 2) — the balloon's weight includes the gas inside — "pallon ja sen sisällä olevan kaasun paino".

## Checked
- Hash the same at the start and the end.
- Change in sim.js: only the horizontal place of the upward F_v arrow; length, direction and physics unchanged. It still ends at the bottom face, on the spot N uses; N and F_v never appear together (every frame of 28 runs).
- Lead sentence "Näet astian ja kuution voimakuvion" is true in both layouts.
- Browser at 1280 and 390 px, 180 held states each (5 materials × 3 liquids × 3 volumes × 4 depths): G, F_noste, F_p and share equal my own values.
- 14 released runs at each width: F_noste + F_v − G = ma and F_v = cv in every moving frame; settled F_noste, N and share right; no two labels overlap.
- Sinking force diagrams viewed (aluminium, steel; water, sea water, mercury): F_v up against v, clear of G and its label; F_v points down when the cube rises; break marks on shortened arrows.
- Recomputed: worked example (0,640; 6,40 cm), siirto (282 kg), check-2 (320 cm³), check-3 (2,65; 0,981; 1,67 N), person in air (0,89; 687 N), iceberg (0,90), steel in mercury (57,6 %; 133 N): agree.
- Text figures: arrow ratios (0,37; 1; 1,67) and submerged shares to scale; check-1 has one right diagram and one error in each other.
- Experiments: one varied parameter each, measured keys exist in simState; feedback numbers agree; model limits stated and match the code.
- Predictions and questions: exactly one correct option, distractors wrong, feedback physics right.
