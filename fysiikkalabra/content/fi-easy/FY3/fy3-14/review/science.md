VERDICT: PASS
CONTENT-HASH: def3cd965b352b50

## Blocking

## Polish
- inquiry.json tarkistus-1 prompt: "Eristetyssä astiassa … Astiaan siirtyy lämpöä": an insulated vessel that heat flows into contradicts itself. Drop "Eristetyssä", or say the heat comes from a heater inside.
- sim-spec.md vs sim.js readout: the spec asks for a one-line text saying which of the four cases happens. The readout shows T, ice left and the heats only. The howto lists the cases, so the physics is not wrong. Match the spec to the sim or add the line.
- lesson.md Ydinajatus "Jää lämpenee ensin 0 °C:seen ja sulaa sitten": this does not cover cases 3–4. The Kaava section and the summary give the exception, so this is a fair simplification (C). It could say "yleensä".

## Checked
- Recomputed every number in one script with my own model (cases 1–4): figure 2 (24.7 g left, 0.375 kg water), figure 3 (25.1 / 2.1 + 33.4 = 35.5 kJ), graph (threshold 26.57 °C, 40.07 °C at 80 °C; pixel positions match the axes), worked example (25 140 J, 17 540 J, 6.05 °C, about 19 °C without fusion, 2/3, balance 18.8 kJ both sides), the misconception (15 °C, 24.7 g).
- ennuste-1 and ennuste-2: exactly one correct option each. Every feedback number checks: 75.3 g / 24.7 g; 5.9 g, 18.5 g, difference 12.6 g, 4.2 kJ, 31.4 kJ, 81.5 g.
- koe-1: the slider steps bracket the threshold (0.27 g left at 26.5 °C, 0 g at 27.0 °C). Answer 26.6 is right, and 27 is inside the 5 % tolerance. koe-2: 12.6 g. Both experiments lock the right parameters, and simState gives Tf and iceLeftG.
- johtopaatos model answer: 62.4 g at 10 °C, 10.1 °C at 40 °C, condition ≥ 26.6 °C, boundary stated with ≥.
- virhe: −25.6 → −26 °C, 0.225 kg left. Distractor feedback is correct. siirto: 39.9 g; the mistakes 43.9 g and 437.5 g come from the misconceptions they name. tarkistus-2: 40.06 °C; mistakes 56 °C and 35 °C.
- check-c2: freezing at 0 °C releases energy that warms the −18 °C ice. The distractor feedback is right (the supercooling hedge is fine).
- Exit ticket: 66.8 kJ; 4.2 kJ vs 33.4 kJ, 12.5 g melts, 0 °C.
- sim.js solve(): the case 4 formula follows from the energy balance (checked numerically). Qend agrees with both sides in every case. stateAt runs each side in sequence (no liquid water below 0 °C, no ice above 0 °C). The chart scale fits the slider maxima (≤ 209 kJ < 250 kJ). The model box says the timing is illustration only.
- Boundary cases match the guardrails (≥ in the summary, calc and howto; the all-water-freezes case kept). Normal pressure is stated for 0 °C coexistence. Melting energy is described as interaction energy.
- Scope: inside FY3 "olomuodon muutokset" and "energian säilyminen". MAFY values 4190, 2100 and 334 kJ/kg are used throughout.
