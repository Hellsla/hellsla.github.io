VERDICT: PASS
CONTENT-HASH: 66499c173d4f6da3

## Blocking

## Polish
- lesson.md "Common misconception" — "they start to move everywhere in the circuit at the same time" goes further than the Direction-of-current section and check-1, which say the disturbance spreads "very quickly but at a finite speed" and electrons move "almost immediately". This is a C-level simplification, but the wording is inconsistent — say "almost at the same time".
- lesson.md Summary, first bullet — "Electric current is the motion of charge" drops the "in the same direction" condition that Key idea gives (random thermal motion is not a current). Fix: "the ordered motion of charge".
- sim-spec.md — "kaikki lähtevät liikkeelle yhtä aikaa": true of the model only. It is not shown to students, so no fix is needed. Leave it as it is, or add "mallissa".

## Checked
- One Python script (scratchpad recompute.py) recomputed every number in lesson-answers.py with my own formulas and printed both sets: worked example 180 C (720 s) and 1.1·10²¹ electrons; 1/e = 6.24·10¹⁸; siirto 432 kJ, its mistakes 7.2 kJ and 12 000 C, and 0.12 kWh; check-2 5400 C, its mistakes 90 and 1350, and 1.5 Ah; exit ticket 6.0 J. All match. Rounding to 2 significant figures stays inside the tolerances.
- Sim model I = 1.5n_cells/(n_lamps·15 Ω). Values with one lamp: Q = 1.00/2.00/3.00 C; with two lamps, half of that. The counts() floor-difference count gives the exact charge for any phase (I emulated it across phases and cross-sections). Q_A = Q_B holds by construction, and the model box says so. An open switch gives I = 0.
- Sim direction: path + up the left wire, electrons drawn at i·SP − ph (moving against the conventional direction), current arrows + → −. A is before the lamps and B is after them on the return wire, as the prompts say. The pred-1 claim that electrons reach B before the lamp is right.
- exp-1 and exp-2: the locked parameters isolate the varied one, and simState exposes QA and QB. The numeric answer 0.200 A and its mistakes (20, 5) are right. In exp-2 the single correct option is right, and the distractor feedback is right.
- Predictions 1 and 2: each has exactly one correct option, and the feedback numbers match the model. The constant-resistance condition is stated in the sim model box and in the exp-1 reasonableness check.
- Energy wording: "internal energy of the filament, which is transferred to the surroundings as heat" is used throughout. U = E/Q, I = Q/t and Q = Ne are defined as in the glossary. The 1.5 J/C claim states that wire and battery resistance are ignored.
- Find-the-error figure: the bottom wire returns to the + side and − is open, so the lamp loop does not go through the cell. The correct option and all three distractor feedbacks are right.
- check-3 figures: option a is a correct series loop; option b uses resistor symbols; in option c the switch sits in a dead-end branch. The feedback is right for each.
- check-1: the mechanism is a fast electromagnetic disturbance acting on electrons already in the conductor. Each distractor is wrong for the reason its feedback gives.
- Circuit figures (piiri, kaavio, johdin, jannite) agree on polarity and current direction. Battery symbol: the long thin line is +. Typical values: the orders of magnitude are reasonable. Scope: within FY6 "voltage and current in DC circuits"; physics_phrases reports 0 hits.
