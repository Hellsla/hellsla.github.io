VERDICT: PASS
CONTENT-HASH: bfff422659ff41cb

## Blocking
(none)

## Polish
- lesson.md:208 — "$\mu = F : mg$" is Finnish colon division and reads oddly in English — write $\mu = \dfrac{F}{mg}$.
- inquiry.json exp-1 question — the student must reach $\mu_0 = \tan\alpha_0$ before the theory stage. Hints 2 and 3 carry it, so it is workable, but hint 1 is a bare question. Name the balance along the slope in hint 1.
- inquiry.json virhe, wrong-option feedback — each one ends "The error is in the direction of the normal force", which gives the answer away to a student who picked a wrong option and has not found the error. Say only why that option is not an error.
- inquiry.json pred-2, second option's feedback — "a greater mass accelerates less for the same force" is a loose half-reason beside the correct cancellation. Replace it with "the net force grows in proportion to the mass".
- lesson.md:155 and :197 — the figures `kalteva-ydin` and `kalteva` have the same description. Check that the second figure adds something (the angle construction); otherwise cut one.

## Checked
- Learning path: the prerequisites (free-body diagram, components) are stated, and the hook question is answered by the conclusion `explain`. The slot goals are covered: weight, static and sliding friction, the inclined plane, μ from the limiting angle, and friction in the direction of motion (truck, walking).
- Predictions: pred-1 and pred-2 can be refuted by the tables. Experiment 1 locks the surface and the mass and varies the angle. Experiment 2 locks the angle and varies the mass. The reveal minimums (3 and 2) fit what the intros ask for.
- Feedback repairs the misconceptions (friction constant, friction decreasing with N, heavier means faster). Model values are labelled as such, and the conclusion states that the mass-independent limiting angle was not measured.
- Workload is one lesson. The spring-balance interpretation, the recall, the reflection and the transfer task are optional or short.
- The worked example has eight single-step stages. The free-body diagram comes before the equations, and symbolic work comes before substitution. The reasonableness check is real, with 4.1 m/s² without friction against 1.5 m/s² with it.
- The force-diagram plan is met. `virhe` is the error task, `valitse` the select task with one error per distractor and feedback that names it, `siirto` and `check-2` the equations tasks, and `check-3` the draw task with criteria and model_figure. The solutions I read draw the diagram before the equations.
- Tarkista: check-1 (150 N against a 400 N limit) tests the real misconception. check-2 (μ = tan α) has distractors that are sin and cos slips. The explain criteria are observable.
- The exit ticket (limiting angle, walking friction, mass versus weight) covers the core ideas.
- Not verified: the packet has no captures and check_lesson.py had not run. I did not judge the 360 and 1280 px captures, the simulation text behind its boxes, the figure bodies or the Finnish. I read the figure descriptions only.
- The buoyancy and drag clarification is only a definition paragraph. The slot says "can", so this is acceptable.

## Scores
- 2 Activities fit the topic: 4. The tilt experiment emerges from the model and can refute the prediction. Experiment 2 is the sim recomputing a formula, which is mild.
- 3 Lesson form: 4. The staged example and one-idea paragraphs are good. I could not see the figures.
- 4 Exercises and checks: 4. Tasks are varied and the solutions are complete.
- 5 Language (English): 4. Only the colon-division slip.
- 6 Phone usability: not assessed (no captures).
- Findings: all five are Minor.
