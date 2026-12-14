VERDICT: FAIL
CONTENT-HASH: 8ce8c9c020a8223b

## Blocking
- content/en/FY4/fy4-17/lesson.md:291 — (B) The fourth misconception says the buoyant force equals the weight "only when the body is at rest in the liquid or floats". Read as "at rest in the liquid, so $F_\text{buoyancy} = G$", it contradicts the lesson's own string case ($T + F_\text{buoyancy} = G$, line 192, check-3), the rod (exp-1, exp-3) and the bottom ($N = G - F_\text{buoyancy}$, exp-2, exp-4). The Finnish line 292 is the same. — Add the condition: "…only when the body is at rest and no other force (a string, a rod or the bottom) acts on it, as for a floating body".

## Polish
- lesson.md:66 (figure ydin) — The sinking body has a large $\overline{v}$ but no resistance arrow, while the simulation draws $\overline{F}_\text{v}$ whenever the cube moves. — Say "just after release" for the left column too.
- lesson.md:161 — "fraction cannot be more than 1": it can equal 1. A body of equal density hovers fully submerged (the exit ticket's balloon). — Mention that case.
- sim.js readout before *Start* — It shows "at rest" with $\Sigma F = -4.41\,\text{N}$ and no holding force. — Say the cube is held until release.
- inquiry.json exp-1…4 `names`/`values` — "kuutio", "syvyys" and "vapautetaan" are untranslated (language; other reviewers).

## Checked
- One script recomputed the 41 values of lesson-answers.py and the inquiry feedback numbers (Hg 133 N, $N$ 66.5 N, iceberg 0.899, exp-3 4.91 N). All agree.
- Worked example (0.640; 6.40 cm), siirto (288 kg), check-2 (0.320 dm³), check-3 (2.65/0.981/1.67 N) and their mistake values are right. Each is solved symbolically first.
- Figure arrows are to scale (ydin 0.37 and 0.60, kaava 60 %, result 0.64).
- sim.js computes the buoyancy from the submerged volume. Its signs for $N$, the rod and the settled state are right, and its stated limits are honest.
- Each experiment varies only its parameter, and every measured key exists in `simState`.
- Exactly one correct option in each choice. Distractor feedback is right.
- Force diagrams: check-a…d each have one error. malli-lanka and the voimakuvio blocks match the equations.
- Scope (B 321) and the MAFY densities are right.
- The hash changed during the review (figures.json label "F_noste"→"F_buoyancy"). No physics impact.
