VERDICT: PASS
CONTENT-HASH: 43c93b2c8786216f

## Blocking
None.

## Polish
- **Outside the delta, but a confirmed error that students see:** `assets/units/fy14/fx/reactors.js` line 266 (step 5) still gives W7-X's insulation faults as evidence that 3D coils are hard to build precisely (audit B1). en.wikipedia.org, Wendelstein 7-X: "The faults did not directly relate to manufacturing tolerances or to the fact that the coils were shaped in the toroidal as well as the poloidal direction." Delete the example, or call it an ordinary manufacturing fault.
- Outside the delta: `check-explain` still puts ITER's long burning plasmas in "the 2030s" (audit B10), and the `pulse-data` table gives 300-500 s where fy14-plasma gives 400-600 s (audit B9).

## Checked
- Delta since f811d9ee: one sentence of the hook in inquiry.json.
- "Are both built to hold their plasma in a ring" is right: ITER has had no plasma yet, and Wendelstein 7-X has run since 2015. It agrees with unit.md, the question that follows and the table, where ITER is a plan.
- Delta in `assets/units/fy14/fx/reactors.js`, step 5 "Risks and difficulties": the clause on W7-X insulation faults is gone, which resolves the first Polish item above (audit B1). The source says the faults did not directly relate to tolerances or coil shape. The remaining text is correct and reads well, and nothing else in the unit refers to the clause.
