VERDICT: PASS
CONTENT-HASH: 6e6d92f72ce9b25e

## Blocking

## Polish
- inquiry.json:529 — the load's own displacement is not mentioned; 282 kg holds when the load stays above the water — add "kuorma pysyy veden pinnan yläpuolella".
- lesson.md:200 and 337 — "kelluu vain, jos tiheys on pienempi" excludes the limit case that the transfer task (inquiry.json:529) calls floating (boat just fully submerged, mean density equal to water's) — say "osittain upoksissa" in the condition, or name the limit case.
- exit-ticket.json:7 — "pallon paino" does not say that the gas inside is included, as lesson.md does for the helium balloon — write "pallon ja sen sisällä olevan kaasun paino".
- lesson.md, figure "hero" — about 22 % of the iceberg's drawn area is above the surface, while the exit ticket says about 10 % — draw a smaller tip at the next figure edit.

## Checked
- Reason for the review: commit 7402dc49601 changes only the setup of the jumped-cube assertion (steps the sim instead of waiting for frames); its expression, expected value and tolerance are unchanged, so the check is not weaker.
- All numbers of the lesson, inquiry, exit ticket and worked example recomputed with own formulas; all agree.
- Simulation in the browser: 10 held and 36 released cases (30 with 1,0 dm³ in all material and liquid pairs, 6 with other volumes); settled G, F_noste and submerged share equal the theory.
- Experiments 1–4: the initial states isolate the varied parameter and give the values the feedback quotes.
- Sim model: buoyancy from the submerged volume, no drag above the liquid, N and F_p signs right; the limits (added mass, wide tank, damping, air) are stated.
- Figures noste, ydin, kaava, esimerkki, esimerkki-tulos: arrow lengths and submerged shares match the stated densities and depths.
- Force diagrams: check-1 options rendered (one correct, one error each); check-3 model figure read from its generator (T 1,67 N, F_noste 0,981 N, G 2,65 N).
- Predictions, checks and experiment questions: one correct option each, feedback physics right.
- Mechanism (pressure difference), displaced-liquid argument, equation of motion at release and depth independence carry their conditions.
- Scope: within the FY4 slot (liquids, air, floating, partly submerged).
