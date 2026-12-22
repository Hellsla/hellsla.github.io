VERDICT: PASS
CONTENT-HASH: 642fc50b2dfdd111

## Blocking

## Polish
- lesson.md:143: "the work done by a piston on a gas is calculated … as the product of force and distance". Add "with a constant (or average) force along the motion". The gas force grows during compression. siirto already says "average force".
- inquiry.json kokeile `calc`: "$v_x' = 2u - v_x$" is right only if the axis points along the piston's motion. Say so, or write the speed rule in words ("the speed increases by $2u$").
- lesson-answers.py computes only the recap. The worked example (110 J), siirto (5.4 J; mistakes 6.6 and 599.4), check-2 (30 J; mistakes 230 and 10) and exit-ticket 1 (180 J) are not computed there. All are correct by my recomputation.
- inquiry.json check-c2, the "temperature is transferred" feedback: "It measures the average kinetic energy of the particles" is said of a stone and water. Key idea limits this to a gas. Classically it still holds (C), but write "the thermal motion of the particles" so it matches.
- inquiry.json check-2 solution: "two significant figures, because all the transfers are given in whole joules". The real reason is that the sum is precise to whole joules (decimal places), not a count of significant figures.

## Checked
- One Python script recomputed every number from the task data with my own formulas: recap 9.0 J (900, 90, 90.1), worked example +110 J, pysahdy −30 J, virhe 160 J (wrong 340), siirto 5.4 J, check-2 30 J, exit ticket 180 J. All agree.
- I ran the simulation in Playwright (preview/en). Slow, insulated: W = 13.14 J, ΔU = W, T = 329.7 K, t = 19.0 s. Fast, insulated: 19.06 J, 346.2 K. Slow, conducting: W = 12.38 J, Q = −12.38 J, ΔU = 0, T = 293 K, p = 1.33 p₀. Every number in pred-1, pred-2, koe-2 feedback and the conclusion model answer matches. ΔT/W = 2.79 K/J = 1/C.
- Adiabatic check: (4/3)^0.4 · 293.15 K = 328.9 K, so the model box's "≈ 329 K, sim 330 K" is right. Piston speed ratios: mean 2D speed ≈ 213 px/s against 4 and 60 px/s gives 53× and 3.5× (box: "about 50" and "3.5").
- The sim.js diff since the last reviewed version only draws, plus the decimal sign. The physics (step, wall, bounce, update) is unchanged.
- koe-1 and koe-2 each lock the other parameter and vary only one. simState holds W, Q, dU, T, dT and p.
- The first law's condition (kinetic and potential energy unchanged) is stated. The melting example states pure ice and normal pressure. Heat is called a transfer of energy throughout, and the isolated system is defined correctly.
- Exactly one option is correct in every choice item, and each distractor's feedback is right.
- The sign convention is the same in the text, figures, worked example, virhe, check-1, exit ticket and sim bars.
- The model box names its limits: 40 particles, no collisions between particles, model values, and the real-pump caveat about heat transfer.
- Content hash (--lang en) was 642fc50b2dfdd111 at the start and at the end.
