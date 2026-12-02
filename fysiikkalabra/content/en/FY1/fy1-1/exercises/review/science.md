VERDICT: PASS
CONTENT-HASH: 1b97c23add0385c7

## Blocking
- none

## Polish
- none

## Checked
- Delta: only solutions.md:192 changed: the uncertainty of reading is now "half of the reading precision 0.5 mm, here about 0.25 mm" (was "half of the smallest reading interval").
- The task text (exercises.json:276) and the solution's Given (solutions.md:180) both state that the ruler is read to half a millimetre, so the reading precision 0.5 mm is given data, and half of it is 0.25 mm. The number is the same as before; only the wording changed.
- The wording keeps "in a simple case" (the guardrail on reading a scale). Line 194 still says that this is only the reading's share of the uncertainty. Measuring to half a scale division, then taking half of that reading step, is a fair estimate when the task states the reading precision (C, not a finding).
- Line 190 still names the scale division 1 mm separately, so scale division and reading precision stay distinct terms.
- Recomputed: 0.25 mm / 300 = 0.00083 mm ≈ 0.001 mm per sheet, as on line 194.
- Agrees with the Finnish solutions.md:182 ("puoleksi lukematarkkuudesta 0,5 mm, eli noin 0,25 mm").
- No answer, unit, tolerance or answers.py line is in the diff.
- Hash with --exercises --lang en at start and end: 1b97c23add0385c7, same as the packet.
