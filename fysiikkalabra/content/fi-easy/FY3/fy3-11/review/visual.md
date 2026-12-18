VERDICT: PASS
CONTENT-HASH: c1813096f85915f1

## Blocking

## Polish
- [Minor] sim, cooling phase — no capture shows the piston returning, the only state the diff changes (the caption under the bars is hidden then). Judged from the code: the removed label leaves the bars unlabelled while the piston returns, which is intended and harmless. A capture of that state would confirm it.
- [Minor] sim 390 px — the graph, bars and cylinder are small on the canvas. The labels are legible and nothing is clipped; this is not new.

## Checked
- Delta: only `lessons/FY3/fy3-11/sim.js` changed (`bars()` gets a `returning` argument and hides the "lämmitys" or "kierros" caption while the piston returns). The captures are current for this hash.
- Opened sim-1280 (start), sim-t50-1280 (heating, p·ΔV area, Q bar and ΔU+pΔV bar), sim-t100-390 (end of the run, 390 px) and lab-1280 (simulation beside the experiments).
- The caption "lämmitys" shows under the bars in the heating states. All labels are LaTeX, readable and not clipped. The graph, the area and the Q and ΔU+pΔV bars keep their colours and meaning. The layout is intact at 390 and 1280 px.
- I did not open the figures, theory or exercise captures: the diff does not touch them and the hash otherwise matches the version I passed.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 4
