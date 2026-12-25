VERDICT: PASS
CONTENT-HASH: 19ac08d34ed614a3

## Blocking
None.

## Polish
- lesson.md:89 — "Kuun vuorovaikutus on heikompi" names one party only — "Kuun ja astronautin välinen vuorovaikutus" (repeated from the previous report).
- inquiry.json:107 — "Voimamittari mittaa sitä, vaikka mittarin alla ei olisi mitään" holds when the meter is held still (in free fall it reads zero, as the ISS caption implies) — "Paikallaan pidetty voimamittari mittaa sitä …".
- inquiry.json:367 — the scale reads the bottle and the water together, but the right option gives all $1{,}5\,\text{kg}$ to the water — "Vesipullon massa" in the options, or say that the bottle's own mass is negligible.
- lesson.md:33 — the aria-label speaks of "mittauspistettä", but the points are the text's example values — "pistettä".
- lessons/FY3/fy3-1/sim.js:65 — the readout gives Jupiter's g as 24.80, one figure more than the table's 24.8 — show the value with the table's decimals.

## Checked
- Every number of the theory, worked example, options, feedback, mistakes, hints, numeric solutions and exit ticket recomputed in one script with own formulas: all agree ($72.67\,\text{N}$, $8.8\,\text{m/s}^2$, $1177.2$ and $445.2\,\text{N}$ among them).
- Each choice task has exactly one right option; the distractors are wrong for the reason the feedback gives.
- Built page of this language run in the browser at 24 settings (1, 2, 5, 10, 20, 30 kg on all four bodies): G = mg, stretch, arrow and bars right at every one, no page error.
- Arrow after the code change: total length still proportional to G; only the 3 px floor breaks it, below 20.5 N, as `howto` says (20 N).
- exp-1 locks the body, exp-2 the mass; the recorded keys G, m and g exist in `simState`.
- Graphs checked from their coordinates: the three points and the line of (F, x), and the Moon, Mars, Earth and Jupiter lines, are to scale.
- Force meter figure: 2x and 2G are twice x and G. Backpack picture: extensions 1 : 6 when the unloaded spring is about 40 px of the 1000 px picture.
- Scope: force as a measure of interaction only; the link to $g$ as an acceleration is pointed to FY4, not used.
- Simplifications kept (C): "amount of matter" for mass, constant g at the surface, Jupiter's cloud-top level.
- Hash the same at the start and at the end.
