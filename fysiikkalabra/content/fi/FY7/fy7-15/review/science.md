VERDICT: FAIL
CONTENT-HASH: 01e8d9ae27aeb324

## Blocking
- inquiry.json:278 — **A** (`johtopaatos`, model answer): "Intensiteetti ei pienentynyt tasaisesti: ensimmäisellä 30°:lla se pieneni vain neljänneksen, mutta viimeisellä 30°:lla kaiken loput." The two drops are equal: 50,0 → 37,5 % and 12,5 → 0 %, both 12,5 percentage points. The evidence given does not show an uneven decrease, and it suggests that the fall is fastest near 90°, where cos²θ flattens out. The steepest part is the middle: 37,5 → 12,5 %, 25 points. — Compare equal steps from the same table: "ensimmäisellä 30°:lla se pieneni 12,5 prosenttiyksikköä, seuraavalla 30°:lla 25 ja viimeisellä 30°:lla taas 12,5" (number with unit in LaTeX; same correction in the translations if they have the sentence).

## Polish
- inquiry.json:94 and :282 — "aluksi hitaasti ja sitten nopeammin" leaves out that the decrease slows again near 90°, as the option's own graph shows. Add "ja lopussa taas hitaammin", in line with the blocking fix; also lesson.md:199.
- assets/sims/fy7/fy7-15/sim.js:19 — with two polarisers the readout "Läpäisysuuntien välinen kulma" is |θ3 − θ1|, so θ3 = 180° reads 180° although the axes coincide (cos² = 1,000 is right). Show min(d, 180° − d).
- lessons/FY7/fy7-15/lesson-answers.py:39 — the comment says "≈ 359 lx"; the code gives 360,7 lx.

## Checked
- Every number recomputed in one script: cos² values, Brewster 53,1°/56,3°, α2 36,9°, example 281,8 → 282 W/m², `virhe` 25 W/m², `siirto` 2,128 m, laser 2,066 mW, all mistake values.
- `sovitus`: least squares gives A = 360,7 lx, B = 14,6 lx, ΔA = 2,4 lx; the figure's points and line agree.
- Simulation run in the preview, eight settings: 46,7; 0; 50; 37,5 % with two; 12,5; 9,4; 0; 9,4 % with three. All follow the model; ideal polarisers and the drawing's limits are stated.
- koe-1 and koe-2 lock the right parameters; simState gives i1, i2, i3.
- Choice tasks: exactly one correct option each; distractors wrong, feedback numbers right.
- Worked example and numeric solutions: symbolic first, rounding justified, real checks.
- Figures: components, Brewster right angle, dots and arrows, glare, option graphs and cos² graph correct.
- Theory, summary, misconception, 3D and sunglasses answers and exit ticket agree; metals excepted.
- Scope: qualitative core; Malus and Brewster marked as extension.
