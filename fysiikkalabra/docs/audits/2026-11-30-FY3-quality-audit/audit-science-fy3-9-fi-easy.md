VERDICT: PASS
CONTENT-HASH: a9b2752b24995173
Mode: audit (full)

## Blocking

## Polish
- Minor (B) — content/fi-easy/FY3/fy3-9/lesson.md:12 — "Ne osuvat seinämiin kaksi kertaa niin usein": when the cylinder is shortened, the side walls get the same number of hits over half the area. The figure (piston and bottom) and check-1 ("Seinämän pinta-alaa kohti") are exact. — Write "osuvat seinämän jokaiseen neliösenttimetriin kaksi kertaa niin usein".
- Minor — content/fi-easy/FY3/fy3-9/inquiry.json:289 — the syringe table is invented example data, but it is labelled `"source": "simulated"` (source_note: "keksityt esimerkkiarvot"). — Use the example/invented source category.

## Checked
- One script recomputed every number of the inquiry, the worked example (V₂ = 1,036 l → 1,0 l), siirto (1,07 l; mistakes 2,1 and 0,00107), check-2 (120 kPa; 108 and 0,12), check-c2 (1,0999), kertaus (2020 N; 5,05 MN), the exit ticket (160 kPa), the syringe rows (pV 5040 against 5430, +7,7 %), pred-2 (60,2 ml; 0,171 ml/K = 1/293). All agree.
- The SVG geometry is identical to the English version: boyle-graphs is to scale at pV ≈ 2000 kPa·ml, and in absolute-zero V/T and p/T are constant through the origin.
- The physics is the same as the Finnish and English texts. Simplifying the language dropped no condition: the fixed amount of gas, "harva kaasu", kelvins, total pressure rather than gauge pressure, and the condensation before 0 K are all kept.
- The balloon caption is causally right ("Heliumia laitetaan vain pallon yläosaan. Kaasu laajenee, kun pallo nousee…").
- The sim (shared lessons/FY3/fy3-9/sim.js) implements pV/T = vakio. exp-1 and exp-2 lock the mode (and Tc), and the measured keys `p`, `constant`, `T`, `Vgas`, `VperT` exist in simState and the adapter.
- Each choice item has exactly one correct option. Each distractor's feedback repairs its misconception with right numbers.
- Model answers (johtopäätös, check-3) separate model values from data that only resembles measurements, and say that fast compression warms the air.
- The "Kaava" step is symbolic first, and the significant-figure reasons name the real limiting data.

## Scores
- 1 Physics and mathematical correctness: 4. Everything recomputes; one minor imprecision in the micro-model sentence.
- 6 Internal consistency (physics): 5. The text agrees with the Finnish and English versions, the sim boxes and the summary; the source label is the only slip.
- Findings: Critical 0, Major 0, Minor 2.
