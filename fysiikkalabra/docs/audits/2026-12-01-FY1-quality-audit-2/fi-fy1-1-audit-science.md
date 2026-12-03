VERDICT: PASS
CONTENT-HASH: 0b14d45a02a7a7b2

## Blocking

## Polish
- content/fi/FY1/fy1-1/lesson.md:201 — Minor (B-like, definitions): `$120\,\text{AU}$` and `$2000$–$100\,000\,\text{AU}$` use the astronomical unit, which this first chapter never defines (only the sim's Mallin oletukset names "astronominen yksikkö"). Evidence: no other occurrence of AU in lesson.md. Fix: add "(astronominen yksikkö, Maan ja Auringon keskietäisyys, noin $1{,}5\cdot10^{11}\,\text{m}$)" at first use.
- content/fi/FY1/fy1-1/inquiry.json:196 (exp-2, correct option's feedback) — Minor: "jokainen seuraava rakenne on useita suuruusluokkia edellistä suurempi" reads the table rows Maa → Aurinko → Neptunuksen rata → Linnunrata as nested structures, but the Sun is not a structure containing the Earth and Maa → Aurinko is only 2 orders. Fix: "Taulukon mukaan Neptunuksen radasta Linnunrataan on kahdeksan suuruusluokkaa."
- content/fi/FY1/fy1-1/lesson.md:159 (atom-stadium aria-label) — Minor: the label pairs 200 m / 5 mm (ratio 4·10⁴) with "atomi 10⁻¹⁰ m, ydin 10⁻¹⁵ m" (ratio 10⁵, pea 2 mm). Within the text's stated 10⁻¹⁵–10⁻¹⁴ m range, so not wrong. Fix: "ytimen noin 10⁻¹⁵–10⁻¹⁴ metriä", as in the text.
- inquiry.json `calc` vs sim-spec.md/sim.js header — Minor: the visibility limit is "noin 1/1000" in calc and "noin 1/2000" in the spec. Recomputed: fadeIn reaches a = 0,5 at S ≈ 0,47 px, which is d/W ≈ 8,5·10⁻⁴, so calc is right. Fix: make the spec say 1/1000 too (not student-facing).

## Checked
- I recomputed every number in one script: H atom/proton 6,47·10⁴ and Δn = 5; Sun/neutron star 5,79·10⁴ and the inverse mistake 1,73·10⁻⁵; Earth's diameter 12 732 km and its mistakes 40 000, 6366 and 111; midpoint −4; 42 and 62 orders of magnitude; Sun/Earth 109 (about 1,3·10⁶ Earths); 4 ly = 3,8·10¹⁶ m; e²/Gm_p² = 1,2·10³⁶.
- Sgr A* horizon diameter from 4,3·10⁶ M☉ is 2,54·10¹⁰ m. The neutron star (20–25 km, over 1 M☉), heliopause (120 AU = 1,8·10¹³ m), Oort cloud and 93 Gly = 8,8·10²⁶ m are all right.
- The three axis figures, scale-axis (11,8 px per decade) and object-types (26 px per decade), are to scale: every point is within 0,05 decades. The ladder and cosmic-address figures' values are right.
- sim.js: kohdeExp = round(log₁₀ m) uses the same √10 boundary as the lesson's "noin 3" rule. The initial states L = −9, 7,7 and 27,5 give water, Earth and the universe as the nearest object, as the intros say (mainObj offset −0,572). Hair n = −4 and Neptune n = 13 (radius and diameter both). The 43 object sizes are plausible.
- Predictions: exactly one correct option in each, and every distractor's feedback is right (10 orders atom–human; 4 orders Neptune–Proxima).
- tunnista, vuorovaikutukset, virhe, check-1, check-c2: exactly one correct option, the feedback physics is right, K-40 β⁻ is weak.
- The explanations of the four interactions, why gravity dominates (neutrality), the observable versus the whole universe and the black hole's far field are correct and stay inside the scope note.
- The worked example follows the seven steps, symbolic first, with 2 significant figures as justified. The exit ticket agrees with the theory.

## Scores
- Dimension 1 (physics accuracy): 5. I found no error or missing condition; every magnitude checks out.
- Dimension 6, physics consistency: 4. The theory, inquiry, sim and figures agree. There are small slips: an undefined AU, the nesting wording in one feedback and an aria ratio.
