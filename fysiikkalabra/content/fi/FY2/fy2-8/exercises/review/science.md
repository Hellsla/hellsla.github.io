VERDICT: PASS
CONTENT-HASH: 742c0b0431692fe6

## Blocking

## Polish
- exercises.json:356 fy2-8-L2-10 a) — "two largest shares": in Poland gas 14,3 % and wind 14,2 % are nearly tied for second; the solution handles it — a word in the task ("or almost equal") would match.
- solutions.md:308 fy2-8-L2-10 d) — "ydinvoiman päästöt ovat pienet" — write "kasvihuonekaasupäästöt" so it does not read as all emissions.
- Still open from before: L3-06 d) "12 g/kWh" vs the table's 11–12; L1-09 CH₄ check; L2-09 significant-figure reason.

## Checked
- Hash 742c0b0431692fe6 at the start and the end.
- Previous Blocking item fixed: solutions.md:334 (L2-11 c) now says wind burns no fuel, so its operating emission is practically zero, and that Fingrid's estimate is not a life-cycle one; this agrees with 9,8 g/kWh at 01:00 being below every life-cycle factor in the lesson's table. No contradiction left.
- Diff, L2-10: Fingrid rows and old d)/e) removed, new one-sentence d); task, caption, Annettu/Kysytty agree; no remaining part needs a removed datum.
- Diff, L2-11: hydro, nuclear, consumption and export rows and old c)/d) removed; remaining rows (wind, production, e) carry everything a)–c) need; no hints or other tasks refer to the removed rows.
- Recomputed in one script with my own formulas: L2-10 Poland 588,6 · 5,0 = 2943 g -> 2,9 kg (answer 2.9 kg, ±2 %), Finland 0,287 kg, Sweden 0,176 kg, ratio 16,7; L2-11 wind shares 59,7 / 53,4 / 50,7 %, emissions 98 / 137 / 150 g (answer 150 g), coal 8200 : 150 ≈ 55. answers.py unchanged and agrees.
- L2-10 d) model answer: greenhouse gases only, yearly mean; land use, nature, waste, safety separate — consistent with the lesson's summary.
- L2-11 b): three significant figures from 15,0 g/kWh, 10 kWh exact (set by the task) — right.
