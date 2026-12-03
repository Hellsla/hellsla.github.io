VERDICT: PASS
CONTENT-HASH: d9d40ef1fdc0a822

## Blocking

## Polish
- lesson.md:13 — "Vastuksen jännite kertoo, kuinka paljon kunkin varauksen sähköistä energiaa muuttuu" reads as energy per charge carrier; jännite is energy per unit charge (U = E : q) — "kuinka paljon sähköistä energiaa varausyksikköä kohti muuttuu …" (Minor, C-level wording)
- lesson.md:103 — "Sarjaankytkennän kokonaisresistanssi … on aina yli 100 Ω", but the graph starts at R₂ = 0, where the series value is exactly 100 Ω — "on aina yli 100 Ω, kun R₂ > 0" or "vähintään 100 Ω" (Minor)
- inquiry.json:112 (simulaatio.howto) — "Mitä suurempi teho vastuksessa muuttuu sisäenergiaksi": power is a rate, the energy is what is converted — "mitä nopeammin vastuksessa muuttuu sähköistä energiaa sisäenergiaksi" (Minor)
- lesson.md:78 — "varaukset kulkevat jokaisen vastuksen läpi, joten kokonaisresistanssi on suurempi" gives a thin causal step; the actual reason is that the same current needs the sum of the voltages, U = U₁ + U₂ — add that clause (Minor)

## Checked
- All lesson, inquiry and exit-ticket numbers recomputed in one script with my own formulas (Ohm, series sum, parallel reciprocal): kertaus 60 mA; prediction 1: 40 mA, 4,00 V and 2,00 V; prediction 2: 120 mA and 50 Ω; koe 1 and koe 2 rows; worked example 40 Ω, 0,225 A, rounded to 0,23 A; Etsi virhe 0,0833 1/Ω and 12 Ω; transfer 0,30 A with mistakes 0,109 and 0,60; check 2: 5,4, 3,6, 4,5 and 9,0; exit ticket 115 Ω and 40 Ω. All agree with lesson-answers.py.
- Each choice task has exactly one correct option, every distractor is wrong, and each distractor's feedback names the right physics.
- koe-1 and koe-2 lock mode, U and R1 and vary only R2. simState has I1mA, I2mA, U1, U2, ImA and R, and at the initial values it gives the stated numbers.
- sim.js implements the lesson's model. The dots' spacing is equal and their speed is proportional to the current, so the branch dots add up to the main-wire dots (charge conservation shown correctly). The glow follows I²R, and dots move in the conventional current direction. The model box states the ideal battery, the ideal wires and that drift is really slow.
- Graph is to scale as claimed: every vertex and marker (100 Ω dashed line, 300, 66,7 and 50 Ω) matches 1,92 px/Ω horizontally and 0,787 px/Ω vertically.
- Circuit pictures (series, mixed, siirto-mixed): the topology matches the text, + is the long plate and the current arrows run + → −.
- Conditions stated: ideal battery and wires stated in Ydinajatus, in the example and in the tasks; wire resistance neglected in check 1.
- Derivations of both formulas from U = U₁ + U₂ and I = I₁ + I₂ are correct, and the unit 1/Ω is noted.
- The guardrail wording "muuttuu sisäenergiaksi, joka siirtyy lämpönä ympäristöön" is used; scope stays inside FY6 (vastusten kytkennät).
- Hash identical at start and end.

## Scores
- Dimension 1 (physics correctness): 5 — no error found; every number recomputes; models and conditions stated.
- Dimension 6 (internal consistency, physics): 5 — theory, summary, glossary, sim boxes, feedback and model answers say the same.
- Findings: four Polish items, all Minor, none A or B.
