VERDICT: PASS
CONTENT-HASH: 2ebb112280ea05d7

## Blocking

## Polish
- lesson.md:241 — "Kappale voi olla edellä ja liikkua silti hitaammin" says "edellä" without a direction (guardrail, motion graphs: say "ahead" only for motion in the positive direction, and say so) — write "Kappale voi olla suuremmassa paikassa ja liikkua silti hitaammin" or add "kun molemmat liikkuvat positiiviseen suuntaan".
- assets/sims/fy4/fy4-1/sim.js:1011 — the playback-pace select is labelled "Nopeus" in a chapter whose subject is velocity (nopeus); a student may read "nopea" as a physical speed setting — label it "Toistonopeus" (the code comment already calls it "Nopeus (toisto)").
- lesson.md:104 (hero) — the picture and its aria-label show a loop around a lake, while the Miksi question, the text and the hook use a straight ride to the shop and back. Both give Δx = 0, so the physics is fine, but the opening picture and the 1D x-axis model do not match — align the aria-label or the wording.
- inquiry.json:535 ff. (check-3 criterion 4) — "matka ja siirtymä kilometreinä": the displacement is 0, so its unit tests nothing — "matka kilometreinä ja siirtymä nollana" would be a criterion the answer can actually meet.

## Checked
- Recomputed every inquiry number in one script: exp-1 4,0; exp-3 −3,0; meeting at 6 s and 12 m; siirto 39 (x₀ = −11 m; mistakes 50, 74, 5,0); check-2 13 (25, 37); example 2,5 m/s, 170 m, 9 km/h; cart E path 16 m, average speed 1,6 m/s; retrieval 15 (7,5; 0,25) km/h; exit Δx = −8 m. All agree with the text and lesson-answers.py.
- Robot data: least squares gives slope 1,494 ± 0,029 m/s and intercept 4,10 m, so the stated x₀ = 4,1 m and 1,49 ± 0,03 are right. The mistakes are correct: 1,91 (end point ÷ t), 1,3 (neighbouring points), 0,67 (inverted ratio).
- Figure scales checked from the SVG coordinates: displacement axis (40 px/m, x₂ = 3 m), jogger graph (170 m at 60 s), robot points and fitted line (4,1 → 19,1 m), cart E graph (4 s, 6 s, 8 m). The round-trip figure is labelled not to scale.
- Option figures for prediction 1 match the sim (A 20 m and B 40 m at 10 s). Each wrong figure shows only its own misconception.
- Sim: x = x₀ + vt for cases 1–3, and case 4 runs out, stops and returns as the "model" box says. The `simState` keys xA and x2 exist; slider steps of 0,5 s reach the suggested times; all positions stay inside −5…45 m.
- Experiments lock `tapaus` and vary t, so each one isolates its case.
- Exactly one correct option in every choice item, and each distractor's feedback is right.
- Worked example: solved symbolically first; x = x₁ + vt is justified because t₁ = 0 (stated); rounding reason is given; the check is a real one.
- Definitions: position, displacement versus path, velocity as a signed component, overline vector notation, speed as |v|. They agree with the glossary and the guardrails.
- Scope: uniform straight-line motion and graphs only, inside FY4.
