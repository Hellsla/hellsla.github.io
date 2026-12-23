VERDICT: PASS
CONTENT-HASH: b5e31f7f61b8a08b

## Blocking
(none)

## Polish
- lesson.md "Kaava" block, `tehonkulutus johtimessa :: P = UI` — the label says "johtimessa", but the formula holds for any component (the text says so) — fix: `sähköteho :: P = UI`.
- inquiry.json simulaatio/koe-1 — at the "normaali" speed the glasses differ by only about 0,6 °C after 63 s (captures #3/#4), so the temperature difference is hard to see. The student mostly reads the power readouts. Fix: koe-1/koe-2 intro suggests the "nopea" speed so that "kumpi lasi lämpenee nopeammin" is visible.
- inquiry.json ennuste-1/2 — the right option is the longest and spells out its own reasoning, and the wrong options are one-line slogans. Fix: even out the lengths. `justify` carries the argument, so keep it.
- lesson.md "Paahdin ja sen johto" — the toaster wire and cord comparison is only worked in the theory text and in tarkistus-3, which is optional. The sim shows two resistors in glasses, not a wire and a cord. Fix: one sentence in the reflect prompt or the theory linking "suurempi R, sama I" to the wire and cord (the model answer already does).
- lesson.md "Yleinen virhekäsitys" — "tai päinvastoin" is clumsy. Fix: "Moni ajattelee, että suuremman resistanssin vastus lämpenee aina enemmän, tai että pienemmän, koska sen läpi kulkee suurempi virta."

## Checked
- Learning path: P = UI, Joulen laki, the series and parallel split, then E = Pt and the levelling of temperature. It fits the slot's two goals and builds only on fy6-3 and on earlier lessons that the text names.
- Opening question (toaster wire and cord): committed to at the start, answered in the theory, revisited in reflect and tarkistus-3. It is not disclosed before the student acts.
- Ennuste 1 and 2: each is refuted or supported by its own experiment (R2 varied, U, R1 and the connection locked, min 2). Wrong options carry model-value feedback that repairs the misconception, "suurempi R lämpenee aina enemmän" or "sama virta, siis sama teho". Each option's feedback is separate.
- The sim lets P1 + P2 = UI be checked row by row. Its model assumptions (no losses, constant R, ideal source) are said at the point of use, and the numbers are called model values.
- Worked example: 7 stages, one step each, with units, a sensible-result check against the source power, and a connection (parallel) that no exercise repeats. The error-spotting item and the transfer task (37 min, three hints, real mistake values) are good.
- Figures (hero, energia, jako, lampo, graph, in captures #6–#10): legible at 390 px, colour never alone (labels beside the bars), descriptions give a reader who cannot see them the same data.
- Finnish: terms match the glossary, cases after number and unit are correct ($12\,\text{V}$:n), reading level fits.
- Phone: the sim, controls and readout are not clipped at 390 px (#2–#5); the experiment tables are legible.
- Exit ticket: tests the core ideas, P = UI inverted and the I² dependence. The workload is about one lesson, since the retrieval, reflect and the third check are optional.
