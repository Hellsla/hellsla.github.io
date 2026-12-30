VERDICT: PASS
CONTENT-HASH: ffaf3970ec19483e

## Blocking

## Polish
- inquiry.json:445 — "koska v = fλ pysyy samana" says the equation stays the same; the wave speed is meant — "koska aallon nopeus v = fλ pysyy samana".
- inquiry.json:3 — "Solmut ja kuvut ovat λ/2:n välein" can be read as node to antinode λ/2 (it is λ/4; the theory is right, and the page does not show this field) — "Vierekkäiset solmut ovat λ/2:n välein, samoin kuvut".

## Checked
- Compared with the Finnish text by script and by reading: same numbers, formulas, units, answers, tolerances, experiment settings and figure code; no condition lost.
- Own values: worked example 143 m/s and 0,433 m; siirto 170 Hz (mistakes 113, 227, 56,7); tarkistus-2 0,80 m (mistakes 0,40, 2,4); error item 100 Hz.
- sim.js run in Node with p5 stubbed: string A = 16,7 mm at 100, 200, 300 Hz with 2, 3, 4 nodes, 1,0 mm at 50 and 150 Hz; closed pipe 16,7 mm at 100, 300, 500 Hz, 1,0 mm at 200 and 400 Hz, 1,4 mm at 150 Hz; open pipe peaks at 200 and 400 Hz.
- Simulation change since the last pass: finer sampling for nodes and a pause button; the experiments' values unchanged; tests added, none loosened.
- Each experiment locks case and length (and v for the string) and varies only f.
- Figures: node spacing λ/2, node to antinode λ/4, three string modes, open and closed pipes, superposition at 0, T/8, T/4.
- Tarkistus-1 option figures match their texts; one is right.
- Ideal reflection, end correction and displacement against pressure are stated.
- One correct option in every choice; exit ticket right.
- Hash the same at the start and the end.
