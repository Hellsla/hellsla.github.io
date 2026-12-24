VERDICT: PASS
CONTENT-HASH: fceaef7a66eca0e9

## Blocking

## Polish
- assets/sims/fy4/fy4-6/sim.js:146 — (carried over; sim.js unchanged) the velocity arrow is capped at 70 px, reached at about 2.1 m/s; the printed v is right — choose a scale that covers about 3.3 m/s.

## Checked
- Delta only, with the git diff of inquiry.json since the last passed report; the rest stands on that report.
- check-2 recomputed at 22°: tan = 0.4040 (answer 0.404, shown 0.40); mistakes sin 0.3746 and cos 0.9272 match their feedback; no 17° is left.
- The page's own check function, run in Node: 0.40 and 0.404 accepted, 0.375 and 0.93 rejected (sin is 7.3 % off).
- check-2 diagram: N 9.096 and F_μ 3.675 for G 9.81, sum zero; friction up the slope, components dashed.
- exp-1 new text against sim.js: the point becomes a ring when sliding, F_μ falls from 8.60 N (26°) to 5.24 N (27°), and the start button shows the motion.
- Option pictures a–d: one correct (G down, N perpendicular, friction up the slope); b, c and d each have the one error their feedback names; descriptions match.
- lesson.md: "maan lepokitka työntää jalkaa eteenpäin" is right (the foot does not slip) and matches the theory paragraph above it; "yksikköineen" changes no physics.
- Figures seen in a separate headless render of the built page's SVGs with plain letters instead of KaTeX; the whole page and the simulation were not run.
- Hash the same at the start and the end.
