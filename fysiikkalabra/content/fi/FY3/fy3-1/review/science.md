VERDICT: PASS
CONTENT-HASH: 30e1de784f8879b3

## Blocking

## Polish
- lessons/FY3/fy3-1/sim.js:112 — at 10 kg (experiment 2) the arrow is 3 px on the Moon and on Mars (3 px floor; proportional values 0.7 and 1.6 px) and 4.4 px on Earth, so it is hardly readable there, though `howto` tells the student to follow it. The ruler pointer, bars and readout carry the comparison correctly. — In `howto`, say that the arrow is easiest to follow with large masses.
- lesson.md:97 — the formula's label says "Maan pinnalla", but the same formula is used for the Moon, Mars and Jupiter. — "taivaankappaleen pinnalla".
- lesson.md:99 — "juuri paino antaa sille kiihtyvyyden $g$" touches force as a cause of acceleration, which the slot leaves to FY4. It is correct and points to FY4. — Could be shortened to the pointer.
- inquiry.json, check-c2 — the scale reads 1,5 kg for a bottle of water, and the options give this as the water's mass; the bottle's own mass is ignored. — Say "vesipullo" in the options, or that the bottle's mass is not counted.

## Checked
- Both round 1 blockers are fixed (browser, nine settings): the arrow is 110 px · G/2480 N with a 3 px floor, starts at the weight, and at 100 kg on Jupiter fits the canvas with its head.
- `simState` G, stretch and arrow are proportional to G at all nine settings; bars are proportional at the current mass; the code comments and sim-spec.md agree.
- Recomputed: robot 1177.2 and 445.2 N; retrieval 4.5 cm; calibration 3.5 N; flour 4.91 N; water 14.7 N; exit ticket 7.5 cm, 130 N, 780 N.
- Numeric tasks: siirto 72.7 N (mistakes 19.44, 117.72, 7.41); check-2 8.8 m/s² (0.114, 44.9).
- Every choice item has exactly one correct option; the feedback's physics and numbers hold.
- Experiments 1 and 2 isolate mass and body; the sim gives m, g and G.
- Graphs (F, x) and (m, G) are to scale by coordinates; force-meter figure: G and 2G act on the blocks, x and 2x; the backpack picture is consistent with 1:6 stretches.
- Mass, weight and interaction agree in theory, summary, feedback, model answers and exit ticket; the spring's proportionality has its condition.
- Hash the same at the start and the end.
