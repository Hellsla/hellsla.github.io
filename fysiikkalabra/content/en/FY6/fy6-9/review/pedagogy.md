VERDICT: PASS
CONTENT-HASH: b19e65e1df4f95a9

## Blocking
(none)

## Polish
- inquiry.json `virhe` option 1 feedback / option 3 feedback — "would change the result by about 15 %": 14.0 V : 0.35 Ω = 40 A against 35 A is about 12.5 % (or 14 % the other way) — write "by about an eighth" or "from 35 A to 40 A".
- lesson.md "Why charging slows down at the end" and "The charging circuit" — each paragraph is near 130-140 words and holds two ideas (simple model vs real Li-ion control; loop law vs current direction) — split each into two paragraphs, the real-charger paragraph with its own subheading.
- exit-ticket.json — neither question touches the lesson's central idea (current falls because E rises; charging needs U_ch > E); question 1 is a pure unit conversion — replace it with "Why does the charging current fall as the battery fills?" and keep question 2.
- lesson.md formula block — the energy formula W = UQ carries the MAFY name "work done by an electric field", which a student will not connect to a battery; a short sentence naming it "battery energy" in the text under it would help.
- inquiry.json `siirto` — the power-bank vs laptop comparison repeats the "Common misconception" paragraph's example almost exactly (37 Wh vs 45.6 Wh); change one of the two devices so the transfer is new.

## Checked
- Path: prior fy6-8 (E, R_s, U = E − R_s I) is retrieved and then extended to charging; opening question is answered by prediction 1, the sim and the conclusion; goals (capacity Ah/Wh, charging circuit) covered, nothing beyond FY6.
- Prediction 1 and 2 can be refuted: I computed the model values (I = 2.2·e^(−0.8t), E at 1.5 h ≈ 4.17 V, I = −0.88 A at 3.6 V and 80 %); they match the option feedback and the model answer; locked and varied parameters are right.
- Wrong-option feedback repairs the misconception (constant current, growing current, internal resistance, charger that "always charges"); no feedback appears before commitment.
- The model's simplification (constant-voltage charger versus real constant-current phase) is stated at the point of use, in the theory and in the conclusion; numbers are called model values.
- Sim at 390 px: figure, controls and readout are legible; text sits behind Käyttöohje, Mallin oletukset and Laskennan selitys; the faint whole-charge graph with the circled moment makes the decay visible.
- Figures: potential graph (fig 5) legible at 390 px; descriptions give a non-seeing reader the same data; the energy figure numbers (9.0, 7.6, 1.1, 0.3 Wh) are consistent with 4.5 V · 2.0 Ah.
- Worked example: seven stages, one step each, symbolic before numbers, reasonableness check present; it does not repeat the exercises' numbers.
- Checks: the concept item has misconception distractors (discharge direction, U = E, stored charge); the explain item's criteria are observable and match the prompt.
- Workload: 3 experiments, of which experiment 3, the review item, the reflection and the third check are optional; fits one lesson.
- Not checked: exercises (separate set); Finnish text (this is the English version).
