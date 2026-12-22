VERDICT: PASS
CONTENT-HASH: 8af04506d8a0be9d

## Blocking

## Polish
- lesson.md:179 theta-graph aria-label — "n = 1,332", while the text uses 1,3315 — write 1,3315.
- lesson.md:84 Sivukaari — "violetti … noin 54°", while the model gives 53,5° (red 50,5°) — write "noin 53,5°".
- inquiry.json siirto solution — the reason for 2 significant figures is weak: the data fix tan β_p − tan β_v = 0,01270 to three figures — give 25,4 mm, or state that 2 figures is a deliberate choice (the tolerance accepts both).
- lesson.md Tiivistelmä, 4th bullet — "alle 42°:n korkeudella" leaves out "tasaisella maalla", which the theory states — add it.

## Checked
- One script (my own formulas, brute-force rainbow extrema) printed my values beside lesson-answers.py; all agree. Crown speeds 198 111 / 196 053 km/s. Worked example 34,88° / 34,47°, Δ 0,41°. Bow 42,30° (α 59,50°) / 40,63°, secondary 50,5° / 53,5°, θ(90°) 14,7°. Pysähdy 12°, exit ticket −8°.
- Koe-1 Δδ 0,53 / 0,70 / 0,94 / 1,40 / 4,45°. Koe-2 minimum 38,43° at α₁ ≈ 49,2°, 40,0° at 40°, 50,3° at 80°. Flint 3,92°, water 0,85°. Virhe 39,2 / 91,8 / 34,5°. Siirto 25,40 mm (mistakes 11,23 and 3464 mm). Tarkistus-2 1945,9 km/s.
- The sim diff changes only drawing (vignette, screen, prism gradient and inner line, glows, colour-bar frame). model(), refraction, TIR, the deviation sign, simState and the adapter are unchanged.
- The sim's Cauchy fits give 1,5143 / 1,5302 and 1,3315 / 1,3431 at 656,3 / 404,7 nm. The sim's Δδ is 1,395° (A = 60°) and 4,446° (A = 70°), as in the table model. All seven colours leave at every koe setting.
- Before/after captures (alku; flint A60 α40; flint A70 α25 TIR; water A30 α70; 390 and 1280 px): the ray geometry, the colour order and the TIR reflection are unchanged. The glow does not hide the order or suggest new physics.
- Koe-1 and koe-2 each vary one parameter and lock the others. simState carries dP, dV and dd.
- The derivations of α₂ + α₃ = A, δ = α₁ + α₄ − A and θ = 4β − 2α are right.
- The points of the n-graph and the theta-graph match the data to the pixel. The observer and drop figures are geometrically right.
- Causality is right (UV absorption, frequency kept, Alexander's band). Each choice item has one correct option, and its distractor feedback is right.
- Scope: within FY7 refraction.
