VERDICT: PASS
CONTENT-HASH: c2f82dc89996e443

## Blocking

## Polish
- lessons/FY3/fy3-4/sim.js:938-946 (`water`) — the new vertical shading uses the same code as the density colour (darker = denser), and it is larger than that code. At ρ = 1000 the green channel runs from 196 at the surface to 126 at the bottom. Between 720 and 1300 kg/m³ the base colour runs only from 184 to 156. A student could read the bottom of the pool as "denser liquid", but the model box says "yhtä tiheää kaikkialla". It is a C-level realism cue: real water looks darker with depth because it absorbs light, and the hero and scene pictures show the same thing. So it is not a finding. Fix: make the gradient gentler (for example tone 1.15 → 0.88), or add a short code comment or sim note that the shading is light, not density.
- lessons/FY3/fy3-4/sim.js:844 — the new white halo under the cable starts at the surface while the cable starts 30 px above it. This is harmless. Noted only because it slightly widens the white column above the gauge (that column means the liquid column above the gauge).

## Checked
- The diff against origin/main touches only drawing (`backdrop`, `water`, `tank`, `gauge`, `grect`, the arrow edge, the glow, the halo). `slope`, `pOver`, `pTotal`, `simState`, `simDebug`, the controls, the label texts and positions, and the arrow length `L = 8 + 20·p/360` are unchanged.
- The captures 20 m/1240, 0 m/1000 and 3 m/720 ylipaine show the right values: 344 kPa = 101 + 1240·9,81·20/1000; 101 kPa at the surface; 21 kPa = 720·9,81·3. The line starts at p₀ (or at the origin in ylipaine mode), the p₀ dashed line is in place, and the down arrow is left out when the gauge rests on the floor.
- The floor slab, the gauge rim, the arrows' white edge, the white chart card, the line's glow and the point's halo change no value and no direction, and they hide no axis, tick or reading.
- Recomputed in one script: the pysähdy questions (300 kPa; 30 m → 294 kPa ≈ 290 kN/m²) and the example (117 720 Pa, 218,7 kPa ≈ 219 kPa, F = 1765,8 N ≈ 1,77 kN ≈ the weight of 180 kg).
- Recomputed in the same script: pred-1 (150 → 199 kPa, ×1,33), pred-2 (98 → 122 kPa; 199 → 223 kPa, +12 %), retrieval (29 430 N; mistake 306 N), siirto (0,757 m; mistakes 10,3 m and 0,000757 m), check-2 (892 → 890 kg/m³; mistakes 2180 and 0,892), the ear model answer (29 kPa, about 1,8 N) and the exit ticket (49 kPa, 150 kPa). All agree.
- exp-1 locks ρ and varies h; exp-2 locks h and varies ρ. simState gives pOver and pTotal in kPa, and the numeric answer is 9,81 kPa/m.
- The pressure-depth figure has the right numbers: 101 → 199 kPa over 10 m, to scale.
- Exactly one option is correct in every choice item, and each distractor's feedback is right.
