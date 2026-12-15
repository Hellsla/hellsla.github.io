VERDICT: PASS
CONTENT-HASH: 9f0540c615249e39

## Blocking

## Polish
- lesson.md figure ydin, left column — The sinking body has a $\overline{v}$ arrow but no resistance arrow, while the sim draws $\overline{F}_\text{v}$ whenever the cube moves. — Say "just after release" there too.
- lesson.md "A floating body" — "the fraction cannot be more than $1$": it can equal 1, and an equal-density body hovers fully submerged (the exit ticket's balloon). — Mention that case.
- lesson.md Summary, first bullet (glossary *noste* too) — "the force a liquid or gas exerts on a body" also covers the resistance. — "the net force of the fluid's pressure".
- sim.js readout before *Start* — It shows "at rest" with $\Sigma F \ne 0$ and no holding force. — Say the cube is held until released.
- sim.js — Several canvas and readout strings are Finnish literals (language/i18n, for the other reviewers).

## Checked
- Round 1's blocking item is fixed. The misconception now states the condition "at rest and no other force (a string, a rod or the bottom)". It agrees with $T + F_\text{buoyancy} = G$, check-3 and exp-1…4.
- One script recomputed every number. All agree: G 4.41/26.5/9.00/76.5 N; buoyant force 9.81, 4.91 and 133 N (Hg); ratios 0.576 and 0.899; 9.81 kPa/m; example 0.640 and 6.40 cm; siirto 288 kg (2943 N); check-2 0.320 dm³; check-3 2.65/0.981/1.67 N; person 0.886 N vs 687 N.
- Arrows are to scale: ydin 0.37 and 0.60; kaava 60 %; the result figure 0.64.
- The solutions start from $\Sigma F = 0$ and the diagram and are symbolic first. Their rounding is justified.
- sim.js computes the buoyant force from the submerged volume, and the signs of $N$, $F_\text{p}$ and the drag are right. With ζ = 0.7 the ice and steel-in-Hg runs never submerge fully. The model box states its limits.
- Each experiment varies only its parameter (exp-1 at 15 cm is fully submerged), and every measured key is in `simState`.
- Exactly one correct option in each choice. All distractor feedback is right.
- Force diagrams: check-a…d have one error each, and malli-lanka matches $T + F_\text{buoyancy} = G$. Velocity and acceleration are not drawn as forces.
- Scope follows B 321, and the densities are MAFY's.
- The hash changed during the review (1bca141e → 9f0540c6). Only the $\overline{F}_\text{buoyancy}$ label positions changed (figures.py `lab=`), so there is no physics impact.
