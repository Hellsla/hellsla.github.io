VERDICT: PASS
CONTENT-HASH: 02fa8c6b6b5583c5

## Blocking

## Polish
- templates/inquiry.js:323 (shared code, older than this change; seen in experiment 1) — the material's unit goes into \text{} with '·', so the results table shows a red '\cdotp' in '800 J/(kg·K)'. Not physics, but the unit is unreadable; close and reopen \text around \cdot.

## Checked
- Full review. Recomputed: siirto 80 · 8/22 = 29,1 kg (220, 21,3); check-2 891 J/(kg·K) (768, 501); worked example 374,6 J/(kg·K); exit 419 kJ and a ratio of about 9.
- Q = cmΔT carries its condition (no change of state), the mixing model its isolated system; heat and internal energy follow the guardrails.
- Figures viewed: bar chart, the 5 : 1 temperature rises and the calorimeter values (24,5 °C) are right. Simulation in a browser: heat given and heat received are equal (5804 J), final 24,6 °C from the default; the time constant is stated to be illustrative.
- Experiment 1 varies only the material (sand 26,8 °C, 160 J/K), experiment 2 only the hot water's mass (40,0 °C for 0,200 kg).
- The 'Upota' button works with Enter and Space.
- test_sims: 48 assertions pass.
- Hash the same at the start and the end.
