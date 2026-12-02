VERDICT: PASS
CONTENT-HASH: 083059e3b97a61b2

## Blocking

## Polish

## Checked
- Hash 083059e3b97a61b2 at the start and at the end (`reviews.py hash fy5-9 --lang fi-easy --exercises`).
- Scope (delta): solutions.md only. The Kaava rows of L1-03, L2-01…L2-07, the L2 data tasks (g, k), L3-05, the pendulum-angle task and L2-08 are now aligned blocks. Read on disk: the packet's diff had stripped the `aligned` markup. Also changed: the wording of the clock task's Periaate and one paragraph split in the Järkevyys of the 10° pendulum task.
- Every aligned chain starts from the basic law (T = 2π√(m/k), T = 2π√(l/g), energy conservation, m_p g = kΔx) and follows algebraically, row by row, down to the expression used in Sijoitus. I found no sign or exponent error, and the symbols match the Annettu rows (N = t/T′, δ, b = a·m₀).
- I recomputed every touched answer in one script: f 3,183 Hz; l 0,5591 m; Δm 0,90 kg; v_max 0,6325 m/s; T_Mars 3,252 s; v 1,732 m/s; k 26 160 N/m and T 1,390 s; clock lag 21,72 s; g 9,772 m/s²; k 20,14 N/m; a 1,570 s²/kg, k 25,15 N/m, m₀ 0,0210 kg, k₁ 17,69 N/m; 0,549 s, 0,5981 and 0,5988 m/s; v_max 0,471 m/s. All agree with the solutions.
- Clock Periaate: "lisää jokaisesta jaksosta ajan T, jonka jakso kesti keväällä" is the same physics as before (displayed time N·T with N = t/T′), so the clock runs slow.
- No change in exercises.json, answers.py or the figures.
