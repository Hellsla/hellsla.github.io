VERDICT: PASS
CONTENT-HASH: 73aa13d862d5abcf

## Blocking

## Polish
- lesson.md:197 — "Se on aina yli $100\,\Omega$": the graph starts at $R_2 = 0$, where the series total is exactly $100\,\Omega$ — write "vähintään $100\,\Omega$" or "yli $100\,\Omega$, kun $R_2 > 0$".
- assets/sims/fy6/fy6-4/sim.js:938 — the note under the canvas in sim-1280.png reads differently from the string in the code (the screenshot is older than the code change) — retake the screenshot so that review looks at the current text.

## Checked
- Recomputed in one script with my own formulas: kertaus 60 mA; koe-1 (R2 = 50/100/200 Ω: 40/30/20 mA, U1 + U2 = 6,0 V); koe-2 (I1 60 mA, I = 180/120/90 mA, R = 33,3/50/66,7 Ω); pysähdy 3,0 Ω; worked example (30 Ω, 90 Ω, 0,10 A, 3,0 V, 0,033 A, check 0,067 A, 6,0 V); virhe 0,083 1/Ω → 12 Ω; siirto 0,30 A, mistakes 0,109 and 0,60 (0,598) A; tarkistus-2 5,4 V, mistakes 3,6/4,5/9,0 V; misconception 0,20 A; exit ticket 115 Ω, 40 Ω. All agree with the text and lesson-answers.py.
- Graph to scale: the series line, the parallel curve (66,7 Ω at 200 Ω) and the marked points at R2 = 100 Ω (200 Ω and 50 Ω) sit at the right pixel positions.
- Derivations of both formulas start from the equations (I, then U, cancels out); conditions (ideal battery, no wire resistance) are stated in Ydinajatus, the example, siirto and the sim's model box.
- Mechanism: current is not used up (charge is conserved); energy turns into internal energy that moves to the surroundings as heat (guardrail wording kept).
- Predictions: exactly one correct option in each; every distractor's feedback quotes the right model values and names the misconception.
- Experiments: mode, U and R1 locked, only R2 varies, initial values are on the sliders' steps; I1mA, I2mA, U1, U2, ImA and R are all in simState.
- sim.js solve() implements series and parallel exactly as the text does; the ammeter is in the main wire; dots run + → − at a speed proportional to the current, scaled together above 0,6 A so the branch dots still add up to the main-wire dots; the model box says the dot speed is only an illustration and that electrons move the other way.
- Figures: series, parallel, mixed and siirto diagrams use IEC symbols with correct junctions, current arrows and labels that match the text (siirto: 20 Ω in series with 60 Ω ∥ 30 Ω, 12 V).
- Scope: series and parallel connections and Ohm's law fit FY6's "vastusten kytkennät"; no Kirchhoff loop analysis comes in early.
- tarkistus-1 and the explain model answers agree with the theory (same voltage, branch currents add, total current rises).
