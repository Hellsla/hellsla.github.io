VERDICT: PASS
CONTENT-HASH: 4afc69a4d84a0407

## Blocking

## Polish
- inquiry.json:337 — "Taulukossa mekaaninen energia lopussa on pienempi kuin alussa": the exp-3 table records only the final E_mek of each run, not the start value — compare the two rows (4,5 J without friction, 2,9 J with it).
- inquiry.json:508 — the energy of the jousipyssy's spring "riippuu vain jousen venymästä", but such a spring may be compressed as well as stretched — "venymästä tai puristumasta".
- lesson.md:231 — 4896 J + 16 677 J = 21 573 J is exact, so the sign is "=", not "≈".

## Checked
- The packet was older than the lesson (its hash 72715115889a4dcf). Compared with the current files: the only judged difference is the added sentence in the `johtopaatos` prompt (B 1069), which matches its fourth criterion. Judged on the current files.
- All 49 numbers of lesson-answers.py recomputed with own formulas; the ramp values by step-by-step integration of Newton II. All agree.
- Simulation run in the browser with ten settings covering exp-1 to exp-4: h_max 0,051 / 0,204 / 0,459 m; both ramps 0,459 m and 3,0 m/s; friction 0,378 m, 2,41 m/s, 2,91 J; E_k 2,25 / 4,5 / 9,0 J. E_mek never rises.
- Each experiment locks everything but its varied parameter, and simState gives the measured keys.
- Model limits are stated (point cart, straight ramp, no air resistance, μ = 0,10, zero level at the foot).
- v²/(2g) on the ramp and E_k = ½mv² follow correctly; E_p = mgh carries its condition (near the surface, constant g).
- Conservative force: both properties given; spring yes, friction and air resistance no. Theory, misconception, summary and check-1 agree. Conservation has its condition in the summary.
- Every choice has exactly one correct option; distractor feedback, numeric mistakes, hints and tolerances are right.
- Figures: hero (v/2 at ¾h), ramp (h : 4h, v : 2v), E_k graph, zero levels and the check-2 graph (0,50 kg) match their numbers.
- Worked example 21 573 J → 22 kJ; transfer 14,16 m → 14 m; exit ticket right.
