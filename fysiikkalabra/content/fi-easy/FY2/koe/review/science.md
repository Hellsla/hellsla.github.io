VERDICT: PASS
CONTENT-HASH: e423d65879298bc5

## Blocking
None.

## Polish
- fy2-k3 — light fuel oil is 42,7 MJ/kg here but 40,6 MJ/kg in exercise fy2-5-L3-05; use one value or name the source (outside this delta; the solution is right with the value given).
- fy2-k1 j (solution) — 'säteilytasapainomalli' and 'efektiivinen säteilylämpötila' are no longer introduced in the theory of fy2-8; use its new wording.
- fy2-k5 d (solution) — carried: the last sentence repeats the bracket before it.

## Checked
- Delta since the last PASS: k1 c (12 Wh instead of 15 Wh) and the options of k1 j, with the solution of c and answers.py; read against the whole exam.
- k1 c: 12 · 3600 = 43 200 J, 43 kJ, option 3; the others (432 J, 12 kJ, 43 MJ) are wrong. Solution and answers.py agree.
- k1 j: option 1 is the only true one. Option 2 is false (the gases do not stop sunlight), 3 is false in both halves, 4 is false (ozone is another phenomenon). The solution fits.
- Spot recomputation of the unchanged parts from the task data: k2 38,4 / 42,7 kWh, 3,88 h, 5,12 €; k3 4484 / 1686 kg, 8538 / 5328 kg; k4 5325 kWh, 35,5 %, 0,61 kW; k5 175,2 GWh, 8176 homes; k6 40,9 / 7,8 %, 69,6 GWh, 23,7 / 34,7 TWh; k7 2,16 MJ, 4,8, 2,67 h: all agree.
- Hash the same at the start and the end.
