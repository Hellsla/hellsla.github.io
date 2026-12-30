VERDICT: PASS
CONTENT-HASH: e8fb7d13dd5a5906

## Blocking
None.

## Polish
None.

## Checked
Delta review, not a full review: one label in assets/sims/fy14/magnetic/sim.js (magnetic force arrow with the electric field on, F_B -> F_m, subscript upright).

- The label sits on the arrow computed from q v x B, so it names the right force; the electric force keeps its own label F_E. No calculation, arrow or `simState` value changed.
- Captures with the field on (1280 and 390 px): proton, B into the page, v down to the left: v x B points down to the right, as drawn; F_E points up along E. F_m is readable in both.
- F_B is used nowhere else in the unit's texts or the simulation, so no old symbol remains. With the field off the single force is still F, as in unit.md.
