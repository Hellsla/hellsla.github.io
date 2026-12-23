VERDICT: FAIL
CONTENT-HASH: aa0d9e65b4251071

## Blocking
- assets/sims/fy7/fy7-5/sim.js:37, 44 — **A** — in "liikuta itse" the voltage uses a low-pass-filtered speed (0,15 s) but the flux uses the unfiltered position, so the graphs disagree. Mouse drag to x = 0,05 m, then held still (B = 0,20 T, N = 10): Φ stays at 1,00 mWb while e reads −48, −31, −20, −13, −8, −5 mV over about 0,35 s, a clear tail over a flat Φ(t). This contradicts the central claim (constant flux, zero voltage) and the goal of reading e from the slope of Φ(t). A full entry at 0,5 m/s gives ∫e dt = −13,7 mV·s, not −NΔΦ = −20 mV·s. The model box does not mention the filter. — Smooth the motion, not the voltage: move the coil at the smoothed speed (`hand.x += hand.v * dt`, clamped, settling at the target), or use the actual speed `step / dt`. Update the assertion expecting 38,6 mV (tests/sims/fy7-5.json:178). A sentence about the delay alone would leave the wrong graph.

## Polish
- inquiry.json:94, ennuste-vauhti, third option — "jännite kasvaa arvosta −20,0 mV arvoon −40,0 mV": the signed value falls. — "jännitteen suuruus kasvaa".
- sim.js:131 — in "liikuta itse" the slider still says "Käämin vauhti", though it only sets the arrow-key speed. — Say so in the howto.
- inquiry.json:197, criterion 3 — at 0,15 m/s the recorded values give −30,0 · 0,67 = −20,1 mV·s. — "likimain sama".
- lessons/FY7/fy7-5/lesson-answers.py:20 — v = 0,30 m/s is beyond the slider (0,20 m/s). — Use 0,05 and 0,15.

## Checked
- All lesson, inquiry and exit-ticket numbers recomputed: they match.
- Constant-speed run: −NBlv, 0, +NBlv, l : v and Φ = Bl² are right in the code.
- koe-1 isolates v, koe-2 isolates N; a locked control forces the constant-speed run.
- Hand mode in steady motion reaches the right voltage and sign; at rest wholly inside, e = 0.
- Graph figure is to scale (0,5/1,5/2,5/3,5 s, 2,0 mWb, ±20 mV).
- Rod figure: the electron's magnetic force points down, lower end negative, E down, F_s up.
- Flux figure: 5, 3 and 0 field lines through the loop.
- Each choice item has exactly one correct option.
- Conditions of Φ = BA and e = vBl, and average versus instantaneous voltage, are stated; scope is within FY7.
