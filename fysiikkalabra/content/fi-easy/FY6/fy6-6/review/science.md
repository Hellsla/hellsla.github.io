VERDICT: PASS
CONTENT-HASH: a359a6a694341d88

## Blocking

## Polish
- lesson.md:89 — "Tämä teho jakautuu koko johdon pituudelle. Joulen lain mukaan johtoon tuleva teho on siksi yli tuhat kertaa pienempi": the "siksi" makes the spread along the cord sound like the reason for the factor 1200. The factor comes from the resistance ratio (given in the next sentence). Suggest moving the spreading sentence after the ratio, or dropping "siksi".
- inquiry.json:241 (johtopaatos model) — "Siksi $P_2$ ei kasvanut koko ajan": at the suggested values 4, 8, 16 Ω the series $P_2$ actually falls (9,0 → 8,0 → 5,76 W; it is largest at $R_2 = R_1$). "ei kasvanut koko ajan" is true but weak; "pieneni, vaikka $R_2$ kasvoi" would say what the table shows.
- inquiry.json:110 (sim `model`) — "Oikeassa lasissa nousu hidastuisi": an S2 reader can take "oikeassa" as "the right-hand beaker". "Todellisessa lasissa" removes the ambiguity (language only).
- sim.js `beaker()` — the coil under water gets an orange glow scaled by power. The howto says the glow shows power, so this is C, but a coil in 20–80 °C water does not glow, while the lesson ties glowing to a high temperature. Consider saying "väri näyttää tehon" rather than "hehkuu".

## Checked
- Recomputed in one script: series and parallel 12 V, 4 Ω with $R_2$ = 4/8/16 Ω (I, U₁, U₂, P₁, P₂, P; P₁+P₂ = UI every row); the toaster (58,8 Ω, 3,91 A, cord 0,77 W, ratio ≈ 1180 > 1000); the retrieval 5,0 A and the distractors 0,20, 10 580, 184; the worked example 9,6 W, 4,8 W, 4320 J ≈ 4,3 kJ, 1,2 A; the transfer 60 W, 134 080 J, 37,24 min, mistakes 2235, 77,6, 447; a 2 kW kettle takes 67 s; check 2 is 12,8 W, mistakes 1,6 and 320, under 1 % of 1840 W; lamps 1322 Ω and 529 Ω; exit 5,0 A and ×4.
- Figures: bar lengths (7,75 px/W) and both parabolas (4,0/16 W, 8,0/32 W, curve ends) are to scale as stated; energia figure 12 J/C · 0,50 C/s = 6,0 W; the lampo figure is schematic and says so.
- Physics: P = UI for any DC component; Joule P = RI² = U²/R for a resistor; collision mechanism into internal energy, heat out; steady state P_in = P_out; rated power at rated voltage; "likimain" for the resistance. No "lämmöksi".
- Conditions: Q = cmΔT with no evaporation stated in the transfer; lamps compared "nimellisjännitteellään"; ideal source and wires said in the example, sim box and conclusion.
- Predictions: exactly one option correct in each; every distractor's feedback quotes the right model values.
- Etsi virhe: one correct option; the energy-conservation check (54 W vs 12 W) is right.
- Experiments: U, R₁ and the connection are locked and only R₂ varies; the initial values are in the slider ranges; simState carries I, I1, I2, U1, U2, P1, P2, P.
- sim.js implements the spec: series and parallel solve, ΔT = PΔt/(cm) with no losses, exact stop at 80 °C, Alusta back to 20,0 °C, speeds 5/15/60 s per s, 72 W bar scale = parallel maximum at 2 Ω. The howto and model boxes match the code, and the 1280 px capture shows the series wiring and current direction correctly.
- The test change (no legend note; buttons now Tauko/Alusta) matches the code; no physics assertion is affected.
- Hash a359a6a694341d88 at start and end.
