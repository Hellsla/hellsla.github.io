VERDICT: PASS
CONTENT-HASH: fd4121a8319065ba

## Blocking

## Polish
- assets/sims/fy6/fy6-4/sim.js:1040 — the glow saturates at 0.5 W (`Math.min(1, Pw / 0.5)`). At 12 V many settings give several watts, so two resistors with different powers look equally orange (parallel 10 Ω and 20 Ω at 12 V: 14.4 W and 7.2 W). The howto text says "the more power ... the more orange", which is not true above the cap — add "(up to a limit)" to the howto, or use a logarithmic or higher cap.
- lesson.md:107 — "how much of the electrical energy of each charge is transformed" — voltage is energy per unit charge. "per unit of charge passing through" would be more exact (C as written).
- lesson.md:197 — "is always over 100 Ω": the graph starts at R₂ = 0, where the series line is exactly 100 Ω. "at least 100 Ω" fits the figure.

## Checked
- One recompute script, my own formulas, for every number: Ohm's-law recall 60 mA and the 600 mA, 17 A and 0.60 kA distractors; koe-1 40/30/20 mA, U₁ 4/3/2 V, U₂ 2/3/4 V; koe-2 I₁ 60 mA, I₂ 120/60/30 mA, I 180/120/90 mA, R 33.3/50/66.7 Ω; graph 50, 66.7, 300 Ω; worked example 30 Ω, 90 Ω, 0.10 A, 3.0 V, 0.033 A, check 0.067 A and 6.0 V; error item 0.0833 1/Ω → 12 Ω; transfer 0.30 A, mistakes 0.109, 0.60 and 0.598 A; check 2 5.4 V, mistakes 3.6, 4.5 and 9.0 V; misconception 0.20 A; exit 115 Ω and 40 Ω. All agree with lesson-answers.py and the text.
- The series and parallel derivations: the current or voltage cancels correctly. The ideal battery and zero wire resistance are stated in the Key idea, the worked example, the transfer task, check 1 and the sim's model box.
- Causality: charge is conserved, so current is not used up; energy becomes internal energy that is transferred as heat (guardrail wording kept); a parallel branch keeps its voltage, so the other branch currents stay the same.
- Predictions: exactly one correct option in each. Every distractor's feedback is right and quotes the model values the sim shows (40.0 mA, 4.00 V, 120 mA, 50.0 Ω).
- Experiments: mode, U and R₁ locked, only R₂ varies. simState has I1mA, I2mA, U1, U2, ImA and R. The koe-2 capture shows 120 mA, 60.0 mA and 50.0 Ω at the initial state.
- sim.js solve() implements exactly the lesson's model; its readouts round to three significant figures. The dot speed is proportional to the current and scaled uniformly, so the branch dots add up to the main-wire dots. The ammeter sits in the main wire.
- The graph's polyline coordinates match R = R₁ + R₂ and R₁R₂/(R₁+R₂) to scale.
- The transfer figure (12 V; 20 Ω in series with 60 Ω ∥ 30 Ω) matches the task data. The mixed-connection figure's topology matches steps 1–5.
- Scope: within FY6 "vastusten kytkennät". Power is only pointed forward to the power chapter.
- The model answers (conclusion, check 3) and the exit ticket agree with the theory.
