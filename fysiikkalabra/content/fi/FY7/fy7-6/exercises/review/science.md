VERDICT: FAIL
CONTENT-HASH: b84b4be25a1a3d4b

## Blocking
- B — solutions.md:109 (fy7-6-L2-04, Järkevyys) — "ja lisäksi pyörrevirtajarrun voima pienenee" is stated without a condition for a train at 250 km/h. The force falls with the speed only below the critical speed; a fast train's rail brake can be above it, where the force stays nearly constant or even grows as the train slows. The lesson now carries the condition "tavallisilla vauhdeilla"; the solution does not. — End the sentence at "$P = F v$", or write "ja pienillä vauhdeilla myös pyörrevirtajarrun voima pienenee".

## Polish

## Checked
- Delta review: only the diff was judged; the rest stands as approved earlier. Hash identical at start and end.
- Every new `mistakes` value recomputed from the task text with my own formulas, beside the correct answer: all 11 agree, each arises from the error its feedback names, and none falls in the accepted range.
- L1-03: 57,6 kJ is $\tfrac12 m (v_1 - v_2)^2$ and 108,9 kJ the initial kinetic energy; correct 100,8 kJ.
- L3-01: one drop 0,00145 K, fifty drops 0,0727 K.
- L2-04 answer 4,17 MW is right; the finding concerns only the reasonableness check.
- Time-voltage data task: 0,40 s to 0,10 s is a quarter, and the voltage grows 3,8-fold, "noin nelinkertaiseksi".
- Core-plate solution: at constant volume and resistivity $P \propto E^2$ and $E \propto d$, so $P \propto d^2$. The new mechanism is right and replaces the constant-resistance claim.
- lessons/FY7/fy7-6/answers.py runs with its asserts passing.
