VERDICT: PASS
CONTENT-HASH: cedef3e89096662a

## Blocking
(none)

## Polish
- lesson.md, Worked example "Reasonableness" — "the friction must be about half of the weight, $11.8\,\text{kN}$" reads as if half the weight were 11.8 kN. The weight is 11.8 kN and the friction 6.0 kN. Fix: "the friction must be about half of the weight, which is $11.8\,\text{kN}$, so about $6\,\text{kN}$."
- lesson.md, "Common misconception" — one paragraph of about 190 words, over the 120-word rule. Split into three: what students think, what really happens in the car, the rotating-frame remark and the arrow-of-its-own mistake.
- inquiry.json `virhe` — the prompt already names the force "the centrifugal force", and every wrong option's feedback ends "The error is the force F_cf". The task is then mostly a recognition item and the feedback restates the answer. Fix: call the arrow only "the force from the top face" in the prompt, and have the wrong options' feedback say what that option misses (the net force is not zero at the top).
- lesson.md, Apollo 8 photo — it sits after the Δv paragraph and does not illustrate it; the caption is the only link. Move it beside "Centripetal acceleration points to the centre", or add a sentence tying it to the idea (the centrifuge needs a net force towards the axis).
- inquiry.json workload — the core path has two predictions, one experiment of six rows with a numeric task, an explain item, three Sovella items, the exercises, three checks and the exit ticket. That is an hour or a little more. Consider making `siirto` or `valitse` optional.

## Checked
- Learning path: the hook asks what holds a car in a bend and whether the outward push is real. Neither the prediction texts nor the hook give the answer before the student commits. The prerequisites (period and speed, free-body diagrams, static friction) are named.
- Both main predictions can be refuted. Experiment 1 gives the fourfold friction and the grip limit, and the car drifts over the outer edge at 25 and 30 m/s. The pred-3 experiment (mass) can refute "the heavy car slides first".
- The variable control is correct: experiment 1 locks r, m and surface and varies v; experiment 2 varies only m.
- Wrong options' feedback repairs the misconception (the square of the speed, no outward force, friction perpendicular to the velocity). Right options cite model values.
- The simulation capture at 390 px is legible: the picture, then the forces and the friction bar, one reading column, controls with colour and labels. Explanations are behind three closed boxes. A speed control is present.
- The theory figures (Δv, the bend, crest and dip) are uncluttered, with colour and arrow labels. The crest/dip figure has weight and support force to scale and is legible at 390 px.
- Worked example: seven stages, symbolic first, the diagram before the equations, a reasonableness check. It does not repeat any exercise or task.
- Slot goals: a_n = v²/r, direction, and Newton II with a free-body diagram. Crest and dip are an application of the same idea, not an extra goal.
- Check items: the concept choice has misconception distractors; the "draw it yourself" task has observable criteria; the exit ticket tests the core ideas (the door force, v², the crest).
- Not judged here: the exercises (their own review) and the deterministic checks.
