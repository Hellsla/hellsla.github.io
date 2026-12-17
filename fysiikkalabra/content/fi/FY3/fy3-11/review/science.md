VERDICT: PASS
CONTENT-HASH: 426aa14d2712a860

## Blocking

## Polish
- inquiry.json:80 (sim `text`, `model`) — "kaksi punnusta" while return mode A still draws one block (extra-1, extra-5 captures). Fix: draw two blocks in A, or say "punnukset".
- lesson.md:195 — the formula name "kaasun tekemä laajenemistyö / kaasuun tehty puristustyö :: W = p ΔV" sits next to ΔU = Q + W, where W on the gas is −pΔV. The text under it says "suuruus", so this is not an error. Fix: "puristustyön suuruus" in the name, if the MAFY name list allows it.

## Checked
- The sim.js diff (origin/main) only draws: a backdrop, shadows, glass, piston rings, a graph card, a glow on the path lines, a halo on the current state, glossy bars and a new `arrow()`. `phaseAt`, `advance`, `geometry`, `areas`, the readout and `simState` did not change.
- The heat arrows point the same way as before: up from the hot plate when heating, down into the cold water when cooling. The bars still use the same scale (jmax 1250) and the same segment order.
- Captures extra-1…9 at 1280 px: the graph path, the orange rectangle, the hatched blue rectangle and the net-work rectangle W in B all agree with the model. In B (Q = 500 J, p₂ = 100 kPa), Q₁ = 650 J and W + Q₂ = 100 + 550 J give bars of equal length. Latch pins show while the volume is held fixed.
- I recomputed every number in one script with my own formulas, and all agree: kertaus 250 J; pred-1 300 J and its distractors 200, 500 and 300 000 J; exp-1 ΔV = 2,00 l, W = 400 J, ΔU = 600 J; exp-2 A: W = 0, Q₂ = 500 J; exp-2 B: Q₁ = 650 J, Q₂ = 550 J, W = 100 J, η ≈ 15 %; virhe 360 J; suunnittele 2000, 1250 and 800 MW, with the mistake values 941 and 667 MW; siirto 22,5 MW (2,57 MW mistake); check-2 450 J; check-c2 2,0 kWh and ε = 3,0; the worked example 38,0 % / 310 MW and 88,0 % / 60 MW; pysähdy 1,0 kJ; exit ticket 100 J, 18 kW and 42 kW.
- Figures: in the heat-engine figure 24/60 = 40 % and 24 + 36 = 60; in the heat-pump figure 20 + 40 = 60, giving ε = 3. The pV figure's rectangle is p·ΔV.
- Experiments: exp-1 varies Qin with `paluu` locked, and simState gives dV and dU. exp-2 varies `paluu` with Qin and p₂ locked, and simState gives Q1, Q2, W and eta (eta only after the cycle is done).
- The model is a monatomic ideal gas, Q = (5/2)pΔV at constant pressure, and the B cycle closes with Q₁ − Q₂ = W. Its limits are stated in the `model` box.
- Sign convention: ΔU = Q + W, with W the work done on the gas, is the same in the theory, the summary, kertaus, virhe and the sim's calc box.
- Scope: the cycle is qualitative, as the B 321 note on the slot allows, and the lesson calculates no Carnot efficiency. Heat-pump ε is kept apart from efficiency, and CHP's electrical efficiency apart from its total efficiency, as the guardrails ask.
- The content hash was the same at the start and the end.
