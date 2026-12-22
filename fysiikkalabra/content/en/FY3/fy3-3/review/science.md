VERDICT: PASS
CONTENT-HASH: a258882e3044b1ab

## Blocking

## Polish
- lessons/FY3/fy3-3/sim.js:scene — the faint cool-to-warm tint of the gas space is a colour code, not a property of the gas (a real gas does not change colour). It is faint, the readout and thermometer carry the value, and it is conventional, so this is C. If a student ever asks, the howto or model box could add "the colour only marks the temperature".
- lessons/FY3/fy3-3/sim.js:scene — the red-liquid thermometer covers 100–600 K, which no real liquid thermometer does. This was already in the earlier version and is a schematic gauge (C).

## Checked
- Diff since origin/main: graphics only. `step()`, `speed()`, the pressure window, the piston rescaling, `pMeas`/`pRef`/`pTheory`, `simState`, the sliders, the adapter and the label texts are unchanged (grep of the changed lines finds none of them). The hash was the same at the start and the end.
- Speed streaks: their length is `v·0.085` px (5.9, 10.2 and 14.4 px at 100, 300 and 600 K), so it is proportional to the model speed √T, not to T or to the pace control. All the particles have the same speed, which matches the "same speed" model box and the arrow-length convention of the micro-model figure. The streaks are clipped to the gas space, so a streak never shows a particle beyond a wall.
- Piston: its left face is exactly the moving wall `x = right`; the rod and handle sit outside the gas. At 0.5, 1.5 and 2.0 dm³ the drawn gas width follows V. The cylinder with a piston matches the lesson's system figure.
- Thermometer marks: six ticks every 100 K from 100 K to 600 K, on the same linear scale as the liquid. In the 450 K capture the column stands at about 0.71 of the scale (should be 0.70), and at 100 K and 600 K it is at the end marks.
- Captures 600K-2dm3, 100K-05dm3, 450K-15dm3: the particle spread after an expansion is a transient of the unchanged physics, not a drawing error.
- Recomputed in one script: pred-1 (600/300 = 2; 327/27 ≈ 12; √2 = 1.41); pred-2 (50 → 100); virhe 128.2 kPa; siirto 121.7 kPa, mistakes 404 and 83.8; check-c2 1.035; check-2 −273 °C; worked example k = 0.37, θ₀ = −270 °C, 136.6 kPa. The table agrees with the ideal p ∝ T to ±0.4 kPa. The output of lesson-answers.py matches.
- exp-1 and exp-2 isolate T and V respectively; `theta`, `vRel`, `pRel` and `pTheory` exist in `simState`. The 2D wall-momentum pressure and its reference are consistent.
- Guardrails: temperature as the translational mean kinetic energy of a dilute gas, the limits of the model (liquids and solids, internal energy, motion at 0 K), and p ∝ T for a dilute gas at constant V and n are all stated.
- Every choice item has exactly one correct option, and each distractor's feedback is right. The explain model answers and the exit ticket agree with the theory.
