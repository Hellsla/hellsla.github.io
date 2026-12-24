VERDICT: PASS
CONTENT-HASH: d9f4d0c209240542

## Blocking

## Polish
- lesson.md, Populaatioinversio — "lämpimässäkin aineessa alemmalla tasolla on aina enemmän atomeja kuin ylemmällä" holds in thermal equilibrium — optionally "lämpötasapainossa".
- lesson.md, Kvanttirakenteiden sovelluksia — "kaivon paksuus valitsee aallonpituuden": the well's material matters too — optionally "säätää aallonpituutta".

## Checked
- Read in full: lesson.md, inquiry.json, lesson-answers.py, exit-ticket.json, sim-spec.md and sim.js.
- Simulation run in the browser from the built page (its sim.js equals the source): three levels give 0, 12,5, 35, 80 and 170 mW at 1,0, 1,5, 2, 3 and 5 W with N₂ 55 % above the threshold; two levels 40,0 and 45,5 %; without mirrors 83,3 % and no beam.
- The curve change: `curveTo` follows the highest pump power used, stays there when the power is lowered, and starts again when the medium or the mirrors change, as the instructions say. The model equations are unchanged. After Reset it was read in the code only.
- The curve no longer shows the answer of prediction 1 in advance.
- Recomputed: 3,1399 · 10⁻¹⁹ J and 3,18 · 10¹⁵ 1/s; 2,04, 2,68 and 3,27 · 10¹⁵ 1/s; 633 nm; quantum dots 2,58–2,00 eV; 713 nm.
- Transfer 96,3 W, rounded up to 97 W; check 2 532,2 nm; mistakes 87,9, 1096, 397 and 228 agree.
- Find the error: 1,34 · 10²⁵ wrong, 1,34 · 10¹⁶ right, about 5 MW.
- Figures viewed: processes, inversion, cavity, dots, tunnelling, rate graph and the four option graphs.
- One right option in each choice.
- Hash the same at start and end.
