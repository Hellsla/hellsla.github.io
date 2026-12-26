VERDICT: PASS
CONTENT-HASH: b9dcc351edbe2fcc

## Blocking

## Polish
- lesson.md:88 — P = UI for the two-conductor AC line assumes voltage and current in phase (power factor 1); the power factor appears only in the later three-phase section — add "kun virta ja jännite ovat samanvaiheiset" (C, the model is declared simplified).
- inquiry.json:108 — in the transformer view one drawn loop stands for 50 turns (N₂ = 50 shows a single loop), which is not said — add it to `model`.
- inquiry.json:108 — the town-side voltage falls below 20 kV with the line loss (19,9 kV at the defaults), because the step-down ratio is fixed; `model` does not say so — add one sentence.
- assets/sims/fy7/fy7-8/sim.js:83 — `sig` rounds 0.002875 A to 0,00287 (floating point; 0,00288 expected), at N₁ = 1000, N₂ = 50, R = 200 Ω — trivial.
- lesson.md:77 — "kierrosluvut" usually means rotational speed — "kierrosten lukumäärät", as elsewhere.

## Checked
- Numbers of lesson-answers.py recomputed with my own formulas (29 compared): all agree; the 20,0 V of the check question too.
- Worked example: symbolic first, 1980 turns, 81,82 → 82 A, 9,0 MW on both sides, rounding justified.
- Line view run in the browser at six settings: I, P_h, share, delivered power and ratio match my model; at 20 kV, 200 MW, 150 km the transfer is declared impossible and P_h is null.
- Transformer view run at three settings: U₂, I₂, P and I₁ match an ideal transformer with a resistive load; the note on constant load resistance prevents a contradiction with "voltage up, current down".
- koe-1 isolates U (view, P, l locked); its keys exist at 50, 100, 200 and 400 kV: 96, 24, 6,0, 1,5 MW.
- avoin-1: 1,98 % at 60 km, 2,31 % at 70 km, 30 km at 200 MW, 240/250 km at 220 kV: correct.
- Choices: exactly one correct option each, feedback right; the numeric mistakes reproduce the errors they name.
- Causality and conditions: changing flux, DC case with the switching pulse, resistive load, √3 UI cos φ with line voltage: right, inside FY7.
- Loss graph is to scale (24,5 % at 70 kV; 12, 3,0, 0,75 %); transformer and grid figures agree with the text.
- Theory, summary, feedback, model answers and exit ticket say the same.
