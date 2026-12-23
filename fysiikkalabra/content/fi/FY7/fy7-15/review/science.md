VERDICT: PASS
CONTENT-HASH: 668d611950c01d8e

## Blocking

## Polish
- inquiry.json:7 — the goal "selittämään heijastuneen valon polarisaation avulla … miten näytöt ja 3D-lasit toimivat" ties displays and 3D glasses to reflected light; they work with polarising films (the theory says so) — attach "reflected light" to the sunglasses only (also in `contribution`).
- lesson.md:156 — water and wet asphalt are given as examples of an "eriste"; lake water conducts somewhat. Correct for the reflection of light, but a short "valon heijastumisessa eristeen tavoin käyttäytyvä" would avoid the wrong picture.
- assets/sims/fy7/fy7-15/sim.js:19 — with two polarisers the readout "angle between the transmission axes" is |θ3 − θ1|, so θ3 = 180° reads 180° although the axes coincide (cos² = 1,000 is right) — show min(d, 180° − d).
- lessons/FY7/fy7-15/lesson-answers.py:39 — the comment says the slope is "≈ 359 lx"; the code gives 360,7 lx — correct the comment.

## Checked
- One script recomputed every number: 0,75/0,50/0,25; Brewster 53,1° and 56,3°, α2 = 36,9°; example 281,8 → 282 W/m²; koe-1 50/46,7/37,5/12,5/0 %; koe-2 0/9,4/12,5/9,4/0 %; `virhe` 25 W/m²; `siirto` 2,128 m; laser 2,066 mW; all mistake values.
- `sovitus`: least squares gives A = 360,7 lx, B = 14,6 lx, ΔA = 2,4 lx; (361 ± 2) lx is right.
- Simulation run in the preview in this language, five settings: crossed 0,0 %, 0-45-90 12,5 %, 30-60-120 9,4 %, parallel 50,0 %, 70-100 37,5 %.
- The crossed case now draws no beam, wave or spot after P3 (the earlier polish item is fixed).
- koe-1 and koe-2 lock the right parameters, and simState gives i1, i2 and i3.
- Each choice task has exactly one correct option, and the feedback's reasons and numbers are right.
- Worked example and numeric solutions: symbolic first, justified rounding, real checks.
- Theory, summary, misconception, model answers and exit ticket agree: halving at any angle, Malus only for polarised light, reflected light polarised parallel to the surface, refracted light partly polarised, metals excepted.
- Figures: Brewster angles and right angle to scale, dots and arrows correct, components at 35°, option graphs match their options.
- Scope: qualitative core path; Malus and Brewster are marked as extension.
