VERDICT: FAIL
CONTENT-HASH: 953c44163dabd88f

## Blocking
- lesson.md:230 — A (definition): "nesteen vastus eli neste, joka jarruttaa liikettä, on vielä nolla" says that the resistance is the liquid. It is a force, and the liquid is not zero. The Finnish original has no such gloss — fix: "nesteen vastus eli voima, jolla neste jarruttaa liikettä, on vielä nolla".
- lesson.md:187 — A (definition): density "kertoo, kuinka paljon nesteen tai kaasun tietty tilavuus painaa (kg/m³)". Density is mass per volume. On this page "painaa" also means the weight in newtons (line 175: 1,0 dm³ "vettä painaa, eli noin 9,8 N"), so the student meets two meanings beside the formula that turns mass into weight with g. Earlier Polish, raised for this contradiction — fix: "Tiheys kertoo, kuinka suuri on yhden kuutiometrin massa (kg/m³)".

## Polish
- inquiry.json:529 — the 282 kg holds when the load itself displaces no water; add "Kuorma on veden pinnan yläpuolella".
- inquiry.json:37 — "alapinnan päällä on enemmän vettä": the cube is directly above its bottom face; "alapinta on syvemmällä" is enough.
- inquiry.json:631 — "Kuviossa ei ole … vettä voimineen" can be read as forbidding the buoyant force, which is a force from the water; say "eikä vettä".
- exit-ticket.json:9 — "pallon paino" should include the gas inside, as the lesson's helium balloon does.
- lesson.md "Uppoaa, kelluu tai nousee" — "Jos noste on painoa pienempi, kappale uppoaa" is about a fully submerged body; a partly submerged one may sink only until it floats.

## Checked
- All numbers of the worked example, siirto, check-2, check-3, feedback and exit ticket recomputed with own formulas: they agree.
- Simulation run in the browser at the settings of experiments 1–4: G, F_noste, F_p, N, V_syrj and share match the feedback and tables.
- Own integration of the equation of motion gives the same end states; the resistance is zero above the liquid.
- Simulation assertions: the recent changes in git add cases and tighten tolerances.
- Each experiment varies one parameter and locks the others; the measured keys exist.
- Figure noste: arrow lengths are linear in depth, and F_noste = F_ala − F_ylä.
- Figures ydin, kaava, esimerkki and esimerkki-tulos: force ratios 0,37, 1 and 1,67 and depths 60 % and 64 % are to scale.
- Check-1 options: one right diagram, one error in each of the others, feedback right.
- Force diagrams: directions, names, points of application and equations agree; no third-law pairs.
