VERDICT: PASS
CONTENT-HASH: d5dfa77c807d160e

## Blocking

## Polish
- inquiry.json koe-3 solution, Järkevyys — "kaksi täyttä huippua ja vähän päälle": with T = 2,20 s the 0–5 s window holds three peaks (0,55, 2,75, 4,95 s) but 2,27 oscillations — write "kaksi täyttä värähdystä ja vähän päälle".
- lesson.md figure `ympyra` — while animating, the labels $A$, $x$, $2\pi t/T$ and the dashed height line are hidden in every keyframe, though the text and aria-label rely on them; for the visual reviewer.

## Checked
- Definitions (periodic vs oscillatory motion, equilibrium, signed displacement, A vs 2A, T as same place and direction, f = 1/T, Hz) agree across theory, summary, glossary, checks and exit ticket.
- Conditions stated: undamped, sinusoidal (spring; pendulum at small swings), t = 0 at the upward crossing, radians; GA Pro mapping B = 2π/T, D, C correct.
- One script recomputed every number with my own formulas: Esimerkki 2,0 cm (degrees 0,18 cm), siirto 3,804 cm and mistakes 0,0877 / −3,80 / 8,0, Etsi virhe 1,1 Hz, tarkistus 2 0,556 Hz (1,11; 0,185; 0,81 m pendulum), tarkistus 3 0,800 s, 1,25 Hz, 0,378–0,482 m, kertaus and exit 2,0 Hz; all match lesson-answers.py.
- Sim data regenerated independently: koe 1 d = 1,85 / 0,13 / 3,70 cm; koe 2 N = 6, 3, f = 1,25, 0,625 Hz; koe 3 best A = 8,5 cm, T = 2,20 s, d = 0,127 cm, with d = 0,89 / 0,84 cm at 2,15 / 2,25 s, so the answer is unambiguous.
- Experiments isolate their parameter (koe 1 locks T = 1,60 s, koe 2 locks A = 6,0 cm); slider grids reach every named value; simState gives d, N, f, A.
- sim.js implements the calc box exactly (model, mean |residual|, N = ⌊5/T⌋, f = 1/T); one scale for weight and graph on wide screens; values called model values.
- Each prediction and choice item has exactly one correct option; distractor feedback is right; option figures match captions.
- Figures to scale: kuvaaja (4 cm, 0,8 s, arrows placed right), sovitus (points ±3,1 cm, 3T = 3,6 s), osat and ympyra keyframes sinusoidal and consistent.
- Vaihe (C = π/2 at release from an extreme) and C ≈ 0 in tarkistus 3 are right.
- Scope inside FY5 central content; no ω; harmonic force deferred explicitly.
