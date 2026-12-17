VERDICT: PASS
CONTENT-HASH: 0e0ed5e1c4d5d225

## Blocking

## Polish
- assets/sims/fy4/fy4-1/sim.js:984 — at exactly $t = 10\,\text{s}$ (the end of the run) the velocity arrows still show the last velocity (E: −2 m/s to the left in case 4), although the motion has ended there. This was already so before this change and no task depends on it; if wanted, draw no arrow when `tau >= T`.
- assets/sims/fy4/fy4-1/sim.js:1119 — the arrow is scaled at 14 px per m/s while the track is 10.8 px per m, so the arrow is not a displacement per second on the ruler. No text says it is, so this is fine; keep it that way, or say "length ∝ speed" in the howto.

## Checked
- The commit caf8e49 diff: `pos`, `vel`, `path`, `CASES`, `CART_A`, the time stepping, the adapter and `window.simState` keys and values are unchanged. Only drawing changed, plus the decimal sign taken from the page language (point on the en page).
- The new drawing is consistent with the model: wheel turn = x·(px/m)/5.5 px, so the wheels roll without slipping and turn backwards for D and for E on the way back. The speed streaks are behind the cart, proportional to |v|, and absent when v = 0 (E for 4–6 s). Arrow direction is the sign of v.
- Captures before and after (390 c3 t6, 1280 c4 t10): D and A meet at (6 s; 12 m). E's graph goes 0 → 8 m → 8 m → 0 with whole-second marks at the model positions. The ruler and the graph scales are unchanged.
- I recomputed every inquiry and lesson number in one script, and all agree: v_B 4.0, x_B(4 s) 16, Δx_C 20, v_D −3.0 and the meeting at (6 s; 12 m), E with s = 16 m and Δx = 0, retrieval 15 / 7.5 / 0.25, sled 5.0 m/s, 39 m, x₀ −11 m, mistakes 50 and 74, check-2 13 m (origin at 4.8 s), example 2.5 m/s and 170 m, virhe −3.0 m/s, exit Δx −8 m.
- Robot data: least squares gives 1.494 ± 0.029 m/s and intercept 4.10 m. The figure's fitted line runs from 4.10 m to 19.10 m at the pixel scale, and the points match the table. The mistakes 1.9, 1.3 and 0.67 are the errors they describe.
- Predictions 1–3: exactly one option is correct in each, and every feedback's model values match the sim's cases. Experiments lock `tapaus`, vary `t`, and measure `xA` and `x2`, which `simState` provides.
- The jogger figure (to scale) and the displacement figure (Δx +6 m and −5 m) are correct.
- Definitions (position, displacement, distance, velocity, speed, average velocity) agree with the glossary and the guardrails. The higher-line wording in the misconception ("ahead") is about the velocity and position confusion and causes no error.
- The scope is FY4 uniform motion.
