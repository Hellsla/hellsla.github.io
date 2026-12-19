VERDICT: PASS
CONTENT-HASH: 0e582a1017bfbb11

## Blocking

## Polish
- lesson.md "The force between two current-carrying wires" — B₁ = μ₀I₁ : (2πr) and the pre-2019 ampere definition both need long straight parallel wires, and the text does not say so (for the ampere also the same current in both wires, in a vacuum) — "…when the same current in two very long parallel wires $1\,\text{m}$ apart in a vacuum gives…".
- inquiry.json check-1 correct feedback — "turn the loop back after half a turn" does not match the theory and the pysähdy, where the forces turn the loop back once it passes the position perpendicular to the field — "once the loop has passed the position perpendicular to the field, the forces would turn it back".
- inquiry.json tarkistus-3 model — "so the coil would not move": the net force is zero, but a field across the axis could still give a torque — "no net force would act on the coil, so it would not move along its axis".
- lang/en.json sims.fy7-4 pituus_lyhyt / pituus_pitka — the English select shows "2,5 cm" and "5,0 cm" with a decimal comma (seen in fy7-4-sim-1280.png). Everything else on the English page uses a point — "2.5 cm", "5.0 cm".
- lesson.md loudspeaker, last sentence — "internal energy of the coil and the magnet": it is mainly the coil, and the guardrail wording goes on "which is transferred to the surroundings as heat".

## Checked
- The diff since main changes only how sim.js draws: background, table and shadows, shaded stand, scale and pole pieces, layered copper wire, white edges under field lines and arrows. `state()`, the force sign, simState, the adapter, the controls and the texts are unchanged.
- English sim capture at 1280 px: the new drawing renders with decimal points on the canvas and in the readout (245.30 g). The before/after captures from the Finnish page are identical in readings, arrows, ⊙/⊗ and α arc. At α = 0 there is no force.
- One script recomputed every number with my own formulas: pysähdy 0.25 N; the example 4.90 m and 6.98 ≈ 7.0 N, about 70 × the weight of 10 g; kertaus 10 / 5.0 µT; the sim's 247.75 / 242.85 g and Δm 2.45 / 1.22 / 1.22 / 2.12 g; F = 0.0240 N and B = 0.080 T; virhe 0.15 N (cos 0.26, IlB 0.30); siirto 2.0 mT and 0.60 N, mistakes 0.0060 / 3.77 / 0.30, about 60 g and 40 × Earth's field; check-2 0.20 N (0.346, 0.40); exit 0.30 N; the ampere 2·10⁻⁷ N/m. All agree with the text and with lesson-answers.py.
- Directions checked by cross products: swing figure and hand rule, motor (anticlockwise), speaker (toward the cone), wires, angle figure (into the page), exit ticket 2 (east × north = up), and the sim's F > 0 for I > 0 with B to the left.
- koe-1 and koe-2 each lock everything except their varied parameter. The initial values exist, and simState gives `lukema`.
- Every prediction and check has exactly one correct option, and every distractor's feedback is correct. Scope matches the slot.
