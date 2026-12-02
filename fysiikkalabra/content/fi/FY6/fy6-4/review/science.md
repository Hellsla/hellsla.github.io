VERDICT: PASS
CONTENT-HASH: 8179e76ceda85013

## Blocking

## Polish
- assets/sims/fy6/fy6-4/sim.js:1041 — the resistor glow saturates at 0,5 W (`a = min(1, Pw / 0.5)`), but the sliders reach 14,4 W (12 V, 10 Ω), so at high settings two resistors with clearly different powers glow the same. The howto box's "mitä suurempi teho …, sitä oranssimpana" holds only below 0,5 W — scale the glow to the slider range's maximum power (or log-scale it).
- assets/sims/fy6/fy6-4/sim.js:1079 — `sig` gives two significant figures below 1 (0,50 V, 0,83 mA) while the comment says three. This does not matter for the guided experiments (all their values are ≥ 1). Use 3 decimals below 1 if three figures are meant.
- inquiry.json siirto mistakes[1] — value 0,6 A covers two different mistakes (only the parallel part counted; 1/R not inverted gives 0,598 A). The combined feedback is correct but long. Optional: split the feedback.

## Checked
- Recomputed every number of lesson.md, inquiry.json and exit-ticket.json in one script with my own formulas (kertaus 60 mA; ennuste 1: 40 mA, 4,00 V, 2,00 V; ennuste 2: 120 mA, 50 Ω; koe tables; worked example 30 Ω, 90 Ω, 0,10 A, 3,0 V, 0,033 A, check 0,067 A and 6,0 V; pysähdy 3,0 Ω; virhe 0,083 1/Ω → 12 Ω; siirto 0,30 A and mistakes 0,109 and 0,60 A; tarkistus-2 5,4 V and mistakes 3,6, 4,5, 9,0 V; exit 115 Ω and 40 Ω). All agree with the text and lesson-answers.py.
- Ideal battery and zero wire resistance are stated in Ydinajatus, the worked example, siirto, ennuste 2 and the sim's model box. "Uusi haara ei muuta muiden virtoja" depends on them and is covered.
- Both formulas are derived from U = U₁ + U₂ (series) and I = I₁ + I₂ (parallel) before they are used. The formula section's name and the scope (FY6 "vastusten kytkennät") are right.
- Causality: charge is conserved, so current is not "used up". Energy goes to internal energy and is transferred to the surroundings as heat (P1 wording), and a lamp also gives light.
- Graph: drawn to scale as its label says. The series line runs 100 → 300 Ω; the parallel curve passes 50 Ω at R₂ = 100 Ω and reaches 66,7 Ω at 200 Ω; the dashed line is at 100 Ω.
- Circuit figures (series, parallel, mixed, siirto): topology, the + and − plates and conventional current directions are right. In siirto the 20 Ω resistor is in series with 60 Ω ∥ 30 Ω at 12 V.
- Every choice item has exactly one correct option, and each distractor's feedback names its error correctly (kertaus, ennuste 1 and 2, virhe, tarkistus-1).
- Experiments: mode, U and R₁ are locked and only R₂ varies. simState provides I1mA, I2mA, U1, U2, ImA and R at those values. The model answers of johtopäätös and tarkistus-3 match the theory.
- sim.js: solve() follows the lesson's model. The dots move at a pace proportional to the current with equal spacing, so the branch currents add up to the main current. The conventional direction runs from + to −, and the ammeter sits in the main wire.
- Content hash was the same at the start and the end.
