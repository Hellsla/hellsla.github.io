VERDICT: PASS
CONTENT-HASH: d10978b80464e4ba

## Blocking

## Polish
- lesson.md:242 — "only if the gas is cooled before the piston is returned" is too narrow: cooling during the return also works (Stirling, Carnot) — "before or while the piston is returned".
- lesson.md:65 — "The theory of cyclic processes is not covered in this course", while B 321 places the cycle process in this chapter — reword.
- inquiry.json:63 (pred-1, 200 J) — "the piston does work only when it moves": the work asked is the gas's — "the gas does work only when the piston moves".
- inquiry.json:255 (avoin-1) — the model answer gives η = 7.1 %, the readout shows whole per cents (sim.js:131: 7 %) — same precision in both.
- sim.js:375 — the English readout shows a decimal comma (ΔV = 1,00 l) — use a point.

## Checked
- The lesson was edited during the review: `W` became `W_g` in the figures pv-work and piston-work and their aria-labels, nothing else. The full review was done on the version before it; the edit was then judged from its diff and the rendered figures. It removes a sign contradiction with $W = -p\,\Delta V$ in the first law.
- Hash the same before and after that second look; all listed files read.
- Recomputed with own formulas: W 200/300/400 J, ΔU 300/450/600 J; cycle A 500/500/0 J; B at 160/100/40 kPa: W 40/100/160 J, η 7.1/15.4/21.6 %; 60 K.
- Also 250 J; 240 and 360 J; 38.0 %, 310 MW, 88.0 %, 60 MW; 2000/1250/800 MW, balance closes; 22.5 MW; 450 J; exit ticket 100 J, 18 and 42 kW; all mistake values.
- This language's preview driven in a browser: both experiments recorded through their tables with the values above; no page errors.
- Recording an unfinished run is now refused (earlier item fixed).
- Cycle B in real time follows the model; drawn net area = W, ΔU of a cycle 0.
- Second law, efficiencies and coefficient of performance consistent; every choice has one right option.
- Figures: labels read in the source, drawings viewed in the Finnish captures.
