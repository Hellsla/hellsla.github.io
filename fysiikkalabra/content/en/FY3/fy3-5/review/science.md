VERDICT: PASS
CONTENT-HASH: 20119961735317af

## Blocking

## Polish
- lessons/FY3/fy3-5/lesson-answers.py — it computes only the recap item (9.0 J). The worked example (110 J), siirto (5.4 J and its mistakes 6.6 and 599.4), check-2 (30 J, mistakes 230 and 10), virhe (160 J) and the exit ticket (180 J) are not in it. All of them are right by my own recomputation. Fix: add them.
- inquiry.json kokeile `model` — "each particle has rotational energy in addition to kinetic energy": rotation is also kinetic energy. Fix: "in addition to the kinetic energy of its motion from place to place".
- inquiry.json check-c2, last distractor's feedback — "[temperature] measures the average kinetic energy of the particles" is said of a stone and of water. The guardrail keeps this wording for gases; in solids and liquids it is mainly vibration. Fix: "describes how strongly the particles move (vibrate) because of thermal motion", which is how the Key idea puts it.
- sim.js readout and bars show "0,0" (a decimal comma) on the en page. This is for the visual/i18n reviewer, not a physics finding.

## Checked
- I ran the simulation in Playwright through the test hooks. Slow push in the insulated cylinder: W = 13.14 J, ΔU = W, T = 329.7 K, ΔT = 36.6 K, p = 1.50 p₀. Fast push: 19.06 J, ΔT = 53.1 K. Both give ΔT/W = 2.786 K/J = 1/C. Slow push in the conducting cylinder: W = 12.37 J, and after waiting Q = −12.37 J, T = 293.15 K, p = 1.333 p₀. A second run gave the same numbers. Every number in pred-1, pred-2, koe-2's question, the conclusion's model answer and sim-spec agrees.
- Adiabatic check: T₂ = 293.15·(4/3)^0.4 = 328.9 K, p₂ = 1.496 p₀, and C = 0.50 g · 718 J/(kg·K) = 0.359 J/K. The model box's 329 K / 330 K and its explanation of the difference are right.
- In sim.js the work is the change in kinetic energy from bounces off the moving piston (v' = 2w − v). A diffuse wall keeps the particle's energy, so the gas stays in equipartition with f = 5. A conducting wall scales by T₀/T, and that change is Q. ΔU = Q + W is exact bookkeeping, and the model boxes say the model's limits (40 particles, plane motion, model values).
- Experiments: koe-1 locks the walls and varies the push; koe-2 locks the push and varies the walls. The measured keys W, Q, dU, dT, T and p are all in simState.
- Recomputed: the recap 9.0 J (and 900 and 90.1), the worked example 110 J, virhe 160 J, siirto 5.4 J, check-2 30 J, the exit ticket 180 J. The signs follow the convention W = work done on the system.
- ΔU = Q + W states its condition (no change in kinetic or potential energy). The ice melting at 0 °C is stated for a pure substance at normal pressure. Heat is called a transfer of energy throughout.
- Each prediction, virhe and check has exactly one correct option, and each distractor's feedback names the actual error.
- Figures energy-balance and work-sign: the signs and directions are right.
- Scope: within the FY3 contents (W = Fs and the first law only). The (V₁/V₂)^(γ−1) relation appears only inside the model box, as a check.
