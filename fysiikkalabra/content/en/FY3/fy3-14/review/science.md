VERDICT: PASS
CONTENT-HASH: f8ba304aa91721e9
## Blocking

## Polish
- lesson.md:206 — the graph's aria-label names the water temperature "Tv" (Finnish subscript), while the text and axis use $T_\text{w}$ — write "Tw" in the English aria-label.
- sim.js:936 (shot extra-7) — a negative ice temperature renders as "− 5,2 °C" with a gap after the minus sign (the binary minus in KaTeX) — a display nit only, the value is right.

## Checked
- sim.js diff against origin/main: only drawing code changed (backdrop, vessel gradient and foam, cube shading with the part below the waterline tinted, arrow shape, gloss on the bars, chart card). `solve`, `stateAt`, the constants, τ = 1.8 s, the JMAX scales and `simState` keys are unchanged, so the model matches the lesson's four cases and the ≥ boundary.
- Captures extra-1…8 (390/1280): the mid-run state (water 8.4 °C, 56 g ice) agrees with stateAt (q ≈ 14.6 kJ); the all-frozen state (0.10 kg at 5 °C, 0.50 kg at −40 °C) gives −5.2 °C, 600 g, 2.1/209 kJ, and the pale and solid parts of the bars sit right. The new tint and gloss make no false claim.
- One script recomputed every number: 25.1/33.4/2.1 kJ, 75.3 and 24.7 g, limit 26.57 °C, koe-1 62.4 g at 10 °C and 10.1 °C at 40 °C, koe-2 5.9/18.5 g with Δ = 12.6 g, 31.4 kJ and 81.5 g, worked example 6.05 °C (≈19 °C without latent heat, a 2/3 share), the misconception 15 °C, the find-the-error item −25.6 °C, 0.075 kg and 2933 J/K, transfer 39.9 g (mistakes 43.9 and 438), tea 40.06 °C (mistake 56), exit ticket 66.8 kJ and 12.5 g. All agree.
- Case-4 formula: the energy balance closes (35.18 kJ = 35.18 kJ in a test case).
- Graph to scale: the kink at x = 252.8 (26.6 °C), the end point at 40.07 °C (y = 69.6), the dot at 20 °C.
- Predictions: exactly one correct option in each choice item, and the distractor feedback is physically right (check-c2's freezing mechanism included).
- Experiments: each varies one parameter and locks the others; simState holds Tf and iceLeftG.
- Guardrails: melting raises the interaction energy, freezing releases energy, the four end states are named exactly (≥ for the borderline case), and the model box calls the values model values and the timing an illustration.
