VERDICT: PASS
CONTENT-HASH: 6f85610ecedfd3c8

## Blocking
None.

## Polish
- solutions.md fy2-k1 j) — uses "säteilytasapainomalli" and "efektiivinen säteilylämpötila", which chapter fy2-8 now explains in plain words; use the chapter's sentence (same number and claim).
- fy2-k3 c): the `calculation` criterion names the fuel energies 76 200 MJ and 72 000 MJ, which Sijoitus does not show (carried).
- fy2-k4: a uniform ±20 kWh on December's 15 kWh allows a negative value; no effect on e) (carried).
- fy2-k7 c): the `math` criterion says 400 Wh, which Sijoitus does not show (carried).

## Checked
- Delta since the passed version, from git: fy2-k1 c) (15 Wh → 12 Wh, options, solution, answers.py) and fy2-k1 j) (options). The whole packet was also read and its numbers recomputed.
- k1 c): 12 · 3600 = 43 200 J ≈ 43 kJ; the distractors are 432 J, 12 kJ and 43 MJ; only option 3 is right, and the solution's reason for 12 kJ fits.
- k1 j): option 1 is true. Options 2 (gases stop sunlight), 3 (let thermal radiation through, warmer without them) and 4 (ozone thinning) are false; the solution still answers them.
- k2: 38,4 and 42,7 kWh, 3,88 h, 5,12 €. k3: 4484 and 1686 kg, 8538 and 5328 kg CO₂.
- k4: 5325 kWh, 35,5 %, 0,61 kW, 10,1 %; differences 20 and 440 kWh against at most 40 kWh.
- k5: 175,2 GWh, 8176 → 8200 houses. k6: 40,9 % and 7,8 %, 69,6 GWh, 4640 houses, 23,7 and 34,7 TWh. k7: 2,16 MJ, 4,8 bananas, 2,67 h.
- All agree with tasks.json, solutions.md and answers.py; rubric points add up (practice.py check OK in the packet).
- Scope: no later-course physics; invented data are marked as examples.
- Hash 6f85610ecedfd3c8 at the start and at the end.
