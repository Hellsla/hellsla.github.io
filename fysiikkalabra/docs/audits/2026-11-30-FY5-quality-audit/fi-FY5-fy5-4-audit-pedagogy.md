VERDICT: PASS
CONTENT-HASH: 5031c2f6a4fc8722

## Blocking
(none)

## Polish
- lesson.md:265 — the "Yleinen virhekäsitys" paragraph is 124 words and holds two ideas (the centrifugal-force misconception and, in the last two sentences, the separate error of drawing the central force as its own arrow) — split the last two sentences into their own paragraph (Minor).
- inquiry.json exp-1 — the table's a_n column and "tarvittava kitka" are the formula being predicted, so the sim confirms the arithmetic; only the car's path after grip fails (the 25 and 30 m/s runs) is emergent. The prompt asks for those runs, so pred-2 can be refuted, but a one-line prompt asking the student to describe the path at 20 m/s as well as at 30 m/s would make the "slightly looser" result visible (Minor).
- inquiry.json pred-1 feedback — the correct option's feedback says 12 kN is "more than dry asphalt can give, 11,8 kN"; the margin is 2 %, so a student reading the table may doubt it. Say "hieman enemmän" or use the 20 m/s limit speed explicitly (Minor).

## Checked
- Path: prior knowledge (v = 2πr/T, direction of v) → Δv construction → a_n = v²/r → ΣF = mv²/r; the opening question (why the car leaves the road, is the outward force real) is answered in text, sim and exit ticket. Slot goals covered; nyppylä and notko extend only the same Newton's-second-law skill.
- Predictions can be refuted by exp-1 (reveal after 3 and 6 measurements); wrong options carry misconception-specific feedback.
- Variables controlled in exp-1 (only v varied; r, m, surface locked) and exp-2 (only m); the mass-independence claim (ratio 0,92) matches the numbers.
- Worked example has seven stages, one step each, diagram before equations, units converted, sensible check; it does not repeat the exercises' cases.
- Figures (captures 4 and 7) are legible at 390 px, colours match the house scheme (force red, acceleration orange, velocity blue) and the labels are LaTeX; the nyppylä figure shows N relative to G only after the theory text.
- Etsi virhe, Valitse oikea voimakuvio and "Piirrä itse" (draw: true) cover the force-diagram skills; each distractor has one error and feedback naming it.
- Numbers verified: 19,81 m/s, 15,34 m/s, 148 N, 6000 N, μ₀ ≥ 0,51, T ≈ 0,77 N; mistake values match their stated errors.
- Finnish is correct and uses glossary terms (normaalikiihtyvyys, keskeisvoima, täysin kehittynyt lepokitka).
- Exit ticket tests the core idea (force direction, v² dependence, apparent weight).

## Scores
- 2 Activities fit the topic: 4 — sim result emerges only partly; prediction-evidence loop is sound. Findings: exp-1 formula output (Minor).
- 3 Lesson form: 4 — figures well placed, staged example; one paragraph slightly over 120 words (Minor).
- 4 Exercises/checks/exit ticket: 5 — progressive hints, real mistakes, complete solutions, draw task. Marginal 11,8 vs 12 kN wording (Minor).
- 5 Finnish: 5 — no defects found.
- 6 Phone usability: 5 — captures at 390 px show nothing clipped; controls and readouts understandable.
