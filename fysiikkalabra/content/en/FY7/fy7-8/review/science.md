VERDICT: PASS
CONTENT-HASH: 986c68730c7b7abc

## Blocking

## Polish
- lesson.md, figure "grid" — the label `\text{transformer}` stands for the Finnish *muuntamo*, a local (distribution) substation; "local substation", as the aria-label says, would match the text.
- assets/sims/fy7/fy7-8/sim.js:851 — one heat-shimmer wave already shows at 0.5–2 % loss (0.75 % at the default 400 kV); existing behaviour, unchanged by this diff — consider starting the shimmer at a larger share.

## Checked
- Diff against origin/main: only drawing code changed (gradients, clouds, hills, shadows, shading, line glow, shimmer strokes, window glow, bar gradients); `state()`, simState, adapter, sliders and labels unchanged.
- Glow alpha follows the same loss-share factor as the line colour; window glow scales with P_arriving : P and is 0 when transmission is impossible; nothing new can mislead.
- English sim capture at 1280 px: decimal points, readout "Loss P_h = 1.50 MW or 0.75 %", I = 500 A, R = 6.0 Ω, P_arriving = 198.5 MW, N₂ : N₁ = 20 — matches my recomputation.
- One script recomputed all 37 lesson numbers: all agree (1980 turns, 81.82 A, 9.0 MW; 2000/1000/500 A, 24/6.0/1.5 MW, 12/3.0/0.75 %; 720 kW and mistakes 1 512 500 / 2.4 / 0.72; 0.2609 A, 95.8 A; 11.5 V; 1 : 9; 230 V rms from 325 V).
- English text states the same models and conditions as the Finnish: ideal transformer with rms values, DC only a switching pulse, P_h = R I² with U not across the line, simplified two-wire model, three-phase √3 U I cos φ.
- Loss graph labels (6.0 Ω, 200 MW, 12 %, 3.0 %, 0.75 %) match the plotted curve to scale.
- Predictions, Find the error, check 1: exactly one correct option each; every distractor's feedback correct and with the model's numbers.
- koe-1 isolates U (P, l locked; 50/100/200/400 kV reachable); simState gives I, Ph, osuus; 50 kV row valid (threshold 34.6 kV).
- Transfer task, check 2 solutions complete, symbolic first, rounding justified; conclusion and explain models agree with the theory; exit ticket correct.
