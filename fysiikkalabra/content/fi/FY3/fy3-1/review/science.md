VERDICT: PASS
CONTENT-HASH: 50916d77f03ddd03

## Blocking

## Polish
- lessons/FY3/fy3-1/sim.js:112 — the 3 px floor gives a 1 kg weight the same arrow on the Moon, Mars and Earth (proportional lengths 0.24, 0.54 and 1.44 px), though `howto` (inquiry.json:112) tells the student to follow it. Ruler, bars and readout stay right, and experiment 2 (10 kg) is distorted only on the Moon (3 instead of 2.4 px). — Add to `howto` that the arrow is easiest to compare with large masses.
- lesson.md:97 — the formula's label says "Maan pinnalla", but the lesson uses the same formula for the Moon, Mars and Jupiter. — "taivaankappaleen pinnalla".
- lesson.md:84 — nowhere is it said that the force meter shows the weight when the body hangs at rest; the space-station caption shows a case where it would not. Every use here is at rest, so no claim is wrong. — Add "kun kappale riippuu paikallaan" once.
- inquiry.json, check-c2 — the scale shows 1,5 kg for a bottle of water, and the options give this as the water's mass. — Say that the bottle's own mass is not counted.

## Checked
- Simulation in the browser, four bodies with 1, 10 and 30 kg: G = mg, stretch = 190 px · G/750 N and arrow = 110 px · G/750 N in `simState`.
- Ruler 0–750 N: the pointer reads 294 N (30 kg, Earth) and 744 N (30 kg, Jupiter); that arrow fits the canvas. Bars match their axis.
- Experiments 1 and 2 isolate mass and body; the initial 10 kg and the suggested 10–30 kg fit the new slider range; the sim gives m, g and G.
- Recomputed: predictions 98.1, 294 and 248 N; robot 1177.2 and 445.2 N; springs 9.0, 4.5 and 7.5 cm; calibration 3.5 N; flour 4.91 N; water 14.7 N; astronaut 130 and 785 N (780 with two figures).
- Numeric tasks: siirto 72.7 N (mistakes 19.44, 117.72, 7.41); check-2 8.8 m/s² (0.114, 44.9).
- Every choice item has exactly one correct option; the feedback's physics holds.
- Graphs (F, x) and (m, G) are to scale by coordinates; force meter x and 2x, G and 2G on the blocks; backpack stretches about 1:6.
- Mass, weight and interaction agree in theory, summary, model answers and exit ticket; the spring's proportionality has its condition; force as a cause of motion only points to FY4.
- Hash unchanged at the end.
