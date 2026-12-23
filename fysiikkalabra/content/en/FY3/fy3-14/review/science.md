VERDICT: PASS
CONTENT-HASH: 7df24bfecd6b0869

## Blocking

## Polish
- lesson.md:224 (summary) — T = (Q − Q)/(c(m + m)) still lacks the '0 °C +' of the theory formula — add it. The numbers are right.
- inquiry.json (sim box calc) — 'Otherwise some ice is left, the temperature is 0 °C.' lost its 'and' (comma splice) — 'some ice is left and the temperature is'.

## Checked
- The condition Q_water ≥ c_ice·m_ice·ΔT_ice for m_melt is right and now the same in the summary, the calc text, the theory paragraph before the formula and sim.js (case 2).
- Below the condition the formula gives a negative mass (0.2 kg at 5 °C, 0.3 kg ice at −10 °C: 4190 J < 6300 J, −6.3 g): some water freezes, as the text says.
- Exception recomputed: 0.1 kg at 10 °C with 0.5 kg ice at −40 °C: all the water freezes and T < 0 °C; it does not contradict the new sentence.
- Equality gives zero melted mass and T = 0 °C: '≥' is right.
- Delta review; hash the same at the start and the end.
