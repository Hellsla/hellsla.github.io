VERDICT: PASS
CONTENT-HASH: 9ac688c5a7e533d8

## Blocking

## Polish
- lesson.md:172 — "Kappale, jonka lämpökapasiteetti on suuri, lämpenee ja jäähtyy hitaasti" holds for the same heat flow (same lämpöteho); fair at this level (C), but "samalla lämpöteholla" would close it.
- inquiry.json johtopaatos model — "oikeassa kalorimetrissä loppulämpötila jää hieman pienemmäksi" holds when the hot body is put into water at about room temperature (as in both experiments); fine as written, could say "kun kuuma kappale upotetaan".

## Checked
- One script recomputed every number from the task data: worked example 374,6 J/(kg·K) (24,6 °C → 383), copper check 24,62 °C, C_m ≈ 75 J/K; misconception 35 °C, Fe/water 9,3×; ennuste-1 26,8 °C/8,5 kJ vs 44,0 °C/30,2 kJ, C 160 and 838 J/K; ennuste-2 40,0/55,0/63,1 °C; virhe 6,6 °C (also in kelvins, shift argument correct) vs 30,0 °C; siirto 29,09 kg, mistakes 220 and 21,3; tarkistus-2 890,6, mistakes 768 and 501, C 134 J/K (6,3×); tarkistus-1 4500 vs 838 J/K; exit ticket 419 kJ, ≈9×. All agree.
- Q = cmΔT stated with its condition (no change of state); signs, ΔT in K = °C, C = cm, energy balance with calorimeter's own heat capacity and losses neglected stated where used.
- Equilibrium derivation symbolic first, weighted-mean statement and its "only when equal C" condition correct.
- Significant figures: 3,7·10² (ΔT 4,5 K), 29 kg (8,0 K), 891 (three figures) justified by the limiting datum.
- Every choice item has exactly one correct option; every distractor's feedback names the real reason.
- sim.js implements T = (C_wT_w + C_kT_k)/(C_w + C_k), Q from the body and water equal, exponential approach labelled illustration (τ = 1,5 s matches the model box), speed changes only pace, no phase change in range.
- koe-1 isolates cB (mW, TW0, mB, TB0 locked; "800" is a select value), koe-2 isolates mB; Teq and CB are in simState.
- Figures: water-sand ΔT ratio ≈ 5 (4190/800 = 5,2) drawn to scale; c-bars label positions linear at 93,5 px per 1000 J/(kg·K), all six bars to scale; calorimeter numbers match the worked example.
- Mechanism of the beach phenomenon includes the thin heated sand layer, not c alone; heat used as energy in transfer throughout (kertaus).
- Scope inside FY3 "aineen lämpeneminen ja jäähtyminen"; values match MAFY-style table (water 4190, Fe 450, Cu 385, Al 900).
