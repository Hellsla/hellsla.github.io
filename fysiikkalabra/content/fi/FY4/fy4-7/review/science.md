VERDICT: PASS
CONTENT-HASH: 0f8604ec10211f03

## Blocking

## Polish
- assets/sims/fy4/fy4-7/sim.js:1186 — the wheels now visibly roll without slipping, while the model (sim.js:1038, inquiry `model` box) is a point cart, and "pieni kitka" is a sliding-friction force μN. A watchful student may ask where the wheels' rotational energy and rolling friction are. This is a C-level simplification and the model box already says "pistemäinen", so no change is needed. Optionally add "(pyörien pyörimistä ei oteta huomioon)" to the model box.

## Checked
- Read the whole packet: course goals and scope, slot, glossary, check results, lesson.md, inquiry.json, lesson-answers.py, exit-ticket.json, sim-spec.md, full sim.js, the screenshot list and the guardrails; ran `git diff origin/main...HEAD -- assets/sims/fy4/fy4-7/sim.js` on the source file.
- The diff only touches drawing: wall, skirting, floor and ramp gradients, shadows, cart gloss, the new arrow head and bar gradients. `model()`, `state()`, the energies, `window.simState` keys, the adapter, controls and texts are byte-identical.
- Velocity arrow: the shaft plus head length is `Lv = |v|·kv`, so it stays proportional to the speed, the tip lies exactly at the old end point (the old head overshot by 2 px), and the head shrinks for a short vector. Its direction follows the sign of v.
- Wheel spin: `rot = s·L.S/(5.5·sc)` matches the drawn radius (p5 `circle` takes a diameter of 11·sc), and the spin direction is correct for motion up the ramp in the rotated frame.
- Bars: drawn only when wider than 0.5 px, with the same `X(e)` clamp at 0 as before. The E_mek start marker and the labels are unchanged.
- I recomputed all lesson-answers.py numbers in one script with my own formulas (hook, retrieval and distractors, exp-1…4 through an independent ramp model, friction run 0.378 m / 2.41 m/s / 2.91 J, zero-level 8.8/3.9/4.9/−3.9 J, worked example 21 573 J → 22 kJ, Etsi virhe, siirto 9.83 m and its mistakes, check-2, exit ratio). All agree.
- Figures: E_k graph pixels (2.0 J, 8.0 J), the zero-level figure at 150 px/m for both heights, the hero's 3/4 h at v/2, and the ramp figure's v→h, 2v→4h.
- The predictions each have exactly one correct option, and the distractor feedback gives the right physics and model values. The experiments lock everything except the varied parameter, and simState provides hmax, Ek0, vback and Emek.
- Screenshots fy4-7-sim-1280.png and fy4-7-exp-exp-3-390-1.png: the new drawing shows nothing misleading (scale, labels and arrow are readable).
- Hash 0f8604ec10211f03 was the same at start and end.
