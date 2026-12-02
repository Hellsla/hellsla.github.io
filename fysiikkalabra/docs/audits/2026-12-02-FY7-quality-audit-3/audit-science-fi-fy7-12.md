VERDICT: PASS
CONTENT-HASH: 6483ff14ff3d98cf

## Blocking

## Polish
- lesson.md:65 — "kuitu viivästyttää signaalia hieman enemmän kuin pelkkä matka antaisi odottaa": with n ≈ 1,47 the delay is about 47 % longer than in vacuum (3,91 ms → 5,74 ms in the lesson's own siirto task), so "hieman" understates it — write "noin puolitoista kertaa niin kauan kuin tyhjiössä" or drop "hieman" (Minor).
- lesson.md:73 (diamond figure, teacher-approved) — with facets at 38° the second total reflection meets the far facet at 66° and sends the ray straight up; the drawing shows it leaving up and to the right. This is fine for a schematic marked "ei mittakaavassa", but a future redraw could make the exit ray vertical (Minor).
- inquiry.json:108 (sim model) — the ray picture with a core "muutaman kymmenen mikrometrin paksuinen" fits multimode fibre. Long links such as C-Lion1 use single-mode fibre (core ≈ 9 µm), where ray optics is only a picture. This is a C-level simplification. One clause could say so, but nothing is needed (Minor).

## Checked
- I recomputed every number in one script with my own formulas: water 30° → 41,7°; critical angles 48,8°, 41,8°, 24,4°, 80,57°, 69,98°, 38,7°; kertaus 19,7°; sim α at 14°/15°/30° = 80,59°/79,93°/70,25°; α_r for air, water, 1,40 and cladding = 42,51°/63,98°/71,08°/80,57°; koe-1 limit 14,03°; siirto 5,743 ms with its mistakes 3,907, 2,658 and 5,74·10⁻³ ms; virhe 40,6°; v = 2,04·10⁸ m/s. All agree with lesson-answers.py and the text.
- Graph: I checked the curve and the three marked points against the axis scale. They match, so the figure is to scale as its label says.
- Diamond: a 38° first hit gives TIR in diamond (above 24,4°) and leakage in glass (below 41,8°). The second hit is at 66° in diamond, so it also gives TIR.
- Attenuation: halving over 15 km is 0,20 dB/km at 1550 nm, which is realistic. Amplifier spacing and the C-Lion1 length are plausible and sourced.
- Theory: the conditions for total internal reflection (n₁ > n₂, α > α_r) are stated everywhere they are used. The evanescent field is mentioned without claiming energy transfer. Modal dispersion is the right reason for the small index difference. Bending is explained by the incidence angle getting smaller.
- Worked example: solved symbolically first. 80,6° is given to 3 significant figures, and 83° > α_r, so the ray stays in the core. The reasonableness check is a real back-substitution.
- Predictions: each has exactly one correct option, and every distractor's feedback gives the right reason and the right model values.
- Experiments: koe-1 locks n₂ = 1,46 and varies θ; koe-2 locks θ = 30° and varies n₂. The setups isolate the varied parameter. simState gives `alpha` and `alphar`, and the slider ranges and steps reach every requested value.
- Simulation: the refraction at the end face, α = 90° − θ₁, the critical angle, and the escape angle β drawn from the wall normal are all correct. The dimming is stated to be illustrative, and the readouts are called model values.
- Checks: check-1, virhe, check-2 (including its mistakes), the explain model answers, their criteria and the exit ticket all agree with the theory. Scope fits the LOPS FY7 item kokonaisheijastuminen.

## Scores
- Dimension 1 (physics correctness): 5 — no errors and no missing conditions. Every number recomputes, and the model and the simulation agree.
- Dimension 6, physics (internal consistency): 5 — the theory, summary, glossary, simulation boxes, feedback, solutions and exit ticket state the same conditions and values.
- Findings: three Polish items, all Minor; no A or B findings.
