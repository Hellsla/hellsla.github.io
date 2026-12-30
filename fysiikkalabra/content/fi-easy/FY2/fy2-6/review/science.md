VERDICT: PASS
CONTENT-HASH: 2d77f4faf28bbcf3

## Blocking
None.

## Polish
- lesson.md:99 — "polttoaineen ja vesialtaan voi varastoida": the water (its energy) is stored, not the reservoir — "polttoainetta voi varastoida ja vettä kerätä altaaseen", as the Finnish page now says (C).
- inquiry.json:266 (siirto, solution) — "kolme merkitsevää numeroa kuten tehossa 1600 MW": the trailing zeros of an integer usually do not count, and data-yksikko gives 5,0 MW as the limiting datum without saying how 1600 is read — say why three figures count here (C, repeated).
- inquiry.json:386 (tarkistus-3) — the criterion requires an environmental effect of both sources, but the prompt names the environment only as an example criterion — ask for it in the prompt (C, repeated).

## Checked
- Full review: lesson.md, inquiry.json, exit-ticket.json, lesson-answers.py.
- Every changed row of lesson.md and inquiry.json in the old -> new list: the physics is unchanged and right.
- Recomputed with own formulas: 1598 kW, 0.32, 43.8 GWh; 36 GWh; 2.30 GW (8784 h); 320; 7.3 GW (Monday 0.6 GW); 14.0 TWh, 17.5 %; 8.76 GWh. Mistake values 8.4, 11.6, 0.6, 14016 and 8760 fit their feedback.
- Find the mistake: 122 640 "GW" is about 36 times the world's mean power, so "tens of times" holds.
- Production 2024: the rows add up to 79.9 TWh; the statistics were not compared with the source.
- Figures looked at in the 390 px captures: the bars are to scale, the four points stand at the right powers of ten, solar has no generator, every plant has a heat loss.
- Wind-year figure: the curve integrates to a mean of 1.50 MW, so the equal-areas statement holds.
- Each choice item has one correct option; distractors, feedback, model answers and the exit ticket agree with the theory.
- Hash the same at the start and at the end.
