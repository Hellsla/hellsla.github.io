# Audit (pedagogy): fy1-5 English lesson
Hash audited: 149d9f8c6d577024 (unchanged at the end). Basis: packet, figure catalogue, captures `fy1-5-sim-390.png` and `fy1-5-lab-1280.png`. Deterministic checks were not run in the packet.

## Critical
None.

## Major
1. **Direction and velocity are used but never taught.** Evidence: Formula section "In the examples of this chapter the object moves in the positive direction, so the velocity is positive"; Δs defined as "distance travelled" = s − s₀. Yet exercise L2-08 needs a decreasing position and its feedback says "the velocity … is negative". "Speed" and "velocity" are never distinguished (glossary: nopeus is signed, vauhti its magnitude). Fix: add to *Linear model* two sentences and a `pysahdy` on a position that decreases (negative slope, speed = |slope|), or move L2-08's negative-slope reasoning out.
2. **Experiment 1 cannot refute prediction 1.** Evidence: the simulation computes s = s₀ + vt and draws it; prediction 1 ("rising straight line through the origin", options "horizontal", "curve") is answered by anyone who did fy1-4. The brief warns that such an experiment confirms the program's arithmetic. Fix: have the student predict a value first (position at 7 s), or give the investigation a short noisy measured table (like L2-05) where proportionality has to be judged with scatter.
3. **Worked-example stage 7 holds four ideas.** Evidence: "Reasonableness" contains the estimate, then the JPL comparison (142.6 vs 143.05 AU), the Earth-orbit caveat and the verdict "agree to within about 1 AU". It compares a Sun-distance with an Earth-distance, a lot for a first course. Fix: keep only the quick estimate in stage 7; move the model-vs-observation comparison to its own stage or to the check task `tarkistus-3`.

## Minor
- Recap `kertaus` uses "(s, t) coordinate system" and slope Δt : Δs, the reverse of the lesson's (t, s) and speed. It can plant the inverted slope. Fix: ask it in (t, s) terms. Distractor "How long the line is" is weak.
- Photo `city-highway-light-trails` teaches nothing (caption: "does not show whether the motion was uniform"). Fix: replace with a stroboscopic photo or add a question tied to it.
- The s₀ ≠ 0 misconception is drilled six times (prediction 2, experiment 2, Find the error, check 1, L2-06, exit ticket Q2). Fix: make Find the error optional.
- Experiment 1 intro: "Also look at how the graph is drawn" is never asked about. Fix: delete or add a question.
- Worked example, conversion stage: "15.341 · 1/149 597 870.7 AU : (1/86 400 day)". Hard to read. Fix: km/s → km/day first, then → AU/day.
- `tarkistus-2` is titled "Reading a graph" but shows no graph.
- Find the error: two distractors are straw men ("convert to km/h", "triple the time also triples the speed").
- Simulation graph tick labels are tiny at 390 px.

## Scores
- 2 Conceptual clarity: 4. Mechanism, figures and misconception are strong; direction and velocity are a gap.
- 3 Pedagogical effectiveness: 3. Stages are present, but the prediction is easy and the sim only computes the formula.
- 4 Exercise quality: 4. See the exercise audit.
- 5 YO readiness: 4. Written justifications and data tasks exist; independent application is thin in L1–L2.
- 6 Experimental reasoning: 3. The investigation is deterministic; real data and uncertainty appear only in L2-05, L2-07 and L3-04.
