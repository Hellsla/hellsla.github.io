VERDICT: PASS
CONTENT-HASH: 0ff3fb573e1b62fa

## Blocking
None.

## Polish
- inquiry.json:273, :281 — table value 333 kJ/kg, while the rest of the lesson, the glossary and sim.js use 334 kJ/kg (small, does not change the 3 %) — use 334 kJ/kg if the teacher agrees; the text is teacher-approved.
- inquiry.json `koe-oikea` — masses are m_v and m_j (Finnish initials), but the rest of the English lesson uses m_w (water) and m_i (ice) — rename to m_w and m_i in text, prompt, model, table and criteria, if the teacher agrees.
- inquiry.json:435 (not in the diff) — melting does not reduce the heat the tea gives out; less of it is left to warm the liquid from 0 °C — say so.
- lesson.md:53 and other "have time to melt" wordings (not in the diff, carried over) — heat runs out, not time — "there is not enough heat to melt all the ice".

## Checked
- `koe-oikea` model: c m_v(T1 − T2) = s m_j + c m_j(T2 − 0 °C) is the right balance for ice at 0 °C in an insulated cup; solved correctly for s; the line breaks change no symbol or sign.
- Recomputed: water gives off 17.68 kJ, meltwater takes 4.01 kJ, 13.68 kJ is left for melting; s = 341.9 kJ/kg, 2.7 % above 333 (about 3 %).
- Example data are plausible: without losses T2 would be 24.3 °C; 23.9 °C fits a small loss to the air. They are labelled example data, not a measurement.
- 2 g of water in the 40 g of "ice" lowers s by 5.0 % (own balance).
- Error directions: loss to the air lowers T2 and raises s; water on the ice and a cup that is warm at the start raise T2 and lower s.
- Procedure: ice kept in iced water is at 0 °C; the ice mass comes from the mass increase; 200 g at 45 °C is enough to melt 40 g of ice.
- The three criteria ask only what the task and its record prompt ask.
- Scope: energy balance and changes of state, FY3 central contents. Lesson.md does not differ from main; captures not opened. Hash the same at the start and the end.
