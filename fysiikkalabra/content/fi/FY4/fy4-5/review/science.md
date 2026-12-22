VERDICT: FAIL
CONTENT-HASH: 602d7bd4791ee2ec

## Blocking
- **A** assets/sims/fy4/fy4-5/sim.js:136 — `v = Math.min(v + f.a * dt, 12)` freezes the velocity while the forces go on. Seen in the browser (pull, F = 100 N, α = 0°, 20 kg): about 2,4 s after Käynnistä the readout stays at v = 12,0 m/s with ΣF_x = 100 N and a = 5,00 m/s², and the sled moves at constant velocity. The capture sim-t100-1280 shows the same with a = 4,33 m/s². This contradicts ΣF = ma and the lesson's own rule that constant velocity means zero net force, and no box mentions a limit. The line is older than this change; earlier reviews missed it. — Fix: stop the run at the limit (pause, keep the last v, and say in the model box that the run ends there), or let v grow and cap only the drawing (arrow length, scroll speed). Add an assertion that v never stays constant while running with a > 0.

## Polish
- lessons/FY4/fy4-5/figures.py:463 and 504 — the option diagrams of kertaus and pred-1 draw the ice surface, but the lesson says a voimakuvio holds only the object and its forces — leave out `ground()`.

## Checked
- Recomputed in one script: the example (2,96 m/s², 71,8 N, 45,9 N, 5,5 m/s²), exp-1, aineisto, siirto, check-2 and check-3, with every mistake value; all agree.
- Sim in the browser: at 0°, 30° and 60°, pull gives N = 196, 146, 110 N and push 196, 246, 283 N; a = 5,0, 4,33, 2,5 m/s²; ΣF_y = 0.
- exp-1 and exp-2 lock tapa, F and m, so only α varies; the measured keys exist.
- Build mode, read and run: right pull and push diagrams pass all three criteria; N = G at 30° fails only the lengths; F at 45° instead of 30° fails only the directions.
- Build-mode tolerance: 15° steps against 5° slider steps leave at most 5°, inside the 10° limit.
- F sin α ≤ 148 N < 196 N, so the sled never leaves the ice, as the model box says.
- Force diagrams in the captures and figures.py: causes, directions, lengths and names are right; each wrong option has its one intended error.
- Predictions, Etsi virhe, hissi and check-1 have exactly one right option; feedback and exit ticket are right.
- Hash the same at the start and the end.
