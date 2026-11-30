VERDICT: FAIL
CONTENT-HASH: 08292acb35daf8f9

## Blocking
- solutions.md:378 (fy2-8-L2-11 c) — A: the new model answer explains Fingrid's estimate with wind's *lifecycle* factor of 11–12 g/kWh. That cannot produce the data:
  - The estimate at 01:00 is 9.8 g/kWh, which is below 11–12.
  - Every other low-carbon source in the lesson's table is above 11–12 too (nuclear 12, hydro 24).
  - Fingrid's estimate uses per-source factors for operation, not lifecycle values (the removed L2-10 d text said so).
  - Wind burns no fuel, so its operating emissions are practically zero.

  A student who compares 9.8 with 11–12 is left with a contradiction.
  Fix: "A wind turbine burns no fuel, so its emissions during operation are practically zero (even its life-cycle factor is only $11\text{–}12\,\text{g/kWh}$). The larger the share of wind, the smaller the average estimate $e$; Fingrid's estimate is not a life-cycle estimate." Keep the closing sentence about seeing a connection but not all the causes.

## Polish
- exercises.json fy2-8-L2-10 a): "Which two production methods" has a near-tie in Poland (gas 14.3 % vs wind 14.2 %). The solution handles the tie. A word in the task ("or almost equal") would suffice.

## Checked
- The hash was 08292acb35daf8f9 at the start and at the end.
- Diff, L2-10: the Fingrid rows are removed, and parts d) and e) are merged into a one-sentence d).
- Diff, L2-11: the hydro, nuclear, consumption and export rows are removed, together with the old c) and d).
- No remaining part asks for a removed datum. The task text, data caption, Given and Find agree part by part. The data rows are identical to the Finnish ones.
- I recomputed with my own formulas, in one script:
  - L2-10: Poland 588.6 · 5.0 = 2943 g → 2.9 kg (answer 2.9 kg, ±2 %); Finland 0.287 kg; Sweden 0.176 kg; ratio 16.7.
  - L2-11: wind shares 59.7, 53.4 and 50.7 %; emissions 98, 137 and 150 g (answer 150 g); coal comparison 8200 : 150 ≈ 55.

  All agree with answers.py.
- L2-10 d) model answer: the factor covers greenhouse gases only and is a yearly mean. Land use, nature, waste and safety are separate. This is consistent with the lesson.
- L2-11 b) significant figures: three, from 15.0 g/kWh. The 10 kWh is set by the task, so it is exact. This is right.
