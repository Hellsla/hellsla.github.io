VERDICT: PASS
CONTENT-HASH: 4096cf21a178411f

## Blocking
None.

## Polish
- k2 c, tasks.json (carried): the tolerance 0.33 means 0.40–0.80 · 10⁻³⁴ J s, while the accepted answers say 0.5–0.8.
- k3 d, solutions.md (carried): the "asked" line does not mention the comparison with √N that the task asks for; the answer makes it.
- k1 c (carried): "absorb only photons whose energy …" lacks the ionisation exception that k5 b states; no error in the item's setting.
- k3 a (carried): stray comma, "a smooth, curve that is concave up"; k5 b (carried): the tick names the ionisation exception, which the task does not ask for.

## Checked
- Delta review: only the lines changed since c48cafba78995ba8, and the task, options and criteria they touch. The rest rests on the earlier report.
- k1 a: electrons per second double with the photons per second; right.
- k1 f: the emitted photon also has the same polarisation; right. The correct option names frequency, direction and phase, which stays true; still one correct option.
- k2 LED: emission starts at roughly the gap energy, below the peak photon energy; agrees with the criterion detail.
- k3 half-life: half of the nuclei decay on average, so the activity halves; the reading 3.2 min is unchanged and agrees.
- k4 criterion: only the formula was split; 28.3 > 2.2 + 8.5 MeV holds, difference 17.6 MeV.
- k5 d: wave function, |ψ|² as probability density; agrees with the criterion that names the wave function.
- k6: the point-like source and negligible air attenuation are the conditions of the inverse-square step in part d. Recomputed: μ = 0.1137 1/mm, 160/9 = 17.8 and 0.5 µSv/h, d = 31.4 mm, so 32 mm.
- Intro: "central topics" instead of the whole module; no physics changed.
- Figure: only the grey of the extrapolation label changed, judged from the code and the SVG diff; not rendered.
- practice.py check: OK (120 points). Hash the same at the start and the end.
