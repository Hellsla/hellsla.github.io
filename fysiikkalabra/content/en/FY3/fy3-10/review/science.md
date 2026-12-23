VERDICT: PASS
CONTENT-HASH: 11fe80ac7180697c

## Blocking

## Polish
- inquiry.json:426 (siirto, Reasonableness) — "this difference carries the balloon, the basket and the passengers" is a buoyancy argument, and buoyancy is FY4 (fy4-17) by the scope note — cut it or mark it as a preview.
- inquiry.json (punnitus, `text`) — the stated scatter is about ±0.02 g, but N₂ 5.78 g is 0.022 g below the exact 5.802 g — 5.79 g would fit.
- inquiry.json (kokeile, `model`) — "A change in volume does not change the speeds of the particles, so the temperature stays the same" is a fair simplification (C) — mention heat exchange, so compression does not seem never to warm a gas.

## Checked
- Recomputed: m/M 0.2064–0.2076 mol; R 8.32 (mean) and 8.302 (helium); example 0.2073 mol, 0.83 g, air 6.0 g, 24 l/mol.
- Inquiry numbers: recap 150 kPa; error task 1.2 and 0.083 mol; siirto 2645 kg; check-c2 1.068; check-2 3.0; exit ticket 0.601 mol. `mistakes` values match their feedback.
- sim.js run in Node with a stubbed p5: 20 s runs give 1.046, 1.997, 3.913, 0.983 and 5.111, as in the taulukko table.
- Sim model: impulse per time and wall length gives p = NkT/A. Means over 300 windows of 2 s at N = 20, 100 and 200 are 0.2000, 1.0000 and 2.0000. At N = 20 the standard deviation is 5 %, so "about ±10 %" is about two standard deviations.
- New settling code: under 0.5 s of averaging `pMeasured` is null in simState and absent from the adapter, so no such row can be recorded. A changed N, T or V empties the average.
- exp-1 and exp-2 lock T and V and vary N. The run gave 0.48, 1.02 and 2.03 for N = 50, 100 and 200 at 300 K, and 2.02 and 0.98 for N = 100 and 50 at 600 K, so the answer 50 can be found by measuring.
- Every choice item has exactly one correct option, and the feedback names the mechanism (hit rate and push per hit).
- Figures: 12 particles in each balloon; 6, 12, 6 and 6 in the cylinders; longer arrows at 2T; half height at V/2; mass bars about 4 : 29 : 44.
- The model's conditions are stated (point particles, ordinary pressure and temperature, kelvins, absolute pressure, fixed amount for the combined law), within FY3 scope.
