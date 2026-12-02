VERDICT: PASS
CONTENT-HASH: 507263f8ccb03335

## Blocking

## Polish
- inquiry.json:318 — check-1's correct-option feedback says the refraction angle "pitäisi olla yli $90^\circ$"; strictly its sine would have to exceed 1 (the theory text, lesson.md "Rajakulma ja kokonaisheijastuminen", says it that way) — say "taitekulman sinin pitäisi olla suurempi kuin yksi" for consistency (Minor, C-level).
- lesson.md:249 — the summary names "valaisimissa" as a use of fibre, but the text body only shows it in the closing illustration — one clause in "Valokuitu" or drop it from the summary (Minor).
- inquiry.json check-1 correct option — it says "aineesta, jonka taitekerroin on suurempi" without "…aineeseen, jonka taitekerroin on pienempi"; the meaning is clear, but the full wording matches the theory and glossary (Minor).

## Checked
- I recomputed every lesson and inquiry number in my own script (water 30° → 41,7°; critical angles 48,8° / 41,8° / 24,4° / 38,7° / 70,0° / 80,6°; sim α at 14°, 15° and 30°; koe-1 limit 14,03°; α_r against water 63,98°; C-Lion1 5,743 ms and the three mistake values; virhe 40,6°; kertaus 19,7°). All of them match lesson-answers.py and the text.
- Critical-angle graph: the curve and all three points sit at the right pixels, so it really is to scale. The water figure's angles are correct.
- Diamond figure: with facets at 38°, a vertical ray meets the first facet at 38° (> 24,4°: total reflection) and the second at 66° (total reflection again). It then leaves through a crown facet, as drawn. In glass, 38° < 41,8°, the Fresnel reflectance is about 14 %, so "suurin osa taittuu ulos" is right.
- Total reflection is stated with its condition (n₁ > n₂ and α > α_r) everywhere. The evanescent field and "no energy transfer" are said correctly for an ideal interface. The cladding is presented as protecting the boundary, not as a better mirror.
- Attenuation: halving in about 15 km matches about 0,2 dB/km at 1550 nm. Amplifiers every 50–100 km and n ≈ 1,47 (v ≈ 2,04·10⁸ m/s) are plausible.
- sim.js implements sin θ = n₁ sin θ₁, α = 90° − θ₁, sin α_r = n₂/n₁ and n₁ sin α = n₂ sin β. The boxes state its limits: not to scale, the dimming is only illustrative, end-face reflection is not drawn.
- koe-1 (n₂ locked at 1,46, θ varied) and koe-2 (θ locked at 30°, n₂ varied within the 1,00–1,47 slider range) each isolate one parameter. simState gives `alpha` and `alphar`.
- Each prediction has exactly one correct option, and every distractor's feedback is physically right with the model values.
- Worked example: symbolic first, 3 significant figures justified, and a real check. Exit ticket and explain model answers agree with the theory.
- Scope: reflection, refraction and total internal reflection are FY7 central contents. Optical data transfer is the slot's thematic goal. No later-course physics.

## Scores
- Dimension 1 (physical correctness): 5 — every number recomputes and every claim carries its condition.
- Dimension 6 (internal consistency, physics): 5 — theory, sim, inquiry, summary and exit ticket agree; only the minor wording differences above.
- Findings: all three polish items are Minor; none is A or B.
