VERDICT: PASS
CONTENT-HASH: f69822f5ae84163b

## Blocking

## Polish
- lessons/FY3/fy3-3/sim.js:882 — the cool-to-warm tint of the gas space could suggest that the gas itself changes colour, or that heat is a substance filling the gas. It is faint and follows only T, so it is a fair simplification (C). Optional: one clause in `model` saying that the colour shows only the temperature setting.
- content/fi-easy/FY3/fy3-3/review/shots/fy3-3-extra-600K-2dm3-*.png — 2,6 s after the expansion from 1 to 2 dm³ the particles still crowd the left part. This is a real transient of free expansion, not a drawing error. A student reading the value before the "tasaantuu" text clears sees the same picture, and the experiment intro already says to wait.

## Checked
- `git diff origin/main -- lessons/FY3/fy3-3/sim.js`: only drawing changed. `step()`, `speed()`, pMeas/pRef, the window reset, `simState`, the adapter, the controls and the label/`__()` texts are byte-identical. The pressure (momentum per time per wall length, N·v²/(2A), relative to 300 K and 1,00 dm³) is still correct.
- Speed streaks: each is 0,085 s × v long (5,9 px at 100 K, 10,2 px at 300 K, 14,4 px at 600 K), so the length scales with √T, the same as vRel. Every particle has an equal streak, which matches the stated model "kaikilla sama nopeus". This is the same convention as the micro-model figure, where arrow length shows speed. The streaks are clipped to the gas space and never cross a wall.
- Cylinder and piston: the gas space is exactly the box that the physics uses (the left metal block, the piston's left face at `right`, the glass walls outside top and bottom). The rod and handle stay outside the gas. The pale tube beyond the piston has no particles and plays no part in the model. Nothing suggests leakage or a different volume.
- Thermometer: the scale is linear in K, 100–600 K, with marks every 100 K (44 px). The level at 450 K is 70 % of the scale in the capture (expected 70 %). The labels 100 K and 600 K are at the right marks.
- Captures at 100 K/0,5 dm³, 450 K/1,5 dm³ and 600 K/2,0 dm³ (360, 390, 1280 px): the streak length, the tint and the piston position agree with the settings.
- One Python recomputation of the inquiry numbers: 20 / 8 (kertaus); 600,15/300,15 = 2,00 and √2 = 1,41 (pred-1); pTheory 50 → 100 (pred-2); 128,2 kPa (virhe); 121,7 → 122 kPa, with mistakes 404 and 83,8 (siirto); −273 °C (check-2, consistent with pTheory at 150/300/450 K); 1,035 (check-c2).
- Worked example: k = 0,37 kPa/°C and θ₀ = −270 °C (a least-squares fit gives −271 °C). The check 136,6 kPa is right. The two significant figures are justified.
- The condition of p ∝ T (constant V and n, a thin gas far from condensing) is stated in the theory. The limits of the micro-model (motion does not stop at 0 K; temperature is not internal energy) follow the guardrails.
- The predictions have exactly one correct option each, and each distractor's feedback gives the right reason. exp-1 locks V and exp-2 locks T, so each isolates its varied parameter.
- The hash was the same at the start and at the end.
