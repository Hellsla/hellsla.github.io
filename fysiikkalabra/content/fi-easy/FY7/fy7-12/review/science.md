VERDICT: PASS
CONTENT-HASH: a7fcf1e2a0287cbd

## Blocking

## Polish

## Checked
- Simulation change (work queue 91): it only draws. It adds a core gradient, a metal laser tube, ray halos and glow dots at the wall hits. `state()`, the ray geometry, the leak branch, β, `simState` and the controls are the same as before. The before/after captures show the same geometry. The fi-easy sim capture at 390 px shows the right readout (θ 10°: α 83,26°, α_r 80,57°, θ1 6,74°).
- Sim model: sin θ = n1 sin θ1, α = 90° − θ1, sin α_r = n2 : n1, n1 sin α = n2 sin β. This matches `calc`, the Ydinajatus text and the model box, which says the dimming is only an illustration.
- I recomputed everything in one script: water α_r 48,75°, 30° → 41,68°; glass 41,81°, diamond 24,41°, n = 2,00 → 30,0°, 1,60 → 38,68°; v = 2,04·10⁸ m/s; worked example 0,9865, 80,57°, 83° > α_r.
- Sim α at θ 0/10/14/15/20/30° is 90,00/83,26/80,59/79,93/76,64/70,25°. α_r for n2 1,00/1,33/1,46 is 42,51/63,98/80,57°. The koe-1 limit is 14,03°, so 14° is right and the mistakes (15, 80,57) are real mistakes. Koe 2 leaks when n2 > 1,393, which matches the model answer.
- Siirto 5,7428 ms; the mistakes are 3,907, 2,658 and 0,0057. The virhe angle is 40,6°, and its distractor 41,2° is wrong. Check-2 is 69,98° with mistakes 20,02° and 0,9396. The kertaus angle is 19,7°.
- The simplified wording keeps the physics. The evanescent field is described as thin, decaying and carrying no energy, which is right for the time average. "Kahdesta syystä" in the misconception names both conditions (n2 < n1, α > α_r). The captions keep the condition ("niin vinosti, että…").
- Diamond figure: 38° first incidence (between 24,4° and 41,8°), 66° second (TIR). The graph labels and points match.
- Predictions: exactly one correct option in each. Every distractor's feedback gives the right physics and the model values. Koe 1 and koe 2 each isolate their varied parameter, and `simState` gives `alpha` and `alphar`.
- TIR conditions are stated. The fibre attenuation (~15 km half-power) and the axial-ray assumption for t = ns/c are given.
- Scope: total internal reflection is a LOPS FY7 central content. The numbers match the Finnish text.
