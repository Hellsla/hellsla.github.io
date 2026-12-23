VERDICT: PASS
CONTENT-HASH: 83efc417651dd783

## Blocking

## Polish
- lesson.md:89 — "jakautuu koko johdon pituudelle … siksi yli tuhat kertaa pienempi" makes the spreading sound like the cause of the factor 1200, which comes from the resistance ratio — drop "siksi".
- lesson.md:112 — the label "tehonkulutus johtimessa" names a wire and "kulutus", but $P = UI$ holds for any component — use "sähköteho komponentissa".
- inquiry.json:241 — "$P_2$ ei kasvanut koko ajan": in the suggested rows $P_2$ falls every time (9,0 → 8,0 → 5,76 W) — write "$P_2$ pieneni, vaikka $R_2$ kasvoi".
- inquiry.json:110 — "Oikeassa lasissa" can be read as "the right-hand beaker" — use "Todellisessa lasissa".
- inquiry.json:109 and sim.js `beaker()` — the coil "hehkuu" in 20–80 °C water, while the lesson links glowing to a high temperature. It is named as a power cue (C), but "väri näyttää tehon" would not mislead.

## Checked
- One script, my own formulas, all lesson-answers.py values agree: series and parallel on 12 V with R₂ = 4/8/16 Ω (P₁ + P₂ = UI), the toaster (58,8 Ω, 0,77 W, ratio 1176), the example (9,6 W, 4,8 W, 4320 J), the transfer (37,24 min; mistakes 2235, 77,6, 447), check 2 (12,8 W; 1,6, 320), the lamps (1322, 529 Ω), exit and retrieval 5,0 A.
- Physics: Joule's law under "the same resistance", the collision mechanism, "sisäenergiaksi, joka siirtyy lämpönä", the steady state P_in = P_out.
- Figures: the bar chart (7,75 px/W) and the P(I) graph are to scale; figure 2 shows 6,0 W with current from + to −; the heating curve is labelled schematic.
- sim.js: the series and parallel solutions, $P_k = U_k I_k$, ΔT = PΔt/(cm), the exact stop at 80 °C, the 72 W bar maximum. The captures show the wiring and arrows correctly, and the model box states its limits.
- Experiments: only R₂ varies, the initial values match the predictions, the measured keys are in simState.
- Choice items: exactly one correct option each, the feedback is right; check 1 states the nominal voltage.
- Transfer: the conditions of $Q = cm\Delta T$ are stated, and the reasonableness check is real.
- Worked example: symbolic first, 2 significant figures, a UI check.
- Scope inside FY6 "sähköteho ja Joulen laki" and the täsmennys.
- Hash unchanged at start and end.
