VERDICT: PASS
CONTENT-HASH: 3b58db7f5cf560a8

## Blocking

## Polish
- lesson.md:64: "Jos noste on painoa pienempi, kappale uppoaa" holds for a fully submerged body; say so (carried over, still there).
- lesson.md:150: density is described with "painaa", although its unit is kg/m³; "kuinka suuri massa on tietyllä tilavuudella" would be exact (carried over, still there).

## Checked
- Delta only. The packet names the inquiry.json, lesson.md and figures.json changes without showing them; they were read from git (12467e4402 to HEAD).
- check-2 recomputed: 0,320 kg / 1000 kg/m³ = 320 cm³; above the surface 180 cm³; weight 3,139 N; share 64,0 %. Answer, unit, conversion 10⁶ and solution agree.
- check-2 mistakes 500, 180 and 0,32 (dm³ left unconverted) each match their feedback and lie outside the 2 % tolerance.
- siirto recomputed: buoyant force 2943 N, load 300 − 18,0 = 282 kg. Prompt, mistakes 300 and 18, diagram and solution agree; no 12,0 kg or 288 kg is left.
- lesson-answers.py has the same values.
- Key idea figure: the aluminium side 36 against wood 50 gives a volume ratio 0,373, so its buoyant force 37 against 100 for submerged wood is now to scale. F/G = 0,37 and the 60 % floating depth are right.
- The figure was rendered from the lesson's SVG without label typesetting: arrows and bodies checked, label placement not.
- Rest of the lesson and the simulation not reviewed again.
