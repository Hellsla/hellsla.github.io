VERDICT: PASS
CONTENT-HASH: 6dfc8d8b7392a345

## Blocking

## Polish
- lesson.md:51 — "Siksi … ja kelvinlämpötila on suoraan verrannollinen …" reads as if T ∝ mean kinetic energy followed from the missing interactions — make it a separate sentence and say "etenemisliikkeen liike-energiaan".
- lesson.md:88 and 185 — "paine kaksinkertaistuu, kun …" leaves out that the other quantities stay the same (clear only from p ∝ NT/V) — add "muiden suureiden pysyessä samoina".
- lesson.md:187 — "on aina yhtä monta moolia" holds in the ideal-gas range; the next bullet gives the limit — "ideaalikaasussa" instead of "aina".
- inquiry.json:422 — "tämä ero kantaa pallon, korin ja matkustajat" is buoyancy (FY4 per the scope note), in an optional item's reasonableness check — end at the mass difference.

## Checked
- All numbers recomputed in one script with own formulas (weighing, R 8,30 and 8,32, example 0,2073 mol / 0,829 g, virhe 1,2 → 0,083, siirto 2645 kg, check-c2 6,8 %, check-2 3,0, retrieval, exit 0,601, mistake values): all agree.
- Simulation run in the browser, 60 consecutive 2 s averages in each of 13 states: mean measured/predicted within 0,1 %.
- "taulukko" reproduced from the sim after 20 s: 1,046 / 1,997 / 3,913 / 0,983 / 5,111; last column right.
- N = 20: sd 5,4 %, so "noin ±10 %" is fair (about 2 sd).
- exp-1 and exp-2 lock T and V and vary only N; N = 50 at 600 K gives 1,00; hit rate doubles with N (93,5 → 185).
- Settling: pMeasured is null for 0,5 s and the adapter drops the key, so the experiment refuses the row (read in code); no page errors.
- Sim code: 2D Maxwell speeds, impulse 2m|v⊥| per perimeter, pA = NkT, v ∝ √T; the model's limits are stated.
- Every choice item has exactly one correct option; the feedback's physics and numbers are right.
- Figures 2–4: equal counts, 2N doubled, mass bars 4 : 29 : 44, faster helium and 2T arrows, V/2 half height.
- Conditions stated: absolute pressure, kelvins, fixed amount for the combined law, failure at high p and low T; rounding reasons right.
