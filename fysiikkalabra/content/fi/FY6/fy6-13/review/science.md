VERDICT: PASS
CONTENT-HASH: 064757156ef45165

## Blocking

## Polish
- content/fi/FY6/fy6-13/inquiry.json:579,581 — (carried, not changed) The tarkistus-3 model answer and its criterion say the charge and voltage "säilyvät" with no limit. The theory says "pitkään". — Write "säilyvät pitkään".
- lessons/FY6/fy6-13/lesson-answers.py:68,81-83 — (carried, not changed) `air-1cm-kV` and the old `kertaus` E = U/d entries match no number on the page. — Remove them.
- content/fi/FY6/fy6-13/lesson.md:239 — (carried, not changed) The text says "noin 2 W" and then "vähintään 3,4 s". The lower bound holds only if the power is at most 2 W. — Write "enintään noin 2 W", and make fi, en and fi-easy say the same thing.

## Checked
- I compared sim.js with origin/main. Every change is drawing only: the vignette, shadows, gradients for the slab, plates and charges, glows on the field lines, the spark and the graph line, the halo round the present point, and rounded corners on the source box. `model()`, `cap()`, `onSource`, the adapter and `window.simState` (same keys, same values) did not change. The canvas texts and the readout texts did not change either.
- The dielectric slab still fills only the gap. The polarised molecules (− towards +), the field direction, the switch open or closed and the triangle (vertices (0,0), (Q,U), (Q,0)) are the same as before.
- I recomputed every number on the page in one script and compared it with lesson-answers.py: sim C = 88,5 pF; koe-1 44/89 nC and 11/44 µJ (×4); koe-3 glass 0,179 kV and 7,9 µJ; koe-5 3,0 kV; the example 6,75 J, 6,8 kW and 0,045 C, with 3,4 s and a ratio over 3000; paper 160 V; the pysähdy check 2,0 mJ; virhe 0,034 J, 33 840, 67 680 and 2820; siirto 190,35 µJ (sources 380,7 µJ, 42,3 µC); tarkistus-3 11,98 ≈ 12 J; exit ticket 1,2 mC; kertaus 4,0 J. All agree.
- sim-embed fires input and change on every parameter it sets, and `lahde` is set last. So koe-3 captures Q = 88,5 nC at 1,0 kV with air, as the screenshot shows (switch open, point at 88,5 nC and 1,0 kV).
- Each experiment locks everything except its varied parameter. simState gives each measured key (Q, W, C, E, U, lapilyonti).
- Where one option is asked for, exactly one is correct (kertaus, ennuste-1/2, virhe, tarkistus-1/2). Each distractor's feedback gives correct physics and numbers.
- The table for a source connected or disconnected is right: W falls when disconnected because the field does work pulling the slab in. The half-energy loss is stated as a result of the model.
- Model conditions are stated: no edge effects, the dielectric fills the gap, charging is qualitative only, and the sim shows instant final states. Scope: no capacitor connections and no exponential function.
- Significant figures in the example: three in W, two in P (from 1,0 ms).
- The hash was the same at the start and at the end.
