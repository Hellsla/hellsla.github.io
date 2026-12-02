VERDICT: PASS
CONTENT-HASH: a359a6a694341d88

## Blocking

## Polish
- inquiry.json koe-1 measure — the series table has no source power column, yet the conclusion's fourth criterion and its model answer ask for "tehot yhteensä = lähteen teho" in both circuits (the model answer's example is the parallel one) — add `P` (or `Psum`) to koe-1's measure, or limit the criterion to koe-2.
- lesson.md "Yleinen virhekäsitys" vs inquiry.json "virhe" — the misconception box already works the same 12 V, 4 Ω + 8 Ω series case and names the 18 W mistake, so the Etsi virhe item repeats a case the student has read — change the numbers in "virhe" (for example 6 Ω and 12 Ω, 18 V).
- lesson.md "Paahdin ja sen johto" — one paragraph of about 110 words with six numbers (59 Ω, 3,9 A, 0,050 Ω, 0,8 W, 1200) — split it in two: first the wire, then the cord and the ratio. For S2 readers, explain "suhde" once.
- inquiry.json "simulaatio" — in the 390 px capture the lead sentence sits under the closed boxes, below the readout — move it above the picture, or confirm that is the house layout.
- lesson.md "Vastuksen lämpeneminen tasaantuu" — the sim has no heat loss, so the plateau is told but never seen; a clause in "model" ("Oikeassa lasissa lämpötila tasaantuisi") ties it to the sim.

## Checked
- Path: the prior lessons (Ohm, series/parallel) suffice; the slot's goals (P = UI, Joule, distribution of power) are all covered and nothing beyond them; the Miksi question is answered in "Paahdin ja sen johto" and in the optional explain item, after the student commits.
- Ennuste 1 and 2: the claims are testable with the sim, and each wrong option holds a real misconception (the lower resistance always conducts better, the higher always heats more, equal current means equal heating); the feedback repairs with values and the right options name evidence; they are revealed only after koe-1 and koe-2.
- Experiments: one varied parameter (R2), U, R1 and the connection locked, `min` 2; the temperature rise is a visible difference between the glasses, so the experiments can refute the predictions.
- Sim at 390 px: the readout is understandable, the labels are LaTeX, the text is behind the named boxes, and the glass, coil and power bar make the power visible; model values are called model values.
- The `jako` figure at 390 px is legible. Colour is not alone (the values are printed). The aria-label gives the same data as the figure.
- Worked example: seven stages, one step per stage, symbolic first, the reasonableness check from the source's power; it does not repeat the transfer task (heating water).
- Transfer and checks: the siirto and tarkistus-2 hints are in three steps, and the common-mistake values are real slips (s instead of min, UR, U:R, RI). The concept check uses R = U² : P with misconception distractors.
- Exit ticket: P = UI and the quadratic dependence on current; short and tests the core.
- Finnish: terms from the glossary, sisäenergia explained, the "lämmöksi" rule observed, case after number+unit correct; reading level fits S2.
- Workload: about one lesson; the exercises were not judged.
