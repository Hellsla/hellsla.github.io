VERDICT: PASS
CONTENT-HASH: 9f5e24e712b27716

## Blocking
None.

## Polish
- s9 gives the model $T = 2\pi\sqrt{L/g}$ in the text, and part a says the graph must give $g$ from the slope. The student still has to choose $T^2$ vs $L$ and compute $T$ from $t_{10}$, but this is the most scaffolded "choose the graph" task. Consider dropping "jotta g saadaan kulmakertoimesta" so the student also decides what to read from the graph.
- s10 part a says "(t, v)-kuvaajan suoran kulmakertoimesta" and part b "pinta-alana". These name the method. The task is a graph-reading and unit one, so this is acceptable, but a level-3 version would ask only for the acceleration and the distance.
- s1 c: the model answer does not say that a shared systematic start delay cancels when the two runners are compared. This would link c to d and make the answer more complete.
- s4 c asks the student to describe a graph that is not shown. This is fine as a reasoning task. A one-line note in the solution on how the intercept and slope separate offset and scale error would help.
- The coverage file `docs/coverage/<COURSE>.md` is not in the packet and does not exist in this checkout. I could not judge its gaps. `practice.py hash fy9-mittaaminen` returns the empty-input hash, so I used the unit hash from the packet (`units.py hash`).

## Checked
- Ten tasks with an authentic, invented context (the source note says so): hand timing, paper thickness and density, an unknown liquid, kitchen scale, video analysis of a toy car, a syringe and gas law, spring calibration, falling ball, pendulum, car braking. They differ in kind: calculation with uncertainty, graph construction, linearisation, error analysis, report critique, extrapolation, model validity. Variety is good.
- Each task has 3–5 parts of rising demand: calculate, then graph or interpret, then judge reliability or the model. Points per part are 3–5. Where I checked the criteria (s1 a, b), they add up to the points and are specific, with no points for irrelevant things.
- Titles name no model or formula. s6 part 1 states a claim to test, which is fair. s8 and s9 make the student choose the axes (s9 less freely, see Polish).
- Hints go from a guiding question to the method to the first step. The model solutions (s1 read in full) follow the seven steps, with symbols before numbers and a reasonableness check. "Hyväksytään myös" has real alternatives (the relative-uncertainty sum, a $0{,}2\,\text{s}$ hand-timing uncertainty). Common mistakes are present for every task.
- Workload: about 10 tasks and 90 min of unit time is plausible for a review unit. The intro states which tasks start from a ready graph.
- Finnish is clear and in the fi-easy register. Numbers with units are in LaTeX.
