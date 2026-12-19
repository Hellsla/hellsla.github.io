VERDICT: PASS
CONTENT-HASH: b5e31f7f61b8a08b

## Blocking

## Polish
- inquiry.json `johtopaatos` model — "$P_2$ ei kasvanut koko ajan" suggests that $P_2$ rose at first. At the suggested $R_2 = 4, 8, 16\,\Omega$ the model gives 9,0 → 8,0 → 5,76 W, a steady fall (the maximum is at $R_2 = R_1$). — Say that $P_2$ fell because the shared current fell.
- inquiry.json `simulaatio` model — "Oikeassa lasissa nousu hidastuisi" can be read as "the right-hand beaker", and that beaker is in the sim. — Write "Todellisessa lasissa".
- lesson.md "Paahdin ja sen johto" — 59 Ω and 3,9 A follow from 900 W only at 230 V, and the paragraph does not give the voltage. — Add "$230\,\text{V}$:n".
- lesson.md "Kaava", `kaavat` label — "tehonkulutus johtimessa" says the formula is for a conductor. The next sentence rightly says P = UI holds for any component. — Name it "komponentin sähköteho".
- inquiry.json `kertaus` — this toaster wire (46 Ω, so 1150 W) is a different toaster from the theory's 900 W, 59 Ω one. They do not contradict each other. — Use one toaster or say "toisen paahtimen".

## Checked
- One script recomputed every number with my own formulas and printed it beside lesson-answers.py. All agree:
  - series and parallel at R₂ = 2, 3, 4, 8, 16 Ω
  - toaster 58,8 Ω, cord 0,77 W, ratio 1180 ("yli tuhat")
  - example 9,6 W, 4,8 W, 4320 J
  - transfer 37,24 min, with the mistakes 2235, 77,6 and 447
  - check 2: 12,8 W, with the mistakes 1,6 and 320
  - lamps 1322 Ω and 529 Ω; exit 5,0 A and 4×; retrieval 5,0 A
- Figures:
  - The bar chart (7,75 px/W) and the P–I parabolas (points and curve ends) are to scale.
  - In the energy figure the current runs from + to −.
  - The steady-state figure is labelled schematic.
- sim.js uses the lesson's model:
  - P_k = U_kI_k, R_kok = U/I, ΔT = PΔt/(cm).
  - It stops exactly at 80 °C.
  - PMAX 72 W is the largest power one resistor can get (12 V across 2 Ω).
  - In both connections the arrowheads and the source polarity are right, and parallel shows no false junctions.
- The model box states the sim's limits: ideal source and wires, constant R, no losses, so the heating is linear.
- Experiments: U, R1 and the connection are locked and only R2 is varied. Every measured key is in simState, and the initial values are inside the slider ranges.
- Predictions, Etsi virhe and check 1 each have exactly one correct option. Every distractor is really wrong and its feedback is right; the error item's 54 W vs 12 W energy check is right.
- Conditions are stated where each law is used:
  - Q = cmΔT with no evaporation
  - constant R
  - R "likimain" the same at a lower voltage
  - the lamps at their rated voltage
- Mechanism: collisions with the ions give them vibrational energy, and the internal energy is transferred to the surroundings as heat (follows the guardrail). The temperature levels off when P_in = P_out, which explains the power rating.
- The worked example works symbolically first, rounds to two significant figures with a reason, and its reasonableness check is real (UI equals the sum of the powers).
- Scope: inside FY6 "sähköteho ja Joulen laki" and the slot's power-distribution goal. The formula section is named after its law.
