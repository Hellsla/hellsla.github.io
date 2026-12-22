VERDICT: PASS
CONTENT-HASH: bf4fde7dad987c82

## Blocking

## Polish
- lesson.md "The force between two current-carrying wires" — B₁ = μ₀I₁ : (2πr) and the pre-2019 ampere definition both need long straight parallel wires (the ampere also the same current in both, in a vacuum); the text does not say so — "…when the same current in two very long parallel wires $1\,\text{m}$ apart in a vacuum gives…".
- inquiry.json check-1 correct feedback — "turn the loop back after half a turn" does not match the theory and the pysähdy, where the forces turn the loop back once it has passed the position perpendicular to the field — "once the loop has passed the position perpendicular to the field, the forces would turn it back".
- inquiry.json tarkistus-3 model — "so the coil would not move": the net force is zero, but a field across the axis could still give a torque — "no net force would act on the coil, so it would not move along its axis".
- lesson.md loudspeaker, last sentence — "internal energy of the coil and the magnet": mainly the coil, and the guardrail wording goes on "which is transferred to the surroundings as heat".

## Checked
- Since the passed version (0e582a1017bfbb11) only lang/en.json sims.fy7-4 pituus_lyhyt / pituus_pitka changed ("2.5 cm", "5.0 cm"); sim.js, lesson files and inquiry.json are unchanged (git diff against c9aafd98af).
- English captures sim-390 and sim-1280: the "Wire in the field" select shows "5.0 cm" with a decimal point, matching the readout "l = 5.0 cm" and the display 245.30 g; the earlier decimal-comma Polish item is fixed.
- One script recomputed every number from the task data with my own formulas: pysähdy 0.25 N; example 4.90 m, 6.98 ≈ 7.0 N, about 70 × the weight of 10 g; recall 10 / 5.0 µT; sim readings 247.75 / 242.85 g, Δm 2.45 / 1.22 / 1.22 / 2.12 g; F = 0.0240 N, B = 0.080 T; virhe 0.15 N (cos 0.26, IlB 0.30); jump leads 2.0 mT, 0.60 N, mistakes 0.0060 / 3.77 / 0.30, about 60 g and 40 × Earth's field; check-2 0.20 N (0.346, 0.40); exit 0.30 N; ampere 2·10⁻⁷ N/m. All agree.
- Sim physics: F = I l B sin α, sign by d × B with B to the left gives F up for I > 0 at 90°; the magnet is pushed down, reading m₀ + F/g, consistent with the text and calc box.
- Directions by cross products: swing figure and hand rule, motor (anticlockwise), speaker (towards the cone), wires (attract/repel), angle figure (into the page), exit ticket 2 (east × north = up).
- koe-1 and koe-2 lock all but the varied parameter; initial values exist in the controls; simState gives `lukema`.
- Every prediction and check has exactly one correct option; each distractor's feedback is correct. Worked example symbolic first, rounding to two figures justified. Scope matches the slot (F = IlB sin α, wire–wire force, motor, loudspeaker).
