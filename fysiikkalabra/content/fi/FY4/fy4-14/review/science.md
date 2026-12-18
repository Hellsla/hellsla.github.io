VERDICT: PASS
CONTENT-HASH: 92267f850b912ebb

## Blocking

## Polish
- assets/sims/fy4/fy4-14/sim.js:1158 — before *Käynnistä* (t = 0) the readout shows $a = 9{,}8\,\text{m/s}^2$ but the tilannekuva draws no acceleration arrow (`if (t > 0)`); this predates the drawing change and misleads no one, but showing $\overline{a}$ at t = 0 would match the readout and the first panel of figure "pudotus".

## Checked
- Whole packet read: lesson.md (theory, figures pudotus/vt/ylos/varjo/esimerkki, example, misconceptions, summary), inquiry.json, lesson-answers.py, exit-ticket.json, sim-spec.md, sim.js, guardrails and force-diagram checklist.
- `git diff origin/main -- sim.js`: only drawing changed (sky gradient, two cloud layers, gradient shading of suit/rig/skin/canopy, white-edged open-head v and a arrows, graph glow and present-point ring, axis heads); `drag`, `state`, `advance`, constants, simState keys and the force diagram are byte-identical.
- One script recomputed, independently of lesson-answers.py: terminal speeds √(mg/k) 47,6 / 54,9 / 61,4 m/s, head down 88,6 m/s, canopy 5,11 m/s; canopy peak F_v 3,92 kN = 5,0 G; example a = −18,4 m/s² (up); siirto 303,9 N and its mistakes 367,9 / 573,2 / 671,75 / 735,75 N; check-2 627,8 N and 352 — all agree.
- Figure "vt" read off its pixels: plateaus 47,6 and 61,5 m/s, values at 5 s 36,9 and 40,7 m/s (model 36,8 / 40,7), free-fall line slope 9,79 m/s² — to scale as claimed.
- Sim drawing: clouds move up as the jumper falls (correct relative motion), v and a arrows stay blue/orange beside the body with open heads, forces red only in the voimakuvio, F_v at the lower face in free fall and at the top under the canopy; 1280 px capture viewed.
- Experiments: exp-1 locks posture and canopy, varies m; exp-2 locks m and posture, varies varjo; exp-3 locks m and canopy; measured keys G, vT, Fv, FvMax exist in simState (FvMax/vT after the run).
- Predictions and checks: exactly one correct option each; distractor feedback physically right (no reversal under the canopy, F_v = G at terminal speed, no forward force).
- Force diagrams (pudotus, ylos, varjo, esimerkki, valitse a–d, check-3 model): interactions Earth and air only, directions and relative lengths match the motion, ΣF drawn apart, equations follow the diagrams with stated positive direction.
- Model limits stated (constant air density, no buoyancy, still air, start at rest relative to air, F_v = kv² not taught); scope qualitative per slot.
