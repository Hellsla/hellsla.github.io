VERDICT: PASS
CONTENT-HASH: 615a5908ca925bb6

## Blocking
(none)

## Polish
- inquiry.json koe-1 intro — names 7,00, 7,60, 8,00 and 7,70 km/s as launch values, so the answer 7,67 is already bracketed and the search is half-done before the student acts — fix: give only the first launch (7,00) and ask the student to choose the next ones by what hmin/hmax show (the third hint already offers bisection). Minor, A.
- lesson.md Painottomuus has no investigation: ennuste-3 is revealed only by reading, the sim cannot show free fall of the astronaut — fix: accept (no experiment fits) but keep the answer's feedback naming the evidence (done); optionally a one-line pysahdy asking what a scale in a falling lift reads. Minor, A.
- inquiry.json exit ticket (exit-ticket.json) — the two questions test weightlessness and the model's limits, not the core relation v = sqrt(γM/r) (mass drops out, farther means slower) — fix: swap the second for "Miksi raskas ja kevyt satelliitti kiertävät samaa rataa samalla nopeudella?". Minor, A.
- lesson.md:195-199 and data table — ISS r is 6790 km in the data and figure but 6791 km in the worked example; Earth's 3 % and Moon's 11 % compare a full range against the mean, which the text does not say — fix: one value, and "ero pienimmän ja suurimman etäisyyden välillä on noin 3 %". Minor.
- lesson.md:119 — Ydinajatus first paragraph is about 130 words with three ideas (definition, force, link to circular motion) — fix: split after the definition of kiertorata. Minor.

## Checked
- Path: prior (net force = centripetal, F = γMm/r²) is retrieved in kertaus; each step follows; hook question answered in the reflection, theory and Yleinen virhekäsitys. Slot goals only; Kepler and potential energy absent.
- Predictions are committed and gated; each wrong option's feedback uses the sim's model values and repairs its misconception (7,60 km/s gives 155 km minimum, not a straight fall). Experiments can refute them: koe-1 shows hmin/hmax, koe-2 mass-independence.
- Variable control: koe-1 locks h and m, koe-2 locks h and v; the orbit emerges from Verlet integration, not from the formula, and the numeric answer 7,67 is checked against the formula in hints and solution.
- Sim at 390 px: picture, graph, controls and readout legible; text behind Käyttöohje, Mallin oletukset, Laskennan selitys.
- Cannon figure: three labelled paths, colour backed by line style and text.
- Worked example: seven stages, one step each, r = R + h made explicit; common mistake and Etsi virhe target the same error.
- Siirto (Hubble) is a real transfer with three progressive hints; tarkistus-3 draws the force diagram alone with observable criteria and names the centrifugal-force misconception.
- Finnish: glossary terms right (painottomuus, kiertorata, satelliitti), cases after units correct.
- Workload: core path fits an hour only because kertaus, pohdi, virhe are optional; heavy otherwise.

## Scores
- 2 Conceptual clarity: 5 — free fall and "no centrifugal force" argued from net force.
- 3 Pedagogical effectiveness: 4 — strong predictions and experiments; koe-1 intro over-guides, weightlessness not investigated.
- 4 Exercise quality (in-lesson tasks): 4 — varied, feedback repairs; exit ticket misses the core formula.
- 5 YO readiness: 4 — symbolic first, units, reasonableness; data task uses known formula only.
- 6 Experimental reasoning: 4 — good control and emergent data; no uncertainty or step-size discussion.
Findings: all Minor.
