VERDICT: FAIL
CONTENT-HASH: 20f58c4e42ca67dc

## Blocking
- inquiry.json:302 (siirto, solution "Force diagram") — A, Minor: "The force of the car on the hook does not belong in the force diagram of the trailer, because it acts on the car." The car's force on its own hook is not an interaction between two objects, and it is not the force the task means. The force left out of the diagram is the trailer's force on the hook, the reaction to $\overline{F}_{\text{CT}}$. The Finnish source has the same error ("Auton voima koukkuun"). Fix: "The force of the trailer on the tow hook does not belong in the force diagram of the trailer, because it acts on the car." Fix it in fi too.
- inquiry.json:302 (siirto solution) — A, Minor: one force has several names. Air resistance is $F_\text{d}$ under Given and Formula, $\overline{F}_\text{a}$ in the force-diagram text, and the drawn `voimakuvio` labels it $\overline{F}_\text{i}$. The hook force is $F_{\text{CT}}$ in the text but $\overline{F}_{\text{AP}}$ in the figure. This breaks the checklist rule that names in the text match the figure. Fix: in the English fence, use `F_CT` and `F_d` (or whatever labels the fence supports) and write $\overline{F}_\text{d}$ in the text.

## Polish
- lesson.md:68 (systeemit) — Minor: in the A+B diagram, the total weight $\overline{G}_A+\overline{G}_B$ is drawn as long as $\overline{G}_A$ alone in the left panel. Make it longer, or say that the panels have different scales.
- inquiry.json:199 (tormays) — "At the front of each cart there is a force sensor": B is at rest, and its sensor must face A, so it is at B's rear. Write "on the side facing the other cart".
- lesson.md:262 — "the sum of the thrust and the air resistance is always zero": write "vector sum" (or "net force"), because the magnitudes add to $2F_1+F_\text{d}\neq 0$.
- lesson.md:258 — "48 kN is taken as an exact value … needs no rounding": $96\,\text{kN}$ simply has the two significant figures of the data, so give that as the reason.
- inquiry.json exp-1 mistake 5.625 — the feedback calls this "equal steps", but the value comes from extrapolating $s$ linearly in $F_\mu$ (4.5 + 1.125). Say "you assumed the distance grows linearly as the friction decreases".

## Checked
- I recomputed all lesson-answers.py values in one script, and they agree: 96 kN; 98.1 N; push 9.0 m/s² and 130/110/100/90 N; s 1.125/2.25/4.5/12 m and t 0.75/1.5/3.0/4.0 s; 680 N and 160 N.
- exp-1: the 5.0 N case gives $s = v_0^2 m/(2F_\mu) = 9.0\,\text{m}$, still inside the 12 m track. The tolerance and all three mistake values are consistent.
- sim.js implements the model: a uniform push over 0.50 m, $F = ma+F_\mu$, constant friction, no friction at rest. `simState` s, tl and vl are measured from the release, and v0 = 3 is reachable (slider 1–3, step 0.5).
- Collision data (figures.py): sin² pulse from 0.05 to 0.15 s with peak 4.0 N. At 0.07 s it reads ±1.31/1.37 N, matching "about 1.4 N". The impulse of 0.20 N·s gives Δv_A ≈ 0.40 m/s, which is plausible. Exactly one option is correct.
- First law, third law, system and internal forces, and the rocket caption are correct. The causal wording is right: friction, not a used-up force.
- Force diagrams (curling, skaters, car, aircraft, lamp model) have the right forces, directions and equal lengths where at rest or at constant velocity. No third-law pair is drawn on one body, and velocity is drawn in blue off the body.
- check-1 (conveyor: no friction), check-2 (contact pair) and check-3 (lamp) each have one correct option or model, and the distractor feedback is right.
- The worked example is symbolic first. The third law turns the engine's push on the gases into thrust, and the first law gives $F_\text{d}=2F_1$.
- The exit ticket and glossary terms agree with the theory.
- Scope is FY4: interaction, force and Newton's first and third laws.

## Scores
- Dimension 1 (physics correctness): 4. The physics is sound throughout; the one wrong sentence is the misnamed force in a transfer solution.
- Dimension 6 (internal consistency, physics): 4. Symbol names drift inside one solution; everything else agrees.
- Severities: both Blocking items are Minor (A). All Polish items are Minor.
