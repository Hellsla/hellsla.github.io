VERDICT: PASS
CONTENT-HASH: fbe5e8ad28f64439

## Blocking

## Polish
- assets/sims/fy4/fy4-8/sim.js:1084–1086 — the new far hills on the horizon reach about 4 m on the scene's scale and sit behind the 0–5 m part of the pole and the lower ramps. They are pale and do not hide the track, so the heights are still read off the pole. — if a student ever reads the horizon as a height, lower `base` to about 1–1.5 m.
- assets/sims/fy4/fy4-8/sim.js:1165 — `bar()` now skips any bar shorter than 0.5 px, and it also skips a negative length that the old `p.rect` would have drawn. In this model that never happens (F ≥ 0, so W ≤ 0, and E_p, E_k, E_mek ≥ 0 with the zero level at the floor). — add a comment in case W > 0 is ever added.
- inquiry.json pred-3, feedback of the "kaarevalla radalla" option (carried over from the previous review) — "Pidempi rinne on myös loivempi": the 21 m arc starts at about 58° at h = 10 m, which is steeper than the 45° ramp. It is gentler only on average. — write "keskimäärin loivempi".
- lesson.md:260 (carried over) — "kokonaisvoiman työ on $\Sigma F\, s$" is right only when ΣF is the component in the direction of motion. — refer back to the sign convention of W = F s.

## Checked
- The whole packet: course goals and scope, slot, glossary, check results, lesson.md, inquiry.json, lesson-answers.py, exit-ticket.json, sim-spec.md, the full sim.js and the guardrails. I also read `git diff origin/main...HEAD -- sim.js`: only the drawing in scene() (sky, hills, supports, rail, car, arrow) and in energy() changed. geo, step (RK4, a = −g·dy/du − F/m), restart, the controls, the adapter, simState and the readout texts are unchanged.
- The bars keep one scale k = (zero − top)/E_mek0, with W drawn down from zero and clipped at `bot`. The zero line is now redrawn over the bars' feet. The E_mek0 dashed line is unchanged.
- The arrow keeps its tangent direction and its length rule (∝ |v|, at least 10 px), and its head is at most 0.75 of the length, so a short arrow still points the right way. The car stays tilted along the track, with its wheels on the rail.
- Screenshots sim-t50-1280 and sim-t50-390 were taken after the change. In both the readout agrees with the bars: E_k + E_p = E_mek = 39,24 kJ at the dashed line, and v_pohja = 14,01 m/s.
- One script recomputed every number with my own formulas: for the sim, mgh1 − F(L1 + 2B + L2) = mgh2 with L = R·acos(1 − h/R) or h/sin45°; the lesson's numbers directly.
  - F = 100 / 200 / 300 N: h2 8,79 / 7,66 / 6,60 m; s 47,4 / 45,9 / 44,5 m; ΔE_mek = −F s = −4,74 / −9,19 / −13,36 kJ.
  - Straight track, F = 200 N: h2 8,37 m.
  - v_pohja = 14,0 m/s for every mass and both tracks.
  - Worked example −645 J, 9,90 m/s, 41 %, 27 N; siirto 4,852 m/s and its mistakes; virhe 4,17 / 6,44 / 5,42 m/s; check-2 14,69 m/s and its mistakes; hook 28,0 m/s.
  - All match lesson-answers.py, the feedback and the model answers.
- Every choice item has exactly one correct option, and each distractor's feedback gives the right physics. exp-1, exp-2 and exp-3 each lock the other three parameters, and simState gives vpohja, h2, s and dEm.
- Figures: "palkit" is to scale as it says (160 − 64 = 96 px). "laakso" says it is not to scale.
- Definitions, conditions and causality follow the guardrails: the normal force does no work, losses become internal energy (no "lämmöksi"), and conservation is stated only when resistance is neglected.
- Hash fbe5e8ad28f64439 at the start and at the end.
