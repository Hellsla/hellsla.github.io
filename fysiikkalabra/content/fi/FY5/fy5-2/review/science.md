VERDICT: PASS
CONTENT-HASH: 9fa7ec3c62b83341

## Blocking

(none)

## Polish
- inquiry.json (`simulaatio.howto`) — the text says the ball at the foot of the plumb line is red when the common centre of mass is not between the supports. sim.js `situation()` draws the line and the ball only when `!M.tip`, so the ball is never red: at x₂ = 3,0 m, x_k = 3,8 m, 40 kg the line, the ball and the label x_pp are gone (seen in the preview). The physics is right and x_pp stays in the readout and the table — fix: draw the red ball in the tipped state too, or say that the line disappears when the plank tips.
- lesson-answers.py (error task comment) — "supports 0,5 m and 3,0 m" is the task's 1,5 m and 1,0 m from the middle; saying both would help the next checker.

## Checked
- Read: the whole packet (lines 1–1212: lesson.md, inquiry.json, lesson-answers.py, exit-ticket.json, sim-spec.md, sim.js, guardrails) and docs/force-diagrams.md (the tool cut its middle; the reviewer checklist was read in full).
- Recomputed with my own two-support function: log 196,2 / 392,4 N; diving board 1079,1 N and N = 1962 N; seesaw 294,3 N; every listed mistake value (981, 883, 1962, 188, 235).
- Experiment 1: 98,1/98,1, 78,5/117,7 and 49,1/147,2 N. Experiment 2: N₁ = 47,1 N at 3,2 m, 0 at 3,5 m with x_pp = 3,0 m, negative after it. All agree with the feedback and the conclusion.
- Both experiments lock everything but the varied parameter, and simState gives N1, N2, xpp and kaatuu.
- Tipping figure: tan 30° = 0,577 against b/h = 1,0 and 0,375; the drawn plumb lines land inside and outside the base.
- Force diagrams (plank, log, board, seesaw, four options, the faulty one): only forces on the plank, right directions, N on the outline, lengths to scale; the faulty one has the single intended error.
- Bolt force: downwards, checked about the support and about the bolt.
- Component method F sin α · r equals F · r sin α; the figure's parallel component passes through the hinge.
- Every choice has exactly one right option; the distractors' feedback is right.
- Simulation run in the preview: tipped state, readout and x_pp = 3,20 m correct.
