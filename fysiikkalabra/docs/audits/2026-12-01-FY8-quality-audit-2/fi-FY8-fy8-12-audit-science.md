VERDICT: PASS
CONTENT-HASH: bf9d8cb844f7a5a2

Quality audit (full, round 1), lesson and exercise set. Hashes at start and end: lesson `bf9d8cb844f7a5a2`, exercises `fb46aec0512cf1e0` (unchanged).

## Blocking

## Polish
- lesson.md:238 — Minor, B: "Leveässä säteessä … todellinen suoja päästää läpi hieman enemmän kuin yhtälö antaa." For Cs-137 the build-up after several half-value layers is far above "hieman" in water or concrete, and the table next to the sentence lists both. Fix: "…enemmän kuin yhtälö antaa, paksuissa vesi- ja betonisuojissa moninkertaisesti."
- lesson.md:61 — Minor, B: "W > ionisaatioenergia, koska osa energiasta kuluu … irronneiden elektronien liike-energiaksi". W already counts the ionisations made by the fast secondary electrons. Only excitation, and electrons too slow to ionise, make the difference. Fix: "…virittämiseen ja niin hitaiden elektronien liike-energiaksi, etteivät ne enää ionisoi."
- lesson.md:130 (figcaption) — Minor, B: "laskee … tapahtumia ja muuntaa niiden määrän annosnopeudeksi". The page itself says a GM tube does not measure energy, so the conversion only holds through a calibration for one kind of gamma radiation. Fix: add "kalibroinnin avulla, joka pätee tietylle gammasäteilylle".
- inquiry.json:64 (ennuste-1, correct option) — Minor: "beeta- ja alfalähteestä vain $4$ ja $9$ … satunnaisvaihtelun rajoissa taustasäteilyn tasoa". In the model alpha has T = 0 behind aluminium, so the 9 counts are background with mean 4. P(N ≥ 9) = 2,1 %, which is more than twice the 4 the prompt calls background ("selvästi enemmän kuin taustan"). Fix: say "alfalähteen $9$ pulssia on pelkkää taustaa, joka vaihtelee satunnaisesti (keskiarvo $4$)", or change the seed.
- exercises.json:166 / solutions.md:177 (L2-03), exercises.json:338 / solutions.md:541 (L2-09), exercises.json:471 (L3-06) — Minor (6, consistency): the stored answers 5.34, 141.4 and 3.978 do not match the rounded answers in the solutions (5,3 mm, 140, 4,0 MeV). The tolerances accept both values. Fix: store 5.3, 140 and 4.0, widening L2-09 to 0.03, or leave as is.

## Checked
- One script recomputed every exercise with my own formulas, CODATA h, c and e: all 21 numeric answers agree with the stored values within tolerance (L2-06 per-thickness 5,580/5,457/5,593/5,439/5,427; L3-04 12,32/11,87/11,89/11,93/11,93, c) 79,6 mm; L3-05 R = 16,4 s⁻¹, T = 0,3649, A = 2,997 kBq; L3-07 67,73 → 68 rounded up, which is the correct way for an "at most" limit). The ordering in L1-09 is A, B, E, C, D. The L2-08 ratios are 6,9·10⁵ and 6,9·10⁹. L3-06 has 2m_ec² = 1,022 MeV.
- Lesson numbers: 4762 → 4,7·10³ (rounded down), 1,6·10⁵ ion pairs, 1,2·10⁵, (1/2)³, the worked example 23,77 → 24 mm with checks 6,25 % / 3,1 %, siirto 5,568 % with mistakes 84,7 / 94,4 / 12,0, the visible band 1,72–3,26 eV, concrete/lead 7,1. The half-value table from the XCOM coefficients gives 5,50 / 11,99 / 34,4 / 39,1 / 80,9 mm.
- Simulation: sim.js matches the calc box, sim-spec and lesson-answers.py (mulberry32 seed, 6000 slots). The koe-1/2/3 values 5/550/577, 4/9/535, 590/332/175/89/57 come from the first count at each setting, and abort() resets k. The beta coefficient 6,6 cm²/g matches 17·E_max^-1,14, and the range 1,1 g/cm² is 4,1 mm of Al. Each experiment locks the other two parameters. simState gives `pulssit`. The model box states its limits (alpha losses in air, the GM tube counting every photon, no dead time, single-line sources).
- Figures `energia`, `vaimeneminen` and `tuntematon` are to scale (pixel check). The `jaljet`, `lapaisy` and `gm` images match their alt texts and the physics.
- Exactly one option is correct in kertaus, ennuste-1/2, virhe, tarkistus-1, L1-06, L1-08 and L2-07, and every distractor's feedback is right. The photon-interaction ranges (water 0,03/25 MeV, lead 0,5/5 MeV) agree with the L3-06 table. Scope fits the FY8 contents.

## Scores
- Dimension 1 (physics correctness): 5. Every number recomputes. The models, conditions and simulation are consistent. Three wordings need a condition.
- Dimension 6, physics of models and uncertainty: 5. The background is subtracted throughout, √N is used correctly (L2-05, L3-04 d), and model values are labelled.
- Severities: no Critical or Major findings. All five are Minor.
