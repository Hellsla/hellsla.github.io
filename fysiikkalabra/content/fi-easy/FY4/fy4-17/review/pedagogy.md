VERDICT: PASS
CONTENT-HASH: cc9767f41f9e549c

## Blocking
(none)

## Polish
- assets/sims/fy4/fy4-17/sim.js (velocity arrow) — in the steel-sinking state at 1280 px the blue velocity arrow runs through the bench and out of the canvas, so its open head and the label $\overline{v}$ are cut off at the bottom edge. The same happened before the change, so it is not new. Fix: cap the arrow length so its head stays inside the canvas.
- assets/sims/fy4/fy4-17/sim.js (ice cube) — the ice cube held at depth is pale blue on blue water. Its outline separates it from the water, but only just. The tint over the submerged part could be a little weaker for light materials. It is still legible.
- assets/sims/fy4/fy4-17/sim.js (held cube) — the rod force $\overline{F}_\text{p}$ is drawn as a dot when it is almost zero (ice, $0{,}81\,\text{N}$). This is correct and unchanged. A student may not read it as "a very small force". The readout beside it gives the value, so this is only a note.

## Checked
- Read the whole packet: course goals, slot, lesson text, all four experiments, the explain item, the siirto task, the three checks, the exit ticket, the sim-spec and the force-diagram section.
- Learning path and activities are unchanged by this diff. They fit the topic: three predictions with misconception-based distractors, and experiments that can refute them (different material at the same volume, floating, depth). Experiment 4 (mercury) is optional and sensible. The workload is one lesson.
- Force-diagram plan: identify (check 1, one error per distractor figure, feedback names it), draw (check 3, `draw: true`, model figure) and equations (check 2, siirto). Solutions have the diagram before any equation.
- Looked at the before and after captures of the simulation: floating birch, sinking steel, ice held by the rod, steel on mercury, and the whole simulation at 360 px.
- The drawing change helps learning. The submerged part of the cube is tinted, which shows $V_\text{syrj}$ in the picture. The water and the mercury look different, and the glass tank and the rod are recognisable.
- The force diagram, labels, positions and readout are unchanged. The force arrows and the velocity arrow keep different colours, and the line styles still differ (solid red force, blue velocity), so colour is not the only cue.
- At 360 px the situation picture, the force diagram, the controls and the readout all fit. The usage, assumptions and calculation texts are behind their closed boxes, and the visible lead is under 30 words.
- The decoration (wall, bench, highlights) is quiet and does not cover any teaching element. The lesson's Finnish was not changed, so no new language findings.
- The hash was `cc9767f41f9e549c` at the start and at the end.
