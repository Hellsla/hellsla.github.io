VERDICT: PASS
CONTENT-HASH: fd90cede507ec5a0

## Blocking

## Polish
- inquiry.json:37 — "alapinnan päällä on enemmän vettä … korkeampi vesipatsas": the cube itself is above its bottom face, not water; the conclusion is right — keep only "alapinta on syvemmällä, joten siellä paine on suurempi".
- inquiry.json:529 — 282 kg holds when the load itself displaces no water — add "Kuorma on veden pinnan yläpuolella".
- lesson.md:98 — "Se riippuu siitä, kuinka suuren tilavuuden kappale syrjäyttää" leaves out the liquid's density, which the formula and experiment 4 have — add "ja nesteen tiheydestä".
- lesson.md:101 (and the summary) — "Jos noste on painoa pienempi, kappale uppoaa" is about a fully submerged body; a partly submerged one sinks only until it floats — add "kokonaan veden alla oleva".
- inquiry.json:631 — "Kuviossa ei ole … vettä voimineen" can be read as forbidding the buoyant force, which comes from the water — "eikä vettä".

## Checked
- Both earlier Blocking items are corrected: the resistance is "voima, jolla neste jarruttaa liikettä", and density is the mass of one cubic metre.
- Worked example, siirto, check-2, check-3, all feedback numbers, the person in air and the exit ticket recomputed with own formulas: they agree.
- Current sim.js run in a browser at the settings of experiments 1–4: G, F_noste, F_p, N, V_syrj and share give the numbers in the feedback and model answers (4,905 N shows as 4,91 N).
- Own integration of the equation of motion ends at 45,0 %, 91,7 % and on the bottom, as the simulation does.
- Each experiment varies one parameter and locks the others; every measured key exists in simState.
- The packet notes a removed or loosened simulation assertion. I did not open the test file; the simulation's behaviour was checked by running it.
- Figure noste: arrow lengths are linear in depth, and F_noste = F_ala − F_ylä.
- Figures ydin and kaava: force ratios 0,37, 1 and 1,67 and the 60 % depth are to scale.
- Check-1: one right diagram, one error in each of the others, feedback right.
- Force diagrams: directions, names, points of application and equations agree; no third-law pairs; velocity and acceleration are not drawn as forces.
