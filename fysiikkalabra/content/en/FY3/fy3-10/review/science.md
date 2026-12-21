VERDICT: PASS
CONTENT-HASH: 014c0a014622b09b

## Blocking

## Polish
- inquiry.json siirto solution, Reasonableness — "this difference carries the balloon, the basket and the passengers" is a buoyancy argument, and buoyancy is FY4 (fy4-17) by the scope note. Cut it or mark it as a preview.
- inquiry.json punnitus — the text says "±0.02 g", but N₂ 5.78 g is 0.022 g from the exact 5.802 g. 5.79 g would fit the stated scatter (its m/M rounds the same).
- inquiry.json kokeile `model` — "volume change does not change the speeds, so the temperature stays the same" is a stated assumption (C). A short "(as if the gas kept its temperature through heat exchange)" would avoid suggesting that compression never warms a gas.

## Checked
- I recomputed every number in one script with my own formulas, and all agree:
  - weighing: R from the mean 8.32; m/M for the four gases 0.2064–0.2076 mol
  - worked example: 0.2073 mol, 0.83 g, 24 l/mol, air balloon 6.0 g
  - inquiry tasks: recap 150 kPa; laske-r 8.302 and its mistakes 121.7, 8302 and 0.008302; virhe 0.083 mol; siirto 2645 kg and its mistakes 9870 and 2.64
  - checks and exit ticket: check-c2 1.068; check-2 3.0, 2.25 and 1.69; exit ticket 0.601 mol
- The taulukko pV/(NT) column agrees with the model predictions 1, 2, 4, 1 and 5.14.
- Sim: the impulse per unit perimeter with ⟨vx²⟩ = ⟨vy²⟩ = kT/m gives exactly NkT/A. In a Python port (5 seeds) the measured/predicted ratio has a mean of 1.000 in every table state. At N = 20, 2 s windows scatter about ±10 %, as the calc box says. The hit rate (92/s computed) matches the 90/s in the screenshot.
- exp-1 and exp-2 lock T and V and vary N. The measured keys are in simState. The exp-2 answer 50 and its mistakes (71, 4.00, 0.50) are right.
- Exactly one correct option in every choice item. The distractors' feedback names the mechanism (hit rate × momentum per hit, the kelvin zero).
- Figures:
  - helium-ilma: 12 particles in each balloon; arrow ratio about 2.8 (√(29/4) = 2.69)
  - mole-masses: 8 particles in each container; bar widths in the ratio 4:29:44
  - paine-ja-tekijat: N, 2N, about √2-longer arrows at 2T, half height at V/2
- The model's conditions are stated: point particles, failure at high p and low T, kelvins, absolute pressure, combined law only for a fixed amount of gas. Within FY3 central contents.
- The formula section's name is correct. The significant-figure reasoning in the solutions names the datum that really limits the result.
- The content hash is the same at the start and the end.
