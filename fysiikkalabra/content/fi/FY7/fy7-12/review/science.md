VERDICT: PASS
CONTENT-HASH: f5b8eb21dd643f12

## Blocking

## Polish

## Checked
- Simulation change (work queue 91, `git diff origin/main`): it only draws. The core now has a gradient fill, the laser has a metal tube, rays have a halo and a bright centre line, and each wall hit has a glow dot. `state()`, the ray geometry, the leak branch, β, `simState` and the controls are the same as before. The before/after captures (t0, t25/n1,33, t40/air, t40/n1,46 leaking, 390 and 1280 px) show the same geometry. The glow dots get dimmer as the ray loses intensity and give no false impression of leaking.
- Sim model: sin θ = n1 sin θ1, α = 90° − θ1, sin α_r = n2 : n1, n1 sin α = n2 sin β. This matches `calc` and the Ydinajatus text. The model box states that the dimming is only an illustration.
- I recomputed everything in one script: water α_r 48,75°, 30° in water → 41,68° in air; glass 41,81°, diamond 24,41°, n = 2,00 → 30,0°, 1,60 → 38,68°; v = 2,04·10⁸ m/s; worked example sin α_r 0,9865, α_r 80,57°, 83° > α_r.
- Sim α at θ 0/10/14/15/20/30° is 90,00/83,26/80,59/79,93/76,64/70,25°. α_r for n2 1,00/1,33/1,40/1,46 is 42,51/63,98/71,08/80,57°. The koe-1 limit is 14,03°, so 14° is right and the mistakes (15, 80,57) are real mistakes. Koe 2 leaks when n2 > 1,393, which matches the model answer (air and water hold the light, the cladding leaks).
- Siirto 5,7428 ms; the mistakes are 3,907 (speed c), 2,658 (v = cn) and 0,0057 (km left unconverted). The virhe item's refraction angle is 40,6°, and its distractor 41,2° is the complement of 48,8°, so it is really wrong. Check-2 is 69,98° with mistakes 20,02° and 0,9396. The kertaus angle is 19,7°.
- Diamond figure: the facet slope atan(98,5:126) = 38,0°, the first incidence 38° (above 24,4° and below 41,8°), the second 66° (TIR). The graph points fit the curve.
- Predictions: exactly one correct option in each. Every distractor's feedback gives the right physics and the model values.
- Koe 1 locks n2 at 1,46 and varies θ. Koe 2 locks θ at 30° and varies n2. `simState` gives `alpha` and `alphar`.
- TIR conditions are stated (n1 > n2, α > α_r, lossless interface, evanescent field). The fibre's half-power length (~15 km at 1550 nm, about 0,2 dB/km) is realistic. The axial-ray assumption is stated for t = ns/c.
- Scope: total internal reflection is a LOPS FY7 central content; optical data transfer is the slot's theme.
